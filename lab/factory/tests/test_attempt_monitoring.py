"""Monitoring follows v4 attempts, never the stale v3 compatibility owner."""
from copy import deepcopy
import json
import unittest

from test_admission_v4 import initial, migrate, claim, cmd, facts, principal
from test_attempts_v4 import evidence
from machine import apply
from liveness_audit import inspect
from report_snapshot import _summary, assess_schedulers

START='2026-12-07T17:04:00Z'
CHECKPOINT='2026-12-07T17:25:00Z'
HEARTBEAT='2026-12-07T18:09:50Z'
OBSERVED='2026-12-07T18:35:00Z'


def running():
    return claim(migrate(initial(),START),at=START)[0]


def heartbeat(state, at):
    c=cmd(state,'heartbeat','actual-heartbeat',attempt_id='A',generation=1,lease_token='secret-A')
    return apply(state,c,principal('W1'),facts(at))[0]


class AttemptMonitoring(unittest.TestCase):
    def test_actual_checkpoint_and_heartbeat_override_expired_compatibility_lease(self):
        state=running()
        c=cmd(state,'checkpoint','accepted-checkpoint',attempt_id='A',generation=1,
              lease_token='secret-A',data={'artifact':{'branch':'research/factory-work',
              'commit':'a'*40,'path':'lab/factory/work/R1/run-A/checkpoints/1.json'}})
        state=apply(state,c,principal('W1'),facts(CHECKPOINT,
                    checkpoint={**evidence('A'),'ref':c['data']['artifact']}))[0]
        state=heartbeat(state,HEARTBEAT)
        owner=state['tasks'][0]['owner']
        self.assertEqual(owner['heartbeat_at'],START)
        self.assertEqual(owner['lease_expires_at'],'2026-12-07T18:34:00Z')
        before=deepcopy(state)
        report=inspect(state,OBSERVED,facts().control)
        self.assertEqual(report['canonical_issue_count'],0)
        self.assertEqual(report['running_admissions'],1)
        clocks=report['attempt_diagnostics'][0]['attempts'][0]
        self.assertEqual(clocks['heartbeat_at'],HEARTBEAT)
        self.assertEqual(clocks['progress_at'],CHECKPOINT)
        self.assertEqual(clocks['heartbeat_age_seconds'],1510)
        self.assertEqual(clocks['progress_age_seconds'],4200)
        self.assertFalse(report['attempt_diagnostics'][0]['speculation_eligible'])
        self.assertEqual(report['attempt_diagnostics'][0]['checkpoint_count'],1)
        self.assertEqual(state,before)
        self.assertNotIn('secret-A',json.dumps(report))

    def test_recent_heartbeat_does_not_hide_three_hours_without_progress(self):
        state=heartbeat(running(),'2026-12-07T20:04:30Z')
        report=inspect(state,'2026-12-07T20:05:00Z')
        issue=next(i for i in report['issues'] if i['code']=='attempt-progress-stalled')
        self.assertEqual(issue['heartbeat_age_seconds'],30)
        self.assertTrue(issue['recovery_candidate'])
        self.assertNotIn('expired-admission',[i['code'] for i in report['issues']])
        self.assertEqual(report['attempt_diagnostics'][0]['process_liveness'],'unverified')

    def test_speculative_coowners_match_slots_and_hold_one_task_resource(self):
        state=claim(running(),'W2','B','2026-12-07T20:05:00Z','speculate')[0]
        report=inspect(state,'2026-12-07T20:06:00Z')
        self.assertEqual(report['running_admissions'],2)
        self.assertEqual(report['running_tasks'],1)
        self.assertEqual(report['attempt_diagnostics'][0]['running_attempts'],2)
        self.assertFalse(report['attempt_diagnostics'][0]['speculation_eligible'])
        codes={i['code'] for i in report['issues']}
        self.assertNotIn('slot-without-matching-running-owner',codes)
        self.assertNotIn('worker-task-mismatch',codes)
        self.assertNotIn('overlapping-exclusive-resource',codes)
        stale=next(i for i in report['issues'] if i['code']=='attempt-progress-stalled')
        self.assertEqual(stale['worker_id'],'W1')
        self.assertFalse(stale['recovery_candidate'])
        state['workers']['W2']['current_task']=None
        self.assertIn('worker-task-mismatch',{i['code'] for i in inspect(state,'2026-12-07T20:06:00Z')['issues']})

    def test_malformed_attempt_clock_never_falls_back_to_compatibility_owner(self):
        state=running()
        state['tasks'][0]['attempts_v4'][0]['heartbeat_at']=None
        report=inspect(state,OBSERVED)
        self.assertIn('unverifiable-admission-clock',{i['code'] for i in report['issues']})
        self.assertNotIn('expired-admission',{i['code'] for i in report['issues']})

    def test_no_active_attempt_does_not_reanimate_stale_owner(self):
        state=running()
        state['tasks'][0]['attempts_v4'][0]['state']='fenced'
        report=inspect(state,OBSERVED)
        self.assertEqual(report['running_admissions'],0)
        self.assertIn('running-without-active-attempt',{i['code'] for i in report['issues']})
        self.assertIn('slot-without-matching-running-owner',{i['code'] for i in report['issues']})
        summary=_summary(state)['current_tasks'][0]
        self.assertIsNone(summary['owner_worker_id'])
        self.assertEqual(summary['active_admissions'],[])


