# The horizontal value equation isolates a central lattice transport term

An exact horizontal slope split does not by itself control the central
error created by a Heisenberg gauge. The actual horizontal VALUES give a
more precise decomposition: a vertex contribution is a central
coboundary, a positional discrepancy has an explicit bound, and a term
depending on the actual integral right-factor displacements remains.
For an exact common drift U_x=V/x the decomposition has no additional
remainder. Approximate common drift has the explicit remainder below;
it cannot be silently discarded.

This is a conditional algebraic reduction for supplied configurations,
not a construction of a small central correction or a general lifting
theorem. In particular the exact common-drift hypothesis is not claimed
for the Liouville configuration. The prior
[CENTRAL-ERROR-TOWER](HEISENBERG-CENTRAL-ERROR-TOWER.md), pinned at
`a07866ce5c1e6fb076f77d527350274c10bb0485`, still covers only its stated
constant-horizontal-error subcase. The present identities need no GRH;
using the earlier horizontal construction retains its conditional inputs.
This is written contributor mathematics awaiting assessment, with no
experiment, compiled formal proof or novelty claim.

**Follow-up:** [DRIFT-NORMALIZATION](HEISENBERG-DRIFT-NORMALIZATION.md)
removes the small residual FIRST, on one common graph ball under explicit
supplied-split and expansion hypotheses. Its controlled full error norm
allows use of this note's exact-common-drift subcase without the generic
large remainder below. The remaining lattice connection is still unpaid.

## Supplied split and actual value data

Use the group and integral-polynomial conventions of
[ROOTS](HEISENBERG-ROOTS.md), and the graph and physical scales of
[HORIZONTAL-LIFT](HEISENBERG-HORIZONTAL-LIFT.md). Thus x,y lie in
[Y/10,10Y], p,q in[P,2P], |px-qy|<=P/10, c_x=P ell x, and

```text
D_q g_x = E_e D_p g_y gamma_e,       gamma_e in Lambda.
```

Write the horizontal part of g_x as a_x+v_x w and that of gamma_e
as A_e+B_e w, with A_e,B_e in Z^2. Suppose an ACTUAL real split
v_x=R_x+U_x is supplied with

```text
q R_x-p R_y=B_e,          h_e=q U_x-p U_y.                 (1)
```

No existence or quantitative size estimate for this split is proved here.
In particular, independently choosing representatives of R_x modulo
integers would require adjusting B_e; use (1) with the actual factors.
Put u=c_x/q and tau=w-u. Horizontal projection of the original relation
gives the exact identity

```text
H_e(w)=a_x-a_y-A_e+w h_e,
H_0=H_e(u)=a_x-a_y-A_e+u h_e.                            (2)
```

We may arrange a_x in[0,1)^2 by right multiplication g_x -> g_x lambda_x
by an integral CONSTANT with horizontal part m_x=-floor(a_x).
The actual error E_e and all slopes stay unchanged, while

```text
gamma_e -> lambda_y^(-1) gamma_e lambda_x,
A_e -> A_e+m_x-m_y,         a_x -> a_x+m_x.               (3)
```

The new factor is still in Lambda, including its central coordinate.
Equation (2) is unchanged. This normalization is not a deletion of the
integral edge displacements or a bound on the central coefficients.
Use these normalized representatives from now on.

## Remove the vertex part, retain the lattice term

Use exponential coordinates, bracket [v,z]=v_1 z_2-v_2 z_1, and write
log E_e(w)=(H_0+h_e tau,Z_e(w)). Assume its anchored log-C2 norm on
0<=w-u<=ell is at most rho (endpoints by continuity). Choose any V in R^2
and write

```text
U_x=V/x+delta_x,        k=q/x,       l=p/y,
d=q delta_x,           e=p delta_y,
A=q U_x=k V+d,         B=p U_y=l V+e.
```

Here capital A,B without the edge subscript are real vectors, not the
integral A_e,B_e. Take the polynomial gauge

```text
S_x(w)=exp(U_x(w-c_x), C_x(w)),
C_x(w)=[a_x,V](w-c_x)/x,
f_x=S_x^(-1)g_x,       E'_e=(D_q S_x)^(-1) E_e D_p S_y.   (4)
```

The right factor in D_q f_x=E'_e D_p f_y gamma_e is unchanged.
For B_c=(pu-c_y)U_y, the zero-central-component gauge has central log

```text
Z_e(w)+[H_0,B_c]/2+[H_0,A+B]tau/2+[A,B]tau^2/2.
```

This follows directly from the step-two BCH formula; [B_c,B]=0.
The C_x in (4) adds -C_x(qw)+C_y(pw). Its derivative subtracts
k[a_x,V]-l[a_y,V]. Substitute (2) and use

```text
k[a_x,V]-l[a_y,V]
  =(k+l)[a_x-a_y,V]/2+(k-l)[a_x+a_y,V]/2.
```

Consequently, writing Z'_new for the derivative of the central log of
E'_e, we obtain exactly

