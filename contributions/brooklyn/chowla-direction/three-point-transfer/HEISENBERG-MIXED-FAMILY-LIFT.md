# One mixed family root preserves its members and denominator

A supplied two-anchor family with fine original horizontal errors and
separate larger intermediate and corrected-central budgets has one common
root retaining EVERY first-anchor error literally. The root keeps the same
rational horizontal denominator. Here the actual second-anchor identity
supplies rational compatibility exactly; no new mesh test is needed.

The second construction below supplies all the old pair comparisons from
two actual external-neighbor stars, with explicit budgets. It still assumes
those stars are supplied; it does not count them in an input graph.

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

This first construction assumes the old two-anchor comparisons. The next
construction supplies them from two external stars. Neither counts enough
families, reconciles different selected roots, or pays the internal tolerances
and graph losses of a full tower. The absence of a member/fiber loss is not
a positive-density theorem for the original graph.

## Two external neighbors supply the old comparisons

Let the members be (g_i,r_i), r_i in[P,2P], and let v,w be two external
polynomial maps with distinct prime labels p,q in[P,2P], P>=3. Supply

```text
D_p g_i=a_i D_(r_i)v alpha_i,
D_q g_i=b_i D_(r_i)w beta_i,      alpha_i,beta_i in Lambda. (9)
```

Here a_i,b_i denote actual ERROR maps, not the vertex constants used above.
Their source intervals are J/(p r_i), J/(q r_i), with derivative scales
equal to those lengths. Give all members and external maps positive
positions, centers with one common proportionality factor, and shared T,S
gauges as above. Supply the common drift V, rational parts cleared by the
same D, actual rational-slope matching on every star edge, normalized
intermediate vertex constants, and budgets (2) with epsilon,K,B on each
star edge. There is no requirement for a v-w edge, nor a bound on central
error values. Write x_v,x_w for the external positions.

Put B_pair=2B+2K(1+K). If

```text
4epsilon<1,
H_ij=L/(r_i r_j)>=1000P^2 max(1,B_pair) for all i,j,      (10)
```

then EVERY ordered member pair has an actual integral comparison

```text
D_(r_j)g_i=c_ij D_(r_i)g_j gamma_ij,   gamma_ij in Lambda,
c_ij(z)=a_i(r_j z/p) a_j(r_i z/p)^(-1).                  (11)
```

On J/(r_i r_j), the original and intermediate horizontal budgets are
2epsilon and 2K; the corrected-central budget is B_pair, with the actual
pair connection. The formula retains the entire first-star error product.
It also covers self-pairs and equal-label pairs; c_ii is the identity.

To prove this, put U=D_(r_j)g_i, W=D_(r_i)g_j. Eliminating the SAME external
map in the two p-star comparisons gives, in the actual noncommutative order,

```text
D_p U=[(D_(r_j)a_i)(D_(r_i)a_j)^(-1)] D_p W
                         [(D_(r_i)alpha_j)^(-1)D_(r_j)alpha_i]. (12)
```

There is an analogous q-identity. After pullback to J/(r_i r_j), each factor
matches its old interval and scale exactly. The shared external T gauge,
and then the shared external S gauge, cancel between the two factors.
No conjugation by an uncontrolled orbit is introduced. After S the error
horizontals are constant, so BCH adds only a constant to the central log.

The connection cost is not zero automatically. For the p-star let A_i,A_j
be the actual right horizontal constants of alpha_i,alpha_j and define

```text
h_i=(p/x_i-r_i/x_v)V,     h_j=(p/x_j-r_j/x_v)V,
d_i=(r_j/p)h_i,          d_j=(r_i/p)h_j.
```

The right constant in (12) is A_i-A_j. With the usual actual pair connection,
L_pair(A)=-(r_j/x_i+r_i/x_j)[A,V]/2, the pulled connection difference is
exactly

```text
Delta=(r_j L_i-r_i L_j)/p-L_pair(A_i-A_j)
     =([A_i,d_j]-[A_j,d_i])/2.                          (13)
```

In each star's actual horizontal value equation, the terms at its source
anchor are parallel to V, and hence disappear in these brackets. The
normalized vertex constants and native K bounds give
|d_i|,|d_j|<=K/H_ij and H_ij|Delta|<=2K(1+K). Thus the p-child's corrected
central budgets are bounded by B_pair. The q-child has the same estimate.
This derives the two child certificates directly from the stars.

Pair rational compatibility also follows from the stars, rather than being
assumed for the new complete family. The p-star gives

```text
p(r_j R_i-r_i R_j)
 =r_j(pR_i-r_iR_v)-r_i(pR_j-r_jR_v) in Z^2.
```

The q-star gives the q multiple integral. Bezout implies
r_jR_i-r_iR_j is integral, with no new denominator or mesh test. The actual
intermediate slope of (11) is (r_j/x_i-r_i/x_j)V. Consequently that rational
difference is the ACTUAL output right slope, as required in (1)--(2).

Finally apply the mixed reconstruction to (12) and its q counterpart.
Each original pulled horizontal bound is at most 2epsilon. Condition (10)
forces agreement of their horizontal errors and actual right constants,
then kills the central derivative discrepancies on the original lattice.
Adjust only the q-child's remaining integer central constant. The p-child
error remains literally (11), giving an integral gamma_ij. This argument
does not change any member map, so it works simultaneously for all ordered
pairs. In particular it has not selected a different representative per pair.

## From the two stars to one root

If the member family has two DISTINCT INTERNAL labels r_a,r_b, select those
members as the anchors for (1)--(8), using the complete comparisons (11).
The external p!=q condition alone does not guarantee such internal labels.
Other repeated labels are permitted. The family input budgets are
epsilon'=2epsilon, K'=2K, B'=B_pair, so its auxiliary central budget is

```text
B_star=2B_pair+2(2K)(1+2K)=4B+8K+12K^2.
```

In addition to (10), require 6epsilon<1 and
L/r_i>=1000P^2 max(1,B_star) for every member. A convenient sufficient
joint prescription for both the pair and root steps is

```text
6epsilon<1,       L>=4000P^4 max(1,B_star).               (14)
```

Indeed r_i r_j<=4P^2 and r_i<=2P; also B_star>=B_pair. The family theorem
then supplies one root exact at the selected first internal anchor and
retains c_ai(z/r_a) literally for every member. Its output budgets remain
2epsilon,2K,B_pair. B_star pays eligibility only; it is not the output
central error budget. The root retains the same D and all members.

This constructs the complete-family input and one root from TWO SUPPLIED
STARS. It does not count eligible stars, ensure two internal labels on
useful graph mass, or reconcile roots selected from different stars.
Repeated tolerance costs and all whole-tower graph budgets remain unpaid.
No general variable-error tower, nilsequence/U3 bound, quantitative RMS,
full twisted M or Chowla follows.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed using the
selected second-anchor identity to remove the denominator/mesh cost and
synthesized the statement; `/root/derivative_audit` checked the covariant
root, native-domain defect and simultaneous selection; `/root/derivative_check`
checked exact denominator preservation, member compatibility and integral
reconstruction. These are preparation contributors, not independent lab
reviewers. The same three contributors derived and checked the two-external-
neighbor construction (9)--(14), its actual right factors, connection defect,
pair rational compatibility and finite composition with the root theorem.
Earlier notes retain transitive attribution. Requested assessment: (1)--(14),
especially construction versus assumed certificates, same-denominator
preservation and supplied stars versus graph-wide availability. No canonical
lab state or assessment changes.
