"""Sketch: index representation changes by what they forget, measured on a shared battery.

Usage: python3 -I kernel_sketch.py ENGINE_DIR OUT_JSON
Uses the lab's own method_tools.summary_collision and lattice_signature, unmodified.
Everything here is scoped to the enumerated battery. Nothing is extrapolated.
"""
import json, sys, itertools, math, collections
sys.path.insert(0, sys.argv[1])
from method_tools import summary_collision, lattice_signature

R = 5
BATTERY = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(-R, R + 1), repeat=4)]
INB = set(BATTERY)
SIG = {m: lattice_signature([list(r) for r in m]) for m in BATTERY}


def col_gram(m):
    (a, b), (c, d) = m
    return (a * a + c * c, a * b + c * d, b * b + d * d)


def row_gram(m):
    (a, b), (c, d) = m
    return (a * a + b * b, a * c + b * d, c * c + d * d)


OBS = {
    'matrix': lambda m: m,
    'col_gram': col_gram,
    'row_gram': row_gram,
    'spectrum': lambda m: (col_gram(m)[0] + col_gram(m)[2], (m[0][0] * m[1][1] - m[0][1] * m[1][0]) ** 2),
    'smith': lambda m: tuple(SIG[m]['smith_invariants']),
    'sat_index': lambda m: SIG[m]['saturation_index'],
    'abs_det': lambda m: abs(m[0][0] * m[1][1] - m[0][1] * m[1][0]),
    'content': lambda m: math.gcd(*m[0], *m[1]),
    'rank': lambda m: SIG[m]['rank'],
    'mod2': lambda m: tuple(x % 2 for r in m for x in r),
}
VAL = {k: {m: f(m) for m in BATTERY} for k, f in OBS.items()}


def refines(a_vals, b_vals):
    """Does b factor through a on the battery? Uses the lab's collision checker."""
    r = summary_collision(BATTERY, a_vals.__getitem__, b_vals.__getitem__, exhaustive=True)
    return (r['outcome'] != 'counterexample'), r.get('witness'), r.get('answers')


names = list(OBS)
order, witness = {}, {}
for a in names:
    for b in names:
        ok, w, ans = refines(VAL[a], VAL[b])
        order[(a, b)] = ok
        if not ok:
            witness[f'{a} -/-> {b}'] = {'pair': w, 'answers': ans}

blocks = {k: len(set(v.values())) for k, v in VAL.items()}


def vi(a, b):
    """Variation of information between two partitions of the battery, in bits."""
    n = len(BATTERY)
    ca, cb = collections.Counter(VAL[a].values()), collections.Counter(VAL[b].values())
    cab = collections.Counter((VAL[a][m], VAL[b][m]) for m in BATTERY)
    h = lambda c: -sum(v / n * math.log2(v / n) for v in c.values())
    return round(2 * h(cab) - h(ca) - h(cb), 3)


# symmetry blindness: is the observer constant along each move, wherever the move stays in the battery?
MOVES = {
    'swap_rows': lambda m: (m[1], m[0]),
    'negate_row': lambda m: (tuple(-x for x in m[0]), m[1]),
    'add_row': lambda m: (m[0], (m[1][0] + m[0][0], m[1][1] + m[0][1])),
    'swap_cols': lambda m: ((m[0][1], m[0][0]), (m[1][1], m[1][0])),
    'negate_col': lambda m: ((-m[0][0], m[0][1]), (-m[1][0], m[1][1])),
    'add_col': lambda m: ((m[0][0], m[0][1] + m[0][0]), (m[1][0], m[1][1] + m[1][0])),
    'transpose': lambda m: ((m[0][0], m[1][0]), (m[0][1], m[1][1])),
    'double': lambda m: tuple(tuple(2 * x for x in r) for r in m),
}
blind = {k: sorted(g for g, mv in MOVES.items()
                   if all(VAL[k][m] == VAL[k][mv(m)] for m in BATTERY if mv(m) in INB))
         for k in names}

