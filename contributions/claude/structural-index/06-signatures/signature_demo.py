"""Name-free signatures: identify a quantity by the partition it induces on a fixed battery.

Usage: python3 -I signature_demo.py OUT_JSON
The signature ignores the quantity's name, its code and how it encodes its values.
Scoped to the battery: equal signatures mean "not yet told apart", different ones mean "different".

Note added 2026-12-05 (see ../ERRATA.md items 1 and 4). This demo is kept as first run. It shows
grouping only. Merging q, q squared and 7q+3 is the point of the demo and also its limit: a
signature carries no scale, sign or unit, so it cannot identify a quantity, state an amount or
tell a predicate from its negation. Values here are compared through `repr`, which is looser
than equality (equal dicts built in a different order differ). The convergence script now
admits only ints and nested tuples of ints and compares with `==`.
"""
import hashlib, itertools, json, math, sys
from fractions import Fraction

BATTERY = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(-5, 6), repeat=4)]   # fixed order
BATTERY_ID = hashlib.sha256(repr(BATTERY).encode()).hexdigest()[:12]

def signature(f):
    """Canonical form: label each battery element by the order in which its value first appears."""
    seen, labels = {}, []
    for m in BATTERY:
        labels.append(seen.setdefault(repr(f(m)), len(seen)))
    return hashlib.sha256((BATTERY_ID + ':' + ','.join(map(str, labels))).encode()).hexdigest()[:12], len(seen), labels

det = lambda m: m[0][0] * m[1][1] - m[0][1] * m[1][0]
gram = lambda m: (m[0][0] ** 2 + m[1][0] ** 2, m[0][0] * m[0][1] + m[1][0] * m[1][1], m[0][1] ** 2 + m[1][1] ** 2)
content = lambda m: math.gcd(*m[0], *m[1])
rank = lambda m: 0 if content(m) == 0 else (1 if det(m) == 0 else 2)

# Each entry: a name someone might choose, and code someone might write. Several are meant to coincide.
Q = {
 'abs_det':                    lambda m: abs(det(m)),
 'volume_of_parallelogram':    lambda m: math.isqrt(gram(m)[0] * gram(m)[2] - gram(m)[1] ** 2),
 'det_squared_as_text':        lambda m: f"{det(m) ** 2:08d}",
 'covolume_or_zero':           lambda m: Fraction(abs(det(m)), 1) * 7 + 3,
 'product_of_smith_factors':   lambda m: (abs(det(m)) if rank(m) == 2 else content(m)),
 'saturation_index':           lambda m: (abs(det(m)) if rank(m) == 2 else content(m) if rank(m) == 1 else 1),
 'index_in_primitive_closure': lambda m: {0: 1, 1: content(m), 2: abs(det(m))}[rank(m)],
 'col_gram':                   gram,
 'gram_upper_triangle_scaled': lambda m: tuple(3 * x for x in gram(m)),
 'pairwise_dot_products':      lambda m: {'aa': gram(m)[0], 'bb': gram(m)[2], 'ab': gram(m)[1]},
 'squared_column_lengths':     lambda m: (gram(m)[0], gram(m)[2]),
}
S = {k: signature(f) for k, f in Q.items()}
groups = {}
for k, (h, n, _) in S.items():
    groups.setdefault(h, {'classes': n, 'names': []})['names'].append(k)

def witness(a, b):
    """A pair the first quantity merges and the second separates, if any."""
    la, lb = S[a][2], S[b][2]
    first = {}
    for i, (x, y) in enumerate(zip(la, lb)):
        if x in first and lb[first[x]] != y:
            return [BATTERY[first[x]], BATTERY[i]]
        first.setdefault(x, i)
    return None

def refines(a, b):
    return witness(a, b) is None        # b is computable from a on the battery

out = {'battery': 'all 2x2 integer matrices with entries in [-5,5], in a fixed order', 'battery_id': BATTERY_ID,
       'quantities_written': len(Q), 'distinct_signatures': len(groups), 'groups': groups,
       'near_synonyms': {
           'product_of_smith_factors vs saturation_index':
               {'same': S['product_of_smith_factors'][0] == S['saturation_index'][0],
                'separating_pair': witness('product_of_smith_factors', 'saturation_index') or witness('saturation_index', 'product_of_smith_factors')},
           'squared_column_lengths vs col_gram':
               {'same': S['squared_column_lengths'][0] == S['col_gram'][0],
                'col_gram_determines_lengths': refines('col_gram', 'squared_column_lengths'),
                'lengths_determine_col_gram': refines('squared_column_lengths', 'col_gram')}},
       }
# growing the battery can only split groups: restrict the big-battery labels to a sub-battery and compare
sub = [i for i, m in enumerate(BATTERY) if all(abs(x) <= 2 for r in m for x in r)]
def sub_sig(k):
    seen = {}; return tuple(seen.setdefault(S[k][2][i], len(seen)) for i in sub)
small_groups = {}
for k in Q: small_groups.setdefault(sub_sig(k), []).append(k)
out['on_smaller_battery_entries_within_2'] = {'matrices': len(sub), 'distinct_signatures': len(small_groups),
                                              'groups': sorted(small_groups.values(), key=len, reverse=True)}
json.dump(out, open(sys.argv[1], 'w'), indent=1, default=str)
print(json.dumps(out, indent=1, default=str))
