"""Recovery of a real partial planner requires a pinned immutable inventory."""
from copy import deepcopy
from datetime import datetime
from unittest import TestCase
from unittest.mock import patch
from urllib.error import HTTPError
from machine import Principal, Rejected, apply, replay, task, Facts
from handoffs import PARTIAL_REPORT_POLICY
from planner_partial_host import snapshot
from test_planner_handoffs import claimed, initial, command, facts, ARTIFACT, CONTROL, SEEDS, TID, RUN, W2
import frontdesk
import runner

HEALTH=Principal('HEALTH','health')
FRONT=Principal('FRONT_DESK','front_desk','main:fixture')
WHEN='2026-11-17T04:00:00Z'
PIN='a'*40
PATH=f'lab/factory/decisions/{TID}/{RUN}/PLANNING-PROGRESS.md'
FILES=[{'path':PATH,'sha':'b'*40,'mode':'100644','type':'blob','size':90}]
OBS={'partial_planner_namespace':{'task_id':TID,'worker_id':'W2',
     'run_id':RUN,'generation':1,'branch':'research/project-coordination',
     'observed_commit':PIN,'artifacts':FILES}}


def recovery(s):
    c=command(s,'fence_partial_planner')
    c['data']={'source_run_id':RUN,'source_generation':1}
    return c


class PartialPlanner(TestCase):
    def test_fence_preserves_partial_files_and_replay(self):
        s=claimed();c=recovery(s)
        out,receipt=apply(s,c,HEALTH,facts(WHEN,artifact=deepcopy(OBS)))
        self.assertEqual(receipt['status'],'accepted')
        self.assertEqual(task(out,TID)['status'],'ready')
        self.assertIsNone(out['workers']['W2']['current_task'])
        self.assertEqual(task(out,TID)['partial_planner_recoveries'][0]['artifacts'],FILES)
        self.assertEqual(task(out,TID)['attempt_history'][0]['disposition'],'partial-planner-fenced')
        self.assertEqual(out['questions'],s['questions'])
        self.assertEqual(out['_engine']['outbox'],s['_engine']['outbox'])
        self.assertEqual(replay(initial(),out['_engine']['journal'],out['_engine']['contexts']),out)
        self.assertNotIn('fixture-token',str(receipt))
        new=command(out,'claim',run_id='new-planner-2026')
        continued,_=apply(out,new,W2,facts(WHEN,lease_token='replacement-token'))
        self.assertEqual(task(continued,TID)['owner']['run_id'],'new-planner-2026')
        self.assertEqual(task(continued,TID)['partial_planner_recoveries'][0]['artifacts'],FILES)
        with self.assertRaises(Rejected):
            apply(continued,command(continued,'fence_partial_planner'),HEALTH,facts(WHEN,artifact=OBS))

    def test_frontdesk_exact_decision_and_idempotence(self):
        s=claimed();c=recovery(s)
        decision={'task_id':TID,'source_run_id':RUN,'source_generation':1}
        f=facts(WHEN,artifact=deepcopy(OBS),user_decision=decision)
        out,r=apply(s,c,FRONT,f)
        self.assertEqual(r['status'],'accepted')
        self.assertEqual(apply(out,c,FRONT,facts())[1],r)
        bad=deepcopy(c);bad['id']='changed-id';bad['expected_revision']=out['revision']
        with self.assertRaises(Rejected):apply(out,bad,FRONT,f)
        with self.assertRaises(Rejected):
            apply(s,c,FRONT,facts(WHEN,artifact=OBS,user_decision={'task_id':TID}))

    def test_fail_closed_without_mutation(self):
        for case in ('live','hold','wrong-run','wrong-gen','no-artifact',
                     'wrong-sha','final','existing-child','accepted-handoff','wrong-role',
                     'budget','wrong-namespace','bad-method'):
            with self.subTest(case=case):
                s=claimed();c=recovery(s);p=HEALTH;a=deepcopy(OBS);at=WHEN
                if case=='live':at='2026-11-17T01:00:00Z'
                if case=='hold':s['_engine']['mode']='paused'
                if case=='wrong-run':c['data']['source_run_id']='another'
                if case=='wrong-gen':c['data']['source_generation']=2
                if case=='no-artifact':a={}
                if case=='wrong-sha':a['partial_planner_namespace']['artifacts'][0]['sha']='wrong'
                if case=='final':a['partial_planner_namespace']['artifacts'][0]['path']=PATH.replace('PLANNING-PROGRESS.md','RESULT.json')
                if case=='existing-child':s['tasks'].append({'id':'child', 'depends_on':[TID]})
                if case=='accepted-handoff':s['_engine']['journal'].append(
                    {'type':'enqueue','command':{'task_id':TID,'generation':1}})
                if case=='wrong-role':p=W2
                if case=='budget':task(s,TID)['attempt']=3
                if case=='wrong-namespace':a['partial_planner_namespace']['artifacts'][0]['path']='elsewhere'
                if case=='bad-method':task(s,TID)['kind']='research'
                old=deepcopy(s)
                with self.assertRaises(Rejected):apply(s,c,p,facts(at,artifact=a))
                self.assertEqual(s,old)

    def test_host_requires_complete_tree_and_no_final_artifacts(self):
        s=claimed();c=recovery(s)
        class API:
            def __init__(self,tree):self.tree=tree
            def request(self,method,path):
                if path!='git/trees/'+PIN+'?recursive=1':raise AssertionError(path)
                return {'truncated':False,'tree':self.tree}
        entries=[{'path':f'lab/factory/decisions/{TID}/{RUN}',
                  'type':'tree','mode':'040000'}]+deepcopy(FILES)
        self.assertEqual(snapshot(API(entries),s,c,PIN),OBS['partial_planner_namespace'])
        for altered in ([],entries+[dict(FILES[0])],
                        entries+[dict(FILES[0],path=PATH.replace('PLANNING-PROGRESS.md','RESULT.json'))],
                        entries+[dict(FILES[0],mode='120000')]):
            with self.assertRaises(Rejected):snapshot(API(altered),s,c,PIN)


