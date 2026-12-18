"""Check the central-threshold obstruction using exact standard-library arithmetic."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path
import json

P = (41, 43, 47, 53)
N = prod(P)
SHELLS = tuple(product(range(5), repeat=4))
ORIGIN = (4, 4, 4, 4)
TARGET = (1, 1, 1, 1)
PROPER = {a for a in product((0, 1), repeat=4) if 0 < sum(a) < 4}


def rho(p, a, b):
    return Q(1) if a <= b else Q(-1, p-1) if a == b+1 else Q(0)


def row(alpha, beta):
    return prod(rho(p, a, b) for p, a, b in zip(P, alpha, beta))


def forced_shells():
    pairs = {(1, 4), (2, 4), (4, 1), (4, 2), (4, 4)}
    positive = {(a, b, c, d) for a in range(1, 5) for b, c in pairs
                for d in range(1, 5)}
    positive |= {(4, b, c, d) for b, c in {(3, 4), (4, 3)}
                 for d in range(1, 5)}
    positive.remove(ORIGIN)
    cross = set()
    for axis in range(3):
        for b in range(1, 4):
            for d in range(1, 5):
                beta = [0, 0, 0, d]
                beta[axis] = b
                cross.add(tuple(beta))
    assert len(positive) == 87 and len(cross) == 36
    return positive | cross


def read_terms(items, allowed):
    result = {}
    for item in items:
        alpha = tuple(item['alpha'])
        assert alpha in allowed and alpha not in result
        result[alpha] = Q(item['value'])
    return result


def verify_certificate(data):
    assert data['schema'] == 'brooklyn-tiling-central-dual-v1'
    assert tuple(data['primes']) == P and data['mass'] == N
    assert tuple(data['target']) == TARGET
    lam = read_terms(data['fourier_multipliers'], set(SHELLS))
    z = read_terms(data['proper_equality_multipliers'], PROPER)
    assert all(v >= 0 for v in lam.values())
    mass, origin = Q(data['mass_multiplier']), Q(data['origin_multiplier'])
    assert N*mass + origin == 0
    forced = forced_shells()
    negative = set()
    for beta in SHELLS:
        slack = (mass + origin*(beta == ORIGIN)
                 + sum(v*row(a, beta) for a, v in z.items())
                 - sum(v*row(a, beta) for a, v in lam.items())
                 - row(TARGET, beta))
        if slack < 0:
            negative.add(beta)
        assert beta in forced or slack >= 0
    assert negative == forced
    return len(lam), len(z)


def congruent_cross_pairs(p, length, modulus):
    # Count equal residues across the two intervals by balanced bucket sizes.
    q, r = divmod(length, modulus)
    total = p**3 // modulus
    return r*(q+1)*(total-q-1) + (modulus-r)*q*(total-q)


def edge_margin(p, length, low_colors, high_colors, beta):
    high = p**3-length
    m = p**(beta-1)
    edges = (congruent_cross_pairs(p, length, m)
             - congruent_cross_pairs(p, length, p*m))
    # Safe maximum degrees, independent of the residue enumeration used
    # during discovery; sharpness is unnecessary for the strict inequality.
    dl = (high+m-1)//m - high//(p*m)
    dh = (length+m-1)//m - length//(p*m)
    margin = Q(edges) - Q(length*dl, low_colors) - Q(high*dh, high_colors)
    assert margin > 0
    return margin


def verify_geometry_arithmetic():
    d1, d2, d3 = 51906, 34443, 40185
    h1, h2, h3, h4 = (p**3 for p in P)
    assert 1 <= d1 < h1-1 and 1 <= d2 < h2-1 and 1 <= d3 < h3-1
    assert 0 < d1 < h3 and 0 < d2 < h1 and 0 < d3 < h2
    sizes = ((h2-d3)*d1*h4, d2*(h3-d1)*h4,
             (h1-d2)*d3*h4, d1*d2*d3+(h1-d2)*(h2-d3)*(h3-d1))
    assert all(size % p == 0 for size, p in zip(sizes, P))
    for p, length in ((47, d1), (41, d2), (43, d3)):
        assert p*p <= length <= p**3-p*p
    # Uniform clique spans for every threshold in the symmetric region.
    assert 43**2 > 41*43 and 47**2 > 41*47
    assert all(53**3 > colors*53**2 for colors in (41, 43, 47))
    # Orient the shorter shared interval as L, so H >= p^3/2.
    upper = Q(4, 41)*(1+Q(1, 41)) + Q(2, 41)
    lower = (1-Q(1, 41))*(1-Q(2, 41))
    assert upper == Q(250, 1681) < Q(1560, 1681) == lower
    margins = [edge_margin(p, length, cl, ch, b)
               for p, length, cl, ch in ((47, d1, 41, 43),
                                          (43, d3, 47, 41),
                                          (41, d2, 43, 47))
               for b in (1, 2, 3)]
    return margins


def verify_feasible_baseline():
    support = {b: prod(p-1 if v == 0 else 1 for p, v in zip(P, b))
               for b in product((0, 4), repeat=4)}
    assert sum(support.values()) == N and support[ORIGIN] == 1
    assert forced_shells().isdisjoint(support)
    for a in SHELLS:
        g = sum(x*row(a, b) for b, x in support.items())
        assert g >= 0
        if a in PROPER or a == TARGET:
            assert g == 0


def main():
    if not __debug__:
        raise RuntimeError('Run without -O: this checker uses assertions.')
    path = Path(__file__).with_name('tiling-central-certificate.json')
    data = json.loads(path.read_text(encoding='utf-8'))
    counts = verify_certificate(data)
    margins = verify_geometry_arithmetic()
    verify_feasible_baseline()
    corruptions = []
    bad = deepcopy(data)
    bad['fourier_multipliers'][0]['value'] = '-1'
    corruptions.append(bad)
    bad = deepcopy(data)
    bad['origin_multiplier'] = str(Q(bad['origin_multiplier'])+1)
    corruptions.append(bad)
    bad = deepcopy(data)
    bad['proper_equality_multipliers'][0]['value'] = '1000000'
    corruptions.append(bad)
    for bad in corruptions:
        try:
            verify_certificate(bad)
        except AssertionError:
            pass
        else:
            raise AssertionError('Corrupted certificate was accepted')
    print('PASS: 625 columns, 502 free-column signs, 123 forced shells, affine zero.')
    print(f'PASS: {counts[0]} nonnegative Fourier and {counts[1]} equality multipliers.')
    print('PASS: admissibility, nine edge margins, symmetric region, feasible baseline, three corruptions.')
    print('Conservative exact central edge margins:', ', '.join(map(str, margins)))


if __name__ == '__main__':
    main()
