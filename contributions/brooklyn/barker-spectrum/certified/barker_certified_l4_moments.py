"""Validated r(t)^k Gaussian monomials for the fixed R8 Barker model.

Imports the public certified model by path. Analytic budgets are evaluated
before quadrature; using this implementation is not an independent audit.
Prepared by /root/derivative_audit; analytic bounds by /root/continuation,
    session codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a.
    See barker-local-fourth-moment.md for hypotheses and contributor review.
"""
from __future__ import annotations

from fractions import Fraction
from math import comb, factorial
from pathlib import Path
import hashlib
import time

import flint
from flint import arb, acb, ctx


PUBLIC = Path(__file__).with_name('barker_certified_moments.py')
import barker_certified_moments as engine


def power(value, exponent):
    """Integer multiplication avoids flint 0.9 zero-containing-ball ** issues."""
    result = value * 0 + 1
    for _ in range(exponent):
        result = result * value
    return result


def _convolve(left, right, limit=None):
    size = len(left) + len(right) - 1
    if limit is not None:
        size = min(size, limit + 1)
    zero = left[0] * 0
    out = [zero for _ in range(size)]
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            if i + j < size:
                out[i + j] = out[i + j] + a * b
    return out


def _poly_power(values, exponent, limit=None):
    out = [values[0] * 0 + 1]
    for _ in range(exponent):
        out = _convolve(out, values, limit)
    return out


def partial_fraction_terms(k, probabilities, scales, kappa):
    """Return {(pole_index, logistic_power): coefficient} for r^k, 1<=k<=4.

    Generic over Fraction and Arb: at w=1+A_i exp(t), expand the analytic
    part R_i(w) to degree k-1 and collect every negative power of w.
    """
    if not isinstance(k, int) or not 1 <= k <= 4:
        raise ValueError("The power k must be an integer in 1..4")
    if probabilities.keys() != scales.keys():
        raise ValueError("Probabilities and pole scales must have the same keys")
    zero = kappa * 0
    result = {}
    for i, pi in probabilities.items():
        analytic = [zero for _ in range(k)]
        for j, pj in probabilities.items():
            if i == j:
                continue
            ratio = scales[j] / scales[i]
            gap = 1 - ratio
            for n in range(k):
                analytic[n] += kappa * pj * power(-ratio, n) / power(gap, n + 1)
        analytic_powers = [_poly_power(analytic, e, k - 1) for e in range(k)]
        for ell in range(1, k + 1):
            coefficient = zero
            for m in range(ell, k + 1):
                values = analytic_powers[k - m]
                degree = m - ell
                if degree < len(values):
                    coefficient += comb(k, m) * power(kappa * pi, m) * values[degree]
            result[(i, ell)] = coefficient
    return result


def partial_fraction_control():
    """Exact whole-polynomial identities after clearing all denominators."""
    p = {-1: Fraction(1, 7), 0: Fraction(2, 7), 1: Fraction(4, 7)}
    scales = {-1: Fraction(1, 5), 0: Fraction(1), 1: Fraction(5)}
    kappa = Fraction(7, 10)
    numerator = [Fraction(0)] * len(p)
    for i, pi in p.items():
        term = [Fraction(1)]
        for j, scale in scales.items():
            if i != j:
                term = _convolve(term, [Fraction(1), scale])
        for n, value in enumerate(term):
            numerator[n] += kappa * pi * value
    for k in range(1, 5):
        lhs = _poly_power(numerator, k)
        rhs = [Fraction(0)] * (len(p) * k + 1)
        for (i, ell), coefficient in partial_fraction_terms(k, p, scales, kappa).items():
            term = [Fraction(1)]
            for j, scale in scales.items():
                term = _convolve(term, _poly_power([Fraction(1), scale], k - ell if i == j else k))
            for n, value in enumerate(term):
                rhs[n] += coefficient * value
        lhs += [Fraction(0)] * (len(rhs) - len(lhs))
        if lhs != rhs:
            raise AssertionError(f"Exact partial-fraction identity failed for k={k}")
    return {"exact_numerator_identities": 4, "toy_channels": 3,
            "method": "all polynomial coefficients after clearing denominators"}


def _reflect(terms):
    constant, positive, negative = arb(0), {}, {}
    for (d, j), value in terms.items():
        if d >= 0:
            positive[(d, j)] = positive.get((d, j), arb(0)) + value
        else:
            constant += value
            for ell in range(1, j + 1):
                key = (-d, ell)
                negative[key] = negative.get(key, arb(0)) + value * (-1) ** ell * comb(j, ell)
    return constant, positive, negative


