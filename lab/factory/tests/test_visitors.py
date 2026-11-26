"""Visitor authority is granted by trusted configuration, never by command JSON."""
import unittest
from copy import deepcopy
from dataclasses import replace
from test_admission_v4 import initial, migrate, facts, cmd, principal, T0, T3, SHA
from machine import apply, replay, Rejected
from visitors import command_lanes

V='VISITOR-pilot-01'
R='review-1'
S='review-2'
TARGET=[{'method_id':'example','commit':SHA,'path':'methods.json','method_sha256':'b'*64}]

def review(tid):
    return {'id':tid,'kind':'review','question_id':'Q1','status':'ready',
            'target_commit':SHA,'target_methods':deepcopy(TARGET),'target_authors':['W2'],
            'depends_on':[],'resource_keys':['review:'+tid],'dedupe_key':tid,
            'attempt':0,'generation':0,'owner':None,'authored_by':[]}

def setup():
    st=migrate(initial()); st['tasks'] += [review(R),review(S)]
    f=facts(T0,token='visitor-token')
    g={'task_id':R,'target_commit':SHA,'target_methods':deepcopy(TARGET),
       'run_id':'visitor-run-1','provider':'openai','runtime_ref':{
           'adapter':'chatgpt-one-shot','automation_id':'new-automation','conversation_id':'new-conversation'}}
    g2={**deepcopy(g),'task_id':S,'run_id':'visitor-run-2','runtime_ref':{
           'adapter':'chatgpt-one-shot','automation_id':'new-automation-2','conversation_id':'new-conversation-2'}}
    f.control['visitor_policy']={'enabled':True,'max_concurrent':1,
        'assignments':{V:g,'VISITOR-pilot-02':g2},
        'resident_contexts':{w:'conversation-'+w for w in ('W1','W2','W3')},
        'review_exclusions':{tid:{'task_id':tid,'target_commit':SHA,'target_methods':deepcopy(TARGET),
                'excluded_residents':['W1','W2','W3'],'evidence_ref':'pinned-audit'} for tid in (R,S)}}
    return st,f

def command(st,typ='claim',cid='visitor-claim',tid=R,run='visitor-run-1',**kw):
    return cmd(st,typ,cid,task_id=tid,run_id=run,**kw)

def admit(st,f):
    return apply(st,command(st),principal(V),f)

