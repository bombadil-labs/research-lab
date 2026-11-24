# LIFT26-U1 — Exact finite scale-defect and constraint-multiplicity test

**Worker:** W2, run `W2-LIFT26-U1-20261124T0454Z`; **attempt:** `W2-claim-LIFT26-U1-20261124T0454Z`
**Question:** `iterated-lift-multiplicity`. **Evidence class:** exhaustive exact finite test, one seeded shuffle diagnostic and a source-bounded analogy assessment.
**Target review:** independent stable worker, exact commit. This is unreviewed execution output, not an established mathematical theorem.

## What is tested (and what is NOT)

The user wondered if the chained theta lifts in Alpöge's claimed RH/GRH proof are functionally scale operators and perhaps a `D`-like object in Wet Math. Genuine automorphic theta lifts are **not** identified with our block-coarse-graining map. We test a finite analogue of *constraint accumulation* only. The source motivation is Alpöge's `https://alpo.ge/remark.pdf` and Slijepčević's `https://hexagonmath.org/pdf/2611.00812`; no formal RH input is used.

For periodic n-bit ECA microstates let E be rule 54, 90 or 110 evolution. The scale map P takes XOR parity of adjacent, nonoverlapping two-cell blocks, yielding n/2 bits. The coarse comparator is the **same ECA rule** at ring length n/2 (not a proved induced evolution). For t=1..4 calculate

`C_t(s)=P(E_n^t(s)) XOR E_(n/2)^t(P(s)).`

Enumerate all 256 or 4096 microstates for n=8,12. Each C_t is a vector of n/2 Boolean functions of the original microstate. Measure their cumulative row rank over GF(2), the nested common zero sets of C_1,..,C_t, and a seeded control shuffling source-state labels independently at each t while preserving each full defect-vector distribution. A second n→n/4 map and a same-resolution nearest-neighbor XOR `D_w` commutator provide additional controls.

## Main exact results

| Rule | n | Cumulative truth-table ranks t=1..4 | States where every C_1..C_t=0, t=1..4 |
|---|---:|---|---|
| 54 | 8 | 4, 8, 12, 16 | 22, 6, 6, 6 |
| 90 | 8 | 3, 4, 4, 4 | 32, 16, 16, 16 |
| 110 | 8 | 4, 8, 12, 16 | 14, 4, 4, 4 |
| 54 | 12 | 6, 12, 18, 24 | 75, 6, 6, 6 |
| 90 | 12 | 5, 7, 7, 7 | 128, 32, 32, 32 |
| 110 | 12 | 6, 12, 18, 24 | 63, 4, 4, 4 |

**The key separation:** Rule 54 and Rule 110 keep adding full-rank Boolean constraint functions at each tested depth, but impose **no further reduction in the common zero set after depth two**. Thus linear independence of the truth-table observables does *not* imply added effective vanishing constraints on those already satisfying earlier conditions. Rule 90 saturates in both measurements, consistent with its additive structure. For the given same-ring XOR derivative, the derivative/evolve commutator has exact rank zero under rule 90; it has rank n in these tested 54/110 cases.

The n=12 zero-defect survivors for rule 54 after t=2 are the six binary patterns 000000000000, 001100110011, 010101010101, 101010101010, 110011001100 and 111111111111. They form a forward-closed collection of simple fixed points, a two-cycle and short transients. Rule 110 has only 000000000000, 010101010101, 101010101010 and 111111111111. See `zero_cores.json`. This supplies a mundane dynamical explanation worth examining before any deeper analogy.

One seeded depth-wise shuffled-label comparison tends to shrink the common zero set much further (e.g. n=12 rule 54: 75,2,0,0; rule 110: 63,0,0,0), but this single null draw is **not** a significance test, and the shuffle does not preserve temporal correlations.

## Same nominal label-budget prediction control

A separate exact enumeration draws s0 uniformly, observes the coarse P(s1) at t=1 and predicts the *joint* two-horizon target (P(s2),P(s3)) by Bayes-optimal 0–1 classification under that empirical finite law. Compare no extra bit, one bit of historical P(s0), and one bit of current microscopic s1. The latter two have the same nominal representation budget; occupied label counts are recorded separately.

| Rule | n=12 coarse-only success | +1 historical coarse bit | +1 present micro bit |
|---|---:|---:|---:|
| 54 | 426/4096 | 578/4096 | 643/4096 |
| 90 | 256/4096 | 256/4096 | 256/4096 |
| 110 | 383/4096 | 571/4096 | 620/4096 |

History helps here for 54 and 110 compared with coarse-only, **but loses to an equally priced current-micro-bit control**. This differs from the previous IG26-B metric (finite joint TV rather than our optimal 0–1 classification) and is not a refutation of B. It is a stringent guard against calling any historical gain a special new memory mechanism.

## What this establishes and does not

Exact enumeration supports a finite *counterexample to the inference* that indefinitely increasing Boolean-function rank of scale defects is increasing common-zero-set multiplicity, for the explicitly defined ECA map, projection and depth window. It also identifies small invariant/attracting sets on which coarse/fine evolutions agree for all tested depths. It does **not** prove these are new invariant manifolds, an asymptotic theorem, or any property of automorphic theta lifts. It makes no claim about RH, GRH, Yang–Mills, holography or the existence of a new generalized derivative.

The main question remains: can one define a scale operator with a **nontrivial independent constraint filtration** rather than generic rank inflation or a shrinking-to-simple-attractor effect? These finite tests are more consistent with known semiconjugacy/nonlumpability and invariant-set behavior than with a novel Stepanov-style multiplicity process. Further novelty work should be contingent on an independent review, rather than automatic escalation.

## Reproducibility

Run `python3 experiment.py > full_results.json` and `python3 memory_control.py > full_memory_results.json` from this directory. No external packages required. Exact compact outputs in `checks.json`, `zero_cores.json`, and `memory_scores.json`, with pinned source manifest. The one shuffle uses a fixed seed and is only a diagnostic. Enumeration over finite source states is exact; interpretation and novelty judgments are not formally certified.

**Stop gate:** Do not launch more research until a different worker independently checks counts, source/narrative fidelity and whether the rank-vs-zero distinction is already standard semiconjugacy or finite dynamical systems lore. Negative result is scientific completion, not execution failure.
