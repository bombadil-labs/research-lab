#!/usr/bin/env python3
"""Exact finite factor check for one source-admissible SU(2) Patch predictor counterexample.

Not a Lean compilation, continuum calculation, or verification of the universal theorem.
The 4D convolution factorization in CHECKPOINT.md supplies the source match.
"""
import itertools
import json
from collections import Counter
from fractions import Fraction

L = 3
J = 4
R = (J + 3) * L
# P.Small = box(L//2) subset Z^4; first coordinates each in {-1,0,1}.
step_values = range(-(L // 2), L // 2 + 1)
assert list(step_values) == [-1, 0, 1]
counts_first = Counter(sum(z) % 3 for z in itertools.product(step_values, repeat=J))
assert counts_first == {0: 27, 1: 27, 2: 27}
# Each first-coordinate roll tuple can be completed with 3^(3J) tuples on
# the other independent axes; |Rolls| = (3^4)^J = 3^(4J).
completion = 3 ** (3 * J)
rolls_card = (3 ** 4) ** J
full_counts = {r: counts_first[r] * completion for r in range(3)}
assert sum(full_counts.values()) == rolls_card == 3 ** 16
prob = {r: Fraction(full_counts[r], rolls_card) for r in range(3)}
assert all(prob[r] == Fraction(1, 3) for r in range(3))
# omega^2 + omega + 1 = 0: a+b*omega is stored by its rational coefficients.
# The mean of upper diagonal entries is p0 + p1*omega + p2*omega^2.
upper_mean_cyclotomic = [prob[0] - prob[2], prob[1] - prob[2]]
assert upper_mean_cyclotomic == [0, 0]
# The lower diagonal is the conjugate and vanishes too.
def real_omega_power(exponent):
    return Fraction(1) if exponent % 3 == 0 else Fraction(-1, 2)

costs = {}
for q in range(3):
    # Predictor u_q = diag(omega^q, omega^-q)
    costs[str(q)] = sum((prob[r] * (1 - real_omega_power(r-q))
                         for r in range(3)), Fraction(0))
assert all(cost == 1 for cost in costs.values())
# Strict gate P.usesBest for the witness, whose min cost is 1.
gates = {str(c): Fraction(1) < c for c in [Fraction(1, 2), Fraction(1), Fraction(3, 2)]}
assert gates == {'1/2': False, '1': False, '3/2': True}

result = {
    "schema": "ym-p2-source-finite-diagnostic-v1",
    "evidence_type": "exact finite diagnostic; source-compatible analytic witness, not Lean",
    "L": L, "J": J, "radius": R,
    "small_per_axis": list(step_values),
    "first_axis_roll_count": 3 ** J,
    "first_axis_residue_counts": {str(k): counts_first[k] for k in range(3)},
    "other_axes_completion_per_first_roll": completion,
    "source_rolls_card": rolls_card,
    "full_roll_residue_counts": {str(k): full_counts[k] for k in range(3)},
    "residue_probabilities": {str(k): str(prob[k]) for k in range(3)},
    "mean_upper_in_Qomega_basis": [str(c) for c in upper_mean_cyclotomic],
    "sample_SU2_optimizer_costs": {k: str(v) for k, v in costs.items()},
    "strict_usesBest_by_cut": gates,
    "pass": True,
    "scope_warning": "Only finite residue counts and three optimizer samples checked by script; A=0 implies all optimizer costs equal 1 by the written matrix argument."
}
print(json.dumps(result, indent=2, sort_keys=True))
