"""Synthetic deterministic regressions for the real IG26-A planner crash window.

No GitHub mutation, scheduler execution, or scientific experiment occurs here.
The fake API tests exercise the actual trusted host and pure reducer.
"""
from copy import deepcopy
from dataclasses import replace
from pathlib import Path
import json
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
import machine
import runner
from machine import Facts, Principal, Rejected, apply, bootstrap, task, digest, replay

COORD = 'research/project-coordination'
TID = 'plan:gluing-adequacy:test'
RUN = 'W2-plan-fixture'
COMMIT = 'a' * 40
PREFIX = f'lab/factory/decisions/{TID}/{RUN}/'
REF = dict(branch=COORD, commit=COMMIT, report_path=PREFIX+'REPORT.md',
           result_path=PREFIX+'RESULT.json')
PACKET = PREFIX+'PACKET.md'
CONTROL = dict(enabled=True, workers={'W1':'one','W2':'two','W3':'three'}, budgets={
    'max_running_tasks':3, 'max_concurrent_research_tasks':2,
    'max_active_questions':4, 'lease_minutes':90, 'max_execution_retries':2,
    'pause_after_consecutive_no_leverage_units':2, 'research_units_per_checkpoint_round':6})
SEEDS = ({'id':'gluing-adequacy', 'intent':'research', 'original_words':'Test two joins.'},)
W2 = Principal('W2')
RESULT = dict(task_id=TID, question_id='gluing-adequacy', worker_id='W2', run_id=RUN,
              evidence_class='operational-fixture', scientific_verdict='plan only',
              narrative_verdict='faithful', no_continuation=False, frozen_packet_path=PACKET)
ARTIFACT = dict(ref=REF, task_id=TID, question_id='gluing-adequacy', worker_id='W2',
                run_id=RUN, evidence_class='operational-fixture', scientific_verdict='plan only',
                narrative_verdict='faithful', no_continuation=False,
                packet_paths=[PACKET], planner_identity_verified=True)
CHILD = dict(id='IG26-A-fixture', kind='research', question_id='gluing-adequacy',
             origin='continuation', lineage_reason='Original authorized bounded experiment.',
             dedupe_key='fixture-child', task=f'Execute {COORD}@{COMMIT}:{PACKET}',
             success='Bounded exact result.', stop='No adequate compression.',
             resource_keys=['research:gluing-adequacy'])


def facts(at='2026-11-17T00:05:00Z', **kw):
    return Facts(now=at, control=deepcopy(CONTROL), intake=deepcopy(SEEDS), **kw)


def initial():
    old = dict(schema='research-worker-pool-v2', revision=0, status='ready',
        questions=[dict(id='gluing-adequacy', status='ready', round=1, research_units_consumed=0)],
        tasks=[dict(id=TID, kind='plan', question_id='gluing-adequacy', status='ready',
            origin='user-approved-proposal', dedupe_key='approved:fixture', depends_on=[],
            resource_keys=['publication'], owner=None, attempt=0, generation=0, authored_by=[])],
        workers={w:{'current_task':None} for w in ['W1','W2','W3','HEALTH']})
    s = bootstrap(old, {'fixture':True})
    s['_engine']['attempt_mode'] = 'v4'
    s['approval_gate'] = {'status':'approved'}
    return s


def command(s, kind, cid=None, **kw):
    return dict(schema='lab-command-v1', id=cid or f'{kind}-{s["revision"]}', type=kind,
                expected_revision=s['revision'], task_id=TID, data={}, **kw)


def owned_command(s, kind, cid=None):
    c = command(s,kind,cid)
    c.update(lease_token='fixture-token', generation=1)
    return c


def claimed():
    s = initial()
    c = command(s,'claim',run_id=RUN)
    return apply(s,c,W2,facts('2026-11-17T00:00:00Z',lease_token='fixture-token'))[0]


def stranded():
    s = claimed()
    c = owned_command(s,'enqueue','accepted-enqueue')
    c['data'] = {'tasks':[deepcopy(CHILD)]}
    return apply(s,c,W2,facts())[0]


def recovery(s):
    c = command(s,'recover_handoff','recover-fixture')
    c['data'] = dict(source_run_id=RUN, source_generation=1,
                     source_handoff_id='accepted-enqueue', artifact=deepcopy(REF))
    return c


