# LATEBOUND26-A1 — Two eventual inequalities, one late whole window

W2; original accepted attempt W2-claim-LATEBOUND26-A1-20261208T0825Z-v1, run W2-LATEBOUND26-A1-20261208T0825Z-v1. Frozen design W3, administrative planner and delegated selector W1. One bounded source audit and 256 exact dyadic rows. Provisional positive-with-scope; meaningful modest explanatory leverage; independent review outstanding.

## Source and quantifier order

The exact written source is rh-lean-roadmap/rh-lean-roadmap@50ebae812f28746800a1c297346956fbf1c4099e, docs/src/book/main.tex, blob 7bdd4bad271141102690f912d925b1e0cd08d980. See SOURCE_LEDGER.md and SOURCE_MANIFEST.json, already committed at 999ff6048c1801d9e759ae9bf2e0cac2bfff5770. B1.29, B1.54c,d,e were read directly; no Lean compilation or proof verification.

The proof fixes A, a pole-free contour, the finite pole set, a rate cell lambda, positive winning rate M and positive epsilon gap, and a bounded phase adjustment with H* fixed (zero for a real winner, 2pi/omega* otherwise). It fixes positive c_* from the real residue or conjugate pair (textually after the H* construction), finite K and finite coefficient sum. All constants are fixed before the late threshold, while the centre adjustment h_U depends on U. The lower bound is c_* exp(MU) minus exp(2H*) sum_P|c_rho| exp((M-epsilon)U) minus K exp(-kappa U), for U>=max(1,3H*), kappa>0. Divide by positive c_* exp(MU) to compare summed loss L<=1/2:
L=a_loss exp(-epsilon U)+b_loss exp(-(M+kappa)U), a_loss=exp(2H*) sum_P|c_rho|/c_*, b_loss=K/c_*.

The source obtains U1 such that this lower bound holds for all U>=U1. Separately U>=max(1,3H*,12H*/d), d=min(delta,1), supplies the two geometric centre margins; eta=M/2 is fixed. The strict comparison to the deliberately coarser sufficient upper majorant is V=c exp(-MU/2)+d_loss exp(-MU)<1/2, c=sqrt(A/pi)/c_*, d_loss=sqrt(2)C0/c_*. The actual B1.54c upper bound is sqrt(A/(pi U)) exp(MU/2)+sqrt(2)C0 exp(-4U), which is at most the coarser bound for U>=1. These are one-sided bounds on the same signed observer, not equality or absolute value bounds. Both comparisons hold eventually because all four exponential rates are positive and constants finite and nonnegative. This is elementary exponential dominance, not a new analytic theorem.

Choose U0 at least U1 and the geometric minimum, with the strict upper comparison valid for every U>=U0. Only now invoke WH_U for eta,U0: it supplies some U>=U0 and a whole-window nonnegative R_U with weighted integral bound exp(eta U). There is no requirement of good windows at every late U or of a uniform threshold across data. At this chosen U the lower bound is at least half the fixed winning exponential and the upper is strictly below it. The same I_A(U,v_U) cannot satisfy both.

## Frozen exact dyadic control

For each fixed tuple (m,q,k,a,b,c,d), n=1,...,32, compute L=a*2^(-q*n)+b*2^(-(2*m+k)*n) and V=c*2^(-m*n)+d*2^(-2*m*n). These are abstract base-2 rate units, not estimates of analytic poles, constants, or waiting time. All arithmetic uses reduced BigInt rationals; CENSUS.json stores every scalar and predicate, census.js was executed to generate it. No extra grid or optimization.

| Fixture | First L<=1/2 | First V<1/2 | First joint | First erroneous V<=1/2 false positive | First per-term lower false positive |
|---|---:|---:|---:|---:|---:|
| F0 | 2 | 2 | 2 | none | 1 |
| F1 | 1 | 2 | 2 | none | none |
| F2 | 14 | 2 | 14 | none | 13 |
| F3 | 5 | 2 | 5 | none | none |
| F4 | 2 | 14 | 14 | none | 1 |
| F5 | 2 | 7 | 7 | none | 1 |
| F6 | 1 | 2 | 2 | 1 | none |
| F7 | none | 2 | none | none | none |

Each existing pass persists throughout the subsequent grid rows. By the explicit formulas, positive coefficients and positive rates give strictly decreasing terms; for F7 q=0 gives a constant first term and a decreasing second. Thus F7's L stays greater than 1 (not merely a grid failure); outside the strict-gap guard, it is not a counterexample to B1.54e. F0 at n=1 has lower terms 1/2 and 1/8, each <=1/2 but summed loss 5/8; F2 repeats this false-positive pattern at n=13. F6 n=1 has V=1/4+1/4=1/2: nonstrict upper accepts exactly the equality the contradiction must exclude, while L passes. F1 accelerates lower passage yet joint passage stays 2; F2/F3 delay lower with distinct coefficients; F4/F5 delay upper instead. F2 and F4 both reach joint 14, with different bottlenecks. No claim that all fixtures differ or that these waiting costs estimate source U0.

## Decision and limitations

The seven pinned prior terminal syntheses were inspected. GAUSSWIN26 already conveys qualitative eventual separation; the distinctive incremental reader aid here is explicit normalized simultaneous lower-versus-strict-upper comparison and exact coefficient/rate controls. No earlier exact equivalent census identified in those reports. No claim of novelty, optimized U0, source-effective or family-uniform threshold, pole reconstruction, sparse-window inference, proof certification, Lean replay, new reusable method or graph promotion. Existing source-contract-cutset read for context, no code or derivation adopted. No further experiments: frozen terminal synthesis after exact independent review regardless of verdict.