```text
Z'_new(w) = Z'_e(w) + L_e + G_e + Rem_e(tau),
L_e = -(k+l)[A_e,V]/2,
G_e = -(k-l)[a_x+a_y,V]/2,
Rem_e(tau) = u(k+l)[h_e,V]/2
            +[H_0,d+e]/2+[A,B]tau.                     (5)
```

Its second derivative is Z''_e+[A,B]. The horizontal log of E'_e
is the constant H_0+B_c. These statements concern the actual transformed
error, without replacing it by a separately chosen nearby witness.

If delta_x=0 at every retained vertex, h_e=(k-l)V and [A,B]=0.
Then Rem_e vanishes identically: the remaining derivative is exactly
Z'_e+L_e+G_e. This is a supplied exact-common-drift subcase, not a
consequence of a small but nonzero delta_x.

## Costs at the original anchors

All vector bounds below use the maximum norm. Put W=|V| and
epsilon=max_x |delta_x|. Sharp geometry and (3) give

```text
|k-l| <= 10P/Y^2,      k+l <= 40P/Y,
|G_e| <= 20P W/Y^2.                                    (6)
```

Thus the weighted derivative cost of G_e is at most 20P ell W/Y^2.
For example, IF W<=K rho Y^2 (log Y)^3/(P ell), this cost is at most
20K rho(log Y)^3. Even that growing budget must be checked against the
explicit scalar precision inequality; it is not a fixed constant.
No such bound on W is supplied by this note.

On the supplied interval 0<=tau<=ell, the additional real-part costs are
bounded explicitly by

```text
J = 4(k+l)P epsilon W + 8P^2 epsilon^2,
|Rem_e(tau)| <= 4|u|(k+l)P epsilon W
                 +4rho P epsilon+ell J,
|Rem'_e(tau)| <= J.                                    (7)
```

Indeed |d|,|e|<=2P epsilon, [h_e,V]=[d-e,V],
|H_0|<=rho, and [A,B]=k[V,e]+l[d,V]+[d,e]. Multiply the second
line of (7) by ell and the third by ell^2 for the anchored derivative
budgets. The factor |u|, possibly as large as 10ell Y, remains.
Near-parallel drift alone therefore does not justify using the exact
subcase. These are upper bounds, not lower bounds proving impossibility.

There is also no small uniform estimate for ell|L_e| from this
decomposition. A_e is the actual integer displacement after (3), not an
independently selectable zero. Bounds here concern central derivatives;
the constant horizontal term H_0+B_c and central values have not been
bounded sufficiently to invoke the full-norm hypothesis of
CENTRAL-ERROR-TOWER. No application of that theorem is claimed.

## The remaining transport equation

In the exact-common-drift subcase, cancellation of L_e by an additional
central LINEAR gauge t_x(w-c_x) requires

```text
q t_x-p t_y=L_e.
Equivalently, k s_x-l s_y=L_e,       s_x=x t_x.           (8)
```

This retains the actual integer displacement paired with V. It is a
real weighted transport equation on the retained graph, not an estimate
of L_e as a small error. On each connected component, a spanning tree
expresses every s_x as an affine function of one root value. Every
remaining edge imposes an affine equation on that SAME root value.
They must all be compatible. Solving an isolated edge, or each cycle
with a different root value, is insufficient. A solution of (8) removes
L_e algebraically, but does not by itself pay the remaining norms or
produce a whole tower.

In the further exact-geometry case k=l, (8) reduces to
s_x-s_y=-[A_e,V]. Its cycle condition is the vanishing of the oriented
sum of [A_e,V]. This is a specialization of the equation, not a claim
that such geometry supplies a dense graph or that actual cycles fail.
Changing the integral representatives in (3) changes L_e and G_e,
and the displayed vertex correction, together; it cannot be used to
delete L_e alone while claiming unchanged transport.
Explicitly, their combined change is
Delta(L_e+G_e)=-k[m_x,V]+l[m_y,V], the corresponding central
coboundary. L_e alone is not a representative-independent obstruction;
equation (8) uses the fixed bounded representatives chosen in (3).

The next question is whether the actual CENTRAL coefficients and
integrality of gamma_e force a usable compatibility or joint lifting
law for (8), with the approximate remainder (7) also controlled.
The horizontal value identity alone has not established that implication.
Retain the V-dependent connection explicitly in that investigation;
do not assume universal scalarization, drop lattice displacements, or
replace the required dense graph by a forest. Any repair must keep the
original errors and the entire tower's positive-mass budget.

No general variable-horizontal-error tower, nilsequence/U3 cancellation,
quantitative RMS, full twisted M or Chowla proof follows. The earlier
arithmetic and contributor-scalar dependencies remain unchanged.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed the
value/lattice decomposition; `/root/derivative_check` checked the actual
value equation, integral normalization and remainder; `/root/derivative_audit`
audited the transport and scope. These are preparation contributors,
not independent lab reviewers. Original/transitive attribution remains
in the linked notes. Requested assessment: (1)--(8), particularly actual
right-factor provenance, the distinction between exact and approximate
drift, and the unpaid central compatibility and norm requirements.
