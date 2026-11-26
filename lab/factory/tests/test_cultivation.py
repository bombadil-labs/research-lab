"""Operational contract evaluations; these are not scientific experiments."""
from copy import deepcopy
from dataclasses import replace
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engine'))
from machine import apply, Principal, Rejected, digest, replay, task
from test_engine import state, exhausted, cmd, FACT, HUMAN, W1, W2, HEALTH, REF
from test_methods import M, MREF, SEEDREF, VOCAB, SEEDS, FakeAPI, ARTIFACT, NEW, bundle
import cultivation as cv
import cultivation_host as host
import method_host
import methods
from state_store import pack, unpack

CURATOR=Principal('CURATOR','maintenance','github:curator')
CONFIG={'schema':'lab-cultivation-config-v1','enabled':True,'worker_id':'CURATOR',
        'command_branch':'research/commands-curator','automation_id':'maintenance-job',
        'project_id':'graph-validation','experiments_allowed':False,'scope':'Exact graph claim validation',
        'batch_size':2,'max_units_per_evidence_epoch':64,'max_candidates_per_evidence_epoch':16,
        'policy_version':1,'seed_epoch':'first-registry','health_rearm':'acknowledged-idle-only'}
CONFIG_REF={'repository':methods.REPO,'commit':'c'*40,'path':cv.CONFIG_PATH}
EMPTY={'epoch':'epoch-one','evidence_epoch':'evidence-one','catalog_digest':'d'*64,
       'items':[],'research_obligations':[],'unresolved_references':0}
SCHEDULER_REF={'repository':methods.REPO,'commit':'a'*40,
               'path':'lab/factory/cultivation/observations/matching.json'}


def observation(enabled=True,hours=3):
    return {'schema':'lab-cultivation-scheduler-observation-v1','automation_id':'maintenance-job',
            'enabled':enabled,'hours':hours if enabled else None,'prompt_sha256':'a'*64,
            'timing_mode':'exact_schedule','timezone':'America/New_York','observed_at':FACT.now,
            'updated_at':FACT.now,'receipt_ref':'automation-tool:actual-observation',
            'schedule':'BEGIN:VEVENT\nDTSTART;TZID=America/New_York:20261115T000000\nRRULE:FREQ=HOURLY;INTERVAL='+str(hours or 3)+'\nEND:VEVENT',
            'pending_commands':[],
            'runs':[{'automation_id':i,'state':'terminal','run_id':'run-'+i,'receipt_ref':'recorded:'+i}
                    for i in FACT.control['workers'].values()]}


def installed():
    s=exhausted()
    f=replace(FACT,user_decision={'decision_ref':'actual-user-request','automation_id':'maintenance-job'},
              cultivation={'config':CONFIG,'config_ref':CONFIG_REF,'scheduler':observation()})
    s,_=apply(s,cmd(s,'install_cultivation',None,{'config_ref':CONFIG_REF}),HUMAN,f)
    return s


def open_claim(s,view=None):
    view=deepcopy(view or EMPTY)
    run_id='wake-'+str(s['revision'])
    f=replace(FACT,cultivation={'snapshot':view,'scheduler':{**observation(),'own_run_id':run_id}})
    s,r=apply(s,cmd(s,'cultivation_open',None,{'scheduler_run_id':run_id}),CURATOR,f)
    tid=r['response']['task_id']
    s,_=apply(s,cmd(s,'claim',tid),CURATOR,FACT)
    return s,tid


def finish_pass(s,tid,*,view=None,dispositions=None,outcome='no-op',scheduler=None,**extra):
    t=task(s,tid)
    ref={'branch':'research/project-coordination','commit':'b'*40,
         'report_path':'lab/factory/cultivation/runs/'+tid+'/run/REPORT.md',
         'result_path':'lab/factory/cultivation/runs/'+tid+'/run/RESULT.json',
         'methods_path':'lab/factory/cultivation/runs/'+tid+'/run/METHODS.json',
         'cultivation_path':'lab/factory/cultivation/runs/'+tid+'/run/CULTIVATION.json'}
    body={'epoch':t['snapshot']['epoch'],'coverage':'complete','outcome':outcome,
          'dispositions':dispositions or [],'experiment_requests':extra.pop('requests',[])}
    v={'pass':body,'pass_ref':ref,'pass_path':ref['cultivation_path'],'snapshot':view or t['snapshot'],
       'scheduler':scheduler if scheduler is not None else observation(), **extra}
    f=replace(FACT,cultivation=v,artifact={'ref':ref,'methods_validated':True,
              'method_assessments_verified':bool(v.get('assessments')),
              'evidence_class':'existing-evidence-audit','scientific_verdict':'scoped-audit'})
    s,r=apply(s,cmd(s,'complete',tid,{'artifact':ref}),CURATOR,f)
    return s,r


