"""Certified cells for a proposed nearest-grid Gaussian score, not a likelihood.

All arithmetic is rational. Duplicated events with different positive sigmas
encode mixtures; this is not an inferred accent model or wrapped-Gaussian sum.
"""
from fractions import Fraction
from typing import NamedTuple

from metric_refitting import _rational


class PhaseCell(NamedTuple):
    left: Fraction
    right: Fraction
    score_lower: Fraction
    score_upper: Fraction
    status: str


def _integer(value, name, minimum):
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer")
    if value < minimum:
        raise ValueError(f"{name} must be at least {minimum}")
    return value


def _exp_bounds(x, bits):
    if x == 0:
        return Fraction(1), Fraction(1)
    if x >= bits:
        # e>2 gives an inexpensive certified enclosure for arbitrarily large x.
        return Fraction(0), Fraction(1, 1 << bits)
    halvings = 0
    while x > Fraction(1, 2):
        x /= 2
        halvings += 1
    tolerance = Fraction(1, 1 << (bits + halvings))
    lower, upper = Fraction(0), Fraction(1)
    term, partial, n = Fraction(1), Fraction(1), 0
    while upper - lower > tolerance:
        n += 1
        term *= x / n
        partial += -term if n % 2 else term
        if n % 2:
            lower = partial
        else:
            upper = partial
    for _ in range(halvings):
        lower *= lower
        upper *= upper
    return lower, upper


def exp_negative_bounds(x, *, precision_bits):
    """Enclose exp(-x) with Fractions of width <=2**(-precision_bits).

    x must be a nonnegative int/Fraction. Precision is a positive integer.
    Taylor bracketing is performed only at x<=1/2; each subsequent squaring
    enlarges the bracket width by at most two. No floating-point exp is used.
    """
    x = _rational(x)
    bits = _integer(precision_bits, "precision_bits", 1)
    if x < 0:
        raise ValueError("x must be nonnegative")
    return _exp_bounds(x, bits)


def _inputs(times, weights, sigmas, threshold, max_depth, precision_bits):
    times = tuple(_rational(t) for t in times)
    weights = tuple(_rational(w) for w in weights)
    sigmas = tuple(_rational(s) for s in sigmas)
    threshold = _rational(threshold)
    depth = _integer(max_depth, "max_depth", 0)
    bits = _integer(precision_bits, "precision_bits", 1)
    if not times or not (len(times) == len(weights) == len(sigmas)):
        raise ValueError("times, weights and sigmas need the same nonzero length")
    if any(w < 0 for w in weights) or sum(weights) != 1:
        raise ValueError("weights must be nonnegative and sum exactly to one")
    if any(s <= 0 for s in sigmas):
        raise ValueError("sigmas must be positive, including zero-weight events")
    return times, weights, sigmas, threshold, depth, bits


def _distance_extrema(left, right, time, period):
    # Both the cusp (time) and antipodal cusp can be extrema of a closed cell.
    time %= period
    antipode = (time + period / 2) % period
    def distance(point):
        delta = abs(point - time)
        return min(delta, period - delta)
    dleft, dright = distance(left), distance(right)
    minimum = Fraction(0) if left <= time <= right else min(dleft, dright)
    maximum = period / 2 if left <= antipode <= right else max(dleft, dright)
    return minimum, maximum


def _cells(times, weights, sigmas, period, threshold, max_depth, bits):
    leaves = []
    pending = [(Fraction(0), period, 0)]
    while pending:
        left, right, depth = pending.pop()
        lower, upper = Fraction(0), Fraction(0)
        for time, weight, sigma in zip(times, weights, sigmas):
            if not weight:
                continue
            dmin, dmax = _distance_extrema(left, right, time, period)
            lower += weight * _exp_bounds(dmax*dmax / (2*sigma*sigma), bits)[0]
            upper += weight * _exp_bounds(dmin*dmin / (2*sigma*sigma), bits)[1]
        if lower >= threshold:
            status = "accepted"
        elif upper < threshold:
            status = "rejected"
        elif depth == max_depth:
            status = "unresolved"
        else:
            midpoint = (left + right) / 2
            pending.append((midpoint, right, depth + 1))
            pending.append((left, midpoint, depth + 1))
            continue
        leaves.append(PhaseCell(left, right, lower, upper, status))
    return leaves


def gaussian_phase_cells(times, weights, sigmas, period, threshold, *,
                         max_depth, precision_bits):
    """Return a complete ordered closed-cell cover of [0, period].

    Score(phi)=sum_i w_i exp(-d_period(phi,time_i)**2/(2*sigma_i**2)).
    All numeric data must be int/Fraction; normalized weights are nonnegative.
    Bounds enclose the score throughout EACH closed cell, including its ends.
    Accepted means lower>=threshold; rejected means upper<threshold. All other
    leaves are unresolved, of width period/2**max_depth. Adjacent leaves share
    endpoints; 0 and period represent the same phase. The feasible set contains
    all accepted cells and is contained in accepted plus unresolved cells.
    Equality need not resolve. At most 2**max_depth leaves are returned; this
    is a finite depth budget, not a runtime or rational-bit-complexity promise.
    """
    times, weights, sigmas, threshold, depth, bits = _inputs(
        times, weights, sigmas, threshold, max_depth, precision_bits)
    period = _rational(period)
    if period <= 0:
        raise ValueError("period must be positive")
    return _cells(times, weights, sigmas, period, threshold, depth, bits)


def gaussian_subdivision_atlas(times, weights, sigmas, meter, minimum_spacing,
                               threshold, *, max_depth, precision_bits):
    """Yield (S, period, cells) for EVERY 1<=S<=floor(meter/minimum_spacing).

    No phase or subdivision is selected as preferable. All inputs are validated
    when iteration starts, even for an empty atlas; sigmas remain in time units.
    """
    times, weights, sigmas, threshold, depth, bits = _inputs(
        times, weights, sigmas, threshold, max_depth, precision_bits)
    meter, minimum_spacing = _rational(meter), _rational(minimum_spacing)
    if meter <= 0 or minimum_spacing <= 0:
        raise ValueError("meter and minimum_spacing must be positive")
    for subdivisions in range(1, meter // minimum_spacing + 1):
        period = meter / subdivisions
        yield subdivisions, period, _cells(
            times, weights, sigmas, period, threshold, depth, bits)
