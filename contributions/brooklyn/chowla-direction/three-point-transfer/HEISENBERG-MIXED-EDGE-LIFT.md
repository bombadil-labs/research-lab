# A mixed edge lift retains the sharp error literally

The mixed two-prime argument can preserve the sharp original error through
one supplied edge lift, without multiplying that error by the auxiliary
witness budget. The actual three-factor witness has a controlled connection
defect, and a finite rational-mesh test supplies the parallel member slopes
needed for that estimate. Exact rootness alone would not supply them.

**Follow-up:** [MIXED-FAMILY-LIFT](HEISENBERG-MIXED-FAMILY-LIFT.md)
constructs one root and its member certificates from supplied mixed
two-anchor comparisons. Its selected second-anchor equality keeps the
same rational denominator exactly and removes the need for a member mesh
test in that construction. Producing the old family inputs remains separate.

This is a conditional written local argument, not a construction of roots
or witnesses on a dense graph. It continues
[MIXED-CLOSURE](HEISENBERG-MIXED-CLOSURE.md), pinned at
`20a906ad09561b07a02c2beff898b033c83cd989`, using the actual ordered diagram
and initial-cluster windows of [EDGE-LIFT](HEISENBERG-EDGE-LIFT.md).
It retains the MRTTZ/Pilatte/Walsh provenance there and in
[QUADRATIC-EDGE-LIFT](QUADRATIC-EDGE-LIFT.md). No experiment, compiled
formal proof, novelty or independent lab assessment is claimed.

## Actual diagram, windows and gauges

Use the standard Heisenberg polynomial group and integral subgroup Lambda.
Let p,q,r,t be primes in[P,2P], P>=3, r!=t. Take positive positions
x,y,a,b in[Y/10,10Y], centers c_v=P ell v, and L=P^2 ell. Supply

```text
D_t beta_x=g_x h_x,             D_t beta_y=g_y h_y,
D_q g_x=E_0 D_p g_y Gamma_0,
D_r beta_x=e_a g_a A,           D_r beta_y=e_b g_b B,
D_q g_a=F D_p g_b C,
h_x,h_y,Gamma_0,A,B,C in Lambda.                         (1)
```

All identities are global polynomial identities. Supply parent windows
J_x=[u_x,u_x+L], J_y=[u_y,u_y+L] satisfying

```text
|t c_x-u_x|, |r c_a-u_x| <= L/4,
|t c_y-u_y|, |r c_b-u_y| <= L/4,
|p c_x-q c_y|<=L/10.                                    (2)
```

The source intervals/scales are I_0=[c_x/q,c_x/q+ell] at ell for E_0,
I_ab=[c_a/q,c_a/q+ell] at ell for F, and J_x/r,J_y/r at L/r for
the two member errors. Endpoints are harmless by continuity.

Supply shared vertex gauges T_v for the four old maps, so f_v=T_v^(-1)g_v
has horizontal slope R_v+V/v. A positive integer D clears all four R_v.
On the old edge and the witness edge, the rational differences equal the
actual integral right slopes. Normalize the horizontal constants of f_v
into[0,1)^2 by simultaneous integral right constants on f_v and g_v.
This changes right factors but leaves every actual left error unchanged.

Choose representatives of the supplied root cosets with h_x(0)=h_y(0)=1
by multiplying each beta on the right by its old h(0)^(-1). Member left
errors are unchanged. Define

```text
T_(beta_x)=D_(1/t)T_x,       T_(beta_y)=D_(1/t)T_y,
f_(beta_x)=T_(beta_x)^(-1)beta_x,  and similarly at y.
```

Then D_t f_(beta_x)=f_x h_x, f_(beta_x)(0)=f_x(0), and its slope is
R_(beta_x)+V/(tx), with R_(beta_x)=(R_x+n_x)/t for an integer vector n_x.
Use effective root positions X=tx, Yroot=ty, and centers t c_x,t c_y.
All four maps in the auxiliary chain now use the SAME V, with positions
X,a,b,Yroot and their own rational parts.

Apply VALUE-TRANSPORT's exact-common-drift gauge S to each intermediate
map, using these constants, slopes and centers. Its formula gives exactly

```text
S_(beta_x)=D_(1/t)S_x,       S_(beta_y)=D_(1/t)S_y.        (3)
```

Thus both normalization stages commute with the sharp root comparison;
their covariance is derived, not assumed independently for the two children.

## Separate inputs and a finite member-compatibility test

All vector absolute values use the infinity norm. Horizontal norms are C1
with the stated interval length as derivative weight. All error budgets are
nonnegative. The ORIGINAL error E_0 has horizontal norm at most epsilon_0;
e_a,e_b,F have original horizontal norms at most epsilon_1. Their central
values need no bound. The intermediate errors of f on the two member
comparisons and witness comparison have horizontal norms at most K, K>=0.

The member rational differences have not yet been asserted integral. For
example, if B_a is the actual horizontal slope of the integral factor A,

```text
delta_a=r R_(beta_x)-R_a-B_a in (1/(Dt)) Z^2.
```

Its actual intermediate error slope is delta_a+(r/(tx)-1/a)V. From (2),
|tx-ra|<=P/2 and x,a>=Y/10, so

```text
|delta_a| <= 2K/(P ell)+50|V|/Y^2.
Assume Dt[2K/(P ell)+50|V|/Y^2]<1.                      (4)
```

The strict lattice test forces delta_a=0, and likewise delta_b=0.
Consequently the three intermediate horizontal error slopes are parallel
to V. Condition (4) is additional to exact rootness. It can instead be
replaced by the two exact member rational-slope identities, if independently
supplied. No asymptotic availability of (4) is asserted here.

