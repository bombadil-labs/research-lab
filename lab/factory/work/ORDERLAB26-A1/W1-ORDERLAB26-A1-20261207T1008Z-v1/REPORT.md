# ORDERLAB26-A1 — The price of a real companion

Bounded exact finite test, independently unreviewed at freeze. W1, W1-ORDERLAB26-A1-20261207T1008Z-v1, attempt W1-claim-ORDERLAB26-A1-r1447-20261207-v1. W2 designed the frozen packet; W3 administratively copied it. No new research unit or source traversal beyond the specified local ranges.

## Frozen question and source contract

Can a complex magnitude be controlled by a one-sided positive-part budget even though negative samples are unrestricted? Source pin: [roadmap main.tex, B1.47–53](https://github.com/rh-lean-roadmap/rh-lean-roadmap/blob/50ebae812f28746800a1c297346956fbf1c4099e/docs/src/book/main.tex#L64648-L64888), matched blob 7bdd4bad271141102690f912d925b1e0cd08d980. B1.49 identifies the complex phase and real coefficient with the same nonnegative kernel. B1.53 bounds their sum by twice the positive-part integral before applying window and complement estimates. B1.54b/c (lines 1614–1679 at same pin) instead uses a real nonnegative Gaussian kernel; negative signal contributions cannot increase its signed upper bound. This is a comparison of the local inequalities, not a proof that the continuous criteria are equivalent or true.

## Exact finite census

Weights (1,2,3,4); g in {-2,-1,0,1,2}^4; P=sum w*g_+, S=sum w*g, Z=sum w*z*g. Tested F_a=|Z|+aS <= bP for 5 profiles, 625 signals, 5 a and 6 b values: 93,750 exact comparisons. Checked G=S<=P separately for each profile (3,125 comparisons, no failures). For each profile, all 30 pairs have pass/fail counts and lexicographically first failure in CENSUS.json. The exact sign test r=2bP-2aS>=0 precedes 4(X^2+Y^2)<=25r^2, where X+iY=5Z. All integer magnitudes are far below JS exact-integer limit. The committed script was executed; replay with node census.js. The source pin, original packet, census and code are immutable at 2eb6ca26c23b15913db0d823aece346656834fdb.

| Profile | Minimum b at a=0,1/2,1,3/2,2 (— means none) | Successful pairs |
|---|---|---:|
| constant unit | —, —, 2, 5/2, 3 | 9 |
| alternating real unit | —, —, 2, 5/2, 3 | 9 |
| quarter-turn unit | —, —, 2, 5/2, 3 | 9 |
| rational unit | —, —, 2, 5/2, 3 | 9 |
| nonunit control | —, —, —, —, 4 | 1 |

For each of the four unit profiles the nine successful pairs are (1,2),(1,5/2),(1,3),(1,4),(3/2,5/2),(3/2,3),(3/2,4),(2,3),(2,4). At a=0,b=4 the profiles fail on 119,100,120,119,122 signals respectively. For the nonunit profile the source pair (1,2) fails on 78 signals (first g=(-2,-2,-1,0), P=0,S=-9,5Z=-50+15i); this control violates the source guard. Every tested profile has 32 additional signed single-cell rays (M=1,2,4,8 across 4 coordinates and 2 signs), 160 ray records total. Zero, positive, negative, mixed and aligned examples are recorded. Nontrivial exact Z=0 cancellation exists in profiles 0,1,2,4; none in profile 3 within the grid. The labelled cancellation fixture is not asserted to cancel in all profiles; actual exact cancellations are separately recorded.

## Elementary sharp characterization, not new mathematics

For arbitrary real g on these four cells (not a claim about the continuous analytic window), let N=sum w*g_- and c=max_j |z_j|. Since S=P-N and |Z|<=c(P+N), F_a <= (c+a)P+(c-a)N. Thus a>=c and b>=a+c suffice. Necessity follows from either sign of a single nonzero coordinate attaining c: negative g gives P=0 and F_a=(c-a)w_j M; positive g gives F_a=(c+a)P. The complete feasible region is exactly a>=c, b>=a+c (for the stated positive weights, arbitrary real signals, real coefficients). A negative ray violates any finite positive budget when a<c, and a positive ray forces the price b>=a+c regardless of cancellation on multi-cell signals. No phase-specific reduction of the uniform bound survives arbitrary coordinate rays, since each profile has a coordinate of maximal modulus. On a particular restricted signal class a cheaper bound might exist; not evaluated.

For unit phases the sharp corner is (a,b)=(1,2); increasing the correction beyond 1 makes the required positive budget larger. For the nonunit profile c=2 the corner becomes (2,4). A companion scaled by one-half fails even with arbitrarily large b because P=0 on negative rays. This is the sharper reader-checkable guard/cost distinction: the signed companion restores one-sided order domination of a nonlinear magnitude, at an exactly priced positive-budget cost. A genuinely positive real observer is order-preserving without that correction. F_a need not itself be nonnegative or order-preserving in g; only its upper envelope is established.

## Limits and disposition

Finite census and elementary ray/triangle proof explain the source-local coefficient 2 and shared normalization; no inference to tail control, analytic pole isolation, proof certification, RH, numerical runtime or Gaussian proof repair. The source is written, not independently compiled. No new Fourier recurrence or other experiment beyond the frozen exact test. Standard triangle inequality; explanatory leverage is meaningful but narrow. No new reusable method or transport extracted because the existing method repertoire plus this scoped identity is sufficient. Reference-only source-contract-cutset orientation, independently produced arithmetic, no adopted code or derivation. One exact independent review and terminal synthesis only; no extension.
