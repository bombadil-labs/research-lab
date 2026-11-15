import copy
from dataclasses import replace
from datetime import timedelta
import json
import os
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engine'))
from machine import Principal,Facts,Rejected,bootstrap,apply,replay,dt,iso,digest
from knowledge import validate_bundle,project,sqlite_projection,related

CONTROL={'enabled':True,'workers':{'W1':'a','W2':'b','W3':'c'},'budgets':{'max_running_tasks':3,'max_concurrent_research_tasks':2,'max_active_questions':4,'max_execution_retries':2,'lease_minutes':90,'pause_after_consecutive_no_leverage_units':2,'research_units_per_checkpoint_round':6}}
NOW='2026-11-15T04:00:00Z'
SEED={'id':'q','intent':'research','original_words':'What does the actual experiment show?'}
W1=Principal('W1','worker','github:one');W2=Principal('W2','worker','github:two');HEALTH=Principal('HEALTH','health','github:health');HUMAN=Principal('mbilokonsky','front_desk','workflow_dispatch:one')
FACT=Facts(NOW,CONTROL,(SEED,),lease_token='host-token',command_ref={'commit':'d'*40})
REF={'branch':'research/factory-work','commit':'a'*40,'report_path':'lab/factory/work/a/r/REPORT.md','result_path':'lab/factory/work/a/r/RESULT.json','bundle_path':'lab/factory/work/a/r/BUNDLE.json'}

def state():
    def t(i,kind='research',r=None):return {'id':i,'kind':kind,'question_id':'q','status':'ready','depends_on':[],'resource_keys':r or [],'attempt':0,'generation':0,'owner':None,'authored_by':[]}
    old={'schema':'research-worker-pool-v2','revision':7,'status':'ready','questions':[{'id':'q','status':'ready','round':1}],
         'workers':{w:{'current_task':None} for w in ['W1','W2','W3','HEALTH']},'tasks':[t('a'),t('b'),t('c'),t('s','synthesis'),t('p','publish')],'processed_intake_ids':['q']}
    return bootstrap(old,{'blob':'e'*40})

def cmd(s,typ,tid='a',data=None,cid=None):
    c={'schema':'lab-command-v1','id':cid or f"{typ}-{s['revision']}",'type':typ,'expected_revision':s['revision'],'task_id':tid,'data':data or {}}
    if typ=='claim':c['run_id']='run'
    else:
        ts=[x for x in s['tasks'] if x['id']==tid]
        if ts and ts[0].get('owner'):
            c.update(lease_token=ts[0]['owner']['token'],generation=ts[0]['generation'])
    return c

def claim(s,tid='a',p=W1):return apply(s,cmd(s,'claim',tid),p,FACT)[0]
def finish(s,tid='a',p=W1,f=None):
    a={'ref':REF,'bundle_validated':True,'evidence_class':'exact-finite-test'}
    return apply(s,cmd(s,'complete',tid,{'artifact':REF}),p,f or replace(FACT,artifact=a))[0]

def exhausted():
    s=state()
    for t in s['tasks']:
        t.update(status='completed',result={'commit':'b'*40,'no_continuation':True},completed_at=NOW)
    return s

def waiting():
    s=exhausted();s,r=apply(s,cmd(s,'ideate',None),W1,FACT);tid=r['response']['task_id']
    ref={'branch':'research/project-coordination','commit':'b'*40,'report_path':'lab/factory/proposals/x/PROPOSALS.md','result_path':'lab/factory/proposals/x/PROPOSALS.json'}
    prop={'ref':ref,'option_ids':['B'],'options':[{'id':'B','question_id':'new-q','question':'A new question','first_test':'Test X','stop':'No signal'}]}
    return apply(s,cmd(s,'propose',tid,{'artifact':ref}),W1,replace(FACT,proposal=prop))[0]

