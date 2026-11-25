"""Lossy routes, carried witnesses, compositions and bounded search controls."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'engine'))
from machine import Rejected, digest
import methods
import method_routes as routes
import cartography_evals as ev


def composed_method(catalog=None):
    catalog = catalog or ev.local_catalog()
    route = ev.route_fixture(catalog)
    packed = routes.candidate(route, routes.catalog_resolver(catalog))
    method = deepcopy(next(x['method'] for x in catalog['methods'] if x['method']['id'] == 'integer-matrix-gram-transport'))
    method.update(id='composed-gram-and-index', title='A fixed-input composed certificate route',
                  composition=packed['composition'], transports=[packed['transport']])
    return method


class MethodRoutes(unittest.TestCase):
    def setUp(self):
        self.catalog = ev.local_catalog()
        self.route = ev.route_fixture(self.catalog)
        self.resolve = routes.catalog_resolver(self.catalog)

    def test_arithmetic_and_cartography_evals(self):
        result = ev.run()
        self.assertTrue(result['passed'], json.dumps(result))
        self.assertGreaterEqual(result['checks'], 20)

    def test_same_representation_distinct_available_operations(self):
        kept = routes.check_route(self.route, self.resolve)
        lost = routes.check_route(ev.route_fixture(self.catalog, False), self.resolve)
        self.assertEqual(kept['status'], 'compatible')
        self.assertEqual(lost['status'], 'blocked')
        self.assertEqual(kept['trace'][0]['after']['representation'], lost['final']['representation'])
        self.assertEqual(lost['issue']['previously_discarded'], ['integer_matrix_retained'])

    def test_unknown_guards_are_not_true_and_types_do_not_coerce(self):
        self.route['initial']['facts'].pop('exact_arithmetic')
        self.assertEqual(routes.check_route(self.route, self.resolve)['status'], 'needs-preconditions')
        for wrong in (1, 'true', False):
            self.route['initial']['facts']['exact_arithmetic'] = wrong
            self.assertEqual(routes.check_route(self.route, self.resolve)['status'], 'blocked')

    def test_unlisted_information_is_not_silently_carried(self):
        self.route['initial']['facts']['boundary_terms_available'] = True
        self.route['goal']['facts']['boundary_terms_available'] = True
        checked = routes.check_route(self.route, self.resolve)
        self.assertEqual(checked['status'], 'goal-not-established')
        self.assertNotIn('boundary_terms_available', checked['final']['facts'])
        self.assertIn('boundary_terms_available', checked['trace'][0]['forgotten_facts'])

    def test_invariants_must_be_explicitly_preserved_at_every_join(self):
        definition, review = self.resolve(self.route['steps'][0]['method_ref'])
        changed = deepcopy(definition)
        changed['transports'][1]['preserves'].remove('ambient_lattice_fixed')
        ref = {**self.route['steps'][0]['method_ref'], 'method_sha256': digest(changed)}
        self.route['steps'][0]['method_ref'] = ref
        resolver = lambda r: (changed, review) if r == ref else self.resolve(r)
        checked = routes.check_route(self.route, resolver)
        self.assertEqual(checked['status'], 'blocked')
        self.assertEqual(checked['issue']['previously_discarded'], ['ambient_lattice_fixed'])

    def test_analogy_never_supplies_a_guarantee(self):
        definition, review = self.resolve(self.route['steps'][0]['method_ref'])
        changed = deepcopy(definition); changed['transports'][1]['relation'] = 'analogy'
        ref = {**self.route['steps'][0]['method_ref'], 'method_sha256': digest(changed)}
        self.route['steps'][0]['method_ref'] = ref
        resolve = lambda r: (changed, review) if r == ref else self.resolve(r)
        self.assertEqual(routes.check_route(self.route, resolve)['status'], 'heuristic-only')
        with self.assertRaises(Rejected): routes.candidate(self.route, resolve)

    def test_no_inferred_inverse_or_hop_count_optimality(self):
        reverse = routes.find_routes(self.catalog, self.route['goal'], self.route['initial'])
        self.assertEqual(reverse['routes'], [])
        self.assertFalse(reverse['complete'])
        self.assertIn('not impossibility', reverse['empty_meaning'])
        forward = routes.find_routes(self.catalog, self.route['initial'], self.route['goal'], max_expansions=1)
        self.assertEqual(forward['expansions'], 1)
        self.assertTrue(forward['budget_exhausted'])
        self.assertEqual(forward['routes'], [])

    def test_named_contract_and_content_digest_are_both_pinned(self):
        broken = deepcopy(self.route); broken['steps'][0]['transport_id'] = 'imagined'
        self.assertEqual(routes.check_route(broken, self.resolve)['status'], 'unavailable')
        broken['steps'][0]['method_ref']['method_sha256'] = 'f'*64
        self.assertEqual(routes.check_route(broken, self.resolve)['status'], 'unavailable')
        with self.assertRaisesRegex(Rejected, 'digest mismatch'):
            routes.check_route(broken, lambda _: self.resolve(self.route['steps'][0]['method_ref']))

    def test_review_filters_and_conflicts_block_without_erasing_provenance(self):
        self.assertEqual(routes.check_route(self.route, self.resolve, reviewed_only=True)['status'], 'blocked')
        for status in ('rejected', 'needs-revision', 'conflicting-assessments'):
            with self.subTest(status=status):
                checked = routes.check_route(self.route, lambda ref: (self.resolve(ref)[0], status))
                self.assertEqual(checked['status'], 'blocked')
                self.assertEqual(checked['component_review_states'], [status])

    def test_composition_is_exact_expansion_with_no_assumption_or_effect_inflation(self):
        method = composed_method(self.catalog)
        methods.validate_method(method)
        routes.verify_composition(method, self.resolve)
        self.assertEqual(method['composition']['steps'], self.route['steps'])
        changed = deepcopy(method); changed['transports'][0]['produces']['rh_proven'] = True
        with self.assertRaisesRegex(Rejected, 'exact derived contract'): routes.verify_composition(changed, self.resolve)
        changed = deepcopy(method); changed['transports'][0]['requires']['exact_arithmetic'] = 1
        with self.assertRaisesRegex(Rejected, 'exact derived contract'): routes.verify_composition(changed, self.resolve)
        changed = deepcopy(method); changed['preconditions'] = changed['preconditions'][1:]
        with self.assertRaisesRegex(Rejected, 'input assumptions'): routes.verify_composition(changed, self.resolve)
        changed = deepcopy(method); changed['composition']['steps'][0]['method_ref']['commit'] = 'f'*40
        with self.assertRaises(Rejected): routes.verify_composition(changed, self.resolve)

    def test_composition_is_a_candidate_even_with_supported_components(self):
        out = routes.candidate(self.route, lambda r: (self.resolve(r)[0], 'supported-within-scope'))
        self.assertEqual(out['status'], 'unassessed-composition-candidate')
        self.assertEqual(out['authority'], 'none')
        self.assertEqual(out['check']['optimality'], 'not established')

    def test_reused_composition_cannot_hide_a_rejected_or_missing_component(self):
        method = composed_method(self.catalog)
        ref = {'repository': methods.REPO, 'commit': '2'*40, 'path': 'lab/fixture/composed.json',
               'method_id': method['id'], 'method_sha256': digest(method)}
        self.catalog['methods'].append({'method': method, 'definition_ref': ref, 'review_state': 'supported-within-scope'})
        route = deepcopy(self.route); route['steps'] = [{'method_ref': ref, 'transport_id': 'composed'}]
        self.assertEqual(routes.check_route(route, routes.catalog_resolver(self.catalog))['status'], 'compatible')
        checked = routes.check_route(route, routes.catalog_resolver(self.catalog), reviewed_only=True)
        self.assertEqual(checked['status'], 'blocked')
        self.assertEqual(checked['issue']['reason'], 'composition-component')
        self.catalog['methods'][0]['review_state'] = 'rejected'
        self.assertEqual(routes.check_route(route, routes.catalog_resolver(self.catalog))['status'], 'blocked')
        self.catalog['methods'] = self.catalog['methods'][1:]
        self.assertEqual(routes.check_route(route, routes.catalog_resolver(self.catalog))['status'], 'unavailable')

    def test_already_declared_goal_requires_no_detour(self):
        out = routes.find_routes(self.catalog, self.route['initial'], self.route['initial'])
        self.assertTrue(out['initial_goal_satisfied'])
        self.assertEqual(out['expansions'], 0)
        self.assertEqual(out['routes'], [])

    def test_tampered_schema_conflicting_effects_and_unbounded_search_rejected(self):
        definition, _ = self.resolve(self.route['steps'][0]['method_ref'])
        changed = deepcopy(definition); changed['transports'][0]['produces']['integer_entries'] = True
        with self.assertRaisesRegex(Rejected, 'Overlapping'): methods.validate_method(changed)
        bad = deepcopy(self.route); bad['initial']['facts']['arbitrary'] = {'nested': 'not literal'}
        with self.assertRaises(Rejected): routes.validate_route(bad)
        for kw in ({'max_steps': 7}, {'max_expansions': 501}, {'limit': 21}, {'max_steps': True}):
            with self.assertRaises(Rejected): routes.find_routes(self.catalog, self.route['initial'], self.route['goal'], **kw)
        bad = deepcopy(self.route); bad['steps'] *= 7
        with self.assertRaises(Rejected): routes.validate_route(bad)

    def test_cost_unknowns_and_distinct_phases_survive(self):
        self.route['costs'] = {'execution': {'seconds': 2, 'integer_ops': 16}}
        self.assertEqual(routes.check_route(self.route, self.resolve)['cost_totals'], {'seconds': None, 'integer_ops': None})
        self.route['costs'] = {p: {'seconds': 1} for p in methods.PHASES}
        self.assertEqual(routes.check_route(self.route, self.resolve)['cost_totals'], {'seconds': 5})
        self.route['costs']['execution']['seconds'] = -1
        with self.assertRaises(Rejected): routes.check_route(self.route, self.resolve)

    def test_interchanges_keep_carried_states_sparse_bridges_and_unknown_costs(self):
        out=routes.interchanges(self.catalog,self.route['initial'],self.route['goal'])
        self.assertTrue(out['sparse_routes']['routes'])
        self.assertLessEqual(out['expansions'],200)
        labels={h['state']['representation'] for h in out['interchanges']}
        ambiguous=[label for label in labels if len({digest(h['state']['facts']) for h in out['interchanges']
                                                   if h['state']['representation']==label})>1]
        self.assertTrue(ambiguous)
        variants=[h for h in out['interchanges'] if h['state']['representation']==ambiguous[0]]
        self.assertGreater(len({h['distinct_usable_contracts'] for h in variants}),1)
        self.assertTrue(all(h['total_measured_cost'] is None for h in out['interchanges']))

    def test_interchange_degree_deduplicates_contracts_and_ignores_tags(self):
        base=routes.interchanges(self.catalog,self.route['initial'],self.route['goal'],max_expansions=500,limit=20)
        doubled=deepcopy(self.catalog);doubled['methods']*=2
        more=routes.interchanges(doubled,self.route['initial'],self.route['goal'],max_expansions=500,limit=20)
        counts=lambda out:{digest(h['state']):h['distinct_usable_contracts'] for h in out['interchanges']}
        self.assertEqual(counts(base),counts(more))
        empty=deepcopy(self.catalog)
        for row in empty['methods']:row['method']['transports']=[]
        empty['concepts']*=100
        self.assertEqual(routes.interchanges(empty,self.route['initial'],self.route['goal'])['interchanges'],[])

    def test_interchange_review_rejection_blocks_both_lanes(self):
        for row in self.catalog['methods']:row['review_state']='rejected'
        out=routes.interchanges(self.catalog,self.route['initial'],self.route['goal'])
        self.assertEqual(out['sparse_routes']['routes'],[])
        self.assertEqual(out['interchanges'],[])


if __name__ == '__main__': unittest.main()
