# One mixed family root preserves its members and denominator

A supplied two-anchor family with fine original horizontal errors and
separate larger intermediate and corrected-central budgets has one common
root retaining EVERY first-anchor error literally. The root keeps the same
rational horizontal denominator. Here the actual second-anchor identity
supplies rational compatibility exactly; no new mesh test is needed.

This extends the first, two-anchor part of
[FAMILY-LIFT](HEISENBERG-FAMILY-LIFT.md), using its exact fiber bijection
and the reconstruction in [MIXED-CLOSURE](HEISENBERG-MIXED-CLOSURE.md).
It supplies the local member certificates required by
[MIXED-EDGE-LIFT](HEISENBERG-MIXED-EDGE-LIFT.md), pinned at
`f26aae69e241da88bec438d277e8613df4ecfe70`, when these family inputs are
available. It does not construct the input family on a dense graph.

This is written contributor mathematics awaiting assessment, not an
experiment, compiled formal proof or novelty claim. Group/fiber conventions
retain the MRTTZ provenance in FAMILY-LIFT; the scalar strategy retains
its Pilatte/Walsh provenance there. The local statement needs no GRH.
Producing earlier arithmetic inputs retains their conditional dependencies.

## Supplied old comparisons and separate budgets

Use the standard Heisenberg polynomial group and integral subgroup Lambda.
A finite family has occurrences (g_i,r_i), r_i prime in[P,2P], P>=3.
Repeated labels are allowed. Choose two occurrences (g_a,p),(g_b,q), p!=q.
For every member i, with r=r_i, supply actual global identities

```text
D_q g_a=e_ab D_p g_b gamma_ab,
D_r g_a=e_ai D_p g_i gamma_ai,
D_r g_b=e_bi D_q g_i gamma_bi,      all gamma in Lambda.  (1)
```

Supply the comparisons for the anchors too; identity self-comparisons may
be used. Take one interval J of length L>0. The source intervals and
derivative scales for ab,ai,bi are respectively J/(pq), J/(pr), J/(qr)
and their lengths. No estimate at the distant origin is inferred.

Give each old occurrence a positive position x_i and a center c_i=kappa x_i,
with one kappa>0. Supply shared polynomial gauges T_i such that
f_i=T_i^(-1)g_i has horizontal slope R_i+V/x_i for one vector V, and
D R_i is integral for one positive integer D. On each actual comparison
in (1), the rational-slope difference equals its actual integral right
horizontal slope. Normalize the horizontal constants a_i of f_i into
[0,1)^2 by simultaneous integral right constants on f_i,g_i and their
right factors. The actual left errors are unchanged.

Apply the exact-common-drift S gauge of
[VALUE-TRANSPORT](HEISENBERG-VALUE-TRANSPORT.md)(4) using these constants,
drift slopes and centers. For an input D_u f_j=E D_v f_k gamma, write
A_e for its actual right horizontal constant and put

```text
L_e=-(u/x_j+v/x_k)[A_e,V]/2,
[a,b]=a_1 b_2-a_2 b_1.
```

Let hat Z_e be the central LOG coordinate of the error after S. All vector
bounds use the infinity norm. At each input's own source length l, supply
nonnegative budgets epsilon,K,B as follows:

```text
original horizontal C1 norm <=epsilon,
intermediate f-error horizontal C1 norm <=K,
l^2 |hat Z_e''|<=B,       l |hat Z_e'-L_e|<=B             (2)
```

throughout its source interval. C1 weights the first derivative by l.
K need not be small. There is no bound on original or gauged central values;
geometric terms are included in B. These are certificates on actual maps
and factors, not independent scalar-lattice labels.

Define B_aux=2B+2K(1+K), and assume

```text
3epsilon<1,
H_i=L/r_i >=1000P^2 max(1,B_aux)   for every member i.   (3)
```

## Conclusion and the actual selected root

There is ONE root beta with D_p beta=g_a h_p, h_p in Lambda, and for
every i an integral eta_i with

```text
D_(r_i) beta(w)=e_ai(w/p) g_i(w) eta_i(w).               (4)
```

Every first-anchor error is retained literally. At the new interval J/r_i
and scale H_i, the original horizontal, intermediate horizontal and
corrected-central budgets are respectively epsilon,K,B, with their actual
inherited connection. Any sharper first-anchor budget is retained as well.
There is no member deletion or fiber-size counting loss.

The root's intermediate horizontal slope is R_beta+V/X, X=p x_a, and
D R_beta is integral with the SAME D. It has center p c_a and covariant
gauges T_beta=D_(1/p)T_a and S_beta=D_(1/p)S_a. These assertions about the
gauges and rational slopes are proved below, not extra member inputs.

To select beta, put E(w)=e_ab(w/p). The exact fiber bijection in
FAMILY-LIFT(1) selects the unique root coset satisfying

```text
D_p beta=g_a h_p,       D_q beta=E g_b h_q,
h_p,h_q in Lambda.                                      (5)
```

It applies without an error-size assumption: D_p(E g_b) and D_q g_a
differ by an integral right factor by (1). Choose its representative with
h_p(0)=1 by an integral right constant. The chosen root coset does not
change. Equation (1) at zero and (5) then give h_q(0)=gamma_ab(0) exactly.
This selects beta once for the whole family, not again for each member.

