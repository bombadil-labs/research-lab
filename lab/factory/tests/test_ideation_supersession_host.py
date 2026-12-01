"""Pinned host evidence must preserve proposals and survive delivery races."""
from copy import deepcopy
from dataclasses import replace
from unittest import TestCase
from urllib.error import HTTPError

from test_ideation_supersession import (
    SOURCE_RUN, AUTH_ID, preparing, stranded, recovery, authorization, namespace,
)
from test_frontdesk import AdminAPI
from test_outbox_reconcile_portfolio import FRONT, REF as PACKET_REF
from machine import apply, digest, task, Rejected
from frontdesk import run, COORD, POOL
from ideation_supersession_host import snapshot


PIN = '1' * 40
COMMAND_COMMIT = '2' * 40
RECEIPT_COMMIT = '3' * 40
ARTIFACT_COMMIT = '4' * 40


def blob(path, sha='a', **values):
    return {'path': path, 'sha': sha * 40, 'mode': '100644', 'type': 'blob',
            'size': 120, **values}


class NamespaceAPI:
    def __init__(self, entries):
        self.trees = {PIN: {'truncated': False, 'tree': deepcopy(entries)}}
        self.values = {}
        self.texts = {}
        self.comparisons = {}
        self.calls = []

    def request(self, method, path, body=None):
        self.calls.append(('request', method, path))
        if method == 'GET' and path.startswith('git/trees/'):
            commit = path.removeprefix('git/trees/').removesuffix('?recursive=1')
            return deepcopy(self.trees.get(commit))
        if method == 'GET' and path.startswith('compare/'):
            return deepcopy(self.comparisons.get(path, {'status': 'ahead'}))
        raise AssertionError('Unexpected request: ' + path)

    def json(self, commit, path):
        self.calls.append(('json', commit, path))
        return deepcopy(self.values.get((commit, path), (None, None)))

    def read(self, commit, path):
        self.calls.append(('read', commit, path))
        return deepcopy(self.texts.get((commit, path), (None, None)))


def rejected_submission():
    state, facts, tid = stranded()
    command, repair_facts = recovery(state, facts, tid)
    entries = namespace(state, tid)['artifacts']
    api = NamespaceAPI(entries)
    owner = task(state, tid)['owner']
    artifact = {'branch': COORD, 'commit': ARTIFACT_COMMIT,
        'report_path': entries[0]['path'], 'result_path': entries[1]['path']}
    original = {'schema': 'lab-command-v1', 'id': 'w2-propose-frozen',
        'type': 'propose', 'expected_revision': state['revision'] - 1,
        'task_id': tid, 'run_id': owner['run_id'],
        'generation': owner['generation'], 'lease_token': owner['token'],
        'data': {'artifact': artifact}}
    source = {'branch': 'research/commands-w2', 'commit': COMMAND_COMMIT,
        'path': 'lab/factory/commands/2026-11-15/w2-propose-frozen.json'}
    receipt_ref = {'commit': RECEIPT_COMMIT,
        'path': 'lab/factory/receipts/W2/w2-propose-frozen.json'}
    receipt = {'schema': 'lab-command-receipt-v1', 'id': original['id'],
        'status': 'rejected', 'worker_id': 'W2', 'command_hash': digest(original),
        'source': {**source, 'blob_sha': '5' * 40},
        'reason': 'Stale expected revision', 'recorded_at': '2026-11-15T04:06:00Z'}
    command['data'].update(proposal_submission_ref=source,
                           proposal_receipt_ref=receipt_ref)
    api.values[(COMMAND_COMMIT, source['path'])] = (original, '5' * 40)
    api.values[(RECEIPT_COMMIT, receipt_ref['path'])] = (receipt, '6' * 40)
    for item in entries:
        api.texts[(ARTIFACT_COMMIT, item['path'])] = ('Frozen unapproved proposal', item['sha'])
    return state, repair_facts, tid, command, api, original, receipt


