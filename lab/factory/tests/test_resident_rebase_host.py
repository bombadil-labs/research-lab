"""Host revalidation of unchanged resident commands after real CAS races."""
from copy import deepcopy
from dataclasses import replace
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))

import cultivation as cv
import cultivation_host
import methods
import runner
from cartography_evals import no_change, reported_breakdown
from machine import apply, digest, Principal, Rejected, task
from runner import COORD, POOL, process
from test_adapter import FakeAPI
from test_cultivation import EMPTY, installed, request as experiment_request
from test_engine import FACT, HUMAN, REF, W1, W2, cmd, record
from test_methods import FakeAPI as MethodAPI, M, MREF, SEEDREF


def source(command):
    return {'commit': 'c' * 40, 'branch': 'research/commands-w1', 'worker': 'W1',
            'path': 'lab/factory/commands/' + command['id'] + '.json'}


class RaceAPI(FakeAPI):
    """Publish another valid transition immediately before the first POOL CAS."""
    def __init__(self, concurrent, status=409):
        super().__init__()
        self.concurrent = concurrent
        self.status = status
        self.reads = []
        self.requests = []
        self.pool_writes = 0
        # The expected base revision must itself have a journal event.
        initial = self.data[(COORD, POOL)]
        self.data[(COORD, POOL)] = apply(
            initial, cmd(initial, 'inspect', None, cid='initial-inspection'),
            Principal('W3'), FACT)[0]

    def json(self, ref, path):
        self.reads.append(('json', ref, path))
        return super().json(ref, path)

    def read(self, ref, path):
        self.reads.append(('read', ref, path))
        return 'Pinned immutable engineering evidence.', 'e' * 40

    def request(self, method, path, body=None):
        self.requests.append((method, path))
        if method == 'GET' and path.startswith('compare/'):
            return {'status': 'ahead'}
        raise AssertionError('Unexpected host request: ' + path)

    def put(self, branch, path, data, sha=None, message=''):
        if (branch, path) == (COORD, POOL) and self.concurrent:
            concurrent, self.concurrent = self.concurrent, None
            before = self.data[(COORD, POOL)]
            self.data[(COORD, POOL)] = concurrent(deepcopy(before))
            self.revisions[(COORD, POOL)] += 1
            raise HTTPError('https://fixture.invalid/pool', self.status,
                            'Concurrent canonical transition', {}, None)
        if (branch, path) == (COORD, POOL):
            self.pool_writes += 1
        return super().put(branch, path, data, sha, message)


def competing_claim(current):
    return apply(current, cmd(current, 'claim', 'b', cid='concurrent-claim'), W2, FACT)[0]


