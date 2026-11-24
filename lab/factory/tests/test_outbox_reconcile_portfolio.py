"""Outbox reconciliation and explicit portfolio safety/regression tests."""
import sys
import unittest
from pathlib import Path
from copy import deepcopy
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engine'))
from machine import bootstrap,apply,Principal,Facts,Rejected,digest,replay
from outbox_reconcile import plan,GRAPH_PATH,COORD
from runner import reconcile_projected_outbox,POOL

NOW='2026-11-24T05:00:00Z'
CONTROL={'enabled':True,'workers':{'W1':'a','W2':'b','W3':'c'},'budgets':{'max_active_questions':4,'max_running_tasks':3,
         'max_concurrent_research_tasks':2,'max_execution_retries':2,'lease_minutes':90}}
FRONT=Principal('FRONT_DESK','front_desk','main:auth')
PROJECTOR=Principal('GATEWAY','projector','trusted-gateway:graph-readback')
WORKER=Principal('W1','worker')
HEALTH=Principal('HEALTH','health')
REF={'branch':'main','commit':'a'*40,'path':'lab/factory/research-programs/RH26.md'}

def empty(mode='running'):
    return bootstrap({'schema':'research-worker-pool-v2','revision':100,'status':mode,
          'tasks':[],'questions':[],
          'workers':{k:{'current_task':None} for k in ('W1','W2','W3','HEALTH')},
          'approval_gate':{'status':mode,'proposal_commit':'c'*40,'proposed_ids':['C','E'],
                           'suspended_worker_ids':[]}},
         {'branch':COORD,'blob':'test'})

def fixture():
    s=empty();m=s['_engine']
    def event(id,typ,rev,old,new):
        entry={'id':id,'type':typ,'revision':rev,'from':old,'to':new}
        entry['hash']=digest(entry)
        m['journal'].append(entry)
        m['receipts'][id]={'status':'accepted'}
    def effect(id,kind,payload):
        m['outbox'].append({'id':id,'kind':kind,'payload':payload,'status':'pending'})
    artifact={'branch':'research/factory-work','commit':'b'*40,'report_path':'lab/report.md'}
    event('research','complete',91,'running','running')
    effect('research:0','ProjectFindingBundle',{'artifact':artifact})
    event('review','complete',92,'running','running')
    effect('review:0','ProjectReview',{'artifact':artifact})
    event('proposal','propose',93,'ideating','awaiting_approval')
    effect('proposal:0','NotifyProposal',{'proposal':{'commit':'d'*40}})
    effect('proposal:1','SuspendRegisteredWorkers',{'worker_ids':['W1','W2','W3']})
    decision={'decision_ref':'user:prior','proposal_commit':'d'*40,'option_ids':['A']}
    event('frontdesk:approve','approve',94,'awaiting_approval','running')
    effect('frontdesk:approve:0','ActivateApprovedOptions',{'decision':decision})
    effect('frontdesk:approve:1','ResumeGateSuspendedWorkers',{'worker_ids':[]})
    m['authorizations'].append({**decision,'question_ids':['old-q']})
    s['tasks'].append({'id':'plan-old','kind':'plan','status':'completed','question_id':'old-q',
        'origin':'user-approved-proposal','proposal_commit':'d'*40})
    event('pause2','propose',95,'ideating','awaiting_approval')
    effect('pause2:0','NotifyProposal',{'proposal':{'commit':'c'*40}})
    effect('pause2:1','SuspendRegisteredWorkers',{'worker_ids':['W1','W2','W3']})
    event('late','late_evidence',96,'awaiting_approval','awaiting_approval')
    effect('late:0','ReviewLateEvidence',{})
    event('decomp','fence_stalled',97,'awaiting_approval','awaiting_approval')
    effect('decomp:0','DecompositionNeeded',{})
    s['_engine']['mode']='awaiting_approval'
    s['status']='awaiting_approval'
    return s

def graph():
    g={'schema':'research-knowledge-graph-v1','nodes':[],'assertions':[]}
    g['content_sha256']=digest(g)
    return g

def gref(s,g=None):
    return {'branch':COORD,'path':GRAPH_PATH,'blob_sha':'a'*40,
            'content_sha256':(g or graph())['content_sha256'],
            'covered_effect_ids':sorted(e['id'] for e in s['_engine']['outbox']
              if e['kind'] in ('ProjectFindingBundle','ProjectReview'))}

