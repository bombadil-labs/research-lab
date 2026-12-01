# A quantitative certificate for trivial root action around a cycle

A supplied balanced cycle of actual polynomial comparisons acts trivially
on EVERY root class when its ordered error product meets the explicit
domain and derivative test below. Common dilation factors are cancelled
before the test. Integer-valued coefficient rigidity improves the earlier
three-integer sampling condition, but it still imposes a length/error
budget. No assertion that enough graph cycles pass this test is made.

This continues [FLEXIBLE-ROOTS](HEISENBERG-FLEXIBLE-ROOTS.md), pinned at
`6dcf3f13498141234b4d830c22b0aa913f7ed041`. It uses its actual edge and
cell bijections, [ROOTS](HEISENBERG-ROOTS.md), and the actual domains in
[DOMAIN-SELECTION](HEISENBERG-DOMAIN-SELECTION.md). Their original and
transitive attributions remain. This is written contributor mathematics
awaiting assessment, not an experiment, formal build, independent
validation or novelty claim.

**Follow-up:** [CYCLE-COVERAGE](HEISENBERG-CYCLE-COVERAGE.md) identifies
the finite solvable group containing the actual root transports. Integer
cycle-lattice coverage, or its specified modular relaxation, suffices for
global compatibility; exact extraction buckets compress the residual
obligations. Coverage of that residual graph remains unproved.

## Ordered comparisons and primitive integer dilations

Supply a closed walk x_0,...,x_k=x_0, k>=2, with the SAME polynomial
map at the repeated endpoint. Each step, in its used orientation, gives

```text
D_(q_i)g_i=E_i D_(p_i)g_(i+1) gamma_i,   gamma_i in Lambda,
i=0,...,k-1.                                               (1)
```

All identities hold on R. Labels lie in [P,mP), m=1+theta,
0<theta<=1/100. The lifting prime t is excluded from ALL labels.
These can be actual Q^- edges or fine cell-pair transitions: a passage
through a cell in FLEXIBLE-ROOTS is equivalent to its supplied member
pair comparison. Bounds must be supplied in the orientation used;
reversal with an unverified new interval is not implicit.

Define

```text
A=product_i q_i,       B=product_i p_i,
K_i=(product_(j<i) p_j)(product_(j>i) q_j),
G=gcd(K_0,...,K_(k-1)),
a=A/G,   b=B/G,   kappa_i=K_i/G.                         (2)
```

G divides both A=q_0K_0 and B=p_(k-1)K_(k-1), so all displayed
quotients are positive integers. Ordered substitution gives

```text
D_a g_0 = E_cyc D_b g_0 Gamma_cyc,
E_cyc(z)=E_0(kappa_0 z)...E_(k-1)(kappa_(k-1)z),
Gamma_cyc(z)=gamma_(k-1)(kappa_(k-1)z)...gamma_0(kappa_0z)
            in Lambda.                                  (3)
```

Left factors occur in increasing path order; right factors in decreasing
order. No factors are commuted or conjugated away. One obtains (3)
first at dilations A,B,K_i, then substitutes z/G; integrality survives
because each quotient in (2) is an integer. Common clearing factors
are therefore not a legitimate source of extra length cost.

For example a two-edge reversal with labels (p,q),(q,p) has
K_0=K_1=p, G=p, a=b=q and kappa_0=kappa_1=1. Using pq instead of q
as the endpoint dilation would unnecessarily shrink the common interval.

## When geometry forces the products to balance

Suppose x_0>=Y>0 and each geometric defect
u_i=p_i x_i-q_i x_(i+1) has |u_i|<=c_g P. Telescoping gives

```text
(B-A)x_0=sum_i u_i (product_(j<i)q_j)(product_(j>i)p_j),
|B-A|Y <= k c_g m^(k-1) P^k.                             (4)
```

Thus Y>k c_g m^(k-1)P^k forces the integer B-A to vanish.
For sharp Q edges one may use c_g=1/10. With actual narrow-window
extraction metadata one has c_g=m^2theta. A fine cell pair of
root diameter P/2 has c_g=1/2; c_g=1 is safe for mixed paths.
Alternatively A=B can be checked directly from the labels without
assuming (4). The geometry test alone says nothing about E_cyc.