# necessary-condition check: if b factors through a, every move a is blind to, b is blind to
filter_violations = [(a, b) for a in names for b in names
                     if order[(a, b)] and not set(blind[a]) <= set(blind[b])]
# how much the cheap filter prunes: pairs it rules out, and whether any were actually fine
ruled_out = [(a, b) for a in names for b in names if a != b and not set(blind[a]) <= set(blind[b])]
true_pairs = [(a, b) for a in names for b in names if a != b and order[(a, b)]]
false_pairs = [(a, b) for a in names for b in names if a != b and not order[(a, b)]]

# query 1: standing at col_gram, what is still computable?
from_gram = [b for b in names if order[('col_gram', b)] and b != 'col_gram']
# query 2: which representations keep sat_index available?
keeps_index = [a for a in names if order[(a, 'sat_index')] and a != 'sat_index']

# query 3: smallest sidecar to carry with col_gram so sat_index survives
def joined(keys):
    return {m: tuple(VAL[k][m] for k in keys) for m in BATTERY}

sidecars = []
for extra in names:
    if extra in ('col_gram', 'sat_index'):
        continue
    j = joined(['col_gram', extra])
    ok, w, ans = refines(j, VAL['sat_index'])
    sidecars.append({'sidecar': extra, 'blocks_of_sidecar': blocks[extra], 'index_recoverable': ok})
sidecars.sort(key=lambda s: (not s['index_recoverable'], s['blocks_of_sidecar']))

# scope check: does the cheapest sidecar survive a different battery (3 rows, 2 columns)?
B32 = [tuple(zip(*[iter(v)] * 2)) for v in itertools.product(range(-2, 3), repeat=6)]
def g32(m):
    c0 = [r[0] for r in m]; c1 = [r[1] for r in m]
    return (sum(x * x for x in c0), sum(x * y for x, y in zip(c0, c1)), sum(y * y for y in c1))
sig32 = {m: lattice_signature([list(r) for r in m]) for m in B32}
r32 = summary_collision(B32, lambda m: (g32(m), math.gcd(*[x for r in m for x in r])),
                        lambda m: sig32[m]['saturation_index'], exhaustive=True)

hasse = []
for a in names:
    for b in names:
        if a != b and order[(a, b)] and not order[(b, a)]:
            if not any(c not in (a, b) and order[(a, c)] and order[(c, b)]
                       and not order[(c, a)] and not order[(b, c)] for c in names):
                hasse.append([a, b])
equiv = [[a, b] for a, b in itertools.combinations(names, 2) if order[(a, b)] and order[(b, a)]]

out = {
    'battery': f'all 2x2 integer matrices with entries in [-{R},{R}]', 'battery_size': len(BATTERY),
    'blocks': blocks, 'covering_relations_fine_to_coarse': hasse, 'equivalent_on_battery': equiv,
    'blind_to': blind,
    'filter': {'violations_of_necessary_condition': filter_violations,
               'non_factoring_pairs': len(false_pairs),
               'non_factoring_pairs_ruled_out_by_blindness_alone': sum(1 for p in false_pairs if p in ruled_out),
               'factoring_pairs': len(true_pairs)},
    'query_from_col_gram_still_computable': from_gram,
    'query_keeps_sat_index': keeps_index,
    'witness_gram_loses_index': witness.get('col_gram -/-> sat_index'),
    'sidecars_for_index_given_col_gram': sidecars,
    'scope_check_3x2': {'battery_size': len(B32), 'outcome': r32['outcome'],
                        'witness': r32.get('witness'), 'answers': r32.get('answers')},
    'vi_bits': {'col_gram~row_gram': vi('col_gram', 'row_gram'), 'col_gram~sat_index': vi('col_gram', 'sat_index'),
                'smith~sat_index': vi('smith', 'sat_index'), 'abs_det~sat_index': vi('abs_det', 'sat_index'),
                'mod2~rank': vi('mod2', 'rank')},
}
json.dump(out, open(sys.argv[2], 'w'), indent=1, default=str)
print(json.dumps(out, indent=1, default=str))
