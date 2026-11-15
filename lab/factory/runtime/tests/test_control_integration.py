import unittest,tempfile,threading,urllib.request,urllib.error,json
from pathlib import Path
from helpers import Harness,seed,task,reference,NOW,TOKENS
from lab_runtime.common import Rejected,canonical
from lab_runtime.http_api import make_server
from lab_runtime.storage import MemoryCAS,document
from lab_runtime.service import Auth,project_pending,replay
from lab_runtime.knowledge import KnowledgeGraph
import hashlib

def empty_finished():
    s=seed();s['tasks']={};s['last_no_continuation']={'task_id':'prior-synthesis','artifact':reference(55)}
    return s

def waiting():
    h=Harness(empty_finished());h.send('BeginIdeation',{'task_id':'ideate:1','epoch':'e1','run_id':'run-ideator','token':'ideator-lease-0123456789'})
    t=h.state()['tasks']['ideate:1'];o=t['owner'];r=reference(70)
    h.artifacts.add(r,{'schema':'lab-proposals-v1','task_id':'ideate:1','run_id':o['run_id'],
        'options':[{'id':'A','question':'New scope A','first_test':'Bounded test A','stop':'No signal','uncertainty':'Unknown'},
                   {'id':'B','question':'New scope B','first_test':'Bounded test B','stop':'No signal','uncertainty':'Unknown'}]})
    h.send('RecordProposals',{'task_id':t['id'],'token':o['token'],'generation':1,'artifact':r})
    return h,r

