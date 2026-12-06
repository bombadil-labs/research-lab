"""Frozen stop recovery: real host validation/reducer, no live state or science."""
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys
from urllib.error import HTTPError
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
import frontdesk
import methods
import runner
import terminal_synthesis as terminal
from cartography_evals import no_change
from liveness_audit import inspect
from machine import Facts, Principal, Rejected, apply, bootstrap, digest, replay, task
from test_planner_handoffs import CONTROL as BASE_CONTROL

COORD, POOL = runner.COORD, runner.POOL
TID, QID, RUN = 'SYNTH-fixture', 'reviewed-question', 'W3-original-synthesis'
SOURCE, REVIEW, COMMIT, PIN, MOVED, MAIN, AFTER = [x * 40 for x in 'bcadef8']
PREFIX = f'lab/factory/decisions/{TID}/{RUN}/'
REF = dict(branch=COORD, commit=COMMIT, report_path=PREFIX+'REPORT.md',
           result_path=PREFIX+'RESULT.json', methods_path=PREFIX+'METHODS.json')
CLAIMED, WRITTEN, WHEN = ('2026-12-04T17:49:41Z', '2026-12-04T17:52:27Z',
                         '2026-12-06T06:00:00Z')
TOKEN = 'fixture-original-token'
W3, HEALTH = Principal('W3'), Principal('HEALTH', 'health')
FRONT = Principal('FRONT_DESK', 'front_desk', 'main:exact-authorization')
CONTROL = {**deepcopy(BASE_CONTROL), 'planner_publication_policy': 'atomic-finalize-v1',
           'operational_recovery': {'enabled': True, 'policy': terminal.RECOVERY_POLICY}}
SEEDS = ({'id': QID, 'intent': 'research', 'original_words': 'One bounded review and synthesis.'},)


def facts(at=WHEN, **kw):
    return Facts(at, deepcopy(CONTROL), deepcopy(SEEDS), **kw)


def initial():
    old = dict(schema='research-worker-pool-v2', revision=0, status='ready',
        questions=[dict(id=QID, status='ready', round=1, research_units_consumed=1)],
        tasks=[
            dict(id='SOURCE', kind='research', question_id=QID, status='completed',
                 owner=None, authored_by=['W1'], contributor_exclusions=['W2'],
                 result=dict(commit=SOURCE, review_status='correct-with-scope'),
                 completed_at='2026-12-04T16:00:00Z'),
            dict(id='REVIEW', kind='review', question_id=QID, status='completed',
                 owner=None, target_task='SOURCE', target_commit=SOURCE,
                 target_authors=['W1', 'W2'], authored_by=['VISITOR-fixture'],
                 result=dict(commit=REVIEW, target_commit=SOURCE,
                             scientific_verdict='correct-with-scope', narrative_verdict='faithful'),
                 completed_at='2026-12-04T17:00:00Z'),
            dict(id=TID, kind='synthesis', question_id=QID, status='ready',
                 origin='review-complete', dedupe_key='synthesis-fixture',
                 depends_on=['REVIEW'], resource_keys=['publication'],
                 owner=None, attempt=0, generation=0, authored_by=[])],
        workers={w: {'current_task': None} for w in ['W1', 'W2', 'W3', 'HEALTH']})
    s = bootstrap(old, {'fixture': True})
    s['_engine']['attempt_mode'] = 'v4'
    s['approval_gate'] = {'status': 'approved'}
    return s


def claimed():
    s = initial()
    c = dict(schema='lab-command-v1', id='original-claim', type='claim',
             task_id=TID, run_id=RUN, expected_revision=0, data={})
    return apply(s, c, W3, facts(CLAIMED, lease_token=TOKEN,
                 command_ref={'method_policy_version': 2}))[0]


def command(s, cid='recover-terminal-fixture'):
    return dict(schema='lab-command-v1', id=cid, type='recover_terminal_synthesis',
                task_id=TID, expected_revision=s['revision'],
                data=dict(version=1, source_run_id=RUN, source_generation=1, artifact=deepcopy(REF)))


def approval(c):
    return dict(task_id=TID, source_run_id=RUN, source_generation=1,
                recovery_command_hash=digest(c['data']))