## Exact rational compatibility and covariant gauges

Define f_beta=T_beta^(-1)beta. Then

```text
D_p f_beta=f_a h_p,
D_q f_beta=e_ab^f(w/p) f_b h_q,                         (6)
```

where e_ab^f is the ACTUAL intermediate error of the anchor comparison.
The second identity follows because its pulled gauge factors are exactly
T_a(qw/p)^(-1)e_ab(w/p)T_b(w). Also f_beta(0)=f_a(0).

The first equality in (6) gives R_beta=(R_a+n_p)/p for an integer vector
n_p and drift V/(p x_a). The known intermediate anchor-error slope is
(q/x_a-p/x_b)V, by the supplied actual rational split. Its pullback in (6)
therefore forces q R_beta-R_b to be the integer horizontal slope of h_q.
Consequently both Dp R_beta and Dq R_beta are integral. Bezout gives
D R_beta integral. Neither a mesh test nor coprimality of D with p or q
is needed. This uses the SELECTED second-anchor equality, beyond exact
p-rootness alone.

The root constant agrees with a_a and its center is p c_a. Substitution
into the explicit S formula therefore gives S_beta=D_(1/p)S_a exactly.
Both normalization stages commute with the actual anchor comparisons.

For a member, the two identities obtained from (1) and (5) are

```text
D_p(D_r beta)=e_ai D_p g_i (gamma_ai D_r h_p),
D_q(D_r beta)=[e_ab(rw/p)e_bi(w)] D_q g_i
                                      (gamma_bi D_r h_q).          (7)
```

Pull to J/r. The intermediate error slopes in both children are exactly
(r/(p x_a)-1/x_i)V: in the second they add and telescope. Thus both
p(rR_beta-R_i) and q(rR_beta-R_i) are integral, and coprimality gives
rR_beta-R_i integral. Member rational compatibility is derived from the
two actual children. No output member certificate was assumed.

## Pay the connection defect on the matching domains

On J/r, H=L/r, the two original pulled errors in (7) are
e_ai(w/p) and e_ab(rw/(pq))e_bi(w/q). Every factor matches its native
interval and derivative scale exactly. The sharp horizontal budgets are
epsilon,K; the loose horizontal budgets are at most 2epsilon,2K.
After the shared S gauges all horizontal error factors are constant, so
their BCH cross term contributes no central derivatives.

The sharp right constant is A_ai because h_p(0)=1. The loose right
constant is A_ab+A_bi because h_q(0)=gamma_ab(0). Put

```text
h_ab=(q/x_a-p/x_b)V,      h_bi=(r/x_b-q/x_i)V,
d_1=r h_ab/(pq),         d_2=h_bi/q.
```

Relative to its own target connection, the loose path's defect is exactly

```text
Delta= r L_ab/(pq)+L_bi/q
       +(r/(p x_a)+1/x_i)[A_ab+A_bi,V]/2
     =(-[A_ab,d_2]+[A_bi,d_1])/2.                       (8)
```

For each old factor the actual value equation expresses its right constant
as the difference of two normalized vertex constants minus its error value
at the source anchor, plus that anchor times its horizontal error slope.
All these slopes are parallel to V. The anchor terms therefore vanish
inside (8). Since |d_1|,|d_2|<=K/H by the exact scale matching,
H|Delta|<=2K(1+K). The loose corrected-central budgets are thus at most
B_aux in both derivative orders. The sharp child has its original B and
connection L_ai/p exactly by gauge covariance.

## Simultaneous reconstruction and scope

Apply MIXED-CLOSURE's asymmetric reconstruction to the ACTUAL children (7).
The original horizontal bound epsilon+2epsilon<1 forces their horizontal
errors to agree on the common pq grid and hence globally. Their actual
right constants then agree, so both corrected bounds use the same target
connection. The central difference has second derivative in (1/(p^2q^2))Z;
after it vanishes its first derivative lies in (1/(pq))Z. The two strict
integer tests with B+B_aux, and the required grid length, follow from (3).
Only the loose child's remaining integer central constant is adjusted.
Intersection of the two pulled integral lattices gives eta_i in Lambda
and preserves e_ai(w/p) in every coordinate, proving (4).

The fixed beta was already selected in (5); the reconstruction changes only
the right witness for each member. All members, including repeated labels,
therefore survive simultaneously. Covariance makes the intermediate and
twice-gauged output errors exactly the corresponding first-anchor errors
pulled back by p. Their budgets and target connection are unchanged.

This is one supplied family operation. It does not produce its old two-anchor
comparisons from external common neighbors, count enough families, reconcile
different selected roots, or pay the internal tolerances and graph losses of
a full tower. In particular the absence of a member/fiber loss here is not
a positive-density theorem for the original graph. No general variable-error
tower, nilsequence/U3 bound, quantitative RMS, full twisted M or Chowla follows.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed using the
selected second-anchor identity to remove the denominator/mesh cost and
synthesized the statement; `/root/derivative_audit` checked the covariant
root, native-domain defect and simultaneous selection; `/root/derivative_check`
checked exact denominator preservation, member compatibility and integral
reconstruction. These are preparation contributors, not independent lab
reviewers. Earlier notes retain transitive attribution. Requested assessment:
(1)--(8), especially construction versus assumed member certificates and
the same-denominator conclusion. No canonical lab state or assessment changes.
