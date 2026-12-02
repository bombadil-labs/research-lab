# Balanced-cycle coverage stops; a common fixed point is the next target

Certifying only balanced cycles cannot make the cycle-matrix test cover a
fixed-density sharp graph at the recorded scales. Such a graph necessarily
has unbalanced cycles. This is a limitation of that sufficient coverage
recipe, not an obstruction to compatible roots: nonidentity cycle actions
may share a fixed point. We give exact congruences for that weaker, necessary
and sufficient condition.

This follows [CYCLE-COVERAGE](HEISENBERG-CYCLE-COVERAGE.md), pinned at
`5559869212e459ac550e57483a4f17a75e8895a3`. Its solvable-group theorem,
integer/modular coverage criteria and exact bucket compression remain valid.
The path count below adapts the distinct-label counting argument already
used in [QUADRATIC-RATIONALIZATION](QUADRATIC-RATIONALIZATION.md); it does not
use its phase or GRH hypotheses. The coset algebra is that of
[ROOTS](HEISENBERG-ROOTS.md) and [FLEXIBLE-ROOTS](HEISENBERG-FLEXIBLE-ROOTS.md).
Original and transitive attributions remain. Evidence is written contributor
mathematics awaiting assessment, not an experiment, formal build or novelty
claim.

**Follow-up:** [ANCHOR-COVERAGE](HEISENBERG-ANCHOR-COVERAGE.md) chooses
short witnesses at every vertex before selecting the lifting prime. It
retains near-all weighted mass in components with a unique full root
candidate, even after the prime-label cut changes connectivity. Whether
those candidates satisfy the other constraints remains unproved.

## Why balanced loops cannot supply full-rank coverage here

For an oriented edge D_q g_x=E_e D_p g_y gamma_e, assign the integer
prime-exponent vector e_p-e_q. Reversal negates it. Summing around a closed
walk defines a homomorphism from the integral cycle lattice to Z^M.
The walk is BALANCED exactly when this sum is zero, equivalently when
the products of its p and q labels are equal.

If balanced walks span the cycle lattice over Q, this homomorphism vanishes
on every cycle: Z^M is torsion-free. Therefore even the full-rank finite-index
relaxation in CYCLE-COVERAGE, when supplied ONLY balanced walks, requires
ALL graph cycles to be balanced. Integral or modular refinements cannot
repair a rational rank deficiency caused by this prime-exponent map.

For the compressed graph, give a member-to-extraction-bucket incidence
label gain 1/q_i and its reverse q_i. Give a fine-cell-to-member incidence
gain 1/r_i and its reverse r_i; its member-to-member gain is r_i/r_j,
as in the actual fine comparison. Thus hub expansion preserves the same
gain on base-vertex walks. Exact intra-bucket and intra-cell loops are
balanced. Full-rank coverage by balanced expanded loops still forces every
retained Q cycle to be balanced.

Here is a quantitative bound on how many Q edges this permits. Let Q be
a symmetric loopless labelled graph on N>=1 vertices with M>=1 prime
labels. Assume p!=q and at most one target y for each (x,p,q), as supplied
by sharp geometry and separation. Parallel edges with different labels
are allowed. Set

```text
k=ceil(log_2 N)+1.
If every cycle is balanced, then |Q|<16 k N M.            (1)
```

Here |Q| counts DIRECTED edges. To prove (1), first suppose an induced
subgraph has minimum outgoing labelled degree d>=8kM. Since d<=M^2,
M>=8k. From any starting vertex construct walks of length k using 2k
distinct prime labels. At step i, the 2i already used primes forbid at
most4iM outgoing choices: each prime forbids at most M choices in each
label position. At least d/2 choices remain, so there are at least
(d/2)^k such walks.

Global balance says that all walks from this start to a fixed endpoint
have the same rational product of label ratios. On a distinct-label walk
that ratio has a squarefree numerator and denominator with disjoint prime
sets of size k. Unique factorization fixes both unordered sets. There are
at most (k!)^2 ways to order them, and each ordered pair of sequences
determines at most one walk by deterministic labelled transitions. Thus

```text
N >= (d/2)^k/(k!)^2 >= (d/(2k^2))^k
  >= (4M/k)^k >=32^k,
```

contradicting N<2^k. Every induced subgraph therefore has a vertex of degree
below8kM. Delete such vertices successively. Each undirected labelled edge
is counted once, so there are fewer than8kNM of them, proving (1).

If the supplied graph has |Q|>=delta NM^2, any retained symmetric subgraph
whose cycles are all balanced has edge-retention fraction less than

```text
16k/(delta M).                                          (2)
```

In the recorded extraction regime, N<=2X, D^a<=P<=D^(1/10) for fixed a>0,
log D/log log X tends to infinity, and M is the full prime count in [P,2P].
The existing prime-count estimate M asymptotic to P/log P gives
M/log N tending to infinity. Hence (2) tends to zero at fixed delta.
This conclusion uses the actual deterministic geometric transitions, not
an abstract counterexample substituted for the original graph.

This STOPS the attempt to retain fixed Q density by spanning all cycles
using only the balanced certificates presently available. It does not
invalidate a balanced certificate, the general solvable-image criterion,
or a future certificate for an UNBALANCED loop. Nor does it prove that
actual root assignments fail. The same argument applies when extra fine
cell constraints are included: their presence cannot remove the necessary
restriction on the retained Q subgraph.

## Exact common-fixed-point equations

Fix an odd lifting prime t excluded from all labels. At each base vertex
use the canonical fiber representative