def _majorant(alpha, b):
    variance = 1 / (1 - abs(b) / 3)
    return engine.gaussian_moment(alpha) * power(variance, 2 + sum(alpha) // 2)


def _errors(alpha, reflected, S, panel_denominator, order):
    c, strip, pi = arb(1) / 2, arb(1) / 4, arb.pi()
    tail, modulus = arb(0), arb(0)
    for terms in reflected[1:]:
        for (d, j), value in terms.items():
            mass = value.abs_upper()
            tail_integral = (-pi * S).exp() * sum(
                (comb(j - 1, ell) * factorial(ell) * power(arb(S + j), j - 1 - ell)
                 / power(pi, ell + 1) for ell in range(j)), arb(0))
            tail += (3 * mass * (-5 * d * c).exp() * _majorant(alpha, c)
                     * tail_integral / factorial(j - 1))
            modulus += (mass * (-5 * d * (c - strip)).exp()
                        * _majorant(alpha, c + strip) * power(arb(S + j + 2), j - 1)
                        / (2 * factorial(j - 1) * (pi * strip).sin()))
    gl = (2 * S * modulus * power(1 / (panel_denominator * strip), 2 * order)
          / ((2 * order + 1) * comb(2 * order, order) ** 2))
    if not all(x.is_finite() for x in (tail, gl, modulus)):
        raise ArithmeticError("Nonfinite analytic error budget")
    return tail.abs_upper(), gl.abs_upper()


def _interval(value):
    if not value.is_finite():
        raise ArithmeticError("Cannot persist a nonfinite enclosure")
    return {"ball": value.str(60, more=True),
            "lower_rational": str(value.lower().fmpq()),
            "upper_rational": str(value.upper().fmpq())}


def compute_moments(requests, *, precision=256, S=44, panel_denominator=4,
                    order=52, absolute_budget="1e-45"):
    """Return (moments, receipt); keys are (k, even four-tuple alpha).

    k=0 returns the exact Gaussian moment. Every k>=1 ball includes all
    reflected coefficients, quadrature error, tail error and roundoff.
    Does not write files or assert any assembled residual/m3 bound.
    """
    start = time.perf_counter()
    if any(not isinstance(x, int) for x in (precision, S, panel_denominator, order)):
        raise ValueError("Precision and quadrature parameters must be integers")
    if precision < 160 or S < 1 or panel_denominator < 4 or order < 1:
        raise ValueError("Require precision>=160, S>=1, panel denominator>=4, order>=1")
    keys = sorted(set((k, tuple(alpha)) for k, alpha in requests))
    for k, alpha in keys:
        if (not isinstance(k, int) or not 0 <= k <= 4 or len(alpha) != 4
                or any(not isinstance(a, int) or a < 0 or a % 2 for a in alpha)
                or sum(alpha) > 12):
            raise ValueError(f"Invalid moment request {(k, alpha)}")
    ctx.prec = precision
    budget = arb(absolute_budget)
    if not budget.is_finite() or not budget > 0:
        raise ValueError("Absolute error budget must be finite and positive")
    controls = partial_fraction_control()
    probabilities = engine.frame_probabilities()
    scales = {d: arb(5 * d).exp() for d in probabilities}
    powers = sorted({k for k, _ in keys if k})
    reflected = {k: _reflect(partial_fraction_terms(k, probabilities, scales, arb(7) / 10))
                 for k in powers}
    bounds = {(k, a): _errors(a, reflected[k], S, panel_denominator, order)
              for k, a in keys if k}
    for key, (tail, gl) in bounds.items():
        if not tail + gl < budget:
            raise ArithmeticError(f"Analytic budget exceeded before quadrature: {key}: {tail+gl}")
    alphas = sorted({a for k, a in keys if k})
    needed = {a: [k for k, aa in keys if k and aa == a] for a in alphas}
    maxpowers = [max((a[i] // 2 for a in alphas), default=0) for i in range(4)]
    gaussian = {a: engine.gaussian_moment(a) for _, a in keys}
    sums = {key: acb(0) for key in bounds}
    zero_controls = {k: acb(0) for k in powers}
    roots = [arb.legendre_p_root(order, i, weight=True) for i in range(order)]
    if not (sum((w for _, w in roots), arb(0)) - 2).contains(0):
        raise ArithmeticError("Legendre weights do not enclose their exact sum")
    taus = engine.tau_values()
    halfwidth = arb(1) / (2 * panel_denominator)
    count = 0
    for panel in range(2 * S * panel_denominator if powers else 0):
        midpoint = -arb(S) + arb(2 * panel + 1) / (2 * panel_denominator)
        for node, weight in roots:
            s = midpoint + halfwidth * node
            z = acb(arb(1) / 2, s)
            q = {1: acb(1)}
            for j in range(2, 5):
                q[j] = q[j - 1] * (j - 1 - z) / (j - 1)
            exponentials = {d: (-5 * d * z).exp() for d in range(5)}
            amplitudes = {}
            for k, (_, positive, negative) in reflected.items():
                amplitudes[k] = tuple(sum((coefficient * exponentials[d] * q[j]
                                          for (d, j), coefficient in side.items()), acb(0))
                                      for side in (positive, negative))
            multiplier = halfwidth * weight / (2 * z.sin_pi())
            plus, invplus = engine._all_factors(z, 1, taus)
            minus, invminus = engine._all_factors(z, -1, taus)
            pp = [[power(invplus[i], j) for j in range(maxpowers[i] + 1)] for i in range(4)]
            pm = [[power(invminus[i], j) for j in range(maxpowers[i] + 1)] for i in range(4)]
            for a in alphas:
                fp, fm = plus * gaussian[a], minus * gaussian[a]
                for i, degree in enumerate(a):
                    fp = fp * pp[i][degree // 2]
                    fm = fm * pm[i][degree // 2]
                for k in needed[a]:
                    ap, am = amplitudes[k]
                    sums[(k, a)] += multiplier * (ap * fp + am * fm)
            for k, (ap, am) in amplitudes.items():
                zero_controls[k] += multiplier * (ap + am)
            count += 1
    moments, records = {}, []
    for k, a in keys:
        if k == 0:
            result, raw, tail, gl = arb(gaussian[a]), arb(gaussian[a]), arb(0), arb(0)
        else:
            value = sums[(k, a)]
            if not value.is_finite() or not value.imag.contains(0):
                raise ArithmeticError(f"Failed real-integral control: {(k,a)}")
            raw = reflected[k][0] * gaussian[a] + value.real
            tail, gl = bounds[(k, a)]
            result = raw + arb(0, (tail + gl).upper())
        if not result.is_finite() or not result > 0 or not result.rad() < budget:
            raise ArithmeticError(f"Nonpositive/nonfinite/budget-failing moment: {(k,a)}: {result}")
        moments[(k, a)] = result
        records.append({"k": k, "alpha": list(a), "enclosure": _interval(result),
                        "tail": _interval(tail), "quadrature": _interval(gl),
                        "evaluation_radius": _interval(raw.rad())})
    zero = (0, 0, 0, 0)
    rate_at_zero = arb(7) / 10 * sum((p / (1 + scales[d]) for d, p in probabilities.items()), arb(0))
    for k in powers:
        raw = zero_controls[k]
        tail, gl = _errors(zero, reflected[k], S, panel_denominator, order)
        ball = reflected[k][0] + raw.real + arb(0, (tail + gl).upper())
        if not raw.is_finite() or not raw.imag.contains(0) or not ball.contains(power(rate_at_zero, k)):
            raise ArithmeticError(f"Zero-tilt logistic reflection control failed for k={k}")
    controls["zero_tilt_logistic_reflection_powers"] = powers
    receipt = {"scope": "requested fixed-model r^k Gaussian monomials only",
               "python_flint": flint.__version__, "precision_bits": precision,
               "parameters": {"beta_J": "5", "kappa": "7/10", "coordinate_order": ["A+", "A-", "B+", "B-"]},
               "quadrature": {"S": S, "panel_denominator": panel_denominator, "order": order,
                              "nodes": count, "analytic_disc_radius": "1/4", "absolute_budget": str(absolute_budget),
                              "bounds_checked_before_integration": True},
               "controls": controls, "moments": records,
               "partial_fraction_absolute_mass": {str(k): _interval(sum((abs(v) for side in reflected[k][1:] for v in side.values()), abs(reflected[k][0]))) for k in powers},
               "public_engine_path": PUBLIC.name, "public_engine_sha256": hashlib.sha256(PUBLIC.read_bytes()).hexdigest(),
               "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               "elapsed_seconds": time.perf_counter() - start,
               "limitations": ["No assembled local residual bound", "No m3 or spectral-mass conclusion",
                               "Contributor-side checks are not independent lab assessment"]}
    return moments, receipt


if __name__ == "__main__":
    import json
    requests = [(k, (0, 0, 0, 0)) for k in range(5)]
    values, receipt = compute_moments(requests)
    print(json.dumps({"controls": receipt["controls"], "quadrature": receipt["quadrature"],
                      "moments": receipt["moments"], "seconds": receipt["elapsed_seconds"]}, indent=2))