class IntegratedControlTests(unittest.TestCase):
    def test_no_synthesis_certificate_no_ideation(self):
        s=empty_finished();s['last_no_continuation']=None
        with self.assertRaises(Rejected):Harness(s).send('BeginIdeation',{'task_id':'i','epoch':'e','run_id':'r','token':'1234567890abcdefgh'})
    def test_pending_other_worker_review_is_not_exhaustion(self):
        s=empty_finished();s['tasks']['other-review']=task('other-review','review')
        with self.assertRaises(Rejected):Harness(s).send('BeginIdeation',{'task_id':'i','epoch':'e','run_id':'r','token':'1234567890abcdefgh'})
    def test_operational_uncertainty_blocks_ideation(self):
        s=empty_finished();s['attention']['x']='unknown run'
        with self.assertRaises(Rejected):Harness(s).send('BeginIdeation',{'task_id':'i','epoch':'e','run_id':'r','token':'1234567890abcdefgh'})
    def test_proposal_sets_hold_and_durable_intents(self):
        h,r=waiting();doc,_=h.store.load();self.assertEqual(h.state()['mode'],'awaiting_approval')
        self.assertEqual([e['kind'] for e in doc['outbox']],['NotifyProposal','SuspendRegisteredWorkers'])
        self.assertTrue(all(e['status']=='pending' for e in doc['outbox']))
    def test_research_cannot_claim_during_hold(self):
        h,r=waiting();doc,_=h.store.load();doc['state']['tasks']['extra']=task('extra');h.service.store=MemoryCAS(doc)
        with self.assertRaises(Rejected):h.service.handle(TOKENS['W2'],{'id':'bad','type':'ClaimTask','expected_revision':2,'data':{'task_id':'extra','run_id':'r','token':'1234567890abcdefgh'}})
    def test_only_exact_user_option_gets_authorized(self):
        h,r=waiting();h.decisions.rows['approve']={'front_desk':'F','user_message_ref':'user:approve-B','action':'approve_proposals','artifact':r,'option_ids':['B']}
        h.send('ApproveProposals',{'decision_id':'approve','artifact':r,'option_ids':['B']},'F')
        self.assertEqual(h.state()['mode'],'running');self.assertEqual(set(h.state()['questions'])-{'q'},{'approved:ideate:1:B'})
    def test_approved_question_can_frame_followup_without_second_approval(self):
        h,r=waiting();h.decisions.rows['approve']={'front_desk':'F','user_message_ref':'m','action':'approve_proposals','artifact':r,'option_ids':['B']}
        h.send('ApproveProposals',{'decision_id':'approve','artifact':r,'option_ids':['B']},'F')
        qid='approved:ideate:1:B';pid=qid+'-frame';o=h.claim(pid,'W2')
        spec={k:v for k,v in task('approved-test',qid=qid).items() if k in {'id','kind','question_id','question','success','stop','depends_on','resource_keys'}}
        h.send('CreateTask',{'via_task':pid,'token':o['token'],'generation':o['generation'],'parents':[],
            'lineage_reason':'The selected proposal explicitly authorizes this first test.','task':spec},'W2')
        self.assertEqual(h.state()['tasks']['approved-test']['status'],'ready')
        self.assertEqual(h.state()['tasks']['approved-test']['depends_on'],[pid])
    def test_approval_rejects_scope_expansion(self):
        h,r=waiting();h.decisions.rows['approve']={'front_desk':'F','user_message_ref':'m','action':'approve_proposals','artifact':r,'option_ids':['B']}
        with self.assertRaises(Rejected):h.send('ApproveProposals',{'decision_id':'approve','artifact':r,'option_ids':['A','B']},'F')
    def test_approval_wrong_version_rejected(self):
        h,r=waiting();h.decisions.rows['approve']={'front_desk':'F','user_message_ref':'m','action':'approve_proposals','artifact':reference(71),'option_ids':['A']}
        with self.assertRaises(Rejected):h.send('ApproveProposals',{'decision_id':'approve','artifact':r,'option_ids':['A']},'F')
    def test_health_cannot_approve(self):
        h,r=waiting()
        with self.assertRaises(Rejected):h.send('ApproveProposals',{'decision_id':'invented','artifact':r,'option_ids':['A']},'H')
    def test_generic_pause_resume_preserves_hold(self):
        h,r=waiting()
        for action,cmd in [('pause','PauseLab'),('resume','ResumeLab')]:
            h.decisions.rows[action]={'front_desk':'F','user_message_ref':'m:'+action,'action':action}
            h.send(cmd,{'decision_id':action},'F')
        self.assertEqual(h.state()['mode'],'awaiting_approval')
    def test_new_request_does_not_approve_old_slate(self):
        h,r=waiting();q={'id':'new','scope':'Explicit new research'}
        h.decisions.rows['new']={'front_desk':'F','user_message_ref':'m:new','action':'authorize_question','question':q}
        h.send('AuthorizeQuestion',{'decision_id':'new','question':q},'F')
        self.assertEqual(h.state()['mode'],'running');self.assertEqual(h.state()['approval_history'],[])
        self.assertEqual(set(h.state()['questions']),{'q','new'})
    def test_continuation_has_no_new_human_gate(self):
        h=Harness();h.claim('a');h.finish();rid=next(t['id'] for t in h.state()['tasks'].values() if t['kind']=='review')
        h.claim(rid,'W2');h.finish(rid,'W2',n=2);sid=rid+'-synthesis';o=h.claim(sid,'W3')
        spec={k:v for k,v in task('follow').items() if k in {'id','kind','question_id','question','success','stop','depends_on','resource_keys'}}
        h.send('CreateTask',{'via_task':sid,'token':o['token'],'generation':o['generation'],'parents':['a',rid],'lineage_reason':'Bounded follow-up to the reviewed result','task':spec},'W3')
        self.assertEqual(h.state()['tasks']['follow']['origin'],'continuation')
        self.assertIn(sid,h.state()['tasks']['follow']['depends_on'])
    def test_continuation_cannot_cross_scope(self):
        h=Harness();o=h.claim('s');spec={k:v for k,v in task('x',qid='other').items() if k in {'id','kind','question_id','question','success','stop','depends_on','resource_keys'}}
        with self.assertRaises(Rejected):h.send('CreateTask',{'via_task':'s','token':o['token'],'generation':1,'parents':['a'],'lineage_reason':'looks alike','task':spec})
    def test_hold_allows_dedicated_health_not_science(self):
        h,r=waiting();h.send('BeginReconcile',{'task_id':'reconcile:2026-11-15','run_id':'health-run','token':'health-token-0123456789'},'H')
        self.assertEqual(h.state()['mode'],'awaiting_approval')
    def test_human_decision_cannot_be_reused_under_new_event_id(self):
        h=Harness();h.decisions.rows['pause']={'front_desk':'F','user_message_ref':'m','action':'pause'}
        h.send('PauseLab',{'decision_id':'pause'},'F')
        with self.assertRaises(Rejected):h.send('PauseLab',{'decision_id':'pause'},'F')
    def test_graph_projection_retry_idempotent_no_control_effect(self):
        h=Harness();token='test-only-projector-01234567890123456789'
        h.service.auth.accounts.append({'token_sha256':hashlib.sha256(token.encode()).hexdigest(),'actor_id':'PROJECTOR','role':'projector'})
        h.claim();h.finish();before=h.state()['mode']
        with tempfile.TemporaryDirectory() as d:
            graph=KnowledgeGraph(Path(d)/'g.db',{'W1'})
            self.assertEqual(len(project_pending(h.service,graph,token)),1)
            self.assertEqual(project_pending(h.service,graph,token),[])
            self.assertEqual(len(graph.records()),1)
        self.assertEqual(h.state()['mode'],before);self.assertEqual(h.store.load()[0]['outbox'][0]['status'],'succeeded');replay(h.store.load()[0])
    def test_projector_cannot_ack_scheduler_or_notification_effects(self):
        h,r=waiting();key='projector-test-capability-01234567890123456789'
        h.service.auth.accounts.append({'token_sha256':hashlib.sha256(key.encode()).hexdigest(),'actor_id':'P','role':'projector'})
        for e in h.store.load()[0]['outbox']:
            cmd={'id':'bad-ack:'+e['id'],'type':'EffectReceipt','expected_revision':h.state()['revision'],
                 'data':{'effect_id':e['id'],'status':'succeeded','receipt':{'worker_ids':['W1']}}}
            with self.assertRaises(Rejected):h.service.handle(key,cmd)
    def test_workers_cannot_ack_effects(self):
        h=Harness();h.claim();h.finish()
        with self.assertRaises(Rejected):h.send('EffectReceipt',{'effect_id':'event-2:0','status':'succeeded','receipt':{'foo':'bar'}})

