"""Contract-checking prototype for three lattice transports (PR #79 plan item C).

Usage: python3 -I lattice_contract_check.py ENGINE_DIR METHODS_JSON OUT_JSON

Question: given the column Gram matrix and a target saturation index, which listed sidecar
suffices on a stated battery, and what pair separates each one that fails?

Reuses the lab's `lattice_signature` (target, rank, Smith factors), `summary_collision`
(determination) and `find_routes` (what the declarations allow). Reads the catalog; writes one
file. Changes no contract, registers nothing, and infers nothing beyond the batteries.

Frozen before the first run, in the PR #79 discussion: the candidates, the meaning of
"maximal minors", the three batteries and the author's predictions.
Values are ints or nested tuples of ints, compared with ==.
"""
import hashlib, itertools, json, math, sys

engine, catalog_path, out_path = sys.argv[1:4]
sys.path.insert(0, engine)
from method_tools import lattice_signature, summary_collision  # noqa: E402
import method_routes  # noqa: E402

catalog = json.load(open(catalog_path))

CONTRACTS = [('integer-matrix-gram-transport', 'gram-only'),
             ('integer-matrix-gram-transport', 'gram-with-matrix'),
             ('retained-lattice-index', 'index-from-retained-matrix')]


def pinned(method_id, transport_id):
    hits = [e for e in catalog['methods'] if e['method']['id'] == method_id
            and any(t['id'] == transport_id for t in e['method'].get('transports', []))]
    assert len(hits) == 1, (method_id, transport_id, len(hits))
    e = hits[0]
    t = next(t for t in e['method']['transports'] if t['id'] == transport_id)
    return {'method_id': method_id, 'transport_id': transport_id, 'revision_id': e['revision_id'],
            'definition_ref': e['definition_ref'], 'review_state': e['review_state'],
            'declared': {k: t[k] for k in ('from', 'to', 'relation', 'requires', 'preserves', 'produces', 'forgets')},
            'method_guards': {g['key']: g['equals'] for g in e['method']['preconditions']}}


def admitted(v):
    return type(v) is int or (type(v) is tuple and all(admitted(x) for x in v))


def battery(rows, cols, bound):
    cells = rows * cols
    return [tuple(tuple(v[r * cols + c] for c in range(cols)) for r in range(rows))
            for v in itertools.product(range(-bound, bound + 1), repeat=cells)]


def gram(m):
    cols = list(zip(*m))
    return tuple(tuple(sum(x * y for x, y in zip(a, b)) for b in cols) for a in cols)


def abs_maximal_minors(m):
    """Absolute values of all k x k minors, k = number of columns, row subsets in lexicographic
    order. On a matrix of rank below k every entry is 0; no lower-order minors are substituted."""
    k = len(m[0])
    def det(rows):
        if k == 1:
            return rows[0][0]
        if k == 2:
            return rows[0][0] * rows[1][1] - rows[0][1] * rows[1][0]
        raise ValueError('only one or two columns are supported')
    return tuple(abs(det([m[i] for i in idx])) for idx in itertools.combinations(range(len(m)), k))


CANDIDATES = ['gcd_of_entries', 'rank', 'smith_invariant_factors', 'abs_maximal_minors', 'full_matrix']
BATTERIES = [('2x2 entries -5..5 (control)', 2, 2, 5), ('3x2 entries -2..2 (control)', 3, 2, 2),
             ('3x2 entries -3..3 (scope)', 3, 2, 3)]
PREDICTED = {'2x2 entries -5..5 (control)': {'gcd_of_entries': True, 'rank': False, 'smith_invariant_factors': True, 'abs_maximal_minors': False, 'full_matrix': True},
             '3x2 entries -2..2 (control)': {'gcd_of_entries': False, 'rank': False, 'smith_invariant_factors': True, 'abs_maximal_minors': True, 'full_matrix': True},
             '3x2 entries -3..3 (scope)': {'gcd_of_entries': False, 'rank': False, 'smith_invariant_factors': True, 'abs_maximal_minors': False, 'full_matrix': True}}


def determines(states, a, b):
    """Is b a function of a on these states? Uses the lab's collision checker."""
    r = summary_collision(states, a.__getitem__, b.__getitem__, exhaustive=True)
    if r['outcome'] == 'counterexample':
        w = [list(map(list, x)) for x in r['witness']]
        return {'holds': False, 'witness': w, 'values_of_target': [b[x] for x in r['witness']]}
    return {'holds': True}


