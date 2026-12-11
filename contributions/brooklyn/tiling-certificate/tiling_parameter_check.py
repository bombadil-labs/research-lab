"""Verify the universal three-prime dual with integer polynomials only.

Run without -O. No solver, numerical receipt, or third-party package is used.
The geometric implication and F>0 domain are proved in PARAMETER-FAMILY.md.
"""
from copy import deepcopy
from itertools import product
from math import comb, prod
from pathlib import Path
import hashlib
import json


def add(a, b, scale=1):
    out = dict(a)
    for e, c in b.items():
        out[e] = out.get(e, 0) + scale*c
    return {e: c for e, c in out.items() if c}


def mul(a, b):
    out = {}
    for e, c in a.items():
        for f, d in b.items():
            g = tuple(x+y for x, y in zip(e, f))
            out[g] = out.get(g, 0) + c*d
    return {e: c for e, c in out.items() if c}


ONE = {(0, 0, 0): 1}
P = [{tuple(int(i == j) for i in range(3)): 1} for j in range(3)]
PM = [add(p, ONE, -1) for p in P]


def multiply(*items):
    result = ONE
    for item in items:
        result = mul(result, item)
    return result


PHI = multiply(*PM)
N = multiply(*P)


def read_poly(terms):
    result = {}
    for exponents, coefficient in terms:
        assert len(exponents) == 3 and all(type(e) is int and e >= 0 for e in exponents)
        assert type(coefficient) is int and coefficient != 0
        e = tuple(exponents)
        assert e not in result
        result[e] = coefficient
    return result


def shift3(poly):
    result = {}
    for e, c in poly.items():
        for f in product(*(range(n+1) for n in e)):
            coefficient = c*prod(comb(n, k)*3**(n-k) for n, k in zip(e, f))
            result[f] = result.get(f, 0) + coefficient
    return {e: c for e, c in result.items() if c}


def positive(poly):
    assert all(c >= 0 for c in shift3(poly).values())


def scaled_row(alpha, beta):
    # PHI * R(alpha,beta), canceling each local denominator independently.
    return multiply(*(PM[i] if a <= b else {(0, 0, 0): -1} if a == b+1 else {}
                      for i, (a, b) in enumerate(zip(alpha, beta))))


SHELLS = set(product(range(5), repeat=3))
ORIGIN = (4, 4, 4)
HOLES = {(a, b, 3) for a in (1, 2, 3) for b in (1, 2, 3, 4)}
FORCED = {b for b in SHELLS if min(b) >= 1 and b != ORIGIN and b not in HOLES}
FORCED |= {(0, 0, b) for b in (1, 2, 3)} | {(b, 0, 0) for b in (1, 2, 3)}
FORCED |= {(0, b, 0) for b in (1, 2)}
FREE = SHELLS-FORCED
PROPER = {a for a in product((0, 1), repeat=3) if 0 < sum(a) < 3}


def verify(cert):
    assert cert['variables'] == ['p', 'q', 'r']
    assert len(FORCED) == 59 and len(FREE) == 66
    p, q, r = P
    denominator = multiply(p, p, r, r, PM[0], PM[0], PM[0], PM[1], PM[1], PM[2], PM[2])
    assert read_poly(cert['common_denominator']) == denominator
    # F=p^2(p-1)(q-1)[q(2r-1)-r^2]+q^2(r-1).
    bracket = add(mul(q, add(add(r, r), ONE, -1)), mul(r, r), -1)
    F = add(multiply(p, p, PM[0], PM[1], bracket), multiply(q, q, PM[2]))
    assert read_poly(cert['obstruction_polynomial']) == F
    lambdas, equalities = {}, {}
    for item in cert['coefficients']:
        kind = item['kind']
        label = tuple(item['label']) if isinstance(item['label'], list) else item['label']
        value = read_poly(item['terms'])
        if kind == 'lambda':
            assert label in SHELLS and label not in lambdas
            positive(value)
            lambdas[label] = value
        else:
            assert kind == 'z' and (label in ('mass', 'origin') or label in PROPER)
            assert label not in equalities
            equalities[label] = value
    assert len(lambdas) == 8 and len(equalities) == 5
    assert not add(mul(equalities['mass'], N), equalities['origin'])
    slacks = {tuple(item['shell']): read_poly(item['terms']) for item in cert['free_slacks']}
    assert len(cert['free_slacks']) == len(slacks) == 66 and set(slacks) == FREE
    exceptional = {(0, b, d) for b in (1, 2, 3, 4) for d in (1, 2, 3)}
    assert {tuple(b) for b in cert['exceptional_slack_shells']} == exceptional
    for beta, slack in slacks.items():
        identity = mul(equalities['mass'], PHI)
        if beta == ORIGIN:
            identity = add(identity, mul(equalities['origin'], PHI))
        for a, value in equalities.items():
            if isinstance(a, tuple):
                identity = add(identity, mul(value, scaled_row(a, beta)))
        for a, value in lambdas.items():
            identity = add(identity, mul(value, scaled_row(a, beta)), -1)
        identity = add(identity, mul(denominator, scaled_row((1, 1, 1), beta)), -1)
        assert identity == mul(slack, PHI), ('column', beta)
        if beta in exceptional:
            quotient = multiply(p, r, r if beta[2] == 3 else PM[2])
            assert slack == mul(F, quotient)
            positive(quotient)
        else:
            positive(slack)
    assert sum(not s for s in slacks.values()) == 29
    return {'symbolic_columns': 66, 'nonnegative_fourier_multipliers': 8,
            'zero_slacks': 29, 'shift_positive_slacks': 25, 'F_positive_slacks': 12,
            'affine_constant': 0}


def main():
    path = Path(__file__).with_name('tiling-parameter-certificate.json')
    cert = json.loads(path.read_text(encoding='utf-8'))
    result = verify(cert)
    # A corrupted coefficient, omitted column, or false F must be rejected.
    for case in range(3):
        bad = deepcopy(cert)
        if case == 0:
            bad['coefficients'][0]['terms'][0][1] += 1
        elif case == 1:
            bad['free_slacks'].pop()
        else:
            bad['obstruction_polynomial'][0][1] += 1
        try:
            verify(bad)
        except AssertionError:
            continue
        raise AssertionError('Corrupted certificate accepted')
    result['corruption_rejections'] = 3
    result['certificate_sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
    result['checker_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
