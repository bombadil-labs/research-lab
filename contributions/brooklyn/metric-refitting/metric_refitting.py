"""All compatible phases of rational, regular timing grids; standard library only."""
from collections import defaultdict
from fractions import Fraction


def _rational(value):
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise TypeError("use int or Fraction inputs, not floating-point values")
    return Fraction(value)


def _inputs(times, weights, tolerance, threshold):
    times = tuple(_rational(t) for t in times)
    weights = tuple(_rational(w) for w in weights)
    tolerance, threshold = _rational(tolerance), _rational(threshold)
    if not times or len(times) != len(weights):
        raise ValueError("times and weights must have the same nonzero length")
    if any(w < 0 for w in weights) or sum(weights) != 1:
        raise ValueError("weights must be nonnegative and sum exactly to one")
    if tolerance < 0:
        raise ValueError("tolerance must be nonnegative")
    return times, weights, tolerance, threshold


def _sweep(times, weights, period, tolerance, threshold):
    if threshold > 1:
        return []
    if threshold <= 0 or 2*tolerance >= period:
        return [(Fraction(0), period)]

    events = defaultdict(lambda: [Fraction(0), Fraction(0)])
    events[Fraction(0)]
    events[period]

    def interval(start, end, weight):
        events[start][0] += weight
        events[end][1] += weight

    for time, weight in zip(times, weights):
        if not weight:
            continue
        start, end = (time-tolerance) % period, (time+tolerance) % period
        if start <= end:
            interval(start, end, weight)
            if start == 0:
                # The other representative of the circle's seam must agree.
                interval(period, period, weight)
        else:
            interval(start, period, weight)
            interval(Fraction(0), end, weight)

    accepted = []

    def accept(start, end):
        if accepted and start <= accepted[-1][1]:
            accepted[-1] = (accepted[-1][0], max(end, accepted[-1][1]))
        else:
            accepted.append((start, end))

    active = Fraction(0)
    endpoints = sorted(events)
    for i, point in enumerate(endpoints):
        starts, ends = events[point]
        active += starts
        if active >= threshold:
            accept(point, point)
        active -= ends
        if i+1 < len(endpoints) and active >= threshold:
            # Nonnegative weights make both endpoints at least this score.
            accept(point, endpoints[i+1])
    return accepted


def compatible_phases(times, weights, period, tolerance, threshold):
    """Return the ENTIRE closed superlevel set as intervals in [0, period].

    Inputs must be int or Fraction; weights are nonnegative and sum to one.
    Score at phase phi is sum(w for circular_distance(phi, time)<=tolerance).
    The endpoints 0 and period denote the same phase; a wrapping component
    is split there, with both seam representatives retained when accepted.
    Singleton intervals are meaningful. No preferred phase is selected.
    """
    times, weights, tolerance, threshold = _inputs(times, weights, tolerance, threshold)
    period = _rational(period)
    if period <= 0:
        raise ValueError("period must be positive")
    return _sweep(times, weights, period, tolerance, threshold)


def subdivision_atlas(times, weights, meter, minimum_spacing, tolerance, threshold):
    """Yield (subdivision_count, grid_period, accepted_intervals) for every S.

    S runs from 1 through floor(meter/minimum_spacing), including empty sets.
    This generator validates inputs when iteration begins. A finer grid is
    retained even if it explains every event already explained by a coarse one.
    """
    times, weights, tolerance, threshold = _inputs(times, weights, tolerance, threshold)
    meter, minimum_spacing = _rational(meter), _rational(minimum_spacing)
    if meter <= 0 or minimum_spacing <= 0:
        raise ValueError("meter and minimum_spacing must be positive")
    for subdivisions in range(1, meter // minimum_spacing + 1):
        period = meter / subdivisions
        yield subdivisions, period, _sweep(times, weights, period, tolerance, threshold)


if __name__ == "__main__":
    import json
    rows = subdivision_atlas(
        [0, Fraction(1, 2), 1, Fraction(3, 2)], [Fraction(1, 4)]*4,
        meter=2, minimum_spacing=Fraction(1, 4), tolerance=Fraction(1, 20), threshold=1,
    )
    print(json.dumps([
        {"subdivisions": s, "period": str(period),
         "accepted": [[str(a), str(b)] for a, b in intervals]}
        for s, period, intervals in rows
    ], indent=2))
