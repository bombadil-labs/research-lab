"""Visitor authority is granted by trusted configuration, never by command JSON."""
import unittest
from copy import deepcopy
from dataclasses import replace
from test_admission_v4 import initial, migrate, facts, cmd, principal, T0, T3, SHA
from machine import apply, replay, capacity, live_owners, task, Rejected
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

def swarm_setup(separate=True):
    """Synthetic immutable spawn observations; production host fetches real ones."""
    st,f=setup()
    st['tasks']=st['tasks'][:1]+[review('review-'+str(i)) for i in range(1,5)]
    cfg=f.control['visitor_policy'];cfg['max_concurrent']=3
    cfg['assignments']={};cfg['review_exclusions']={}
    for i in range(1,5):
        tid='review-'+str(i);worker='VISITOR-swarm-0'+str(i)
        cfg['assignments'][worker]={
            'task_id':tid,'target_commit':SHA,'target_methods':deepcopy(TARGET),
            'run_id':'visitor-swarm-run-'+str(i),'provider':'openai','runtime_ref':{
                'adapter':'codex-fresh-subagent','task_name':'/root/test_visitor_'+str(i),
                'fork_turns':'none','fresh_context':True,'spawn_ref':{
                    'repository':'test/repository','commit':SHA,
                    'path':'lab/factory/visitors/spawns/test-'+str(i)+'.json'}}}
        cfg['review_exclusions'][tid]={
            'task_id':tid,'target_commit':SHA,'target_methods':deepcopy(TARGET),
            'excluded_residents':['W1','W2','W3'],'evidence_ref':'pinned-audit'}
    if separate:
        f.control['budgets']['max_running_visitor_tasks']=3
        f.control['budgets']['max_running_maintenance_tasks']=1
    return st,f

def spawn_facts(f,worker):
    runtime=f.control['visitor_policy']['assignments'][worker]['runtime_ref']
    return replace(f,visitor_runtime={'verified':True,**{
        k:deepcopy(runtime[k]) for k in ('task_name','fork_turns','fresh_context','spawn_ref')}})

def swarm_admit(st,f,number,action='claim',cid=None):
    worker='VISITOR-swarm-0'+str(number)
    grant=f.control['visitor_policy']['assignments'][worker]
    return apply(st,command(st,action,cid or action+'-swarm-'+str(number),
                    tid=grant['task_id'],run=grant['run_id']),principal(worker),
                 replace(spawn_facts(f,worker),lease_token='swarm-token-'+str(number)))

def ordinary_tasks(st):
    extra=deepcopy(task(st,'R1'))
    extra.update(id='R2',resource_keys=['research:separate'],dedupe_key='research:R2')
    st['tasks'] += [extra,review('ordinary-review'),review('overflow-review')]

def claim_ordinary(st,f,tid,worker):
    return apply(st,cmd(st,'claim','ordinary-'+tid,task_id=tid),principal(worker),f)[0]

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
    def test_migrated_resident_exclusions_are_additive(self):
        from hashlib import sha256
        digest = sha256(b'research-visitor-exclusion-v1:current').hexdigest()
        for context in ('current', ' CURRENT ', 'conversation-W1', 'new-conversation'):
            st,f=setup()
            f.control['visitor_policy']['additional_exclusion_sha256']=[digest]
            f.control['visitor_policy']['assignments'][V]['runtime_ref']['conversation_id']=context
            if context == 'new-conversation':
                admit(st,f)
            else:
                with self.assertRaisesRegex(Rejected, 'Resident automation'):
                    admit(st,f)
        st,f=setup()
        f.control['visitor_policy']['additional_exclusion_sha256']=['bad']
        with self.assertRaisesRegex(Rejected, 'Malformed visitor exclusions'):
            admit(st,f)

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