def facts(ref=None,decision=None):
    return Facts(now=NOW,control=CONTROL,artifact=ref,user_decision=decision,
                 command_ref={'kind':'trusted-test'})
def cmd(s,kind,id='test-command',**data):
    return {'schema':'lab-command-v1','id':id,'type':kind,'expected_revision':s['revision'],'data':data}

class ReconciliationTests(unittest.TestCase):
    def test_host_reconcile_projections_and_obsolete_intents(self):
        s=fixture();ref=gref(s);updates=plan(s,ref)
        c=cmd(s,'reconcile_outbox',graph_ref=ref,updates=updates)
        out,r=apply(s,c,PROJECTOR,facts({'graph_ref':ref}))
        self.assertEqual(r['response']['counts'],{'not-required':1,'superseded':2,'verified':3})
        effects={e['id']:e for e in out['_engine']['outbox']}
        self.assertEqual(effects['research:0']['status'],'verified')
        self.assertEqual(effects['proposal:0']['resolution']['delivery_verification'],'unknown')
        self.assertEqual(effects['frontdesk:approve:1']['status'],'not-required')
        for eid in ('pause2:0','pause2:1','late:0','decomp:0'):
            self.assertEqual(effects[eid]['status'],'pending')
            self.assertNotIn('resolution_ref',effects[eid])
        self.assertEqual(out['_engine']['mode'],'awaiting_approval')
        self.assertEqual(out['tasks'],s['tasks'])
        self.assertEqual(plan(out,ref),[])
        # Exact immutable command replay is idempotent.
        twice,r2=apply(out,c,PROJECTOR,facts())
        self.assertEqual(twice,out);self.assertEqual(r2,r)
    def test_worker_and_health_cannot_forge_projector_proof(self):
        s=fixture();ref=gref(s);c=cmd(s,'reconcile_outbox',graph_ref=ref,updates=plan(s,ref))
        for principal in (WORKER,HEALTH,FRONT):
            with self.assertRaises(Rejected):apply(s,c,principal,facts({'graph_ref':ref}))
        with self.assertRaises(Rejected):apply(s,c,PROJECTOR,facts())
        with self.assertRaises(Rejected):
            apply(s,cmd(s,'claim',task_id='plan-old'),PROJECTOR,facts())
    def test_no_partial_graph_coverage_or_fake_updates(self):
        s=fixture();ref=gref(s);bad={**ref,'covered_effect_ids':['research:0']}
        with self.assertRaises(Rejected):plan(s,bad)
        with self.assertRaises(Rejected):
            apply(s,cmd(s,'reconcile_outbox',graph_ref=ref,updates=[]),PROJECTOR,facts({'graph_ref':ref}))
    def test_full_journal_replay_of_superseded_hold(self):
        anchor=empty()
        f=facts(decision={'decision_ref':'actual user decision'})
        s,_=apply(anchor,cmd(anchor,'pause',id='test-pause'),FRONT,f)
        s,_=apply(s,cmd(s,'resume',id='test-resume'),FRONT,f)
        ref=gref(s);updates=plan(s,ref)
        self.assertEqual(len(updates),1)
        out,_=apply(s,cmd(s,'reconcile_outbox',id='gateway-test',graph_ref=ref,updates=updates),
                    PROJECTOR,facts({'graph_ref':ref}))
        self.assertEqual(replay(anchor,out['_engine']['journal'],out['_engine']['contexts']),out)

    def test_verified_projection_receipt_is_not_downgraded(self):
        s=fixture();ref=gref(s);s,_=apply(s,cmd(s,'reconcile_outbox',graph_ref=ref,updates=plan(s,ref)),
                                         PROJECTOR,facts({'graph_ref':ref}))
        s,r=apply(s,cmd(s,'effect_receipt',id='old-observation',effect_id='research:0',
                        status='failed',receipt_ref='adapter:old'),HEALTH,facts())
        e=next(e for e in s['_engine']['outbox'] if e['id']=='research:0')
        self.assertEqual(e['status'],'verified')
        self.assertEqual(e['observations'][-1]['status'],'failed')