REPORT = PATH.replace('PLANNING-PROGRESS.md', 'REPORT.md')
MOVED, AFTER = 'c' * 40, 'd' * 40


def report_initial():
    state = initial()
    task(state, TID).update(kind='synthesis', authored_by=['W3'],
        task='Preserve reviewed evidence and plan the next within-scope checkpoint.')
    return state


def report_claimed():
    state = report_initial()
    return apply(state, command(state, 'claim', run_id=RUN), W2,
                 facts('2026-11-17T00:00:00Z', lease_token='fixture-token'))[0]


class ReportAPI:
    """Same-head state and complete immutable namespace, including publication races."""
    def __init__(self, *, race=False, lose_receipt=False, crash_after_write=False):
        self.pool = report_claimed()
        self.pin = PIN
        self.trees = {PIN: {'truncated':False, 'tree':[
            {'path':REPORT.rsplit('/', 1)[0], 'type':'tree', 'mode':'040000'},
            dict(FILES[0], path=REPORT)]}}
        self.receipts, self.reads, self.writes = {}, [], []
        self.race, self.lose_receipt = race, lose_receipt
        self.crash_after_write = crash_after_write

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
            return deepcopy({'lab/factory/CONTROL.json':CONTROL,
                             'lab/factory/INBOX.json':{'seeds':list(SEEDS)}}[path]), 'f' * 40
        return deepcopy(self.receipts.get(path)), None

    def put(self, branch, path, body, sha=None, message=None, *, expected_head=None):
        assert branch == runner.COORD
        if path == runner.POOL:
            assert expected_head == self.pin
            if self.race:
                self.race = False
                self.pin = MOVED
                self.trees[MOVED] = deepcopy(self.trees[PIN])
                self.trees[MOVED]['tree'].append(dict(FILES[0],
                    path=REPORT.replace('REPORT.md', 'RESULT.json')))
                raise HTTPError('fixture', 409, 'result appeared before CAS', {}, None)
            self.pool = deepcopy(body)
            self.pin = AFTER
            self.writes.append((path, expected_head))
            if self.crash_after_write:
                self.crash_after_write = False
                raise RuntimeError('lost return after canonical write')
        else:
            if self.lose_receipt:
                self.lose_receipt = False
                raise RuntimeError('lost standalone receipt')
            self.receipts[path] = deepcopy(body)


def report_observation(api, c=None):
    return {'partial_planner_namespace':snapshot(
        api, api.pool, c or recovery(api.pool), api.pin)}