class Transitions(unittest.TestCase):
    def test_01_migration_preserves_tasks(self):
        s=state();self.assertEqual(s['revision'],7);self.assertEqual(len(s['tasks']),5)
    def test_02_refuse_live_migration(self):
        s=state();del s['_engine'];s['tasks'][0]['status']='running'
        with self.assertRaises(Rejected):bootstrap(s,{})
    def test_03_claim_does_not_mutate_input(self):
        s=state();before=copy.deepcopy(s);out=claim(s)
        self.assertEqual(s,before);self.assertEqual(out['tasks'][0]['status'],'running')
    def test_04_pause_blocks_claim(self):
        s=state();s['_engine']['mode']='paused'
        with self.assertRaises(Rejected):claim(s)
    def test_05_disabled_blocks_claim(self):
        s=state()
        with self.assertRaises(Rejected):apply(s,cmd(s,'claim'),W1,replace(FACT,control={**CONTROL,'enabled':False}))
    def test_06_stale_revision(self):
        s=state();c=cmd(s,'claim');c['expected_revision']=0
        with self.assertRaises(Rejected):apply(s,c,W1,FACT)
    def test_07_idempotent_retry_after_commit(self):
        s=state();c=cmd(s,'claim');a,r=apply(s,c,W1,FACT)
        b,r2=apply(a,c,replace(W1,authority_ref='later-git-head'),FACT)
        self.assertEqual(a,b);self.assertEqual(r,r2)
    def test_08_changed_id_payload(self):
        s=state();c=cmd(s,'claim');s,_=apply(s,c,W1,FACT);c['task_id']='b'
        with self.assertRaises(Rejected):apply(s,c,W1,FACT)
    def test_09_authority_field_forbidden(self):
        s=state();c=cmd(s,'claim');c['actor']='front_desk'
        with self.assertRaises(Rejected):apply(s,c,W1,FACT)
    def test_10_one_claim_per_worker(self):
        with self.assertRaises(Rejected):claim(claim(state()),'b')
    def test_11_max_two_research(self):
        s=claim(claim(state()),'b',W2)
        with self.assertRaises(Rejected):claim(s,'c',Principal('W3'))
        self.assertEqual(claim(s,'s',Principal('W3'))['tasks'][3]['status'],'running')
    def test_12_publication_exclusive(self):
        s=claim(state(),'s')
        with self.assertRaises(Rejected):claim(s,'p',W2)
    def test_13_unfinished_dependencies(self):
        s=state();s['tasks'][1]['depends_on']=['a']
        with self.assertRaises(Rejected):claim(s,'b')
    def test_14_unknown_scope(self):
        s=state()
        with self.assertRaises(Rejected):apply(s,cmd(s,'claim'),W1,replace(FACT,intake=()))
    def test_15_fallow_not_activated(self):
        s=state();s['questions'][0]['status']='fallow'
        with self.assertRaises(Rejected):claim(s)
    def test_16_health_cannot_research(self):
        with self.assertRaises(Rejected):claim(state(),'a',HEALTH)
    def test_17_expiry_no_publish(self):
        s=claim(state());f=replace(FACT,now='2026-11-15T05:31:00Z')
        with self.assertRaises(Rejected):apply(s,cmd(s,'heartbeat'),W1,f)
    def test_18_fence(self):
        s=claim(state());c=cmd(s,'heartbeat');c['lease_token']='old'
        with self.assertRaises(Rejected):apply(s,c,W1,FACT)
    def test_19_heartbeat(self):
        s=claim(state());s,_=apply(s,cmd(s,'heartbeat'),W1,replace(FACT,now='2026-11-15T04:30:00Z'))
        self.assertEqual(s['tasks'][0]['owner']['lease_expires_at'],'2026-11-15T06:00:00Z')
    def test_20_missing_artifact(self):
        s=claim(state())
        with self.assertRaises(Rejected):apply(s,cmd(s,'complete',data={'artifact':REF}),W1,FACT)
    def test_21_missing_finding_bundle(self):
        s=claim(state())
        with self.assertRaises(Rejected):finish(s,f=replace(FACT,artifact={'ref':REF}))
    def test_22_complete_unreviewed(self):
        s=finish(claim(state()));self.assertEqual(s['tasks'][0]['result']['review_status'],'pending');self.assertEqual(s['tasks'][-1]['kind'],'review')
    def test_23_self_review(self):
        s=finish(claim(state()))
        with self.assertRaises(Rejected):claim(s,s['tasks'][-1]['id'])
        self.assertEqual(claim(s,s['tasks'][-1]['id'],W2)['tasks'][-1]['status'],'running')
    def test_24_wrong_review_target(self):
        s=finish(claim(state()));s['tasks'][0]['result']['commit']='c'*40
        with self.assertRaises(Rejected):claim(s,s['tasks'][-1]['id'],W2)
    def test_25_duplicate_complete(self):
        s=finish(claim(state()))
        with self.assertRaises(Rejected):finish(s)
    def test_26_review_needs_narrative(self):
        s=finish(claim(state()));tid=s['tasks'][-1]['id'];s=claim(s,tid,W2)
        f=replace(FACT,artifact={'ref':REF,'target_commit':'a'*40,'scientific_verdict':'narrow'})
        with self.assertRaises(Rejected):finish(s,tid,W2,f)
    def test_27_review_queues_synthesis(self):
        s=finish(claim(state()));tid=s['tasks'][-1]['id'];s=claim(s,tid,W2)
        f=replace(FACT,artifact={'ref':REF,'target_commit':'a'*40,'scientific_verdict':'narrow','narrative_verdict':'faithful'})
        s=finish(s,tid,W2,f);self.assertEqual(s['tasks'][-1]['kind'],'synthesis')
    def test_28_unknown_event(self):
        s=state()
        with self.assertRaises(Rejected):apply(s,cmd(s,'declare-proof'),W1,FACT)
    def test_29_pending_work_not_exhaustion(self):
        with self.assertRaises(Rejected):apply(state(),cmd(state(),'ideate'),W1,FACT)
    def test_30_last_synthesis_required(self):
        s=exhausted();s['tasks']=[s['tasks'][0]]
        with self.assertRaises(Rejected):apply(s,cmd(s,'ideate'),W1,FACT)
    def test_31_unprocessed_seed_prevents_exhaustion(self):
        s=exhausted();f=replace(FACT,intake=(SEED,{'id':'new','intent':'research'}))
        with self.assertRaises(Rejected):apply(s,cmd(s,'ideate'),W1,f)
    def test_32_ideation_is_singleton(self):
        s=exhausted();s,_=apply(s,cmd(s,'ideate'),W1,FACT)
        with self.assertRaises(Rejected):apply(s,cmd(s,'ideate'),W2,FACT)
    def test_33_gate_holds_and_durable_effects(self):
        s=waiting();self.assertEqual(s['_engine']['mode'],'awaiting_approval');self.assertEqual(len(s['_engine']['outbox']),2)
    def test_34_worker_cannot_approve(self):
        s=waiting()
        with self.assertRaises(Rejected):apply(s,cmd(s,'approve'),W1,replace(FACT,user_decision={'option_ids':['B']}))
    def test_35_health_does_not_resume(self):
        s=waiting();s,_=apply(s,cmd(s,'health',data={'status':'healthy'}),HEALTH,FACT);self.assertEqual(s['_engine']['mode'],'awaiting_approval')
    def test_36_exact_human_approval(self):
        s=waiting();d={'proposal_commit':'b'*40,'option_ids':['B'],'decision_ref':'manual:123'}
        s,_=apply(s,cmd(s,'approve',data=d),HUMAN,replace(FACT,user_decision=d))
        self.assertEqual(s['_engine']['mode'],'running');self.assertEqual(s['tasks'][-1]['question_id'],'new-q')
    def test_37_wrong_proposal_commit(self):
        s=waiting();d={'proposal_commit':'c'*40,'option_ids':['B']}
        with self.assertRaises(Rejected):apply(s,cmd(s,'approve',data=d),HUMAN,replace(FACT,user_decision=d))
    def test_38_generic_resume_preserves_gate(self):
        s=waiting();f=replace(FACT,user_decision={'decision_ref':'pause'})
        s,_=apply(s,cmd(s,'pause'),HUMAN,f);s,_=apply(s,cmd(s,'resume'),HUMAN,f)
        self.assertEqual(s['_engine']['mode'],'awaiting_approval')
    def test_39_deterministic_replay(self):
        start=state();s=claim(start);s=finish(s)
        self.assertEqual(replay(start,s['_engine']['journal'],s['_engine']['contexts']),s)
    def test_40_tampered_event_not_replayable(self):
        start=state();s=claim(start);s['_engine']['journal'][0]['actor']='W2'
        with self.assertRaises(Rejected):replay(start,s['_engine']['journal'],s['_engine']['contexts'])
    def test_41_science_failure_not_retryable(self):
        s=finish(claim(state()));f=replace(FACT,terminal_run_ref='scheduler:failed')
        with self.assertRaises(Rejected):apply(s,cmd(s,'retry'),HEALTH,f)
    def test_42_health_retry_requires_scheduler_evidence(self):
        s=claim(state());s['tasks'][0].update(status='blocked',failure_kind='execution')
        with self.assertRaises(Rejected):apply(s,cmd(s,'retry'),HEALTH,FACT)
    def test_43_no_leverage_pause(self):
        s=state();s['questions'][0]['consecutive_no_leverage']=2
        with self.assertRaises(Rejected):claim(s)
    def test_44_fallow_intake_not_active(self):
        s=state();f=replace(FACT,intake=({'id':'x','intent':'fallow'},))
        with self.assertRaises(Rejected):apply(s,cmd(s,'intake',data={'question_id':'x'}),W1,f)
    def test_45_new_research_intake(self):
        s=state();f=replace(FACT,intake=(SEED,{'id':'x','intent':'research','original_words':'New actual question'}))
        s,_=apply(s,cmd(s,'intake',data={'question_id':'x'}),W1,f);self.assertEqual(s['tasks'][-1]['question_id'],'x')

