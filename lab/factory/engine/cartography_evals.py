"""Bounded engineering evals of carried information and honest inquiry records.

The local definition refs are synthetic fixtures, never admitted evidence.
These evals execute elementary arithmetic controls; symbolic route checks do
not execute a proof, measure latent states or establish a global optimum.
"""
from copy import deepcopy
import argparse
import json
from pathlib import Path

from machine import digest
import methods
import method_routes as routes
import method_cartography as cartography
from method_tools import lattice_signature

ROOT = Path(__file__).resolve().parents[1]
SEED_PATH = 'lab/factory/knowledge/methods/seeds/20261125-transports.json'
LOCAL_REF = {'repository': methods.REPO, 'commit': '0'*40, 'path': SEED_PATH}
EVIDENCE = {'repository': methods.REPO, 'commit': '1'*40, 'path': 'lab/fixture/checks.json'}


def local_catalog():
    document = json.loads((ROOT/'knowledge/methods/seeds/20261125-transports.json').read_text())
    vocabulary = json.loads((ROOT/'knowledge/methods/CONCEPTS.json').read_text())
    records = [{'artifact': LOCAL_REF, 'task_id': 'local-eval', 'contributors': ['fixture'],
                'attribution': 'local engineering fixture, not an accepted task',
                'bundle': {'schema': methods.BUNDLE_SCHEMA, 'task_id': 'local-eval',
                           'question_id': 'cartography', 'methods': [r['method']]}}
               for r in document['records']]
    return methods.project(records, vocabulary)


def route_fixture(catalog=None, carry=True):
    catalog = catalog or local_catalog()
    refs = {e['method']['id']: e['definition_ref'] for e in catalog['methods']}
    initial = {'representation': 'integer-lattice', 'facts': {
        'integer_entries': True, 'integer_matrix_retained': True,
        'ambient_lattice_fixed': True, 'matrix_within_bound': True, 'exact_arithmetic': True}}
    return {'schema': routes.ROUTE_SCHEMA, 'initial': initial,
            'goal': {'representation': 'saturation', 'facts': {'gram_computed': True, 'saturation_index_computed': True}},
            'steps': [{'method_ref': refs['integer-matrix-gram-transport'],
                       'transport_id': 'gram-with-matrix' if carry else 'gram-only'},
                      {'method_ref': refs['retained-lattice-index'], 'transport_id': 'index-from-retained-matrix'}]}


def no_change():
    return {'schema': cartography.SCHEMA, 'disposition': 'no-change',
            'rationale': 'No useful inquiry change or new reusable operation was established in this bounded unit.',
            'transitions': [], 'constraints': [], 'frontier': [], 'encounters': []}


def reported_breakdown():
    value = no_change(); value.update(disposition='recorded', rationale='Retain a failed transfer and its scoped constraint.')
    value['transitions'] = [{'id': 'lost-arithmetic', 'kind': 'reframe', 'status': 'blocked',
        'before': {'representation': 'gram-matrix', 'facts': {'gram_computed': True}},
        'shift': {'provenance': 'worker-report', 'summary': 'The equal-Gram collision makes the discarded integer data salient.',
                  'newly_salient': ['The missing original integer matrix'], 'receded': ['Gram-only inversion'],
                  'preserved': ['The geometric summary'], 'new_affordances': ['Try a future route that retains B']},
        'basis': [LOCAL_REF], 'evidence': [EVIDENCE], 'revealed_constraints': ['integer-data-required']}]
    value['constraints'] = [{'id': 'integer-data-required', 'statement': 'The two tested equal-Gram inputs have different saturation indices.',
        'scope': 'Only the exact finite witness and this discarded-input route.', 'status': 'observed-counterexample',
        'revealed_by': ['lost-arithmetic'], 'evidence': [EVIDENCE]}]
    value['frontier'] = [{'id': 'carry-next-time', 'question': 'Would an explicitly retained matrix make the separate index computation available?',
        'status': 'unvisited', 'origin': 'breakdown', 'basis': [EVIDENCE], 'scope': 'A possible operation within an already authorized future task; no task is created.'}]
    value['encounters'] = [{'id': 'no-equivalence', 'bases': [LOCAL_REF, EVIDENCE], 'outcome': 'none',
        'scope': 'No Gram-only reconstruction obtained from the compared records.',
        'summary': 'The comparison does not establish an equivalence.',
        'uncertainty': ['Other representations or additional data may behave differently.']}]
    return deepcopy(value)