class PlannerHandoffs(unittest.TestCase):
    def test_original_expired_complete_still_rejected(self):
        s = stranded(); before=deepcopy(s)
        c = owned_command(s,'complete'); c['data']={'artifact':REF}
        with self.assertRaisesRegex(Rejected,'Lease expired'):
            apply(s,c,W2,facts('2026-11-17T02:00:00Z',artifact=deepcopy(ARTIFACT)))
        self.assertEqual(s,before)

    def test_recovery_preserves_evidence_child_author_and_unblocks(self):
        s = stranded(); child=deepcopy(task(s,CHILD['id']))
        c=recovery(s)
        out,r=apply(s,c,Principal('W1'),facts('2026-11-17T02:00:00Z',artifact=deepcopy(ARTIFACT)))
        self.assertEqual(r['status'],'accepted')
        self.assertEqual(task(out,TID)['status'],'completed')
        self.assertEqual(task(out,TID)['authored_by'],['W2'])
        self.assertEqual(task(out,TID)['result']['commit'],COMMIT)
        self.assertIsNone(out['workers']['W2']['current_task'])
        self.assertEqual(task(out,CHILD['id']),child)
        self.assertEqual(out['questions'],s['questions'])
        self.assertEqual(out['_engine']['outbox'],s['_engine']['outbox'])
        self.assertEqual(len(out['tasks']),2)
        self.assertNotIn('token',json.dumps(r['response']))
        claim=command(out,'claim',run_id='W3-science-fixture');claim['task_id']=CHILD['id']
        next_state,_=apply(out,claim,Principal('W3'),facts('2026-11-17T02:01:00Z',lease_token='child-token'))
        self.assertEqual(task(next_state,CHILD['id'])['status'],'running')

    def test_health_can_recover_without_credit_or_own_slot_damage(self):
        s=stranded();s['workers']['HEALTH']['current_task']='health-other'
        out,_=apply(s,recovery(s),Principal('HEALTH','health'),
                    facts('2026-11-17T02:00:00Z',artifact=deepcopy(ARTIFACT)))
        self.assertEqual(task(out,TID)['authored_by'],['W2'])
        self.assertEqual(out['workers']['HEALTH']['current_task'],'health-other')

    def test_exact_expiry_boundary_permitted_but_live_lease_not(self):
        s=stranded();c=recovery(s)
        with self.assertRaisesRegex(Rejected,'lease still live'):
            apply(s,c,W2,facts('2026-11-17T01:29:59Z',artifact=deepcopy(ARTIFACT)))
        out,_=apply(s,c,W2,facts('2026-11-17T01:30:00Z',artifact=deepcopy(ARTIFACT)))
        self.assertEqual(task(out,TID)['status'],'completed')

    def test_idempotence_and_no_second_completion(self):
        s=stranded();c=recovery(s);f=facts('2026-11-17T02:00:00Z',artifact=deepcopy(ARTIFACT))
        out,r=apply(s,c,W2,f)
        again,r2=apply(out,c,W2,facts())
        self.assertEqual(again,out);self.assertEqual(r,r2)
        new=deepcopy(c);new['id']='recover-again';new['expected_revision']=out['revision']
        with self.assertRaises(Rejected):apply(out,new,W2,f)
        bad=deepcopy(c);bad['data']['source_generation']=2
        with self.assertRaisesRegex(Rejected,'collision'):apply(out,bad,W2,f)

    def test_replay_exact_journal(self):
        s=stranded();out,_=apply(s,recovery(s),W2,
                    facts('2026-11-17T02:00:00Z',artifact=deepcopy(ARTIFACT)))
        self.assertEqual(replay(initial(),out['_engine']['journal'],out['_engine']['contexts']),out)

    def test_recovery_rejection_matrix_is_pure(self):
        cases={
            'paused':lambda s,c,a:setitem(s['_engine'],'mode','paused'),
            'awaiting':lambda s,c,a:setitem(s,'approval_gate',{'status':'awaiting_approval'}),
            'v3':lambda s,c,a:s['_engine'].pop('attempt_mode'),
            'run':lambda s,c,a:setitem(c['data'],'source_run_id','wrong'),
            'generation':lambda s,c,a:setitem(c['data'],'source_generation',2),
            'bool-generation':lambda s,c,a:setitem(c['data'],'source_generation',True),
            'handoff':lambda s,c,a:setitem(c['data'],'source_handoff_id','wrong'),
            'receipt':lambda s,c,a:s['_engine']['receipts'].pop('accepted-enqueue'),
            'unverified':lambda s,c,a:a.pop('planner_identity_verified'),
            'author':lambda s,c,a:setitem(a,'worker_id','W1'),
            'question':lambda s,c,a:setitem(a,'question_id','other'),
            'namespace':lambda s,c,a:setitem(a['ref'],'report_path','lab/factory/other/REPORT.md'),
            'no-packet':lambda s,c,a:setitem(a,'packet_paths',[]),
            'packet-mismatch':lambda s,c,a:setitem(a,'packet_paths',[PREFIX+'other.md']),
            'child-edited':lambda s,c,a:setitem(task(s,CHILD['id']),'task','changed'),
            'child-cancelled':lambda s,c,a:setitem(task(s,CHILD['id']),'status','cancelled'),
            'child-dependency':lambda s,c,a:setitem(task(s,CHILD['id']),'depends_on',[]),
            'question-paused':lambda s,c,a:setitem(s['questions'][0],'status','paused'),
            'existing-result':lambda s,c,a:setitem(task(s,TID),'result',{'commit':'b'*40}),
            'mutable-kind':lambda s,c,a:setitem(task(s,TID),'kind','publish'),
        }
        for name,mutate in cases.items():
            with self.subTest(name=name):
                s=stranded();c=recovery(s);a=deepcopy(ARTIFACT);mutate(s,c,a);before=deepcopy(s)
                with self.assertRaises(Rejected):apply(s,c,W2,facts('2026-11-17T02:00:00Z',artifact=a))
                self.assertEqual(s,before)

    def test_disabled_or_stale_revision_rejected(self):
        for disabled in (True,False):
            s=stranded();c=recovery(s);f=facts('2026-11-17T02:00:00Z',artifact=deepcopy(ARTIFACT))
            if disabled:f.control['enabled']=False
            else:c['expected_revision']-=1
            with self.assertRaises(Rejected):apply(s,c,W2,f)

    def test_no_handoff_and_multiple_handoffs_require_assessment(self):
        s=claimed()
        with self.assertRaises(Rejected):apply(s,recovery(s),W2,facts('2026-11-17T02:00:00Z',artifact=deepcopy(ARTIFACT)))
        s=stranded();c=owned_command(s,'enqueue');other=deepcopy(CHILD)
        other.update(id='other-child',dedupe_key='other')
        c['data']={'tasks':[other]};s,_=apply(s,c,W2,facts('2026-11-17T00:10:00Z'))
        with self.assertRaisesRegex(Rejected,'unambiguous'):
            apply(s,recovery(s),W2,facts('2026-11-17T02:00:00Z',artifact=deepcopy(ARTIFACT)))

    def test_atomic_enqueue_finalizes_in_one_revision(self):
        s=claimed();c=owned_command(s,'enqueue')
        child=deepcopy(CHILD);child['packet_ref']={'branch':COORD,'commit':COMMIT,'path':PACKET}
        child['task']='Run the frozen packet.'
        c['data']={'tasks':[child],'finalize':True,'artifact':REF}
        out,r=apply(s,c,W2,facts(artifact=deepcopy(ARTIFACT)))
        self.assertEqual(out['revision'],s['revision']+1)
        self.assertEqual(task(out,TID)['status'],'completed')
        self.assertEqual(task(out,CHILD['id'])['parent_result_commits'],[COMMIT])
        self.assertIsNone(out['workers']['W2']['current_task'])
        self.assertEqual(r['response']['enqueued_task_ids'],[CHILD['id']])
        self.assertEqual(replay(initial(),out['_engine']['journal'],out['_engine']['contexts']),out)

    def test_atomic_invalid_artifact_or_children_rolls_back(self):
        for mutation in ('artifact','child','pin','flag'):
            s=claimed();before=deepcopy(s);c=owned_command(s,'enqueue');a=deepcopy(ARTIFACT)
            c['data']={'tasks':[deepcopy(CHILD)],'finalize':True,'artifact':deepcopy(REF)}
            if mutation=='artifact':a['run_id']='not-owner'
            elif mutation=='child':c['data']['tasks'][0]['question_id']='unapproved'
            elif mutation=='pin':c['data']['tasks'][0]['task']='No immutable packet'
            else:c['data']['finalize']='true'
            with self.assertRaises(Rejected):apply(s,c,W2,facts(artifact=a))
            self.assertEqual(s,before)

    def test_conditional_initial_planner_uses_authorized_first_plan_path(self):
        s=claimed();task(s,TID)['origin']='user-approved-conditional-followon'
        c=owned_command(s,'enqueue');c['data']={'tasks':[deepcopy(CHILD)],'finalize':True,'artifact':REF}
        out,_=apply(s,c,W2,facts(artifact=deepcopy(ARTIFACT)))
        self.assertEqual(task(out,CHILD['id'])['parent_task_ids'],[TID])
        self.assertEqual(task(out,TID)['status'],'completed')

    def test_atomic_decision_no_double_side_effects(self):
        s=claimed();task(s,TID)['kind']='synthesis'
        c=owned_command(s,'decision');c['data']={'action':'stop','artifact':REF,'finalize':True}
        a=deepcopy(ARTIFACT);a['no_continuation']=True;a['packet_paths']=[]
        out,r=apply(s,c,W2,facts(artifact=a))
        self.assertEqual(out['questions'][0]['status'],'stopped')
        self.assertTrue(task(out,TID)['result']['no_continuation'])
        self.assertEqual(task(out,TID)['status'],'completed')
        self.assertEqual(len(out['questions'][0]['decisions']),1)
        self.assertEqual(apply(out,c,W2,facts())[0],out)

    def test_recover_legacy_decision_and_preserve_terminal_question(self):
        s=claimed();task(s,TID)['kind']='synthesis';c=owned_command(s,'decision','accepted-stop')
        c['data']={'action':'stop','artifact':REF};a=deepcopy(ARTIFACT)
        a['no_continuation']=True;a['packet_paths']=[]
        s,_=apply(s,c,W2,facts(artifact=a));q=deepcopy(s['questions'])
        rec=recovery(s);rec['data']['source_handoff_id']='accepted-stop'
        out,_=apply(s,rec,W2,facts('2026-11-17T02:00:00Z',artifact=a))
        self.assertEqual(out['questions'],q)
        self.assertTrue(task(out,TID)['result']['no_continuation'])
        self.assertEqual(task(out,TID)['status'],'completed')

    def test_old_owner_cannot_publish_after_recovery(self):
        s=stranded();out,_=apply(s,recovery(s),W2,
                    facts('2026-11-17T02:00:00Z',artifact=deepcopy(ARTIFACT)))
        for kind in ('heartbeat','complete','enqueue','decision'):
            with self.subTest(kind=kind):
                c=owned_command(out,kind)
                c['data']={'artifact':REF,'tasks':[CHILD],'action':'stop'}
                with self.assertRaisesRegex(Rejected,'running owner'):
                    apply(out,c,W2,facts('2026-11-17T02:01:00Z',artifact=deepcopy(ARTIFACT)))

    def test_recovering_worker_busy_slot_is_preserved(self):
        s=stranded();s['workers']['W1']['current_task']='other-live-obligation'
        out,_=apply(s,recovery(s),Principal('W1'),
                    facts('2026-11-17T02:00:00Z',artifact=deepcopy(ARTIFACT)))
        self.assertEqual(out['workers']['W1']['current_task'],'other-live-obligation')
        self.assertIsNone(out['workers']['W2']['current_task'])

    def test_recovery_never_unlocks_approval_or_conditional_followon(self):
        s=stranded();s['_engine']['deferred_followons']=[{'id':'IG26-B','status':'armed'}]
        before=deepcopy(s['_engine']['deferred_followons']);gate=deepcopy(s['approval_gate'])
        out,_=apply(s,recovery(s),W2,facts('2026-11-17T02:00:00Z',artifact=deepcopy(ARTIFACT)))
        self.assertEqual(out['_engine']['deferred_followons'],before)
        self.assertEqual(out['approval_gate'],gate)
        self.assertEqual(len(out['tasks']),2)


