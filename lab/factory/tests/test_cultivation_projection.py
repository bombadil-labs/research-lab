"""Cultivation displays current work, without changing admitted inventory or state."""
from copy import deepcopy
from pathlib import Path
import json
import sys
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
import cultivation
import knowledge
import method_host
import methods
import projection_cache
import runner
from machine import Rejected, digest
from test_cultivation import installed
from test_engine import CONTROL
from test_methods import FakeAPI as MethodAPI, M, SEEDS, SEEDREF


VIEW = 'lab/factory/knowledge/CULTIVATION.json'
HEAD = '9' * 40


def control():
    out = deepcopy(CONTROL)
    out['graph_projection_policy'] = projection_cache.POLICY
    out['cultivation_dispatch'] = {
        'version': 1, 'enabled': True, 'mode': 'backlog-first',
        'worker_id': 'CURATOR', 'automation_id': 'maintenance-job',
        'decision_ref': 'fixture-user-cultivation-dispatch'}
    return out


class ProjectionAPI(MethodAPI):
    """Immutable source fixtures plus replaceable projection files and CAS failure."""
    def __init__(self, state, cfg):
        super().__init__()
        seeds = deepcopy(SEEDS)
        seeds['records'] = [deepcopy(next(r for r in SEEDS['records']
                                         if r['method']['id'] == M['id']))]
        self.documents[(SEEDREF['commit'], SEEDREF['path'])] = seeds
        self.documents[('main', projection_cache.SEED_PATH)] = {'schema': 'fixture-seeds'}
        self.documents[('main', 'lab/factory/CONTROL.json')] = deepcopy(cfg)
        self.documents[(runner.COORD, runner.POOL)] = deepcopy(state)
        self.calls = []
        self.conflict_state = None
        self.failed_view_writes = 0

    def head(self, branch):
        self.calls.append(('head', branch))
        return HEAD

    def key(self, ref, path):
        if (ref, path) in self.documents:
            return ref, path
        if ref == HEAD:
            return (runner.COORD, path) if (runner.COORD, path) in self.documents else ('main', path)
        return ref, path

    def json(self, ref, path):
        self.calls.append(('json', ref, path))
        value = self.documents.get(self.key(ref, path))
        return deepcopy(value), digest(value)[:40] if value is not None else None

    def read(self, ref, path):
        value, sha = self.json(ref, path)
        return (json.dumps(value) if value is not None else None), sha

    def put(self, branch, path, body, sha=None, message=None):
        if path == VIEW and self.conflict_state is not None:
            self.documents[(runner.COORD, runner.POOL)] = deepcopy(self.conflict_state)
            self.conflict_state = None
            self.failed_view_writes += 1
            raise HTTPError('fixture://projection', 409, 'Concurrent accepted state', {}, None)
        if sha is not None:
            current = self.documents.get((branch, path))
            assert sha == digest(current)[:40]
        super().put(branch, path, body, sha, message)

    def rebuild(self, api, state):
        catalog = method_host.project(api, state)
        graph = methods.extend_graph(knowledge.project([]), catalog)
        api.put(runner.COORD, projection_cache.GRAPH_PATH, graph)
        return {'nodes': len(graph['nodes']), 'assertions': len(graph['assertions']),
                'digest': graph['content_sha256']}


def fixture():
    state = installed()
    # These synthetic existing rows keep this test focused on display refresh.
    state['questions'] = []
    state['tasks'] = [{'id': 'source-work', 'kind': 'research', 'status': 'ready',
                       'question_id': 'fixture', 'owner': None, 'authored_by': []}]
    cfg = control()
    api = ProjectionAPI(state, cfg)
    catalog = method_host.project(api, state, write=False)
    cached = cultivation.snapshot(catalog, state, state['_engine']['cultivation']['config'])
    state['_engine']['cultivation']['inventory'] = deepcopy(cached)
    api.documents[(runner.COORD, runner.POOL)] = deepcopy(state)
    projection_cache.project_verified(api, state, cfg, api.rebuild)
    api.writes.clear()
    api.calls.clear()
    return state, cfg, api, catalog, cached


def dispose_and_finish(state, cached):
    out = deepcopy(state)
    for row in cached['items']:
        out['_engine']['cultivation']['dispositions'][row['id']] = {
            'status': 'disposed', 'inspection_fingerprint': row['inspection_fingerprint']}
    out['tasks'][0].update(status='completed', result={'commit': 'f' * 40})
    out['revision'] += 1
    return out


