"""Validated R8 Barker rate moments; no spectral-mass claim.

Author: /root/codec_design_review, Codex session 01a21a8d-14b0-72a2-be27-b5ea53bd5d7a.
Uses the coefficient reduction by /root/continuation, exact frame marginal
by /root, and Mellin/analytic quadrature bounds by /root/derivative_audit.
Requires python-flint==0.9.0. All numerical mathematics uses Arb/Acb balls.
"""

import hashlib
import json
import math
from pathlib import Path
import platform
import time

import flint
from flint import arb, acb, ctx

PRECISION = 160
S = 20
PANEL_DENOMINATOR = 4
ORDER = 24
ABSOLUTE_BUDGET = "1e-24"


def monomial_keys():
    keys = [(0, 0, 0, 0)]
    for i in range(4):
        a = [0] * 4
        a[i] = 2
        keys.append(tuple(a))
    for i in range(4):
        for j in range(i, 4):
            a = [0] * 4
            a[i] += 2
            a[j] += 2
            keys.append(tuple(a))
    return keys


def gaussian_moment(alpha):
    """Exact independent standard Gaussian even monomial moment."""
    assert len(alpha) == 4 and all(a >= 0 and a % 2 == 0 for a in alpha)
    return math.prod(math.prod(range(1, a, 2)) for a in alpha)


def tau_values():
    values = []
    for nu in (arb(86) / 1593, arb(2) / 43):
        radical = (nu * nu + 4 * nu).sqrt()
        values.extend(((nu + radical) / 4, (nu - radical) / 4))
    assert all(abs(t) < arb(1) / 6 for t in values)
    return tuple(values)


def frame_probabilities():
    x = arb(-5).exp()
    polynomials = {
        4: {0: 1, 4: 7},
        3: {4: 12, 6: 12, 7: 72},
        2: {4: 2, 6: 2, 7: 12, 8: 54, 9: 60, 10: 222},
        1: {6: 12, 8: 24, 9: 156, 10: 180, 11: 300},
        0: {4: 6, 7: 60, 8: 46, 9: 72, 10: 576, 11: 300, 12: 780},
    }
    z_coeff = {0: 1, 4: 28, 6: 28, 7: 168, 8: 133, 9: 336,
               10: 1260, 11: 840, 12: 1302}
    evaluate = lambda p: sum((v * x ** k for k, v in p.items()), arb(0))
    normalizer = evaluate(z_coeff)
    probs = {d: evaluate(p) / normalizer for d, p in polynomials.items()}
    probs.update({-d: x ** d * probs[d] for d in range(1, 5)})
    assert (sum(probs.values(), arb(0)) - 1).contains(0)
    assert all(p > 0 for p in probs.values())
    return probs


def _all_factors(z, sign=1, taus=None):
    assert sign in (-1, 1)
    taus = tau_values() if taus is None else taus
    denominators = [1 + 2 * z * sign * t for t in taus]
    # Each real part is positive throughout the analytic strip. Factorwise
    # principal roots therefore select the branch positive at real z=1/2.
    assert all(d.real > 0 for d in denominators)
    base = acb(1)
    for d in denominators:
        base /= d.sqrt()
    return base, [1 / d for d in denominators]