def setitem(d,k,v):d[k]=v


class FakeAPI:
    def __init__(self,state):
        self.files={(COORD,runner.POOL):deepcopy(state),('main','lab/factory/CONTROL.json'):deepcopy(CONTROL),
                    ('main','lab/factory/INBOX.json'):{'seeds':list(SEEDS)},
                    (COMMIT,REF['result_path']):deepcopy(RESULT),
                    (COMMIT,REF['report_path']):'Original report.',(COMMIT,PACKET):'Original frozen packet.'}
        self.versions={k:1 for k in self.files};self.writes=[];self.crash_receipt=False;self.reachable=True
    def json(self,ref,path):
        key=(ref,path);value=self.files.get(key)
        return deepcopy(value),str(self.versions.get(key,0)) if key in self.files else None
    def read(self,ref,path):
        value,sha=self.json(ref,path)
        return (json.dumps(value) if isinstance(value,(dict,list)) else value),sha
    def request(self,method,path,body=None):
        if method=='GET' and path.startswith('compare/'):
            return {'status':'ahead' if self.reachable else 'diverged'}
        raise AssertionError((method,path))
    def put(self,branch,path,data,sha=None,message=''):
        if self.crash_receipt and path.startswith('lab/factory/receipts/'):
            self.crash_receipt=False;raise RuntimeError('synthetic crash after queue CAS')
        key=(branch,path)
        if key in self.files:assert sha==str(self.versions[key]),'stale CAS'
        self.files[key]=deepcopy(data);self.versions[key]=self.versions.get(key,0)+1
        self.writes.append(key)
        return {'commit':{'sha':'f'*40}}