class ResidentHostRebase(unittest.TestCase):
    @patch('runner.now', return_value=FACT.now)
    def test_cas_retry_rebuilds_facts_with_same_command_for_409_and_422(self, _):
        for status in (409, 422):
            with self.subTest(status=status):
                api = RaceAPI(competing_claim, status)
                original = cmd(api.data[(COORD, POOL)], 'claim', 'a', cid='resident-claim')
                frozen = deepcopy(original)
                with patch('runner.host_facts', wraps=runner.host_facts) as facts:
                    receipt = process(api, original, 'W1', source(original), {'enabled': True})
                self.assertEqual(receipt['status'], 'accepted', receipt.get('reason'))
                self.assertEqual(facts.call_count, 2)
                calls = facts.call_args_list
                self.assertEqual([x.args[2]['revision'] for x in calls],
                                 [frozen['expected_revision'], frozen['expected_revision'] + 1])
                self.assertTrue(all(x.args[1] == frozen for x in calls))
                self.assertEqual(api.reads.count(('json', 'main', 'lab/factory/CONTROL.json')), 2)
                self.assertEqual(original, frozen)
                after = api.data[(COORD, POOL)]
                self.assertEqual(after['_engine']['journal'][-1]['command'], frozen)
                self.assertEqual(task(after, 'b')['owner']['worker_id'], 'W2')
                self.assertEqual(task(after, 'a')['owner']['worker_id'], 'W1')
                self.assertEqual(receipt['revision_rebase']['applied_on_revision'],
                                 frozen['expected_revision'] + 1)
                self.assertEqual(receipt['fingerprint'],
                                 digest({'command': frozen, 'principal': ['W1', 'worker']}))
                self.assertEqual(api.pool_writes, 1)

    @patch('runner.now', return_value=FACT.now)
    def test_retry_rejects_new_capacity_contention_or_manual_hold(self, _):
        def full(current):
            current = competing_claim(current)
            return apply(current, cmd(current, 'claim', 'c', cid='other-science'),
                         Principal('W3'), FACT)[0]

        def hold(current):
            return apply(current, cmd(current, 'pause', None, cid='human-pause'), HUMAN,
                         replace(FACT, user_decision={'decision_ref': 'actual-fixture-user'}))[0]

        for change, reason in ((full, 'Research capacity'), (hold, 'lab not running')):
            with self.subTest(reason=reason):
                api = RaceAPI(change)
                command = cmd(api.data[(COORD, POOL)], 'claim', 'a', cid='blocked-claim')
                frozen = deepcopy(command)
                with patch('runner.host_facts', wraps=runner.host_facts) as facts:
                    receipt = process(api, command, 'W1', source(command), {'enabled': True})
                self.assertEqual(receipt['status'], 'rejected')
                self.assertIn(reason, receipt['reason'])
                self.assertEqual(facts.call_count, 2)
                self.assertEqual(command, frozen)
                self.assertEqual(task(api.data[(COORD, POOL)], 'a')['status'], 'ready')
                self.assertEqual(api.pool_writes, 0)

    @patch('runner.now', return_value=FACT.now)
    def test_completion_revalidates_exact_artifact_then_recovers_embedded_receipt(self, _):
        def inspect(current):
            return apply(current, cmd(current, 'inspect', None, cid='concurrent-inspection'),
                         W2, FACT)[0]

        api = RaceAPI(inspect)
        initial = api.data[(COORD, POOL)]
        api.data[(COORD, POOL)] = apply(initial, cmd(initial, 'claim', 'a'), W1, FACT)[0]
        api.data[(REF['commit'], REF['result_path'])] = {
            'task_id': 'a', 'question_id': 'q', 'evidence_class': 'exact-finite-test',
            'scientific_verdict': 'negative-with-scope'}
        api.data[(REF['commit'], REF['bundle_path'])] = record()['bundle']
        command = cmd(api.data[(COORD, POOL)], 'complete', 'a',
                      {'artifact': deepcopy(REF)}, cid='pinned-completion')
        frozen = deepcopy(command)
        with patch('runner.verified_artifact', wraps=runner.verified_artifact) as verify:
            receipt = process(api, command, 'W1', source(command), {'enabled': True})
        self.assertEqual(receipt['status'], 'accepted', receipt.get('reason'))
        self.assertEqual(verify.call_count, 2)
        self.assertTrue(all(x.args[1] == REF for x in verify.call_args_list))
        for kind, path in (('read', 'report_path'), ('json', 'result_path'), ('json', 'bundle_path')):
            self.assertEqual(api.reads.count((kind, REF['commit'], REF[path])), 2)
        self.assertEqual(command, frozen)
        self.assertEqual(receipt['id'], frozen['id'])
        self.assertEqual(receipt['fingerprint'],
                         digest({'command': frozen, 'principal': ['W1', 'worker']}))
        after = deepcopy(api.data[(COORD, POOL)])
        self.assertEqual(after['_engine']['journal'][-1]['command'], frozen)
        self.assertEqual(task(after, 'a')['result']['commit'], REF['commit'])
        self.assertEqual(len([t for t in after['tasks'] if t.get('target_task') == 'a']), 1)
        self.assertEqual(api.pool_writes, 1)

        # A lost receipt does not reopen the now-terminal owner or reread the
        # original immutable evidence; accepted embedded state is authoritative.
        api.data.pop((COORD, 'lab/factory/receipts/W1/' + command['id'] + '.json'))
        with patch('runner.host_facts', side_effect=AssertionError('Accepted facts must not be repeated')):
            recovered = process(api, command, 'W1', source(command), {'enabled': True})
        self.assertEqual(recovered, receipt)
        self.assertEqual(api.data[(COORD, POOL)], after)
        self.assertEqual(api.pool_writes, 1)


