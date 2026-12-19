from copy import deepcopy
from unittest import TestCase
from unittest.mock import patch
from test_planner_handoffs import (claimed, stranded, initial, command, facts, task,
    apply, replay, Principal, Rejected, TID, RUN, W2, owned_command, FakeAPI, CONTROL, runner)

HEALTH=Principal('HEALTH','health')
AT='2026-11-17T03:00:00Z'
OBS={'empty_planner_namespace':{'task_id':TID,'run_id':RUN,'generation':1},
     'observed_commit':'a'*40}

def fence(s):
    c=command(s,'fence_empty_planner')
    c['data']={'source_run_id':RUN,'source_generation':1}
    return c

class EmptyPlanner(TestCase):
    def test_requeue_replay_and_stale_owner(self):
        s=claimed(); c=fence(s)
        out,r=apply(s,c,HEALTH,facts(AT,artifact=OBS))
        self.assertEqual(r['status'],'accepted')
        self.assertEqual(task(out,TID)['status'],'ready')
        self.assertEqual(task(out,TID)['attempt_history'][0]['run_id'],RUN)
        self.assertIsNone(out['workers']['W2']['current_task'])
        self.assertEqual(out['questions'],s['questions'])
        self.assertEqual(out['_engine']['outbox'],s['_engine']['outbox'])
        self.assertEqual(replay(initial(),out['_engine']['journal'],out['_engine']['contexts']),out)
        fresh=command(out,'claim',run_id='replacement')
        new,_=apply(out,fresh,W2,facts(AT,lease_token='new-token',command_ref={'method_policy_version':1}))
        self.assertEqual(task(new,TID)['owner']['method_policy_version'],1)
        for kind in ('heartbeat','enqueue','decision','complete'):
            with self.assertRaises(Rejected):
                apply(new,owned_command(new,kind),W2,facts(AT))
        self.assertEqual(apply(out,c,HEALTH,facts())[0],out)

    def test_fail_closed(self):
        for case in ('live','handoff','hold','wrong-generation','no-proof','worker','retry','publish'):
            with self.subTest(case=case):
                s=stranded() if case=='handoff' else claimed()
                c=fence(s); f=facts(AT,artifact=deepcopy(OBS)); p=HEALTH
                if case=='live': f=facts('2026-11-17T02:59:59Z',artifact=OBS)
                if case=='hold': s['_engine']['mode']='awaiting_approval'
                if case=='wrong-generation': c['data']['source_generation']=2
                if case=='no-proof': f=facts(AT)
                if case=='worker': p=W2
                if case=='retry': task(s,TID)['attempt']=3
                if case=='publish': task(s,TID)['kind']='publish'
                before=deepcopy(s)
                with self.assertRaises(Rejected): apply(s,c,p,f)
                self.assertEqual(s,before)

    def test_host_pinned_absence(self):
        s=claimed();api=FakeAPI(s)
        api.head=lambda branch:'a'*40
        source={'branch':'research/commands-health','commit':'b'*40,'path':'test'}
        with patch.object(api,'request',return_value=None) as request:
            f=runner.host_facts(api,fence(s),s,CONTROL,source)
            self.assertEqual(f.artifact,OBS)
            self.assertIn('ref='+'a'*40,request.call_args.args[1])
        with patch.object(api,'request',return_value=[{'name':'RESULT.json'}]):
            with self.assertRaises(Rejected): runner.host_facts(api,fence(s),s,CONTROL,source)

    def test_director_inventory_and_authority(self):
        from planner_partial_host import snapshot
        from unittest.mock import Mock
        s=claimed()
        c=fence(s)
        api=Mock()
        listing={'truncated':False,'tree':[]}
        api.request.return_value=listing
        self.assertEqual(snapshot(api,s,c,'a'*40),OBS)
        listing['truncated']=True
        with self.assertRaises(Rejected): snapshot(api,s,c,'a'*40)
        listing.update(truncated=False,tree=[{'path':f'lab/factory/decisions/{TID}/{RUN}/draft'}])
        with self.assertRaises(Rejected): snapshot(api,s,c,'a'*40)
        p=Principal('FRONT_DESK','front_desk','main:authorization')
        for branch,generation in [('main',2),('other',1),('main',1)]:
            f=facts(AT,artifact=OBS,command_ref={'branch':branch},
                    user_decision=dict(decision_ref='standing',task_id=TID,
                                       source_run_id=RUN,source_generation=generation))
            if generation!=1 or branch!='main':
                with self.assertRaises(Rejected): apply(s,c,p,f)
            else:
                out,r=apply(s,c,p,f)
                self.assertEqual(task(out,TID)['status'],'ready')
                self.assertEqual(replay(initial(),out['_engine']['journal'],out['_engine']['contexts']),out)
