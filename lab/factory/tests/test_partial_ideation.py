"""Interrupted drafts survive fencing, CAS races and same-epoch resumption."""
from copy import deepcopy
from dataclasses import replace
from datetime import datetime
from unittest import TestCase
from unittest.mock import patch
from urllib.error import HTTPError

from test_engine import CONTROL, exhausted
from machine import Facts, Principal, Rejected, apply, digest, replay, task, PARALLEL_PROPOSALS
from ideation_partial import snapshot, SCHEMA
from liveness_audit import inspect
import frontdesk
import runner

AT = '2026-12-07T18:00:00Z'
START = '2026-12-07T14:00:00Z'
PIN, MOVED, AFTER = 'a' * 40, 'b' * 40, 'c' * 40
RUN = 'original-proposal-run'
TID = 'ideate:original-proposal'
NS = 'lab/factory/proposals/original-epoch/' + RUN
HEALTH, W1, W2 = Principal('HEALTH', 'health'), Principal('W1', 'worker'), Principal('W2', 'worker')
FRONT = Principal('FRONT_DESK', 'front_desk', 'main:authorization')


def claimed(parallel=True):
    state = exhausted()
    state['tasks'] = [t for t in state['tasks'] if t['kind'] not in {'research', 'discovery'}]
    state['_engine']['attempt_mode'] = 'v4'
    control = deepcopy(CONTROL)
    if parallel:
        control['on_exhaustion'] = {'proposal_preparation': PARALLEL_PROPOSALS}
    facts = Facts(START, control, lease_token='old-private-token')
    command = {'schema': 'lab-command-v1', 'id': 'original-proposal', 'type': 'ideate',
               'expected_revision': state['revision'], 'run_id': RUN, 'data': {}}
    return apply(state, command, W1, facts)[0], replace(facts, now=AT)


def command(state, kind='fence_partial_ideation'):
    return {'schema': 'lab-command-v1', 'id': 'preserve-draft', 'type': kind,
            'task_id': TID, 'expected_revision': state['revision'],
            'data': {'version': 1, 'source_run_id': RUN, 'source_generation': 1}}


def tree():
    return [{'path': NS, 'type': 'tree', 'mode': '040000'},
            {'path': NS + '/PROPOSALS.md', 'type': 'blob', 'mode': '100644',
             'sha': 'd' * 40, 'size': 123}]


class API:
    def __init__(self, race=False, lose_receipt=False):
        self.pool, self.facts = claimed()
        self.control = self.facts.control
        self.pin = PIN
        self.trees = {PIN: {'truncated': False, 'tree': tree()}}
        self.receipts, self.writes, self.reads = {}, [], []
        self.race, self.lose_receipt = race, lose_receipt

    def head(self, branch):
        assert branch == runner.COORD
        return self.pin

    def request(self, method, path, data=None):
        assert method == 'GET'
        self.reads.append(path)
        if path.startswith('git/trees/'):
            return deepcopy(self.trees[path.split('/')[2].split('?')[0]])
        raise AssertionError(path)

    def json(self, ref, path):
        if path == runner.POOL:
            assert ref in {self.pin, runner.COORD}
            return deepcopy(self.pool), 'e' * 40
        if ref == 'main':
            return deepcopy({'lab/factory/CONTROL.json': self.control,
                             'lab/factory/INBOX.json': {'seeds': []}}[path]), 'f' * 40
        return deepcopy(self.receipts.get(path)), None

    def put(self, branch, path, body, sha=None, message=None, *, expected_head=None):
        assert branch == runner.COORD
        if path == runner.POOL:
            assert expected_head == self.pin
            if self.race:
                self.race = False
                self.pin = MOVED
                self.trees[MOVED] = {'truncated': False, 'tree': tree() + [
                    dict(tree()[-1], path=NS + '/PROPOSALS.json')]}
                raise HTTPError('fixture', 409, 'new proposal file', {}, None)
            self.pool = deepcopy(body)
            self.pin = AFTER
            self.writes.append((path, expected_head))
        else:
            if self.lose_receipt:
                self.lose_receipt = False
                raise RuntimeError('lost standalone receipt')
            self.receipts[path] = deepcopy(body)