def deliver(s,obs=None,view=None):
    c=s['_engine']['cultivation']; generation=c['pending_effect']['generation']
    f=replace(FACT,cultivation={'snapshot':view or EMPTY,'scheduler':obs or observation()})
    actor=HEALTH if c['scheduler']['state']=='idle-exhausted' else CURATOR
    s,_=apply(s,cmd(s,'cultivation_schedule_prepare',None,{'generation':generation}),actor,f)
    effect=s['_engine']['cultivation']['pending_effect']
    after=observation(effect['enabled'],effect['hours'])
    f=replace(FACT,cultivation={'snapshot':view or EMPTY,'scheduler':after})
    return apply(s,cmd(s,'cultivation_schedule_ack',None,{'generation':generation}),actor,f)[0]


def request():
    return {'schema':'lab-graph-experiment-request-v1','id':'exact-boundary','dedupe_key':'exact-boundary-v1',
            'scope':'graph-validation','reopens_stopped_question':False,'targets':[MREF],
            'evidence':[SEEDREF],'question':'Does this exact scope survive the specified boundary?',
            'hypotheses':'Either the existing scope holds or the retained guard is necessary.',
            'procedure':'Enumerate only the frozen finite domain and compare two declared summaries.',
            'domain':'The three-state fixture named by the packet.', 'controls':'Identity summary and deliberately constant summary.',
            'falsifier':'A collision with distinct exact target answers.', 'stop':'One finite enumeration, no extension.',
            'measurements':'Exact collision witness or finite scoped adequacy, with probe counts.',
            'effort_minutes':30, 'lineage_reason':'Resolve an explicit guard in the inspected method.',
            'graph_dispositions':{'positive':'Support only this finite instance.','negative':'Retain the failed guard and witness.','inconclusive':'Keep the edge unresolved.'},
            'contributors':['CURATOR'],'depends_on':[]}


