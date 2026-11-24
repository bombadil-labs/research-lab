# Frozen research packet — LIFT26-U1: scale/remainder constraint multiplicity

**Authorization:** front-desk `authorize-iterated-lift-multiplicity-20261124-v1` accepted at POOL 88, user requested this question explicitly. No IG26-C/E activation.
**Question ID:** `iterated-lift-multiplicity`
**Domain:** exact finite dynamical systems, not automorphic number theory.
**Research unit:** one bounded investigator experiment (ECA54 / 90 / 110). Other rules require reviewed continuation.

## Motivation and careful conceptual mapping

The user proposes that the chained theta lifts in Alpöge's RH/GRH argument function like scale operators, and thus might play a `D`-like role in Wet Math. This is an **analogy**: genuine theta correspondence moves between automorphic representations and classical groups; it is not asserted to be a literal spatial dilation, renormalization map or cellular-automaton derivative. In Wet Math the existing `D` is a discrete observer/derivative and `G=D(E(S)) xor E(D(S))`; do not redefine it silently. Introduce a distinct scale map `P` and ask under which conditions it can serve as a `D`-analogue.

Primary reading: https://alpo.ge/remark.pdf (especially p.1 and p.3, theta chains described as multiplicity analogues of Stepanov); https://hexagonmath.org/pdf/2611.00812 (Slijepčević, Nov 21 2026 outline, hermitian theta-lift lattices and slope inequalities). Treat formal proof acceptance, novelty and full validity as separate questions; do not infer RH from finite CA.

## Exact setup — decide before enumeration

- Configurations `S_n={0,1}^n` on periodic binary rings, n=8 and n=12. Compare ECA rules 54 (nonlinear patterned), 90 (additive control), 110 (complex).
- `E_{r,n}:S_n->S_n`: synchronous one-step ECA rule r, usual radius-one neighborhood and periodic indices. Specify bit convention in executable script and validate with enumerated tables.
- `P_{2,n}:S_n->S_{n/2}`: adjacent nonoverlapping-block XOR `P(s)_i=s_{2i} xor s_{2i+1}`. Test a second fixed projection only as a declared sensitivity control, not a free hyperparameter search. The preexisting Wet Math `D_w` can be measured separately (e.g. nearest-neighbor XOR), never called identical to `P`.
- Coarse dynamics `E_{r,n/2}` is **one declared comparator**, not a theorem of induced coarse evolution. An optimal predictive coarse Markov kernel may be considered only as a separately labelled control.
- Define the scale defect `C_{r,n,t}(s)=P(E_{r,n}^t(s)) xor E_{r,n/2}^t(P(s))`, for `t=1..4`. Also, if computationally feasible, compose `P_{2,n/2} o P_{2,n}` and compare the n→n/4 defect. Plain commutators at equal resolution and these dimension-changing defects are different mathematical objects.

## Metrics / falsifiers

1. Exact truth-table rank over GF(2) of the individual output bit functions of all `C_t` and cumulative independent increment `rank(C_1,...,C_t)-rank(C_1,...,C_{t-1})`. This is Boolean-function linear rank, **not** information-theoretic predictive sufficiency or mathematical vanishing multiplicity.
2. Exact count and fraction of source states satisfying `C_j(s)=0` for every `j≤t`, plus conditional survival fractions at each depth. Compare with independent random Boolean functions matched for output bias and dimension, and a time-shuffled label control.
3. Compare a finite-difference-on-trajectories control and the same-scale Wet Math `D_w` mismatch, with explicit domain/codomain and state-budget bookkeeping. Avoid rank inflation simply from adding more bits or enlarging observation state.
4. Test conditional two-step prediction from coarse description with/without one fixed bit of historical residual at **equal** label budgets. Record where this repeats the reviewed IG26-B result rather than pretending novelty.
5. Keep exact counts and source code; identify at least one failure mode of treating a theta lift as a simple scale map.

## Success, negative result and stop

A useful result is a *scoped, reproducible* separation: independently accumulating constraints under scale mismatches with quantified nontriviality relative to matched controls and not merely rank saturation or standard nonlumpability. A negative finding—no constraint independence beyond obvious dimension/time effects—is equally valid. Stop after this single unit if the operator analogy yields no distinctive prediction. No proof of Riemann, Yang–Mills mass gap, holography, or general higher-dimensional laws is authorized. Require a separate stable worker exact-commit scientific/narrative review before synthesis or more work.

## Provenance links

- User's latest explicit research authorization in this conversation: November 23, 2026 local.
- Preceding reviewed finite-lens results: IG26-A (finite adequacy), IG26-B (Rule54 memory gain with label cost), IG26-D (standard contextual nonlumpability). Use their exact commits from canonical POOL, not projected STATE.