def result():
    return dict(schema='research-factory-synthesis-result-v2', task_id=TID,
                question_id=QID, worker_id='W3', run_id=RUN,
                evidence_class='existing-evidence terminal synthesis',
                scientific_verdict='reported original scoped result', narrative_verdict='faithful',
                parent_task_ids=['SOURCE', 'REVIEW'], parent_result_commits=[SOURCE, REVIEW],
                decision=dict(action='stop', scope=QID, new_science_tasks=0,
                              reason='The exact independently reviewed bounded obligation is complete.'),
                no_continuation=True, new_research_agenda=False,
                experiments_performed=False, new_derivations_performed=False)


def methods_bundle():
    return dict(schema=methods.BUNDLE_SCHEMA, task_id=TID, question_id=QID,
                retrieval=dict(outcome='no-applicable-method', queries=['exact reviewed fixture'],
                               rationale='The bounded documentary stop introduces no new reusable method.',
                               catalog_ref=dict(repository=methods.REPO, commit='9'*40,
                                                path=methods.CATALOG_PATH)),
                methods=[], uses=[], assessments=[], cartography=no_change())


def blob(text):
    raw = text.encode('utf-8')
    return hashlib.sha1(('blob '+str(len(raw))).encode()+b'\0'+raw).hexdigest()


class API:
    """Immutable Git reads and actual same-head CAS/receipt persistence boundary."""
    def __init__(self, state=None):
        self.pool = deepcopy(state or claimed())
        self.pin = PIN
        self.control = deepcopy(CONTROL)
        self.files = {REF['report_path']: '# Original synthesis\nExisting reviewed evidence.\n',
                      REF['result_path']: json.dumps(result()),
                      REF['methods_path']: json.dumps(methods_bundle())}
        self.trees = {}
        self.rebuild()
        self.metadata = dict(sha=COMMIT,
            author=dict(name='Original author', email='author@example.invalid', date=WRITTEN),
            committer=dict(name='Original committer', email='committer@example.invalid', date=WRITTEN))
        self.comparison = 'ahead'
        self.reads, self.writes, self.receipts = [], [], {}
        self.race = False
        self.crash_receipt = False
        self.auth = None

    def rebuild(self):
        tree = [{'path': PREFIX.rstrip('/'), 'type': 'tree', 'mode': '040000'}]
        tree += [dict(path=p, type='blob', mode='100644', sha=blob(t), size=len(t.encode()))
                 for p, t in sorted(self.files.items())]
        self.trees = {ref: dict(truncated=False, tree=deepcopy(tree)) for ref in (COMMIT, PIN, MOVED, AFTER)}

    def update(self, name, value):
        self.files[PREFIX+name] = value if isinstance(value, str) else json.dumps(value)
        self.rebuild()

    def head(self, branch):
        assert branch == COORD
        self.reads.append(('head', branch))
        return self.pin

    def request(self, method, path, body=None):
        assert method == 'GET'
        self.reads.append(('request', path))
        if path.startswith('compare/'):
            return {'status': self.comparison}
        if path == 'git/commits/'+COMMIT:
            return deepcopy(self.metadata)
        if path.startswith('git/trees/') and path.endswith('?recursive=1'):
            key = path[len('git/trees/'):].split('?')[0]
            if key == '7'*40 and self.auth:
                return {'truncated': False, 'tree': [dict(path=frontdesk.PREFIX+self.auth['id']+'.json',
                        type='blob', mode='100644', sha='6'*40)]}
            return deepcopy(self.trees[key])
        if path == 'git/ref/heads/main':
            return {'object': {'sha': MAIN}}
        if path == 'git/commits/'+MAIN:
            return {'tree': {'sha': '7'*40}}
        raise AssertionError(path)

    def read(self, ref, path):
        self.reads.append(('read', ref, path))
        assert ref == COMMIT
        text = self.files.get(path)
        return text, blob(text) if text is not None else None

    def json(self, ref, path):
        self.reads.append(('json', ref, path))
        if path == POOL:
            assert ref in {COORD, self.pin}
            return deepcopy(self.pool), 'pool-blob'
        if ref == 'main':
            values = {'lab/factory/CONTROL.json': self.control,
                      'lab/factory/INBOX.json': {'seeds': SEEDS},
                      methods.CONCEPT_PATH: {'schema': 'research-concepts-v1', 'concepts': []}}
            return deepcopy(values.get(path)), '5'*40
        if ref == COMMIT:
            text, sha = self.read(ref, path)
            return json.loads(text) if text else None, sha
        if ref == '9'*40 and path == methods.CATALOG_PATH:
            return {'schema': methods.CATALOG_SCHEMA}, '4'*40
        if ref == MAIN and self.auth and path == frontdesk.PREFIX+self.auth['id']+'.json':
            return deepcopy(self.auth), '6'*40
        return deepcopy(self.receipts.get(path)), 'receipt-blob' if path in self.receipts else None

    def put(self, branch, path, body, sha=None, message=None, *, expected_head=None):
        assert branch == COORD
        if path == POOL:
            assert expected_head == self.pin
            if self.race:
                self.race = False
                self.pin = MOVED
                self.trees[MOVED]['tree'][-1]['sha'] = '0'*40
                raise HTTPError('fixture', 409, 'head moved', {}, None)
            self.writes.append((path, expected_head))
            self.pool = deepcopy(body)
            self.pin = AFTER
        else:
            if self.crash_receipt:
                self.crash_receipt = False
                raise RuntimeError('fixture crash after canonical write')
            self.receipts[path] = deepcopy(body)
            self.writes.append((path, expected_head))