class CultivationAdmission(unittest.TestCase):
    def test_one_unit_per_actual_scheduler_run_even_after_completed_pass(self):
        s,tid=open_claim(installed());run_id=task(s,tid)['scheduler_run_id']
        s,_=finish_pass(s,tid);s=deliver(s)
        f=replace(FACT,cultivation={'snapshot':EMPTY,'scheduler':{**observation(),'own_run_id':run_id}})
        with self.assertRaises(Rejected):apply(s,cmd(s,'cultivation_open',None,{'scheduler_run_id':run_id}),CURATOR,f)

    def test_empty_expired_recovery_requires_actual_empty_original_namespace(self):
        s,tid=open_claim(installed());t=task(s,tid)
        later=replace(FACT,now='2026-11-15T07:01:00Z',cultivation={'empty_namespace':{
            'run_id':t['owner']['run_id'],'generation':t['owner']['generation'],'commit':'f'*40}})
        c=cmd(s,'cultivation_fence_empty',tid,{'source_generation':t['generation']})
        with self.assertRaises(Rejected):apply(s,c,HEALTH,replace(later,now=FACT.now))
        with self.assertRaises(Rejected):apply(s,c,HEALTH,replace(later,cultivation={}))
        s,_=apply(s,c,HEALTH,later)
        self.assertEqual(task(s,tid)['status'],'cancelled')
        self.assertEqual(s['_engine']['cultivation']['noop_runs'],[])

    def test_complete_orphan_recovery_credits_original_identity_not_health(self):
        s,tid=open_claim(installed());t=task(s,tid)
        a={'ref':REF,'methods_validated':True,'evidence_class':'existing-evidence-audit'}
        v={'pass_ref':REF,'pass_path':'original/CULTIVATION.json','pass':{
            'epoch':EMPTY['epoch'],'coverage':'complete','outcome':'no-op','dispositions':[]},
            'snapshot':EMPTY,'scheduler':None}
        f=replace(FACT,now='2026-11-15T07:01:00Z',artifact=a,cultivation=v)
        s,r=apply(s,cmd(s,'cultivation_recover',tid,{'source_generation':t['generation'],'artifact':REF}),HEALTH,f)
        self.assertTrue(r['response']['recovered'])
        self.assertEqual(task(s,tid)['authored_by'],['CURATOR'])
        self.assertEqual(task(s,tid)['result']['recovered_by'],'HEALTH')
        self.assertEqual(s['_engine']['cultivation']['noop_runs'],[])

    def test_installation_and_journal_replay(self):
        s=installed()
        self.assertEqual(s['_engine']['cultivation']['config']['automation_id'],'maintenance-job')
        self.assertEqual(s['questions'][-1]['id'],'graph-validation')
        original=exhausted()
        self.assertEqual(replay(original,s['_engine']['journal'],s['_engine']['contexts']),s)
        manifest,objects=pack(s)
        self.assertEqual(unpack(manifest,lambda p:objects[p]),s)

    def test_user_pause_cannot_be_overridden(self):
        s=exhausted();s['_engine']['mode']='paused'
        f=replace(FACT,user_decision={'decision_ref':'user','automation_id':'maintenance-job'},
                  cultivation={'config':CONFIG,'config_ref':CONFIG_REF})
        with self.assertRaises(Rejected):apply(s,cmd(s,'install_cultivation',None,{'config_ref':CONFIG_REF}),HUMAN,f)

    def test_explicit_intake_preserves_and_revokes_exact_ideator(self):
        s=exhausted();s,r=apply(s,cmd(s,'ideate',None),W1,FACT);tid=r['response']['task_id']
        owner=deepcopy(task(s,tid)['owner'])
        f=replace(FACT,user_decision={'decision_ref':'user','automation_id':'maintenance-job'},
                  cultivation={'config':CONFIG,'config_ref':CONFIG_REF,'scheduler':observation(),
                               'ideation_namespace':{'commit':'f'*40,'artifacts':[{'path':'old/slate','sha':'a'*40}]}})
        s,_=apply(s,cmd(s,'install_cultivation',None,{'config_ref':CONFIG_REF,'supersede_ideation_task':tid}),HUMAN,f)
        self.assertEqual(task(s,tid)['status'],'cancelled')
        self.assertIn(owner,task(s,tid)['attempt_history'])
        self.assertTrue(task(s,tid)['deferred_namespace']['artifacts'])
        self.assertIsNone(s['workers']['W1']['current_task'])
        with self.assertRaises(Rejected):apply(s,cmd(s,'heartbeat',tid),W1,FACT)

    def test_maintenance_cannot_claim_science_or_forge_role(self):
        for kind in ['research','discovery','review','synthesis','plan','publish','reconcile']:
            s=installed();s['tasks'].append(cv.new_task('forbidden',kind))
            with self.assertRaises(Rejected):apply(s,cmd(s,'claim','forbidden'),CURATOR,FACT)
        s=installed()
        for typ in ['speculate','enqueue','decision','authorize_portfolio','ideate','propose','effect_receipt','cultivation_rearm']:
            with self.assertRaises(Rejected):apply(s,cmd(s,typ,None),CURATOR,FACT)

    def test_ordinary_worker_cannot_impersonate_maintenance(self):
        s,tid=open_claim(installed())
        task(s,tid).update(status='ready',owner=None)
        with self.assertRaises(Rejected):apply(s,cmd(s,'claim',tid),W1,FACT)

    def test_global_capacity_and_unfinished_work_still_apply(self):
        s=installed()
        for i in range(3):
            s['tasks'].append(cv.new_task('occupied'+str(i),'research',status='running',owner={'worker_id':'W'+str(i+1)}))
        f=replace(FACT,cultivation={'snapshot':EMPTY,'scheduler':{**observation(),'own_run_id':'wake-capacity'}})
        s,r=apply(s,cmd(s,'cultivation_open',None,{'scheduler_run_id':'wake-capacity'}),CURATOR,f)
        with self.assertRaises(Rejected):apply(s,cmd(s,'claim',r['response']['task_id']),CURATOR,FACT)
        with self.assertRaises(Rejected):apply(s,cmd(s,'cultivation_open',None),CURATOR,f)

    def test_first_noop_is_not_dormancy_and_second_requires_both_modes(self):
        s,tid=open_claim(installed());s,_=finish_pass(s,tid)
        self.assertEqual(s['_engine']['cultivation']['pending_effect']['hours'],6)
        s=deliver(s);s,tid=open_claim(s);s,_=finish_pass(s,tid)
        self.assertIsNone(s['_engine']['cultivation']['pending_effect']['hours'])
        s=deliver(s,obs=observation(hours=6))
        self.assertEqual(s['_engine']['cultivation']['scheduler']['state'],'idle-exhausted')
        self.assertEqual(len(s['_engine']['cultivation']['noop_runs']),2)

    def test_new_semantic_evidence_resets_noops(self):
        s,tid=open_claim(installed());s,_=finish_pass(s,tid);s=deliver(s)
        changed={**EMPTY,'epoch':'new-evidence'}
        s,tid=open_claim(s,changed);s,_=finish_pass(s,tid,view=changed,scheduler=observation(hours=6))
        self.assertEqual(len(s['_engine']['cultivation']['noop_runs']),1)
        self.assertIsNotNone(s['_engine']['cultivation']['pending_effect']['hours'])

    def test_non_noop_outcomes_are_never_counted(self):
        for outcome in cv.NON_NOOP:
            s,tid=open_claim(installed());s,_=finish_pass(s,tid,outcome=outcome)
            self.assertEqual(s['_engine']['cultivation']['noop_runs'],[],outcome)

    def test_pending_research_receipts_runtime_and_references_block_noop(self):
        for condition in ('research','pending-command','runtime-unknown','references','late-evidence'):
            s,tid=open_claim(installed());obs=observation();view=deepcopy(EMPTY)
            if condition=='research':s['tasks'].append(cv.new_task('gv:pending','research'))
            if condition=='pending-command':obs['pending_commands']=['W1/submitted']
            if condition=='runtime-unknown':obs['runs'][0]['state']='unknown'
            if condition=='references':view['unresolved_references']=1
            if condition=='late-evidence':s['_engine']['outbox'].append({'id':'late','kind':'ReviewLateEvidence','status':'pending'})
            s,_=finish_pass(s,tid,view=view,scheduler=obs)
            self.assertEqual(s['_engine']['cultivation']['noop_runs'],[],condition)
            self.assertEqual(s['_engine']['cultivation']['pending_effect']['hours'],12,condition)

    def test_cadence_counts_maintenance_not_experiments(self):
        self.assertEqual([cv.cadence(n,True,False,0) for n in [6,5,1,0]],[1,3,6,12])
        self.assertEqual(cv.cadence(6,False,False,0),3)

    def test_experiment_handoff_keeps_finite_request_and_contributor_exclusions(self):
        s,tid=open_claim(installed());s,r=finish_pass(s,tid,requests=[request()],outcome='progress')
        experimental=task(s,'gv:exact-boundary')
        self.assertEqual(experimental['kind'],'research')
        self.assertEqual(experimental['contributor_exclusions'],['CURATOR'])
        self.assertEqual(experimental['graph_validation_request']['graph_dispositions']['negative'],'Retain the failed guard and witness.')
        self.assertIn(tid,experimental['parent_task_ids'])
        self.assertEqual(s['_engine']['cultivation']['noop_runs'],[])
        self.assertEqual(s['_engine']['cultivation']['pending_effect']['hours'],12)
        s,r=apply(s,cmd(s,'claim',experimental['id']),W1,FACT)
        self.assertEqual(r['status'],'accepted')
        # A negative completion still requires independent review, not a retry.
        f=replace(FACT,artifact={'ref':REF,'bundle_validated':True,'scientific_verdict':'falsified-within-scope'})
        s,_=apply(s,cmd(s,'complete',experimental['id'],{'artifact':REF}),W1,f)
        review=next(t for t in s['tasks'] if t.get('target_task')==experimental['id'])
        self.assertIn('CURATOR',review['target_authors'])
        with self.assertRaises(Rejected):apply(s,cmd(s,'claim',review['id']),W1,FACT)
        s,_=apply(s,cmd(s,'claim',review['id']),W2,FACT)
        rref={**REF,'branch':'research/new-project-review','commit':'e'*40}
        f=replace(FACT,artifact={'ref':rref,'target_commit':REF['commit'],'scientific_verdict':'correct-with-scope',
                               'narrative_verdict':'faithful','decision_leverage':'meaningful'})
        s,_=apply(s,cmd(s,'complete',review['id'],{'artifact':rref}),W2,f)
        self.assertTrue(any(t['kind']=='synthesis' and review['id'] in t.get('depends_on',[]) for t in s['tasks']))

    def test_requests_cannot_bypass_project_stops_or_scope(self):
        r=request();r['reopens_stopped_question']=True
        with self.assertRaises(Rejected):cv.validate_request(r)
        r=request();r['effort_minutes']=1000
        with self.assertRaises(Rejected):cv.validate_request(r)
        s,tid=open_claim(installed());s['questions'][-1]['status']='paused'
        with self.assertRaises(Rejected):finish_pass(s,tid,requests=[request()])

    def test_expansion_does_not_reset_effort_epoch_or_manufacture_progress(self):
        c=methods.project([{'artifact':SEEDREF,'task_id':'historical','contributors':['W2'],
            'bundle':{'schema':methods.BUNDLE_SCHEMA,'task_id':'historical','question_id':'Q','methods':[M]}}],VOCAB)
        s=installed();a=cv.snapshot(c,s,CONFIG)
        changed=deepcopy(c);changed['content_sha256']='f'*64
        b=cv.snapshot(changed,s,CONFIG)
        self.assertNotEqual(a['epoch'],b['epoch']);self.assertEqual(a['evidence_epoch'],b['evidence_epoch'])
        s['_engine']['cultivation'].update(evidence_epoch=a['evidence_epoch'],epoch_units=64)
        with self.assertRaises(Rejected):open_claim(s,a)

    def test_standalone_review_is_real_exact_target_not_fake_research(self):
        s=installed();rid=cv.add_review(s,MREF,['W2'],CONFIG_REF,FACT.now)
        self.assertNotIn('target_task',task(s,rid))
        with self.assertRaises(Rejected):apply(s,cmd(s,'claim',rid),W2,FACT)
        s,_=apply(s,cmd(s,'claim',rid),W1,FACT)
        a={'ref':REF,'target_commit':MREF['commit'],'scientific_verdict':'narrow','narrative_verdict':'faithful'}
        s,_=apply(s,cmd(s,'complete',rid,{'artifact':REF}),W1,replace(FACT,artifact=a))
        self.assertFalse(any(t['kind']=='synthesis' and rid in t.get('depends_on',[]) for t in s['tasks']))
        self.assertEqual(s['questions'][-1].get('consecutive_no_leverage',0),0)


