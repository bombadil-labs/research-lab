import copy
import unittest
from frontdesk import run,PREFIX,COORD,POOL
from machine import Rejected
from test_adapter import FakeAPI
from test_engine import state,waiting

class AdminAPI(FakeAPI):
    def __init__(self,auth):
        super().__init__();self.auth=auth;self.path=PREFIX+auth['id']+'.json'
    def request(self,method,path,body=None):
        if path=='git/ref/heads/main':return {'object':{'sha':'f'*40}}
        if path=='git/commits/'+'f'*40:return {'tree':{'sha':'d'*40}}
        if path=='git/trees/'+'d'*40+'?recursive=1':return {'truncated':False,'tree':[{'path':self.path,'type':'blob','mode':'100644','sha':'e'*40}]}
        raise RuntimeError('Unexpected request: '+path)
    def json(self,ref,path):
        if ref=='f'*40 and path==self.path:return copy.deepcopy(self.auth),'e'*40
        return super().json(ref,path)

def authorization():
    return {'schema':'lab-frontdesk-authorization-v1','id':'pause-test',
            'user_decision_ref':'chat:actual-user-message','user_words':'Pause the lab',
            'command':{'schema':'lab-command-v1','id':'frontdesk:pause-test','type':'pause','expected_revision':7,'data':{}}}

class FrontdeskTests(unittest.TestCase):
    def test_actual_main_authorization_admitted(self):
        a=AdminAPI(authorization());r=run(a);self.assertEqual(r[0]['status'],'accepted');self.assertEqual(a.data[(COORD,POOL)]['_engine']['mode'],'paused')
    def test_missing_user_context_fails_closed(self):
        x=authorization();x.pop('user_words');a=AdminAPI(x)
        with self.assertRaises(Rejected):run(a)
        self.assertEqual(a.data[(COORD,POOL)]['_engine']['mode'],'running')
    def test_same_authorization_does_not_execute_twice(self):
        a=AdminAPI(authorization());run(a);revision=a.data[(COORD,POOL)]['revision'];r=run(a)
        self.assertEqual(r,[]);self.assertEqual(a.data[(COORD,POOL)]['revision'],revision)
    def test_conditional_option_is_bound_from_immutable_frontdesk_record(self):
        from test_followon import approved_A, COMMIT
        a=AdminAPI({'schema':'lab-frontdesk-authorization-v1','id':'arm-b-test',
            'user_decision_ref':'chat:explicit-myks-authorization',
            'user_words':'Approve B only after A completes',
            'command':{'schema':'lab-command-v1','id':'frontdesk:arm-b-test',
                'type':'arm_followon','expected_revision':7,
                'data':{'proposal_commit':COMMIT,'option_id':'IG26-B',
                        'after_question_id':'gluing-adequacy'}}})
        a.data[(COORD,POOL)] = approved_A()
        r=run(a)
        self.assertEqual(r[0]['status'],'accepted')
        self.assertEqual(a.data[(COORD,POOL)]['_engine']['deferred_followons'][0]['status'],'armed')
        self.assertNotIn('residual-memory-closure',[q['id'] for q in a.data[(COORD,POOL)]['questions']])

    def test_worker_science_command_not_admin_operation(self):
        x=authorization();x['command']['type']='claim';a=AdminAPI(x)
        with self.assertRaises(Rejected):run(a)

if __name__=='__main__':unittest.main(verbosity=2)