```text
h_v(w)=(B_v w,E_v w,G_v w+R_v binom(w,2)),
0<=B_v,E_v,G_v<t,             0<=R_v<t^2.
beta_v(w)=g_v(w/t)h_v(w/t) modulo Lambda.                 (3)
```

Write the integral right factor on an actual oriented edge as

```text
gamma_e(w)=(A+bw,C+ew,F+gw+r binom(w,2)),
A,b,C,e,F,g,r in Z.
```

All coefficients here are supplied by that edge's actual comparison. They
are not taken from a bounded left-factor catalog. The exact edge constraint
is D_p h_y H_t=gamma_e D_q h_x H_t. It is equivalent to the following four
congruences, with the two equations in (4) counted separately:

```text
p B_y-q B_x = b (mod t),
p E_y-q E_x = e (mod t).                                (4)

Delta_e=e+q E_x-p E_y,   an INTEGER multiple of t,

p^2 R_y-q^2 R_x
  = r+2bq E_x-2p B_y Delta_e (mod t^2),                  (5)

p G_y-q G_x+binom(p,2)R_y-binom(q,2)R_x
  = g+q E_x(A+b)-C(b+q B_x) (mod t).                    (6)
```

Canonical integer representatives of B_v,E_v in (3) must be used in
Delta_e and the right side of (5). Replacing them by arbitrary congruent
integers without changing the other coordinates is not a valid gauge
change. In particular, the carry term -2p B_y Delta_e need not vanish
modulo t^2. It records the nonnormal-coset interaction.

For a direct derivation, right-normalize gamma_e D_q h_x by its constant
value gamma_e(0)^(-1), an allowed element of H_t. The result has zero
constants and coefficients

```text
B'=b+qB_x,             E'=e+qE_x,
R'=r+q^2 R_x+2bqE_x,
G'=g+qG_x+binom(q,2)R_x+qE_x(A+b)-C(b+qB_x).
```

The comparison map D_p h_y has horizontal slopes pB_y,pE_y, quadratic
binomial coefficient p^2R_y and linear central coefficient
pG_y+binom(p,2)R_y. Its inverse times the normalized map has the central
correction -pB_y Delta_e w^2. Membership in H_t requires horizontal and
linear central coefficients divisible by t, and quadratic binomial
coefficient divisible by t^2. These give (4)--(6); the linear contribution
-pB_y Delta_e vanishes modulo t once (4) holds. The constant F cancels
in normalization. This proves both necessity and sufficiency.

## A finite decision procedure, and what it does not establish

On each connected component, solve the two affine linear systems (4) over
F_t. A spanning tree determines all B_v from B at its root, since every
p,q is nonzero modulo t; non-tree edges impose further linear equations.
Thus the B solution set is empty, a singleton or an affine line. The same
holds independently for E. There are at most t^2 horizontal assignments
per connected component, rather than independent choices at every vertex.

For each horizontal assignment, use canonical lifts in (3) and solve
(5)--(6) as an affine linear congruence system for
(R_v in Z/t^2 Z, G_v in Z/t Z). Concretely, introduce T_v=tG_v modulo t^2,
multiply (6) by t, and impose tT_v=0 modulo t^2. Together with (5), these
are one affine linear system modulo t^2 in R_v,T_v. The subgroup tT_v=0
consists precisely of multiples of t, and T_v determines G_v modulo t.
Integer linear congruence elimination therefore suffices; no approximation
or enumeration of the central fiber coordinates is needed. Feasibility for at
least one horizontal assignment is equivalent to a common fixed point for
all cycle permutations and hence to a simultaneous exact root assignment.
Every retained comparison keeps its original left factor and geometric
metadata. Fine cell-pair edges can be included with their actual factors.

The at-most-t^2 enumeration is a finite reduction, not an asymptotic
efficient-algorithm claim or a proof of feasibility. No actual Liouville
graph instance, right-factor coefficient table or experiment is supplied
here. In the compressed representation one may instead use its incidence
bijections; expanding them to the original pair constraints gives exactly
the same feasibility problem, with the corresponding larger edge list.

Nonidentity action alone is not a rejection test. For example, take any
supplied geometric graph and replace its polynomial maps, left factors
and right factors by the identity. The resulting polynomial comparisons
are valid, and B=E=G=R=0 solves (4)--(6) on the whole graph. Its cycle
maps can be nonidentity unit dilations, which all fix the identity coset.
This is an algebraic control, not a Liouville-correlated input or a claim
that every graph has such a cycle.

The next bounded task is to use the ACTUAL right factors and small-error
structure to establish feasibility of (4)--(6) on useful weighted mass,
or identify an explicit inconsistent congruence with a controlled repair
cost. First address the horizontal systems, then the central carry and
mod-t^2 equations. Do not infer solvability from density, solvability of
the permutation group, or the fact that each edge separately is a bijection.
No cycle-identity or full-rank claim is needed for this target.

Full nilsequence/U3 cancellation, quantitative RMS, full twisted M and
Chowla remain unresolved. Producing Liouville inputs retains GRH and earlier
contributor quadratic claims; the finite statements here are unconditional
under their explicit inputs. Other stopped depth and intersection recipes
remain stopped. No enlarged-interval correlations are inferred.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` derived the prime-gain
obstruction and distinct-label density bound; `/root/derivative_audit`
checked that bound and the coverage implications; `/root/derivative_check`
derived the explicit fixed-point equations and finite reduction. The
agents also checked each other's algebra. These are preparation contributors,
not independent lab reviewers. Requested assessment: (1)--(6), especially
the scope of the balanced-only stop and the central carry term. No canonical
lab state is changed.
