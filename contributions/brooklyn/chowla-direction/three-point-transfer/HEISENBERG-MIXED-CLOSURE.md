# One two-path closure with separate horizontal and central budgets

Fine horizontal provenance can be retained through one actual two-path
closure even when the full error after a shared gauge is not small.
The central connection defect has a paid bound: its apparent distant-anchor
terms vanish because the intermediate horizontal error slopes are parallel.
This extends the local input class of
[REPLICATION](HEISENBERG-REPLICATION.md)(5)--(6); it does not establish a
whole tower, reusable cluster construction or a Chowla estimate.

**Follow-up:** [MIXED-EDGE-LIFT](HEISENBERG-MIXED-EDGE-LIFT.md) preserves
the sharp original error literally in the asymmetric supplied-witness
diagram, with a paid rational-mesh test and auxiliary connection bound.
Mixed member construction and graph retention remain separate obligations.

This is written contributor mathematics awaiting lab assessment, not an
experiment, compiled formal proof or novelty claim. The group conventions,
common-grid argument and polynomial lattice are those of
[ROOTS](HEISENBERG-ROOTS.md), with its MRTTZ provenance. The derivative
integer tests follow the elementary mechanism in
[QUADRATIC-RELATIONS](QUADRATIC-RELATIONS.md), retaining its Pilatte/Walsh
attribution. No GRH is needed for this supplied local diagram; constructing
the earlier arithmetic inputs retains their stated conditional dependencies.

## Four actual inputs and two distinct error budgets

Use the standard matrix Heisenberg group and integral polynomial subgroup
Lambda of ROOTS(1). Let C>=1, P>=3, and r,s,t_1,t_2 be primes in[P,2P],
with t_1!=t_2. Only the two intermediate labels must be distinct.
Positions x,y_1,y_2,z are positive, with physical centers c_v=P H v.
For each j supply actual identities

```text
D_(t_j) g_x = a_j D_r g_(y_j) alpha_j,
D_s g_(y_j) = b_j D_(t_j) g_z beta_j,
alpha_j,beta_j in Lambda,                              (1)
|r c_x-t_j c_(y_j)|<=C P^2 H,
|t_j c_(y_j)-s c_z|<=C P^2 H.
```

The respective source intervals are [c_x/t_j,c_x/t_j+H] and
[c_(y_j)/s,c_(y_j)/s+H]. On them the ORIGINAL horizontal log-errors
have C1 norm at most epsilon, where C1 means the maximum of the value
and H times its derivative, using the infinity norm on vectors.
There is no assumption on original central values or full original norm.

Supply shared polynomial vertex gauges T_v with f_v=T_v^(-1)g_v.
The intermediate identities have the SAME right factors and actual errors
A_j=(D_(t_j)T_x)^(-1)a_j D_r T_(y_j) and
B_j=(D_s T_(y_j))^(-1)b_j D_(t_j)T_z. Assume their horizontal C1 norms
on the same source intervals are at most K, with K>=0 not necessarily small.
Suppose the horizontal slopes of f_v are R_v+V/v for one vector V, and
the differences of R_v on each input equal its actual integral right slope.
These are supplied hypotheses, as in
[DRIFT-NORMALIZATION](HEISENBERG-DRIFT-NORMALIZATION.md), not conclusions
from fine original errors. Its residual gauge is a possible T; the present
lemma does not assume that its generally larger K is epsilon.

Normalize the horizontal constants a_v of f_v into[0,1)^2 by integral
right constants, making the same change to g_v and all actual right factors.
Original and intermediate errors are unchanged. Use these fixed normalized
representatives throughout.
The simultaneous right normalizations can be undone with integral right
factors and unchanged errors. Apply the exact-common-drift
gauge S_v from [VALUE-TRANSPORT](HEISENBERG-VALUE-TRANSPORT.md)(4), with
U_v=V/v, to obtain hat f_v=S_v^(-1)f_v. Its errors hat E have constant
horizontal components. For an edge D_q f_u=E D_p f_v gamma with actual
right horizontal constant A_e, put

```text
L_e=-(q/u+p/v)[A_e,V]/2,    [a,b]=a_1 b_2-a_2 b_1.
```

Write hat Z_e for the central LOG coordinate of hat E. Supply the
corrected derivative bounds, on each entire source interval,

```text
H^2 |hat Z_e''|<=B,       H |hat Z_e'-L_e|<=B,   B>=0.   (2)
```

In DRIFT-NORMALIZATION(8)--(9), the geometric term is included in this
corrected budget. An anchor-only derivative bound can first be extended
to the interval by its second-derivative bound. No bound on hat Z_e itself
is assumed, and no independently assigned scalar witnesses replace (1).

## Finite conclusion

Define

```text
R_h=16 C^2 epsilon,       K_out=16 C^2 K,
B_out=16 C^2 B+4K(1+K).
Assume 2R_h<1,     H>=1000 P^2 max(1,B_out).             (3)
```

Then there is an actual comparison

```text
D_s g_x=E_out D_r g_z gamma_out,     gamma_out in Lambda, (4)
|r c_x-s c_z|<=2C P^2 H.
```

On I=[c_x/s,c_x/s+H], its original horizontal C1 norm is at most R_h.
The corresponding f-error has horizontal C1 norm at most K_out. After
the SAME endpoint S gauges its central log satisfies (2) with B_out
and the actual target connection

```text
L_out=-(s/x+r/z)[A_out,V]/2.                            (5)
```