def F_alpha(z, alpha, sign=1):
    """E[zeta**alpha exp(-z*sign*t)], for any even multiindex."""
    base, inverse = _all_factors(acb(z), sign)
    result = base * gaussian_moment(alpha)
    for a, v in zip(alpha, inverse):
        result *= v ** (a // 2)
    return result


def quadrature_nodes():
    """Arb nodes/weights for all 160 panels covering [-20,20]."""
    roots = [arb.legendre_p_root(ORDER, k, weight=True) for k in range(ORDER)]
    assert (sum((w for _, w in roots), arb(0)) - 2).contains(0)
    assert (sum((w * x * x for x, w in roots), arb(0)) - arb(2) / 3).contains(0)
    halfwidth = arb(1) / (2 * PANEL_DENOMINATOR)
    for panel in range(2 * S * PANEL_DENOMINATOR):
        midpoint = arb(-S) + arb(2 * panel + 1) / (2 * PANEL_DENOMINATOR)
        for x, w in roots:
            yield midpoint + halfwidth * x, halfwidth * w


def moment_majorant(alpha, b):
    """Diagonal Gaussian bound EP*(1-|b|/3)^(-2-degree/2)."""
    v = 1 / (1 - abs(b) / 3)
    return gaussian_moment(alpha) * v ** (2 + sum(alpha) // 2)


def error_bounds(alpha, probs):
    c, strip, kappa = arb(1) / 2, arb(1) / 4, arb(7) / 10
    mass = lambda b: probs[0] + sum(
        ((probs[d] + probs[-d]) * (-5 * d * b).exp() for d in range(1, 5)), arb(0))
    tail = 3 * kappa * mass(c) * moment_majorant(alpha, c) * (-arb.pi() * S).exp() / arb.pi()
    # Includes the 1/2 Mellin prefactor. The disc radius and panel width
    # both equal 1/4, so (h/strip)^(2*ORDER)=1 exactly.
    modulus = kappa * mass(c - strip) * moment_majorant(alpha, c + strip) / (2 * (arb.pi() * strip).sin())
    gl = 2 * S * modulus / ((2 * ORDER + 1) * math.comb(2 * ORDER, ORDER) ** 2)
    assert tail > 0 and gl > 0 and tail + gl < arb(ABSOLUTE_BUDGET)
    return tail, gl


def _ball_string(value):
    # Explicit radius retained; no midpoint-to-float or unrounded decimal endpoints.
    return value.str(50, radius=True, more=True)


def _compute():
    ctx.prec = PRECISION
    start = time.perf_counter()
    keys = monomial_keys()
    probs = frame_probabilities()
    taus = tau_values()
    kappa = arb(7) / 10
    minus_mass = sum((probs[-d] for d in range(1, 5)), arb(0))
    bounds = {a: error_bounds(a, probs) for a in keys}  # Before quadrature.
    sums = {a: acb(0) for a in keys}
    zero_control = acb(0)
    count = 0
    for s, weight in quadrature_nodes():
        z = acb(arb(1) / 2, s)
        exp_step = (-5 * z).exp()
        plus, minus = acb(probs[0]), acb(0)
        for d in range(1, 5):
            factor = exp_step ** d
            plus += probs[d] * factor
            minus += probs[-d] * factor
        multiplier = kappa * weight / (2 * z.sin_pi())
        fplus, invplus = _all_factors(z, 1, taus)
        fminus, invminus = _all_factors(z, -1, taus)
        for a in keys:
            gp, gm = fplus, fminus
            for degree, ip, im in zip(a, invplus, invminus):
                if degree:
                    gp *= ip ** (degree // 2)
                    gm *= im ** (degree // 2)
            sums[a] += multiplier * gaussian_moment(a) * (plus * gp - minus * gm)
        zero_control += multiplier * (plus - minus)
        count += 1
    assert count == 2 * S * PANEL_DENOMINATOR * ORDER
    moments, records = {}, []
    for a in keys:
        # The true integral is real, by conjugacy. The symmetric finite rule
        # must retain zero in its imaginary ball as an implementation check.
        assert sums[a].imag.contains(0)
        raw = kappa * minus_mass * gaussian_moment(a) + sums[a].real
        tail, gl = bounds[a]
        result = raw + arb(0, (tail + gl).upper())
        assert result.is_finite() and result > 0
        assert result.rad() < arb(ABSOLUTE_BUDGET)
        moments[a] = result
        records.append({"alpha": list(a), "enclosure": _ball_string(result),
                        "evaluation_radius": _ball_string(raw.rad()),
                        "tail_bound": _ball_string(tail), "quadrature_bound": _ball_string(gl)})
    a0 = keys[0]
    ctail, cgl = bounds[a0]  # C=0 obeys the same (conservative) majorant.
    control_raw = kappa * minus_mass + zero_control.real
    control_ball = control_raw + arb(0, (ctail + cgl).upper())
    exact_zero = kappa * sum((probs[d] / (1 + arb(5 * d).exp()) for d in range(-4, 5)), arb(0))
    assert zero_control.imag.contains(0)
    assert control_ball.contains(exact_zero)
    assert all(F_alpha(acb(0), a).real.contains(gaussian_moment(a)) for a in keys)
    receipt = {
        "status": "PASS", "precision_bits": PRECISION, "python_flint": flint.__version__,
        "python": platform.python_version(),
        "parameters": {"beta": "1", "J": "5", "kappa": "7/10", "coordinate_order": ["A+", "A-", "B+", "B-"]},
        "quadrature": {"S": S, "panel_width": "1/4", "order": ORDER, "panels": 2 * S * PANEL_DENOMINATOR,
                       "nodes": count, "analytic_disc_radius": "1/4", "absolute_budget": ABSOLUTE_BUDGET,
                       "bounds_checked_before_integration": True},
        "moments": records,
        "controls": {"frame_normalization": True, "positive_probabilities": True,
                     "tau_norm_less_than_one_sixth": True, "legendre_weight_and_second_moment": True,
                     "imaginary_parts_contain_zero": True, "zero_tilt_gaussian_moments": True,
                     "C_zero_logistic_reflection": {"enclosure": _ball_string(control_ball),
                        "analytic_value": _ball_string(exact_zero), "analytic_ball_contained": True}},
        "elapsed_seconds": time.perf_counter() - start,
        "scope": "15 rate-weighted Gaussian monomials only; no Hermite tail or spectral-mass certificate",
    }
    return moments, receipt


def compute_moments():
    """Return 15 certified Arb moments including kappa; no file writes."""
    return _compute()[0]


if __name__ == "__main__":
    _, receipt = _compute()
    script = Path(__file__).resolve()
    receipt["script_sha256"] = hashlib.sha256(script.read_bytes()).hexdigest()
    receipt["source_sha256"] = {name: hashlib.sha256(script.with_name(name).read_bytes()).hexdigest()
                                for name in ("barker-cubic-coefficients.md", "barker-local-integral-certification.md")}
    output = script.with_name("barker-certified-moments-results.json")
    output.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"status": receipt["status"], "moments": len(receipt["moments"]),
                      "nodes": receipt["quadrature"]["nodes"], "elapsed_seconds": receipt["elapsed_seconds"],
                      "output": str(output)}))
