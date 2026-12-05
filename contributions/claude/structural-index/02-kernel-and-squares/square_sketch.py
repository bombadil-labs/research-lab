"""Sketch 2: index representation changes by the squares they close.

Usage: python3 -I square_sketch.py ENGINE_DIR OUT_JSON
Part A (lossy observers): is T(f(x)) determined by T(x)? Uses the lab's summary_collision unmodified.
Part B (a lossless transform): which named operation g satisfies g(T(x), T(y)) == T(f(x, y))?
Everything is scoped to the enumerated batteries. Nothing is extrapolated.
"""
import json, sys, itertools, math
sys.path.insert(0, sys.argv[1])
from method_tools import summary_collision, lattice_signature


def sig(m):
    (a, b), (c, d) = m
    det = a * d - b * c
    d1 = math.gcd(a, b, c, d)
    if d1 == 0:
        return 0, (), 1
    if det == 0:
        return 1, (d1,), d1
    return 2, (d1, abs(det) // d1), abs(det)


def det(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def col_gram(m):
    (a, b), (c, d) = m
    return (a * a + c * c, a * b + c * d, b * b + d * d)


def row_gram(m):
    (a, b), (c, d) = m
    return (a * a + b * b, a * c + b * d, c * c + d * d)


OBS = {
    'col_gram': col_gram,
    'row_gram': row_gram,
    'spectrum': lambda m: (col_gram(m)[0] + col_gram(m)[2], det(m) ** 2),
    'charpoly': lambda m: (m[0][0] + m[1][1], det(m)),
    'smith': lambda m: sig(m)[1],
    'sat_index': lambda m: sig(m)[2],
    'abs_det': lambda m: abs(det(m)),
    'content': lambda m: math.gcd(*m[0], *m[1]),
    'rank': lambda m: sig(m)[0],
    'mod2': lambda m: tuple(x % 2 for r in m for x in r),
}


def mul(x, y):
    return tuple(tuple(sum(x[i][k] * y[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def add(x, y):
    return tuple(tuple(x[i][j] + y[i][j] for j in range(2)) for i in range(2))


I2 = ((1, 0), (0, 1)); SHEAR = ((1, 1), (0, 1)); STRETCH = ((2, 0), (0, 1)); GENERIC = ((1, 2), (3, 4))
UNARY = {
    'transpose': lambda m: ((m[0][0], m[1][0]), (m[0][1], m[1][1])),
    'double': lambda m: mul(m, ((2, 0), (0, 2))),
    'square': lambda m: mul(m, m),
    'add_identity': lambda m: add(m, I2),
    'right_shear': lambda m: mul(m, SHEAR),
    'right_stretch': lambda m: mul(m, STRETCH),
    'right_generic': lambda m: mul(m, GENERIC),
    'left_shear': lambda m: mul(SHEAR, m),
    'left_stretch': lambda m: mul(STRETCH, m),
    'left_generic': lambda m: mul(GENERIC, m),
}
BINARY = {'product': mul, 'sum': add}

BIG = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(-5, 6), repeat=4)]
SMALL = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(-2, 3), repeat=4)]

# the fast 2x2 signature must agree with the lab's routine on the whole battery
for m in BIG:
    s = lattice_signature([list(r) for r in m])
    assert (s['rank'], tuple(s['smith_invariants']), s['saturation_index']) == sig(m), m

table, witnesses = {}, {}
for name, T in OBS.items():
    row = {}
    for op, f in UNARY.items():
        r = summary_collision(BIG, T, lambda x: T(f(x)), exhaustive=True)
        if r['outcome'] == 'counterexample':
            row[op] = 'open'; witnesses[f'{name} / {op}'] = {'pair': r['witness'], 'images': r['answers']}
        else:
            row[op] = 'blind' if all(k == v for k, v in r['answer_table'].items()) else 'closed'
    for op, f in BINARY.items():
        pairs = itertools.product(SMALL, repeat=2)
        r = summary_collision(pairs, lambda p: (T(p[0]), T(p[1])), lambda p: T(f(*p)), exhaustive=True)
        row[op] = 'open' if r['outcome'] == 'counterexample' else 'closed'
        if r['outcome'] == 'counterexample':
            witnesses[f'{name} / {op}'] = {'pair': r['witness'], 'images': r['answers']}
    table[name] = row

ops = list(UNARY) + list(BINARY)
signature = {n: tuple(table[n][o] for o in ops) for n in OBS}
same_signature = [[a, b] for a, b in itertools.combinations(OBS, 2) if signature[a] == signature[b]]
lookup = {o: [n for n in OBS if table[n][o] != 'open'] for o in ops}

# Part B: a lossless transform. Positive integers <-> exponent vectors over the primes up to N.
N = 60
PRIMES = [p for p in range(2, N * N + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def expvec(n):
    out = []
    for p in PRIMES:
        e = 0
        while n % p == 0:
            n //= p; e += 1
        out.append(e)
    assert n == 1
    return tuple(out)


INTS = range(1, N + 1)
injective = len({expvec(n) for n in INTS}) == len(INTS)
F = {'multiply': lambda a, b: a * b, 'gcd': math.gcd, 'lcm': math.lcm, 'add': lambda a, b: a + b}
G = {'componentwise_add': lambda u, v: tuple(x + y for x, y in zip(u, v)),
     'componentwise_min': lambda u, v: tuple(min(x, y) for x, y in zip(u, v)),
     'componentwise_max': lambda u, v: tuple(max(x, y) for x, y in zip(u, v))}
squares = {}
for fn, f in F.items():
    hits = [gn for gn, g in G.items()
            if all(g(expvec(a), expvec(b)) == expvec(f(a, b)) for a in INTS for b in INTS)]
    squares[fn] = hits

out = {
    'part_a': {
        'unary_battery': f'{len(BIG)} 2x2 integer matrices, entries in [-5,5]',
        'binary_battery': f'{len(SMALL) ** 2} ordered pairs of 2x2 integer matrices, entries in [-2,2]',
        'legend': {'blind': 'T(f(x)) == T(x)', 'closed': 'T(f(x)) is determined by T(x)',
                   'open': 'not determined; witness recorded'},
        'operations': ops, 'table': table,
        'observers_with_identical_closure_signature': same_signature,
        'lookup_where_is_this_operation_closed': lookup,
        'witness_count': len(witnesses),
        'sample_witnesses': {k: witnesses[k] for k in ('row_gram / right_stretch', 'rank / square', 'sat_index / double')
                             if k in witnesses},
    },
    'part_b': {'battery': f'all ordered pairs of integers in 1..{N}', 'transform': 'prime exponent vector',
               'injective_on_battery': injective, 'squares_found': squares},
}
json.dump(out, open(sys.argv[2], 'w'), indent=1, default=str)
w = max(len(n) for n in OBS)
print(' ' * w, ' '.join(o[:9].rjust(9) for o in ops))
for n in OBS:
    print(n.ljust(w), ' '.join(table[n][o].rjust(9) for o in ops))
print(json.dumps({k: out['part_a'][k] for k in ('observers_with_identical_closure_signature', 'witness_count', 'sample_witnesses')}, default=str))
print(json.dumps(out['part_a']['lookup_where_is_this_operation_closed']))
print(json.dumps(out['part_b']))
