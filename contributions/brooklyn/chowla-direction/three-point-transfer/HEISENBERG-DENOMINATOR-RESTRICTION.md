# A one-time edge restriction bounds the horizontal denominator

For exact horizontal comparisons, a controlled one-time deletion of edges
makes the two horizontal slopes share a denominator bounded independently
of the large scale Y. This pays the denominator-size question in
[CENTRAL-ERROR-REDUCTION](HEISENBERG-CENTRAL-ERROR-REDUCTION.md), pinned at
`e5b812fff3c10e656034ac204c1f2b97b1f22e77`, on a further retained graph.
The denominator bound alone does not construct scalar roots. A final
corollary supplies a joint tower under the additional unit-error budget
and the previously recorded conditional scalar tower hypotheses.

**Follow-up:** [CENTRAL-ERROR-TOWER](HEISENBERG-CENTRAL-ERROR-TOWER.md)
removes D rho<=1 by auditing a common analytic error factor through the
scalar chain. It strengthens the initial precision requirement, while
retaining the same geometry and density estimates. Variable horizontal
error components remain outside that extension.

The inputs are the exact path-counting mechanism already written in
[QUADRATIC-DERIVATIVE](QUADRATIC-DERIVATIVE.md) and Pilatte's GRH
[Lemma A.1, arXiv:2604.26564v1](https://arxiv.org/html/2604.26564v1#A1.SS1).
We use the source with polynomially bounded moduli, unit colors and the
full prime supply. The argument below sums over denominator strata instead
of selecting just one connected component. This is written contributor
mathematics awaiting assessment, not a numerical experiment, formal build,
independent source-proof audit or novelty claim.

## Inputs and finite bound

Let A be nonempty and 1-separated in[Y/10,10Y], N=|A|<=11Y,
P>=1000, P^3<=Y and 0<delta<=1.
Let calP be ALL M primes in[P,2P]. The directed graph Q has records on
distinct vertices with |px-qy|<=P/10, no duplicate(x,y,p,q), and
|Q|>=delta NM^2. Supply real slopes alpha_x,zeta_x with exact relations

```text
q alpha_x-p alpha_y in Z,       q zeta_x-p zeta_y in Z    (1)
```

on every record. Constant horizontal components of the Heisenberg left
errors supply precisely (1), even when their central components vary.

Choose k>=1 integer, kappa>0 and F>=1 with

```text
k <= kappa M/8,
(kappa M^2/4)^k > (k!)^2 N,
Q_1=(2P)^(2k) <= Y^10.                                  (2)
```

Assume GRH and P>=(logY)^C_exp sufficiently large for Lemma A.1 with
moduli up to Y^10. Absorb the fixed unit-interval occupancy into constants
C>=1,c>0. Set

```text
epsilon=P^(2-c)/M^2,
L=floor(2F^2),       D=lcm(1,2,...,L),
eta=kappa+4 log(Q_1)/(M logP)+2C(epsilon+11/F).            (3)
```

There is a retained graph Q' on A' subset A such that

```text
|Q\Q'| <= eta NM^2,
D alpha_x, D zeta_x in Z for every x in A'.              (4)
```

All removed incident records are included in this cost, measured against
the ORIGINAL N. If eta<delta, the graph is nonempty. If P>L, D is coprime
to every possible lifting prime in[P,2P]. It depends on F, not on Y,
the representatives or the number of later successful lifts.

## Exact closed walks bound every vertex denominator

Prune vertices whose CURRENT incident record degree is below kappa M^2.
Charge each deleted record at its first removed endpoint. Total loss is
at most kappa NM^2.

Sharp geometry and P^3<=Y imply that distinct endpoints have at most one
ordered prime-label pair. Indeed their ratio is within1/Y of q/p; distinct
reduced prime ratios differ by at least1/(4P^2). A label pair p=q cannot
join distinct 1-separated vertices. The undirected union of the retained
records therefore has degree at least kappa M^2/2. Every traversal is an
original relation or its exact reverse, so (1) holds along it.

Count length-k walks for which the products of the p-labels and q-labels
are coprime. At a prefix of length i, at most2iM extensions introduce a
prime on both sides: each forbidden fixed label allows at most M neighbors.
By (2), at least kappa M^2/4 choices remain at every step. There are more
than (k!)^2 N such walks from EACH core vertex.

For a fixed endpoint and fixed product pair (R,S), there are at most
(k!)^2 walks: order the prime factors on each side, then use uniqueness
of the next vertex for each label pair. Hence two walks reach the same
endpoint with distinct coprime product pairs (R_1,S_1),(R_2,S_2).
Their ratios differ. Exact telescoping of (1) gives

```text
(S_1 R_2-S_2 R_1) alpha_x in Z,
(S_1 R_2-S_2 R_1) zeta_x in Z,
0 < |S_1 R_2-S_2 R_1| <= Q_1.                           (5)
```

Thus the reduced denominators r_x^(1),r_x^(2) of the two slopes exist,
and their JOINT least common multiple r_x divides the integer in (5).
In particular r_x<=Q_1. This uses exact comparisons; no large-precision
rational approximation or bound on the size of the slopes is required.

## Remove denominator-changing edges, then bound the tail

Delete every remaining record with a label dividing r_x at either endpoint.
At a fixed vertex there are at most logQ_1/logP such prime divisors.
For each such label, incoming and outgoing records with that label in
either position number at most4M. These are charges for that vertex's
own denominator, not a bound on all degree it loses from the other
endpoint's denominator. Summing the charges costs at most

```text
4NM log(Q_1)/logP.                                      (6)
```

On every remaining record, both labels are units for both endpoint
denominators. Equality of q alpha_x and p alpha_y modulo Z forces their
reduced denominators to agree; similarly for zeta. Consequently the strata
of EACH individual denominator are closed under all remaining records.

For one coordinate let A_r be the vertices with reduced denominator r,
and write their slopes as u_x/r modulo Z with gcd(u_x,r)=1. Inside A_r,
(1) gives q u_x=p u_y modulo r. The labels do not divide r. Since
r<=Q_1<=Y^10, Lemma A.1 bounds its remaining records by

```text
C[|A_r| P^(2-c)+|A_r|^2 M^2/(Y phi(r))].                (7)
```

Sum over r with phi(r)>F. Disjointness of the strata gives total at most
C[NP^(2-c)+N^2 M^2/(YF)], which is at most
C(epsilon+11/F)NM^2. Repeat for the second coordinate and take the union.
Because each stratum is closed AFTER (6), this counts all records incident
to a removed vertex, not just edges internal to a favorable subset.

Delete those high-totient vertices and all their remaining records.
The elementary bound phi(r)>=sqrt(r/2) implies that each surviving
individual denominator is at most2F^2, hence divides D in (3). For this
bound, each odd prime-power contributes at least1 to phi(r)/sqrt(r);
the only possible smaller factor is1/sqrt(2) from2^1. Adding the three
deletion costs proves (4).

## One-time cost and scalar consequences

Given a fixed target loss eta_0 in(0,delta), take kappa=eta_0/4,
F>=88C/eta_0 and require

```text
4 log(Q_1)/(M logP) <= eta_0/4,
2C epsilon <= eta_0/4.                                 (8)
```

Then eta<=eta_0. For example eta_0=delta/2 retains at least half the
original edge mass. The denominator D can be very large, but is explicitly
bounded by L! and depends only on the target loss and expansion constants.

At the recorded superpolylogarithmic prime scales, choose
k=ceil(2log(11Y)/logM). For fixed kappa, the conditions (2),(8), P>L and
Q_1<=Y^10 all hold eventually. Indeed logM dominates loglogY, k/M tends
to zero, and logQ_1 is at most(4+2/3+o(1))logY. No source estimate with
superpolynomial modulus is being used.

This restriction is paid ONCE. Apply it on a chosen fixed terminal domain
or before a joint tower; all losses are charged there. Whenever a successful
lift uses t in[P,2P], its canonical horizontal roots have slopes
(alpha_x+B_x)/t and (zeta_x+E_x)/t. Since D is coprime to t, and the
numerators vanish modulo t in Z_(t), D clears the new slopes as well.
No repeated denominator pruning is necessary.

On Q', CENTRAL-ERROR-REDUCTION therefore has the UNIFORM scalar derivative
budget D rho. If D rho<=1, its derivative bounds meet the unit scalar
budgets at the original comparison length. For other supplied rho, a
version of the scalar construction with this larger fixed budget still
needs checking. Choosing rho smaller is not free if extraction density
depends on rho; no such circular parameter choice is justified here.

## Conditional tower when D rho fits the unit budget

There is a useful corollary with explicit additional hypotheses. Suppose
the input consists of the actual Heisenberg maps and variable-central,
constant-horizontal errors of CENTRAL-ERROR-REDUCTION. Use physical centers
c_x=P ell x, comparison length ell and the actual anchors c_x/q. Assume
D rho<=1, ell>2, P>L and all finite hypotheses of [QUADRATIC-TOWER](QUADRATIC-TOWER.md),
including its full uniform sufficient prescription, with initial scalar
precision h_0=ell and density floor sigma=delta-eta>0. These are additional
input conditions, not consequences of (1)--(8).

Apply that scalar tower ONCE to phi_x=D Q_x on Q'. It supplies
T=floor((logY)^10) lifts, its own primes t_j in calP and nested graphs
G_j of density at least mu=(0.99/(176E_pos))sigma^2. Its vertex bound is
|A_j|>=mu Y/(2E_pos). The initial scalar R_1 comparison follows from
D rho<=1 and the supplied geometry. The entire earlier scalar chain is
a conditional dependency, not independently re-proved here.

The scalar R_1 lifts preserve the ACTUAL scaled central errors. To check
this, let h be the old precision and t the new prime. Subtract from the
new scalar phase difference an integer-valued polynomial witnessing R_1,
and then subtract the old actual error evaluated at w/t. Call the residual
R(w), using zero-constant representatives. Exact scalar root identities
give D_t R in L_c. At the common supplied anchor, its second derivative
and first derivative are bounded by (1+D rho)/(t h)^2 and
(1+D rho)/(t h), respectively. Its quadratic binomial coefficient is
an integer divided by t^2. If h>1+D rho, that integer vanishes; its
remaining slope is an integer divided by t, which likewise vanishes.
The constant is zero by normalization. Thus R=0, giving precisely the
literal comparison required by CENTRAL-ERROR-REDUCTION(6).

Since D is coprime to EVERY prime in calP, choose the exact canonical
horizontal roots at each scalar-selected t_j. Only the algebraic part of
CENTRAL-ERROR-REDUCTION is needed here: the bounded denominator supplies
the horizontal roots directly, without another unit-cycle core. Its same-prime reconstruction
then gives full Heisenberg roots on every G_j, without another edge cut.
D still clears the horizontal slopes, and D times the normalized central
coordinate represents the scalar phase modulo L_c, so the induction
continues. Each original error becomes E_e(w/(t_1...t_j)) literally.

This constructs a full joint tower for this subcase UNDER D rho<=1 and
the scalar finite hypotheses. It does not replace primes in a separately
prescribed horizontal tower, restart a positive-density first step at
each level, or infer correlations on enlarged physical intervals.

The next task is to accommodate a larger fixed scalar budget D rho without
a circular choice of extraction tolerance and density. One candidate is a
common analytic factor in the scalar Box budgets, leaving positional
geometry unchanged; every finite lemma and integer-uniqueness threshold
must be checked before using that extension. No such extension is asserted.
Variable horizontal errors, general Heisenberg lifting, nilsequence/U3
cancellation, RMS, full M and Chowla remain unresolved.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed the one-time
denominator-stratum restriction; `/root/derivative_check` checked the exact
walk bounds, joint denominator, summed GRH loss and conditional scalar
handoff; `/root/binary_transfer_audit` checked the graph counting and
incident-edge charging. These are preparation contributors,
not independent lab reviewers. Pilatte's path and expansion provenance and
the original/transitive contributors remain in the linked notes. Requested
assessment: (1)--(8), especially total incident-edge cost and uniformity
in Y, and the conditional tower's explicit D rho<=1 hypothesis.
