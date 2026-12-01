# Sharp Heisenberg edge preservation from a supplied witness

Two roots exact at the same lifting prime preserve an old edge with its
left error unchanged, if a distinct prime supplies a compatible member
pair. The witness error is computed in the noncommutative order below.
For the actual initial-cluster windows, explicit extrapolation makes a
smaller FIXED extraction tolerance sufficient. This does not select the
member-pair witnesses needed for many edges simultaneously.

**Follow-up:** [HEISENBERG-COVERED-EDGES.md](HEISENBERG-COVERED-EDGES.md)
counts failures of such witnesses for the actual fixed initial clusters.
The remaining incidence gap is obtaining many edges whose two endpoints
are covered at one lifting label.

This continues [HEISENBERG-FAMILY-LIFT.md](HEISENBERG-FAMILY-LIFT.md) at
`cda821c94272b0992e56f3e246527229e5c34941` and uses
[HEISENBERG-ROOTS.md](HEISENBERG-ROOTS.md). The scalar supplied-witness
pattern is [QUADRATIC-EDGE-LIFT.md](QUADRATIC-EDGE-LIFT.md), with its
attribution to Pilatte [arXiv:2604.26564v1, Section 8.4](https://arxiv.org/html/2604.26564v1#S8.SS4).
Polynomial comparisons follow MRTTZ
[arXiv:2007.15644v3, Definition 4.9 and Appendix C](https://arxiv.org/html/2007.15644v3).
The calculation here is a contributor deduction, not an application of
commuting phase subtraction. No novelty or independent validation is claimed.

All local assertions are unconditional under their stated inputs. Producing
the Liouville input graph inherits GRH and the earlier contributor quadratic
claims. No near-all edge retention, propagated region, tower, full nilsequence/
U3 cancellation, quantitative RMS, full moment M or Chowla is established.

## Ordered witness identity

Use the standard Heisenberg polynomial group calP and its integral subgroup
Lambda. Let D_s g(z)=g(sz). All identities hold for every real z; all right
factors explicitly declared integral belong to Lambda. Let p,q,t,r be
positive integers with gcd(t,r)=1. Suppose

```text
D_t beta_x=g_x h_x,                 D_t beta_y=g_y h_y,
D_q g_x=E_0 D_p g_y Gamma_0,
D_r beta_x=a g_a A,                 D_r beta_y=b g_b B,
D_q g_a=F D_p g_b C,                                     (1)
h_x,h_y,Gamma_0,A,B,C in Lambda.
```

There is no requirement that p or q be distinct from other labels. Set
U=D_q beta_x and V=D_p beta_y. Commuting the argument dilations, without
commuting group factors, gives

```text
D_t U=E_0 D_t V [(D_p h_y)^(-1) Gamma_0 (D_q h_x)],
D_r U=E_r D_r V [(D_p B)^(-1) C (D_q A)],
E_r(z)=a(qz) F(z) b(pz)^(-1).                            (2)
```

For example D_r U=a(qz)F(z)g_b(pz)C(z)A(qz), whereas
D_r V=b(pz)g_b(pz)B(pz); substitution yields exactly (2).
All bracketed right factors remain in Lambda because p,q are integers.
No conjugation by g_a or g_b is estimated or discarded.

Let I be a common real interval containing three distinct multiples of tr.
Suppose both pulled-back errors

```text
E_0(x/t),             a(qx/r) F(x/r) b(px/r)^(-1)          (3)
```

have sup_I log-coordinate norm at most 1/4. HEISENBERG-ROOTS, applied
with dilation labels t,r to (2), then yields

```text
D_q beta_x(x)=E_0(x/t) D_p beta_y(x) eta(x), eta in Lambda. (4)
```

The two errors in (3) actually agree as polynomial maps. Thus (4) keeps
the old error LITERALLY: every derivative, asymmetric, anchored or zero
budget already proved for E_0(x/t) is retained. Bounds on the auxiliary
three-factor product are only eligibility conditions; they do not become
the error of the conclusion. No stronger H_Q membership for eta is claimed.

## Explicit handoff from the initial-cluster windows

We now verify common domains and sufficient smallness using actual window
geometry, rather than assuming the transported factors stay in their old
intervals. Use prime labels p,q,r,t in [P,2P], P>=2, r!=t, and

```text
d>0,    ell=d/P,    L=Pd=P^2 ell,
rho<=1/10000,       ell>=48P^2,
sigma=24rho+576rho^2.                                    (5)
```

There are two selected FAMILY-LIFT clusters with parent windows
J_x=[u_x,u_x+L), J_y=[u_y,u_y+L). Base starts c_x,c_y and member starts
c_a,c_b satisfy

```text
|t c_x-u_x|, |r c_a-u_x| <= L/4,
|t c_y-u_y|, |r c_b-u_y| <= L/4,
|p c_x-q c_y| <= L/10.                                  (6)
```

For each cluster CHOOSE its root using the occurrence with label t as the
first internal anchor. FAMILY-LIFT then provides the exact t-root equalities
in (1), and its fixed root has member errors a,b with log-C2 norm <=sigma
on J_x/r,J_y/r at scale L/r. An arbitrary previously selected root need
not be exact at t; changing that anchor is an actual root choice.

Supply the base and witness edges in (1), with errors E_0,F controlled
at scale ell on

```text
I_0=[c_x/q,c_x/q+ell),      I_ab=[c_a/q,c_a/q+ell),
||log E_0||_(ell,I_0)<=10rho,
||log F||_(ell,I_ab)<=10rho.                              (7)
```

The bound 10rho covers either directed input edges (9rho) or their reversals.
For reversal, the old and new interval starts differ by at most ell/10,
using |p c_a-q c_b|<=L/10 for the witness, or (6) for the base edge.
Quadratic Taylor extension costs at most 1+1/10+1/200=221/200, so
(221/200)9rho<10rho. The reversed left factor is the inverse of the old
one and its logarithm changes sign; there is no orbit conjugation.
Alternatively (7) can simply be supplied in the required orientation.

Take the lifted comparison interval and scale

```text
I=[t c_x/q,t c_x/q+t ell),           H=t ell.              (8)
```

The old error E_0(x/t) has its original normalized norm on I, exactly.
For the three auxiliary factors in (3), the following table gives their
old normalized argument range and the ratio of new to old derivative
scale. Normalization uses J_x/r for a, J_y/r for b, and I_ab for F.

| Factor on I | Old normalized argument range | Scale ratio, at most |
| --- | --- | --- |
| a(qx/r) | [-1/4,17/4] | 4 |
| b(px/r) | [-9/20,89/20] | 4 |
| F(x/r) | [-1/2,5/2] | 2 |

For a, the starting offset is (t c_x-u_x)/L and the interval length
ratio is qt/P^2. For b, the starting numerator is pt c_x/q-u_y;
its absolute value divided by L is at most

```text
|t c_y-u_y|/L + (t/q)|p c_x-q c_y|/L <=1/4+1/5=9/20.    (9)
```

Its length ratio is pt/P^2. For F, the starting offset is
(t c_x-r c_a)/(qr ell), bounded by L/(2qr ell)<=1/2, and its length
ratio is t/r<=2. These computations establish one COMMON physical I.

Each coordinate of a logarithm is a polynomial of degree at most two.
If its old normalized C2 bound is b_0, an evaluation at distance v from
the old interval costs at most (1+v+v^2/2)b_0 in value; first derivative
costs (1+v)b_0, and second derivative costs b_0, before the scale ratios.
Taylor expansion at an endpoint is valid by continuity. The table therefore
gives C2 bounds 17sigma,18sigma,50rho. We use the safer common bound
20sigma for each member factor, including b^(-1).

For three Heisenberg factors with log-C2 norms B_1,B_2,B_3, exact step-two
BCH and ||[X,Y]||_C2<=8||X||_C2||Y||_C2 give a product bound
sum B_i+4 sum_(i<j) B_i B_j. Hence the second error in (3) has norm at most

```text
40sigma+50rho+1600sigma^2+8000sigma rho
 <=1050rho+1200000rho^2 <=0.117<1/4.                     (10)
```

We used sigma<=25rho, valid under (5). The old error is <=10rho<1/4.
Finally H>=3tr is equivalent to ell>=3r, which follows from (5).
The half-open interval I therefore contains three multiples of tr.
All hypotheses for (4) are verified, with no unbounded-conjugation estimate.

The lifted physical starts c_x'=t c_x,c_y'=t c_y and length d'=td give
ell'=t ell, and |p c_x'-q c_y'|<=P d'/10. Thus both the sharp geometry
and the entire old error budget are preserved at the lifted scale.
This is a comparison of polynomial orbits; it supplies no Liouville
correlation on the enlarged intervals for beta_x or beta_y.

The previous allowance rho<=1/768 does not alone guarantee (10): inserting
that endpoint into this upper-bound certificate exceeds 1/4. This is a
failure of that sufficient certificate, not a counterexample at that rho.
The smaller fixed rho in (5) is permitted by extraction, with corresponding
fixed density and threshold costs. Already-extracted coarse data cannot be
retroactively declared to satisfy it. No scale-dependent shrinking tolerance
or growing-depth error bound is asserted.

## Control and remaining witness-selection obligation

The distinct witness label matters. Allow r=t and choose p coprime to t,
all base/member maps equal to the identity, beta_x=1 and
beta_y(z)=(z/t,0,0). Then D_t beta_y(z)=(z,0,0) is integral, all supplied
left errors in (1) can equal the identity, and every right factor can be
chosen integral. But D_p beta_y(z)=(pz/t,0,0) is not integer-valued.
Conclusion (4) with zero old error is false. Centers may all be zero and
ell arbitrarily large, so length does not repair the missing coprimality.
This is a local control, not an actual separated-graph counterexample.

FAMILY-LIFT supplies candidate lifting labels and initial clusters. It does
not ensure that an old edge (x,y,p,q), after fixing the two roots exact
at t, has some r!=t with occurrences (a,r),(b,r) in those particular
clusters AND a witness edge (a,b,p,q) in the required orientation. Merely
having many labels in each cluster does not establish that paired incidence.
Even a common label is insufficient without the member edge and fixed-root
comparisons. An auxiliary prime witnessing a DIAMONDS edge is a different
role from this replicated member label r; they must not be conflated.

The next bounded task is a coherent replication/exception estimate: specify
the finite occurrence families and fixed root choices, quantify which old
edges lack such a paired r, and establish a useful count or an obstruction.
Read QUADRATIC-REPLICATION, QUADRATIC-EXCEPTIONS and QUADRATIC-REGION-LIFT
as obligation templates only. If a larger compatible family must replace
an initial cluster, its common interval and error cost need a new proof.
In particular, the smallness in (10) does not automatically survive growing
propagation depth. Stop at that counting/compatibility statement before
iteration or a tower; do not infer near-all retention from the supplied-
witness lemma alone.

A failure of (2), the domains (8)--(9), the product bound (10), or the
application of common-grid rigidity would invalidate the stated implication.
Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` prepared the
statement and handoff; `/root/derivative_audit` checked factor orders and
root choices; `/root/derivative_check` checked transported domains, tolerance
costs and the witness-selection boundary. These are preparation contributors,
not independent lab reviewers. Earlier notes retain transitive attribution.
Requested lab assessment: (1)--(10), the distinct-label control and the
supplied-witness versus graph-retention distinction. No canonical lab state,
admission, approval or graph registration is changed.
