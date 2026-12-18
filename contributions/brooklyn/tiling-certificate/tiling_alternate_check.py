"""Verify the 75-shell obstruction with exact standard-library arithmetic.

No LP solver, discovery script, or enumeration of the tile is needed.
Run without -O. The geometry proof is in ALTERNATE-THRESHOLDS.md.
"""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path
import json

P = (41, 43, 47, 53)
N = prod(P)
SHELLS = list(product(range(5), repeat=4))
ORIGIN = (4, 4, 4, 4)
PROPER = {a for a in product((0, 1), repeat=4) if 0 < sum(a) < 4}
FORCED = {b for b in SHELLS if b[0] == 4 and min(b) > 0 and b != ORIGIN}
FORCED |= {(b, 0, 0, d) for b in (1, 2, 3) for d in (1, 2, 3, 4)}


def transform_entry(alpha, beta):
    value = Q(1)
    for p, a, b in zip(P, alpha, beta):
        if a > b + 1:
            return Q(0)
        if a == b + 1:
            value *= Q(-1, p - 1)
    return value


def verify(data, forced=FORCED):
    assert data['primes'] == list(P) and data['target'] == [1, 1, 1, 1]
    mass, origin = Q(data['mass']), Q(data['origin'])
    assert N * mass + origin == 0
    terms = {}
    for key, allowed in [('fourier', set(SHELLS)), ('proper', PROPER)]:
        terms[key] = [(tuple(t['order']), Q(t['coefficient'])) for t in data[key]]
        assert len({a for a, _ in terms[key]}) == len(terms[key])
        assert all(a in allowed for a, _ in terms[key])
    assert all(v >= 0 for _, v in terms['fourier'])
    slacks = []
    for beta in SHELLS:
        slack = mass + origin * (beta == ORIGIN)
        slack += sum(v * transform_entry(a, beta) for a, v in terms['proper'])
        slack -= sum(v * transform_entry(a, beta) for a, v in terms['fourier'])
        slack -= transform_entry((1, 1, 1, 1), beta)
        assert beta in forced or slack >= 0, (beta, slack)
        slacks.append(slack)
    assert {b for b, s in zip(SHELLS, slacks) if s < 0} == FORCED
    return slacks


def edge_counts(p, low, exponent):
    """Direct residue-class count, independent of the discovery LP."""
    m = p ** (exponent - 1)
    def count(start, stop, r, modulus):
        return (stop - 1 - r) // modulus - (start - 1 - r) // modulus
    edges = degree_low = degree_high = 0
    for r in range(m):
        ls = [count(0, low, r + j*m, p*m) for j in range(p)]
        hs = [count(low, p**3, r + j*m, p*m) for j in range(p)]
        edges += sum(ls)*sum(hs) - sum(a*b for a, b in zip(ls, hs))
        degree_low = max(degree_low, *(sum(hs)-b for a, b in zip(ls, hs) if a))
        degree_high = max(degree_high, *(sum(ls)-a for a, b in zip(ls, hs) if b))
    return edges, degree_low, degree_high


def main():
    data = json.loads(Path(__file__).with_name('tiling-alternate-certificate.json').read_text(encoding='utf-8'))
    slacks = verify(data)
    assert len(FORCED) == 75
    # Source boxes and equal-block sizes at the new explicit thresholds.
    h1, h2, h3, h4 = (p**3 for p in P)
    sizes = [(h2-705)*h4, 2021*(h3-1)*h4,
             (h1-2021)*705*h4, 2021*705+(h1-2021)*(h2-705)*(h3-1)]
    assert all(s > 0 and s % p == 0 for s, p in zip(sizes, P))
    assert sum(s*p**3 for s, p in zip(sizes, P)) == N**3
    assert h3-1 > 43*47**2 and h4 > 43*53**2
    margins = []
    for b in (1, 2, 3):
        c, dl, dh = edge_counts(41, 2021, b)
        margin = Q(c) - Q(2021*dl, 43) - Q(66900*dh, 47)
        assert margin > 0
        margins.append(str(margin))
    # Verify the wider sufficient range by its exact worst-case bounds.
    assert h3-43*47**2 == 8836
    assert h1-4*41**2 == 62197
    assert Q(1, 2) + Q(5, 2*41) < Q(40*39, 41**2)
    rejected = 0
    for kind in range(3):
        bad, forced = deepcopy(data), FORCED.copy()
        if kind == 0:
            bad['fourier'][0]['coefficient'] = '-1'
        elif kind == 1:
            bad['mass'] = str(Q(bad['mass']) + 1)
        else:
            forced.remove((4, 1, 1, 1))
        try:
            verify(bad, forced)
        except AssertionError:
            rejected += 1
    assert rejected == 3
    print(json.dumps({'status': 'PASS', 'columns': len(slacks),
                      'nonnegative_free_columns': len(SHELLS)-len(FORCED),
                      'forced_shells': len(FORCED), 'affine_bound': '0',
                      'edge_margins': margins, 'rejected_corruptions': rejected}))


if __name__ == '__main__':
    main()
