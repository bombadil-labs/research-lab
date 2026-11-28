"""Operational regression cases for persistent, bounded cultivation progress."""
from copy import deepcopy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
import cultivation as cv
import methods
from machine import replay, task, Rejected
from test_engine import exhausted
from test_methods import M, MREF, SEEDREF, VOCAB, use
from test_cultivation import CONFIG, installed, open_claim, finish_pass


def catalog(*extra, child=False):
    other = {**deepcopy(M), 'id': 'other-method'}
    other['evidence'] = [{'repository': methods.REPO, 'commit': '8' * 40,
                          'path': 'lab/independent-source.md'}]
    definitions = [deepcopy(M), other]
    if child:
        definitions.append({**deepcopy(M), 'id': 'qualified-method',
                            'revision_of': deepcopy(MREF), 'revision_relation': 'qualifies'})
    source = {'artifact': SEEDREF, 'task_id': 'historical', 'contributors': ['W2'],
              'bundle': {'schema': methods.BUNDLE_SCHEMA, 'task_id': 'historical',
                         'question_id': 'Q', 'methods': definitions}}
    return methods.project([source, *extra], VOCAB)


def use_record(ref=MREF):
    u = use(); u['method_ref'] = deepcopy(ref)
    return {'artifact': {'repository': methods.REPO, 'commit': '9' * 40,
                         'path': 'lab/factory/work/use/METHODS.json'},
            'task_id': 'method-consumer', 'contributors': ['W1'],
            'bundle': {'schema': methods.BUNDLE_SCHEMA, 'task_id': 'method-consumer',
                       'question_id': 'Q', 'uses': [u]}}


def prospect_rows(view):
    return [r for r in view['items'] if r['mode'] == 'prospect']


def dispose(s, view, *, legacy=False):
    """Install prior accepted disposition fixtures, not method assessments."""
    for row in view['items']:
        prior = {'item_id': row['id'], 'status': 'disposed',
                 'evidence_epoch': view['evidence_epoch']}
        if not legacy: prior['inspection_fingerprint'] = row['inspection_fingerprint']
        s['_engine']['cultivation']['dispositions'][row['id']] = prior


