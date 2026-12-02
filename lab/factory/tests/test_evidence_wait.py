"""Deterministic source-wait and planner publication lifecycle tests."""
from copy import deepcopy
from dataclasses import replace
from unittest import TestCase
import hashlib
import base64
from test_planner_handoffs import (initial, claimed, command, facts, apply, replay, task,
    Principal, Rejected, TID, RUN, W2, CONTROL, ARTIFACT, REF, CHILD, SEEDS)
from test_partial_planner import OBS, PATH, PIN, WHEN
from machine import resources, digest
from evidence_wait_host import capture_blocker, capture_access, CACHE_PREFIX
from liveness_audit import inspect

FRONT=Principal('FRONT_DESK','front_desk','main:fixture')
HEALTH=Principal('HEALTH','health')
W1=Principal('W1')
SOURCE_BYTES=b'%PDF-fixture'
SOURCE={'repository':'owner/repo','commit':'c'*40,'path':'paper.pdf',
        'sha256':hashlib.sha256(SOURCE_BYTES).hexdigest()}
PACKET={'branch':'main','commit':'d'*40,'path':'lab/factory/research-programs/P.md'}
POLICY={**CONTROL,'planner_publication_policy':'atomic-finalize-v1',
        'planner_evidence_wait_policy':'pinned-source-cache-v1'}


def f(at=WHEN, **kw):
    return replace(facts(at,**kw),control=deepcopy(POLICY))


def setup():
    s=initial()
    task(s,TID)['packet_ref']=deepcopy(PACKET)
    return s


def original():
    s=setup()
    return apply(s,command(s,'claim',run_id=RUN),W2,
        f('2026-11-17T00:00:00Z',lease_token='fixture-token'))[0]


def park(s):
    c=command(s,'wait_for_evidence')
    c['data']={'source_run_id':RUN,'source_generation':1,
               'blocker_report_path':PATH,'missing_sources':[deepcopy(SOURCE)]}
    return c


def blocker():
    a=deepcopy(OBS)
    a['evidence_wait']={'observed_commit':PIN,'missing_sources':[deepcopy(SOURCE)],
        'blocker_report':{'commit':PIN,'path':PATH,'blob_sha':'b'*40},
        'source_manifest':{'commit':PACKET['commit'],'path':PACKET['path'][:-3]+'/SOURCE_PINS.json',
                           'blob_sha':'e'*40}}
    return a


def parked():
    s=original(); c=park(s)
    return apply(s,c,HEALTH,f(artifact=blocker()))[0]


