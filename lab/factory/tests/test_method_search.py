"""Focused compatibility checks for informative retrieval and guard prompts.

These are local engineering fixtures, not registered methods or lab findings.
"""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
import method_evals
import methods
import operation_cards


class MethodSearch(unittest.TestCase):
    def setUp(self):
        self.catalog = method_evals.local_catalog()
        self.summary = next(entry for entry in self.catalog['methods']
                            if entry['method']['id'] == 'summary-collision')

    def test_uninformative_supplied_queries_do_not_become_browse_requests(self):
        for structural in (False, True):
            for query in ('the', 'of and to', '!!!', 'the qxzvnotamethod and'):
                with self.subTest(structural=structural, query=query):
                    self.assertEqual(methods.search(self.catalog, query,
                                                    structural=structural, limit=50), [])
        self.assertEqual(methods.search(self.catalog, 'the', source='algebra',
                                        target='geometry', structural=True), [])

    def test_specific_short_queries_remain_useful(self):
        self.assertEqual(methods.search(self.catalog, 'hashable'), [])
        rows = methods.search(self.catalog, 'hashable', structural=True)
        self.assertEqual(method_evals.ids(rows), {'summary-collision'})
        self.assertIn('summary-collision', method_evals.ids(
            methods.search(self.catalog, 'summary collision')))
        cards = operation_cards.search(self.catalog, 'hashable')
        self.assertEqual(method_evals.ids(cards), {'summary-collision'})

    def test_empty_queries_keep_browsing_and_explicit_filters(self):
        self.assertEqual(method_evals.ids(methods.search(self.catalog, limit=50)),
                         {entry['method']['id'] for entry in self.catalog['methods']})
        forward = methods.search(self.catalog, source='algebra', target='geometry', limit=50)
        self.assertTrue({'gram-versus-index', 'transported-lattice-index'} <= method_evals.ids(forward))
        self.assertEqual(methods.search(self.catalog, source='geometry', target='integer-lattice'), [])
        concept = self.summary['method']['concepts'][0]
        self.assertIn('summary-collision', method_evals.ids(
            methods.search(self.catalog, concepts=[concept], limit=50)))
        self.assertEqual(methods.search(self.catalog, concepts=['qxzvnotaconcept']), [])
        self.assertEqual(methods.search(self.catalog, reviewed_only=True), [])
        self.summary['review_state'] = 'supported-within-scope'
        self.assertEqual(method_evals.ids(methods.search(self.catalog, reviewed_only=True)),
                         {'summary-collision'})

    def test_explicit_lookup_handles_can_contain_function_words(self):
        # Each fixture has one declared handle whose complete name is "As Is".
        # Dropping query words before resolving handles would lose that lookup.
        for kind in ('title', 'alias', 'anchor', 'concept'):
            with self.subTest(kind=kind):
                catalog = deepcopy(self.catalog)
                entry = deepcopy(self.summary)
                catalog['methods'] = [entry]
                catalog['concepts'] = [{'id': 'fixture-concept', 'label': 'Fixture concept',
                                        'aliases': [], 'broader': []}]
                method = entry['method']
                method.update(title='Fixture method', aliases=[], algorithm_anchors=[],
                              concepts=['fixture-concept'])
                if kind == 'title':
                    method['title'] = 'As Is'
                elif kind == 'alias':
                    method['aliases'] = ['As Is']
                elif kind == 'anchor':
                    method['algorithm_anchors'] = [{
                        'id': 'fixture-anchor', 'name': 'As Is', 'aliases': [],
                        'relationship': 'related', 'scope': 'Local retrieval fixture',
                        'note': 'A named lookup handle, not an applicability claim.'}]
                else:
                    catalog['concepts'][0]['aliases'] = ['As Is']
                rows = methods.search(catalog, 'AS IS')
                self.assertEqual(method_evals.ids(rows), {'summary-collision'})
                if kind == 'anchor':
                    self.assertEqual(rows[0]['algorithm_anchors'][0]['relationship'], 'related')
                elif kind == 'concept':
                    self.assertEqual(rows[0]['matching_concepts'], ['fixture-concept'])

    def test_guard_descriptors_preserve_literal_applicability_states(self):
        expected = deepcopy(self.summary['method']['preconditions'])
        row = methods.search(self.catalog, 'hashable', structural=True)[0]
        self.assertEqual(row['preconditions'], {
            'state': 'needs-preconditions', 'mismatched': [],
            'unknown': ['finite_domain', 'exact_target']})
        self.assertEqual(row['unknown_preconditions'], expected)
        partial = methods.search(self.catalog, 'hashable', structural=True,
                                 context={'finite_domain': True, 'exact_target': None})[0]
        self.assertEqual(partial['unknown_preconditions'],
                         [guard for guard in expected if guard['key'] == 'exact_target'])
        for value in (False, 1):
            with self.subTest(finite_domain=value):
                self.assertEqual(methods.search(self.catalog, 'hashable', structural=True,
                                               context={'finite_domain': value, 'exact_target': True}), [])
        mismatch = methods.search(self.catalog, 'hashable', structural=True,
                                  context={'finite_domain': False}, include_inapplicable=True)[0]
        self.assertEqual(mismatch['preconditions']['state'], 'inapplicable')
        self.assertEqual(mismatch['unknown_preconditions'],
                         [guard for guard in expected if guard['key'] == 'exact_target'])
        satisfied = methods.search(self.catalog, 'hashable', structural=True,
                                   context={'finite_domain': True, 'exact_target': True})[0]
        self.assertEqual(satisfied['preconditions']['state'], 'conditions-satisfied')
        self.assertEqual(satisfied['unknown_preconditions'], [])

    def test_search_descriptors_are_copied_and_do_not_change_catalog_projection(self):
        original = deepcopy(self.catalog)
        projection = operation_cards.project(self.catalog)
        row = methods.search(self.catalog, 'hashable', structural=True)[0]
        card = operation_cards.search(self.catalog, 'hashable')[0]
        self.assertEqual(card['retrieval']['unknown_preconditions'], row['unknown_preconditions'])
        row['unknown_preconditions'][0]['meaning'] = 'Changed by a caller'
        card['retrieval']['unknown_preconditions'][0]['equals'] = False
        card['retrieval']['unknown_preconditions'].clear()
        self.assertEqual(self.catalog, original)
        self.assertEqual(operation_cards.project(self.catalog), projection)
        fresh = operation_cards.search(self.catalog, 'hashable')[0]
        self.assertEqual(fresh['retrieval']['unknown_preconditions'],
                         self.summary['method']['preconditions'])

    def test_result_order_is_stable_when_catalog_order_changes(self):
        expected = methods.search(self.catalog, 'summary collision', structural=True, limit=50)
        self.catalog['methods'].reverse()
        self.assertEqual(methods.search(self.catalog, 'summary collision', structural=True, limit=50),
                         expected)

    def test_historical_catalog_cli_exposes_unknown_guard_descriptors(self):
        self.catalog.pop('operation_repertoire')
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'METHODS.json'
            path.write_text(json.dumps(self.catalog))
            result = subprocess.run(
                [sys.executable, methods.__file__, str(path), '--operation-cards', '--query', 'hashable'],
                text=True, capture_output=True, check=True)
        rows = json.loads(result.stdout)
        self.assertEqual(method_evals.ids(rows), {'summary-collision'})
        self.assertEqual(rows[0]['retrieval']['unknown_preconditions'],
                         self.summary['method']['preconditions'])


if __name__ == '__main__':
    unittest.main()
