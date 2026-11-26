"""Fresh-context provenance must come from trusted main, never a claim payload."""
from copy import deepcopy
import unittest
from machine import Rejected
from repository_identity import CANONICAL_REPOSITORY
from runner import host_facts
from test_adapter import FakeAPI
from test_visitors import swarm_setup
from visitor_host import verify_spawn


class SpawnAPI(FakeAPI):
    def __init__(self):
        super().__init__()
        self.state,self.facts=swarm_setup()
        self.worker='VISITOR-swarm-01'
        self.grant=self.facts.control['visitor_policy']['assignments'][self.worker]
        self.runtime=self.grant['runtime_ref']
        self.runtime['spawn_ref']['repository']=CANONICAL_REPOSITORY
        self.ref=self.runtime['spawn_ref']
        self.reachable=True
        self.observed={'schema':'lab-visitor-spawn-observation-v1','provider':'openai',
                       'recorded_by':'FRONT_DESK','tool':'collaboration.spawn_agent',
                       'parent_task':'/root','fresh_context':True,'recorded_at':self.facts.now,
                       'request':{'task_name':'test_visitor_1','fork_turns':'none'},
                       'response':{'task_name':self.runtime['task_name']},
                       'worker_id':self.worker,
                       **{k:self.grant[k] for k in ('task_id','run_id','target_commit')}}

    def request(self,method,path,body=None):
        if method=='GET' and path=='compare/'+self.ref['commit']+'...main':
            return {'status':'ahead' if self.reachable else 'diverged'}
        raise AssertionError((method,path))

    def json(self,ref,path):
        if (ref,path)==(self.ref['commit'],self.ref['path']):
            return deepcopy(self.observed),'e'*40
        return super().json(ref,path)


class VisitorHostTests(unittest.TestCase):
    def test_actual_host_reads_exact_main_observation(self):
        api=SpawnAPI()
        command={'type':'claim','task_id':api.grant['task_id'],'run_id':api.grant['run_id']}
        facts=host_facts(api,command,api.state,api.facts.control,
                         {'branch':'research/commands-visitor-swarm-01'})
        self.assertTrue(facts.visitor_runtime['verified'])
        self.assertEqual(facts.visitor_runtime['spawn_ref'],api.ref)
        self.assertEqual(facts.visitor_runtime['task_name'],'/root/test_visitor_1')

    def test_untrusted_commit_and_payload_override_rejected(self):
        api=SpawnAPI();api.reachable=False
        command={'type':'claim','data':{'visitor_runtime':{'verified':True}}}
        with self.assertRaisesRegex(Rejected,'trusted main'):
            host_facts(api,command,api.state,api.facts.control,
                       {'branch':'research/commands-visitor-swarm-01'})

    def test_wrong_context_identity_scope_or_time_rejected(self):
        changes=[('fresh_context',False),('worker_id','W1'),('run_id','another'),
                 ('task_id','another'),('target_commit','f'*40),
                 ('recorded_at','2099-01-01T00:00:00Z'),('recorded_at',None),
                 ('recorded_at','invalid'),('parent_task','/root/resident'),
                 ('recorded_by','W1'),('tool','invented')]
        for key,value in changes:
            with self.subTest(key=key,value=value):
                api=SpawnAPI();api.observed[key]=value
                with self.assertRaises(Rejected):
                    verify_spawn(api,api.facts.control,api.worker,api.facts.now)
        for key,value in [('fork_turns','all'),('task_name','not_the_returned_name')]:
            api=SpawnAPI();api.observed['request'][key]=value
            with self.assertRaises(Rejected):
                verify_spawn(api,api.facts.control,api.worker,api.facts.now)

    def test_missing_or_noncanonical_reference_rejected(self):
        for field,value in [('repository','other/repo'),('path','lab/factory/commands/x.json')]:
            api=SpawnAPI();api.ref[field]=value
            with self.assertRaises(Rejected):
                verify_spawn(api,api.facts.control,api.worker,api.facts.now)
        api=SpawnAPI();api.observed=None
        with self.assertRaises(Rejected):
            verify_spawn(api,api.facts.control,api.worker,api.facts.now)

    def test_malformed_observation_is_rejected_without_crashing_gateway(self):
        for field in ('request','response'):
            api=SpawnAPI();api.observed[field]=['malformed']
            with self.assertRaisesRegex(Rejected,'Malformed visitor spawn'):
                verify_spawn(api,api.facts.control,api.worker,api.facts.now)

    def test_registered_owner_does_not_need_new_spawn_read(self):
        api=SpawnAPI();api.observed=None
        api.state['workers'][api.worker]={'role':'visitor','grant':api.grant}
        facts=host_facts(api,{'type':'heartbeat'},api.state,api.facts.control,
                         {'branch':'research/commands-visitor-swarm-01'})
        self.assertIsNone(facts.visitor_runtime)


if __name__=='__main__':unittest.main()