class FreshVisitorSwarm(unittest.TestCase):
    def test_three_visitors_and_three_ordinary_in_either_order_fourth_denied(self):
        for visitors_first in (True,False):
            with self.subTest(visitors_first=visitors_first):
                st,f=swarm_setup();ordinary_tasks(st);anchor=deepcopy(st)
                if visitors_first:
                    for n in (1,2,3): st,_=swarm_admit(st,f,n)
                for tid,w in [('R1','W1'),('R2','W2'),('ordinary-review','W3')]:
                    st=claim_ordinary(st,f,tid,w)
                if not visitors_first:
                    for n in (1,2,3): st,_=swarm_admit(st,f,n)
                self.assertEqual(len(live_owners(st)),6)
                self.assertEqual(capacity(st,task(st,R),f.control,'VISITOR-swarm-01'),(3,3,'visitor'))
                self.assertEqual(capacity(st,task(st,'R1'),f.control,'W1'),(3,3,'ordinary'))
                with self.assertRaisesRegex(Rejected,'Visitor capacity occupied'):
                    swarm_admit(st,f,4)
                self.assertNotIn('VISITOR-swarm-04',st['workers'])
                with self.assertRaisesRegex(Rejected,'Pool capacity: ordinary'):
                    claim_ordinary(st,f,'overflow-review','W1')
                self.assertEqual(st['questions'],anchor['questions'])
                tail=st['_engine']['journal'][len(anchor['_engine']['journal']):]
                self.assertEqual(replay(anchor,tail,st['_engine']['contexts']),st)

    def test_visitor_budget_and_policy_are_both_bounded(self):
        st,f=swarm_setup();f.control['budgets']['max_running_visitor_tasks']=1
        st,_=swarm_admit(st,f,1)
        with self.assertRaisesRegex(Rejected,'Pool capacity: visitor'):
            swarm_admit(st,f,2)
        for bad in (0,4,True,'3'):
            with self.subTest(budget=bad):
                st,f=swarm_setup();f.control['budgets']['max_running_visitor_tasks']=bad
                with self.assertRaisesRegex(Rejected,'visitor review slots'):
                    swarm_admit(st,f,1)
            with self.subTest(policy=bad):
                st,f=swarm_setup();f.control['visitor_policy']['max_concurrent']=bad
                with self.assertRaisesRegex(Rejected,'concurrent visitors'):
                    swarm_admit(st,f,1)

    def test_legacy_shared_and_separate_maintenance_caps_are_preserved(self):
        for maintenance_separate in (False,True):
            for visitors_first in (False,True):
                with self.subTest(maintenance_separate=maintenance_separate,visitors_first=visitors_first):
                    st,f=swarm_setup(separate=False);ordinary_tasks(st);anchor=deepcopy(st)
                    if maintenance_separate:
                        f.control['budgets']['max_running_maintenance_tasks']=1
                    if visitors_first: st,_=swarm_admit(st,f,1)
                    for tid,w in [('R1','W1'),('R2','W2')]:
                        st=claim_ordinary(st,f,tid,w)
                    if visitors_first:
                        with self.assertRaisesRegex(Rejected,'Pool capacity: '+('ordinary' if maintenance_separate else 'shared')):
                            claim_ordinary(st,f,'ordinary-review','W3')
                    else:
                        st=claim_ordinary(st,f,'ordinary-review','W3')
                        with self.assertRaisesRegex(Rejected,'Pool capacity: '+('ordinary' if maintenance_separate else 'shared')):
                            swarm_admit(st,f,1)
                    self.assertEqual(len(live_owners(st)),3)
                    tail=st['_engine']['journal'][len(anchor['_engine']['journal']):]
                    self.assertEqual(replay(anchor,tail,st['_engine']['contexts']),st)

    def test_first_admission_needs_host_facts_later_commands_use_frozen_grant(self):
        st,f=swarm_setup();worker='VISITOR-swarm-01'
        grant=f.control['visitor_policy']['assignments'][worker]
        c=command(st,run=grant['run_id'],data={'visitor_runtime':spawn_facts(f,worker).visitor_runtime})
        with self.assertRaisesRegex(Rejected,'host-verified'):
            apply(st,c,principal(worker),f)
        out,rc=swarm_admit(st,f,1)
        self.assertEqual(out['workers'][worker]['task_name'],'/root/test_visitor_1')
        self.assertNotIn('automation_id',out['workers'][worker])
        c=command(out,'heartbeat','fresh-heartbeat',run=grant['run_id'],
                  attempt_id=rc['response']['attempt_id'],generation=rc['response']['owner']['generation'],
                  lease_token='swarm-token-1')
        out,_=apply(out,c,principal(worker),f)
        self.assertEqual(task(out,R)['status'],'running')

    def test_fresh_context_and_immutable_spawn_reference_are_required(self):
        cases=[('task_name',None),('task_name','unverified-agent-label'),
               ('fork_turns','all'),('fork_turns',None),('fresh_context',False),
               ('fresh_context',1),('fresh_context',None),('spawn_ref',None),
               ('spawn_ref',{'repository':'test/repository','commit':'main','path':'spawn.json'}),
               ('spawn_ref',{'repository':'test/repository','commit':SHA,'path':'../spawn.json'})]
        for key,value in cases:
            with self.subTest(key=key,value=value):
                st,f=swarm_setup();f=spawn_facts(f,'VISITOR-swarm-01')
                f.control['visitor_policy']['assignments']['VISITOR-swarm-01']['runtime_ref'][key]=value
                with self.assertRaises(Rejected):
                    apply(st,command(st,run='visitor-swarm-run-1'),principal('VISITOR-swarm-01'),f)
        for key,value in [('verified',False),('task_name','/root/some_other_agent'),
                          ('fork_turns','all'),('fresh_context',False),('spawn_ref',{})]:
            with self.subTest(observation_key=key):
                st,f=swarm_setup();f=spawn_facts(f,'VISITOR-swarm-01')
                f.visitor_runtime[key]=value
                with self.assertRaisesRegex(Rejected,'host-verified'):
                    apply(st,command(st,run='visitor-swarm-run-1'),principal('VISITOR-swarm-01'),f)

    def test_task_name_spawn_observation_and_run_id_cannot_be_reused(self):
        for key in ('task_name','spawn_ref','run_id'):
            with self.subTest(identity=key):
                st,f=swarm_setup();grants=f.control['visitor_policy']['assignments']
                one=grants['VISITOR-swarm-01'];two=grants['VISITOR-swarm-02']
                if key=='run_id': two[key]=one[key]
                else: two['runtime_ref'][key]=deepcopy(one['runtime_ref'][key])
                with self.assertRaisesRegex(Rejected,'identity cannot be reused'):
                    swarm_admit(st,f,1)

    def test_resident_relabel_cross_target_science_and_extra_authority_denied(self):
        st,f=swarm_setup();worker='VISITOR-swarm-01';f=spawn_facts(f,worker)
        for tid in ('R1',S):
            with self.assertRaisesRegex(Rejected,'review target mismatch'):
                apply(st,command(st,tid=tid,run='visitor-swarm-run-1'),principal(worker),f)
        for operation in ('enqueue','ideate','spawn_agent','adopt_checkpoint','recover_complete','fence_stalled'):
            with self.assertRaisesRegex(Rejected,'cannot perform'):
                apply(st,command(st,operation,run='visitor-swarm-run-1'),principal(worker),f)
        st['workers'][worker]={'current_task':None,'role':'worker'}
        with self.assertRaisesRegex(Rejected,'grant cannot be changed'):
            swarm_admit(st,f,1)
        st,f=swarm_setup()
        f.control['visitor_policy']['resident_contexts']['W1']='/root/test_visitor_1'
        with self.assertRaisesRegex(Rejected,'Resident execution/context'):
            swarm_admit(st,f,1)

    def test_holds_and_existing_live_attempts_block_new_visitors(self):
        for mode in ('paused','awaiting_approval','ideating'):
            with self.subTest(mode=mode):
                st,f=swarm_setup();st['_engine']['mode']=mode
                with self.assertRaisesRegex(Rejected,'override hold'):
                    swarm_admit(st,f,1)
        st,f=swarm_setup();f.control['enabled']=False
        with self.assertRaisesRegex(Rejected,'Lab disabled'):
            swarm_admit(st,f,1)
        st,f=swarm_setup();st,_=swarm_admit(st,f,1)
        grant=f.control['visitor_policy']['assignments']['VISITOR-swarm-02']
        grant['task_id']=R
        with self.assertRaisesRegex(Rejected,'not a live attempt'):
            swarm_admit(st,replace(f,now=T3),2,'speculate')

    def test_retirement_fresh_recovery_and_history_cannot_recycle_identity(self):
        st,f=swarm_setup();st,rc=swarm_admit(st,f,1)
        c=command(st,'fence_stalled','fence-visitor',data={'attempt_id':rc['response']['attempt_id']})
        st,_=apply(st,c,principal('W1'),replace(f,now=T3))
        self.assertEqual(st['workers']['VISITOR-swarm-01']['retired_at'],T3)
        self.assertEqual(task(st,R)['status'],'needs_recovery')
        with self.assertRaisesRegex(Rejected,'already retired'):
            swarm_admit(st,f,1,'speculate','reuse-retired')
        grants=f.control['visitor_policy']['assignments']
        grants['VISITOR-swarm-02']['task_id']=R
        st,_=swarm_admit(st,replace(f,now=T3),2,'speculate')
        self.assertEqual(task(st,R)['owner']['worker_id'],'VISITOR-swarm-02')
        self.assertEqual(capacity(st,task(st,R),f.control,'VISITOR-swarm-02'),(1,3,'visitor'))
        old=grants['VISITOR-swarm-01']
        grants['VISITOR-swarm-03']['runtime_ref']=deepcopy(old['runtime_ref'])
        with self.assertRaisesRegex(Rejected,'identity cannot be reused'):
            swarm_admit(st,f,3)
        grants.pop('VISITOR-swarm-01')
        with self.assertRaisesRegex(Rejected,'retained unchanged'):
            swarm_admit(st,f,3)

    def test_review_slot_cannot_cover_an_ordinary_identity_or_nonreview_task(self):
        st,f=swarm_setup();st,_=swarm_admit(st,f,1)
        self.assertEqual(capacity(st,task(st,S),f.control,'W1'),(0,3,'ordinary'))
        with self.assertRaisesRegex(Rejected,'review-only and task-bound'):
            capacity(st,task(st,'R1'),f.control,'VISITOR-swarm-01')
