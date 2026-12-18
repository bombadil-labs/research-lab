"""Exact next-event sets under NEXT-EVENT-PREDICTION.md's bounded-clock model."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import ceil, floor

from latent_clock import Halfplane, Region, _budget, _inputs, _rational, _restrict


@dataclass(frozen=True)
class Interval:
    lower: F
    upper: F
    lower_closed: bool
    upper_closed: bool

    def contains(self, time):
        t = _rational(time)
        return ((t > self.lower or (self.lower_closed and t == self.lower))
                and (t < self.upper or (self.upper_closed and t == self.upper)))


def _project(hull, constraints, slot, eps, cutoff):
    values = [slot * p + phase for p, phase in hull]
    low, high = min(values), max(values)

    def attained(value):
        return _restrict(hull, constraints, (
            Halfplane(slot, 1, value), Halfplane(-slot, -1, -value))) is not None

    lower = max(cutoff, low - eps)
    return Interval(lower, high + eps,
                    lower > cutoff and attained(low), attained(high))


@dataclass(frozen=True)
class Forecast:
    region: Region
    slot: int
    future_deletions: tuple
    epsilon: F
    cutoff: F
    interval: Interval

    def contains(self, period, phase, time):
        p, phi, t = map(_rational, (period, phase, time))
        return (self.region.contains(p, phi) and t > self.cutoff
                and abs(t - phi - self.slot * p) <= self.epsilon)


@dataclass(frozen=True)
class ForecastResult:
    status: str
    forecasts: tuple
    visited: int
    reason: str = ""

    def minimax(self):
        """Point and supremum absolute error over the COMPLETE nonempty set."""
        if self.status != "COMPLETE" or not self.forecasts:
            raise ValueError("A complete nonempty forecast set is required")
        low = min(f.interval.lower for f in self.forecasts)
        high = max(f.interval.upper for f in self.forecasts)
        return (low + high) / 2, (high - low) / 2


def forecast_events(times, cutoff, patterns, *, period_min, period_max,
                    epsilon=0, missed=0, extras=0, future_missed=0,
                    max_nodes=10000):
    """First observed event strictly after C, with no future extras.

    COMPLETE gives the exact union of the labeled forecast intervals. INCOMPLETE
    gives only witnessed possibilities, never a safe outer prediction set.
    max_nodes bounds attempts, not elapsed time, memory or rational bit length.
    """
    future_missed = _budget(future_missed)
    times, cutoff, patterns, pmin, pmax, eps, missed, extras, max_nodes = _inputs(
        times, cutoff, patterns, period_min, period_max, epsilon,
        missed, extras, max_nodes)
    found, visited = [], 0
    for pattern_index, word in enumerate(patterns):
        length = len(word)
        lo = -length - ceil(eps / pmin)
        hi = floor((cutoff + eps) / pmin) + length * (future_missed + 1)
        if hi - lo + 1 > max_nodes:
            return ForecastResult("INCOMPLETE", tuple(found), visited, "slot range budget")
        slots = tuple(j for j in range(lo, hi + 1) if word[j % length])
        hull = tuple(dict.fromkeys(((pmin, F(0)), (pmax, F(0)),
                                   (pmax, length * pmax), (pmin, length * pmin))))
        base = (Halfplane(-1, 0, -pmin), Halfplane(1, 0, pmax),
                Halfplane(0, -1, 0), Halfplane(-length, 1, 0))
        if visited >= max_nodes:
            return ForecastResult("INCOMPLETE", tuple(found), visited, "node budget")
        visited += 1
        stack = [(0, 0, 0, (), (), (), hull, base)]
        while stack:
            pos, obs, used_extra, past, future, matches, hull, constraints = stack.pop()
            if pos == len(slots):
                continue
            j = slots[pos]
            after_cutoff = (Halfplane(-j, -1, eps - cutoff, True),)
            if used_extra + len(times) - obs <= extras:
                if visited >= max_nodes:
                    return ForecastResult("INCOMPLETE", tuple(found), visited, "node budget")
                visited += 1
                restricted = _restrict(hull, constraints, after_cutoff)
                if restricted is not None:
                    vertices, planes = restricted
                    region = Region(pattern_index, word, vertices, planes, matches, past)
                    found.append(Forecast(region, j, future, eps, cutoff,
                                          _project(vertices, planes, j, eps, cutoff)))
            # Every earlier unmatched slot is left-censored or actually omitted
            # on one side of C. Overlapping branches represent distinct histories.
            choices = [(obs, used_extra, past, future, matches,
                        (Halfplane(j, 1, eps, True),))]
            if len(past) < missed:
                choices.append((obs, used_extra, past + (j,), future, matches,
                                (Halfplane(-j, -1, eps),
                                 Halfplane(j, 1, cutoff + eps))))
            if len(future) < future_missed:
                choices.append((obs, used_extra, past, future + (j,), matches,
                                after_cutoff))
            for i in range(obs, min(len(times), obs + extras - used_extra + 1)):
                choices.append((i + 1, used_extra + i - obs, past, future,
                                matches + ((i, j),),
                                (Halfplane(j, 1, times[i] + eps),
                                 Halfplane(-j, -1, eps - times[i]))))
            for ni, ne, np, nf, nm, additions in choices:
                if visited >= max_nodes:
                    return ForecastResult("INCOMPLETE", tuple(found), visited, "node budget")
                visited += 1
                restricted = _restrict(hull, constraints, additions)
                if restricted is not None:
                    vertices, planes = restricted
                    stack.append((pos + 1, ni, ne, np, nf, nm, vertices, planes))
    return ForecastResult("COMPLETE", tuple(found), visited)
