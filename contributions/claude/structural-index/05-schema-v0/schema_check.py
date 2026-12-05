"""Schema v0: can the fields be computed and queried, and how much of the lab catalog fills them?

Usage: python3 -I schema_check.py CARDS_JSON LAB_METHODS_JSON OUT_JSON
Reads data only. Everything is scoped to the 13 hand-encoded cards and the pinned lab catalog.

Corrected 2026-12-05 (see ../ERRATA.md items 2, 3 and 7). The original output is kept as
v0_results.json; this version writes what is committed as v0_results.r1.json.
- Use-record costs are counted by non-null metric values, not by non-empty phase objects.
- Date-filtered lookups are removed. A card's date is not the date of its `satisfies` links,
  so "as of" queries leaked later applications. Historical lookup is withdrawn, not repaired.
- Lookups match declarations only. They ignore types, guards and shared witnesses, so every
  result is a candidate, not an applicable card.
"""
import json, sys, itertools, math, collections
from fractions import Fraction

cards_path, lab_path, out_path = sys.argv[1:4]
D = json.load(open(cards_path))
C = {c['id']: c for c in D['cards']}
out = {}

# ---------- 1. identity card: check the equation and MEASURE its quantities ----------
def bits3(n): return ((n >> 2) & 1, (n >> 1) & 1, n & 1)
def phi(p, q):
    s = sum(p[k] * q[k2] for k in range(3) for k2 in range(k, 3))
    return (s + q[0] * p[1] * p[2] + p[0] * q[1] * p[2] + p[0] * p[1] * q[2]) % 2
sig = {(a, b): (-1 if phi(bits3(a), bits3(b)) else 1) for a in range(8) for b in range(8)}
par = lambda x, y, u, v: 1 if (x ^ y ^ u ^ v) == 0 else 0
F = {
 'crossing': lambda x, y, u, v: int(x == v and y == u),
 'row term R': lambda x, y, u, v: par(x, y, u, v) * sig[(x, y)] * sig[(v, u)],
 'column term C': lambda x, y, u, v: par(x, y, u, v) * sig[(x, u)] * sig[(v, y)],
}
viol = sum(1 for x, y, u, v in itertools.product(range(8), repeat=4)
           if 2 * F['crossing'](x, y, u, v) != F['row term R'](x, y, u, v) + F['column term C'](x, y, u, v))

