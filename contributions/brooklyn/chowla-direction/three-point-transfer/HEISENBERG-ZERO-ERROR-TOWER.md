# Exact relations admit arbitrary finite lifting height on one core

When every supplied left error is the identity, the full Heisenberg root
problem can be solved at the prescribed primes, not merely reduced to
unique candidates. One graph cut suffices for any finite sequence from a
specified small set of lifting primes, including repetitions. The retained
graph is unchanged through all lifts. This theorem does NOT apply to small
nonzero left errors, which are what the general extraction supplies.

**Follow-up:** [CONSTANT-ERROR-TOWER](HEISENBERG-CONSTANT-ERROR-TOWER.md)
extends the same one-core construction to every constant left error,
including errors that cannot be removed by a global gauge. The dependence
of the actual errors on the real variable remains unresolved.

The graph input is the GRH modular expansion and prescribed-prime core in
[PRESCRIBED-PRIME](HEISENBERG-PRESCRIBED-PRIME.md), pinned at
`808630554586e8238173f44c5e7cc37d49a5d01b`, based on Pilatte,
[arXiv:2604.26564v1, Lemma A.1](https://arxiv.org/html/2604.26564v1#A1.SS1).
The new algebra uses a nonresonant cycle and rational coefficients with
denominators coprime to the lifting prime. This is a written contributor
deduction, not a formal build, numerical experiment or novelty claim.
The cited expansion theorem is a dependency, not independently re-proved.

## One core for a specified set of primes

Use the geometry and GRH hypotheses of PRESCRIBED-PRIME: A is 1-separated
in[Y/10,10Y], N=|A|<=11Y, the full label set has M primes in[P,2P],
P>=1000, P^3<=Y, and P is sufficiently large polylogarithmically in Y.
The directed graph Q has at least delta NM^2 records on distinct vertices,
unique targets for(x,p,q), and |px-qy|<=P/10. Supply real polynomial maps
of coordinate degrees at most(1,1,2) with actual identities

```text
D_q g_x = D_p g_y gamma_e,        gamma_e in Lambda.       (1)
```

These hold for all real arguments; the left factor is EXACTLY identity.
Lambda is the group of integral polynomial maps from ROOTS, written in
coordinates as(A+Bw,C+Ew,F+Gw+R binom(w,2)) with integer coefficients.

Fix a nonempty finite set S of m distinct odd primes in[P,2P]. With the
uniform constants C_*,c from PRESCRIBED-PRIME, suppose

```text
b_t=P^(2-c)/M^2+1/(t-1),
tau > 2C_* max_(t in S) b_t,       tau+2m/M < delta.      (2)
```

Delete all records whose p or q belongs to S, costing at most2mNM.
Iteratively prune vertices of CURRENT incident record degree below tau M^2,
counting original directed records once. This costs at most tau NM^2.
The resulting nonempty graph Q_* satisfies

```text
|Q_*| >= |Q|-(tau+2m/M)NM^2,                             (3)
incident degree >=tau M^2 at each remaining vertex.
```

For EVERY t in S the same graph has zero homogeneous kernels for weights
one and two modulo t and weight two modulo t^2. Each component therefore
has a cycle whose label multiplier is neither1 nor-1 modulo t. Apply the
prescribed-prime proof separately for each t; no probabilistic union bound
or further cut is involved. These are properties of the graph and labels,
independent of the current polynomial representatives.

Taking S to be all M labels would delete every record and violates (2).
The small-set restriction must remain explicit.

## Normalize constants and use an exact cycle

Fix t in S and a connected component. Equation(1) at zero says that all
g_x(0) have the same right Gamma coset, Gamma=Z^3. Choose a=g_o(0) and
integer constants lambda_x=g_x(0)^(-1)a. Set

```text
f_x=a^(-1) g_x lambda_x,
gamma'_e=lambda_y^(-1) gamma_e lambda_x.                 (4)
```

Then f_x(0)=1 and D_q f_x=D_p f_y gamma'_e, with gamma'_e integral
and constant value1. Both transformations preserve horizontal slopes,
including the slopes of the integral edge factors.

At a root o choose a nonresonant cycle of Q_*. Compose its exact edge
identities using integer dilations; traversing an edge backwards uses
its inverse integral factor. The result is

```text
D_A f_o=D_B f_o gamma,
gamma(w)=(b w,e w,g w+r binom(w,2)),
t does not divide A B (A-B)(A+B),                        (5)
```

where A,B are products of edge labels. All composed right factors remain
integral. No small-error product estimate is needed because there are no
left errors. Write f_o(w)=(alpha w,zeta w,(L/2)w+(R/2)w^2).
Coordinate comparison gives

```text
(A-B)alpha=b,          (A-B)zeta=e,
(A-B)L=2g-r,
(A^2-B^2)R=r+2B alpha e.                               (6)
```

Let Z_(t) denote the rational numbers with denominator coprime to t.
The integer denominators in(6) are units in this ring. Thus alpha,zeta,L,R
belong to Z_(t). Since t is odd, the corresponding ordinary AND binomial
central coefficients do too. Unit-labelled tree edges propagate this
property to every f_x: solve an edge equation using D_(1/p) or D_(1/q)
and multiplication by an integral right factor.

No bound on cycle length, coefficient height or denominator size is used.
Exact equality is essential: an arbitrarily small real perturbation of
(6) does not imply rationality or membership in Z_(t).

## Choose integral corrections and lift all edges

For each f_x=(alpha_x w,zeta_x w,(L_x/2)w+(R_x/2)w^2), choose an integral
correction h_x(w)=(B_xw,E_xw,G_xw+H_x binom(w,2)) with

```text
B_x=-alpha_x modt,             E_x=-zeta_x modt,
H_x=-R_x-2alpha_x E_x modt^2,
2G_x-H_x=-L_x modt.                                    (7)
```

Reduction of a Z_(t) number modulo t or t^2 is well-defined. Choose
canonical B_x,E_x,G_x in[0,t), H_x in[0,t^2); the last choice is possible
because2 is a unit modulo t. The coefficients of f_x h_x are

```text
horizontal: alpha_x+B_x, zeta_x+E_x in t Z_(t),
ordinary central linear times2: L_x+2G_x-H_x in t Z_(t),
central quadratic times2: R_x+H_x+2alpha_x E_x in t^2 Z_(t).
```

Consequently beta_x=D_(1/t)(f_x h_x) has all binomial coefficients in
Z_(t). Its actual edge comparison is

```text
D_q beta_x=D_p beta_y D_(1/t)eta_e,
eta_e=(D_p h_y)^(-1) gamma'_e D_q h_x in Lambda.          (8)
```

The right factor in(8) has two coefficient descriptions. As a product of
the beta maps and their inverses, its binomial coefficients lie in Z_(t).
As D_(1/t) of an integral polynomial, they lie in Z[1/t]. For the only
parity-sensitive coefficient, dilation of G w+H binom(w,2) gives

```text
quadratic binomial coefficient H/t^2,
linear binomial coefficient G/t-H(t-1)/(2t^2).
```

The latter lies in Z[1/t] since t is odd. The coefficientwise intersection
Z_(t) cap Z[1/t] is Z. Hence D_(1/t)eta_e belongs to Lambda, and EVERY
record of Q_* lifts, with the identity left error retained literally.

Restore the original representatives by
beta_x^orig=a beta_x lambda_x^(-1). Then
D_t beta_x^orig=g_x(lambda_x h_x lambda_x^(-1)); the parenthesized
correction is integral. The new edge factor is
lambda_y[D_(1/t)eta_e]lambda_x^(-1), also integral. Conjugation by an
integer constant preserves horizontal B,E and changes only the central
linear correction. Canonical reduction preserves the same root class.

Any previously prescribed canonical horizontal solution on Q_* agrees
with (7): both solve the same equations, and their differences belong to
the zero homogeneous kernels. Thus the construction completes those
horizontal roots, rather than choosing an incompatible horizontal branch.

## Arbitrary finite height without repeated pruning

After a lift, the same Q_* has the same labels, normalized positions and
incident degrees, and all comparisons still have identity left errors.
Its unit cycles for every t in S remain available. Therefore apply the
same construction successively for ANY finite sequence t_1,...,t_H from S.
All records of Q_* survive every level, and the root identities compose.
Repetitions of a prime do not cost additional records.

The entire graph loss is the ONE-TIME amount in(3), not H times that
amount. At the recorded scales one may take tau=(logY)^(-11) and
m<=floor((logY)^10), giving tau+2m/M=o(1). A fixed finite S allows any
finite height on this same core, subject to(2). Physical centers and
comparison scales may be multiplied by the successive primes as usual;
no Liouville correlation on an enlarged interval is inferred.

The general extraction only provides a fixed small positive left-error
bound. It does not provide(1), and no operation removing those errors
on a large graph has been established. This theorem neither replaces
the supplied maps by an exact model nor proves a perturbative extension.
The remaining task is to control actual nonzero errors and candidate
rejections with a summable cost. No general Heisenberg lifting tower,
nilsequence/U3 cancellation, RMS, full M or Chowla follows here.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed the
exact-cycle localization and common-core iteration; `/root/derivative_check`
checked normalization, binomial coefficients, lattice intersection and
prescribed horizontals; `/root/derivative_audit` checked the ring argument,
gauge restoration and one-time loss. They are preparation contributors,
not independent lab reviewers. Original/transitive attribution remains
in the linked notes. Requested assessment: (1)--(8), especially the exact
zero-error hypothesis and the coefficient-ring intersection in(8).
