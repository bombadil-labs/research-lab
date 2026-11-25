"""Attributed inquiry changes, constraints and unvisited frontiers.

These are worker reports attached to admitted work, never neural measurements,
human-reviewed Shadow Walker arrivals, or new scientific authorization.
"""
from machine import require, digest
import method_routes as routes

SCHEMA = 'research-cartography-v1'
KINDS = {'transitions', 'constraints', 'frontier', 'encounters'}
ENCOUNTERS = {'correspondence', 'tension', 'mismatch', 'partial-overlap', 'convergence', 'none'}


def validate(value, uses=()):
    import methods as m
    require(isinstance(value, dict) and value.get('schema') == SCHEMA, 'Cartography schema')
    require(set(value) == {'schema', 'disposition', 'rationale'} | KINDS, 'Explicit cartography fields')
    require(value['disposition'] in {'recorded', 'no-change'}, 'Cartography disposition')
    m.text(value['rationale'], 'Cartography rationale')
    ids = {}
    for kind in sorted(KINDS):
        entries = value[kind]
        require(isinstance(entries, list) and len(entries) <= 16, 'Bounded ' + kind)
        ids[kind] = set()
        for entry in entries:
            require(isinstance(entry, dict) and isinstance(entry.get('id'), str) and
                    m.KEY.fullmatch(entry['id']) and entry['id'] not in ids[kind], 'Unique cartographic ID')
            ids[kind].add(entry['id'])
    require((value['disposition'] == 'recorded') == any(value[k] for k in KINDS),
            'No-change contains no invented movement; recorded needs an actual record')
    use_by_id = {u['id']: u for u in uses}
    for t in value['transitions']:
        require(set(t) <= {'id', 'kind', 'status', 'before', 'after', 'shift', 'basis',
                          'evidence', 'use_id', 'transport_id', 'revealed_constraints'} and
                {'id', 'kind', 'status', 'before', 'shift', 'basis', 'evidence', 'revealed_constraints'} <= set(t),
                'Explicit transition fields')
        require(t['kind'] in {'application', 'revisit', 'reframe'}, 'Transition kind')
        require(t['status'] in {'proposed', 'observed', 'blocked'}, 'Transition status')
        routes.state(t['before']); m.refs(t['basis'])
        if t['status'] == 'observed':
            routes.state(t.get('after'))
        else:
            require('after' not in t, 'Untraversed or blocked transition cannot invent an arrival')
        if t['status'] == 'proposed':
            require(t['evidence'] == [], 'Proposal has sources in basis, not executed evidence')
        else:
            m.refs(t['evidence'])
        shift = t['shift']
        require(isinstance(shift, dict) and set(shift) == {'provenance', 'summary', 'newly_salient',
                'receded', 'preserved', 'new_affordances'}, 'Explicit reported shift; no hidden-state measurements')
        require(shift['provenance'] in {'worker-report', 'retrospective-reconstruction'}, 'Reported shift provenance')
        m.text(shift['summary'], 'Shift summary')
        for key in ('newly_salient', 'receded', 'preserved', 'new_affordances'):
            m.strings(shift[key], 'Shift ' + key)
        m.strings(t['revealed_constraints'], 'Revealed constraints')
        require(set(t['revealed_constraints']) <= ids['constraints'], 'Unresolved revealed constraint')
        if t['status'] == 'blocked':
            require(t['revealed_constraints'], 'A breakdown must retain a revealed constraint')
        if t['kind'] == 'application':
            use = use_by_id.get(t.get('use_id'))
            require(use and use['selection'] == 'selected', 'Application needs its selected method-use record')
            if t['status'] == 'proposed':
                require(use['outcome'] == 'inconclusive', 'A proposed application cannot claim a useful result')
        else:
            require('use_id' not in t and 'transport_id' not in t, 'Use identity belongs to an application')
    for c in value['constraints']:
        require(set(c) == {'id', 'statement', 'scope', 'status', 'revealed_by', 'evidence'}, 'Explicit constraint fields')
        for key in ('statement', 'scope'):
            m.text(c[key], 'Constraint ' + key)
        require(c['status'] in {'candidate', 'observed-counterexample'}, 'Constraint status')
        m.strings(c['revealed_by'], 'Constraint origins')
        require(set(c['revealed_by']) <= ids['transitions'], 'Unresolved constraint origin')
        if c['status'] == 'observed-counterexample':
            m.refs(c['evidence'])
            require(all(next(t for t in value['transitions'] if t['id'] == tid)['status'] != 'proposed'
                        for tid in c['revealed_by']), 'A proposal cannot reveal an observed counterexample')
        else:
            require(isinstance(c['evidence'], list) and len(c['evidence']) <= 64, 'Bounded candidate evidence list')
            for e in c['evidence']:
                m.validate_ref(e)
        for tid in c['revealed_by']:
            t = next(t for t in value['transitions'] if t['id'] == tid)
            require(c['id'] in t['revealed_constraints'], 'Constraint provenance must be reciprocal')
    for t in value['transitions']:
        for cid in t['revealed_constraints']:
            require(t['id'] in next(c for c in value['constraints'] if c['id'] == cid)['revealed_by'],
                    'Transition constraint provenance must be reciprocal')
    for f in value['frontier']:
        require(set(f) == {'id', 'question', 'status', 'origin', 'basis', 'scope'}, 'Explicit frontier fields')
        for key in ('question', 'scope'):
            m.text(f[key], 'Frontier ' + key)
        require(f['status'] in {'unvisited', 'blocked', 'withdrawn'}, 'Frontier is not visited territory')
        require(f['origin'] in {'operation-adjacent', 'breakdown', 'comparison', 'reframing'}, 'Frontier origin')
        m.refs(f['basis'])
    for e in value['encounters']:
        require(set(e) == {'id', 'bases', 'outcome', 'scope', 'summary', 'uncertainty'}, 'Explicit encounter fields')
        m.refs(e['bases'])
        require(len({digest(x) for x in e['bases']}) >= 2, 'Encounter needs distinct source-pinned bases')
        require(e['outcome'] in ENCOUNTERS, 'Honest encounter outcome')
        for key in ('scope', 'summary'):
            m.text(e[key], 'Encounter ' + key)
        m.strings(e['uncertainty'], 'Encounter uncertainty', nonempty=True)
    return value