Here A_out is the common pulled right horizontal constant selected by
the two paths. The output inherits that connection; it does not freely
choose a new real twist. No output central-value bound is claimed.

## Composition pays the connection defect

Write t=t_j and suppress j. The ordered original composition is

```text
D_t(D_s g_x)=(D_s a)(D_r b) D_t(D_r g_z)
                                      (D_r beta)(D_s alpha).       (6)
```

Pull back by t to I. Its error factors are a(sw/t), b(rw/t).
Their scale ratios are at most two. The first starts at its old anchor;
the second starts within C old interval lengths, by (1). Each horizontal
C1 norm is at most 8C^2 times its input bound. Horizontal projection is
additive, so (6) has bounds R_h and K_out for g and f respectively.
The same domain calculation, using affine first derivatives and constant
second derivatives, bounds the sum of the pulled corrected central errors
by 16C^2 B in both weighted derivative orders.

It remains to compare the composed connection to (5). Denote the two
right horizontal constants by A_1,A_2, and the intermediate f-error
horizontal slopes by

```text
h_1=(t/x-r/y)V,           h_2=(s/y-t/z)V.
```

The composed right constant is A_1+A_2. Direct subtraction gives

```text
DeltaL=(s L_1+r L_2)/t-L_out(A_1+A_2)
      =-r[A_1,h_2]/(2t)+s[A_2,h_1]/(2t).                (7)
```

Let H_i(u_i) be the horizontal value of the corresponding intermediate
error at its own source anchor. Its actual value equation gives
A_i=a_source-a_target-H_i(u_i)+u_i h_i. Since h_1,h_2 are parallel,
the terms involving either distant anchor disappear in (7). The normalized
vertex constants and intermediate C1 bounds imply

```text
|[A_1,h_2]|, |[A_2,h_1]| <= 2(1+K)K/H,
H |DeltaL|<=4K(1+K).                                    (8)
```

After the S gauges, horizontal error factors are constant. Their BCH
cross term is therefore constant too, contributing no central derivative.
Thus the actual pulled child central error, minus its OWN target connection
L_out(A_1+A_2), has the bounds B_out in (3). This derives the needed
two child certificates from the four leg certificates.

## Recover an integral output while retaining original horizontal error

For U=D_s g_x, W=D_r g_z, write the two pulled identities as
U=e_j W eta_j, where eta_j belongs to K_(t_j)=D_(1/t_j)Lambda.
The interval I contains at least two multiples of t_1 t_2 by (3).
At each such point the right factors are integral. Conjugation preserves
horizontal coordinates, so the horizontal difference between e_1 and e_2
is integral and has magnitude at most 2R_h<1. It is zero. Those horizontal
coordinates are affine, hence they agree identically. Their right horizontal
polynomials also agree. Coprimality makes this common affine polynomial
integral: its slope is simultaneously an integer divided by t_1 and by t_2.
In particular the two constants A_1+A_2 agree, so their target L_out agrees.

The relative error is now CENTRAL. Shared endpoint T and S gauges preserve
that relative central error exactly, regardless of their sizes. For the
twice-gauged pulled errors, let z(w) be their central log difference.
The actual right-factor identity implies

```text
z(0) in Z,                 z'' in (1/(t_1^2 t_2^2)) Z.
```

Its second derivative has magnitude at most 2B_out/H^2, which is strictly
less than 1/(t_1^2 t_2^2) by (3); thus z''=0. Once it vanishes, the
binomial lattice and oddness of the primes give
z' in (1/(t_1 t_2))Z. Indeed equality of the divided top coefficients
forces their common value to be integral; the remaining half-integer
terms differ by that integer times (t_1-t_2)/2, an integer. The common
connection cancels, so |z'|<=2B_out/H<1/(t_1 t_2) and z'=0.

The remaining difference z is an integer constant. Absorb it into one
child's integral CENTRAL right constant, making the full pulled errors
equal without changing any horizontal or central derivative bound.
Cancellation makes the adjusted eta_j equal. ROOTS' exact intersection
K_(t_1) intersect K_(t_2)=Lambda gives gamma_out in (4).
Its horizontal error is literally either original pulled horizontal error;
its corrected central derivatives are likewise inherited. No D-cleared
scalar witness has to be lifted back to an assumed Heisenberg factor.
The target positional estimate follows by eliminating y in (1).

## Remaining obligation and assessment

This supplies an output horizontal certificate as well as a central one.
It avoids the prime-sized carry in DIAMOND-CARRY because the original
horizontal smallness in (3) forces the two right constants to agree.
It also permits large central values and intermediate K, outside the
full-small-error hypothesis of the earlier ROOTS/REPLICATION use.

However epsilon grows by a C-dependent factor, K may grow, and the central
budget pays K(1+K). Nothing here pays repeated operations, constructs
compatible roots, supplies four-leg witnesses on sufficient mass, or proves
a general variable-error tower. Fixed original extraction tolerance and
the whole-tower mass budget remain separate. No nilsequence/U3 bound,
quantitative RMS, full twisted M or Chowla follows.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root/derivative_audit`
derived the paid connection defect; `/root/derivative_check` checked its
signs and the central lattice reconstruction; `/root` separated original
and intermediate budgets and synthesized the finite statement. These are
preparation contributors, not independent lab reviewers. Earlier notes
retain transitive attribution. Requested assessment: (1)--(8), actual
factor reconstruction, budget separation and the one-operation limitation.
No canonical lab state, admission or assessment is changed.