class SpeculativeSchedulerJoin(unittest.TestCase):
    def test_each_worker_uses_its_actual_attempt_provenance(self):
        state=claim(running(),'W2','B','2026-12-07T20:05:00Z','speculate')[0]
        raw=state['tasks'][0]
        observations={}
        for index,attempt in enumerate(raw['attempts_v4'],1):
            worker=attempt['worker_id']
            call={'schema':'lab-invocation-v1','id':f'12345678-1234-4234-8234-123456789ab{index}',
                  'started_at':attempt['started_at'],'execution_kind':'scheduled'}
            attempt['admission_provenance']={
                'schema':'lab-admission-provenance-v1','task_id':'R1','worker_id':worker,
                'run_id':attempt['run_id'],'generation':attempt['generation'],
                'command_id':'claim-'+attempt['id'],'automation_id':'auto-'+worker,
                'admitted_at':attempt['started_at'],'invocation':call,'token':'SECRET'}
            observations[worker]={'observed_at':'2026-12-07T20:12:00Z','automation':{
                'id':'auto-'+worker,'is_enabled':True,'run_details':{
                    'last_run':{'id':'physical-'+worker,'recorded_status':'completed',
                        'started_at':attempt['started_at'],'completed_at':'2026-12-07T20:11:01Z'},
                    'latest_result':{'run_id':'physical-'+worker,'created_at':'2026-12-07T20:11:00Z',
                        'content_truncated':False,'content_text':'Done.\nLAB_INVOCATION: '+call['id']}}}}
        # A compatibility view may still name an earlier attempt. It must not
        # supply either current worker's scheduler binding.
        raw['owner']['admission_provenance']={**deepcopy(raw['attempts_v4'][0]['admission_provenance']),
                                            'run_id':'wrong-old-run'}
        summary=_summary(state)
        self.assertIsNone(summary['current_tasks'][0]['owner_worker_id'])
        self.assertEqual({a['worker_id'] for a in summary['current_tasks'][0]['active_admissions']},{'W1','W2'})
        self.assertNotIn('wrong-old-run',json.dumps(summary))
        self.assertNotIn('SECRET',json.dumps(summary))
        snapshot={'verification':'verified','canonical_head':'a'*40,'revision':state['revision'],
                  'observed_at':'2026-12-07T20:12:00Z','current':summary}
        report=assess_schedulers(snapshot,{'W1':'auto-W1','W2':'auto-W2'},observations,
                                 observed_at='2026-12-07T20:12:01Z')
        for row in report['schedulers']:
            self.assertEqual(row['admission_runtime_binding'],'recorded-result-marker')
            self.assertEqual(row['runtime_evidence']['scheduler_run_id'],'physical-'+row['worker_id'])
        self.assertNotIn('SECRET',json.dumps(report))
        # A stale provenance record with the right worker is still not the
        # current attempt's identity.
        raw['attempts_v4'][1]['admission_provenance']['generation']=999
        current=_summary(state)['current_tasks'][0]['active_admissions']
        self.assertNotIn('admission_provenance',next(a for a in current if a['worker_id']=='W2'))