class CultivationScheduler(unittest.TestCase):
    def dormant(self):
        s,tid=open_claim(installed());s,_=finish_pass(s,tid);s=deliver(s)
        s,tid=open_claim(s);s,_=finish_pass(s,tid,scheduler=observation(hours=6))
        return deliver(s,obs=observation(hours=6))

    def test_health_rearms_only_own_acknowledged_idle_and_new_evidence(self):
        s=self.dormant();obs=deepcopy(s['_engine']['cultivation']['scheduler']['last_observation'])
        changed={**EMPTY,'epoch':'new-reviewed-evidence'}
        f=replace(FACT,cultivation={'scheduler':obs,'snapshot':changed})
        s,r=apply(s,cmd(s,'cultivation_rearm',None),HEALTH,f)
        self.assertEqual(r['response']['automation_id'],'maintenance-job')
        self.assertEqual(r['response']['hours'],1)
        s=deliver(s,obs=obs,view=changed)
        self.assertEqual(s['_engine']['cultivation']['scheduler']['state'],'enabled')
        self.assertEqual(set(s['workers'])-{'CURATOR'},set(installed()['workers'])-{'CURATOR'})

    def test_manual_individual_pause_and_changed_configuration_are_respected(self):
        for edit in ({'prompt_sha256':'b'*64},{'updated_at':'2026-11-15T04:01:00Z'},{'timezone':'UTC'}):
            s=self.dormant();obs={**s['_engine']['cultivation']['scheduler']['last_observation'],**edit}
            f=replace(FACT,cultivation={'scheduler':obs,'snapshot':{**EMPTY,'epoch':'new'}})
            with self.assertRaises(Rejected):apply(s,cmd(s,'cultivation_rearm',None),HEALTH,f)
        s=self.dormant();s['_engine']['mode']='paused'
        with self.assertRaises(Rejected):apply(s,cmd(s,'cultivation_rearm',None),HEALTH,FACT)

    def test_stale_disable_is_preserved_as_observation_and_requires_reconciliation(self):
        s,tid=open_claim(installed());s,_=finish_pass(s,tid);s=deliver(s)
        s,tid=open_claim(s);s,_=finish_pass(s,tid)
        generation=s['_engine']['cultivation']['pending_effect']['generation']
        f=replace(FACT,cultivation={'scheduler':observation(hours=6),'snapshot':EMPTY})
        s,_=apply(s,cmd(s,'cultivation_schedule_prepare',None,{'generation':generation}),CURATOR,f)
        f=replace(FACT,cultivation={'scheduler':observation(False,None),'snapshot':{**EMPTY,'epoch':'new'}})
        s,r=apply(s,cmd(s,'cultivation_schedule_ack',None,{'generation':generation}),CURATOR,f)
        self.assertTrue(r['response']['stale'])
        self.assertTrue(s['_engine']['cultivation']['scheduler']['reconciliation_required'])
        with self.assertRaises(Rejected):apply(s,cmd(s,'cultivation_schedule_ack',None,{'generation':generation}),CURATOR,f)

    def test_unprepared_or_wrong_generation_ack_rejected(self):
        s,tid=open_claim(installed());s,_=finish_pass(s,tid)
        f=replace(FACT,cultivation={'scheduler':observation(hours=6),'snapshot':EMPTY})
        with self.assertRaises(Rejected):apply(s,cmd(s,'cultivation_schedule_ack',None,{'generation':1}),CURATOR,f)
        with self.assertRaises(Rejected):apply(s,cmd(s,'cultivation_schedule_prepare',None,{'generation':99}),CURATOR,f)