class CultivationProjection(unittest.TestCase):
    def test_current_display_removes_disposed_items_and_completed_obligations(self):
        state, cfg, api, catalog, cached = fixture()
        self.assertTrue(cached['items'])
        self.assertEqual(cached['research_obligations'], ['source-work'])
        current = dispose_and_finish(state, cached)
        api.documents[(runner.COORD, runner.POOL)] = deepcopy(current)
        before = deepcopy(current)
        # The verified catalog remains reusable; current inventory still depends
        # on dispositions and task state outside the catalog's source digest.
        with patch('method_host.project', wraps=method_host.project) as rebuild:
            runner.refresh_views(api, current)
        rebuild.assert_not_called()
        body = api.documents[(runner.COORD, VIEW)]
        self.assertEqual(body['inventory']['items'], [])
        self.assertEqual(body['inventory']['research_obligations'], [])
        self.assertEqual(body['inventory_status'], 'current')
        self.assertEqual(body['inventory_source_revision'], current['revision'])
        self.assertEqual(body['inventory_catalog_sha256'], catalog['content_sha256'])
        self.assertEqual(current, before)
        self.assertEqual(api.documents[(runner.COORD, runner.POOL)], before)
        self.assertEqual(current['_engine']['cultivation']['inventory'], cached)
        self.assertNotIn((runner.COORD, runner.POOL), api.writes)

    def test_invalid_or_stale_cursor_rebuilds_from_original_method_sources(self):
        for corruption in ('missing', 'stale', 'fingerprint', 'blob'):
            with self.subTest(corruption=corruption):
                state, cfg, api, catalog, _ = fixture()
                cursor = api.documents[(runner.COORD, projection_cache.CURSOR_PATH)]
                if corruption == 'missing':
                    del api.documents[(runner.COORD, projection_cache.CURSOR_PATH)]
                elif corruption == 'stale':
                    cursor['verified_at'] = '2000-01-01T00:00:00Z'
                elif corruption == 'fingerprint':
                    cursor['input_digest'] = '0' * 64
                else:
                    cursor['catalog_blob_sha'] = '0' * 40
                before = deepcopy(state)
                with patch('method_host.project', wraps=method_host.project) as rebuild:
                    runner.refresh_views(api, state)
                rebuild.assert_called_once_with(api, state, write=False)
                self.assertTrue(any(call == ('json', SEEDREF['commit'], SEEDREF['path'])
                                    for call in api.calls))
                body = api.documents[(runner.COORD, VIEW)]
                self.assertEqual(body['inventory'], cultivation.snapshot(
                    catalog, state, state['_engine']['cultivation']['config']))
                self.assertEqual(state, before)
                self.assertNotIn((runner.COORD, methods.CATALOG_PATH), api.writes)

    def test_corrupt_catalog_bytes_fail_closed_without_freshness_label(self):
        state, cfg, api, _, _ = fixture()
        api.documents[(runner.COORD, methods.CATALOG_PATH)]['methods'][0]['method']['scope'] = 'corrupt'
        with patch('method_host.project', wraps=method_host.project) as rebuild:
            with self.assertRaisesRegex(Rejected, 'Catalog projection content digest mismatch'):
                runner.refresh_views(api, state)
        rebuild.assert_not_called()
        self.assertNotIn((runner.COORD, VIEW), api.documents)

    def test_unchanged_waiting_work_stays_visible_without_becoming_fast_backlog(self):
        for status in ('blocked', 'waiting-for-research', 'pending-review'):
            with self.subTest(status=status):
                state, cfg, api, catalog, cached = fixture()
                dispositions = state['_engine']['cultivation']['dispositions']
                for row in cached['items']:
                    dispositions[row['id']] = {
                        'status': status,
                        'inspection_fingerprint': row['inspection_fingerprint']}
                before = deepcopy(state)
                runner.refresh_views(api, state)
                shown = api.documents[(runner.COORD, VIEW)]['inventory']['items']
                self.assertEqual({r['id'] for r in shown}, {r['id'] for r in cached['items']})
                self.assertTrue(all(r['status'] == status for r in shown))
                raw = cultivation.snapshot(catalog, state, state['_engine']['cultivation']['config'])
                self.assertTrue(all(r['status'] == 'eligible' for r in raw['items']))
                self.assertEqual(cultivation.eligible_items(raw, dispositions), [])
                self.assertEqual(state, before)

                # A prior deferral cannot relabel a different dependency basis.
                # Keep the other unchanged waiting row visibly deferred.
                renewed = cached['items'][0]['id']
                dispositions[renewed]['inspection_fingerprint'] = '0' * 64
                runner.refresh_views(api, state)
                shown = api.documents[(runner.COORD, VIEW)]['inventory']['items']
                self.assertEqual(next(r for r in shown if r['id'] == renewed)['status'], 'eligible')
                self.assertTrue(all(r['status'] == status for r in shown if r['id'] != renewed))
                self.assertNotIn((runner.COORD, runner.POOL), api.writes)

    def test_without_dispatch_opt_in_preserves_legacy_projection(self):
        state, cfg, api, _, cached = fixture()
        current = dispose_and_finish(state, cached)
        api.documents[('main', 'lab/factory/CONTROL.json')].pop('cultivation_dispatch')
        with patch('projection_cache.current_catalog', wraps=projection_cache.current_catalog) as cached_read:
            with patch('method_host.project', wraps=method_host.project) as rebuild:
                runner.refresh_views(api, current)
        cached_read.assert_not_called()
        rebuild.assert_not_called()
        body = api.documents[(runner.COORD, VIEW)]
        self.assertEqual(body['inventory'], cached)
        self.assertNotIn('inventory_status', body)
        self.assertNotIn('inventory_source_revision', body)
        self.assertNotIn('inventory_catalog_sha256', body)

    def test_projection_conflict_reloads_canonical_state_before_recomputing(self):
        state, cfg, api, _, cached = fixture()
        current = dispose_and_finish(state, cached)
        api.conflict_state = current
        before = deepcopy(state)
        runner.refresh_views(api, state)
        body = api.documents[(runner.COORD, VIEW)]
        self.assertEqual(api.failed_view_writes, 1)
        self.assertIn(('json', runner.COORD, runner.POOL), api.calls)
        self.assertEqual(body['revision'], current['revision'])
        self.assertEqual(body['inventory_source_revision'], current['revision'])
        self.assertEqual(body['inventory']['items'], [])
        self.assertEqual(body['inventory']['research_obligations'], [])
        self.assertEqual(state, before)
        self.assertEqual(api.documents[(runner.COORD, runner.POOL)], current)
        self.assertNotIn((runner.COORD, runner.POOL), api.writes)


if __name__ == '__main__':
    unittest.main()