class CultivationProgress(unittest.TestCase):
    def test_unrelated_science_changes_budget_epoch_without_erasing_inspections(self):
        s = installed(); c = catalog(); before = cv.snapshot(c, s, CONFIG)
        dispose(s, before)
        s['tasks'].append(cv.new_task('unrelated-science', 'research', status='completed',
                                     result={'commit': '7' * 40}))
        after = cv.snapshot(c, s, CONFIG)
        self.assertNotEqual(before['evidence_epoch'], after['evidence_epoch'])
        self.assertEqual(after['items'], [])

    def test_exact_method_use_reopens_only_that_method_and_explicit_dependent(self):
        s = installed(); before = cv.snapshot(catalog(child=True), s, CONFIG)
        dispose(s, before)
        changed = cv.snapshot(catalog(use_record(), child=True), s, CONFIG)
        self.assertEqual({r['method_ref']['method_id'] for r in changed['items']},
                         {M['id'], 'qualified-method'})
        self.assertEqual(before['evidence_epoch'], changed['evidence_epoch'])

    def test_source_result_review_invalidates_linked_method_without_rewriting_source(self):
        s = installed(); c = catalog()
        s['tasks'].append(cv.new_task('source-result', 'research', status='completed',
                                     result={'commit': M['evidence'][0]['commit']}))
        before = cv.snapshot(c, s, CONFIG); dispose(s, before)
        s['tasks'].append(cv.new_task('new-source-review', 'review', status='completed',
                                     target_task='source-result', result={'commit': '6' * 40}))
        changed = cv.snapshot(c, s, CONFIG)
        self.assertEqual({r['method_ref']['method_id'] for r in changed['items']}, {M['id']})

    def test_exact_graph_validation_target_and_its_review_invalidate_inspection(self):
        s = installed(); c = catalog(); before = cv.snapshot(c, s, CONFIG)
        dispose(s, before)
        s['tasks'].append(cv.new_task('validation', 'research', status='completed',
            graph_validation_request={'targets': [MREF]}, result={'commit': '5' * 40}))
        changed = cv.snapshot(c, s, CONFIG)
        self.assertEqual({r['method_ref']['method_id'] for r in changed['items']}, {M['id']})
        dispose(s, changed)
        s['tasks'].append(cv.new_task('validation-review', 'review', status='completed',
                                     target_task='validation', result={'commit': '4' * 40}))
        self.assertEqual({r['method_ref']['method_id'] for r in cv.snapshot(c, s, CONFIG)['items']}, {M['id']})

    def test_new_exact_revision_is_not_hidden_by_old_disposition(self):
        s = installed(); c = catalog(); dispose(s, cv.snapshot(c, s, CONFIG))
        changed = catalog(child=True)
        rows = cv.snapshot(changed, s, CONFIG)['items']
        self.assertEqual({r['method_ref']['method_id'] for r in rows}, {'qualified-method'})
        self.assertTrue(all(not r['previously_inspected'] for r in rows))

    def test_legacy_or_changed_high_priority_item_waits_behind_uninspected_entries(self):
        s = installed(); c = catalog(use_record()); first = cv.snapshot(c, s, CONFIG)
        for row in first['items']:
            if row['method_ref']['method_id'] == M['id']:
                s['_engine']['cultivation']['dispositions'][row['id']] = {
                    'status': 'disposed', 'evidence_epoch': 'older-global-epoch'}
        rows = prospect_rows(cv.snapshot(c, s, CONFIG))
        self.assertEqual([r['method_ref']['method_id'] for r in rows], ['other-method', M['id']])
        self.assertGreater(rows[1]['priority'], rows[0]['priority'])
        # One conservative reinspection establishes the dependency fingerprint;
        # later unrelated epochs no longer repeat that migration work.
        dispose(s, cv.snapshot(c, s, CONFIG))
        self.assertEqual(cv.snapshot(c, s, CONFIG)['items'], [])

    def test_nonempty_other_mode_is_selected_but_legacy_facts_replay_original_mode(self):
        view = cv.snapshot(catalog(), installed(), CONFIG)
        view['items'] = prospect_rows(view)
        s, tid = open_claim(installed(), view)
        self.assertEqual(task(s, tid)['mode'], 'prospect')
        self.assertEqual(len(task(s, tid)['inventory']), 2)
        legacy = deepcopy(view); legacy.pop('inventory_policy_version')
        old, old_tid = open_claim(installed(), legacy)
        self.assertEqual(task(old, old_tid)['mode'], 'audit')
        self.assertEqual(task(old, old_tid)['inventory'], [])

    def test_pending_review_is_preserved_when_available_mode_changes(self):
        s = installed(); s['tasks'].append(cv.new_task('blocked-review', 'review',
            status='needs_recovery', target_methods=[deepcopy(MREF)]))
        view = cv.snapshot(catalog(), s, CONFIG)
        self.assertTrue(all(r['status'] == 'pending-review' for r in view['items']
                            if r['method_ref']['method_id'] == M['id']))
        view['items'] = [r for r in view['items'] if r['mode'] == 'prospect']
        s, tid = open_claim(s, view)
        self.assertEqual([r['method_ref']['method_id'] for r in task(s, tid)['inventory']], ['other-method'])
        self.assertEqual(task(s, 'blocked-review')['status'], 'needs_recovery')

    def test_nonempty_prospect_completion_does_not_create_its_own_review_debt(self):
        s = installed(); s['_engine']['cultivation']['next_mode'] = 'prospect'
        c = catalog(); before = cv.snapshot(c, s, CONFIG)
        s, tid = open_claim(s, before)
        self.assertEqual(len(task(s, tid)['inventory']), 2)
        # The host computes this view while the completing task is still running.
        fresh = cv.snapshot(c, s, CONFIG)
        self.assertTrue(all(r['status'] == 'eligible' for r in fresh['items']))
        self.assertEqual(fresh['unresolved_references'], 0)
        self.assertEqual(fresh['research_obligations'], [])
        dispositions = [{'item_id': r['id'], 'status': 'disposed', 'reason': 'Inspected the pinned evidence.'}
                        for r in task(s, tid)['inventory']]
        s, _ = finish_pass(s, tid, view=fresh, dispositions=dispositions, outcome='inspected')
        result = task(s, tid)['result']['cultivation']
        self.assertEqual(result['outcome'], 'inspected')
        self.assertEqual(result['remaining_eligible'], len(before['items']) - 2)
        self.assertEqual(s['_engine']['cultivation']['noop_runs'], [])
        self.assertEqual(prospect_rows(cv.snapshot(c, s, CONFIG)), [])

    def test_only_active_exact_reviews_block_items_while_maintenance_is_running(self):
        for status in sorted(cv.ACTIVE):
            for exact in (True, False):
                with self.subTest(status=status, exact_revision=exact):
                    s = installed(); s['_engine']['cultivation']['next_mode'] = 'prospect'
                    c = catalog(); s, tid = open_claim(s, cv.snapshot(c, s, CONFIG))
                    target = deepcopy(MREF)
                    if not exact: target['commit'] = 'f' * 40
                    s['tasks'].append(cv.new_task('independent-review', 'review', status=status,
                        target_methods=[target], target_authors=['W2']))
                    fresh = cv.snapshot(c, s, CONFIG)
                    pending = [r for r in fresh['items'] if r['status'] == 'pending-review']
                    self.assertEqual({r['method_ref']['method_id'] for r in pending},
                                     {M['id']} if exact else set())
                    self.assertTrue(all(r['status'] == 'eligible' for r in fresh['items']
                                        if r['method_ref']['method_id'] != M['id']))
                    self.assertEqual(fresh['research_obligations'], ['independent-review'])
                    self.assertEqual(task(s, 'independent-review')['status'], status)
                    self.assertEqual(task(s, tid)['status'], 'running')

    def test_historical_self_pending_snapshot_keeps_its_recorded_blocked_result_on_replay(self):
        s = installed(); s['_engine']['cultivation']['next_mode'] = 'prospect'
        c = catalog(); s, tid = open_claim(s, cv.snapshot(c, s, CONFIG))
        original = deepcopy(s)
        historical = cv.snapshot(c, s, CONFIG)
        # Model the old host's frozen facts: it treated both admitted method refs
        # as pending in every mode because the maintenance owner was still active.
        for row in historical['items']: row['status'] = 'pending-review'
        dispositions = [{'item_id': r['id'], 'status': 'disposed', 'reason': 'Inspected the pinned evidence.'}
                        for r in task(s, tid)['inventory']]
        s, _ = finish_pass(s, tid, view=historical, dispositions=dispositions, outcome='inspected')
        self.assertEqual(task(s, tid)['result']['cultivation']['outcome'], 'blocked')
        self.assertEqual(s['_engine']['cultivation']['inventory'], historical)
        tail = s['_engine']['journal'][len(original['_engine']['journal']):]
        self.assertEqual(replay(original, tail, s['_engine']['contexts']), s)

    def test_completion_uses_admitted_fingerprint_and_keeps_concurrently_changed_evidence(self):
        for relevant in (False, True):
            s = installed(); s['_engine']['cultivation']['next_mode'] = 'prospect'
            before = cv.snapshot(catalog(), s, CONFIG)
            s, tid = open_claim(s, before)
            fresh = cv.snapshot(catalog(use_record()) if relevant else catalog(), s, CONFIG)
            if not relevant:
                s['tasks'].append(cv.new_task('unrelated', 'research', status='completed',
                                             result={'commit': '7' * 40}))
                fresh = cv.snapshot(catalog(), s, CONFIG)
            dispositions = [{'item_id': r['id'], 'status': 'disposed', 'reason': 'Inspected the pinned evidence.'}
                            for r in task(s, tid)['inventory']]
            s, _ = finish_pass(s, tid, view=fresh, dispositions=dispositions, outcome='inspected')
            # Audit rows are still available: assess the prospect rows directly.
            after = cv.snapshot(catalog(use_record()) if relevant else catalog(), s, CONFIG)
            self.assertEqual({r['method_ref']['method_id'] for r in prospect_rows(after)},
                             {M['id']} if relevant else set())

    def test_new_pass_fingerprint_and_mode_choice_replay_exactly(self):
        base = exhausted(); s = installed()
        view = cv.snapshot(catalog(), s, CONFIG)
        view['items'] = prospect_rows(view)
        s, tid = open_claim(s, view)
        dispositions = [{'item_id': r['id'], 'status': 'disposed', 'reason': 'Inspected the pinned evidence.'}
                        for r in task(s, tid)['inventory']]
        s, _ = finish_pass(s, tid, view=view, dispositions=dispositions, outcome='inspected')
        self.assertEqual(replay(base, s['_engine']['journal'], s['_engine']['contexts']), s)

    def test_catalog_bookkeeping_does_not_reset_effort_limit(self):
        s = installed(); before = cv.snapshot(catalog(), s, CONFIG)
        s['_engine']['cultivation'].update(evidence_epoch=before['evidence_epoch'], epoch_units=64)
        changed = catalog(); changed['content_sha256'] = 'f' * 64
        after = cv.snapshot(changed, s, CONFIG)
        self.assertEqual(before['evidence_epoch'], after['evidence_epoch'])
        with self.assertRaises(Rejected): open_claim(s, after)


if __name__ == '__main__':
    unittest.main()