def evidence(api, state=None, c=None):
    state = state or api.pool
    return {'partial_ideation_namespace': snapshot(api, state, c or command(state), api.pin)}


class PartialIdeation(TestCase):
    def test_preserves_drafts_contributors_epoch_and_original_exhaustion_context(self):
        for parallel in (True, False):
            with self.subTest(parallel=parallel):
                state, facts = claimed(parallel)
                api = API()
                out, receipt = apply(state, command(state), HEALTH,
                                     replace(facts, artifact=evidence(api, state)))
                saved = task(out, TID)
                self.assertEqual(saved['partial_ideation_recoveries'][0]['artifacts'], tree()[1:])
                self.assertEqual(saved['authored_by'], ['W1'])
                self.assertEqual(saved['attempt_history'][-1]['disposition'], 'partial-ideation-fenced')
                self.assertEqual(out['approval_gate'], state['approval_gate'])
                self.assertEqual(out['questions'], state['questions'])
                self.assertEqual(out['_engine']['outbox'], state['_engine']['outbox'])
                self.assertIsNone(out['workers']['W1']['current_task'])
                self.assertNotIn('old-private-token', str(receipt))
                self.assertEqual(replay(state, out['_engine']['journal'][-1:],
                                        out['_engine']['contexts']), out)
                resume = {'schema': 'lab-command-v1', 'id': 'resume-draft', 'type': 'resume_ideation',
                          'task_id': TID, 'expected_revision': out['revision'],
                          'run_id': 'new-proposal-run', 'data': {}}
                continued, accepted = apply(out, resume, W2, replace(facts, lease_token='new-private-token'))
                self.assertEqual(len(continued['tasks']), len(state['tasks']))
                self.assertEqual(task(continued, TID)['owner']['run_id'], 'new-proposal-run')
                self.assertEqual(accepted['response']['source_contributors'], ['W1'])
                self.assertEqual(accepted['response']['partial_ideation_recoveries'], saved['partial_ideation_recoveries'])
                with self.assertRaises(Rejected):
                    apply(out, dict(resume, run_id=RUN), W2, facts)
                with self.assertRaises(Rejected):
                    apply(continued, {'schema': 'lab-command-v1', 'id': 'late-proposal', 'type': 'propose',
                          'task_id': TID, 'expected_revision': continued['revision'],
                          'generation': 1, 'lease_token': 'old-private-token', 'data': {}}, W1, facts)

    def test_frontdesk_exact_authority_and_repeated_receipt_are_idempotent(self):
        api = API()
        c = command(api.pool)
        decision = {'decision_ref': 'actual-user-authority', 'task_id': TID,
                    'source_run_id': RUN, 'source_generation': 1, 'recovery_command_hash': digest(c['data'])}
        facts = replace(api.facts, artifact=evidence(api), user_decision=decision)
        out, receipt = apply(api.pool, c, FRONT, facts)
        self.assertEqual(apply(out, c, FRONT, api.facts)[1], receipt)
        with self.assertRaises(Rejected):
            apply(api.pool, c, FRONT, replace(facts, user_decision={**decision, 'recovery_command_hash': 'wrong'}))

    def test_fail_closed_at_authority_and_state_boundaries(self):
        for case in ('live', 'recent-heartbeat', 'paused', 'disabled', 'wrong-owner',
                     'wrong-generation', 'wrong-role', 'missing-evidence', 'budget',
                     'complete-files', 'new-science', 'accepted-proposal', 'unresolved-effects'):
            with self.subTest(case=case):
                api = API()
                state, facts, c, principal = api.pool, api.facts, command(api.pool), HEALTH
                a = evidence(api)
                if case == 'live': facts = replace(facts, now='2026-12-07T16:59:59Z')
                if case == 'recent-heartbeat': task(state, TID)['owner']['heartbeat_at'] = '2026-12-07T16:00:00Z'
                if case == 'paused': state['_engine']['mode'] = 'paused'
                if case == 'disabled': facts = replace(facts, control={**facts.control, 'enabled': False})
                if case == 'wrong-owner': state['workers']['W1']['current_task'] = None
                if case == 'wrong-generation': c['data']['source_generation'] = 2
                if case == 'wrong-role': principal = W2
                if case == 'missing-evidence': a = {}
                if case == 'budget': task(state, TID)['attempt'] = 3
                if case == 'complete-files':
                    a['partial_ideation_namespace']['artifacts'] = sorted(
                        tree()[1:] + [dict(tree()[-1], path=NS + '/PROPOSALS.json')], key=lambda x: x['path'])
                if case == 'new-science': state['tasks'].append({'id': 'new', 'kind': 'research', 'status': 'ready'})
                if case == 'accepted-proposal': state['_engine']['journal'].append(
                    {'type': 'propose', 'command': {'task_id': TID}})
                if case == 'unresolved-effects': state['_engine']['outbox'].append({'kind': 'NotifyProposal'})
                before = deepcopy(state)
                with self.assertRaises(Rejected):
                    apply(state, c, principal, replace(facts, artifact=a))
                self.assertEqual(state, before)

    def test_host_rejects_unknown_ambiguous_and_nonregular_namespace(self):
        for case in ('empty', 'truncated', 'duplicate', 'other-epoch', 'symlink', 'unsafe',
                     'root-file', 'bad-sha', 'boolean-size', 'too-large', 'complete'):
            with self.subTest(case=case):
                api = API()
                listing = api.trees[PIN]
                if case == 'empty': listing['tree'] = []
                if case == 'truncated': listing['truncated'] = True
                if case == 'duplicate': listing['tree'].append(deepcopy(listing['tree'][-1]))
                if case == 'other-epoch': listing['tree'].extend([
                    {**entry, 'path': entry['path'].replace('original-epoch', 'other-epoch')} for entry in tree()])
                if case == 'symlink': listing['tree'][-1]['mode'] = '120000'
                if case == 'unsafe': listing['tree'][-1]['path'] = NS + '/../NOTES.md'
                if case == 'root-file': listing['tree'][0].update(type='blob', mode='100644')
                if case == 'bad-sha': listing['tree'][-1]['sha'] = 'wrong'
                if case == 'boolean-size': listing['tree'][-1]['size'] = True
                if case == 'too-large': listing['tree'][-1]['size'] = 2_000_000
                if case == 'complete': listing['tree'].append(dict(tree()[-1], path=NS + '/PROPOSALS.json'))
                with self.assertRaises(Rejected): evidence(api)

    def test_new_final_file_during_publication_is_reinspected_before_fencing(self):
        api = API(race=True)
        before = deepcopy(api.pool)
        with patch.object(runner, 'now', return_value=AT):
            receipt = runner.process(api, command(api.pool), 'HEALTH',
                {'branch': 'research/commands-health', 'commit': 'f' * 40, 'path': 'command.json'}, {'enabled': True})
        self.assertEqual(receipt['status'], 'rejected')
        self.assertIn('final proposal files', receipt['reason'])
        self.assertEqual(api.pool, before)
        self.assertEqual(api.writes, [])
        self.assertIn('git/trees/' + MOVED + '?recursive=1', api.reads)

    def test_lost_standalone_receipt_uses_canonical_accepted_result(self):
        api = API(lose_receipt=True)
        c = command(api.pool)
        source = {'branch': 'research/commands-health', 'commit': 'f' * 40, 'path': 'command.json'}
        with patch.object(runner, 'now', return_value=AT):
            with self.assertRaisesRegex(RuntimeError, 'lost standalone'):
                runner.process(api, c, 'HEALTH', source, {'enabled': True})
            accepted = deepcopy(api.pool)
            receipt = runner.process(api, c, 'HEALTH', source, {'enabled': True})
        self.assertEqual(receipt['status'], 'accepted')
        self.assertEqual(api.pool, accepted)
        self.assertEqual(len(api.writes), 1)

    def test_frontdesk_adapter_pins_inventory_and_cas(self):
        api = API()
        c = command(api.pool)
        c['id'] = 'frontdesk:preserve-draft'
        auth = {'command': c, 'user_decision_ref': 'actual-user-authority'}
        with patch.object(frontdesk, 'datetime') as clock:
            clock.now.return_value = datetime.fromisoformat(AT.replace('Z', '+00:00'))
            result = frontdesk.admit(api, auth, 'f' * 40, 'authorization.json', 'e' * 40)
        self.assertEqual(result['status'], 'accepted')
        self.assertEqual(api.writes, [(runner.POOL, PIN)])

    def test_empty_fence_rechecks_namespace_after_a_late_draft_write(self):
        class EmptyAPI(API):
            def request(self, method, path, data=None):
                self.reads.append(path)
                if path.startswith('contents/lab/factory/proposals?'):
                    return [{'type': 'dir', 'path': 'lab/factory/proposals/original-epoch'}]
                if path.startswith('contents/' + NS + '?'):
                    return None if path.endswith(PIN) else [{'name': 'PROPOSALS.md'}]
                raise AssertionError(path)
        api = EmptyAPI(race=True)
        c = command(api.pool, 'fence_empty_ideation')
        c['data'].pop('version')
        before = deepcopy(api.pool)
        with patch.object(runner, 'now', return_value=AT):
            receipt = runner.process(api, c, 'HEALTH',
                {'branch': 'research/commands-health', 'commit': 'f' * 40, 'path': 'command.json'}, {'enabled': True})
        self.assertEqual(receipt['status'], 'rejected')
        self.assertIn('partial evidence', receipt['reason'])
        self.assertEqual(api.pool, before)
        self.assertEqual(api.writes, [])