class FakeAPI:
    def __init__(self,s):
        self.files={(COORD,POOL):deepcopy(s),(COORD,GRAPH_PATH):graph(),
                   ('main','lab/factory/CONTROL.json'):CONTROL,
                   ('main','lab/factory/INBOX.json'):{'seeds':[]}}
        self.fail_receipt=False
        self.writes=[]
    def json(self,branch,path):
        obj=self.files.get((branch,path))
        return deepcopy(obj),'a'*40 if obj is not None else None
    def put(self,branch,path,obj,sha=None,message=None):
        if self.fail_receipt and '/receipts/GATEWAY/' in path:
            raise RuntimeError('simulated crash after CAS')
        self.files[(branch,path)]=deepcopy(obj)
        self.writes.append(path)

class HostTests(unittest.TestCase):
    def test_crash_after_cas_recovers_standalone_without_second_transition(self):
        s=fixture();api=FakeAPI(s);api.fail_receipt=True
        g={'digest':graph()['content_sha256']}
        with self.assertRaises(RuntimeError):
            reconcile_projected_outbox(api,s,'a'*40,g)
        live=api.files[(COORD,POOL)]
        self.assertEqual(live['revision'],s['revision']+1)
        api.fail_receipt=False
        out=reconcile_projected_outbox(api,live,'a'*40,g)
        self.assertEqual(out,live)
        self.assertEqual(api.writes.count(POOL),1)
        self.assertEqual(len([p for p in api.writes if '/receipts/GATEWAY/' in p]),1)
    def test_bad_readback_never_changes_pool(self):
        s=fixture();api=FakeAPI(s)
        api.files[(COORD,GRAPH_PATH)]['nodes']=['tampered']
        with self.assertRaises(Rejected):
            reconcile_projected_outbox(api,s,'a'*40,{'digest':graph()['content_sha256']})
        self.assertNotIn(POOL,api.writes)

class PortfolioTests(unittest.TestCase):
    def items(self):
        return [{'question_id':qid,'domain':'math','question':'What is '+qid+'?',
                 'first_test':'Bounded test for '+qid,'stop':'Stop on matched control'}
                for qid in ('rh-a','rh-b','rh-c')]
    def test_atomic_authorization_in_running_mode_preserves_existing_work_and_gate(self):
        s=empty();s['questions']=[{'id':'existing','status':'review_pending'}]
        items=self.items();qids=[i['question_id'] for i in items]
        data={'program_id':'RH26','target_hours':72,'packet_ref':REF,'questions':items}
        c=cmd(s,'authorize_portfolio',**data)
        f=facts({'program_packet_ref':REF},{'decision_ref':'user:actual','question_ids':qids})
        out,r=apply(s,c,FRONT,f)
        self.assertEqual(r['status'],'accepted')
        self.assertEqual([q['id'] for q in out['questions']],['existing']+qids)
        self.assertEqual(out['approval_gate'],s['approval_gate'])
        self.assertTrue(all(t['origin']=='user-explicit-intake' and t['packet_ref']==REF for t in out['tasks']))
        self.assertEqual(out['_engine']['authorizations'][-1]['question_ids'],qids)
        self.assertEqual(out['_engine']['mode'],'running')
    def test_portfolio_rejects_paused_overcapacity_or_unverified_packet(self):
        items=self.items();qids=[i['question_id'] for i in items]
        data={'program_id':'RH26','target_hours':72,'packet_ref':REF,'questions':items}
        f=facts({'program_packet_ref':REF},{'decision_ref':'user:actual','question_ids':qids})
        for mode in ('paused','ideating'):
            s=empty(mode)
            with self.assertRaises(Rejected):apply(s,cmd(s,'authorize_portfolio',**data),FRONT,f)
        s=empty();s['questions']=[{'id':'x','status':'ready'},{'id':'y','status':'ready'}]
        with self.assertRaises(Rejected):apply(s,cmd(s,'authorize_portfolio',**data),FRONT,f)
        s=empty()
        with self.assertRaises(Rejected):apply(s,cmd(s,'authorize_portfolio',**data),WORKER,f)
        with self.assertRaises(Rejected):apply(s,cmd(s,'authorize_portfolio',**data),FRONT,
            facts(None,{'decision_ref':'user:actual','question_ids':qids}))

if __name__=='__main__':unittest.main()
