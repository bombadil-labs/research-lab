import unittest, tempfile, threading, json
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from datetime import timedelta
from pathlib import Path
from helpers import Harness,seed,task,bundle,reference,TOKENS,NOW
from lab_runtime.common import Rejected,Conflict,Unauthorized,Principal,digest,canonical
from lab_runtime.storage import MemoryCAS,SQLiteCAS,GitContentsCAS,UncertainWrite,document
from lab_runtime.service import replay
from lab_runtime.engine import reduce

class AdmissionTests(unittest.TestCase):
    def test_claim_records_owner_immediately(self):
        h=Harness();o=h.claim();self.assertEqual(o['worker_id'],'W1');self.assertEqual(h.state()['tasks']['a']['status'],'running')
    def test_no_untrusted_principal_field(self):
        h=Harness()
        with self.assertRaises(Rejected):h.service.handle(TOKENS['W1'],{'id':'x','type':'ClaimTask','expected_revision':0,'data':{},'actor':'front_desk'})
    def test_bad_token(self):
        with self.assertRaises(Unauthorized):Harness().service.state('bad')
    def test_mode_gate_blocks_claim(self):
        for mode in ['ideating','awaiting_approval','paused']:
            s=seed();s['mode']=mode
            with self.assertRaises(Rejected):Harness(s).claim()
    def test_disabled_blocks_claim(self):
        s=seed();s['enabled']=False
        with self.assertRaises(Rejected):Harness(s).claim()
    def test_health_cannot_claim_research(self):
        with self.assertRaises(Rejected):Harness().claim(who='H')
    def test_review_author_cannot_review(self):
        h=Harness();h.claim();h.finish();rid=next(t['id'] for t in h.state()['tasks'].values() if t['kind']=='review')
        with self.assertRaises(Rejected):h.claim(rid,'W1')
        h.claim(rid,'W2')
    def test_complete_queues_review_and_projection_atomically(self):
        h=Harness();h.claim();h.finish();doc,_=h.store.load()
        self.assertEqual(doc['state']['tasks']['a']['result']['review_status'],'pending')
        self.assertEqual(sum(t['kind']=='review' for t in doc['state']['tasks'].values()),1)
        self.assertEqual(doc['outbox'][0]['kind'],'ProjectKnowledgeBundle')
        self.assertEqual(doc['outbox'][0]['status'],'pending')
    def test_review_then_synthesis(self):
        h=Harness();h.claim();h.finish();r=next(t['id'] for t in h.state()['tasks'].values() if t['kind']=='review')
        h.claim(r,'W2');h.finish(r,'W2',n=2)
        self.assertEqual(h.state()['tasks']['a']['result']['review_status'],'narrow')
        self.assertIn(r+'-synthesis',h.state()['tasks'])
    def test_same_worker_no_overlap(self):
        h=Harness();h.claim()
        with self.assertRaises(Rejected):h.claim('b')
    def test_capacity_reserves_third_for_review_or_synthesis(self):
        h=Harness();h.claim('a','W1');h.claim('b','W2')
        with self.assertRaises(Rejected):h.claim('c','W3')
        h.claim('s','W3')
    def test_publication_lock(self):
        h=Harness();h.claim('s','W1')
        with self.assertRaises(Rejected):h.claim('p','W2')
    def test_dependencies(self):
        s=seed();s['tasks']['b']['depends_on']=['a']
        with self.assertRaises(Rejected):Harness(s).claim('b')
    def test_changed_review_target(self):
        h=Harness();h.claim();h.finish();doc,_=h.store.load();r=next(t for t in doc['state']['tasks'].values() if t['kind']=='review')
        r['target_artifact']=reference(99);h.store=MemoryCAS(doc);h.service.store=h.store
        with self.assertRaises(Rejected):h.claim(r['id'],'W2')
    def test_fallow_and_budget_guards(self):
        for field,value in [('status','fallow'),('units_started',6),('no_leverage_streak',2)]:
            s=seed();s['questions']['q'][field]=value
            with self.assertRaises(Rejected):Harness(s).claim()
    def test_heartbeat_only_owner(self):
        h=Harness();o=h.claim();d={'task_id':'a','token':o['token'],'generation':o['generation']}
        with self.assertRaises(Rejected):h.send('Heartbeat',d,'W2')
        h.time+=timedelta(minutes=30);h.send('Heartbeat',d)
        self.assertNotEqual(o['lease_expires_at'],h.state()['tasks']['a']['owner']['lease_expires_at'])
    def test_expiry_is_not_stealable(self):
        h=Harness();h.claim();h.time+=timedelta(minutes=91)
        with self.assertRaises(Rejected):h.claim('a','W2')
        with self.assertRaises(Rejected):h.finish()
    def test_lost_generation_cannot_finish(self):
        h=Harness();o=h.claim()
        with self.assertRaises(Rejected):h.send('Heartbeat',{'task_id':'a','token':o['token'],'generation':99})
    def test_expired_plus_verified_terminal_can_retry(self):
        h=Harness();h.claim();h.time+=timedelta(minutes=91)
        h.runs['receipt']={'task_id':'a','run_id':'run-a','status':'failed'}
        h.send('RequeueFailed',{'task_id':'a','terminal_receipt_id':'receipt'},'H')
        o=h.claim('a','W2');self.assertEqual(o['generation'],3)
    def test_no_terminal_receipt_no_retry(self):
        h=Harness();h.claim();h.time+=timedelta(minutes=91)
        with self.assertRaises(Rejected):h.send('RequeueFailed',{'task_id':'a','terminal_receipt_id':'made-up'},'H')
    def test_unknown_or_live_run_not_requeued(self):
        for status in ['in_progress','unknown','completed']:
            h=Harness();h.claim();h.time+=timedelta(minutes=91);h.runs['x']={'task_id':'a','run_id':'run-a','status':status}
            with self.assertRaises(Rejected):h.send('RequeueFailed',{'task_id':'a','terminal_receipt_id':'x'},'H')
    def test_artifact_must_match_current_run(self):
        h=Harness();o=h.claim();r=reference(1);h.artifacts.add(r,{'schema':'lab-task-result-v1','task_id':'a','run_id':'other','summary':'x','outcome':'pass'})
        with self.assertRaises(Rejected):h.send('CompleteTask',{'task_id':'a','token':o['token'],'generation':1,'artifact':r})
    def test_untyped_scientific_completion_rejected(self):
        h=Harness();o=h.claim();r=reference(1);h.artifacts.add(r,{'schema':'lab-task-result-v1','task_id':'a','run_id':'run-a','summary':'x','outcome':'pass'})
        with self.assertRaises(Rejected):h.send('CompleteTask',{'task_id':'a','token':o['token'],'generation':1,'artifact':r})
    def test_findings_producer_cannot_impersonate(self):
        h=Harness();o=h.claim();r=reference(1);br=reference(2);h.artifacts.add(r,{'schema':'lab-task-result-v1','task_id':'a','run_id':'run-a','summary':'x','outcome':'pass'});h.artifacts.add(br,bundle('W2',r))
        with self.assertRaises(Rejected):h.send('CompleteTask',{'task_id':'a','token':o['token'],'generation':1,'artifact':r,'bundle':br})
    def test_completed_work_is_not_proved(self):
        h=Harness();h.claim();h.finish();self.assertNotIn('proven',canonical(h.state()))
    def test_health_never_resumes_gate(self):
        s=seed();s['mode']='awaiting_approval';h=Harness(s);h.send('RecordHealth',{'health':'healthy'},'H');self.assertEqual(h.state()['mode'],'awaiting_approval')
    def test_pause_canonical_completion_blocked(self):
        h=Harness();h.claim();h.decisions.rows['d']={'front_desk':'F','user_message_ref':'real-user-message','action':'pause'}
        h.send('PauseLab',{'decision_id':'d'},'F')
        with self.assertRaises(Rejected):h.finish()
    def test_worker_cannot_fake_human_decision(self):
        h=Harness();h.decisions.rows['d']={'front_desk':'F','user_message_ref':'m','action':'pause'}
        with self.assertRaises(Rejected):h.send('PauseLab',{'decision_id':'d','human':True})
    def test_replay_is_identical_and_has_no_external_reads(self):
        h=Harness();h.claim();h.finish();doc,_=h.store.load();h.artifacts.documents.clear()
        self.assertEqual(replay(doc)['state'],h.state())
    def test_replay_catches_tamper(self):
        h=Harness();h.claim();doc,_=h.store.load();doc['events'][0]['recorded_at']='2099-01-01T00:00:00Z'
        with self.assertRaises(Rejected):replay(doc)
    def test_duplicate_event_does_not_reexecute_effect(self):
        h=Harness();cmd={'id':'once','type':'ClaimTask','expected_revision':0,'data':{'task_id':'a','run_id':'run-a','token':'token-long-enough-0123456789'}}
        h.service.handle(TOKENS['W1'],cmd);r=h.service.handle(TOKENS['W1'],cmd)
        self.assertTrue(r['duplicate']);self.assertEqual(h.state()['revision'],1)
    def test_changed_retry_payload_or_actor_rejected(self):
        h=Harness();cmd={'id':'once','type':'ClaimTask','expected_revision':0,'data':{'task_id':'a','run_id':'run-a','token':'token-long-enough-0123456789'}}
        h.service.handle(TOKENS['W1'],cmd)
        with self.assertRaises(Rejected):h.service.handle(TOKENS['W2'],cmd)
        cmd['data']['task_id']='b'
        with self.assertRaises(Rejected):h.service.handle(TOKENS['W1'],cmd)
    def test_public_state_hides_tokens(self):
        h=Harness();o=h.claim();self.assertNotIn(o['token'],canonical(h.service.state(TOKENS['W2'])))
    def test_successful_negative_experiment_not_retry(self):
        h=Harness();h.claim();h.finish(outcome='fail');h.runs['r']={'task_id':'a','run_id':'run-a','status':'failed'}
        with self.assertRaises(Rejected):h.send('RequeueFailed',{'task_id':'a','terminal_receipt_id':'r'},'H')