## One common interval and explicit error costs

Use c_i=d x_i, d=P ell. Put

```text
I=[c_0/a,c_0/a+h),          h=ell/kappa_0,
R_i=product_(j<i)(p_j/q_j),
delta_i=(R_i c_0-c_i)/(q_i ell),
lambda_i=kappa_i/kappa_0 <=m^i.                          (5)
```

On I the argument of E_i has starting offset delta_i from its natural
interval [c_i/q_i,c_i/q_i+ell), and scale ratio lambda_i. The expression
for lambda_i follows by cancelling q_0: it is a ratio of i numerator
and i denominator labels. In particular lambda_0=1.

For actual Q metadata, let alpha_i=(c_i/q_i-z_i)/ell in[0,theta)
and beta_i=(c_(i+1)/p_i-z_i)/ell in[0,theta). The supplied norm is
<=rho on [z_i-ell,z_i+2ell]. The recurrence for R_i c_0-c_i, using
u_i/q_i=(p_i/P)(alpha_i-beta_i), yields

```text
|delta_i| <= i theta m^i.                                (6)
```

The exact containment gate for that factor is
-1<=alpha_i+delta_i and alpha_i+delta_i+lambda_i<=2.
If k theta<=1/4, it holds for every factor: the lower endpoint is
at least -(1/4)exp(1/4)>-1, and the upper at most
1/100+(5/4)exp(1/4)<2. Each pulled factor then has log-C2 norm
at most m^(2i)rho<2rho, at the COMMON norm scale h.

Without that shortness assumption, polynomial Taylor extension from
the natural unit interval still gives the safe factor bound

```text
b_i=rho(1+i theta)^2 m^(2i).                             (7)
```

The distance to the old unit interval is at most
(1+i theta)m^i-1. Quadratic Taylor and the derivative scale ratios
bound all three norm components by (7). This is a cost, not a claim
that the original enlarged interval contains arbitrary long paths.

For mixed paths with only anchored bounds <=epsilon and geometric
defects <=CP, use instead |delta_i|<=C i m^(i-1) and

```text
b_i=epsilon(1+Ci)^2 m^(2i).                              (8)
```

This applies to the already supplied fine cell-pair comparisons with
their true tolerance, not an unproved upgrade of coarse cell pairs.
All these are explicit sufficient upper bounds for fixed input data.

Step-two BCH, with the same scaled C2 bracket estimate as REPLICATION,
now bounds the cycle factor on I by

```text
eta_cyc=sum_i b_i +4 sum_(i<j)b_i b_j.
If b_i<=b_*: eta_cyc<=k b_*+2k(k-1)b_*^2.               (9)
```

For example actual-metadata cycles with k theta<=1/4 and
rho<=1/(16k) allow b_*=2rho, giving eta_cyc<=5/32.
There is no power P^k in this normalized derivative estimate. The
remaining integer-clearing cost appears through h=ell/kappa_0.

## Integer-valued derivative rigidity

Assume A=B, so a=b in (3). If the computed bound satisfies

```text
eta_cyc<1,       eta_cyc*kappa_0^2 < ell^2,               (10)
```

then E_cyc is IDENTICALLY the identity polynomial map.

To prove this, write H=D_a g_0. Equation (3) gives
H^(-1)E_cyc H=Gamma_cyc^(-1) globally. Conjugation preserves the
horizontal coordinates. Hence the two horizontal log coordinates of
E_cyc are integer-valued affine polynomials on Z, so their slopes
are integers. Their magnitudes are bounded by eta_cyc/h<1, by (10).
They vanish; their integer constants vanish by the sup bound <1.
The zero-eta case is immediate.