class CultivationMatchingScheduler(unittest.TestCase):
    def pending(self, prepared=False):
        s=installed()
        cv.schedule_intent(s,3,'inspected',EMPTY['epoch'],FACT.now)
        if prepared:
            f=replace(FACT,cultivation={'scheduler':observation(),'snapshot':EMPTY})
            s,_=apply(s,cmd(s,'cultivation_schedule_prepare',None,{'generation':1}),CURATOR,f)
        return s

    def facts(self, **changes):
        observed={**observation(),'observed_at':'2026-11-15T04:01:00Z',
                  'updated_at':'2026-11-15T04:01:00Z','artifact_ref':deepcopy(SCHEDULER_REF),
                  'receipt_ref':'automations.peek:actual-fresh-observation',**changes}
        return replace(FACT,now='2026-11-15T04:02:00Z',
                       cultivation={'scheduler':observed,'snapshot':deepcopy(EMPTY)})

    def command(self, s, **changes):
        return cmd(s,'cultivation_schedule_ack_matching',None,
                   {'generation':s['_engine']['cultivation']['pending_effect']['generation'],
                    'scheduler_ref':deepcopy(SCHEDULER_REF),**changes})

    def test_matching_completion_intent_requires_observation_then_acknowledges_atomically(self):
        view={**EMPTY,'items':[{'id':'prospect-'+str(i),'mode':'prospect','status':'eligible',
                               'method_ref':MREF} for i in range(3)]}
        s,tid=open_claim(installed(),view)
        s,_=finish_pass(s,tid,view=view,outcome='inspected')
        pending=s['_engine']['cultivation']['pending_effect']
        self.assertEqual((pending['status'],pending['hours']),('intent',3))
        command=self.command(s);facts=self.facts();before=deepcopy(s)
        with self.assertRaises(Rejected):apply(s,command,CURATOR,replace(facts,cultivation={'snapshot':EMPTY}))
        out,receipt=apply(s,command,CURATOR,facts)
        c=out['_engine']['cultivation'];ack=c['schedule_history'][-1]
        self.assertEqual(s,before)
        self.assertEqual(out['revision'],s['revision']+1)
        self.assertIsNone(c['pending_effect'])
        self.assertEqual(c['effect_generation'],pending['generation'])
        self.assertEqual(c['scheduler']['state'],'enabled')
        self.assertEqual(ack['status'],'adapter-observed-matching')
        self.assertEqual(ack['observation'],facts.cultivation['scheduler'])
        self.assertEqual(ack['observation']['artifact_ref'],SCHEDULER_REF)
        self.assertFalse(ack['external_mutation'])
        self.assertNotIn('prepared_at',ack)
        self.assertTrue(receipt['response']['already_matching'])
        self.assertEqual(out['tasks'],s['tasks'])
        self.assertEqual(apply(out,command,CURATOR,facts),(out,receipt))
        self.assertEqual(replay(s,out['_engine']['journal'][-1:],out['_engine']['contexts']),out)

    def test_prepared_matching_effect_keeps_preflight_and_fresh_observation(self):
        s=self.pending(prepared=True);facts=self.facts()
        # Enabled runtime starts may change updated_at; retain the existing
        # fingerprint policy and preserve the actual timestamp in the receipt.
        facts.cultivation['snapshot']['epoch']='new-accepted-semantic-evidence'
        out,receipt=apply(s,self.command(s),CURATOR,facts)
        ack=out['_engine']['cultivation']['schedule_history'][-1]
        self.assertEqual(ack['before'],s['_engine']['cultivation']['pending_effect']['before'])
        self.assertEqual(ack['prepared_at'],FACT.now)
        self.assertEqual(ack['observation']['updated_at'],'2026-11-15T04:01:00Z')
        self.assertEqual(ack['observed_epoch'],'new-accepted-semantic-evidence')
        self.assertFalse(receipt['response']['stale'])
        duplicate=cmd(out,'cultivation_schedule_ack_matching',None,
                      {'generation':ack['generation'],'scheduler_ref':SCHEDULER_REF})
        with self.assertRaises(Rejected):apply(out,duplicate,CURATOR,facts)

    def test_rejects_wrong_generation_actor_and_observation_source(self):
        s=self.pending()
        cases=[(self.command(s,generation=2),CURATOR,self.facts()),
               (self.command(s),W1,self.facts()),
               (self.command(s),CURATOR,self.facts(artifact_ref=None)),
               (self.command(s,scheduler_ref={**SCHEDULER_REF,'commit':'b'*40}),CURATOR,self.facts()),
               (self.command(s),CURATOR,self.facts(receipt_ref='')),
               (self.command(s),CURATOR,self.facts(automation_id='another-job'))]
        before=deepcopy(s)
        for command,actor,facts in cases:
            with self.subTest(command=command,actor=actor.worker,observation=facts.cultivation['scheduler']):
                with self.assertRaises(Rejected):apply(s,command,actor,facts)
                self.assertEqual(s,before)

    def test_rejects_stale_future_and_pre_intent_or_preparation_readbacks(self):
        for prepared in (False,True):
            s=self.pending(prepared=prepared)
            for timestamp in ('2026-11-15T03:51:00Z','2026-11-15T03:59:59Z',
                              '2026-11-15T04:02:01Z','invalid',None):
                with self.subTest(prepared=prepared,timestamp=timestamp):
                    with self.assertRaises(Rejected):apply(s,self.command(s),CURATOR,self.facts(observed_at=timestamp))
        s=self.pending(prepared=True)
        s['_engine']['cultivation']['pending_effect']['prepared_at']='2026-11-15T04:01:30Z'
        with self.assertRaises(Rejected):apply(s,self.command(s),CURATOR,self.facts())

    def test_holds_and_changed_or_unknown_configuration_cannot_be_cleared(self):
        changes=[{'enabled':False,'hours':None},{'hours':6},{'prompt_sha256':'b'*64},
                 {'timezone':'UTC'},{'timing_mode':'inexact_schedule'},
                 {'schedule':observation()['schedule'].replace('T000000','T010000')}]
        for changeset in changes:
            s=self.pending()
            with self.subTest(changes=changeset):
                with self.assertRaises(Rejected):apply(s,self.command(s),CURATOR,self.facts(**changeset))
        for state_name in ('manual-user-pause','idle-exhausted','unknown'):
            s=self.pending();s['_engine']['cultivation']['scheduler']['state']=state_name
            with self.subTest(state=state_name):
                with self.assertRaises(Rejected):apply(s,self.command(s),CURATOR,self.facts())
        s=self.pending();s['_engine']['cultivation']['scheduler']['reconciliation_required']=True
        with self.assertRaises(Rejected):apply(s,self.command(s),CURATOR,self.facts())
        s=self.pending();s['_engine']['mode']='paused'
        with self.assertRaises(Rejected):apply(s,self.command(s),CURATOR,self.facts())
        s=self.pending();facts=replace(self.facts(),control={**FACT.control,'enabled':False})
        with self.assertRaises(Rejected):apply(s,self.command(s),CURATOR,facts)
        s=self.pending(prepared=True)
        s['_engine']['cultivation']['pending_effect']['before']['prompt_sha256']='b'*64
        with self.assertRaises(Rejected):apply(s,self.command(s),CURATOR,self.facts())

    def test_disable_rearm_and_actual_cadence_change_keep_full_handshake(self):
        s,tid=open_claim(installed());s,_=finish_pass(s,tid)
        self.assertEqual(s['_engine']['cultivation']['pending_effect']['hours'],6)
        with self.assertRaises(Rejected):apply(s,self.command(s),CURATOR,self.facts(**observation(hours=6)))
        s=deliver(s)
        self.assertEqual(s['_engine']['cultivation']['schedule_history'][-1]['status'],'adapter-acknowledged')
        s,tid=open_claim(s);s,_=finish_pass(s,tid,scheduler=observation(hours=6))
        with self.assertRaises(Rejected):apply(s,self.command(s),CURATOR,self.facts(**observation(False,None)))
        s=deliver(s,obs=observation(hours=6))
        dormant=deepcopy(s['_engine']['cultivation']['scheduler']['last_observation'])
        view={**EMPTY,'epoch':'new-accepted-semantic-evidence'}
        s,_=apply(s,cmd(s,'cultivation_rearm',None),HEALTH,
                  replace(FACT,cultivation={'scheduler':dormant,'snapshot':view}))
        with self.assertRaises(Rejected):apply(s,self.command(s),HEALTH,self.facts(**observation(hours=1)))
        s=deliver(s,obs=dormant,view=view)
        self.assertEqual(s['_engine']['cultivation']['scheduler']['state'],'enabled')
        self.assertEqual(s['_engine']['cultivation']['schedule_history'][-1]['status'],'adapter-acknowledged')