def inspection_fixture():
    api = MethodAPI()
    current = {'id': 'maint-fixture', 'kind': 'maintenance', 'mode': 'audit',
               'owner': {'worker_id': 'CURATOR', 'run_id': 'run'},
               'snapshot': deepcopy(EMPTY), 'target_methods': [deepcopy(MREF)],
               'inventory': [{'id': 'exact-method', 'method_ref': deepcopy(MREF)}]}
    prefix = 'lab/factory/cultivation/runs/maint-fixture/run/'
    artifact = {'branch': COORD, 'commit': 'b' * 40,
                **{key: prefix + filename for key, filename in
                   [('report_path', 'REPORT.md'), ('result_path', 'RESULT.json'),
                    ('methods_path', 'METHODS.json'), ('cultivation_path', 'CULTIVATION.json')]}}
    result = {'worker_id': 'CURATOR', 'run_id': 'run', 'evidence_class': 'existing-evidence-audit'}
    bundle = {'schema': methods.BUNDLE_SCHEMA, 'task_id': current['id'],
              'question_id': cv.PROJECT, 'methods': [], 'uses': [], 'assessments': [],
              'cartography': no_change()}
    body = {'schema': cv.SCHEMA, 'task_id': current['id'], 'mode': 'audit',
            'epoch': EMPTY['epoch'], 'experiments_performed': False,
            'new_derivations_performed': False, 'basis': 'existing-evidence-only',
            'coverage': 'partial', 'outcome': 'inspected', 'dispositions': [],
            'experiment_requests': [], 'review_requests': [], 'amendments': []}
    api.documents[(artifact['commit'], artifact['methods_path'])] = bundle
    api.documents[(artifact['commit'], artifact['cultivation_path'])] = body
    return api, artifact, current, result, bundle, body


class InspectionOnlyHostFacts(unittest.TestCase):
    def verify(self, api, artifact, current, result):
        with patch('cultivation_host.current_snapshot', return_value=deepcopy(EMPTY)):
            return cultivation_host.verify_pass(api, artifact, current, result, installed(), FACT.now)

    def test_empty_validated_sidecar_is_inspection_only_regardless_of_worker_marker(self):
        api, artifact, current, result, bundle, body = inspection_fixture()
        body['inspection_only'] = False
        result['inspection_only'] = False
        bundle['inspection_only'] = False
        verified = self.verify(api, artifact, current, result)
        self.assertIs(verified['inspection_only'], True)
        self.assertEqual(verified['assessments'], [])
        self.assertEqual(verified['new_methods'], [])

    def test_empty_methods_with_graph_records_cannot_claim_inspection_only(self):
        api, artifact, current, result, bundle, body = inspection_fixture()
        bundle['cartography'] = reported_breakdown()
        body['inspection_only'] = result['inspection_only'] = bundle['inspection_only'] = True
        verified = self.verify(api, artifact, current, result)
        self.assertEqual(bundle['methods'], [])
        self.assertTrue(bundle['cartography']['constraints'])
        self.assertIs(verified['inspection_only'], False)
        # A contradictory no-change label must fail the actual schema check.
        bundle['cartography']['disposition'] = 'no-change'
        with self.assertRaises(Rejected):
            self.verify(api, artifact, current, result)

    def test_requests_and_assessments_remain_semantic_changes(self):
        for kind in ('experiment', 'review', 'assessment', 'progress'):
            with self.subTest(kind=kind):
                api, artifact, current, result, bundle, body = inspection_fixture()
                body['inspection_only'] = result['inspection_only'] = bundle['inspection_only'] = True
                if kind == 'experiment':
                    body['experiment_requests'] = [experiment_request()]
                elif kind == 'review':
                    body['review_requests'] = [deepcopy(MREF)]
                elif kind == 'assessment':
                    bundle['assessments'] = [{
                        'method_ref': deepcopy(MREF), 'verdict': 'supported-within-scope',
                        'scope': M['scope'], 'rationale': 'Independently inspect the exact scoped fixture.',
                        'evidence': [deepcopy(SEEDREF)]}]
                else:
                    body['outcome'] = 'progress'
                verified = self.verify(api, artifact, current, result)
                self.assertIs(verified['inspection_only'], False)


if __name__ == '__main__':
    unittest.main()
