"""Exact annotation-only shared-warp feasibility; no MIDI or audio dependencies.

Map direction is input timestamp -> output timestamp. Add endpoint landmarks
explicitly if the caller requires a fixed domain, duration, or synchronization.
"""

from dataclasses import dataclass, replace
from fractions import Fraction
from itertools import combinations, product


@dataclass(frozen=True)
class Landmark:
    time: Fraction
    lower: Fraction
    upper: Fraction
    label: str = ""


@dataclass(frozen=True)
class Failure:
    time: Fraction
    lower_source: int
    upper_source: int
    implied_lower: Fraction
    implied_upper: Fraction


@dataclass(frozen=True)
class WarpResult:
    feasible: bool
    knots: tuple[tuple[Fraction, Fraction], ...] = ()
    failure: Failure | None = None


def _rational(value):
    if type(value) not in (int, Fraction):
        raise TypeError("Use int or Fraction, not bool, float, or decimal strings")
    return Fraction(value)


def _inputs(landmarks, ell, u):
    ell, u = _rational(ell), _rational(u)
    if not 0 < ell <= u:
        raise ValueError("Slopes must satisfy 0 < ell <= u")
    rows = []
    for item in landmarks:
        if not isinstance(item, Landmark):
            raise TypeError("Expected Landmark instances")
        t, a, b = map(_rational, (item.time, item.lower, item.upper))
        if a > b:
            raise ValueError("Each individual target interval must be nonempty")
        if not isinstance(item.label, str):
            raise TypeError("Landmark labels must be strings")
        rows.append(Landmark(t, a, b, item.label))
    return tuple(rows), ell, u


def solve_warp(landmarks, ell, u):
    """Return an exact witness or independently checkable contradiction.

    Valid empty input is feasible with no knots. Failure source indices refer
    to the original input order, including separate simultaneous landmarks.
    """
    rows, ell, u = _inputs(landmarks, ell, u)
    groups = {}
    for index, row in enumerate(rows):
        groups.setdefault(row.time, []).append(index)
    reachable = []
    for time, indices in sorted(groups.items()):
        lower_source = max(indices, key=lambda i: rows[i].lower)
        upper_source = min(indices, key=lambda i: rows[i].upper)
        a, b = rows[lower_source].lower, rows[upper_source].upper
        if reachable:
            previous_time, previous_a, previous_b, ia, ib = reachable[-1]
            step = time - previous_time
            if previous_a + ell * step > a:
                a, lower_source = previous_a + ell * step, ia
            if previous_b + u * step < b:
                b, upper_source = previous_b + u * step, ib
        if a > b:
            result = WarpResult(False, failure=Failure(
                time, lower_source, upper_source, a, b))
            if not verify_result(rows, ell, u, result):
                raise AssertionError("Invalid internally produced failure certificate")
            return result
        reachable.append((time, a, b, lower_source, upper_source))

    knots = []
    if reachable:
        y = reachable[-1][1]
        knots.append((reachable[-1][0], y))
        for time, a, b, _, _ in reversed(reachable[:-1]):
            next_time, next_y = knots[-1]
            step = next_time - time
            low, high = max(a, next_y - u * step), min(b, next_y - ell * step)
            if low > high:
                raise AssertionError("Backtracking lost a reachable value")
            knots.append((time, low))
        knots.reverse()
    result = WarpResult(True, tuple(knots))
    if not verify_result(rows, ell, u, result):
        raise AssertionError("Invalid internally produced warp witness")
    return result


def verify_result(landmarks, ell, u, result):
    """Check constraints directly; does not rerun interval propagation.

    Invalid problem inputs raise. Malformed or incorrect result objects return
    False. Positive slopes between knots certify their linear interpolation.
    """
    rows, ell, u = _inputs(landmarks, ell, u)
    if not isinstance(result, WarpResult) or type(result.feasible) is not bool:
        return False
    try:
        if result.feasible:
            if result.failure is not None:
                return False
            knots = tuple((_rational(t), _rational(y)) for t, y in result.knots)
            if tuple(t for t, _ in knots) != tuple(sorted({r.time for r in rows})):
                return False
            values = dict(knots)
            if any(not r.lower <= values[r.time] <= r.upper for r in rows):
                return False
            return all(ell * (t1 - t0) <= y1 - y0 <= u * (t1 - t0)
                       for (t0, y0), (t1, y1) in zip(knots, knots[1:]))
        failure = result.failure
        if result.knots or not isinstance(failure, Failure):
            return False
        if any(type(i) is not int or not 0 <= i < len(rows)
               for i in (failure.lower_source, failure.upper_source)):
            return False
        time = _rational(failure.time)
        a, b = _rational(failure.implied_lower), _rational(failure.implied_upper)
        low, high = rows[failure.lower_source], rows[failure.upper_source]
        return (time in {r.time for r in rows} and time >= max(low.time, high.time)
                and a == low.lower + ell * (time - low.time)
                and b == high.upper + u * (time - high.time) and a > b)
    except (TypeError, ValueError):
        return False