class Visitors(unittest.TestCase):
    def test_registration_is_atomic_and_receipt_replays(self):
        st,f=setup()
        out,rc=admit(st,f)
        self.assertNotIn(V,st['workers'])
        self.assertEqual(out['workers'][V]['current_task'],R)
        self.assertEqual(out['workers'][V]['role'],'visitor')
        self.assertEqual(out['workers'][V]['grant']['run_id'],'visitor-run-1')
        self.assertEqual(rc['status'],'accepted')
        same,again=apply(out,command(st),principal(V),f)
        self.assertEqual(same,out);self.assertEqual(again,rc)
        rebuilt=replay(st,out['_engine']['journal'][len(st['_engine']['journal']):],
                       out['_engine']['contexts'])
        self.assertEqual(rebuilt,out)
    def test_no_grant_or_wrong_scope(self):
        st,f=setup()
        with self.assertRaises(Rejected): apply(st,command(st),principal('VISITOR-unknown'),f)
        with self.assertRaises(Rejected): apply(st,command(st,tid='R1'),principal(V),f)
        with self.assertRaises(Rejected): apply(st,command(st,tid=S),principal(V),f)
        with self.assertRaises(Rejected): apply(st,command(st,run='wrong'),principal(V),f)
        with self.assertRaises(Rejected): apply(st,command(st,'ideate'),principal(V),f)
        with self.assertRaises(Rejected): apply(st,command(st,'enqueue'),principal(V),f)
    def test_resident_conflicts_are_preserved(self):
        st,f=setup()
        for w in ('W1','W2','W3'):
            with self.assertRaisesRegex(Rejected,'resident independence'):
                apply(st,command(st),principal(w),f)
    def test_changed_target_or_incomplete_deadlock_denied(self):
        st,f=setup(); st['tasks'][1]['target_commit']='c'*40
        with self.assertRaises(Rejected): admit(st,f)
        st,f=setup(); f.control['visitor_policy']['review_exclusions'][R]['excluded_residents']=['W2']
        with self.assertRaises(Rejected): admit(st,f)
    def test_no_extra_concurrency_or_resident_runtime(self):
        st,f=setup();out,_=admit(st,f)
        with self.assertRaisesRegex(Rejected,'Visitor capacity'):
            apply(out,command(out,cid='visitor-2',tid=S,run='visitor-run-2'),principal('VISITOR-pilot-02'),f)
        st,f=setup(); f.control['visitor_policy']['assignments'][V]['runtime_ref']['automation_id']='automation-W1'
        with self.assertRaises(Rejected): admit(st,f)
        st,f=setup(); f.control['visitor_policy']['assignments'][V]['runtime_ref']['conversation_id']='conversation-W3'
        with self.assertRaises(Rejected): admit(st,f)
        st,f=setup(); f.control['visitor_policy']['assignments']['VISITOR-pilot-02']['runtime_ref']['conversation_id']='new-conversation'
        with self.assertRaises(Rejected): admit(st,f)
    def test_disabled_paused_and_stale(self):
        st,f=setup();f.control['visitor_policy']['enabled']=False
        with self.assertRaises(Rejected): admit(st,f)
        st,f=setup();st['_engine']['mode']='paused'
        with self.assertRaises(Rejected): admit(st,f)
        st,f=setup();c=command(st);c['expected_revision']-=1
        with self.assertRaises(Rejected): apply(st,c,principal(V),f)
    def test_interruption_retires_and_replacement_must_be_new(self):
        st,f=setup();out,rc=admit(st,f)
        gen=rc['response']['owner']['generation'];aid=rc['response']['attempt_id']
        c=command(out,'interrupt','visitor-interrupt',attempt_id=aid,generation=gen,
                  lease_token='visitor-token',data={'evidence_ref':'source-audit'})
        out,rc=apply(out,c,principal(V),f)
        self.assertEqual(out['workers'][V]['retired_at'],T0)
        self.assertIsNone(out['workers'][V]['current_task'])
        self.assertEqual(out['tasks'][1]['status'],'needs_recovery')
        with self.assertRaises(Rejected):
            apply(out,command(out,'speculate','retry'),principal(V),f)
    def test_completion_preserves_identity(self):
        st,f=setup();out,rc=admit(st,f)
        gen=rc['response']['owner']['generation'];aid=rc['response']['attempt_id']
        ref={'branch':'research/new-project-review','commit':'d'*40,'report_path':'report','result_path':'result'}
        art={'ref':ref,'task_id':R,'attempt_id':aid,'target_commit':SHA,
             'scientific_verdict':'correct-with-scope','narrative_verdict':'faithful',
             'evidence_class':'existing-evidence-review'}
        c=command(out,'complete','visitor-complete',attempt_id=aid,generation=gen,
                  lease_token='visitor-token',data={'artifact':ref})
        out,rc=apply(out,c,principal(V),replace(f,artifact=art))
        self.assertEqual(out['tasks'][1]['status'],'completed')
        self.assertIn(V,out['tasks'][1]['authored_by'])
        self.assertEqual(out['workers'][V]['retired_at'],T0)
        with self.assertRaises(Rejected): apply(out,command(out,cid='again',tid=S),principal(V),f)
    def test_lanes_only_trusted_registry(self):
        st,f=setup();lanes=command_lanes(f.control,{'research/commands-w1':'W1'})
        self.assertEqual(lanes['research/commands-visitor-pilot-01'],V)
        self.assertEqual(len(lanes),3)