class ReportWithoutResult(TestCase):
    def test_report_only_recovery_preserves_draft_authorship_and_reclaims_fresh_namespace(self):
        api = ReportAPI(); state = api.pool; c = recovery(state)
        original = deepcopy(state)
        artifact = report_observation(api)
        self.assertEqual(artifact['partial_planner_namespace']['policy'], PARTIAL_REPORT_POLICY)
        out, receipt = apply(state, c, HEALTH, facts(WHEN, artifact=artifact))
        saved = task(out, TID)
        self.assertEqual(state, original)
        self.assertEqual(saved['status'], 'ready')
        self.assertEqual(saved['authored_by'], ['W2', 'W3'])
        self.assertEqual(saved['partial_planner_recoveries'][0]['artifacts'],
                         api.trees[PIN]['tree'][1:])
        self.assertEqual(saved['attempt_history'][-1]['run_id'], RUN)
        self.assertEqual(saved['attempt_history'][-1]['disposition'], 'partial-planner-fenced')
        self.assertNotIn('result', saved)
        self.assertEqual(out['questions'], state['questions'])
        self.assertEqual(out['_engine']['outbox'], state['_engine']['outbox'])
        self.assertIsNone(out['workers']['W2']['current_task'])
        self.assertEqual(len(out['tasks']), len(state['tasks']))
        self.assertEqual(replay(report_initial(), out['_engine']['journal'],
                                out['_engine']['contexts']), out)
        self.assertEqual(apply(out, c, HEALTH, facts())[1], receipt)
        self.assertNotIn('fixture-token', str(receipt))
        new = command(out, 'claim', run_id='fresh-continuation-run')
        continued, _ = apply(out, new, Principal('W1'),
                             facts(WHEN, lease_token='fresh-token'))
        self.assertEqual(task(continued, TID)['owner']['run_id'], 'fresh-continuation-run')
        self.assertGreater(task(continued, TID)['owner']['generation'], 1)
        self.assertEqual(task(continued, TID)['authored_by'], ['W2', 'W3'])
        old = command(continued, 'heartbeat', 'expired-original-owner')
        old.update(lease_token='fixture-token', generation=1)
        with self.assertRaises(Rejected): apply(continued, old, W2, facts(WHEN))
        reuse = command(out, 'claim', 'reuse-source-run', run_id=RUN)
        with self.assertRaisesRegex(Rejected, 'fresh run namespace'):
            apply(out, reuse, W2, facts(WHEN, lease_token='new-token'))
        # The eventual admitted handoff keeps source attribution, while credit
        # for this completion belongs to the new planner, never the rescuer.
        final = deepcopy(ARTIFACT)
        final.update(worker_id='W1', run_id='fresh-continuation-run', no_continuation=True)
        final['ref']['commit'] = 'e' * 40
        for key in ('report_path', 'result_path'):
            final['ref'][key] = final['ref'][key].replace(RUN, 'fresh-continuation-run')
        final['packet_paths'] = []
        finish = command(continued, 'decision', 'finish-recovered-planner')
        finish.update(lease_token='fresh-token', generation=task(continued, TID)['generation'])
        finish['data'] = {'action':'stop', 'finalize':True, 'artifact':deepcopy(final['ref'])}
        completed, _ = apply(continued, finish, Principal('W1'), facts(WHEN, artifact=final))
        self.assertEqual(task(completed, TID)['authored_by'], ['W1', 'W2', 'W3'])
        self.assertEqual(task(completed, TID)['partial_planner_recoveries'],
                         saved['partial_planner_recoveries'])
        self.assertEqual(replay(report_initial(), completed['_engine']['journal'],
                                completed['_engine']['contexts']), completed)

    def test_legacy_recovery_and_replay_do_not_gain_report_policy_or_new_claim_rules(self):
        state = claimed(); c = recovery(state)
        out, _ = apply(state, c, HEALTH, facts(WHEN, artifact=deepcopy(OBS)))
        self.assertEqual(task(out, TID)['authored_by'], [])
        new = command(out, 'claim', run_id=RUN)
        continued, _ = apply(out, new, W2, facts(WHEN, lease_token='replacement-token'))
        self.assertEqual(replay(initial(), continued['_engine']['journal'],
                                continued['_engine']['contexts']), continued)
        unversioned = report_observation(ReportAPI())
        unversioned['partial_planner_namespace'].pop('policy')
        with self.assertRaisesRegex(Rejected, 'Final planner artifact'):
            apply(state, c, HEALTH, facts(WHEN, artifact=unversioned))

    def test_result_alone_pair_nested_result_and_unknown_policy_still_reject(self):
        for case in ('result-only', 'pair', 'nested-result', 'accepted-handoff',
                     'unknown-policy', 'missing-report', 'command-attestation'):
            with self.subTest(case=case):
                api = ReportAPI(); state = api.pool; c = recovery(state)
                a = report_observation(api)
                observation = a['partial_planner_namespace']
                result = dict(FILES[0], path=REPORT.replace('REPORT.md', 'RESULT.json'))
                if case == 'result-only': observation['artifacts'] = [result]
                elif case == 'pair': observation['artifacts'].append(result)
                elif case == 'nested-result':
                    observation['artifacts'].append(dict(result, path=REPORT.replace('REPORT.md', 'nested/RESULT.json')))
                elif case == 'accepted-handoff':
                    state['_engine']['journal'].append({'type':'enqueue',
                        'command':{'task_id':TID, 'generation':1}})
                elif case == 'unknown-policy': observation['policy'] = 'unknown-v2'
                elif case == 'missing-report': observation['artifacts'] = deepcopy(FILES)
                else:
                    observation.pop('policy')
                    c['data']['policy'] = PARTIAL_REPORT_POLICY
                before = deepcopy(state)
                with self.assertRaises(Rejected): apply(state, c, HEALTH, facts(WHEN, artifact=a))
                self.assertEqual(state, before)

    def test_host_requires_complete_regular_inventory_and_preserves_every_blob(self):
        for case in ('result-only', 'pair', 'nested-result', 'truncated', 'symlink',
                     'duplicate', 'evidence-wait'):
            with self.subTest(case=case):
                api = ReportAPI(); c = recovery(api.pool); listing = api.trees[PIN]
                report = listing['tree'][1]
                result = dict(report, path=REPORT.replace('REPORT.md', 'RESULT.json'))
                if case == 'result-only': listing['tree'][1] = result
                elif case == 'pair': listing['tree'].append(result)
                elif case == 'nested-result': listing['tree'].append(dict(result, path=REPORT.replace('REPORT.md', 'nested/RESULT.json')))
                elif case == 'truncated': listing['truncated'] = True
                elif case == 'symlink': report['mode'] = '120000'
                elif case == 'duplicate': listing['tree'].append(deepcopy(report))
                else: c['type'] = 'wait_for_evidence'
                with self.assertRaises(Rejected): report_observation(api, c)
        api = ReportAPI(); api.trees[PIN]['tree'].extend(deepcopy(FILES))
        observed = report_observation(api)['partial_planner_namespace']
        self.assertEqual(observed['artifacts'], sorted(api.trees[PIN]['tree'][1:], key=lambda x:x['path']))

    def test_head_race_rechecks_new_final_file_before_worker_or_frontdesk_fence(self):
        for channel in ('health', 'frontdesk'):
            with self.subTest(channel=channel):
                api = ReportAPI(race=True); c = recovery(api.pool); before = deepcopy(api.pool)
                if channel == 'health':
                    with patch.object(runner, 'now', return_value=WHEN):
                        result = runner.process(api, c, 'HEALTH',
                            {'branch':'research/commands-health', 'commit':'f'*40, 'path':'command.json'},
                            {'enabled':True})
                else:
                    c['id'] = 'frontdesk:preserve-report'
                    with patch.object(frontdesk, 'datetime') as clock:
                        clock.now.return_value = datetime.fromisoformat(WHEN.replace('Z', '+00:00'))
                        result = frontdesk.admit(api, {'command':c, 'user_decision_ref':'actual-user-authority'},
                            'f'*40, 'authorization.json', 'e'*40)
                self.assertEqual(result['status'], 'rejected')
                self.assertIn('Final planner result', result['reason'])
                self.assertEqual(api.pool, before)
                self.assertEqual(api.writes, [])
                self.assertIn('git/trees/' + MOVED + '?recursive=1', api.reads)

    def test_lost_worker_receipt_recovers_embedded_acceptance_without_reading_namespace(self):
        api = ReportAPI(lose_receipt=True); c = recovery(api.pool)
        source = {'branch':'research/commands-health', 'commit':'f'*40, 'path':'command.json'}
        with patch.object(runner, 'now', return_value=WHEN):
            with self.assertRaisesRegex(RuntimeError, 'lost standalone'):
                runner.process(api, c, 'HEALTH', source, {'enabled':True})
            accepted = deepcopy(api.pool); api.reads = []
            result = runner.process(api, c, 'HEALTH', source, {'enabled':True})
        self.assertEqual(result['status'], 'accepted')
        self.assertEqual(api.pool, accepted)
        self.assertEqual(api.writes, [(runner.POOL, PIN)])
        self.assertEqual(api.reads, [])

    def test_frontdesk_exact_authorization_recovers_uncertain_canonical_write(self):
        api = ReportAPI(crash_after_write=True); c = recovery(api.pool)
        c['id'] = 'frontdesk:preserve-report'
        auth = {'command':c, 'user_decision_ref':'actual-user-authority'}
        with patch.object(frontdesk, 'datetime') as clock:
            clock.now.return_value = datetime.fromisoformat(WHEN.replace('Z', '+00:00'))
            with self.assertRaisesRegex(RuntimeError, 'after canonical write'):
                frontdesk.admit(api, auth, 'f'*40, 'authorization.json', 'e'*40)
            accepted = deepcopy(api.pool); api.reads = []
            result = frontdesk.admit(api, auth, 'f'*40, 'authorization.json', 'e'*40)
        self.assertEqual(result['status'], 'accepted')
        self.assertEqual(api.pool, accepted)
        self.assertEqual(task(api.pool, TID)['authored_by'], ['W2', 'W3'])
        self.assertEqual(api.writes, [(runner.POOL, PIN)])
        self.assertEqual(api.reads, [])
