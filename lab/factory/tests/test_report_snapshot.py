"""Fresh reporting must not recycle old blockers or confuse scheduler attempts."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
from report_snapshot import (capture, correlate_scheduler_result,
                             correlate_cultivation_occurrence, assess_schedulers, COORD)

NOW = '2026-12-04T16:00:00Z'
END = '2026-12-04T16:00:02Z'
OLD = '2026-11-27T17:46:00Z'
HEAD = 'a' * 40
NEW_HEAD = 'b' * 40


def pool():
    return {
        'schema': 'research-worker-pool-v2', 'revision': 1273, 'updated_at': OLD,
        'workers': {w: {'current_task': None} for w in ('W1', 'W2', 'W3')},
        '_engine': {'mode': 'running', 'journal': [{'type': 'needs_recovery'}]},
        '_storage': {'schema': 'lab-pool-storage-v1'},
        'tasks': [{
            'id': 'memory-capacity-control-review', 'kind': 'review', 'status': 'completed',
            '_archive': {'bucket': 0, 'index': 0},
            'attempt_history': [{'state': 'needs_recovery', 'token': 'old-lease-secret'}],
        }],
    }


class FakeAPI:
    def __init__(self, state=None):
        self.state = state if state is not None else pool()
        self.calls = []
        self.head_value = HEAD
        self.failure = None
        self.read_pin = None

    def head(self, branch):
        self.calls.append(('head', branch))
        if self.failure == 'head':
            raise OSError('secret-token-in-url')
        result = self.head_value
        self.head_value = NEW_HEAD  # Simulate an intervening canonical writer.
        return result

    def raw_pool(self, ref):
        self.calls.append(('raw_pool', ref))
        if self.failure == 'pool':
            raise OSError('secret-token-in-url')
        return deepcopy(self.state), 'c' * 40, self.read_pin or ref


def observe(api=None, **kwargs):
    times = iter((NOW, END, END))
    metadata = {'actor': 'FRONT_DESK', 'invocation_at': NOW, 'execution_kind': 'manual'}
    metadata.update(kwargs)
    return capture(api or FakeAPI(), clock=lambda: next(times), **metadata)


def automation(run_id='run-new', result_id='run-new', started=NOW, created=END):
    return {'run_details': {
        'last_run': {'id': run_id, 'recorded_status': 'in_progress', 'started_at': started},
        'latest_result': {'run_id': result_id, 'created_at': created,
                          'content_text': 'Historical recovery narrative must not leak into correlation'},
    }}


class SchedulerAudit(unittest.TestCase):
    def assess(self, record=None, snapshot=None, read_at=NOW):
        raw=record if record is not None else automation()
        return assess_schedulers(snapshot or observe(), {'W1':'saved-worker-1'},
            {'W1':{'observed_at':read_at,'automation':{
                'id':'saved-worker-1','is_enabled':True,'prompt':'SECRET-PROMPT',**raw}}},
            observed_at=END)

    def test_scheduler_result_is_not_binding_for_an_outstanding_admission(self):
        state=pool();state['workers']['W1']['current_task']='admitted-task'
        state['tasks'].append({'id':'admitted-task','kind':'research','status':'running',
                              'owner':{'worker_id':'W1','token':'SECRET-TOKEN'}})
        result=self.assess(snapshot=observe(FakeAPI(state)))
        row=result['schedulers'][0]
        self.assertEqual(row['current_task'],'admitted-task')
        self.assertEqual(row['result_association']['correlation'],'matches-last-recorded-attempt')
        self.assertEqual(row['admission_runtime_binding'],'unverified')
        self.assertEqual(row['process_liveness'],'unverified')
        self.assertNotIn('SECRET',json.dumps(result))

    def test_previous_failure_is_not_latest_attempt_failure(self):
        record=automation(created=OLD)
        record['run_details']['latest_result']['is_failure_message']=True
        result=self.assess(record)
        self.assertEqual([i['code'] for i in result['issues']],
                         ['previous-result-does-not-describe-latest-attempt'])

    def test_exact_current_failure_is_reported_without_cancelling_admission(self):
        record=automation();record['run_details']['last_run']['recorded_status']='failed'
        result=self.assess(record)
        self.assertEqual(result['issues'][0]['code'],'scheduler-recorded-failure')
        self.assertEqual(result['issues'][0]['admission_runtime_binding'],'unverified')

    def test_recorded_failed_attempt_without_output_is_visible(self):
        record=automation();record['run_details']['last_run']['recorded_status']='failed'
        record['run_details']['latest_result']=None
        result=self.assess(record)
        self.assertEqual(result['issues'][0]['code'],'scheduler-recorded-failure')
        self.assertEqual(result['schedulers'][0]['result_association']['correlation'],'no-result')

    def test_missing_wrong_or_stale_readback_never_means_disabled(self):
        for record,read_at in (({'id':'wrong'},NOW),({},OLD),({},'invalid')):
            result=self.assess(record,read_at=read_at)
            self.assertEqual(result['issues'][0]['code'],'scheduler-readback-unverified')
            self.assertNotIn('is_enabled',result['schedulers'][0])

    def test_deliberate_canonical_pause_is_not_classified_as_stall(self):
        snapshot=observe();snapshot['current']['mode']='paused'
        result=self.assess({'is_enabled':False},snapshot=snapshot)
        self.assertEqual(result['issues'],[])
        result=self.assess({'is_enabled':False})
        self.assertEqual(result['issues'][0]['code'],'registered-scheduler-disabled')

    def test_failed_canonical_read_cannot_become_healthy_scheduler_report(self):
        snapshot=observe();snapshot.update(verification='unverified',current=None)
        result=self.assess(snapshot=snapshot)
        self.assertEqual(result['verification'],'unverified')
        self.assertEqual(result['schedulers'],[])

    def test_malformed_runtime_readback_keeps_configuration_observed_without_crashing(self):
        for details in (['malformed'], {'last_run': [], 'latest_result': ['malformed']}):
            result=self.assess({'run_details':details})
            self.assertEqual(result['schedulers'][0]['verification'],'observed')
            self.assertEqual(result['schedulers'][0]['result_association']['correlation'],'unverified')
            self.assertEqual(result['schedulers'][0]['process_liveness'],'unverified')


class ReportSnapshot(unittest.TestCase):
    def test_fresh_head_is_pinned_even_when_branch_moves_during_read(self):
        api = FakeAPI()
        result = observe(api)
        self.assertEqual(api.calls, [('head', COORD), ('raw_pool', HEAD)])
        self.assertEqual(api.head_value, NEW_HEAD)
        self.assertEqual(result['canonical_head'], HEAD)
        self.assertEqual(result['revision'], 1273)
        self.assertEqual(result['observation_started_at'], NOW)
        self.assertEqual(result['observed_at'], END)

    def test_quiet_state_with_old_update_time_is_still_a_fresh_observation(self):
        result = observe()
        self.assertEqual(result['verification'], 'verified')
        self.assertEqual(result['state_updated_at'], OLD)
        self.assertEqual(result['current']['needs_recovery_task_ids'], [])

    def test_completed_task_does_not_reopen_from_archived_recovery_history(self):
        api = FakeAPI()
        before = deepcopy(api.state)
        result = observe(api)
        self.assertEqual(result['current']['current_tasks'], [])
        self.assertEqual(result['current']['task_counts']['completed'], 1)
        self.assertEqual(result['current']['needs_recovery_task_ids'], [])
        self.assertEqual(api.state, before)
        self.assertNotIn('old-lease-secret', json.dumps(result))

    def test_only_actual_current_statuses_are_classified_and_tokens_are_removed(self):
        state = pool()
        state['tasks'].extend([
            {'id': 'recover-now', 'status': 'needs_recovery', 'kind': 'plan',
             'owner': {'worker_id': 'W1', 'token': 'live-lease-secret', 'run_id': 'admitted-run'}},
            {'id': 'wait-source', 'status': 'blocked', 'phase': 'waiting_for_evidence'},
        ])
        result = observe(FakeAPI(state))
        self.assertEqual(result['current']['needs_recovery_task_ids'], ['recover-now'])
        self.assertEqual(result['current']['blocked_task_ids'], ['wait-source'])
        self.assertEqual(result['current']['current_tasks'][0]['owner_worker_id'], 'W1')
        self.assertIsNone(result['scheduler_run_id'])
        self.assertNotIn('live-lease-secret', json.dumps(result))
        self.assertNotIn('admitted-run', json.dumps(result))

    def test_failed_fresh_read_does_not_promote_old_current_claims(self):
        previous = observe()
        previous['current']['needs_recovery_task_ids'] = ['obsolete-blocker']
        previous['secret'] = 'metadata-secret'
        for failure in ('head', 'pool'):
            with self.subTest(failure=failure):
                api = FakeAPI()
                api.failure = failure
                result = observe(api, last_verified=previous)
                self.assertEqual(result['verification'], 'unverified')
                self.assertIsNone(result['current'])
                self.assertIsNone(result['canonical_head'])
                self.assertEqual(result['last_verified']['verification'], 'historical')
                self.assertEqual(result['last_verified']['revision'], 1273)
                for secret in ('obsolete-blocker', 'metadata-secret', 'secret-token-in-url'):
                    self.assertNotIn(secret, json.dumps(result))

    def test_failed_prior_observation_is_not_a_last_verified_snapshot(self):
        api = FakeAPI()
        api.failure = 'head'
        result = observe(api, last_verified={'verification': 'unverified'})
        self.assertNotIn('last_verified', result)

    def test_mismatched_pool_pin_is_unverified(self):
        api = FakeAPI()
        api.read_pin = NEW_HEAD
        result = observe(api)
        self.assertEqual(result['verification'], 'unverified')
        self.assertIsNone(result['current'])

    def test_incomplete_or_unknown_snapshot_never_becomes_an_empty_healthy_queue(self):
        examples = [None, {}, {**pool(), 'revision': True}, {**pool(), 'tasks': None},
                    {**pool(), 'updated_at': '2026-12-04T16:00:00'},
                    {**pool(), 'tasks': [{'id': 'unknown', 'status': 'mystery'}]},
                    {**pool(), 'workers': {'W1': {}}}]
        for state in examples:
            with self.subTest(state=state):
                api = FakeAPI()
                api.state = state
                result = observe(api)
                self.assertEqual(result['verification'], 'unverified')
                self.assertIsNone(result['current'])

    def test_scheduler_identity_is_caller_supplied_not_inferred_from_state(self):
        result = observe(actor='W3', execution_kind='scheduled', scheduler_run_id='actual-runtime-binding')
        self.assertEqual(result['actor'], 'W3')
        self.assertEqual(result['scheduler_run_id'], 'actual-runtime-binding')
        self.assertEqual(result['scheduler_identity_source'], 'caller-runtime-binding')
        self.assertEqual(result['process_liveness'], 'unverified')

    def test_missing_scheduler_identity_distinguishes_manual_and_unavailable(self):
        self.assertEqual(observe()['scheduler_identity_source'], 'not-applicable')
        scheduled = observe(actor='W3', execution_kind='scheduled')
        self.assertIsNone(scheduled['scheduler_run_id'])
        self.assertEqual(scheduled['scheduler_identity_source'], 'unavailable')
        self.assertEqual(scheduled['verification'], 'verified')

    def test_caller_identity_is_required_without_granting_authority(self):
        with self.assertRaises(ValueError):
            observe(actor=' ')
        result = observe(actor='engineering-reviewer')
        self.assertEqual(result['actor'], 'engineering-reviewer')
        self.assertNotIn('admission', result)


class SchedulerCorrelation(unittest.TestCase):
    def test_old_output_is_separate_from_new_recorded_invocation(self):
        result = correlate_scheduler_result(automation(result_id='run-old'))
        self.assertEqual(result['correlation'], 'different-run')
        self.assertEqual(result['last_run_status'], 'in_progress')
        self.assertEqual(result['process_liveness'], 'unverified')
        self.assertNotIn('content_text', result)

    def test_retry_reusing_run_id_does_not_reuse_previous_attempt_output(self):
        result = correlate_scheduler_result(automation(created=OLD))
        self.assertEqual(result['correlation'], 'predates-last-recorded-attempt')

    def test_matching_id_and_time_correlate_only_with_recorded_attempt(self):
        result = correlate_scheduler_result(automation())
        self.assertEqual(result['correlation'], 'matches-last-recorded-attempt')
        self.assertEqual(result['process_liveness'], 'unverified')

    def test_missing_ids_or_invalid_times_do_not_correlate(self):
        for record in (automation(run_id=None, result_id=None),
                       automation(started=None), automation(created='not-a-time'),
                       automation(created='2026-12-04T16:00:02')):
            with self.subTest(record=record):
                self.assertEqual(correlate_scheduler_result(record)['correlation'], 'unverified')

    def test_no_published_result_is_explicit(self):
        self.assertEqual(correlate_scheduler_result({'run_details': {'latest_result': None}})['correlation'], 'no-result')

    def test_unavailable_scheduler_metadata_is_not_proof_of_no_result(self):
        for record in ({}, {'run_details': None}, {'run_details': {'latest_result': {}}}):
            self.assertEqual(correlate_scheduler_result(record)['correlation'], 'unverified')


class CultivationOccurrenceCorrelation(unittest.TestCase):
    def record(self):
        return {
            'id': 'installed-curator', 'is_enabled': True, 'schedule_status': 'active',
            'is_self_owned_automation': False, 'prompt': 'private-saved-prompt',
            'run_details': {
                'last_run': {
                    'id': 'recorded-occurrence', 'recorded_status': 'in_progress',
                    'started_at': NOW, 'scheduled_for': '2026-12-04T16:05:00Z',
                    'completed_at': None,
                },
                'latest_result': {'run_id': 'old-occurrence', 'created_at': OLD,
                                  'content_text': 'private-old-report'},
            },
        }

    def correlate(self, record=None, **kwargs):
        metadata = {
            'configured_automation_id': 'installed-curator',
            'invocation_at': '2026-12-04T16:00:01Z', 'observed_at': END,
            'execution_kind': 'scheduled',
        }
        metadata.update(kwargs)
        return correlate_cultivation_occurrence(self.record() if record is None else record, **metadata)

    def test_actual_occurrence_does_not_become_physical_identity_or_admission(self):
        record = self.record()
        before = deepcopy(record)
        result = self.correlate(record)
        self.assertEqual(result['correlation'], 'adapter-correlated-occurrence')
        self.assertEqual(result['occurrence']['run_id'], 'recorded-occurrence')
        self.assertIsNone(result['scheduler_run_id'])
        self.assertEqual(result['scheduler_identity_source'], 'unavailable')
        self.assertEqual(result['process_liveness'], 'unverified')
        self.assertTrue(result['observation_only'])
        self.assertNotIn('admission', result)
        self.assertEqual(record, before)
        for secret in ('private-saved-prompt', 'private-old-report'):
            self.assertNotIn(secret, json.dumps(result))

    def test_self_owned_flag_cannot_authenticate_or_disqualify_occurrence(self):
        for flag in (True, False, None):
            record = self.record()
            record['is_self_owned_automation'] = flag
            self.assertEqual(self.correlate(record)['correlation'], 'adapter-correlated-occurrence')

    def test_manual_visitor_and_inline_prompt_are_not_scheduled_context(self):
        for kind in ('manual', 'visitor', None):
            result = self.correlate(execution_kind=kind)
            self.assertEqual(result['reason'], 'scheduled-invocation-context-required')
            self.assertIsNone(result['occurrence'])

    def test_exact_installed_enabled_automation_is_required(self):
        for patch in ({'id': 'another-job'}, {'is_enabled': False}, {'is_enabled': 1},
                      {'schedule_status': 'paused'}):
            with self.subTest(patch=patch):
                result = self.correlate({**self.record(), **patch})
                self.assertEqual(result['correlation'], 'unverified')
                self.assertIsNone(result['occurrence'])

    def test_terminal_missing_or_completed_current_record_is_rejected(self):
        for patch in ({'recorded_status': 'completed'}, {'recorded_status': 'failed'},
                      {'recorded_status': 'unknown'}, {'completed_at': END}, {'id': None}):
            record = self.record()
            record['run_details']['last_run'].update(patch)
            self.assertEqual(self.correlate(record)['reason'], 'current-nonterminal-record-required')
        record = self.record()
        del record['run_details']['last_run']['completed_at']
        self.assertEqual(self.correlate(record)['correlation'], 'unverified')

    def test_first_clock_and_observation_windows_fail_closed(self):
        for metadata in (
                {'invocation_at': '2026-12-04T15:59:59Z'},
                {'invocation_at': '2026-12-04T16:01:01Z', 'observed_at': '2026-12-04T16:01:02Z'},
                {'observed_at': '2026-12-04T16:10:02Z'},
                {'observed_at': NOW}, {'invocation_at': '2026-12-04T16:00:01'},
                {'observed_at': 'not-a-time'}):
            with self.subTest(metadata=metadata):
                self.assertEqual(self.correlate(**metadata)['correlation'], 'unverified')
        at_limit = self.correlate(invocation_at='2026-12-04T16:01:00Z',
                                  observed_at='2026-12-04T16:11:00Z')
        self.assertEqual(at_limit['correlation'], 'adapter-correlated-occurrence')

    def test_whole_second_clock_allows_only_subsecond_precision_difference(self):
        record = self.record()
        record['run_details']['last_run']['started_at'] = '2026-12-04T16:00:00.704892Z'
        self.assertEqual(self.correlate(record, invocation_at=NOW)['correlation'],
                         'adapter-correlated-occurrence')
        record['run_details']['last_run']['started_at'] = '2026-12-04T16:00:01Z'
        self.assertEqual(self.correlate(record, invocation_at=NOW)['reason'],
                         'start-outside-invocation-window')

    def test_old_output_and_explicit_no_result_do_not_block_current_occurrence(self):
        for previous in (None, {'run_id': 'recorded-occurrence', 'created_at': OLD}):
            record = self.record()
            record['run_details']['latest_result'] = previous
            result = self.correlate(record)
            self.assertEqual(result['correlation'], 'adapter-correlated-occurrence')
            # A reused ID stays the same deduplication key. This helper never
            # establishes whether the host has already consumed that key.
            self.assertEqual(result['occurrence']['run_id'], 'recorded-occurrence')

    def test_current_or_overlapping_output_is_not_an_unfinished_occurrence(self):
        for run_id in ('recorded-occurrence', 'overlapping-occurrence'):
            record = self.record()
            record['run_details']['latest_result'] = {'run_id': run_id, 'created_at': NOW}
            self.assertEqual(self.correlate(record)['reason'], 'result-conflicts-with-current-occurrence')

    def test_unknown_result_history_and_invalid_recorded_times_fail_closed(self):
        for previous in ({}, {'run_id': 'old', 'created_at': None}, 'unavailable'):
            record = self.record()
            record['run_details']['latest_result'] = previous
            self.assertEqual(self.correlate(record)['reason'], 'result-history-unavailable')
        record = self.record()
        del record['run_details']['latest_result']
        self.assertEqual(self.correlate(record)['reason'], 'result-history-unavailable')
        for field in ('started_at', 'scheduled_for'):
            record = self.record()
            record['run_details']['last_run'][field] = 'not-a-time'
            self.assertEqual(self.correlate(record)['reason'], 'valid-timestamps-required')

    def test_frozen_occurrence_cannot_switch_to_newer_row_or_reused_id_retry(self):
        frozen = self.correlate()['occurrence']
        self.assertEqual(self.correlate(frozen_occurrence=frozen)['correlation'],
                         'adapter-correlated-occurrence')
        for patch in ({'id': 'newer-occurrence'}, {'started_at': '2026-12-04T16:00:01Z'},
                      {'scheduled_for': '2026-12-04T16:06:00Z'}):
            record = self.record()
            record['run_details']['last_run'].update(patch)
            self.assertEqual(self.correlate(record, frozen_occurrence=frozen)['reason'],
                             'frozen-occurrence-changed')

    def test_frozen_occurrence_survives_long_work_but_requires_fresh_same_row(self):
        frozen = self.correlate()['occurrence']
        result = self.correlate(frozen_occurrence=frozen, observed_at='2026-12-04T16:30:00Z')
        self.assertEqual(result['correlation'], 'adapter-correlated-occurrence')
        self.assertEqual(result['occurrence'], frozen)
        self.assertEqual(result['observed_at'], '2026-12-04T16:30:00Z')
        self.assertIsNone(result['scheduler_run_id'])
        self.assertEqual(self.correlate(observed_at='2026-12-04T16:30:00Z')['reason'],
                         'observation-outside-invocation-window')
        altered = {**frozen, 'first_observed_at': '2026-12-04T16:20:00Z'}
        self.assertEqual(self.correlate(frozen_occurrence=altered,
                                       observed_at='2026-12-04T16:30:00Z')['correlation'], 'unverified')
        self.assertEqual(self.correlate(frozen_occurrence=frozen, observed_at=NOW)['correlation'],
                         'unverified')


if __name__ == '__main__':
    unittest.main()
