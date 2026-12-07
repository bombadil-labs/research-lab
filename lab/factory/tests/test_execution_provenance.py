"""An admission source is durable; a newest scheduler row is never its identity."""
from copy import deepcopy
from dataclasses import replace
import json
import unittest
from test_engine import state, cmd, FACT, W1, NOW
from machine import apply, replay, Rejected
from execution_provenance import POLICY, correlate

CALL = {'schema': 'lab-invocation-v1', 'id': '12345678-1234-4234-8234-123456789abc',
        'started_at': '2026-11-15T03:59:58Z', 'execution_kind': 'scheduled'}
SOURCE = {'branch': 'research/commands-w1', 'commit': 'a' * 40,
          'blob_sha': 'b' * 40, 'path': 'lab/factory/commands/claim-7.json',
          'admission_provenance_policy': POLICY}


def admission(invocation=True):
    start = state(); command = cmd(start, 'claim')
    if invocation:
        command['invocation'] = deepcopy(CALL)
    result, receipt = apply(start, command, W1, replace(FACT, command_ref=SOURCE))
    return start, result, receipt


def scheduler():
    return {'id': 'a', 'run_details': {
        'last_run': {'id': 'physical-run', 'recorded_status': 'completed',
                     'started_at': '2026-11-15T03:59:55Z', 'completed_at': '2026-11-15T04:01:01Z'},
        'latest_result': {'run_id': 'physical-run', 'created_at': '2026-11-15T04:01:00Z',
                          'content_truncated': False, 'content_text': 'Completed work.\nLAB_INVOCATION: ' + CALL['id']}}}


class AdmissionProvenanceTests(unittest.TestCase):
    def test_owner_and_receipt_keep_exact_source_but_do_not_invent_physical_identity(self):
        _, result, receipt = admission()
        record = result['tasks'][0]['owner']['admission_provenance']
        self.assertEqual(record, receipt['response']['admission_provenance'])
        self.assertEqual(record['command_ref']['commit'], 'a' * 40)
        self.assertEqual(record['invocation'], CALL)
        self.assertIsNone(record['scheduler_run_id'])
        self.assertEqual(record['scheduler_binding'], 'unavailable')
        self.assertNotIn('host-token', json.dumps(record))

    def test_exact_replay_and_lost_receipt_keep_same_identity(self):
        start, result, receipt = admission()
        rebuilt = replay(start, result['_engine']['journal'], result['_engine']['contexts'])
        self.assertEqual(result, rebuilt)
        command = result['_engine']['journal'][0]['command']
        again, returned = apply(result, command, W1, FACT)
        self.assertEqual(again, result)
        self.assertEqual(receipt, returned)

    def test_legacy_replay_is_unchanged_and_missing_invocation_does_not_block_work(self):
        start = state(); command = cmd(start, 'claim')
        legacy, _ = apply(start, command, W1, FACT)
        self.assertNotIn('admission_provenance', legacy['tasks'][0]['owner'])
        self.assertEqual(replay(start, legacy['_engine']['journal'], legacy['_engine']['contexts']), legacy)
        _, modern, _ = admission(invocation=False)
        self.assertIsNone(modern['tasks'][0]['owner']['admission_provenance']['invocation'])

    def test_caller_cannot_assert_a_physical_run_or_reuse_inconsistent_identity(self):
        command = cmd(state(), 'claim'); command['invocation'] = {**CALL, 'scheduler_run_id': 'guessed'}
        with self.assertRaises(Rejected):
            apply(state(), command, W1, replace(FACT, command_ref=SOURCE))
        command['invocation'] = {**CALL, 'started_at': '2026-11-15T05:00:00Z'}
        with self.assertRaises(Rejected):
            apply(state(), command, W1, replace(FACT, command_ref=SOURCE))
        command['invocation'] = {**CALL, 'execution_kind': []}
        with self.assertRaises(Rejected):
            apply(state(), command, W1, replace(FACT, command_ref=SOURCE))

    def test_exact_terminal_result_correlates_without_claiming_liveness(self):
        _, result, _ = admission(); provenance = result['tasks'][0]['owner']['admission_provenance']
        observed = correlate(provenance, scheduler(), '2026-11-15T04:02:00Z')
        self.assertEqual(observed['binding'], 'recorded-result-marker')
        self.assertEqual(observed['scheduler_run_id'], 'physical-run')
        self.assertEqual(observed['process_liveness'], 'unverified')

    def test_overlap_retry_old_output_missing_marker_and_wrong_job_cannot_bind(self):
        _, result, _ = admission(); provenance = result['tasks'][0]['owner']['admission_provenance']
        bad = []
        row = scheduler(); row['run_details']['last_run']['id'] = 'overlapping-run'; bad.append(row)
        row = scheduler(); row['run_details']['last_run']['started_at'] = '2026-11-15T04:01:30Z'; bad.append(row)
        row = scheduler(); row['run_details']['latest_result']['content_text'] = 'old report'; bad.append(row)
        row = scheduler(); row['run_details']['latest_result']['content_text'] += '\nLAB_INVOCATION: ' + CALL['id']; bad.append(row)
        row = scheduler(); row['id'] = 'different-automation'; bad.append(row)
        row = scheduler(); row['run_details']['latest_result']['content_truncated'] = True; bad.append(row)
        row = scheduler(); row['run_details']['last_run']['recorded_status'] = 'in_progress'; bad.append(row)
        for row in bad:
            with self.subTest(row=row):
                self.assertEqual(correlate(provenance, row, '2026-11-15T04:02:00Z')['binding'], 'unavailable')

    def test_v4_attempt_and_compatibility_owner_retain_same_provenance(self):
        start = state(); start['_engine']['attempt_mode'] = 'v4'
        command = cmd(start, 'claim'); command['invocation'] = deepcopy(CALL)
        result, receipt = apply(start, command, W1, replace(FACT, command_ref=SOURCE))
        task = result['tasks'][0]
        self.assertEqual(task['attempts_v4'][0]['admission_provenance'], task['owner']['admission_provenance'])
        self.assertEqual(replay(start, result['_engine']['journal'], result['_engine']['contexts']), result)


if __name__ == '__main__':
    unittest.main()