def verified(state=None):
    s = state or claimed()
    api = API(s)
    c = command(s)
    return s, c, terminal.capture(api, s, c, PIN)


class TerminalSynthesis(unittest.TestCase):
    def test_original_evidence_stop_is_atomic_credited_and_replayable(self):
        s, c, artifact = verified()
        before = deepcopy(s)
        out, receipt = apply(s, c, HEALTH, facts(artifact=artifact))
        self.assertEqual(receipt['status'], 'accepted')
        completed = task(out, TID)
        self.assertEqual(completed['status'], 'completed')
        self.assertEqual(completed['authored_by'], ['W3'])
        self.assertEqual(completed['result']['commit'], COMMIT)
        self.assertTrue(completed['result']['methods_validated'])
        self.assertTrue(completed['result']['method_cartography_validated'])
        self.assertIsNone(out['workers']['W3']['current_task'])
        self.assertEqual(out['questions'][0]['status'], 'stopped')
        self.assertEqual(out['questions'][0]['round'], 1)
        self.assertEqual(out['questions'][0]['research_units_consumed'], 1)
        self.assertEqual(out['tasks'][:2], s['tasks'][:2])
        self.assertEqual(len(out['tasks']), 3)
        self.assertEqual(out['_engine']['outbox'], s['_engine']['outbox'])
        audit = completed['terminal_synthesis_recovery']
        self.assertEqual(audit['source_claim_id'], 'original-claim')
        self.assertEqual(audit['source_commit']['committer']['date'], WRITTEN)
        self.assertEqual(audit['observed_commit'], PIN)
        self.assertEqual(audit['recovered_by'], 'HEALTH')
        self.assertNotIn('source_handoff_id', audit)
        self.assertEqual(completed['attempt_history'][-1]['disposition'], 'terminal-synthesis-recovered')
        self.assertNotIn(TOKEN, json.dumps(receipt))
        self.assertEqual(s, before)
        self.assertEqual(replay(initial(), out['_engine']['journal'], out['_engine']['contexts']), out)
        self.assertEqual(apply(out, c, HEALTH, facts())[1], receipt)
        c2 = command(out, 'another-recovery')
        with self.assertRaises(Rejected):
            apply(out, c2, HEALTH, facts(artifact=artifact))

    def test_original_owner_can_recover_without_reusing_expired_lease(self):
        s, c, a = verified()
        out, receipt = apply(s, c, W3, facts(artifact=a))
        self.assertEqual(receipt['response']['credited_worker'], 'W3')
        self.assertEqual(task(out, TID)['terminal_synthesis_recovery']['recovered_by'], 'W3')
        for key, value in [('lease_token', TOKEN), ('generation', 1), ('run_id', RUN), ('attempt_id', 'fake')]:
            bad = deepcopy(c); bad[key] = value
            with self.subTest(key=key), self.assertRaises(Rejected):
                apply(s, bad, W3, facts(artifact=a))

    def test_frontdesk_exact_authorization_and_standing_policy_boundaries(self):
        s, c, a = verified()
        f = facts(artifact=a, user_decision=approval(c))
        f.control['operational_recovery']['enabled'] = False
        self.assertEqual(apply(s, c, FRONT, f)[1]['status'], 'accepted')
        for bad in (None, {}, dict(approval(c), recovery_command_hash='incorrect'),
                    dict(approval(c), source_run_id='another-run')):
            with self.subTest(approval=bad), self.assertRaises(Rejected):
                apply(s, c, FRONT, facts(artifact=a, user_decision=bad))
        for who in (HEALTH, W3):
            for bad_policy in ({}, {'enabled': False, 'policy': terminal.RECOVERY_POLICY},
                               {'enabled': True, 'policy': 'unrecognized'}):
                f = facts(artifact=a); f.control['operational_recovery'] = bad_policy
                with self.subTest(who=who.worker, policy=bad_policy), self.assertRaises(Rejected):
                    apply(s, c, who, f)
        for who in (Principal('W1'), Principal('W2'), Principal('W3', 'health'),
                    Principal('HEALTH'), Principal('VISITOR-fixture')):
            with self.subTest(who=who), self.assertRaises(Rejected):
                apply(s, c, who, facts(artifact=a))

    def test_expiry_and_silence_are_both_required(self):
        s, c, a = verified()
        for stamp in ('2026-12-04T18:49:41Z', '2026-12-04T20:49:40Z'):
            with self.subTest(stamp=stamp), self.assertRaises(Rejected):
                apply(s, c, HEALTH, facts(stamp, artifact=a))
        self.assertEqual(apply(s, c, HEALTH, facts('2026-12-04T20:49:41Z', artifact=a))[1]['status'], 'accepted')
        task(s, TID)['owner']['lease_expires_at'] = '2026-12-07T00:00:00Z'
        with self.assertRaises(Rejected):
            apply(s, c, HEALTH, facts(artifact=a))

    def test_newer_or_other_question_obligations_cannot_be_cancelled(self):
        for status in ('ready', 'blocked', 'running', 'needs_recovery'):
            s, c, a = verified()
            s['tasks'].append(dict(id='newer-work', kind='research', question_id=QID,
                                  status=status, depends_on=[]))
            before = deepcopy(s)
            with self.subTest(status=status), self.assertRaisesRegex(Rejected, 'Other unfinished'):
                apply(s, c, HEALTH, facts(artifact=a))
            self.assertEqual(s, before)
        s, c, a = verified()
        s['tasks'].append(dict(id='unrelated-ready', kind='research', question_id='another',
                              status='ready', depends_on=[]))
        s['questions'].append(dict(id='another', status='ready', round=4))
        out, _ = apply(s, c, HEALTH, facts(artifact=a))
        self.assertEqual(out['tasks'][-1], s['tasks'][-1])
        self.assertEqual(out['questions'][-1], s['questions'][-1])

    def test_legacy_publication_owner_prevents_atomic_finalization(self):
        s, c, a = verified()
        s['tasks'].append(dict(id='legacy', kind='publish', question_id='another',
                              status='running', owner={'worker_id': 'W2'}, resource_keys=['publication']))
        with self.assertRaisesRegex(Rejected, 'Legacy publisher busy'):
            apply(s, c, HEALTH, facts(artifact=a))

    def test_reducer_rejections_are_pure(self):
        cases = {
            'disabled': lambda s,c,a,f: f.control.update(enabled=False),
            'mode': lambda s,c,a,f: s['_engine'].update(mode='paused'),
            'approval': lambda s,c,a,f: s.update(approval_gate={'status':'awaiting_approval'}),
            'ideating': lambda s,c,a,f: s.update(approval_gate={'status':'ideating'}),
            'v3': lambda s,c,a,f: s['_engine'].pop('attempt_mode'),
            'revision': lambda s,c,a,f: c.update(expected_revision=0),
            'version': lambda s,c,a,f: c['data'].update(version=True),
            'extra-action': lambda s,c,a,f: c['data'].update(action='stop'),
            'run': lambda s,c,a,f: c['data'].update(source_run_id='wrong'),
            'generation': lambda s,c,a,f: c['data'].update(source_generation=2),
            'bool-generation': lambda s,c,a,f: c['data'].update(source_generation=True),
            'kind': lambda s,c,a,f: task(s,TID).update(kind='plan'),
            'existing-result': lambda s,c,a,f: task(s,TID).update(result={'commit':COMMIT}),
            'competing-attempt': lambda s,c,a,f: task(s,TID).update(attempts_v4=[{'id':'other'}]),
            'winner': lambda s,c,a,f: task(s,TID).update(winning_attempt_id='other'),
            'slot': lambda s,c,a,f: s['workers']['W3'].update(current_task=None),
            'stopped-question': lambda s,c,a,f: s['questions'][0].update(status='stopped'),
            'claim-receipt': lambda s,c,a,f: s['_engine']['receipts'].pop('original-claim'),
            'claim-token': lambda s,c,a,f: s['_engine']['receipts']['original-claim']['response']['owner'].update(token='different'),
            'claim-time': lambda s,c,a,f: s['_engine']['journal'][0].update(recorded_at=WHEN),
            'descendant': lambda s,c,a,f: s['tasks'].append({'id':'descendant','depends_on':[TID]}),
            'later-decision': lambda s,c,a,f: s['questions'][0].update(decisions=[{'at':WRITTEN,'action':'renew'}]),
            'unknown-decision-time': lambda s,c,a,f: s['questions'][0].update(decisions=[{'action':'renew'}]),
            'handoff': lambda s,c,a,f: s['_engine']['journal'].append({'type':'decision','command':{'task_id':TID,'generation':1}}),
            'verified-identity': lambda s,c,a,f: a.pop('planner_identity_verified'),
            'methods': lambda s,c,a,f: a.pop('methods_validated'),
            'cartography': lambda s,c,a,f: a.pop('method_cartography_validated'),
            'evidence': lambda s,c,a,f: a.pop('terminal_synthesis_recovery'),
            'evidence-lineage': lambda s,c,a,f: a['terminal_synthesis_recovery'].update(lineage=[]),
            'evidence-source': lambda s,c,a,f: a['terminal_synthesis_recovery'].update(source_claim_id='other'),
            'evidence-head': lambda s,c,a,f: a['terminal_synthesis_recovery'].update(observed_commit='main'),
            'evidence-stop': lambda s,c,a,f: a['terminal_synthesis_recovery']['decision'].update(action='renew'),
        }
        for name, mutate in cases.items():
            s, c, a = verified(); f = facts(artifact=a)
            mutate(s, c, a, f); before = deepcopy(s)
            with self.subTest(case=name), self.assertRaises(Rejected):
                apply(s, c, HEALTH, f)
            self.assertEqual(s, before)

    def test_host_requires_exact_frozen_stop_and_pairwise_parent_lineage(self):
        changes = {
            'renew': lambda r: r['decision'].update(action='renew'),
            'scope': lambda r: r['decision'].update(scope='another'),
            'science': lambda r: r['decision'].update(new_science_tasks=1),
            'bool-budget': lambda r: r['decision'].update(new_science_tasks=False),
            'no-stop': lambda r: r.update(no_continuation=False),
            'agenda': lambda r: r.update(new_research_agenda=True),
            'experiment': lambda r: r.update(experiments_performed=True),
            'derivation': lambda r: r.update(new_derivations_performed=True),
            'worker': lambda r: r.update(worker_id='W1'),
            'run': lambda r: r.update(run_id='new-run'),
            'swapped-commits': lambda r: r.update(parent_result_commits=[REVIEW, SOURCE]),
            'missing-parent': lambda r: r.update(parent_task_ids=['REVIEW'], parent_result_commits=[REVIEW]),
            'duplicate-parent': lambda r: r.update(parent_task_ids=['REVIEW','REVIEW']),
            'extra-parent': lambda r: r['parent_task_ids'].append('UNRELATED'),
        }
        for name, mutate in changes.items():
            s = claimed(); c = command(s); api = API(s); r = result()
            mutate(r); api.update('RESULT.json', r)
            with self.subTest(case=name), self.assertRaises(Rejected):
                terminal.capture(api, s, c, PIN)
        for field in ('no_continuation', 'new_research_agenda', 'experiments_performed', 'new_derivations_performed'):
            api = API(); r = result(); r.pop(field); api.update('RESULT.json', r)
            with self.subTest(missing=field), self.assertRaises(Rejected):
                terminal.capture(api, api.pool, command(api.pool), PIN)

    def test_host_requires_exact_completed_independent_review(self):
        for case in ('unfinished-source','unfinished-review','self-review','design-author',
                     'target-commit','result-target','review-status','different-question'):
            s = claimed(); c = command(s); review = task(s,'REVIEW'); source = task(s,'SOURCE')
            if case=='unfinished-source': source['status']='needs_recovery'
            if case=='unfinished-review': review['status']='needs_recovery'
            if case=='self-review': review['authored_by']=['W1']
            if case=='design-author': review['authored_by']=['W2']
            if case=='target-commit': review['target_commit']='0'*40
            if case=='result-target': review['result']['target_commit']='0'*40
            if case=='review-status': source['result']['review_status']='unreviewed'
            if case=='different-question': review['question_id']='another'
            with self.subTest(case=case), self.assertRaises(Rejected):
                terminal.capture(API(s), s, c, PIN)

    def test_host_verifies_original_bytes_inventory_ancestry_and_commit_window(self):
        for case in ('changed','truncated','duplicate','symlink','extra','missing-root','missing-result',
                     'omitted-methods','bad-blob','non-ancestor','before-claim','after-lease','invalid-time',
                     'naive-time','missing-attribution','wrong-commit'):
            s = claimed(); c = command(s); api = API(s)
            entries = api.trees[PIN]['tree']
            if case=='changed': entries[-1]['sha']='0'*40
            if case=='truncated': api.trees[PIN]['truncated']=True
            if case=='duplicate': entries.append(deepcopy(entries[-1]))
            if case=='symlink': entries[-1]['mode']='120000'
            if case=='extra': entries.append(dict(entries[-1], path=PREFIX+'NOTES.md'))
            if case=='missing-root': entries.pop(0)
            if case=='missing-result': api.files.pop(REF['result_path']); api.rebuild()
            if case=='omitted-methods': c['data']['artifact'].pop('methods_path')
            if case=='bad-blob':
                for ref in (COMMIT,PIN): api.trees[ref]['tree'][-1]['sha']='0'*40
            if case=='non-ancestor': api.comparison='diverged'
            if case=='before-claim': api.metadata['committer']['date']='2026-12-04T16:00:00Z'
            if case=='after-lease': api.metadata['committer']['date']='2026-12-04T20:00:00Z'
            if case=='invalid-time': api.metadata['committer']['date']='not-a-date'
            if case=='naive-time': api.metadata['committer']['date']='2026-12-04T17:52:00'
            if case=='missing-attribution': api.metadata['author'].pop('email')
            if case=='wrong-commit': api.metadata['sha']='0'*40
            with self.subTest(case=case), self.assertRaises(Rejected):
                terminal.capture(api, s, c, PIN)
            self.assertEqual(api.writes, [])

    def test_admitted_method_policy_is_preserved(self):
        for missing in ('methods', 'cartography'):
            s = claimed(); c = command(s); api = API(s)
            if missing=='methods':
                api.files.pop(REF['methods_path']); api.rebuild()
                c['data']['artifact'].pop('methods_path')
            else:
                body = methods_bundle(); body.pop('cartography'); api.update('METHODS.json', body)
            with self.subTest(missing=missing), self.assertRaises(Rejected):
                terminal.capture(api, s, c, PIN)

    def test_audit_only_names_a_candidate_and_never_claims_artifacts_exist(self):
        s = claimed(); before = deepcopy(s)
        audit = inspect(s, WHEN)
        item = next(x for x in audit['issues'] if x['code']=='expired-admission')
        self.assertEqual(item['terminal_recovery_candidate'], 'recover_terminal_synthesis')
        self.assertTrue(audit['observation_only'])
        self.assertNotIn('artifact', item)
        self.assertNotIn(TOKEN, json.dumps(audit))
        young = inspect(s, '2026-12-04T19:30:00Z')
        self.assertNotIn('terminal_recovery_candidate', young['issues'][0])
        self.assertEqual(s, before)