class PlannerHost(unittest.TestCase):
    def source(self):
        return {'commit':'b'*40,'path':'lab/factory/commands/recover-fixture.json',
                'branch':'research/commands-w2','github_actor':'fixture'}
    def test_actual_host_verifies_original_result_and_packet(self):
        s=stranded();api=FakeAPI(s)
        f=runner.host_facts(api,recovery(s),s,CONTROL,self.source())
        self.assertTrue(f.artifact['planner_identity_verified'])
        self.assertEqual(f.artifact['packet_paths'],[PACKET])
        self.assertEqual(f.artifact['worker_id'],'W2')

    def test_host_rejects_wrong_identity_missing_files_and_unreachable_commit(self):
        for case in ('author','run','question','task','packet','report','classification','reachability','path'):
            with self.subTest(case=case):
                s=stranded();api=FakeAPI(s);c=recovery(s)
                result=api.files[(COMMIT,REF['result_path'])]
                if case in {'author','run','question','task'}:
                    result[{'author':'worker_id','run':'run_id','question':'question_id','task':'task_id'}[case]]='wrong'
                elif case=='packet':api.files.pop((COMMIT,PACKET))
                elif case=='report':api.files.pop((COMMIT,REF['report_path']))
                elif case=='classification':result.pop('evidence_class')
                elif case=='reachability':api.reachable=False
                else:c['data']['artifact']['report_path']='lab/factory/other/REPORT.md'
                with self.assertRaises(Rejected):runner.host_facts(api,c,s,CONTROL,self.source())

    def test_atomic_enqueue_gets_trusted_identity(self):
        s=claimed();api=FakeAPI(s);c=owned_command(s,'enqueue')
        c['data']={'tasks':[CHILD],'artifact':REF,'finalize':True}
        f=runner.host_facts(api,c,s,CONTROL,self.source())
        self.assertTrue(f.artifact['planner_identity_verified'])

    def test_crash_after_cas_recovers_embedded_receipt_without_reverification(self):
        s=stranded();api=FakeAPI(s);c=recovery(s);api.crash_receipt=True
        with patch.object(runner,'now',return_value='2026-11-17T02:00:00Z'):
            with self.assertRaisesRegex(RuntimeError,'synthetic crash'):
                runner.process(api,c,'W2',self.source(),{'enabled':True})
            stored=deepcopy(api.files[(COORD,runner.POOL)])
            self.assertEqual(task(stored,TID)['status'],'completed')
            with patch.object(runner,'host_facts',side_effect=AssertionError('must not reopen owner')):
                receipt=runner.process(api,c,'W2',self.source(),{'enabled':True})
        self.assertEqual(receipt['status'],'accepted')
        self.assertEqual(api.files[(COORD,runner.POOL)],stored)
        self.assertEqual(api.writes.count((COORD,runner.POOL)),1)
        self.assertIn((COORD,'lab/factory/receipts/W2/recover-fixture.json'),api.files)

    def test_host_config_disabled_does_not_mutate_pool(self):
        s=stranded();api=FakeAPI(s)
        r=runner.process(api,recovery(s),'W2',self.source(),{'enabled':False})
        self.assertEqual(r['status'],'rejected')
        self.assertEqual(api.files[(COORD,runner.POOL)],s)
        self.assertNotIn((COORD,runner.POOL),api.writes)


if __name__=='__main__':unittest.main()
