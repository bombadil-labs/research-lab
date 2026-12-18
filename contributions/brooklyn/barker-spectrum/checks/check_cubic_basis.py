"""Exact complex-Gaussian Gram and completeness checks for the cubic basis.

The frequency-group independence remains a written proof. Given those groups,
this enumerates every degree-three monomial and verifies the retained Hermites.
The group-zero cubic is unnormalized here and has norm squared two.
"""
from itertools import combinations_with_replacement
from math import factorial
import json

GROUPS = ((0,), (1,), (2, 3), (4, 5), (6,), (7,), (8, 9, 10, 11))
GROUP_OF = {j: g for g, group in enumerate(GROUPS) for j in group}
TARGET = (1, 0, 0, 0, 0, 0, 0)


def monomial(indices):
    powers = [0]*24
    for i in indices:
        powers[i] += 1
    return tuple(powers)


def charge(powers):
    return tuple(sum(powers[j]-powers[j+12] for j in group) for group in GROUPS)


def inner(left, right):
    value = 0
    for a, ca in left.items():
        for b, cb in right.items():
            z = tuple(a[j+12]+b[j] for j in range(12))
            zb = tuple(a[j]+b[j+12] for j in range(12))
            if z == zb:
                weight = 1
                for power in z:
                    weight *= factorial(power)
                value += ca*cb*weight
    return value


def number_operator(poly):
    result = {}
    for powers, coefficient in poly.items():
        result[powers] = result.get(powers, 0)+sum(powers)*coefficient
        for j in range(12):
            if powers[j] and powers[j+12]:
                lower = list(powers)
                lower[j] -= 1
                lower[j+12] -= 1
                lower = tuple(lower)
                result[lower] = result.get(lower, 0)-2*powers[j]*powers[j+12]*coefficient
    return {p: c for p, c in result.items() if c}


linear = monomial((0,))
basis = [{linear: 1}]
tops = set()
for group in GROUPS:
    for j in group:
        for k in group:
            top = monomial((0, j, k+12))
            tops.add(top)
            poly = {top: 1}
            if j == k:
                poly[linear] = -2 if j == 0 else -1
            basis.append(poly)

all_resonant = {monomial(indices) for indices in combinations_with_replacement(range(24), 3)
                if charge(monomial(indices)) == TARGET}
assert tops == all_resonant and len(tops) == 28 and len(basis) == 29
for i, poly in enumerate(basis):
    degree = 1 if i == 0 else 3
    assert all(charge(p) == TARGET for p in poly)
    assert number_operator(poly) == {p: degree*c for p, c in poly.items()}
    for j, other in enumerate(basis):
        assert inner(poly, other) == ((2 if i == 1 else 1) if i == j else 0)

print(json.dumps({'frequency_group_multiplicities': list(map(len, GROUPS)),
                  'cubic_resonant_monomials': 28, 'basis_through_degree_three': 29,
                  'exact_gram_entries_checked': 29**2,
                  'group_zero_cubic_norm_squared_before_normalization': 2,
                  'homogeneous_chaos_and_charge_checks': 'passed',
                  'scope': 'Exact finite basis checks only; no coefficient integrals, moment intervals or spectral-mass certificate.'}, indent=2))