EVIDENCE={'repository':'bombadil-labs/ym-frontier-lab','commit':'a'*40,'path':'lab/report.json'}
def record():
    return copy.deepcopy({'artifact':EVIDENCE,'asserted_by':'W2','recorded_at':NOW,'bundle':{'schema':'research-finding-bundle-v1','question_id':'q',
      'claims':[{'id':'c1','statement':'A specified local method fails this test.','evidence_level':'exact-finite-test','scope':{'model':'finite control'},'assumptions':['specified configuration'],'limitations':['not global decay'],'evidence':[EVIDENCE]}],
      'relations':[{'predicate':'motivated_by','roles':{'claim':['c1'],'intuition':['intuition:IP-09']},'scope':'motivation, not proof','evidence':[EVIDENCE]}]}})

class KnowledgeTests(unittest.TestCase):
    def test_46_bundle_requires_scope(self):
        r=record();r['bundle']['claims'][0]['scope']={}
        with self.assertRaises(Rejected):validate_bundle(r['bundle'])
    def test_47_immutable_evidence(self):
        r=record();r['bundle']['claims'][0]['evidence'][0]['commit']='main'
        with self.assertRaises(Rejected):validate_bundle(r['bundle'])
    def test_48_replay_duplicate_idempotent(self):
        r=record();self.assertEqual(project([r]),project([r,r]))
    def test_49_reorder_deterministic(self):
        a=record();b=copy.deepcopy(a);b['bundle']['claims'][0]['statement']='Opposing claim'
        self.assertEqual(project([a,b]),project([b,a]))
    def test_50_conflicting_claims_retained(self):
        a=record();b=copy.deepcopy(a);b['bundle']['claims'][0]['statement']='Opposing claim';g=project([a,b])
        self.assertEqual(len(g['identity_conflicts']),1)
    def test_51_no_truth_promotion(self):
        g=project([record()]);self.assertEqual(g['authority'],'none');self.assertNotIn('verified',g)
    def test_52_unknown_refs_explicit(self):
        g=project([record()]);self.assertTrue(any(n['kind']=='UnresolvedReference' for n in g['nodes']))
    def test_53_hyperedge_roles_preserved(self):
        r=record();r['bundle']['relations'][0]['roles']['assumptions']=['assumption:A','assumption:B']
        g=project([r]);self.assertTrue(any(len(a['roles'])>=3 for a in g['assertions']))
    def test_54_sqlite_rebuild_and_queries(self):
        g=project([record()])
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'g.db';sqlite_projection(g,p);sqlite_projection(g,p)
            db=sqlite3.connect(p);self.assertEqual(db.execute('select count(*) from nodes').fetchone()[0],len(g['nodes']));db.close()
    def test_55_novelty_and_validity_separate(self):
        r=record();r['review']={'target':EVIDENCE,'scientific_verdict':'narrow','narrative_verdict':'faithful','novelty':'duplicate'}
        g=project([r]);v=next(n for n in g['nodes'] if n['kind']=='Review');self.assertEqual(v['scientific_verdict'],'narrow');self.assertEqual(v['novelty'],'duplicate')
    def test_56_claim_source_not_reviewer_target(self):
        r=record();r['review']={'target':{**EVIDENCE,'commit':'b'*40},'scientific_verdict':'narrow','narrative_verdict':'faithful'}
        g=project([r]);v=next(n for n in g['nodes'] if n['kind']=='Review');self.assertEqual(v['target']['commit'],'b'*40)
    def test_57_formal_claim_receipt_required(self):
        r=record();r['bundle']['claims'][0]['evidence_level']='verified-formal-proof'
        with self.assertRaises(Rejected):validate_bundle(r['bundle'])
    def test_58_analogies_not_support(self):
        r=record();r['bundle']['relations'][0]['predicate']='analogous_to';g=project([r]);self.assertTrue(any(a['predicate']=='analogous_to' for a in g['assertions']))
    def test_59_path_escape_rejected(self):
        r=record();r['artifact']={**EVIDENCE,'path':'lab/../secret'}
        with self.assertRaises(Rejected):project([r])
    def test_60_qualified_query(self):
        g=project([record()]);self.assertEqual(len(related(g,'intuition:IP-09')),1)

if __name__=='__main__':unittest.main(verbosity=2)
