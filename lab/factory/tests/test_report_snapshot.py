"""Fresh reporting must not recycle old blockers or confuse scheduler attempts."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
from report_snapshot import capture, correlate_scheduler_result, COORD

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


if __name__ == '__main__':
    unittest.main()