class IdeationRouteCoverage(TestCase):
    def test_expired_ideation_requires_namespace_evidence_before_choosing_route(self):
        state, facts = claimed()
        record = inspect(state, AT, facts.control)['ideation_recovery'][0]
        self.assertEqual(record['route'], 'inspect-pinned-proposal-namespace')
        self.assertEqual(record['namespace_verification'], 'not-observed')
        self.assertEqual(record['conditional_routes']['partial'], 'fence_partial_ideation')
        self.assertEqual(record['conditional_routes']['complete'], 'recover_proposal')
        self.assertNotIn('old-private-token', str(record))

    def test_fenced_ready_gate_is_resumable_not_a_missing_ideator(self):
        api = API()
        state, _ = apply(api.pool, command(api.pool), HEALTH,
                         replace(api.facts, artifact=evidence(api)))
        observed = inspect(state, AT, api.control)
        self.assertEqual(observed['ideation_recovery'][0]['route'], 'resume_ideation')
        self.assertNotIn('proposal-gate-without-running-ideator', [i['code'] for i in observed['issues']])

    def test_every_interrupted_state_has_a_named_route_or_evidence_dependency(self):
        expected = {'ready': 'assess-ready-admission', 'blocked': 'assess-nonrunning-admission',
                    'needs_recovery': 'assess-nonrunning-admission', 'paused': 'hold',
                    'live': 'continue-original-admission', 'unknown-clock': 'verify-admission-clock',
                    'retry': 'inspect-pinned-proposal-namespace'}
        for case, route in expected.items():
            with self.subTest(case=case):
                state, facts = claimed()
                at = AT
                if case in {'ready', 'blocked', 'needs_recovery'}: task(state, TID)['status'] = case
                if case == 'paused': state['_engine']['mode'] = 'paused'
                if case == 'live': at = '2026-12-07T15:00:00Z'
                if case == 'unknown-clock': task(state, TID)['owner']['heartbeat_at'] = None
                if case == 'retry': task(state, TID)['attempt'] = 3
                record = inspect(state, at, facts.control)['ideation_recovery'][0]
                self.assertEqual(record['route'], route)
                self.assertTrue(record['evidence_dependency'])
                if case == 'retry':
                    self.assertEqual(record['conditional_routes']['partial'], 'front-desk-assess-exhausted-retry-budget')
