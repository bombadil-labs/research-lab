"""Finite weighted approximation probe; see PROTOCOL.md for scope and limits."""
import hashlib
import json
import math
import platform
from pathlib import Path

import numpy as np


SCALES = (256, 512, 1024, 2048, 4096)


def factors(n):
    result = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            result[d] = result.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


def trial_lambda(n):
    return (-1) ** sum(factors(n).values())


def liouville(limit):
    prime = np.ones(limit + 1, dtype=bool)
    prime[:2] = False
    for p in range(2, math.isqrt(limit) + 1):
        if prime[p]:
            prime[p * p::p] = False
    result = np.ones(limit + 1, dtype=np.int8)
    result[0] = 0
    for p in np.flatnonzero(prime):
        power = int(p)
        while power <= limit:
            result[power::power] *= -1
            power *= int(p)
    return result


def chi(u):
    if u <= 0.5:
        return 1.0
    if u >= 1:
        return 0.0
    t = 2 * u - 1
    h = 1 / (1 - t) - 1 / t
    e = math.exp(-abs(h))
    return e / (1 + e) if h >= 0 else 1 / (1 + e)


def coefficients(end, X):
    L = math.log(X)
    z, U, W = math.exp(L ** 0.25), X ** 0.24, X ** 0.01
    assert W < 2 and z < U
    fs = [factors(n) for n in range(1, end + 1)]
    rough = np.array([False] + [all(p > z for p in f) for f in fs])
    mu = np.array([0] + [0 if any(e > 1 for e in f.values())
                           else (-1) ** len(f) for f in fs])
    profile = np.array([0.0] + [1 - chi(math.log(n) / math.log(U))
                                for n in range(1, end + 1)])
    b = mu * rough * profile
    # W<2 proves f=delta_1 for this frozen finite range.
    B = np.zeros(end + 1)
    for d in range(1, end + 1):
        B[d::d] += b[d] * rough[1:end // d + 1]
    # Independent factor/divisor evaluation of the convolution and its special form.
    for n, fact in enumerate(fs, 1):
        divisors = [1]
        for p, e in fact.items():
            divisors = [d * p ** k for d in divisors for k in range(e + 1)]
        direct = sum(b[d] for d in divisors) if rough[n] else 0.0
        simplified = (-1 + sum(chi(math.log(p) / math.log(U)) for p in fact)
                      if rough[n] and n > 1 else 0.0)
        assert abs(B[n] - direct) < 1e-12
        assert abs(B[n] - simplified) < 1e-12
    truncated = np.abs(B) > L ** 6
    B[truncated] = 0
    return b, B, {'z': z, 'U': U, 'W': W,
                  'truncated_count': int(truncated.sum())}


def analyze(M, lam):
    X, end = M * M, math.isqrt(2 * M * M)
    b, B, params = coefficients(end, X)
    rows = np.arange(M + 1, end + 1)
    cols = rows.copy()
    rows = rows[b[rows] != 0]
    cols = cols[B[cols] != 0]
    base = {'M': M, 'X': X, 'end': end, **params,
            'shape': [len(rows), len(cols)]}
    if not len(rows) or not len(cols):
        return {**base, 'empty': True}
    p, q = np.abs(b[rows]), np.abs(B[cols])
    assert np.all(p == 1)  # U<M: first profile is exactly one on our rows.
    product = rows[:, None] * cols[None, :]
    assert product.min() > X and product.max() <= 2 * X
    samples = {(0, 0), (0, len(cols)-1), (len(rows)-1, 0),
               (len(rows)-1, len(cols)-1)}
    samples.update((i % len(rows), (37 * i) % len(cols)) for i in range(64))
    for i, j in samples:
        for shift in (1, 2):
            value = int(product[i, j]) + shift
            assert lam[value] == trial_lambda(value)
    H = lam[product + 2].astype(float)
    weights = p[:, None] * q[None, :]
    roots = np.sqrt(weights)
    mass = float(weights.sum())
    A = roots * H
    u, s, vt = np.linalg.svd(A, full_matrices=False)
    assert abs(float(s @ s) / mass - 1) < 1e-12
    assert np.linalg.norm(A - (u * s) @ vt) < 1e-10 * math.sqrt(mass)
    control = roots * (lam[rows, None] * lam[cols][None, :])
    control_s = np.linalg.svd(control, compute_uv=False)
    assert np.linalg.norm(control_s[1:]) < 1e-12 * control_s[0]
    signed_weight = b[rows, None] * B[cols][None, :] * lam[product + 1]
    approximants = []
    ranks = sorted({min(r, len(s)) for r in (0, 1, 4, 16, 64)})
    for rank in ranks:
        Ar = (u[:, :rank] * s[:rank]) @ vt[:rank, :]
        F = Ar / roots
        E = H - F
        tail = float(s[rank:] @ s[rank:])
        absolute_error = float(np.sum(weights * np.abs(E)))
        cs_bound = math.sqrt(mass * tail)
        assert absolute_error <= cs_bound + 1e-9 * mass
        max_F = float(np.max(np.abs(F)))
        assert absolute_error + 1e-9 * mass >= tail / (1 + max_F)
        cost_bv, cost_inf = 0.0, 0.0
        for j in range(rank):
            left, right = u[:, j] / np.sqrt(p), vt[j, :] / np.sqrt(q)
            left_inf, right_inf = np.max(np.abs(left)), np.max(np.abs(right))
            cost_bv += s[j] * (left_inf + np.abs(np.diff(left)).sum()) * right_inf
            cost_inf += s[j] * left_inf * right_inf
        lower = max(mass - absolute_error, 0) / (s[0] * math.sqrt(mass))
        assert cost_inf + 1e-9 >= lower
        signed_error = float(np.sum(signed_weight * E))
        assert abs(signed_error) <= absolute_error + 1e-9 * mass
        approximants.append({'rank': rank, 'relative_l2_squared': tail / mass,
                             'relative_l1': absolute_error / mass,
                             'l1_over_X': absolute_error / X,
                             'cs_bound_over_X': cs_bound / X,
                             'signed_error_over_X': signed_error / X,
                             'max_abs_F': max_F,
                             'svd_bv_sup_cost': float(cost_bv),
                             'svd_bounded_factor_cost': float(cost_inf)})
    energies = np.cumsum(s * s) / mass
    return {**base, 'empty': False, 'mass': mass, 'mass_over_X': mass / X,
            'stable_rank': mass / float(s[0] ** 2),
            'tensor_cost_lower_at_10pct_l1': 0.9 * math.sqrt(mass) / float(s[0]),
            'energy_ranks': {str(e): int(np.searchsorted(energies, e)) + 1
                             for e in (0.5, 0.9, 0.99)},
            'signed_sum_over_X': float(np.sum(signed_weight * H)) / X,
            'sigma': s.tolist(), 'approximants': approximants,
            'separable_control_tail_relative': float(np.linalg.norm(control_s[1:]) / control_s[0]),
            'H_sha256': hashlib.sha256(H.astype(np.int8).tobytes()).hexdigest(),
            'validation': {'sampled_products': len(samples), 'all_checks_passed': True}}


if __name__ == '__main__':
    limit = 2 * max(SCALES) ** 2 + 2
    lam = liouville(limit)
    assert all(lam[n] == trial_lambda(n) for n in range(1, 2049))
    results = []
    for M in SCALES:
        result = analyze(M, lam)
        results.append(result)
        print(json.dumps({k: result[k] for k in ('M', 'shape', 'mass_over_X',
                                                'stable_rank', 'energy_ranks')}), flush=True)
    output = {'python': platform.python_version(), 'numpy': np.__version__,
              'platform': platform.platform(), 'liouville_limit': limit,
              'protocol_sha256': hashlib.sha256(Path(__file__).with_name('PROTOCOL.md').read_bytes()).hexdigest(),
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'results': results}
    Path(__file__).with_name('results.json').write_text(json.dumps(output, indent=2) + '\n', encoding='utf-8')
