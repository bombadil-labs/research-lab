"""Recovery of a real partial planner requires a pinned immutable inventory."""
from copy import deepcopy
from unittest import TestCase
from machine import Principal, Rejected, apply, replay, task, Facts
from planner_partial_host import snapshot
from test_planner_handoffs import claimed, initial, command, facts, CONTROL, TID, RUN, W2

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