The factor E_cyc is now globally central, so it equals
Gamma_cyc^(-1). Its central log coordinate is an integer-valued
quadratic on Z. Its second derivative is an integer (a second finite
difference) and has magnitude at most eta_cyc/h^2<1, hence vanishes.
The remaining integer slope and integer constant vanish in the same way.
This proves the claim even when I contains NO integer samples. All
integrality used here is global from (3), not inferred from local values.

A simpler sufficient alternative is eta_cyc<=1/4 and ell>=3kappa_0,
which permits the earlier three-integer argument. Test (10) is stronger.
In the short metadata example after (9), ell>=kappa_0 already suffices.
Neither test licenses discarding the clearing/length budget for arbitrary
growing cycles.

The strict derivative inequality matters. On I=[1/4,3/4], h=1/2,
the central map E(z)=(0,0,binom(z,2)) has scaled log-C2 norm
eta=1/4=h^2 and is nonzero. It satisfies the balanced integral loop
1=E Gamma with Gamma=E^(-1) in Lambda. This is a local rigidity
control, not an asserted realization as a sharp Q cycle. It refutes
replacing the strict inequality in (10) by equality in that local lemma.

## Consequence for actual root permutations and the remaining gap

Follow the actual edge/cell bijections around the closed walk, starting
at ANY beta_0 in F_t(g_0 Lambda), and let beta_k be the returned class.
The same ordered substitution as (3) gives

```text
D_a beta_0=E_cyc(./t) D_b beta_k Gamma'_cyc,
Gamma'_cyc in Lambda.                                   (11)
```

All kappa_i are integers, so integrality in this root-level identity
also survives primitive cancellation. Under balance and (10), it reduces
to equality of D_a beta_0 and D_a beta_k modulo Lambda. No prime factor
of a is t. The coprime fiber bijection therefore gives beta_k=beta_0
as root classes. The cycle permutation is identity on EVERY branch,
not merely on one conveniently selected root.

A concrete certified case is a SUPPLIED four-step Q cycle with labels
(p,q),(r,s),(q,p),(s,r), where p,q,r,s are distinct and exclude t.
Here A=B=pqrs, G=pr, (kappa_0,kappa_1,kappa_2,kappa_3)=(s,p,r,q),
and a=b=qs. If its actual metadata has theta<=1/100 and rho<=1/64,
the short-cycle bound gives eta_cyc<=5/32. The standing
ell>=48P^2 is more than sufficient for (10), since kappa_0=s<2P.
Its permutation is therefore identity. This example assumes all four
edges exist; it does not count such squares or assert that they generate
the cycles of the retained graph.

This certifies any SUPPLIED cycle meeting the tests. If a retained
constraint graph has a spanning tree whose every fundamental cycle
passes them (after expanding cell passages to actual pair comparisons),
then every root choice in a component extends throughout it. This is
a conditional statement: no such cycle family, its weighted coverage,
or a small-cost way to remove the remaining constraints has been proved.
Products can balance while the error/length test fails, and failure of
a sufficient test does not establish nontrivial holonomy.

The next obligation is cycle COVERAGE with the actual costs (4),(7)--(10),
or a weighted repair of the uncertified constraints that retains enough
graph edges, fine-cell pairs and degree. In particular, a short-cycle
certificate alone is not a cycle-space generation theorem. Account for
cell transitions, primitive denominators, and path lengths in a proposed
basis before making a growing-height or near-all-retention claim.
The previous PATH-BUDGET intersection certificate and other stopped
depth prescriptions are not reopened by this local cycle test.

Full nilsequence/U3 cancellation, quantitative RMS, full twisted M and
Chowla remain unresolved. Liouville inputs retain GRH and the prior
contributor quadratic-claim dependencies. No correlations on enlarged
parent intervals are asserted.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the
cycle/domain/coverage interface; `/root/derivative_audit` derived the
ordered identity, primitive cancellation and norm bounds;
`/root/derivative_check` derived geometric balance and the derivative
rigidity improvement. Both checked the rigidity and its scope. They are
preparation contributors, not independent lab reviewers. Requested
assessment: (2)--(11), strictness of the local test, and the distinction
between cycle certification and coverage. No canonical lab state changes.
