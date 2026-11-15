import unittest,tempfile,subprocess,json
from pathlib import Path
from datetime import timedelta
from helpers import Harness,seed,reference,TOKENS
from lab_runtime.common import Rejected,canonical
from lab_runtime.artifacts import GitArtifacts
from lab_runtime.migration import import_pool
from lab_runtime.service import project_pending, replay
from lab_runtime.knowledge import KnowledgeGraph
import hashlib

class AdapterTests(unittest.TestCase):
    def test_real_git_commit_readback_and_path_safety(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);subprocess.run(['git','init','-q',d],check=True)
            subprocess.run(['git','-C',d,'config','user.email','test@example.invalid'],check=True)
            subprocess.run(['git','-C',d,'config','user.name','Test'],check=True)
            p=root/'lab/result.json';p.parent.mkdir();p.write_text('{"value":1}\n')
            (root/'link').symlink_to('/etc/passwd')
            subprocess.run(['git','-C',d,'add','.'],check=True);subprocess.run(['git','-C',d,'commit','-qm','fixture'],check=True)
            commit=subprocess.check_output(['git','-C',d,'rev-parse','HEAD'],text=True).strip()
            a=GitArtifacts({'owner/repo':d});r={'repository':'owner/repo','commit':commit,'path':'lab/result.json'}
            receipt=a.read(r);self.assertEqual(receipt['document'],{'value':1})
            p.write_text('{"value":999}')
            self.assertEqual(a.read(r)['document'],{'value':1})
            for path in ['../etc/passwd','/etc/passwd','link']:
                with self.assertRaises(Rejected):a.read({**r,'path':path})
            with self.assertRaises(Rejected):a.read({**r,'commit':'main'})
            with self.assertRaises(Rejected):a.read({**r,'repository':'other/repo'})
    def test_shadow_import_is_checkpoint_not_fabricated_events(self):
        control={'schema':'research-factory-control-v2','enabled':True,'workers':{'W1':'id1','W2':'id2'},
                 'budgets':{'max_running_tasks':3,'max_concurrent_research_tasks':2,'max_active_questions':4,
                            'lease_minutes':90,'max_execution_retries':2,'research_units_per_checkpoint_round':6}}
        pool={'schema':'research-worker-pool-v2','revision':7,'questions':[], 'tasks':[]}
        doc=import_pool(pool,control,reference(10,'lab/factory/POOL.json'))
        self.assertEqual(doc['events'],[]);self.assertEqual(doc['state']['source_checkpoint']['legacy_revision'],7)
        self.assertEqual(replay(doc)['event_count'],0)
    def test_shadow_import_rejects_hot_migration_and_hold(self):
        control={'schema':'research-factory-control-v2','enabled':True,'workers':{'W1':'id'},
                 'budgets':{'max_running_tasks':3,'max_concurrent_research_tasks':2,'max_active_questions':4,'lease_minutes':90,'max_execution_retries':2,'research_units_per_checkpoint_round':6}}
        p={'schema':'research-worker-pool-v2','revision':7,'questions':[],'tasks':[{'id':'x','status':'running','owner':{'worker_id':'W1'}}]}
        with self.assertRaises(Rejected):import_pool(p,control,reference(10))
        p['tasks']=[];p['approval_gate']={'status':'awaiting_approval'}
        with self.assertRaises(Rejected):import_pool(p,control,reference(10))
    def test_projection_crash_after_ingest_before_ack(self):
        h=Harness();key='local-test-projector-000000000000000000';h.service.auth.accounts.append({'token_sha256':hashlib.sha256(key.encode()).hexdigest(),'actor_id':'PROJECTOR','role':'projector'})
        h.claim();h.finish()
        with tempfile.TemporaryDirectory() as d:
            g=KnowledgeGraph(Path(d)/'g.db',{'W1'});real=g.ingest
            def crash(*args):real(*args);raise RuntimeError('simulated process crash after ingest')
            g.ingest=crash
            with self.assertRaises(RuntimeError):project_pending(h.service,g,key)
            self.assertEqual(len(g.records()),1);self.assertEqual(h.store.load()[0]['outbox'][0]['status'],'pending')
            g.ingest=real;project_pending(h.service,g,key)
            self.assertEqual(len(g.records()),1);self.assertEqual(h.store.load()[0]['outbox'][0]['status'],'succeeded')
            replay(h.store.load()[0])
    def test_cancellation_fences_late_worker(self):
        h=Harness();o=h.claim();h.decisions.rows['cancel']={'front_desk':'F','user_message_ref':'user-stop','action':'cancel_task','task_id':'a'}
        h.send('CancelTask',{'decision_id':'cancel','task_id':'a'},'F')
        with self.assertRaises(Rejected):h.send('Heartbeat',{'task_id':'a','token':o['token'],'generation':1})
        self.assertEqual(h.state()['tasks']['a']['status'],'cancelled')
    def test_failed_receipt_for_another_run_rejected(self):
        h=Harness();o=h.claim();h.send('FailTask',{'task_id':'a','token':o['token'],'generation':1,'reason':'runtime fault'})
        h.runs['wrong']={'task_id':'a','run_id':'old-run','status':'failed'}
        with self.assertRaises(Rejected):h.send('RequeueFailed',{'task_id':'a','terminal_receipt_id':'wrong'},'H')
    def test_no_leverage_counts_once_after_review(self):
        h=Harness();h.claim();h.finish();r=next(t['id'] for t in h.state()['tasks'].values() if t['kind']=='review')
        h.claim(r,'W2');h.finish(r,'W2',n=2);s=r+'-synthesis';h.claim(s,'W3');h.finish(s,'W3',n=3,unit_assessment={'task_id':'a','has_leverage':False,'reason':'No new result beyond a known identity'})
        self.assertEqual(h.state()['questions']['q']['no_leverage_streak'],1)
    def test_reviewed_round_renewal_needs_no_user(self):
        h=Harness();h.claim();h.finish();r=next(t['id'] for t in h.state()['tasks'].values() if t['kind']=='review')
        h.claim(r,'W2');h.finish(r,'W2',n=2);s=r+'-synthesis';o=h.claim(s,'W3')
        args={'via_task':s,'token':o['token'],'generation':1,'review_task':r,'reason':'Distinct source-informed follow-up after independent narrow review'}
        h.send('RenewRound',args,'W3');self.assertEqual(h.state()['questions']['q']['round_limit'],12)
        with self.assertRaises(Rejected):h.send('RenewRound',args,'W3')

if __name__=='__main__':unittest.main()
