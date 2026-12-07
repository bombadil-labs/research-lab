"""Exercise integrated canonical/effect/scheduler evidence, not green-job inference."""
from copy import deepcopy
import json
import unittest
from execution_provenance import POLICY
from liveness_audit import inspect
from report_snapshot import _summary, assess_schedulers
from test_execution_provenance import admission, scheduler
from test_effect_monitoring import effects


class MonitoringIntegration(unittest.TestCase):
    def test_canonical_invariants_do_not_hide_external_debt(self):
        state = effects(); state['revision'] = 12
        result = inspect(state, '2026-12-07T18:00:00Z')
        self.assertEqual(result['canonical_issue_count'], 0)
        self.assertEqual(result['issue_count'], 2)
        self.assertEqual(result['external_effects']['pending_effect_counts'],
                         {'NotifyDelegatedSelection': 1, 'ResumeUserPausedWorkers': 1})
        self.assertEqual({item['code'] for item in result['issues']}, {'external-effect-unresolved'})

    def test_exact_recorded_result_marker_is_visible_in_combined_audit(self):
        _, state, _ = admission()
        state['tasks'][0]['owner']['admission_provenance']['token'] = 'SECRET'
        snapshot = {'verification': 'verified', 'canonical_head': 'a' * 40,
                    'revision': state['revision'], 'observed_at': '2026-11-15T04:02:00Z',
                    'current': _summary(state)}
        report = assess_schedulers(snapshot, {'W1': 'a'},
            {'W1': {'observed_at': '2026-11-15T04:02:00Z',
                    'automation': {**scheduler(), 'is_enabled': True}}},
            observed_at='2026-11-15T04:02:01Z')
        self.assertEqual(report['schedulers'][0]['admission_runtime_binding'], 'recorded-result-marker')
        self.assertEqual(report['schedulers'][0]['process_liveness'], 'unverified')
        self.assertNotIn('SECRET', json.dumps(snapshot))
        self.assertNotIn('host-token', json.dumps(report))

    def test_unmarked_admission_has_an_explicit_dependency_not_false_health(self):
        _, state, _ = admission(invocation=False)
        snapshot = {'verification': 'verified', 'canonical_head': 'a' * 40,
                    'revision': state['revision'], 'observed_at': '2026-11-15T04:02:00Z',
                    'current': _summary(state)}
        report = assess_schedulers(snapshot, {'W1': 'a'},
            {'W1': {'observed_at': '2026-11-15T04:02:00Z',
                    'automation': {**scheduler(), 'is_enabled': True}}},
            observed_at='2026-11-15T04:02:01Z')
        self.assertEqual(report['issues'][0]['code'], 'admission-runtime-binding-unavailable')
        self.assertEqual(report['schedulers'][0]['admission_runtime_binding'], 'unverified')


if __name__ == '__main__':
    unittest.main()