def run():
    checks = []
    def check(name, passed, detail):
        checks.append({'name': name, 'passed': bool(passed), 'detail': detail})
    catalog = local_catalog(); resolve = routes.catalog_resolver(catalog)
    kept = route_fixture(catalog); lost = route_fixture(catalog, carry=False)
    yes = routes.check_route(kept, resolve); no = routes.check_route(lost, resolve)
    # An independent coordinate gcd oracle confirms the index of each rank-one
    # input; lattice_signature uses general exact elimination and minor gcds.
    from math import gcd
    observations = []
    for vector in ((5, 0), (3, 4), (0, 5), (4, 3), (-3, 4)):
        result = lattice_signature([[x] for x in vector])
        gram = sum(x*x for x in vector); expected = gcd(*vector)
        observations.append({'vector': list(vector), 'column_gram': gram, 'index': result['saturation_index']})
        check('independent-index:' + str(vector), result['rank'] == 1 and result['saturation_index'] == expected,
              {'expected_index': expected, 'actual_index': result['saturation_index']})
    check('same-column-gram-different-index', len({o['column_gram'] for o in observations}) == 1 and
          {o['index'] for o in observations} == {1, 5}, observations)
    check('same-endpoint-label', yes['trace'][0]['after']['representation'] == no['trace'][0]['after']['representation'], 'Both first steps reach gram-matrix.')
    check('different-carried-information', 'integer_matrix_retained' in yes['trace'][0]['after']['facts'] and
          'integer_matrix_retained' not in no['trace'][0]['after']['facts'], 'The endpoint label does not determine available operations.')
    check('discarded-input-blocks-next-step', no['status'] == 'blocked' and no['issue']['previously_discarded'] == ['integer_matrix_retained'], no['issue'])
    check('carried-input-enables-declared-route', yes['status'] == 'compatible', yes['semantics'])
    found = routes.find_routes(catalog, kept['initial'], kept['goal'])
    check('bounded-search-finds-carried-route', len(found['routes']) == 1 and found['routes'][0]['route']['steps'] == kept['steps'],
          {'routes': len(found['routes']), 'expansions': found['expansions']})
    check('search-keeps-breakdown-frontier', any(x['issue'].get('previously_discarded') == ['integer_matrix_retained'] for x in found['blocked_frontier']), found['blocked_frontier'])
    check('no-global-optimum-claim', found['complete'] is False and yes['optimality'] == 'not established', found['ordering'])
    packed = routes.candidate(kept, resolve)
    check('route-can-be-packaged-with-expansion', packed['composition']['steps'] == kept['steps'] and
          packed['transport']['requires'] == kept['initial']['facts'], packed['status'])
    check('composition-does-not-promote-review', packed['authority'] == 'none' and
          set(packed['check']['component_review_states']) == {'unassessed-extraction'}, packed['limitation'])
    measured = deepcopy(kept); measured['costs'] = {'execution': {'integer_operations': 12}}
    check('execution-alone-is-not-total-cost', routes.check_route(measured, resolve)['cost_totals']['integer_operations'] is None,
          'Discovery, retrieval, adaptation and validation costs remain unknown.')
    record = reported_breakdown(); cartography.validate(record)
    origin = {'artifact': EVIDENCE, 'task_id': 'local-eval', 'contributors': ['fixture'],
              'attribution': 'local engineering fixture; not a recorded historical traversal',
              'bundle': {'schema': methods.BUNDLE_SCHEMA, 'task_id': 'local-eval', 'question_id': 'cartography', 'cartography': record}}
    projected = cartography.project([origin])
    check('breakdown-retains-constraint', projected['transitions'][0]['record']['revealed_constraints'] == ['integer-data-required'], 'Reciprocal provenance retained.')
    check('unvisited-stays-unvisited', projected['frontier'][0]['record']['status'] == 'unvisited' and projected['frontier'][0]['authority'] == 'none', 'No arrival or task admission inferred.')
    check('honest-none-stays-none', projected['encounters'][0]['record']['outcome'] == 'none', 'No connection manufactured by synthesis.')
    check('reports-not-hidden-state-measurements', projected['transitions'][0]['epistemic_status'] == 'attributed-worker-report', record['transitions'][0]['shift']['provenance'])
    check('no-change-is-valid', cartography.validate(no_change())['disposition'] == 'no-change', 'An explicit empty outcome satisfies v2; novelty is optional.')
    return {'schema': 'research-cartography-evals-v1', 'passed': all(c['passed'] for c in checks),
            'checks': len(checks), 'results': checks, 'input_method_definitions_sha256': digest([e['method'] for e in catalog['methods']]),
            'scope': 'Deterministic local engineering controls; synthetic refs are fixtures, not live provenance. No mathematical novelty, scientific review, latent-state measurement, runtime speedup or global shortest-path claim.'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__); parser.add_argument('--output')
    args = parser.parse_args(); output = run()
    if args.output:
        Path(args.output).write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps({'passed': output['passed'], 'checks': output['checks'],
                      'failed': [c['name'] for c in output['results'] if not c['passed']]}, indent=2))
    raise SystemExit(0 if output['passed'] else 1)
