"""Exact finite-word rhythm compatibility; see LATENT-CLOCK-COMPATIBILITY.md."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import ceil


def _rational(value):
    if isinstance(value, bool) or not isinstance(value, (int, F)):
        raise TypeError("Use int or Fraction, not float or bool")
    return F(value)


def _budget(value):
    if type(value) is not int or value < 0:
        raise ValueError("Budgets must be nonnegative integers")
    return value


@dataclass(frozen=True)
class Halfplane:
    """a * period + b * phase <= c; strict means < instead."""
    a: F
    b: F
    c: F
    strict: bool = False

    def slack(self, point):
        p, phase = point
        return self.c - self.a * p - self.b * phase

    def accepts(self, point):
        slack = self.slack(point)
        return slack > 0 if self.strict else slack >= 0


def _clip(vertices, plane):
    """Clip the closed hull; retain points and segments as well as polygons."""
    if not vertices:
        return ()
    output = []
    for start, end in zip(vertices, vertices[1:] + vertices[:1]):
        a, b = plane.slack(start), plane.slack(end)
        if (a < 0) != (b < 0):
            t = a / (a - b)
            output.append(tuple(x + t * (y - x) for x, y in zip(start, end)))
        if b >= 0:
            output.append(end)
    return tuple(dict.fromkeys(output))


def _restrict(vertices, constraints, additions):
    for plane in additions:
        vertices = _clip(vertices, plane)
        if not vertices:
            return None
    constraints += tuple(additions)
    center = tuple(sum(v[i] for v in vertices) / len(vertices) for i in (0, 1))
    # A strict affine constraint is satisfiable on this hull iff at least
    # one vertex satisfies it strictly. Their average tests all simultaneously.
    if not all(h.accepts(center) for h in constraints):
        return None
    return vertices, constraints


@dataclass(frozen=True)
class Region:
    pattern_index: int
    word: tuple
    vertices: tuple
    constraints: tuple
    matches: tuple  # (observed event index, occupied slot index)
    charged_deletions: tuple

    def contains(self, period, phase):
        point = (_rational(period), _rational(phase))
        return all(h.accepts(point) for h in self.constraints)

    @property
    def witness(self):
        return tuple(sum(v[i] for v in self.vertices) / len(self.vertices)
                     for i in (0, 1))


@dataclass(frozen=True)
class Result:
    status: str  # COMPLETE or INCOMPLETE; an empty incomplete result proves nothing
    regions: tuple
    visited: int
    reason: str = ""


def _inputs(times, cutoff, patterns, period_min, period_max, epsilon,
            missed, extras, max_nodes):
    times = tuple(_rational(t) for t in times)
    cutoff, pmin, pmax, eps = map(
        _rational, (cutoff, period_min, period_max, epsilon))
    missed, extras, max_nodes = map(_budget, (missed, extras, max_nodes))
    patterns = tuple(tuple(w) for w in patterns)
    if cutoff <= 0 or eps < 0 or not 0 < pmin <= pmax or 2 * eps >= pmin:
        raise ValueError("Require C>0, 0<=2*epsilon<period_min<=period_max")
    if any(t < 0 or t > cutoff for t in times) or any(
            a >= b for a, b in zip(times, times[1:])):
        raise ValueError("Times must be strictly increasing inside [0,C]")
    if not patterns or any(not w or not any(w) or any(
            type(b) is not int or b not in (0, 1) for b in w) for w in patterns):
        raise ValueError("Supply nonempty nonzero binary words with integer bits")
    return times, cutoff, patterns, pmin, pmax, eps, missed, extras, max_nodes


def compatible_regions(times, cutoff, patterns, *, period_min, period_max,
                       epsilon=0, missed=0, extras=0, max_nodes=10000):
    """Return every feasible region if COMPLETE; sound inner regions otherwise.

    No probability, preferred interpretation, tempo mesh or forecast is returned.
    The budget bounds attempted search nodes, not wall time or rational bit size.
    """
    times, cutoff, patterns, pmin, pmax, eps, missed, extras, max_nodes = _inputs(
        times, cutoff, patterns, period_min, period_max, epsilon,
        missed, extras, max_nodes)
    found, visited = [], 0
    for pattern_index, word in enumerate(patterns):
        length = len(word)
        lo = -length - ceil(eps / pmin)
        hi = ceil((cutoff + eps) / pmin)
        # Avoid allocating a huge index range before charging any search budget.
        if hi - lo + 1 > max_nodes:
            return Result("INCOMPLETE", tuple(found), visited, "slot range budget")
        slots = tuple(j for j in range(lo, hi + 1) if word[j % length])
        hull = tuple(dict.fromkeys(((pmin, F(0)), (pmax, F(0)),
                                   (pmax, length * pmax), (pmin, length * pmin))))
        base = (Halfplane(-1, 0, -pmin), Halfplane(1, 0, pmax),
                Halfplane(0, -1, 0), Halfplane(-length, 1, 0))
        if visited >= max_nodes:
            return Result("INCOMPLETE", tuple(found), visited, "node budget")
        visited += 1
        # slot offset, next unused observation, extras spent, charged deletions,
        # matching, hull, and ALL constraints (strict edges cannot be dropped).
        stack = [(0, 0, 0, (), (), hull, base)]
        while stack:
            pos, obs, used_extra, deleted, matches, hull, constraints = stack.pop()
            if pos == len(slots):
                if used_extra + len(times) - obs <= extras:
                    found.append(Region(pattern_index, word, hull, constraints,
                                        matches, deleted))
                continue
            if len(times) - obs > len(slots) - pos + extras - used_extra:
                continue
            j = slots[pos]
            # An unmatched slot may be outside the observed window after jitter.
            choices = [
                (obs, used_extra, deleted, matches,
                 (Halfplane(j, 1, eps, True),)),
                (obs, used_extra, deleted, matches,
                 (Halfplane(-j, -1, eps - cutoff, True),)),
            ]
            # Charging a deletion for an exterior slot is harmless overcounting.
            # The exterior branches retain every minimally charged explanation.
            if len(deleted) < missed:
                choices.append((obs, used_extra, deleted + (j,), matches, ()))
            for i in range(obs, min(len(times), obs + extras - used_extra + 1)):
                choices.append((i + 1, used_extra + i - obs, deleted,
                                matches + ((i, j),),
                                (Halfplane(j, 1, times[i] + eps),
                                 Halfplane(-j, -1, eps - times[i]))))
            for next_obs, next_extra, next_deleted, next_matches, additions in choices:
                if visited >= max_nodes:
                    return Result("INCOMPLETE", tuple(found), visited, "node budget")
                visited += 1
                restricted = _restrict(hull, constraints, additions)
                if restricted is not None:
                    new_hull, new_constraints = restricted
                    stack.append((pos + 1, next_obs, next_extra, next_deleted,
                                  next_matches, new_hull, new_constraints))
    return Result("COMPLETE", tuple(found), visited)
