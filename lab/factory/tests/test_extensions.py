import unittest
from dataclasses import replace
from test_engine import state,cmd,claim,finish,exhausted,FACT,W1,W2,REF
from machine import apply,Rejected

class ExtensionTests(unittest.TestCase):
    def planned(self):
        s=state();p=s['tasks'][3];p['kind']='plan';p['dedupe_key']='intake:q'
        return claim(s,'s')
    def child(self):
        return {'id':'next','kind':'research','question_id':'q','origin':'continuation',
                'lineage_reason':'First bounded test of user seed','task':'Test the exact proposition',
                'success':'Discriminating evidence','stop':'No justified test','dedupe_key':'next:q'}
    def test_first_intake_plan_can_make_real_work(self):
        s=self.planned();s,_=apply(s,cmd(s,'enqueue','s',{'tasks':[self.child()]}),W1,FACT)
        self.assertEqual(s['tasks'][-1]['depends_on'],['s'])
        with self.assertRaises(Rejected):claim(s,'next',W2)
    def test_round_cannot_be_forged(self):
        s=self.planned();child=self.child();child['round']=999
        with self.assertRaises(Rejected):apply(s,cmd(s,'enqueue','s',{'tasks':[child]}),W1,FACT)
    def test_review_increments_no_leverage_without_claiming_false_math(self):
        s=finish(claim(state()));rid=s['tasks'][-1]['id'];s=claim(s,rid,W2)
        artifact={'ref':REF,'target_commit':'a'*40,'scientific_verdict':'narrow','narrative_verdict':'faithful','decision_leverage':'none'}
        s=finish(s,rid,W2,replace(FACT,artifact=artifact))
        self.assertEqual(s['questions'][0]['consecutive_no_leverage'],1)
        self.assertEqual(s['tasks'][-1]['kind'],'synthesis')
    def test_paused_question_can_still_get_final_synthesis(self):
        s=state();s['questions'][0]['status']='paused';s=claim(s,'s')
        self.assertEqual(s['tasks'][3]['status'],'running')
    def test_stop_requires_immutable_decision(self):
        s=claim(state(),'s')
        with self.assertRaises(Rejected):apply(s,cmd(s,'decision','s',{'action':'stop'}),W1,FACT)
    def test_stop_retires_unstarted_science_not_history(self):
        s=claim(state(),'s');f=replace(FACT,artifact={'ref':REF})
        s,_=apply(s,cmd(s,'decision','s',{'action':'stop','artifact':REF}),W1,f)
        self.assertEqual(s['questions'][0]['status'],'stopped')
        self.assertEqual(s['tasks'][0]['status'],'cancelled')
        self.assertEqual(s['tasks'][3]['status'],'running')
    def test_unreviewed_parent_cannot_spawn(self):
        s=finish(claim(state()));s=claim(s,'s',W2);child=self.child();child.update(parent_task_ids=['a'],parent_result_commits=['a'*40])
        with self.assertRaises(Rejected):apply(s,cmd(s,'enqueue','s',{'tasks':[child]}),W2,FACT)

if __name__=='__main__':unittest.main(verbosity=2)
