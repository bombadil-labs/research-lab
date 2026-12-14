"""Standing-reviewer migration tests, including historical replay."""
import unittest
from copy import deepcopy
from dataclasses import replace
from test_visitors import setup, review, R, S, SHA, T0, principal, command
from machine import apply, replay, task, Rejected, capacity
from visitors import command_lanes

def fixture():
    s,f=setup()
    f.control['budgets']['max_running_visitor_tasks']=3
    f.control['budgets']['max_running_maintenance_tasks']=1
    f.control['standing_reviewers']={'version':1,'enabled':True,'max_concurrent':3,
        'reviewers':{f'V{i}':{'automation_id':f'schedule-{i}','legacy_aliases':[f'old-{i}']}
                     for i in (1,2,3)}}
    return s,f

def claim(s,f,w='V1',tid=R,cid='standing-claim'):
    c=command(s,typ='claim',cid=cid,tid=tid,run='run-'+cid)
    c['data']={'independence':{'checked':True,'target_commit':SHA,
                                'basis':'Checked original immutable contributor records.'}}
    return c,replace(f,command_ref={'branch':'research/commands-'+w.lower()})

class StandingReviewerTests(unittest.TestCase):
    def test_claim_replay_and_separate_capacity(self):
        s,f=fixture()
        c,f=claim(s,f)
        out,r=apply(s,c,principal('V1'),f)
        self.assertEqual(r['status'],'accepted')
        self.assertEqual(out['workers']['V1']['role'],'standing-reviewer')
        self.assertEqual(out['workers']['V1']['current_task'],R)
        self.assertEqual(capacity(out,task(out,S),f.control,'W1')[0],0)
        self.assertEqual(capacity(out,task(out,R),f.control,'V1'),(1,3,'visitor'))
        self.assertEqual(apply(out,c,principal('V1'),f)[0],out)
        self.assertEqual(replay(s,out['_engine']['journal'][len(s['_engine']['journal']):],
                                out['_engine']['contexts']),out)
        self.assertEqual(command_lanes(f.control,{})['research/commands-v1'],'V1')
        c2,f2=claim(out,f,'V2',R,'duplicate-target')
        with self.assertRaises(Rejected): apply(out,c2,principal('V2'),f2)
    def test_conflict_role_and_lane(self):
        for case in ('alias','lane','statement','non-review','resident','unknown'):
            with self.subTest(case=case):
                s,f=fixture();c,f=claim(s,f);w='V1'
                if case=='alias':task(s,R)['target_authors'].append('old-1')
                if case=='lane':f=replace(f,command_ref={'branch':'research/commands-v2'})
                if case=='statement':c['data']={}
                if case=='non-review':task(s,R)['kind']='research'
                if case=='resident':w='W1'
                if case=='unknown':w='V4'
                before=deepcopy(s)
                with self.assertRaises(Rejected):apply(s,c,principal(w),f)
                self.assertEqual(s,before)
