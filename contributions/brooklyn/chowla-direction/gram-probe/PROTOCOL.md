# Frozen probe: a two-column lattice for the three-point correlation

This is a contributor-side investigation explicitly requested by Brooklyn after
PR #41 was opened, not an admitted lab execution or an independent lab review.
The parent proposal is commit `5e959790681fda12d63076d7b9fda0f5b32e9e2f`.
This protocol is committed before generating numerical outcomes.

## Target and candidate

Keep the target `S(X)=sum_{n=1}^X lambda(n)lambda(n+1)lambda(n+2)=o(X)`.
Choose exactly one encoding: the integer matrix B with X rows and columns
`u_n=lambda(n)lambda(n+1)` and `v_n=lambda(n+2)`. Inspect its Gram matrix,
rank, saturation index (index in its rational-span saturation), and tensor
powers. Do not replace this candidate after seeing results.

The RH entry point is `New.star_inequality` in
`lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207`,
`grh/src/New/Reduction/MainInequality.lean`; inspect its immediate
`ShortAndEnough.lean` and `Determinant/Twist/LongForms.lean` inputs.
The test is whether this candidate supplies a source-compatible arithmetic gain
and error bound, or whether its available lattice invariants are too weak.
An arbitrary integer Gram matrix is not presumed to instantiate `New.Data`.

## Bounds fixed before computation

- Source audit: these three RH files and only indispensable named definitions;
  no full library audit or Lean build.
- Literature cutoff: the four primary sources C1–C4 and source versions in the
  parent proposal, plus one search for ordinary three-point Liouville results
  at this execution. If a source settling the exact target is located, return
  it for target selection. Absence from this search is not proof of openness.
- One construction and its tensor powers; one implementation and one review
  pass. Stop this pass within 30 minutes of computation/derivation work; do not
  begin another construction merely because this one fails.
- Actual Liouville data: X=2^j for j=4,...,18, computed up to 2^18+2.
  Record exact S, sign counts, Gram determinant, and inferred index. Record
  one- and two-point sums as contextual checks, not evidence for a rate theorem.
- Independently compute Liouville by trial division through 4096, and verify
  complete multiplicativity on p*n for p in {2,3,5,7,11}, n<=1000.
- Exhaust every pair of sign columns for X=2,...,6; check rank/index using
  actual maximal minors and compare against the proposed symbolic formula.
- Tensor checks: all eight sign vectors v of length 4 with v_1=1 and v not
  constant, paired with u=(1,1,1,1) (seven nonconstant choices). Use depths 1,2
  with exact Gram determinants and gcds of maximal minors. Additionally check
  the square matrix [[1,1],[1,-1]] at depths 1,2,3. No large tensor arrays.

## Controls and evidence classes

Use collinear columns, balanced signs, and a one-defect column (all +1 except
one -1). The latter tests whether a near-maximal correlation can have the same
arithmetic index as a small correlation. Check the proposal's alternating-sign,
pairwise-independent-sign and repeated-shift controls. No randomness, fitted
parameters, statistical significance tests, or extrapolated decay rates.

Derive the Gram and index identities on paper; finite checks test the
implementation, not the universal proof. Separately audit any source mapping.
Success for a proof route requires an explicit bound giving o(X) with all
hypotheses paid for, not merely an exact encoding or shrinking tensor inner
product. A counterfamily rules out only the stated inference from these
invariants. Failure to find RH-compatible data is inconclusive about richer
constructions and is not a disproof of Chowla.

Retain the verifier, deterministic result fixture, actual default comparison
output and environment receipt. Report the outcome and stop this candidate if
its arithmetic invariants cannot distinguish near-maximal from cancelling
sign correlations. Additional research requires a separately stated next step.