class SnapshotTests(TestCase):
    def test_exact_current_and_previous_runs_are_pinned_without_other_work(self):
        state, facts, tid = stranded()
        task(state, tid)['attempt_history'] = [
            {'worker_id': 'W1', 'run_id': 'previous-proposal-run', 'generation': 0,
             'disposition': 'empty-ideation-fenced'}]
        command, _ = recovery(state, facts, tid)
        expected = namespace(state, tid)['artifacts']
        nested = blob('lab/factory/proposals/frozen-epoch/' + SOURCE_RUN + '/notes/draft.md')
        expected.append(nested)
        extra = [
            blob('lab/factory/proposals/frozen-epoch/' + SOURCE_RUN + '-other/PROPOSALS.md'),
            blob('lab/factory/proposals/frozen-epoch/other/' + SOURCE_RUN + '/PROPOSALS.md'),
            blob('lab/factory/work/science/' + SOURCE_RUN + '/REPORT.md'),
            {'path': 'lab/factory/proposals/frozen-epoch/' + SOURCE_RUN,
             'type': 'tree', 'mode': '040000', 'sha': 'e' * 40},
            {'path': 'lab/factory/proposals/frozen-epoch/' + SOURCE_RUN + '/notes',
             'type': 'tree', 'mode': '040000', 'sha': 'f' * 40},
        ]
        api = NamespaceAPI(list(reversed(expected)) + extra)
        before = deepcopy(state)
        evidence = snapshot(api, state, command, PIN)
        self.assertEqual(state, before)
        self.assertEqual(evidence['observed_commit'], PIN)
        self.assertEqual(evidence['run_ids'], sorted([SOURCE_RUN, 'previous-proposal-run']))
        self.assertEqual(evidence['artifacts'], sorted(expected, key=lambda item: item['path']))
        self.assertEqual(api.calls, [('request', 'GET', 'git/trees/' + PIN + '?recursive=1')])
        out, _ = apply(state, command, FRONT,
            replace(facts, artifact={'ideation_supersession': evidence},
                    user_decision={'decision_ref': 'user:recover', 'task_id': tid,
                                   'superseding_authorization_id': AUTH_ID}))
        self.assertEqual(task(out, tid)['deferred_namespace'], evidence)

    def test_known_empty_snapshot_still_binds_all_run_identity(self):
        state, facts, tid = stranded()
        command, _ = recovery(state, facts, tid)
        api = NamespaceAPI([blob('lab/factory/proposals/epoch/unrelated/PROPOSALS.md')])
        evidence = snapshot(api, state, command, PIN)
        self.assertEqual(evidence['artifacts'], [])
        self.assertEqual(evidence['run_ids'], [SOURCE_RUN])
        self.assertEqual(evidence['disposition'], 'preserved-deferred-unapproved')

    def test_incomplete_malformed_or_nonregular_inventory_fails_closed(self):
        for case in ('missing-tree', 'truncated', 'duplicate', 'symlink', 'executable',
                     'bad-sha', 'negative-size', 'boolean-size', 'missing-size',
                     'traversal', 'empty-component', 'bad-entry', 'bad-history', 'bad-pin',
                     'root-symlink', 'root-blob', 'root-gitlink', 'root-invalid-tree'):
            with self.subTest(case=case):
                state, facts, tid = stranded()
                command, _ = recovery(state, facts, tid)
                api = NamespaceAPI(namespace(state, tid)['artifacts'])
                tree = api.trees[PIN]
                item = tree['tree'][0]
                pin = PIN
                if case == 'missing-tree': api.trees.clear()
                if case == 'truncated': tree['truncated'] = True
                if case == 'duplicate': tree['tree'].append(deepcopy(item))
                if case == 'symlink': item['mode'] = '120000'
                if case == 'executable': item['mode'] = '100755'
                if case == 'bad-sha': item['sha'] = 'not-immutable'
                if case == 'negative-size': item['size'] = -1
                if case == 'boolean-size': item['size'] = True
                if case == 'missing-size': item.pop('size')
                if case == 'traversal': item['path'] = item['path'].replace('/PROPOSALS.md', '/../PROPOSALS.md')
                if case == 'empty-component': item['path'] = item['path'].replace('/PROPOSALS.md', '//PROPOSALS.md')
                if case == 'bad-entry': tree['tree'].append(None)
                if case == 'bad-history': task(state, tid)['attempt_history'] = [{'run_id': '../bad'}]
                if case == 'bad-pin': pin = COORD
                if case.startswith('root-'):
                    item['path'] = 'lab/factory/proposals/frozen-epoch/' + SOURCE_RUN
                    if case == 'root-symlink': item['mode'] = '120000'
                    if case == 'root-gitlink': item.update(type='commit', mode='160000')
                    if case == 'root-invalid-tree': item['type'] = 'tree'
                with self.assertRaises(Rejected): snapshot(api, state, command, pin)

    def test_rejected_proposal_provenance_is_preserved_without_approval_or_credentials(self):
        state, facts, tid, command, api, original, receipt = rejected_submission()
        original_before, receipt_before = deepcopy(original), deepcopy(receipt)
        # The current namespace may contain a later edit. Both immutable
        # versions remain distinguishable; the rejected source keeps its pin.
        api.trees[PIN]['tree'][0]['sha'] = 'b' * 40
        evidence = snapshot(api, state, command, PIN)
        proof = evidence['proposal_submission']
        self.assertEqual(proof['id'], original['id'])
        self.assertEqual(proof['command_hash'], digest(original))
        self.assertEqual(proof['receipt_status'], 'rejected')
        self.assertEqual(proof['receipt_reason'], receipt['reason'])
        self.assertEqual(proof['command_ref'], receipt['source'])
        self.assertEqual(proof['artifact'], original['data']['artifact'])
        self.assertEqual(proof['artifact_blobs'][0]['sha'], 'a' * 40)
        self.assertNotIn('lease_token', str(proof))
        self.assertNotIn(original['lease_token'], str(proof))
        out, _ = apply(state, command, FRONT,
            replace(facts, artifact={'ideation_supersession': evidence}))
        self.assertEqual(task(out, tid)['deferred_namespace']['proposal_submission'], proof)
        self.assertEqual(out['_engine']['deferred_proposals'][-1]['namespace'], evidence)
        self.assertEqual(out['questions'], state['questions'])
        self.assertEqual(out['_engine']['authorizations'], state['_engine']['authorizations'])
        self.assertEqual(original, original_before)
        self.assertEqual(receipt, receipt_before)

    def test_rejected_submission_requires_exact_source_receipt_and_original_artifacts(self):
        for case in ('missing-receipt-ref', 'missing-command-ref', 'unsafe-command-path',
                     'wrong-task', 'wrong-run', 'wrong-generation', 'wrong-lease',
                     'wrong-command-type', 'wrong-command-schema', 'wrong-receipt-schema',
                     'accepted-receipt', 'wrong-worker', 'wrong-command-hash',
                     'wrong-source-commit', 'wrong-source-blob', 'wrong-source-branch',
                     'wrong-receipt-path', 'wrong-receipt-branch', 'receipt-not-ancestor',
                     'artifact-not-ancestor', 'wrong-artifact-branch', 'foreign-artifact',
                     'missing-frozen-file', 'empty-frozen-file', 'missing-current-file'):
            with self.subTest(case=case):
                state, _, tid, command, api, original, receipt = rejected_submission()
                data = command['data']
                if case == 'missing-receipt-ref': data.pop('proposal_receipt_ref')
                if case == 'missing-command-ref': data.pop('proposal_submission_ref')
                if case == 'unsafe-command-path': data['proposal_submission_ref']['path'] += '/../x.json'
                if case == 'wrong-task': original['task_id'] = 'different-ideation'
                if case == 'wrong-run': original['run_id'] = 'different-run'
                if case == 'wrong-generation': original['generation'] += 1
                if case == 'wrong-lease': original['lease_token'] = 'different-owner'
                if case == 'wrong-command-type': original['type'] = 'complete'
                if case == 'wrong-command-schema': original['schema'] = 'unknown'
                if case == 'wrong-receipt-schema': receipt['schema'] = 'unknown'
                if case == 'accepted-receipt': receipt['status'] = 'accepted'
                if case == 'wrong-worker': receipt['worker_id'] = 'W1'
                if case == 'wrong-source-commit': receipt['source']['commit'] = '9' * 40
                if case == 'wrong-source-blob': receipt['source']['blob_sha'] = '9' * 40
                if case == 'wrong-source-branch': receipt['source']['branch'] = 'research/commands-w1'
                if case == 'wrong-receipt-path': data['proposal_receipt_ref']['path'] += '.copy'
                if case == 'wrong-receipt-branch': data['proposal_receipt_ref']['branch'] = 'main'
                if case == 'receipt-not-ancestor': api.comparisons['compare/' + RECEIPT_COMMIT + '...' + PIN] = {'status': 'diverged'}
                if case == 'artifact-not-ancestor': api.comparisons['compare/' + ARTIFACT_COMMIT + '...' + PIN] = {'status': 'behind'}
                if case == 'wrong-artifact-branch': original['data']['artifact']['branch'] = 'main'
                if case == 'foreign-artifact': original['data']['artifact']['report_path'] = 'lab/factory/proposals/epoch/other/PROPOSALS.md'
                if case == 'missing-frozen-file': api.texts.clear()
                if case == 'empty-frozen-file':
                    key = next(iter(api.texts)); api.texts[key] = (' ', 'a' * 40)
                if case == 'missing-current-file': api.trees[PIN]['tree'].pop(0)
                receipt['command_hash'] = 'bad' if case == 'wrong-command-hash' else digest(original)
                with self.assertRaises(Rejected): snapshot(api, state, command, PIN)


