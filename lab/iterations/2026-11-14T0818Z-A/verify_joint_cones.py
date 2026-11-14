#!/usr/bin/env python3
"""Exact rational schedule-arithmetic controls for YM Lab A joint cone bound.

This is NOT a YM probability-law test, Lean proof, or covariance estimate.
"""
from fractions import Fraction
from itertools import product


def propagate(J0, increments, block_factors):
    assert len(increments) == len(block_factors)
    assert all(e in (0, 1) for e in increments)
    assert all(L >= 3 and L % 2 == 1 for L in block_factors)
    J, r, a = J0, 1, Fraction(1)
    states = [(J, r, a, a*r)]
    for incr, L in zip(increments, block_factors):
        J += incr
        r = L * (r + 9*(J + 3))
        a /= L
        states.append((J, r, a, a*r))
    return states


def B(j0):
    return Fraction(54*j0 + 247, 4)


def check():
    trials = 0
    tight = (None, Fraction(0))
    for j0 in (4, 5, 12):
        for jumps in product((0, 1), repeat=5):
            for factors in product((3, 5), repeat=5):
                run = propagate(j0, jumps, factors)
                assert all(s[3] <= B(j0) for s in run)
                trials += 1
                if run[-1][3] > tight[1]:
                    tight = ((j0, jumps, factors), run[-1][3])
    worst = propagate(4, (1,)*12, (3,)*12)
    assert worst[-1][3] < B(4)
    missing = B(4) - worst[-1][3]
    J, a, rad = 4, Fraction(1), Fraction(1)
    for t in range(1, 17):
        J = 3**t + 4
        rad += 9*a*(J+3)
        a /= 3
    assert rad > B(4)
    print(f'PASS: {trials} exact rational schedules, 5 steps, base J in {{4,5,12}}')
    print(f'J0=4 bound B0 = {B(4)} physical units')
    print(f'extremal 12 steps: {worst[-1][3]} ; strictly remaining {missing}')
    print(f'countercontrol: J(t)=4+3^t violates slow-step; 16-step radius {rad} > {B(4)}')
    print('This certifies recurrence arithmetic only; no normalized spatial covariance is tested.')


if __name__ == '__main__':
    check()