def _solve_square(matrix, rhs):
    """Exact small Gaussian elimination, used only by the independent oracle."""
    a = [list(map(Fraction, row)) + [Fraction(b)] for row, b in zip(matrix, rhs)]
    n = len(a)
    for col in range(n):
        pivot = next((i for i in range(col, n) if a[i][col]), None)
        if pivot is None:
            return None
        a[col], a[pivot] = a[pivot], a[col]
        factor = a[col][col]
        a[col] = [v / factor for v in a[col]]
        for i in range(n):
            if i != col:
                factor = a[i][col]
                a[i] = [v - factor * w for v, w in zip(a[i], a[col])]
    return tuple(row[-1] for row in a)


def _vertex_oracle(rows, ell, u):
    # A nonempty bounded polytope has a vertex; this oracle does not use the
    # reachability recurrence, grouping intersections, or backtracking.
    times = sorted({r.time for r in rows})
    n = len(times)
    if not n:
        return True
    indices = {t: i for i, t in enumerate(times)}
    constraints = []
    for row in rows:
        a = [Fraction(0)] * n
        a[indices[row.time]] = 1
        constraints.append((a, row.upper))
        constraints.append(([-v for v in a], -row.lower))
    for i in range(n - 1):
        a = [Fraction(0)] * n
        a[i], a[i + 1] = -1, 1
        step = times[i + 1] - times[i]
        constraints.append((a, u * step))
        constraints.append(([-v for v in a], -ell * step))
    for active in combinations(constraints, n):
        solution = _solve_square([a for a, _ in active], [b for _, b in active])
        if solution is not None and all(
                sum(v * w for v, w in zip(a, solution)) <= b for a, b in constraints):
            return True
    return False


def self_test():
    """Small exact controls; not a recording audit or waveform experiment."""
    half = Fraction(1, 2)
    cases = [
        ([], half, 2, True),
        ([Landmark(2, 3, 3)], 1, 1, True),
        ([Landmark(1, 0, 2), Landmark(1, 1, 3)], half, 2, True),
        ([Landmark(1, Fraction(99, 100), Fraction(99, 100)),
          Landmark(1, Fraction(101, 100), Fraction(101, 100))], half, 2, False),
        ([Landmark(Fraction(99, 100), 1, 1),
          Landmark(Fraction(101, 100), 1, 1)], half, 2, False),
        ([Landmark(1, Fraction(101, 100), Fraction(101, 100)),
          Landmark(Fraction(101, 100), 1, 1)], half, 2, False),
        ([Landmark(2, 2, 2), Landmark(0, 0, 0), Landmark(1, 0, 3)], 1, 1, True),
        ([Landmark(0, 0, 0), Landmark(1, -5, 5), Landmark(2, 3, 3)], 1, 1, False),
    ]
    for rows, ell, u, expected in cases:
        result = solve_warp(rows, ell, u)
        assert result.feasible is expected and verify_result(rows, ell, u, result)
        assert _vertex_oracle(rows, Fraction(ell), Fraction(u)) is expected

    intervals = [(0, 0), (0, 1), (1, 1), (1, 2), (2, 3)]
    oracle_cases = 0
    for selected in product(intervals, repeat=3):
        rows = [Landmark(Fraction(i), Fraction(a), Fraction(b))
                for i, (a, b) in enumerate(selected)]
        result = solve_warp(rows, half, Fraction(3, 2))
        assert result.feasible == _vertex_oracle(rows, half, Fraction(3, 2))
        oracle_cases += 1

    rows = [Landmark(0, 0, 0), Landmark(1, 1, 1)]
    assert not verify_result(rows, 1, 1, WarpResult(True, ((0, 0), (1, 2))))
    assert not verify_result(rows, 1, 1, WarpResult(True, ((0, 0),)))
    failed_rows = [Landmark(0, 0, 0), Landmark(1, 0, 0)]
    failure = solve_warp(failed_rows, 1, 1).failure
    assert not verify_result(failed_rows, 1, 1, WarpResult(False, failure=replace(
        failure, implied_lower=failure.implied_lower + 1)))
    invalid = [([], 0, 1), ([], 2, 1), ([], True, 1), ([], 0.5, 1),
               ([Landmark(0.0, 0, 1)], 1, 1), ([Landmark(0, 2, 1)], 1, 1),
               ([Landmark(0, False, 1)], 1, 1)]
    for args in invalid:
        try:
            solve_warp(*args)
        except (TypeError, ValueError):
            pass
        else:
            raise AssertionError("Invalid input was accepted")
    return {"status": "PASS", "example_cases": len(cases),
            "independent_vertex_cases": oracle_cases,
            "corrupted_certificate_cases": 3, "invalid_input_cases": len(invalid)}


if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", required=True)
    parser.parse_args()
    print(json.dumps(self_test(), sort_keys=True))
