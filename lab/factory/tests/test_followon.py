import unittest
from dataclasses import replace
from copy import deepcopy
from machine import Principal, Facts, Rejected, apply, exhaustible
from test_engine import state, cmd, CONTROL, NOW, SEED, REF

HUMAN = Principal('FRONT_DESK', 'front_desk', 'main:lab/factory/authorizations/a.json')
WORKER = Principal('W2', 'worker', 'research/commands-w2:x')
COMMIT = '9c6e2eb8d7260a444b433e507b314e48f93469a5'
SYNTHESIS = 'c' * 40
REVIEW = 'd' * 40
OPTION = {'id':'IG26-B','question_id':'residual-memory-closure',
          'domain':'finite-state processes','question':'What minimal residual memory preserves prediction?',
          'first_test':'Exact ECA54 two-step futures at fixed compression budget',
          'stop':'No better than restored microstate or known causal-state observation.'}

def approved_A():
    s = state()
    for q in s['questions']:
        if q['id']=='q': q['id']='gluing-adequacy'
    for t in s['tasks']:
        if t.get('question_id')=='q': t['question_id']='gluing-adequacy'
    s['_engine']['authorizations'] = [
       {'proposal_commit':COMMIT,'option_ids':['IG26-A'],'question_ids':['gluing-adequacy']}]
    s['approval_gate'] = {'status':'approved','proposal_commit':COMMIT,
       'proposed_ids':['IG26-A','IG26-B','IG26-C'],'approved_ids':['IG26-A'],
       'options':[{'id':'IG26-A','question_id':'gluing-adequacy'},OPTION,
                  {'id':'IG26-C','question_id':'source-response-cancellation'}]}
    return s

def facts(decision=None):
    return Facts(NOW, CONTROL, (dict(SEED,id='gluing-adequacy'),),
                 user_decision=decision, command_ref={'branch':'main','commit':'a'*40})

def arm(s, option='IG26-B'):
    decision={'decision_ref':'chat:explicit-user-request','proposal_commit':COMMIT,'option_ids':[option]}
    event=cmd(s,'arm_followon',data={'proposal_commit':COMMIT,'option_id':option,
                                    'after_question_id':'gluing-adequacy'})
    return apply(s,event,HUMAN,facts(decision))

def close_A(s):
    for t in s['tasks']:
        t['status']='completed'; t['owner']=None
        t['result']={'commit':'a'*40,'report_path':'lab/work/REPORT.md',
                     'result_path':'lab/work/RESULT.json'}
    s['questions'][0]['status']='stopped'
    s['tasks'][3]['kind']='synthesis'
    s['tasks'][3]['result']={'commit':SYNTHESIS,'no_continuation':True,
                              'report_path':'lab/decisions/REPORT.md',
                              'result_path':'lab/decisions/RESULT.json'}
    s['tasks'][2]['kind']='review'
    s['tasks'][2]['result']={'commit':REVIEW,'target_commit':'a'*40,
                              'scientific_verdict':'narrow','narrative_verdict':'faithful'}
    return s

def activate(s):
    event=cmd(s,'activate_followon',data={'option_id':'IG26-B'})
    return apply(s,event,WORKER,facts())


class ConditionalFollowonTests(unittest.TestCase):
    def test_arm_does_not_start_b(self):
        s=approved_A();out,receipt=arm(s)
        self.assertEqual(receipt['status'],'accepted')
        self.assertEqual(out['_engine']['deferred_followons'][0]['status'],'armed')
        self.assertFalse(any(q['id']=='residual-memory-closure' for q in out['questions']))
        self.assertEqual([t['status'] for t in out['tasks']], [t['status'] for t in s['tasks']])
    def test_arm_requires_real_frontdesk(self):
        s=approved_A();data={'proposal_commit':COMMIT,'option_id':'IG26-B','after_question_id':'gluing-adequacy'}
        with self.assertRaises(Rejected):
            apply(s,cmd(s,'arm_followon',data=data),WORKER,facts({'decision_ref':'fake','proposal_commit':COMMIT,'option_ids':['IG26-B']}))
    def test_proposal_id_must_match_user_selection(self):
        s=approved_A()
        with self.assertRaises(Rejected): arm(s,'IG26-C')
    def test_no_early_activation(self):
        s,_=arm(approved_A())
        with self.assertRaises(Rejected): activate(s)
    def test_no_exhaustion_before_followon(self):
        s,_=arm(close_A(approved_A()))
        with self.assertRaises(Rejected): exhaustible(s,facts())
    def test_completion_can_be_negative_and_still_activates(self):
        s,_=arm(approved_A());s=close_A(s)
        out,receipt=activate(s)
        self.assertEqual(receipt['response']['status'],'activated')
        self.assertEqual(out['questions'][-1]['id'],'residual-memory-closure')
        plan=out['tasks'][-1]
        self.assertEqual(plan['kind'],'plan')
        self.assertEqual(plan['status'],'ready')
        self.assertEqual(plan['prerequisite_handoff']['terminal_synthesis_commit'],SYNTHESIS)
        self.assertIn('A→B',plan['task'])
        self.assertEqual(out['_engine']['deferred_followons'][0]['status'],'activated')
        self.assertEqual(out['_engine']['authorizations'][-1]['question_ids'],['residual-memory-closure'])
        self.assertNotIn('source-response-cancellation', [q['id'] for q in out['questions']])
    def test_requires_review(self):
        s,_=arm(approved_A());s=close_A(s);s['tasks'][2]['kind']='research'
        with self.assertRaises(Rejected):activate(s)
    def test_requires_terminal_synthesis(self):
        s,_=arm(approved_A());s=close_A(s);s['tasks'][3]['result']['no_continuation']=False
        with self.assertRaises(Rejected):activate(s)
    def test_requires_closed_question(self):
        s,_=arm(approved_A());s=close_A(s);s['questions'][0]['status']='ready'
        with self.assertRaises(Rejected):activate(s)
    def test_does_not_skip_outstanding_work(self):
        s,_=arm(approved_A());s=close_A(s);s['tasks'][1]['status']='running'
        with self.assertRaises(Rejected):activate(s)
    def test_no_double_activation(self):
        s,_=arm(approved_A());s=close_A(s);s,_=activate(s)
        with self.assertRaises(Rejected):activate(s)
    def test_idempotent_arm_retry(self):
        s=approved_A()
        decision={'decision_ref':'chat:explicit-user-request','proposal_commit':COMMIT,'option_ids':['IG26-B']}
        event=cmd(s,'arm_followon',data={'proposal_commit':COMMIT,'option_id':'IG26-B','after_question_id':'gluing-adequacy'})
        t,r=apply(s,event,HUMAN,facts(decision))
        u,r2=apply(t,event,HUMAN,facts(decision))
        self.assertEqual(t,u);self.assertEqual(r,r2)

if __name__=='__main__':
    unittest.main(verbosity=2)
