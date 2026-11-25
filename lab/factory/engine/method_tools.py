"""Small exact routines extracted for reuse; no model or network dependencies.

These are tested implementations of elementary known algorithms. A routine's
finite answer is not a theorem about an unenumerated domain.
"""
from fractions import Fraction
from itertools import combinations
from math import gcd


def summary_collision(states, summarize, answer, *, exhaustive=False):
    """Check whether answer factors through summarize on the supplied states.

    Equality and functions must be exact and deterministic; summary keys must
    be hashable. A pair is an exact counterexample even without full coverage.
    Absence of a pair is scoped to the declared enumeration, never extrapolated.
    """
    if type(exhaustive) is not bool:
        raise TypeError('exhaustive must explicitly be a bool')
    seen = {}; evaluated = 0; comparisons = 0
    for state in states:
        key = summarize(state); value = answer(state); evaluated += 1
        if key in seen:
            previous, prior_value = seen[key]; comparisons += 1
            if value != prior_value:
                return {'outcome': 'counterexample', 'witness': [previous, state],
                        'summary': key, 'answers': [prior_value, value],
                        'states_evaluated': evaluated, 'answer_comparisons': comparisons,
                        'summary_probes': evaluated}
        else:
            seen[key] = (state, value)
    return {'outcome': 'adequate-on-declared-finite-domain' if exhaustive else 'no-collision-in-sample',
            'states_evaluated': evaluated, 'answer_comparisons': comparisons,
            'summary_probes': evaluated, 'occupied_summaries': len(seen),
            'answer_table': {key: value for key, (_, value) in seen.items()}}


def determinant(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    n = len(a)
    if any(len(row) != n for row in a):
        raise ValueError('square matrix required')
    value = Fraction(1)
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]; value = -value
        d = a[j][j]; value *= d
        for i in range(j + 1, n):
            q = a[i][j] / d
            for k in range(j + 1, n):
                a[i][k] -= q * a[j][k]
    return value


def lattice_signature(matrix):
    """Exact rational rank and index in saturation via determinantal divisors.

    Bounded to 6x6 integer matrices: exhaustive minors are deliberately small.
    This does not compute a Smith basis or claim an efficient general SNF solver.
    """
    a = [list(row) for row in matrix]
    if not a or not a[0] or len(a) > 6 or len(a[0]) > 6 or any(len(r) != len(a[0]) for r in a):
        raise ValueError('nonempty rectangular matrix, at most 6x6')
    if any(type(x) is not int for row in a for x in row):
        raise TypeError('exact integer entries required')
    divisors = [1]; minors = 0
    for k in range(1, min(len(a), len(a[0])) + 1):
        divisor = 0
        for rows in combinations(range(len(a)), k):
            for cols in combinations(range(len(a[0])), k):
                det = determinant([[a[i][j] for j in cols] for i in rows]); minors += 1
                assert det.denominator == 1
                divisor = gcd(divisor, abs(det.numerator))
        if divisor == 0:
            break
        divisors.append(divisor)
    return {'rank': len(divisors) - 1, 'saturation_index': divisors[-1],
            'determinantal_divisors': divisors[1:],
            'smith_invariants': [divisors[i] // divisors[i-1] for i in range(1, len(divisors))],
            'minors_evaluated': minors, 'zero_rank_index_convention': 1}
