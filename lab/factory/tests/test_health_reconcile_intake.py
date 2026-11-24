"""Regression tests for approval-hold reconciliation and explicit user intake."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engine'))
from machine import bootstrap,apply,Principal,Facts,Rejected

NOW='2026-11-23T23:40:00Z'
CONTROL={'enabled':True,'budgets':{'max_active_questions':4,'max_running_tasks':3,
           'max_concurrent_research_tasks':2,'max_execution_retries':2,'lease_minutes':90}}

def pool():
    seed={'schema':'research-worker-pool-v2','revision':84,
          'status':'awaiting_approval','weekly_review_due_at':'2026-11-21T22:50:00Z',
          'tasks':[],'questions':[],
          'workers':{k:{'current_task':None} for k in ['W1','W2','W3','HEALTH']},
          'approval_gate':{'status':'awaiting_approval','proposed_ids':['IG26-C','IG26-E'],
                           'suspended_worker_ids':['W1','W2','W3']}}
    return bootstrap(seed,{'branch':'research/project-coordination','blob':'test'})

def facts(user=None):
    return Facts(now=NOW,control=CONTROL,user_decision=user,lease_token='token-1',
                 command_ref={'branch':'main','path':'test.json'})

def cmd(kind,rev,**data):
    return {'schema':'lab-command-v1','id':'test-'+kind,
            'type':kind,'expected_revision':rev,'data':data}

class ReconciliationIntakeTests(unittest.TestCase):
    def test_due_health_task_is_real_and_deduplicated(self):
        s=pool()
        s,r=apply(s,cmd('open_reconcile',84),Principal('HEALTH','health'),facts())
        self.assertEqual(r['status'],'accepted')
        t=s['tasks'][0]
        self.assertEqual(t['kind'],'reconcile')
        self.assertEqual(t['status'],'ready')
        self.assertEqual(s['_engine']['mode'],'awaiting_approval')
        with self.assertRaises(Rejected):
            apply(s,{'schema':'lab-command-v1','id':'again','type':'open_reconcile',
                     'expected_revision':85,'data':{}},Principal('HEALTH','health'),facts())
        with self.assertRaises(Rejected):
            apply(pool(),cmd('open_reconcile',84),Principal('W1','worker'),facts())

    def test_not_due_cannot_open_reconcile(self):
        s=pool();s['weekly_review_due_at']='2026-11-30T00:00:00Z'
        with self.assertRaises(Rejected):
            apply(s,cmd('open_reconcile',84),Principal('HEALTH','health'),facts())

    def test_explicit_intake_preserves_unapproved_old_options(self):
        s=pool()
        data={'question_id':'lift-multiplicity','domain':'finite dynamical systems',
              'question':'Can iterated lift / scale operators produce independent constraints?',
              'first_test':'Exhaustive finite tests with comparison controls',
              'stop':'Stop if only ordinary difference rank is recovered'}
        decision={'decision_ref':'user:2026-11-23','question_id':'lift-multiplicity'}
        s,r=apply(s,cmd('authorize_intake',84,**data),
                  Principal('FRONT_DESK','front_desk','main:test'),facts(decision))
        self.assertEqual(r['status'],'accepted')
        self.assertEqual(s['_engine']['mode'],'running')
        self.assertEqual(s['approval_gate']['status'],'superseded-by-explicit-intake')
        self.assertEqual(s['approval_gate']['proposed_ids'],['IG26-C','IG26-E'])
        self.assertEqual(len(s['tasks']),1)
        self.assertEqual(s['tasks'][0]['origin'],'user-explicit-intake')
        self.assertEqual(s['_engine']['outbox'][0]['kind'],'ResumeGateSuspendedWorkers')

    def test_worker_cannot_authorize_intake(self):
        with self.assertRaises(Rejected):
            apply(pool(),cmd('authorize_intake',84,question_id='x',question='x',
                  first_test='x',stop='x',domain='x'),
                  Principal('W1','worker'),facts({'decision_ref':'x','question_id':'x'}))

    def test_adapter_observation_is_not_delivery_proof(self):
        s=pool()
        s['_engine']['outbox'].append({'id':'old:0','kind':'NotifyProposal',
                                       'payload':{},'status':'pending'})
        s,r=apply(s,cmd('effect_receipt',84,effect_id='old:0',
                    status='reported-success',receipt_ref='adapter:123'),
                  Principal('HEALTH','health'),facts())
        effect=s['_engine']['outbox'][0]
        self.assertEqual(effect['status'],'reported')
        self.assertNotIn('resolution_ref',effect)
        self.assertEqual(effect['observations'][0]['trust'],
                         'reported by chat adapter; not verified by GitHub host')

if __name__=='__main__':unittest.main()
