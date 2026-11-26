"""Exercise real host verification through the ordinary durable inbox adapter."""
from copy import deepcopy
from unittest.mock import patch
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))

import cultivation as cv
import cultivation_host as host
import method_host
import methods
from cartography_evals import no_change
from frontdesk import run as frontdesk_run
from runner import process, COORD, POOL
from test_adapter import FakeAPI as StateAPI
from test_frontdesk import AdminAPI, authorization
from test_methods import FakeAPI as MethodAPI, CATREF
from test_engine import cmd, FACT
from test_cultivation import installed, observation, CONFIG_REF


OBSREF = {'repository': methods.REPO, 'commit': 'd' * 40,
          'path': 'lab/factory/cultivation/observations/fixture.json'}


class API(StateAPI):
    def __init__(self):
        super().__init__()
        self.data.update(MethodAPI().documents)
        self.data[('main', method_host.POLICY_PATH)]['version'] = 2
        self.data[(COORD, POOL)] = installed()
        self.data[(OBSREF['commit'], OBSREF['path'])] = {
            **observation(), 'own_run_id': 'actual-scheduler-run'}
        self.data[(COORD, 'lab/factory/receipts/INDEX.json')] = {'commands': {}}

    def request(self, method, path, body=None):
        if method == 'GET' and path.startswith('compare/'):
            return {'status': 'ahead'}
        if method == 'GET' and path.startswith('git/ref/heads/'):
            return None
        raise AssertionError('Unexpected request: ' + path)

    def read(self, ref, path):
        return 'Existing immutable fixture evidence; no scientific execution.', 'e' * 40


