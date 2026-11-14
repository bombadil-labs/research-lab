#!/usr/bin/env python3
"""Finite latent-tag control for the C-lane normalized two-source score bridge.
This is not a selected SU(2) history or a gauge-invariant geometry test.
Only the exact algebraic identities are exercised.
"""
from math import cos, exp, sin
from json import dumps

# Three latent fine configurations; one site choice shared across all output rows.
# Conditional tag probabilities depend on U. A prohibited tag has probability zero.
prior = (0.20, 0.35, 0.45)
tags = ((1.0, 0.0), (0.25, 0.75), (0.6, 0.4))
f1 = (0.35, -0.30, 0.65)
f2 = (-0.45, 0.55, 0.15)
# Conditional fine-future connected covariance, independent of current V.
c_future = (0.02, -0.06, 0.04)

# Quaternion unit vectors; all four-vector dot products below are SU(2) real traces.
I = (1.0, 0.0, 0.0, 0.0)
X = (0.0, 1.0, 0.0, 0.0)
Y = (0.0, 0.0, 1.0, 0.0)
P = (0.6, 0.8, 0.0, 0.0)
M = (0.6, -0.8, 0.0, 0.0)
R = (0.6, 0.0, 0.8, 0.0)
Q = (I, X, Y, P, M, R)
# Rows depend jointly on U and the *same* tag, never independent tag draws.
q = (
    ((I, X, R), (X, Y, M)),
    ((P, Y, I), (R, P, X)),
    ((M, R, P), (Y, M, R)),
)

def dot(x, y):
    return sum(a * b for a, b in zip(x, y))

def mean(rows, key):
    return sum(w * row[key] for w, row in rows)

def cov(rows, x, y):
    return sum(w * row[x] * row[y] for w, row in rows) - mean(rows, x) * mean(rows, y)

def posterior(theta, kappa):
    V = ((cos(theta), sin(theta), 0.0, 0.0), I, P)
    unnorm = []
    for u in range(3):
        for t in range(2):
            w = prior[u] * tags[u][t]
            if w == 0:
                continue
            weight = w * exp(kappa * sum(dot(V[b], q[u][t][b]) for b in range(3)))
            unnorm.append((weight, {
                'f': f1[u], 'g': f2[u],
                'fg': f1[u] * f2[u] + c_future[u],
                'h': c_future[u],
                's': kappa * q[u][t][0][1],  # d/dtheta log k(V_0|Q_0) at theta=0
            }))
    z = sum(weight for weight, _ in unnorm)
    assert z > 0
    rows = [(weight / z, vals) for weight, vals in unnorm]
    assert abs(sum(w for w, _ in rows) - 1) < 1e-14
    return rows

def connected(rows):
    return mean(rows, 'fg') - mean(rows, 'f') * mean(rows, 'g')

def cumulant3(rows):
    mf, mg, ms = (mean(rows, name) for name in ('f', 'g', 's'))
    return sum(w * (r['f'] - mf) * (r['g'] - mg) * (r['s'] - ms) for w, r in rows)

def check(kappa):
    rows = posterior(0, kappa)
    bridge = cov(rows, 'h', 's') + cumulant3(rows)
    direct = (cov(rows, 'fg', 's') - mean(rows, 'g') * cov(rows, 'f', 's')
              - mean(rows, 'f') * cov(rows, 'g', 's'))
    assert abs(bridge - direct) < 2e-15

    # Exact source convention: r_s,j=L^D E[r_s,j+1], a_f=a_c/L.
    a_c, L, di, dk = 1/9, 3, 1, 2
    a_f = a_c / L
    unscaled_r_i = L**di * mean(rows, 'f') * a_f**di
    unscaled_r_k = L**dk * mean(rows, 'g') * a_f**dk
    unscaled_r_pair = L**(di+dk) * mean(rows, 'fg') * a_f**(di+dk)
    connected_corrected = (unscaled_r_pair - unscaled_r_i * unscaled_r_k) / a_c**(di+dk)
    assert abs(connected_corrected - connected(rows)) < 2e-14

    # Central difference of *normalized* posterior covariance.
    eps = 0.0001
    fd = (connected(posterior(eps, kappa)) - connected(posterior(-eps, kappa))) / (2*eps)
    assert abs(fd - bridge) < 3e-8
    return {
        'kappa': kappa,
        'normalized_posterior_states': len(rows),
        'future_covariance_mean': mean(rows, 'h'),
        'coarse_connected': connected(rows),
        'corrected_Signals_connected': connected_corrected,
        'score_cov_future': cov(rows, 'h', 's'),
        'score_third_cumulant': cumulant3(rows),
        'analytic_derivative': bridge,
        'direct_derivative': direct,
        'finite_difference': fd,
        'absolute_fd_error': abs(fd-bridge),
        'max_abs_score': max(abs(r['s']) for _,r in rows),
    }

if __name__ == '__main__':
    print(dumps({
        'test': 'selected-kernel algebra surrogate with shared conditional tags',
        'actual_selected_YM_or_Lean_verification': False,
        'results': [check(0.7), check(2.0)],
        'verdict': 'PASS (algebraic finite-table control only)',
    }, indent=2))