For any actual comparison D_u f_i=E D_v f_j gamma in this diagram, define

```text
L_e=-(u/position_i+v/position_j)[A_e,V]/2,
```

where A_e is its actual right horizontal constant. Let hat Z_e be the
central LOG coordinate after the S gauges. At the relevant source scale l,
supply corrected derivative bounds l^2|hat Z_e''|<=B and
l|hat Z_e'-L_e|<=B throughout the interval for each member and witness.
For the old sharp edge supply the same bounds with B_0 at scale ell.
Geometric terms are included in these budgets, as in MIXED-CLOSURE;
there is no bound on the gauged central values. These are bounds on ACTUAL
maps, not independently chosen scalar-lattice representatives.

Put

```text
H=t ell,             I=[t c_x/q,t c_x/q+H],
R_aux=60epsilon_1,    B_aux=60B+20K(1+K).
Assume epsilon_0+R_aux<1,
H>=1000P^2 max(1,B_0,B_aux).                             (5)
```

## Derive the auxiliary certificate

Set U=D_q beta_x, W=D_p beta_y. The actual ordered identities are

```text
D_t U=E_0 D_t W [(D_p h_y)^(-1)Gamma_0 D_q h_x],
D_r U=(D_q e_a)F(D_p e_b)^(-1) D_r W
                                      [(D_p B)^(-1)C D_q A].       (6)
```

On I the pulled auxiliary factors are e_a(qw/r), F(w/r), e_b(pw/r)^(-1).
EDGE-LIFT's window calculation gives respectively normalized ranges
[-1/4,17/4], [-1/2,5/2], [-9/20,89/20], with scale ratios at most 4,2,4.
Each pulled horizontal C1 norm is at most 20 times its source budget.
For central derivatives the same bound follows by affine extrapolation of
the corrected first derivative and constant second derivative. This pays
R_aux and the initial 60B, but still requires the connection calculation.

Write A_a,A_F,A_b for the actual right horizontal constants in A,C,B.
The auxiliary target constant is A_a+A_F-A_b. Let

```text
h_a=(r/X-1/a)V,       h_b=(r/Yroot-1/b)V,
h_F=(q/a-p/b)V.
```

The three pulled connections differ from the target connection by exactly

```text
Delta=(q L_a+L_F-p L_b)/r-L_target(A_a+A_F-A_b)
 = {-[A_a,h_F-p h_b]+[A_F,q h_a+p h_b]
                         -[A_b,q h_a+h_F]}/(2r).        (7)
```

Each actual value equation is A_i=a_source-a_target-H_i(u_i)+u_i h_i.
By (4) all h_i are parallel, so every distant-anchor term cancels inside
the brackets of (7). Normalized constants and native-scale K bounds give
|h_a|,|h_b|<=rK/L and |h_F|<=K/ell. Therefore

```text
H|Delta| <= 2K(1+K)[t/r+t(p+q)/P^2]
         <=20K(1+K).                                    (8)
```

After the S gauges all three horizontal errors are constant. Their BCH
cross terms therefore have no central derivatives. Equations (7)--(8)
finish the actual auxiliary bound B_aux in (5), with its own target
connection. No connection agreement with the sharp child was assumed.

## Sharp inheritance and scope

The sharp pulled error is E_0(w/t); its original horizontal bound is
epsilon_0 on I exactly. Equation (3) also gives its old corrected-central
budgets B_0 exactly, with connection L_0/t: the normalized root corrections
have zero horizontal constants. Apply the asymmetric version of the
MIXED-CLOSURE reconstruction proof to (6). The sum epsilon_0+R_aux<1
forces equal pulled horizontal errors on the common tr grid and hence
globally; the actual right constants and the target connections then agree.
The difference of the gauged central logs is central and has second
derivative in (1/(t^2r^2))Z. The bound (B_0+B_aux)/H^2 forces it to vanish.
Its remaining slope is in (1/(tr))Z and is killed by (B_0+B_aux)/H.
Both strict tests and the required grid length follow from (5).

Only the AUXILIARY error's remaining integer central constant is adjusted.
The sharp error is unchanged in every coordinate. Intersection of the two
actual pulled integral lattices supplies eta in Lambda with

```text
D_q beta_x(w)=E_0(w/t) D_p beta_y(w) eta(w).              (9)
```

Thus the entire old error, not just its horizontal bound, survives literally.
Every asymmetric, zero or smaller sharp budget is retained, as is the
prescribed connection L_0/t. The lifted centers and comparison scale are
t c_x,t c_y,t ell, so the sharp positional geometry is preserved too.

The large auxiliary costs are eligibility conditions, not the new sharp
error. This resolves that local reset question under (1)--(5). It does not
construct the roots, the mixed member comparisons, common-prime witnesses,
or useful retained graph mass. Internal cluster tolerances, repeated use of
the mesh test, gauge choices through a full construction and all whole-tower
budgets still need proof. No general variable-error tower, nilsequence/U3
estimate, quantitative RMS, full twisted M or Chowla follows. The local
argument needs no GRH; earlier arithmetic input dependencies remain intact.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed covariant
root gauges and synthesized the handoff; `/root/derivative_audit` derived
the native-scale defect bound; `/root/derivative_check` checked the rational
mesh test, ordered path and asymmetric reconstruction. These are preparation
contributors, not independent lab reviewers. Requested assessment: (1)--(9),
especially actual member compatibility, gauge covariance and literal sharp
inheritance. No canonical lab state, admission or assessment is changed.