class HostIntegration(unittest.TestCase):
    def test_runner_checks_original_bytes_at_state_head_and_reconstructs_receipt_after_crash(self):
        api = API(); c = command(api.pool)
        runner.validate_command_envelope(c, c['id'])
        source = dict(branch='research/commands-health', commit='3'*40, path='fixture.json')
        api.crash_receipt = True
        with patch.object(runner, 'now', return_value=WHEN):
            with self.assertRaisesRegex(RuntimeError, 'after canonical write'):
                runner.process(api, c, 'HEALTH', source, {'enabled':True})
            self.assertEqual(task(api.pool,TID)['status'], 'completed')
            self.assertEqual(api.writes, [(POOL,PIN)])
            api.reads = []
            receipt = runner.process(api, c, 'HEALTH', source, {'enabled':True})
        self.assertEqual(receipt['status'], 'accepted')
        self.assertEqual(sum(path==POOL for path,_ in api.writes), 1)
        self.assertFalse(any(r[0] in {'request','read'} for r in api.reads))
        self.assertEqual(len(api.pool['questions'][0]['decisions']), 1)
        self.assertNotIn(TOKEN, json.dumps(receipt))

    def test_runner_head_race_reverifies_files_and_does_not_blindly_publish(self):
        api = API(); c = command(api.pool); before=deepcopy(api.pool); api.race=True
        with patch.object(runner, 'now', return_value=WHEN):
            receipt = runner.process(api, c, 'HEALTH',
                dict(branch='research/commands-health',commit='3'*40,path='fixture.json'), {'enabled':True})
        self.assertEqual(receipt['status'], 'rejected')
        self.assertIn('bytes changed', receipt['reason'])
        self.assertEqual(api.pool,before)
        self.assertIn(('json',PIN,POOL),api.reads)
        self.assertIn(('json',MOVED,POOL),api.reads)
        self.assertIn(('request','git/trees/'+MOVED+'?recursive=1'),api.reads)
        self.assertFalse(any(path==POOL for path,_ in api.writes))

    def authorization(self,api):
        c=command(api.pool,'frontdesk:recover-fixture')
        return dict(schema='lab-frontdesk-authorization-v1',id='recover-fixture',
                    user_words='Recover the preserved terminal synthesis.',
                    user_decision_ref='chat:actual-user-authority',command=c)

    def test_frontdesk_actual_main_record_and_embedded_receipt_replay(self):
        api=API();api.auth=self.authorization(api);api.crash_receipt=True
        # frontdesk's native clock is replaced, not canonical event timestamps.
        class Clock:
            @staticmethod
            def now(tz): return datetime.fromisoformat(WHEN.replace('Z','+00:00'))
        with patch.object(frontdesk,'datetime',Clock):
            with self.assertRaisesRegex(RuntimeError,'after canonical write'):
                frontdesk.run(api)
            self.assertEqual(task(api.pool,TID)['status'],'completed')
            api.reads=[]
            receipts=frontdesk.run(api)
        self.assertEqual(receipts[0]['status'],'accepted')
        self.assertEqual(sum(path==POOL for path,_ in api.writes),1)
        self.assertFalse(any(r[0]=='read' for r in api.reads))
        self.assertFalse(any(r[:2]==('request','git/commits/'+COMMIT) for r in api.reads))
        self.assertNotIn(TOKEN,json.dumps(receipts))

    def test_frontdesk_head_race_uses_new_state_and_inventory(self):
        api=API();api.auth=self.authorization(api);api.race=True
        before=deepcopy(api.pool)
        receipts=frontdesk.run(api)
        self.assertEqual(receipts[0]['status'],'rejected')
        self.assertIn('bytes changed',receipts[0]['reason'])
        self.assertEqual(api.pool,before)
        self.assertIn(('json',PIN,POOL),api.reads)
        self.assertIn(('json',MOVED,POOL),api.reads)
        self.assertFalse(any(path==POOL for path,_ in api.writes))


if __name__ == '__main__':
    unittest.main(verbosity=2)
