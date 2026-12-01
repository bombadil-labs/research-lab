"""Periodic audit detects starvation without claiming scheduler liveness."""
from copy import deepcopy
from unittest import TestCase
from machine import Principal, apply
from liveness_audit import inspect
from test_planner_handoffs import claimed, command, facts, TID, RUN, W2

STAMP='2026-11-17T04:00:00Z'
READY='plan:other-question:already-authorized'


class LivenessAudit(TestCase):
    def test_expired_partial_blocks_other_ready_plan(self):
        s=claimed()
        s['tasks'].append({'id':READY,'kind':'plan','status':'ready',
                           'resource_keys':['publication'],'owner':None})
        before=deepcopy(s)
        a=inspect(s,STAMP)
        self.assertTrue(a['observation_only'])
        self.assertEqual(a['running_admissions'],1)
        self.assertEqual(a['ready_tasks'],1)
        self.assertEqual(a['issue_count'],2)
        self.assertIn('expired-admission',[x['code'] for x in a['issues']])
        block=next(x for x in a['issues'] if x['code']=='ready-task-resource-blocked')
        self.assertEqual(block['task_id'],READY)
        self.assertEqual(block['blocked_by'],[TID])
        self.assertTrue(next(x for x in a['issues'] if x['code']=='expired-admission')['recovery_candidate'])
        self.assertNotIn('fixture-token',str(a))
        self.assertEqual(s,before)

    def test_live_plan_is_not_misclassified_as_failed(self):
        s=claimed()
        a=inspect(s,'2026-11-17T00:30:00Z')
        self.assertEqual(a['issue_count'],0)

    def test_inconsistent_ownership_is_diagnosed_without_mutation(self):
        s=claimed()
        s['workers']['W2']['current_task']='wrong-task'
        a=inspect(s,STAMP)
        self.assertIn('worker-task-mismatch',[x['code'] for x in a['issues']])
        self.assertIn('slot-without-matching-running-owner',[x['code'] for x in a['issues']])

    def test_no_fantasy_recovery_when_clock_is_unknown(self):
        s=claimed()
        s['tasks'][0]['owner']['heartbeat_at']='unreadable'
        a=inspect(s,STAMP)
        self.assertIn('unverifiable-admission-clock',[x['code'] for x in a['issues']])
        self.assertNotIn('expired-admission',[x['code'] for x in a['issues']])