class EvidenceWait(TestCase):
    def test_expired_park_preserves_work_and_replays(self):
        s=original(); c=park(s)
        out,r=apply(s,c,HEALTH,f(artifact=blocker()))
        t=task(out,TID)
        self.assertEqual(t['phase'],'waiting_for_evidence')
        self.assertEqual(t['status'],'blocked')
        self.assertIsNone(out['workers']['W2']['current_task'])
        self.assertEqual(t['partial_planner_recoveries'][0],OBS['partial_planner_namespace'])
        self.assertEqual(t['packet_ref'],PACKET)
        self.assertEqual(t['attempt'],1)
        self.assertEqual(out['questions'],s['questions'])
        self.assertEqual(out['_engine']['outbox'],s['_engine']['outbox'])
        self.assertEqual(replay(setup(),out['_engine']['journal'],out['_engine']['contexts']),out)
        self.assertEqual(apply(out,c,HEALTH,f())[0],out)
        with self.assertRaises(Rejected):
            apply(out,command(out,'claim',run_id='bad'),W1,f(lease_token='token'))
        with self.assertRaises(Rejected):
            apply(out,command(out,'retry'),HEALTH,f(terminal_run_ref='finished'))
        self.assertEqual(inspect(out,'2026-11-17T10:01:00Z',POLICY)['waiting_for_evidence'],1)

    def test_live_owner_yield_only_with_original_token(self):
        s=original();c=park(s);c.update(generation=1,lease_token='fixture-token')
        out,_=apply(s,c,W2,f('2026-11-17T00:30:00Z',artifact=blocker()))
        self.assertEqual(task(out,TID)['phase'],'waiting_for_evidence')
        for principal,when,token in ((W1,'2026-11-17T00:30:00Z','fixture-token'),
                (W2,WHEN,'fixture-token'),(W2,'2026-11-17T00:30:00Z','wrong'),
                (HEALTH,'2026-11-17T02:30:00Z','fixture-token')):
            bad={**c,'lease_token':token}
            with self.assertRaises(Rejected):
                apply(s,bad,principal,f(when,artifact=blocker()))

    def test_wait_fails_closed_without_exact_evidence_or_authority(self):
        s=original();c=park(s)
        for case in ('hold','source','report','revision','generation','frontdesk','accepted-handoff'):
            with self.subTest(case=case):
                before=deepcopy(s);cmd=deepcopy(c);a=blocker();p=HEALTH
                if case=='hold':before['_engine']['mode']='paused'
                if case=='source':cmd['data']['missing_sources'][0]['sha256']='a'*64
                if case=='report':a['evidence_wait']['blocker_report']['blob_sha']='c'*40
                if case=='revision':cmd['expected_revision']-=1
                if case=='generation':cmd['data']['source_generation']=3
                if case=='frontdesk':p=FRONT
                if case=='accepted-handoff':before['_engine']['journal'].append(
                    {'type':'enqueue','command':{'task_id':TID,'generation':1}})
                old=deepcopy(before)
                with self.assertRaises(Rejected):apply(before,cmd,p,f(artifact=a))
                self.assertEqual(before,old)

    def test_resume_requires_all_source_access_and_preserves_history(self):
        s=parked(); t=task(s,TID); c=command(s,'resume_evidence_wait')
        c['data']={'wait_id':t['evidence_wait']['wait_id'],'source_generation':t['generation']}
        access={'task_id':TID,'wait_id':c['data']['wait_id'],'generation':t['generation'],
                'observed_commit':PIN,'sources':[SOURCE],'cache_entries':[{'source':SOURCE}]}
        with self.assertRaises(Rejected):apply(s,c,HEALTH,f())
        out,_=apply(s,c,HEALTH,f(artifact={'evidence_access':access}))
        self.assertEqual(task(out,TID)['status'],'ready')
        self.assertNotIn('evidence_wait',task(out,TID))
        self.assertEqual(task(out,TID)['evidence_wait_history'][0]['missing_sources'],[SOURCE])
        self.assertEqual(task(out,TID)['attempt'],1)
        self.assertEqual(replay(setup(),out['_engine']['journal'],out['_engine']['contexts']),out)
        with self.assertRaises(Rejected):apply(s,c,HEALTH,f(artifact={'evidence_access':{**access,'sources':[]}}))

    def test_host_blocker_binds_frozen_manifest(self):
        s=original();c=park(s)
        class API:
            def read(self,ref,path):return RUN+' cannot read required source','b'*40
            def json(self,ref,path):return {'external_sources':[SOURCE]},'e'*40
        found=capture_blocker(API(),s,c,PIN,deepcopy(OBS['partial_planner_namespace']))
        self.assertEqual(found,blocker()['evidence_wait'])
        c['data']['missing_sources'][0]['path']='other.pdf'
        with self.assertRaises(Rejected):
            capture_blocker(API(),s,c,PIN,deepcopy(OBS['partial_planner_namespace']))

    def test_host_exact_binary_and_readable_cache(self):
        s=parked();t=task(s,TID);c=command(s,'resume_evidence_wait')
        c['data']={'wait_id':t['evidence_wait']['wait_id'],'source_generation':t['generation']}
        root=CACHE_PREFIX+SOURCE['sha256']+'/'
        raw_sha=hashlib.sha1(b'blob '+str(len(SOURCE_BYTES)).encode()+bytes([0])+SOURCE_BYTES).hexdigest()
        reader='Page 1: fixture text'
        manifest={'schema':'lab-source-cache-v1','source':SOURCE,'extraction_method':'fixture',
                  'readable_sha256':hashlib.sha256(reader.encode()).hexdigest()}
        class API:
            def __init__(self):self.data=SOURCE_BYTES
            def request(self,method,path):
                if path.startswith('git/trees/'):
                    return {'truncated':False,'tree':[{'path':root+n,'type':'blob','mode':'100644',
                        'sha':sha,'size':size} for n,sha,size in (
                        ('manifest.json','b'*40,100),('source.bin',raw_sha,len(SOURCE_BYTES)),
                        ('readable.md','c'*40,len(reader)))]}
                return {'sha':raw_sha,'size':len(SOURCE_BYTES),'encoding':'base64',
                        'content':base64.b64encode(self.data).decode()}
            def json(self,ref,path):return manifest,'b'*40
            def read(self,ref,path):return reader,'c'*40
        api=API();found=capture_access(api,s,c,PIN)
        self.assertEqual(found['sources'],[SOURCE])
        api.data=b'not-exact-source'
        with self.assertRaises(Rejected):capture_access(api,s,c,PIN)


class PlannerLocks(TestCase):
    def two(self):
        s=setup(); other=deepcopy(task(s,TID))
        other.update(id='plan:other:fixture',question_id='other',dedupe_key='other')
        s['tasks'].append(other);s['questions'].append(dict(id='other',status='ready',round=1))
        s['_engine']['authorizations'].append({'question_ids':['other']})
        return s

    def test_new_planners_do_not_hold_publication_and_can_overlap(self):
        s=self.two()
        a,_=apply(s,command(s,'claim',run_id=RUN),W2,f(lease_token='fixture-token'))
        self.assertNotIn('publication',resources(task(a,TID)))
        c=command(a,'claim',run_id='other-run');c['task_id']='plan:other:fixture'
        out,_=apply(a,c,W1,f(lease_token='other-token'))
        self.assertEqual(task(out,'plan:other:fixture')['status'],'running')
        self.assertEqual(inspect(out,WHEN,POLICY)['running_admissions'],2)
        self.assertEqual(replay(s,out['_engine']['journal'],out['_engine']['contexts']),out)

    def test_legacy_admission_retains_publication_and_split_handoff_requires_atomic(self):
        s=claimed();self.assertIn('publication',resources(task(s,TID),POLICY))
        s=original(); c=command(s,'enqueue')
        c.update(generation=1,lease_token='fixture-token',data={'tasks':[deepcopy(CHILD)]})
        with self.assertRaisesRegex(Rejected,'one atomic command'):
            apply(s,c,W2,f('2026-11-17T00:30:00Z'))
        c['data'].update(finalize=True,artifact=REF)
        out,_=apply(s,c,W2,f('2026-11-17T00:30:00Z',artifact=deepcopy(ARTIFACT)))
        self.assertEqual(task(out,TID)['status'],'completed')
        self.assertEqual(task(out,CHILD['id'])['status'],'ready')

    def test_same_question_cannot_overlap(self):
        s=self.two();task(s,'plan:other:fixture')['question_id']='gluing-adequacy'
        a,_=apply(s,command(s,'claim',run_id=RUN),W2,f(lease_token='fixture-token'))
        c=command(a,'claim',run_id='other-run');c['task_id']='plan:other:fixture'
        with self.assertRaises(Rejected):apply(a,c,W1,f(lease_token='other-token'))
