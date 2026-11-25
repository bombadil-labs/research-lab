"""Attributed transitions, negative encounters, provenance and rollout gates."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'engine'))
from machine import Rejected, apply, replay, digest
import methods
import method_routes as routes
import method_cartography as cartography
import method_host
import cartography_evals as ev
from state_store import pack, unpack
from knowledge import project as project_findings
import test_methods as old
from test_method_routes import composed_method


def body():
    b = old.bundle(); b['cartography'] = ev.no_change()
    return b


def v2task():
    t = old.task(); t['owner']['method_policy_version'] = 2
    t['attempts_v4'][0]['method_policy_version'] = 2
    return t


def route_api(b):
    api = old.FakeAPI(b)
    document = json.loads((old.ROOT/'knowledge/methods/seeds/20261125-transports.json').read_text())
    # Same bytes as the operational adapters, deliberately synthetic immutable
    # fixture reference. No test writes a live registry or admission receipt.
    api.documents[(ev.LOCAL_REF['commit'], ev.LOCAL_REF['path'])] = document
    api.documents[('main', methods.SEED_INDEX)]['artifacts'].append(ev.LOCAL_REF)
    return api


def observed_application():
    b = body(); route = ev.route_fixture(); catalog = ev.local_catalog()
    checked = routes.check_route(route, routes.catalog_resolver(catalog))
    use = old.use(); use.update(method_ref=route['steps'][0]['method_ref'],
                               context=deepcopy(route['initial']['facts']), outcome='useful-positive')
    b['uses'] = [use]
    c = b['cartography']; c.update(disposition='recorded', rationale='Record the explicitly carried original input.')
    c['transitions'] = [{'id': 'carry-matrix', 'kind': 'application', 'status': 'observed', 'use_id': use['id'],
        'transport_id': 'gram-with-matrix', 'before': route['initial'], 'after': checked['trace'][0]['after'],
        'shift': {'provenance': 'worker-report', 'summary': 'Both certificates remain possible because the integer matrix was retained.',
                  'newly_salient': ['Arithmetic input sidecar'], 'receded': [], 'preserved': ['Fixed ambient lattice'],
                  'new_affordances': ['Separate exact index calculation']},
        'basis': [ev.LOCAL_REF], 'evidence': [ev.EVIDENCE], 'revealed_constraints': []}]
    return b


class CartographySchema(unittest.TestCase):
    def test_no_change_and_none_are_first_class_outcomes(self):
        cartography.validate(ev.no_change())
        report = ev.reported_breakdown(); cartography.validate(report)
        report['encounters'][0]['outcome'] = 'partial-overlap'; cartography.validate(report)
        report['encounters'][0]['outcome'] = 'universal-isomorphism'
        with self.assertRaises(Rejected): cartography.validate(report)

    def test_breakdown_needs_reciprocal_constraint_and_pinned_evidence(self):
        for mutation in ('no-constraint', 'no-reciprocal', 'no-evidence', 'mutable-ref'):
            with self.subTest(mutation=mutation):
                c = ev.reported_breakdown()
                if mutation == 'no-constraint': c['transitions'][0]['revealed_constraints'] = []
                elif mutation == 'no-reciprocal': c['constraints'][0]['revealed_by'] = []
                elif mutation == 'no-evidence': c['constraints'][0]['evidence'] = []
                else: c['transitions'][0]['evidence'][0]['commit'] = 'main'
                with self.assertRaises(Rejected): cartography.validate(c)

    def test_proposal_and_frontier_never_invent_an_arrival(self):
        c = ev.reported_breakdown(); t = c['transitions'][0]
        t.update(status='proposed', evidence=[], after={'representation': 'saturation', 'facts': {}})
        with self.assertRaisesRegex(Rejected, 'invent an arrival'): cartography.validate(c)
        t.pop('after')
        with self.assertRaisesRegex(Rejected, 'proposal cannot reveal'): cartography.validate(c)
        c['constraints'][0]['status'] = 'candidate'; cartography.validate(c)
        c['frontier'][0]['status'] = 'visited'
        with self.assertRaisesRegex(Rejected, 'not visited'): cartography.validate(c)

    def test_reports_and_reconstructions_are_not_neural_measurements(self):
        c = ev.reported_breakdown(); shift = c['transitions'][0]['shift']
        shift['provenance'] = 'retrospective-reconstruction'; cartography.validate(c)
        shift['latent_distance'] = 0.5
        with self.assertRaisesRegex(Rejected, 'hidden-state'): cartography.validate(c)
        shift.pop('latent_distance'); shift['provenance'] = 'measured-neural-activation'
        with self.assertRaises(Rejected): cartography.validate(c)

    def test_encounter_requires_distinct_immutable_bases(self):
        c = ev.reported_breakdown(); c['encounters'][0]['bases'] = [ev.LOCAL_REF, ev.LOCAL_REF]
        with self.assertRaisesRegex(Rejected, 'distinct'): cartography.validate(c)

    def test_projection_preserves_none_blockage_provenance_and_idempotence(self):
        b = body(); b['cartography'] = ev.reported_breakdown()
        record = {'artifact': ev.EVIDENCE, 'task_id': 'T', 'contributors': ['W2'],
                  'attribution': 'fixture', 'bundle': b}
        catalog = methods.project([record], old.VOCAB)
        self.assertEqual(catalog, methods.project(iter([record, record]), old.VOCAB))
        self.assertEqual(catalog['cartography']['encounters'][0]['record']['outcome'], 'none')
        graph = methods.extend_graph(project_findings([]), catalog)
        self.assertEqual(graph, methods.extend_graph(graph, catalog))
        self.assertTrue(any(a['predicate'] == 'revealed_constraint' for a in graph['assertions']))
        self.assertFalse(any(a['predicate'] in {'equivalent', 'authorizes', 'scientific_support'} for a in graph['assertions']))
        self.assertEqual(next(n for n in graph['nodes'] if n['kind'] == 'UnvisitedFrontier')['authority'], 'none')
        self.assertEqual(len(catalog['methods']), 0)

    def test_duplicate_artifact_ids_cannot_silently_replace_cartography(self):
        b = body(); b['cartography'] = ev.reported_breakdown()
        r = {'artifact': ev.EVIDENCE, 'bundle': b}; other = deepcopy(r)
        other['bundle']['cartography']['transitions'][0]['shift']['summary'] = 'A different report.'
        with self.assertRaisesRegex(Rejected, 'Conflicting'): cartography.project([r, other])


class CartographyHost(unittest.TestCase):
    def test_policy_v2_required_only_on_new_claims_and_speculation(self):
        api = old.FakeAPI(); api.documents[('main', method_host.POLICY_PATH)]['version'] = 2
        for action in ('claim', 'speculate'):
            self.assertEqual(method_host.rollout_source(api, {}, action)['method_policy_version'], 2)
        for action in ('complete', 'recover_complete', 'recover_handoff'):
            self.assertEqual(method_host.rollout_source(api, {}, action), {})
        api.documents[('main', method_host.POLICY_PATH)]['version'] = True
        with self.assertRaises(Rejected): method_host.rollout_source(api, {}, 'claim')

    def test_original_v1_attempt_is_not_retroactively_upgraded(self):
        t = v2task(); t['attempts_v4'][0]['method_policy_version'] = 1
        self.assertTrue(method_host.verify(old.FakeAPI(), old.ARTIFACT, t, {'attempt_id': 'A'})['methods_validated'])
        self.assertNotIn('method_cartography_validated', method_host.verify(old.FakeAPI(), old.ARTIFACT, t, {'attempt_id': 'A'}))
        with self.assertRaisesRegex(Rejected, 'cartography disposition'):
            method_host.verify(old.FakeAPI(), old.ARTIFACT, v2task(), {'attempt_id': 'A'})

    def test_no_change_satisfies_v2_without_claiming_discovery(self):
        out = method_host.verify(old.FakeAPI(body()), old.ARTIFACT, v2task(), {'attempt_id': 'A'})
        self.assertTrue(out['method_cartography_validated'])
        self.assertEqual(out['method_contributors'], [])

    def test_application_is_checked_against_exact_transport_and_context(self):
        b = observed_application()
        out = method_host.verify(route_api(b), old.ARTIFACT, v2task(), {'attempt_id': 'A'})
        self.assertTrue(out['method_cartography_validated'])
        b['cartography']['transitions'][0]['after']['facts']['saturation_index_computed'] = True
        with self.assertRaisesRegex(Rejected, 'contradicts declared transport'):
            method_host.verify(route_api(b), old.ARTIFACT, v2task(), {'attempt_id': 'A'})
        b = observed_application(); b['cartography']['transitions'][0].pop('transport_id')
        with self.assertRaisesRegex(Rejected, 'exact declared transport'):
            method_host.verify(route_api(b), old.ARTIFACT, v2task(), {'attempt_id': 'A'})
        b = observed_application(); b['cartography']['transitions'][0]['before']['facts']['integer_entries'] = 1
        with self.assertRaisesRegex(Rejected, 'contradicts its method-use context'):
            method_host.verify(route_api(b), old.ARTIFACT, v2task(), {'attempt_id': 'A'})

    def test_unknown_representation_and_missing_evidence_rejected(self):
        b = body(); b['cartography'] = ev.reported_breakdown()
        api = old.FakeAPI(b); api.read = lambda ref, path: (None, None)
        with self.assertRaisesRegex(Rejected, 'cartographic evidence'):
            method_host.verify(api, old.ARTIFACT, v2task(), {'attempt_id': 'A'})
        b['cartography']['transitions'][0]['before']['representation'] = 'unregistered'
        with self.assertRaisesRegex(Rejected, 'Unknown cartographic'):
            method_host.verify(old.FakeAPI(b), old.ARTIFACT, v2task(), {'attempt_id': 'A'})

    def test_composition_inherits_component_authors_and_independence_gate(self):
        b = body(); b['methods'] = [composed_method()]
        result = method_host.verify(route_api(b), old.ARTIFACT, v2task(), {'attempt_id': 'A'})
        self.assertEqual(result['method_contributors'], ['W2'])
        t = v2task(); t.update(kind='review', target_task='ORIGINAL', target_authors=['W2'])
        with self.assertRaisesRegex(Rejected, 'target contributor'):
            method_host.verify(route_api(b), old.ARTIFACT, t, {'attempt_id': 'A'}, {'tasks': []})

    def test_composition_needs_registered_components_and_exact_contract(self):
        b = body(); b['methods'] = [composed_method()]
        api = route_api(b); api.documents[('main', methods.SEED_INDEX)]['artifacts'] = []
        with self.assertRaisesRegex(Rejected, 'Unregistered'):
            method_host.verify(api, old.ARTIFACT, v2task(), {'attempt_id': 'A'})
        b['methods'][0]['transports'][0]['produces']['false_extra_guarantee'] = True
        with self.assertRaisesRegex(Rejected, 'exact derived contract'):
            method_host.verify(route_api(b), old.ARTIFACT, v2task(), {'attempt_id': 'A'})

    def test_composition_host_uses_canonical_component_assessments(self):
        b = body(); b['methods'] = [composed_method()]; api = route_api(b)
        ref = b['methods'][0]['composition']['steps'][0]['method_ref']
        assessment = old.bundle(); assessment['assessments'] = [{'method_ref': ref, 'verdict': 'rejected',
            'scope': 'A counterexample within the declared domain.', 'rationale': 'Synthetic accepted assessment fixture.',
            'evidence': [ev.EVIDENCE]}]
        path = 'lab/factory/reviews/fixture/METHODS.json'
        api.documents[('3'*40, path)] = assessment
        review = {'id': 'R', 'kind': 'review', 'status': 'completed', 'result': {
            'commit': '3'*40, 'methods_path': path, 'method_assessments_verified': True}}
        with self.assertRaisesRegex(Rejected, 'incompatible'):
            method_host.verify(api, old.ARTIFACT, v2task(), {'attempt_id': 'A'}, {'tasks': [review]})
        # An unverified worker-supplied verdict is not an accepted assessment.
        review['result']['method_assessments_verified'] = False
        self.assertTrue(method_host.verify(api, old.ARTIFACT, v2task(), {'attempt_id': 'A'}, {'tasks': [review]})['methods_validated'])

    def test_trusted_projection_requires_explicit_host_verification(self):
        b = body(); b['cartography'] = ev.reported_breakdown()
        api = old.FakeAPI(b)
        t = {'id': 'T', 'status': 'completed', 'authored_by': ['W2'],
             'result': {**old.ARTIFACT, 'methods_validated': True}}
        with self.assertRaisesRegex(Rejected, 'Unverified cartography'):
            method_host.project(api, {'tasks': [t]})
        t['result']['method_cartography_validated'] = True
        catalog = method_host.project(api, {'tasks': [t]})
        self.assertEqual(len(catalog['cartography']['constraints']), 1)
        self.assertEqual(api.writes, [('research/project-coordination', methods.CATALOG_PATH)])
        method_host.project(api, {'tasks': [t]}); self.assertEqual(len(api.writes), 1)


class CartographyAdmission(unittest.TestCase):
    def test_v2_completion_requires_both_gates_then_replays_and_archives(self):
        import test_admission_v4 as v
        initial = v.migrate(v.initial())
        claim = v.cmd(initial, 'claim', 'claim-v2', attempt_id='A', run_id='run-A')
        s, _ = apply(initial, claim, v.principal('W1'), v.facts(token='secret-A', command_ref={'method_policy_version': 2}))
        self.assertEqual(s['tasks'][0]['attempts_v4'][0]['method_policy_version'], 2)
        complete = v.cmd(s, 'complete', 'finish-v2', attempt_id='A', generation=1, lease_token='secret-A', data={'artifact': v.result('A')})
        a = v.artifact('A'); a.update(methods_validated=True, method_assessments_verified=False, method_contributors=['W2'])
        with self.assertRaisesRegex(Rejected, 'cartography disposition'):
            apply(s, complete, v.principal('W1'), v.facts(artifact=a))
        a['method_cartography_validated'] = True
        out, _ = apply(s, complete, v.principal('W1'), v.facts(artifact=a))
        self.assertTrue(out['tasks'][0]['result']['method_cartography_validated'])
        self.assertEqual(out['tasks'][1]['target_authors'], ['W1', 'W2'])
        self.assertEqual(replay(v.initial(), out['_engine']['journal'], out['_engine']['contexts']), out)
        compact, objects = pack(out); self.assertEqual(unpack(compact, lambda path: objects[path]), out)

    def test_speculation_v2_keeps_original_v1_contract(self):
        import test_admission_v4 as v
        initial = v.migrate(v.initial())
        c = v.cmd(initial, 'claim', 'original-v1', attempt_id='A', run_id='run-A')
        s, _ = apply(initial, c, v.principal('W1'), v.facts(token='secret-A', command_ref={'method_policy_version': 1}))
        c = v.cmd(s, 'speculate', 'replacement-v2', worker='W2', attempt_id='B', run_id='run-B')
        out, _ = apply(s, c, v.principal('W2'), v.facts(v.T3, token='secret-B', command_ref={'method_policy_version': 2}))
        self.assertEqual([a['method_policy_version'] for a in out['tasks'][0]['attempts_v4']], [1, 2])
        self.assertEqual(method_host.policy_version_for(out['tasks'][0], {'attempt_id': 'A'}), 1)

    def test_original_v1_orphan_recovers_without_v2_requirement(self):
        import test_admission_v4 as v
        initial = v.migrate(v.initial())
        c = v.cmd(initial, 'claim', 'original-v1-recovery', attempt_id='A', run_id='run-A')
        s, _ = apply(initial, c, v.principal('W1'), v.facts(token='secret-A', command_ref={'method_policy_version': 1}))
        c = v.cmd(s, 'fence_stalled', 'fence-v1-original', worker='W2', data={'attempt_id': 'A'})
        s, _ = apply(s, c, v.principal('W2'), v.facts(v.T3))
        c = v.cmd(s, 'recover_complete', 'recover-v1-original', worker='W2', data={'source_attempt_id': 'A', 'artifact': v.result('A')})
        a = v.artifact('A'); a.update(methods_validated=True, method_assessments_verified=False, method_contributors=[])
        out, receipt = apply(s, c, v.principal('W2'), v.facts(v.T3, artifact=a, command_ref={'method_policy_version': 2}))
        self.assertTrue(receipt['response']['recovered'])
        self.assertEqual(out['tasks'][0]['winning_attempt_id'], 'A')
        self.assertNotIn('method_cartography_validated', out['tasks'][0]['result'])
        self.assertEqual(out['tasks'][0]['authored_by'], ['W1'])

    def test_planner_finalization_enforces_v2_and_preserves_authors(self):
        import test_planner_handoffs as p
        s = p.initial(); c = p.command(s, 'claim', run_id=p.RUN)
        s, _ = apply(s, c, p.W2, p.facts(lease_token='fixture-token', command_ref={'method_policy_version': 2}))
        c = p.owned_command(s, 'enqueue'); c['data'] = {'tasks': [deepcopy(p.CHILD)], 'finalize': True, 'artifact': p.REF}
        a = deepcopy(p.ARTIFACT); a.update(methods_validated=True, method_assessments_verified=False, method_contributors=['W1'])
        with self.assertRaisesRegex(Rejected, 'cartography disposition'): apply(s, c, p.W2, p.facts(artifact=a))
        a['method_cartography_validated'] = True
        out, _ = apply(s, c, p.W2, p.facts(artifact=a))
        self.assertTrue(out['tasks'][0]['result']['method_cartography_validated'])
        self.assertEqual(out['tasks'][0]['authored_by'], ['W1', 'W2'])


if __name__ == '__main__': unittest.main()