class PinnedFrontdeskAPI(AdminAPI):
    """Real front desk/reducer, fake immutable Git snapshots and atomic writes."""
    def __init__(self, state, facts, command, *, conflicts=0):
        aid = command['id'].removeprefix('frontdesk:')
        super().__init__({'schema': 'lab-frontdesk-authorization-v1', 'id': aid,
            'user_decision_ref': 'chat:actual-user-recovery',
            'user_words': 'Restore the already authorized portfolio work.',
            'command': deepcopy(command)})
        self.data[(COORD, POOL)] = deepcopy(state)
        self.data[('main', 'lab/factory/CONTROL.json')] = deepcopy(facts.control)
        self.data[('main', 'lab/factory/INBOX.json')] = {'seeds': list(facts.intake)}
        self.namespace = NamespaceAPI(namespace(state, state['approval_gate']['task_id'])['artifacts'])
        self.namespace.texts[(PACKET_REF['commit'], PACKET_REF['path'])] = ('Frozen bounded program', 'a' * 40)
        self.current = PIN
        self.pool_reads = []
        self.pool_writes = []
        self.head_reads = []
        self.conflicts = conflicts

    def head(self, branch):
        self.head_reads.append(branch)
        if branch != COORD: raise AssertionError('Unexpected head: ' + branch)
        return self.current

    def request(self, method, path, body=None):
        if path in {'git/ref/heads/main', 'git/commits/' + 'f' * 40,
                    'git/trees/' + 'd' * 40 + '?recursive=1'}:
            return super().request(method, path, body)
        return self.namespace.request(method, path, body)

    def json(self, ref, path):
        if path == POOL and ref in self.namespace.trees:
            self.pool_reads.append(ref)
            return deepcopy(self.data[(COORD, POOL)]), str(self.revisions[(COORD, POOL)])
        return super().json(ref, path)

    def read(self, ref, path):
        return self.namespace.read(ref, path)

    def put(self, branch, path, data, sha=None, message='', expected_head=None):
        if (branch, path) == (COORD, POOL):
            self.pool_writes.append(expected_head)
            if self.conflicts:
                self.conflicts -= 1
                previous = self.current
                self.current = ('9', '8', '7')[min(len(self.pool_writes) - 1, 2)] * 40
                self.namespace.trees[self.current] = deepcopy(self.namespace.trees[previous])
                late = blob('lab/factory/proposals/frozen-epoch/' + SOURCE_RUN + '/LATE.md', '9')
                if late not in self.namespace.trees[self.current]['tree']:
                    self.namespace.trees[self.current]['tree'].append(late)
                raise HTTPError('POOL', 409, 'Coordination snapshot changed', None, None)
            if expected_head is not None and expected_head != self.current:
                raise HTTPError('POOL', 409, 'Unexpected stale snapshot', None, None)
        return super().put(branch, path, data, sha, message)