class HTTPTests(unittest.TestCase):
    def setUp(self):
        self.h=Harness();self.server=make_server(self.h.service);self.thread=threading.Thread(target=self.server.serve_forever,daemon=True);self.thread.start()
        self.url='http://127.0.0.1:'+str(self.server.server_port)
    def tearDown(self):self.server.shutdown();self.server.server_close();self.thread.join()
    def request(self,path,body=None,token=None):
        headers={'Content-Type':'application/json'}
        if token:headers['Authorization']='Bearer '+token
        r=urllib.request.Request(self.url+path,data=None if body is None else body.encode(),headers=headers)
        try:
            with urllib.request.urlopen(r,timeout=3) as x:return x.status,json.loads(x.read())
        except urllib.error.HTTPError as x:return x.code,json.loads(x.read())
    def test_actual_http_auth_and_transition(self):
        self.assertEqual(self.request('/state')[0],401)
        code,state=self.request('/state',token=TOKENS['W1']);self.assertEqual(code,200)
        cmd={'id':'http-claim','type':'ClaimTask','expected_revision':state['revision'],'data':{'task_id':'a','run_id':'http-run','token':'lease-token-0123456789'}}
        self.assertEqual(self.request('/commands',canonical(cmd),TOKENS['W1'])[0],200)
        cmd['id']='stale';self.assertEqual(self.request('/commands',canonical(cmd),TOKENS['W2'])[0],409)
    def test_json_duplicate_keys_rejected(self):
        self.assertEqual(self.request('/commands','{"id":"a","id":"b"}',TOKENS['W1'])[0],422)
    def test_cannot_pass_actor_in_request(self):
        self.assertEqual(self.request('/commands','{"actor":"front_desk"}',TOKENS['W1'])[0],422)
    def test_loopback_restriction(self):
        with self.assertRaises(Rejected):make_server(self.h.service,'0.0.0.0')

if __name__=='__main__':unittest.main()
