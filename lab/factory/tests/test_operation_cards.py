"""Source fidelity and compatibility of the optional operation repertoire."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
from machine import digest
import cartography_evals
import knowledge
import method_evals
import method_routes
import methods
import operation_cards as cards


class OperationCards(unittest.TestCase):
    def setUp(self):
        self.catalog = method_evals.local_catalog()
        self.original = deepcopy(self.catalog)

    def test_additive_projection_retains_every_existing_graph_object(self):
        legacy = deepcopy(self.catalog)
        legacy.pop('operation_repertoire')
        legacy.pop('content_sha256')
        legacy['content_sha256'] = digest(legacy)
        baseline = methods.extend_graph(knowledge.project([]), legacy)
        extended = methods.extend_graph(knowledge.project([]), self.catalog)
        for field in ('nodes', 'assertions'):
            new = {x['id']: x for x in extended[field]}
            self.assertTrue(all(new[x['id']] == x for x in baseline[field]))
        self.assertEqual(self.catalog, self.original)
        self.assertEqual(len([n for n in extended['nodes'] if n['kind'] == 'OperationCard']),
                         len(self.catalog['methods']))
        self.assertEqual(extended, methods.extend_graph(extended, self.catalog))

    def test_card_identity_is_exact_and_similar_methods_stay_distinct(self):
        original = self.catalog['methods'][0]
        other = deepcopy(original)
        other['definition_ref']['commit'] = '1' * 40
        other['revision_id'] = methods.method_key(other['definition_ref'])
        self.catalog['methods'].append(other)
        projected = cards.project(self.catalog)
        matching = [c for c in projected['cards'] if c['title'] == original['method']['title']]
        self.assertEqual(len(matching), 2)
        self.assertNotEqual(matching[0]['id'], matching[1]['id'])
        for field, value in [('path', 'lab/other/METHODS.json'), ('method_id', 'other'),
                             ('method_sha256', '2' * 64)]:
            ref = {**original['definition_ref'], field: value}
            self.assertNotEqual(cards.card_id(ref), cards.card_id(original['definition_ref']))
        reversed_catalog = deepcopy(self.catalog)
        reversed_catalog['methods'].reverse()
        self.assertEqual(projected, cards.project(reversed_catalog))

    def test_context_membership_is_many_to_many_without_replacing_source(self):
        graph = methods.extend_graph(knowledge.project([]), self.catalog)
        by_card = {}; by_concept = {}
        for edge in graph['assertions']:
            if edge['predicate'] == 'operation_context':
                card = edge['roles']['card'][0]; concept = edge['roles']['concept'][0]
                by_card.setdefault(card, set()).add(concept)
                by_concept.setdefault(concept, set()).add(card)
                self.assertIn('non-exclusive', edge['membership'])
        self.assertTrue(any(len(v) > 1 for v in by_card.values()))
        self.assertTrue(any(len(v) > 1 for v in by_concept.values()))
        self.assertEqual(self.catalog['methods'], self.original['methods'])

    def test_structural_query_finds_input_contract_and_respects_literal_guards(self):
        self.assertFalse(methods.search(self.catalog, 'hashable'))
        result = cards.search(self.catalog, 'hashable')
        target = next(c for c in result if c['definition_ref']['method_id'] == 'summary-collision')
        self.assertIn('hashable', target['inputs'])
        self.assertEqual(target['retrieval']['applicability']['state'], 'needs-preconditions')
        self.assertFalse(cards.search(self.catalog, 'hashable',
                                     context={'finite_domain': 1, 'exact_target': True}))
        matched = cards.search(self.catalog, 'hashable',
                               context={'finite_domain': True, 'exact_target': True})
        self.assertEqual(matched[0]['retrieval']['applicability']['state'], 'conditions-satisfied')
        self.assertFalse(cards.search(self.catalog, 'hashable', reviewed_only=True))

    def test_reviews_and_scope_are_copied_without_promotion(self):
        states = ['unassessed-extraction', 'supported-within-scope', 'needs-revision',
                  'rejected', 'conflicting-assessments']
        for entry, state in zip(self.catalog['methods'], states):
            entry['review_state'] = state
        projected = {c['method_revision_id']: c for c in cards.project(self.catalog)['cards']}
        for entry in self.catalog['methods']:
            card = projected[entry['revision_id']]
            self.assertEqual(card['method_review_state'], entry['review_state'])
            for field in ('scope', 'inputs', 'outputs', 'procedure', 'preconditions',
                          'assumptions', 'limitations', 'failure_modes', 'evidence'):
                self.assertEqual(card[field], entry['method'][field])
            self.assertEqual(card['origin'], entry['origin'])
        reviewed = cards.search(self.catalog, reviewed_only=True, limit=50)
        self.assertEqual(len(reviewed), 1)
        self.assertEqual(reviewed[0]['method_review_state'], 'supported-within-scope')

    def test_declined_and_failed_uses_remain_dispositions_with_exact_sources(self):
        ref = self.catalog['methods'][0]['definition_ref']
        for number, (selection, outcome) in enumerate([
                ('declined', 'inapplicable'), ('selected', 'no-gain'),
                ('selected', 'useful-negative'), ('selected', 'inconclusive')]):
            self.catalog['uses'].append({'id': f'use:fixture-{number}', 'use': {
                'method_ref': ref, 'selection': selection, 'outcome': outcome,
                'scope': f'bounded use {number}', 'evidence': [ref]},
                'origin': {'attribution': 'local graph fixture'}, 'cost_totals': {}})
        before = deepcopy(self.catalog)
        graph = methods.extend_graph(knowledge.project([]), self.catalog)
        edges = [e for e in graph['assertions'] if e['predicate'] == 'operation_use_record']
        self.assertEqual(len(edges), 4)
        uses = {u['id']: u for u in self.catalog['uses']}
        for edge in edges:
            original = uses[edge['roles']['record'][0]]['use']
            for field in ('selection', 'outcome', 'scope', 'evidence'):
                self.assertEqual(edge[field], original[field])
        self.assertEqual(self.catalog, before)

    def test_transport_facets_preserve_distinct_losses_and_route_behavior(self):
        catalog = cartography_evals.local_catalog()
        before = deepcopy(catalog)
        projected = cards.project(catalog)
        for card in projected['cards']:
            entry = next(m for m in catalog['methods'] if m['revision_id'] == card['method_revision_id'])
            self.assertEqual(card['mappings'], entry['method'].get('mappings', []))
            self.assertEqual(card['transports'], entry['method'].get('transports', []))
        lost = method_routes.check_route(cartography_evals.route_fixture(catalog, False),
                                         method_routes.catalog_resolver(catalog))
        self.assertEqual(lost['status'], 'blocked')
        self.assertEqual(catalog, before)

    def test_component_order_multiplicity_and_unresolved_reference_survive(self):
        entry = self.catalog['methods'][0]
        ref = self.catalog['methods'][1]['definition_ref']
        missing = {**ref, 'commit': 'f' * 40}
        # Projection-only fixture, never registered as a validated composition.
        entry['method']['composition'] = {'steps': [
            {'method_ref': ref, 'transport_id': 'first'},
            {'method_ref': missing, 'transport_id': 'missing'},
            {'method_ref': ref, 'transport_id': 'again'}]}
        graph = methods.extend_graph(knowledge.project([]), self.catalog)
        edges = sorted((e for e in graph['assertions'] if e['predicate'] == 'operation_component'),
                       key=lambda e: e['step'])
        self.assertEqual([e['step'] for e in edges], [1, 2, 3])
        self.assertEqual(edges[0]['roles']['component'], edges[2]['roles']['component'])
        self.assertEqual([e['transport_id'] for e in edges], ['first', 'missing', 'again'])
        unresolved = next(n for n in graph['nodes'] if n['id'] == cards.card_id(missing))
        self.assertEqual(unresolved['kind'], 'UnresolvedOperationCard')
        self.assertEqual(unresolved['definition_ref'], missing)

    def test_legacy_catalog_and_cli_need_no_card_sidecar(self):
        self.catalog.pop('operation_repertoire')
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'METHODS.json'
            path.write_text(json.dumps(self.catalog))
            cli = Path(methods.__file__)
            result = subprocess.run([sys.executable, str(cli), str(path), '--operation-cards',
                                     '--query', 'hashable'], text=True, capture_output=True, check=True)
        rows = json.loads(result.stdout)
        self.assertTrue(any(c['definition_ref']['method_id'] == 'summary-collision' for c in rows))
        self.assertFalse(cards.project({'schema': methods.CATALOG_SCHEMA, 'methods': []})['cards'])


if __name__ == '__main__':
    unittest.main()