class CultivationAdapter(unittest.TestCase):
    @patch('runner.now', return_value=FACT.now)
    def test_pending_exact_reviews_survive_actual_json_storage_and_receipt_recovery(self, _):
        from test_segmented_storage import FakeGit
        api = API()

        def send(typ, tid=None, data=None):
            command = cmd(api.data[(COORD, POOL)], typ, tid, data)
            source = {'commit': 'c' * 40, 'path': 'lab/factory/commands/' + command['id'] + '.json',
                      'branch': 'research/commands-curator', 'worker': 'CURATOR'}
            receipt = process(api, command, 'CURATOR', source, {'enabled': True})
            self.assertEqual(receipt['status'], 'accepted', receipt)
            return command, source, receipt

        _, _, opened = send('cultivation_open', data={'scheduler_run_id': 'actual-scheduler-run', 'scheduler_ref': OBSREF})
        tid = opened['response']['task_id']
        send('claim', tid)
        before = deepcopy(api.data[(COORD, POOL)])
        task = next(t for t in before['tasks'] if t['id'] == tid)
        prefix = 'lab/factory/cultivation/runs/' + tid + '/run/'
        artifact = {'branch': COORD, 'commit': 'b' * 40,
                    **{k: prefix + name for k, name in [('report_path', 'REPORT.md'), ('result_path', 'RESULT.json'),
                        ('methods_path', 'METHODS.json'), ('cultivation_path', 'CULTIVATION.json')]}}
        api.data[(artifact['commit'], artifact['methods_path'])] = {
            'schema': methods.BUNDLE_SCHEMA, 'task_id': tid, 'question_id': cv.PROJECT,
            'retrieval': {'outcome': 'candidates-found', 'queries': ['exact admitted inventory'],
                          'rationale': 'Read the pinned catalog.', 'catalog_ref': CATREF},
            'methods': [], 'uses': [], 'assessments': [], 'cartography': no_change()}
        api.data[(artifact['commit'], artifact['result_path'])] = {
            'task_id': tid, 'question_id': cv.PROJECT, 'worker_id': 'CURATOR', 'run_id': 'run',
            'evidence_class': 'existing-evidence-audit', 'scientific_verdict': 'pending-independent-review',
            'experiments_performed': False, 'new_derivations_performed': False}
        api.data[(artifact['commit'], artifact['cultivation_path'])] = {
            'schema': cv.SCHEMA, 'task_id': tid, 'mode': task['mode'], 'epoch': task['snapshot']['epoch'],
            'basis': 'existing-evidence-only', 'experiments_performed': False, 'new_derivations_performed': False,
            'coverage': 'complete', 'outcome': 'self-review-ineligible',
            'dispositions': [{'item_id': row['id'], 'status': 'pending-review', 'reason': 'Independent exact review required.'}
                             for row in task['inventory']], 'experiment_requests': [],
            'review_requests': deepcopy(task['target_methods']), 'amendments': []}
        command, source, receipt = send('complete', tid, {'artifact': artifact})
        after = api.data[(COORD, POOL)]
        reviews = [t for t in after['tasks'] if t.get('origin') == 'cultivation-exact-method-review']
        self.assertEqual(len(reviews), len(task['target_methods']))
        self.assertTrue(reviews)

        # Production persistence serializes both the manifest and archive blobs.
        # In-memory deepcopy fixtures alone miss tuple -> JSON-array changes.
        git = FakeGit(before)
        _, sha = git.json(COORD, POOL)
        git.put(COORD, POOL, after, sha, 'complete maintenance with exact reviews')
        restored, _ = git.json(COORD, POOL)
        self.assertEqual(restored, after)
        api.data[(COORD, POOL)] = restored
        api.data.pop((COORD, 'lab/factory/receipts/CURATOR/' + command['id'] + '.json'))
        with patch('runner.host_facts', side_effect=AssertionError('Do not repeat accepted completion')):
            recovered = process(api, command, 'CURATOR', source, {'enabled': True})
        self.assertEqual(recovered, receipt)
        self.assertEqual(api.data[(COORD, POOL)], restored)

    @patch('runner.now', return_value=FACT.now)
    def test_full_open_claim_audit_complete_and_scheduler_ack(self, _):
        api = API()

        def send(typ, tid=None, data=None):
            command = cmd(api.data[(COORD, POOL)], typ, tid, data)
            source = {'commit': 'c' * 40, 'path': 'lab/factory/commands/' + command['id'] + '.json',
                      'branch': 'research/commands-curator', 'worker': 'CURATOR'}
            receipt = process(api, command, 'CURATOR', source, {'enabled': True})
            self.assertEqual(receipt['status'], 'accepted', receipt)
            return receipt

        r = send('cultivation_open', data={'scheduler_run_id': 'actual-scheduler-run', 'scheduler_ref': OBSREF})
        tid = r['response']['task_id']
        send('claim', tid)
        state = api.data[(COORD, POOL)]
        task = next(t for t in state['tasks'] if t['id'] == tid)
        self.assertEqual(task['owner']['method_policy_version'], 2)
        prefix = 'lab/factory/cultivation/runs/' + tid + '/run/'
        artifact = {'branch': COORD, 'commit': 'b' * 40,
                    **{k: prefix + name for k, name in [('report_path', 'REPORT.md'), ('result_path', 'RESULT.json'),
                        ('methods_path', 'METHODS.json'), ('cultivation_path', 'CULTIVATION.json')]}}
        assessments = []
        for ref in task['target_methods']:
            definition, _ = method_host.source_method(api, ref, state)
            assessments.append({'method_ref': ref, 'verdict': 'supported-within-scope', 'scope': definition['scope'],
                                'rationale': 'Fixture asserts only its explicitly declared scope.', 'evidence': definition['evidence']})
        api.data[(artifact['commit'], artifact['methods_path'])] = {
            'schema': methods.BUNDLE_SCHEMA, 'task_id': tid, 'question_id': cv.PROJECT,
            'retrieval': {'outcome': 'candidates-found', 'queries': ['exact admitted inventory'],
                          'rationale': 'Read the pinned catalog.', 'catalog_ref': CATREF},
            'methods': [], 'uses': [], 'assessments': assessments, 'cartography': no_change()}
        api.data[(artifact['commit'], artifact['result_path'])] = {
            'task_id': tid, 'question_id': cv.PROJECT, 'worker_id': 'CURATOR', 'run_id': 'run',
            'evidence_class': 'existing-evidence-audit', 'scientific_verdict': 'scoped-audit',
            'experiments_performed': False, 'new_derivations_performed': False}
        api.data[(artifact['commit'], artifact['cultivation_path'])] = {
            'schema': cv.SCHEMA, 'task_id': tid, 'mode': task['mode'], 'epoch': task['snapshot']['epoch'],
            'basis': 'existing-evidence-only', 'experiments_performed': False, 'new_derivations_performed': False,
            'coverage': 'complete', 'outcome': 'progress', 'scheduler_ref': OBSREF,
            'dispositions': [{'item_id': row['id'], 'status': 'disposed', 'reason': 'Exact fixture assessment.'}
                             for row in task['inventory']], 'experiment_requests': [], 'review_requests': [], 'amendments': []}
        send('complete', tid, {'artifact': artifact})
        state = api.data[(COORD, POOL)]
        catalog = method_host.project(api, state, write=False)
        self.assertTrue(any(m['review_state'] == 'supported-within-scope' for m in catalog['methods']))
        effect = state['_engine']['cultivation']['pending_effect']
        send('cultivation_schedule_prepare', data={'generation': effect['generation'], 'scheduler_ref': OBSREF})
        # Simulate the external adapter's actual readback, not just its requested label.
        api.data[(OBSREF['commit'], OBSREF['path'])] = observation(effect['enabled'], effect['hours'])
        send('cultivation_schedule_ack', data={'generation': effect['generation'], 'scheduler_ref': OBSREF})
        state = api.data[(COORD, POOL)]
        self.assertIsNone(state['_engine']['cultivation']['pending_effect'])
        self.assertEqual(state['_engine']['cultivation']['scheduler']['state'], 'enabled')

    def test_expired_install_observation_records_rejection_without_poisoning_gateway(self):
        auth = authorization()
        auth['command']['type'] = 'install_cultivation'
        auth['command']['data'] = {'config_ref': CONFIG_REF}
        api = AdminAPI(auth)
        from machine import Rejected
        with patch.object(host, 'installation', side_effect=Rejected('Scheduler observation must be fresh')):
            receipts = frontdesk_run(api)
        self.assertEqual(receipts[0]['status'], 'rejected')
        self.assertEqual(frontdesk_run(api), [])
        self.assertNotIn('cultivation', api.data[(COORD, POOL)]['_engine'])


if __name__ == '__main__':
    unittest.main()