class DurableStoreTests(unittest.TestCase):
    def test_reopen_and_replay(self):
        with tempfile.TemporaryDirectory() as d:
            store=SQLiteCAS(Path(d)/'s.db',document(seed()));h=Harness(store=store);h.claim();h.finish()
            again=SQLiteCAS(Path(d)/'s.db');doc,_=again.load();self.assertEqual(replay(doc)['event_count'],2)
    def test_two_competing_cas_writers_only_one_succeeds(self):
        with tempfile.TemporaryDirectory() as d:
            filename=Path(d)/'s.db';s=SQLiteCAS(filename,document(seed()));doc,v=s.load();barrier=threading.Barrier(2)
            def run(n):
                local=deepcopy(doc);local['test_writer']=n;barrier.wait()
                try:SQLiteCAS(filename).cas(v,local);return 'won'
                except Conflict:return 'lost'
            with ThreadPoolExecutor(max_workers=2) as ex:out=list(ex.map(run,[1,2]))
            self.assertEqual(sorted(out),['lost','won'])
    def test_failed_cas_leaves_no_event_or_effect(self):
        class FailStore(MemoryCAS):
            def cas(self,*a):raise Conflict('simulated stale write')
        h=Harness(store=FailStore(document(seed())))
        with self.assertRaises(Conflict):h.claim()
        doc,_=h.store.load();self.assertEqual(doc['events'],[]);self.assertEqual(doc['outbox'],[])
    def test_crash_after_commit_recovers_exact_event(self):
        class Uncertain(MemoryCAS):
            def cas(self,*args):super().cas(*args);raise UncertainWrite('lost response')
        h=Harness(store=Uncertain(document(seed())));h.claim();self.assertEqual(len(h.store.load()[0]['events']),1)
    def test_git_adapter_expected_sha_and_fixed_ref(self):
        import base64
        calls=[];raw=canonical(document(seed())).encode()
        def transport(method,url,payload):
            calls.append((method,url,payload))
            if method=='GET':return {'encoding':'base64','content':base64.b64encode(raw).decode(),'sha':'a'*40}
            if payload['sha']!='a'*40:raise Conflict('bad sha')
            return {'commit':{'sha':'b'*40}}
        g=GitContentsCAS('bombadil-labs/ym-frontier-lab','research/runtime-stage','lab/factory/RUNTIME.json','test-only',transport)
        doc,sha=g.load();g.cas(sha,doc);self.assertEqual(calls[1][2]['branch'],'research/runtime-stage')
        self.assertEqual(calls[1][2]['sha'],'a'*40)
        self.assertNotIn('test-only',canonical(calls))
    def test_git_adapter_does_not_write_main(self):
        with self.assertRaises(Rejected):GitContentsCAS('bombadil-labs/ym-frontier-lab','main','lab/factory/RUNTIME.json','x')

if __name__=='__main__':unittest.main(verbosity=2)