class FrontdeskSupersessionTests(TestCase):
    def test_recorded_repair_pins_same_state_inventory_and_publication(self):
        state, facts, tid = stranded()
        command, _ = recovery(state, facts, tid)
        api = PinnedFrontdeskAPI(state, facts, command)
        receipts = run(api)
        self.assertEqual(receipts[0]['status'], 'accepted')
        self.assertEqual(api.pool_reads, [PIN])
        self.assertEqual(api.pool_writes, [PIN])
        out = api.data[(COORD, POOL)]
        self.assertEqual(task(out, tid)['status'], 'cancelled')
        self.assertEqual(task(out, tid)['deferred_namespace']['observed_commit'], PIN)
        self.assertEqual(out['questions'], state['questions'])

    def test_future_portfolio_uses_host_inventory_and_normal_authority(self):
        state, facts, tid = preparing()
        command, _ = authorization(state, facts, tid, evidence=False)
        api = PinnedFrontdeskAPI(state, facts, command)
        receipts = run(api)
        self.assertEqual(receipts[0]['status'], 'accepted')
        self.assertEqual(api.pool_writes, [PIN])
        out = api.data[(COORD, POOL)]
        self.assertEqual(task(out, tid)['status'], 'cancelled')
        self.assertEqual(out['_engine']['authorizations'][-1]['question_ids'], ['ar26'])
        self.assertIsNone(out['workers']['W2']['current_task'])

    def test_artifact_only_head_race_reloads_before_cancellation(self):
        state, facts, tid = stranded()
        command, _ = recovery(state, facts, tid)
        api = PinnedFrontdeskAPI(state, facts, command, conflicts=1)
        receipts = run(api)
        self.assertEqual(receipts[0]['status'], 'accepted')
        self.assertEqual(api.pool_reads, [PIN, '9' * 40])
        self.assertEqual(api.pool_writes, api.pool_reads)
        evidence = task(api.data[(COORD, POOL)], tid)['deferred_namespace']
        self.assertEqual(evidence['observed_commit'], '9' * 40)
        self.assertTrue(any(item['path'].endswith('/LATE.md') for item in evidence['artifacts']))
        self.assertEqual(api.data[(COORD, POOL)]['revision'], state['revision'] + 1)

    def test_accepted_state_survives_crash_before_external_receipt(self):
        state, facts, tid = stranded()
        command, _ = recovery(state, facts, tid)
        api = PinnedFrontdeskAPI(state, facts, command)
        api.crash_receipt_once = True
        with self.assertRaisesRegex(RuntimeError, 'Injected crash'): run(api)
        accepted = deepcopy(api.data[(COORD, POOL)])
        calls = deepcopy(api.namespace.calls)
        receipts = run(api)
        self.assertEqual(receipts[0]['status'], 'accepted')
        self.assertEqual(api.data[(COORD, POOL)], accepted)
        self.assertEqual(api.pool_writes, [PIN])
        self.assertEqual(api.namespace.calls, calls)
        self.assertEqual(run(api), [])

    def test_continuous_snapshot_contention_has_bounded_retries_and_no_false_receipt(self):
        state, facts, tid = stranded()
        command, _ = recovery(state, facts, tid)
        api = PinnedFrontdeskAPI(state, facts, command, conflicts=3)
        with self.assertRaises(HTTPError): run(api)
        self.assertEqual(len(api.pool_writes), 3)
        self.assertEqual(api.data[(COORD, POOL)], state)
        self.assertFalse(any(path.startswith('lab/factory/receipts/FRONT_DESK/')
                             for _, path in api.data))

    def test_flag_off_frontdesk_keeps_old_portfolio_semantics(self):
        state, facts, tid = preparing(enabled=False)
        command, _ = authorization(state, facts, tid, evidence=False)
        api = PinnedFrontdeskAPI(state, facts, command)
        receipts = run(api)
        self.assertEqual(receipts[0]['status'], 'accepted')
        self.assertEqual(api.head_reads, [])
        self.assertEqual(api.pool_writes, [None])
        self.assertEqual(task(api.data[(COORD, POOL)], tid), task(state, tid))