def evidence(value):
    for t in value['transitions']:
        yield from t['basis']; yield from t['evidence']
    for c in value['constraints']:
        yield from c['evidence']
    for f in value['frontier']:
        yield from f['basis']
    for e in value['encounters']:
        yield from e['bases']


def project(records):
    output = {k: {} for k in KINDS}
    for record in records:
        value = record['bundle'].get('cartography')
        if value is None:
            continue
        validate(value, record['bundle'].get('uses', []))
        origin = {k: record[k] for k in ('artifact', 'task_id', 'contributors', 'attribution') if k in record}
        for kind in sorted(KINDS):
            for item in value[kind]:
                rid = 'cartography:' + digest({'artifact': record['artifact'], 'kind': kind, 'id': item['id']})
                entry = {'id': rid, 'record': item, 'origin': origin,
                         'epistemic_status': 'attributed-worker-report', 'authority': 'none'}
                require(rid not in output[kind] or output[kind][rid] == entry, 'Conflicting cartographic provenance')
                output[kind][rid] = entry
    return {'schema': 'research-cartography-index-v1', 'authority': 'none',
            **{k: [v[i] for i in sorted(v)] for k, v in sorted(output.items())}}


def extend_graph(nodes, assertions, catalog):
    kinds = {'transitions': 'ResearchTransition', 'constraints': 'RevealedConstraint',
             'frontier': 'UnvisitedFrontier', 'encounters': 'ResearchEncounter'}
    index = catalog.get('cartography', {})
    def assertion(predicate, roles, scope, evidence_refs):
        a = {'predicate': predicate, 'roles': roles, 'scope': scope, 'evidence': evidence_refs,
             'authority': 'none', 'epistemic_status': 'attributed-worker-report'}
        aid = 'assertion:' + digest(a); assertions[aid] = {'id': aid, **a}
    for kind, name in kinds.items():
        for entry in index.get(kind, []):
            nodes[entry['id']] = {'kind': name, **entry}
            item = entry['record']; artifact = entry['origin']['artifact']
            if kind == 'transitions':
                for cid in item['revealed_constraints']:
                    target = 'cartography:' + digest({'artifact': artifact, 'kind': 'constraints', 'id': cid})
                    assertion('revealed_constraint', {'transition': [entry['id']], 'constraint': [target]},
                              'A reported constraint revealed in this exact traversal.', item['evidence'])
                if item.get('use_id'):
                    matches = [u for u in catalog['uses'] if u['origin']['artifact'] == artifact and
                               u['use']['id'] == item['use_id']]
                    require(len(matches) == 1, 'Projected application use missing')
                    assertion('situated_application', {'transition': [entry['id']], 'use': [matches[0]['id']]},
                              'Reported application, not a new scientific approval.', item['basis'])
            refs = item.get('bases', item.get('basis', []))
            for ref in refs:
                eid = 'artifact:' + digest(ref)
                nodes.setdefault(eid, {'id': eid, 'kind': 'EvidenceReference', 'ref': ref})
                assertion('cartographic_basis', {'record': [entry['id']], 'source': [eid]},
                          item.get('scope', 'Exact historical basis; no inferred semantic equivalence.'), [ref])
