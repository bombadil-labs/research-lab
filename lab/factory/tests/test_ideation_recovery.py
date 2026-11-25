"""Ideation lease recovery: never lose a late proposal or duplicate an exhaustion slate."""
from copy import deepcopy
from dataclasses import replace
from unittest import TestCase
from unittest.mock import patch
from test_engine import exhausted, cmd, CONTROL, NOW
from machine import Facts, Principal, Rejected, apply, task, replay
import runner

W3=Principal('W3','worker')
W2=Principal('W2','worker')
HEALTH=Principal('HEALTH','health')
AT='2026-11-25T19:00:00Z'
RUN='ideator-original'
COMMIT='a'*40

def f(at=AT, **kwargs):
    return Facts(at, CONTROL, **{'lease_token':'host-token', **kwargs})

def claimed():
    s=exhausted()
    s['_engine']['attempt_mode']='v4'
    c=cmd(s,'ideate',None,cid='ideate-original')
    c['run_id']=RUN
    return apply(s,c,W3,f('2026-11-25T15:00:00Z'))[0]

def fence(s):
    t=next(x for x in s['tasks'] if x['kind']=='ideate')
    return dict(schema='lab-command-v1',id='fence-ideator',type='fence_empty_ideation',
                task_id=t['id'],expected_revision=s['revision'],
                data={'source_run_id':RUN,'source_generation':1})

def evidence(s):
    t=next(x for x in s['tasks'] if x['kind']=='ideate')
    return {'empty_ideation_namespace':{'task_id':t['id'],'run_id':RUN,'generation':1},
            'observed_commit':COMMIT}

class IdeationRecovery(TestCase):
    def test_same_epoch_retry_and_stale_owner_fenced(self):
        s=claimed(); t=next(x for x in s['tasks'] if x['kind']=='ideate')
        self.assertEqual(t['owner']['lease_expires_at'],'2026-11-25T18:00:00Z')
        out,r=apply(s,fence(s),HEALTH,f(artifact=evidence(s)))
        self.assertEqual(r['status'],'accepted')
        self.assertEqual(task(out,t['id'])['status'],'ready')
        self.assertEqual(out['_engine']['mode'],'ideating')
        self.assertEqual(out['approval_gate']['task_id'],t['id'])
        self.assertEqual(len(task(out,t['id'])['attempt_history']),1)
        self.assertIsNone(out['workers']['W3']['current_task'])
        self.assertEqual(out['_engine']['outbox'],s['_engine']['outbox'])
        self.assertEqual(replay(s,out['_engine']['journal'][len(s['_engine']['journal']):],
                                out['_engine']['contexts']),out)
        c=dict(schema='lab-command-v1',id='resume-original',type='resume_ideation',
               expected_revision=out['revision'],task_id=t['id'],run_id='ideator-replacement',data={})
        renewed,receipt=apply(out,c,W2,f(lease_token='different-token'))
        self.assertEqual(receipt['status'],'accepted')
        self.assertEqual(len(renewed['tasks']),len(out['tasks']))
        self.assertEqual(task(renewed,t['id'])['owner']['worker_id'],'W2')
        self.assertEqual(task(renewed,t['id'])['owner']['lease_expires_at'],'2026-11-25T22:00:00Z')
        with self.assertRaises(Rejected):
            old=dict(schema='lab-command-v1',id='late-propose',type='propose',
                     expected_revision=renewed['revision'],task_id=t['id'],
                     generation=1,lease_token='host-token',data={})
            apply(renewed,old,W3,f())
        self.assertEqual(apply(out,fence(s),HEALTH,f())[0],out)

    def test_fail_closed_on_early_or_unverified_fencing(self):
        for case in ('early','wrong-generation','no-absence','wrong-role','prior-proposal','capacity'):
            with self.subTest(case=case):
                s=claimed();c=fence(s);p=HEALTH;facts=f(artifact=evidence(s))
                if case=='early':facts=f('2026-11-25T17:59:00Z',artifact=evidence(s))
                if case=='wrong-generation':c['data']['source_generation']=2
                if case=='no-absence':facts=f()
                if case=='wrong-role':p=Principal('mbilokonsky','front_desk')
                if case=='prior-proposal':
                    s['_engine']['journal'].append({'type':'propose','command':{'task_id':c['task_id']}})
                if case=='capacity':
                    task(s,c['task_id'])['attempt']=3
                before=deepcopy(s)
                with self.assertRaises(Rejected):apply(s,c,p,facts)
                self.assertEqual(s,before)

    def test_host_finds_partial_proposals_and_blocks_fencing(self):
        s=claimed();c=fence(s)
        class API:
            def json(self,branch,path):
                return ({'seeds':[]},'x') if branch=='main' else ({},'x')
            def head(self,branch):return COMMIT
            def request(self,method,path):
                if 'contents/lab/factory/proposals?' in path:
                    return [{'type':'dir','path':'lab/factory/proposals/epoch-one'}]
                if '/'+RUN in path:return [{'type':'file','name':'NOTES.md'}]
                return None
        source={'commit':'b'*40,'path':'lab/factory/commands/test'}
        with self.assertRaises(Rejected):
            runner.host_facts(API(),c,s,CONTROL,source)
        class Empty(API):
            def request(self,method,path):
                if 'contents/lab/factory/proposals?' in path:
                    return [{'type':'dir','path':'lab/factory/proposals/epoch-one'}]
                return None
        actual=runner.host_facts(Empty(),c,s,CONTROL,source)
        self.assertEqual(actual.artifact,evidence(s))