class CultivationMethodHost(unittest.TestCase):
    def test_new_scope_version_keeps_original_contributors_and_unassessed_status(self):
        b=bundle();definition=deepcopy(M)
        definition.update(id='narrower-version',scope='A precisely restricted finite domain.',revision_of=MREF,revision_relation='qualifies')
        b['methods']=[definition];api=FakeAPI(b)
        t={'id':'T','kind':'maintenance','mode':'prospect','question_id':'Q','target_methods':[MREF],'owner':{'worker_id':'CURATOR'}}
        verified=method_host.verify(api,ARTIFACT,t,{}, {'tasks':[]})
        self.assertIn('W2',verified['method_contributors'])
        self.assertFalse(verified['method_assessments_verified'])
        s=installed();newref={'repository':methods.REPO,'commit':NEW,'path':ARTIFACT['methods_path'],
                             'method_id':definition['id'],'method_sha256':digest(definition)}
        rid=cv.add_review(s,newref,['CURATOR']+verified['method_contributors'],CONFIG_REF,FACT.now)
        with self.assertRaises(Rejected):apply(s,cmd(s,'claim',rid),W2,FACT)

    def test_registered_seed_exact_review_and_adoption_exclusion(self):
        b=bundle();b['assessments']=[{'method_ref':MREF,'verdict':'supported-within-scope','scope':M['scope'],
                                    'rationale':'Existing exact evidence entails the stated scope.','evidence':[SEEDREF]}]
        api=FakeAPI(b)
        t={'id':'T','kind':'review','question_id':'Q','target_methods':[MREF],
           'target_commit':MREF['commit'],'target_authors':['W2'],'owner':{'worker_id':'W1'}}
        self.assertTrue(method_host.verify(api,ARTIFACT,t,{}, {'tasks':[]})['method_assessments_verified'])
        t['owner']['worker_id']='W2'
        with self.assertRaises(Rejected):method_host.verify(api,ARTIFACT,t,{}, {'tasks':[]})
        t['owner']['worker_id']='W1';b['assessments'][0]['scope']='A smaller subset'
        api=FakeAPI(b)
        with self.assertRaises(Rejected):method_host.verify(api,ARTIFACT,t,{}, {'tasks':[]})

    def test_maintenance_audit_can_assess_existing_evidence_prospect_cannot(self):
        b=bundle();b['assessments']=[{'method_ref':MREF,'verdict':'needs-revision','scope':M['scope'],
                                    'rationale':'An assumption is not supported by the existing evidence.','evidence':[SEEDREF]}]
        api=FakeAPI(b);t={'id':'T','kind':'maintenance','mode':'audit','question_id':'Q',
                         'target_methods':[MREF],'owner':{'worker_id':'CURATOR'}}
        self.assertTrue(method_host.verify(api,ARTIFACT,t,{}, {'tasks':[]})['method_assessments_verified'])
        t['mode']='prospect'
        with self.assertRaises(Rejected):method_host.verify(api,ARTIFACT,t,{}, {'tasks':[]})

    def test_maintenance_trial_cannot_be_relabelled_as_audit(self):
        t={'id':'T','kind':'maintenance','mode':'audit','question_id':'Q',
           'target_methods':[MREF],'owner':{'worker_id':'CURATOR','run_id':'run'},
           'snapshot':EMPTY,'inventory':[]}
        ref={**ARTIFACT,'report_path':'lab/factory/cultivation/runs/T/run/REPORT.md',
             'result_path':'lab/factory/cultivation/runs/T/run/RESULT.json',
             'methods_path':'lab/factory/cultivation/runs/T/run/METHODS.json',
             'cultivation_path':'lab/factory/cultivation/runs/T/run/CULTIVATION.json'}
        body={'schema':cv.SCHEMA,'task_id':'T','mode':'audit','epoch':EMPTY['epoch'],
              'basis':'existing-evidence-only','experiments_performed':True,'new_derivations_performed':False,
              'coverage':'complete','outcome':'progress','dispositions':[]}
        api=FakeAPI();api.documents[(NEW,ref['cultivation_path'])]=body
        with self.assertRaises(Rejected):host.verify_pass(api,ref,t,{'evidence_class':'existing-evidence-audit'},installed(),FACT.now)

    def test_scheduler_receipt_validates_actual_recurrence_not_a_label(self):
        class API:
            def request(self,*args):return {'status':'identical'}
            def json(self,*args):return observation(), 'a'*40
        ref={'repository':methods.REPO,'commit':'a'*40,'path':'lab/factory/cultivation/observations/one.json'}
        host.scheduler_observation(API(),ref,FACT.now,expected_id='maintenance-job')
        with patch.object(API,'json',return_value=({**observation(),'schedule':'BEGIN:VEVENT\nRRULE:FREQ=MINUTELY\nEND:VEVENT'},'a'*40)):
            with self.assertRaises(Rejected):host.scheduler_observation(API(),ref,FACT.now,expected_id='maintenance-job')


if __name__=='__main__':unittest.main()