out = {'schema': 'lattice-contract-observations-0', 'status': 'unassessed observations on finite batteries; not a lab finding',
       'catalog_content_sha256': catalog.get('content_sha256'),
       'contracts': [pinned(*c) for c in CONTRACTS], 'candidates': CANDIDATES,
       'maximal_minors_definition': abs_maximal_minors.__doc__.strip(), 'batteries': []}

for name, rows, cols, bound in BATTERIES:
    S = battery(rows, cols, bound)
    sig = {m: lattice_signature([list(r) for r in m]) for m in S}
    V = {'gram': {m: gram(m) for m in S},
         'saturation_index': {m: sig[m]['saturation_index'] for m in S},
         'gcd_of_entries': {m: math.gcd(*[x for r in m for x in r]) for m in S},
         'rank': {m: sig[m]['rank'] for m in S},
         'smith_invariant_factors': {m: tuple(sig[m]['smith_invariants']) for m in S},
         'abs_maximal_minors': {m: abs_maximal_minors(m) for m in S},
         'full_matrix': {m: m for m in S}}
    assert all(admitted(v) for table in V.values() for v in table.values())
    rec = {'name': name, 'rows': rows, 'cols': cols, 'bound': bound, 'size': len(S),
           'id': hashlib.sha256(f'{rows}x{cols}:{-bound}..{bound}:itertools.product row-major'.encode()).hexdigest()[:12],
           'classes': {k: len(set(t.values())) for k, t in V.items()},
           'gram_alone_determines': {k: determines(S, V['gram'], V[k]) for k in ['saturation_index'] + CANDIDATES},
           'sidecar': {}}
    for c in CANDIDATES:
        joint = {m: (V['gram'][m], V[c][m]) for m in S}
        d = determines(S, joint, V['saturation_index'])
        d['adds_information_to_gram'] = not rec['gram_alone_determines'][c]['holds']
        d['predicted'] = PREDICTED[name][c]
        d['prediction_correct'] = d['holds'] == d['predicted']
        rec['sidecar'][c] = d
    out['batteries'].append(rec)

# What the declarations allow, from the lab's own route search (advisory, as the engine says).
guards = {'integer_entries': True, 'integer_matrix_retained': True, 'ambient_lattice_fixed': True,
          'matrix_within_bound': True, 'exact_arithmetic': True}
initial = {'representation': 'integer-lattice', 'facts': guards}
def routes(goal_facts):
    r = method_routes.find_routes(catalog, initial, {'representation': 'saturation', 'facts': goal_facts})
    return {'routes': [[s['transport_id'] for s in x['route']['steps']] for x in r['routes']],
            'blocked': [{'steps': [s['transport_id'] for s in b['steps']], 'issue': b['issue']} for b in r['blocked_frontier']
                        if any(s['transport_id'] == 'index-from-retained-matrix' for s in b['steps'])]}
out['declared_routes'] = {'to saturation_index_computed': routes({'saturation_index_computed': True}),
                          'to rank_computed': routes({'rank_computed': True})}

# Declared against measured, per battery. Only facts a battery can test are compared.
cmp = []
for b in out['batteries']:
    g = b['gram_alone_determines']
    cmp.append({'battery': b['name'],
                'gram-only forgets the matrix: Gram does not determine the matrix': not g['full_matrix']['holds'],
                'declared route to the index after gram-only is blocked, and Gram does not determine the index': not g['saturation_index']['holds'],
                'gram-with-matrix keeps the matrix: Gram with the matrix determines the index': b['sidecar']['full_matrix']['holds'],
                'rank is declared only after the retained-matrix step, yet Gram alone determines rank': g['rank']['holds']})
out['declared_against_measured'] = cmp
out['predictions'] = {'total': sum(len(b['sidecar']) for b in out['batteries']),
                      'correct': sum(d['prediction_correct'] for b in out['batteries'] for d in b['sidecar'].values()),
                      'wrong': [(b['name'], c) for b in out['batteries'] for c, d in b['sidecar'].items() if not d['prediction_correct']]}
json.dump(out, open(out_path, 'w'), indent=1)
for b in out['batteries']:
    print(b['name'], b['size'])
    print('  gram alone determines:', {k: v['holds'] for k, v in b['gram_alone_determines'].items()})
    for c, d in b['sidecar'].items():
        print(f"  gram + {c:24s} suffices={d['holds']!s:5s} adds={d['adds_information_to_gram']!s:5s} predicted={d['predicted']!s:5s}",
              '' if d['holds'] else f"witness={d['witness']} index={d['values_of_target']}")
print(json.dumps(out['declared_routes'], indent=1)[:1500])
print(json.dumps(out['declared_against_measured'], indent=1))
print(out['predictions'])