def rank(M):
    M = [[Fraction(a) for a in r] for r in M]; r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(r + 1, len(M)):
            if M[i][c]:
                f = M[i][c] / M[r][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r
P = list(itertools.product(range(8), repeat=2))
meas = {}
for name, f in F.items():
    row = rank([[f(x, y, u, v) for (u, v) in P] for (x, y) in P])
    col = rank([[f(x, y, u, v) for (y, v) in P] for (x, u) in P])
    meas[name] = {'rank_row': row, 'rank_col': col, 'bits_row': math.log2(row), 'bits_col': math.log2(col),
                  'bits_total': math.log2(row) + math.log2(col)}
out['identity_check'] = {'settings': 8 ** 4, 'violations': viol, 'measured': meas,
                         'spec_met': all(meas[t]['bits_total'] < meas['crossing']['bits_total'] for t in ('row term R', 'column term C'))}

# ---------- 2. ledgers reproduce the papers' arithmetic ----------
K, e, es = Fraction(64), Fraction(1), [1.0]
for l in range(1, 41):
    e = (Fraction(11, 12) + 2 / K) * e + 5 / K
    es.append(float(e)); K = 9 * K ** 16 if K < 10 ** 60 else K * 10 ** 60   # beyond this 1/K is negligible
out['ledger_eth'] = {'e1': round(es[1], 4), 'claimed_e1': 1.03, 'e2': round(es[2], 4), 'e10': round(es[10], 4), 'e40': round(es[40], 5),
                     'bound_holds_levels_0_to_40': all(es[l] <= 1.12 * (11 / 12) ** l + 1e-12 for l in range(41)),
                     'first_level_below_0.1': next(l for l, v in enumerate(es) if v < 0.1)}
# gain m, cost c m^2 within budget x  ->  largest m, and the rate after dividing by m
def best_m(x, c=1.0): return math.isqrt(int(x / c))
out['ledger_rh'] = {str(x): {'m': best_m(x), 'm_over_sqrt_x': round(best_m(x) / math.sqrt(x), 4)} for x in (10 ** 4, 10 ** 8, 10 ** 12)}
out['ledger_regev_rounds_to_shrink_by_1e6'] = math.ceil(math.log(1e6) / math.log(math.sqrt(2)))

# ---------- 3. lookups the fields make possible ----------
def sat(c, spec, bind=None):
    for s in c.get('satisfies', []):
        if s['spec'] == spec and (bind is None or s.get('bind') == bind): return True
    return False
def producers(spec, bind=None):
    return sorted(c['id'] for c in C.values() if sat(c, spec, bind))
def consumers(spec):
    return sorted((c['id'], s['slot']) for c in C.values() for s in c.get('consumes', []) if s.get('spec') == spec)
def shifters(q):
    return sorted(c['id'] for c in C.values() for e_ in c.get('effects', []) if e_['quantity'] == q and e_['effect'] == 'shifts' and e_.get('amount', 0) > 0)
dic = C['ff-nf-dictionary']['maps']['quantities']
look = {
 'who consumes a bdd-decoder': consumers('bdd-decoder'),
 'who produces a bdd-decoder': producers('bdd-decoder'),
 'what raises ord by one': shifters('ord'),
 'ord carried through the dictionary': dic['ord'],
 'what raises the carried quantity by one': shifters(dic['ord']),
 'realizations of crossing-resolution': [(i, C[i]['status']) for i in producers('crossing-resolution')],
 'who consumes a crossing-resolution': consumers('crossing-resolution'),
}
# transport a schema through a dictionary and list the slots nothing fills, at a given date
def holes(schema_id, dictionary_id):
    m = C[dictionary_id]['maps']['quantities']; res = []
    for s in C[schema_id].get('consumes', []):
        if 'spec' not in s: continue
        bind = {k: m.get(v, v) for k, v in s.get('bind', {}).items()}
        res.append({'slot': s['slot'], 'spec': s['spec'], 'bound_to': bind, 'producers': producers(s['spec'], bind)})
    return res
look['stepanov carried to number fields'] = holes('stepanov-schema', 'ff-nf-dictionary')
# barriers: which cards use a model the negative result does not cover
neg = C['akk22-one-tree-bound']['scope']['model']
look['outside the one-tree model'] = sorted(c['id'] for c in C.values() if c.get('scope', {}).get('model_used') and not set(c['scope']['model_used']) & set(neg))
look['cards with alternative outputs'] = sorted(c['id'] for c in C.values() if 'produces_one_of' in c)
out['candidate_lookups'] = {'note': 'Declaration matches only; types, guards and shared witnesses are ignored. Candidates, not applicable cards.', **look}

# ---------- 4. how much of the lab's current catalog fills these fields ----------
lab = json.load(open(lab_path)); M = lab['methods']
keyuse = collections.Counter(g['key'] for e_ in M for g in {x['key']: x for x in e_['method']['preconditions']}.values())
by_id = collections.defaultdict(set)
for e_ in M:
    for g in e_['method']['preconditions']: by_id[g['key']].add(e_['method']['id'])
def metric_leaves(o):
    if isinstance(o, dict):
        for v in o.values():
            yield from metric_leaves(v)
    else:
        yield o
def any_cost(u):
    """True when at least one recorded metric is not null. Zero is a valid recorded value."""
    return any(x is not None for x in metric_leaves(u['use'].get('costs') or {}))
def has_seconds(u):
    return any(isinstance(p, dict) and p.get('seconds') is not None for p in (u['use'].get('costs') or {}).values())
cov = {
 'revisions': len(M),
 'scope.guards (boolean keys)': sum(1 for e_ in M if e_['method']['preconditions']),
 'effects from transports (keeps / forgets / defines on fact keys)': sum(1 for e_ in M if e_['method'].get('transports')),
 'effects from mappings (prose preserves / loses)': sum(1 for e_ in M if e_['method'].get('mappings')),
 'typed slots': 0,
 'slots as prose only': sum(1 for e_ in M if e_['method'].get('inputs')),
 'specs satisfied': 0,
 'ledger on the card': 0,
 'scope.model for negative results': 0,
 'named quantities shared by two or more methods': sum(1 for k, v in by_id.items() if len(v) > 1),
 'guard keys in all': len(by_id),
 'use records': len(lab['uses']),
 'use records with any non-null cost metric': sum(1 for u in lab['uses'] if any_cost(u)),
 'use records with a recorded seconds value': sum(1 for u in lab['uses'] if has_seconds(u)),
 'use records whose cost metrics are all null': sum(1 for u in lab['uses'] if not any_cost(u)),
 'kind -> form': dict(collections.Counter(e_['method']['kind'] for e_ in M)),
}
out['lab_migration'] = cov
json.dump(out, open(out_path, 'w'), indent=1)
print(json.dumps(out, indent=1))
