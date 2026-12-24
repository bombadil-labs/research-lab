# Central completion reduces to two scalar cycle systems

Once the canonical horizontal roots are fixed, the remaining Heisenberg
root equations split exactly into a weight-two affine system modulo t^2
and a weight-one affine system modulo t. On each connected component,
a spanning tree reduces these to two root residues. Any infeasibility
is witnessed by at most two fundamental-cycle constraints in ONE system.
This gives an explicit diagnostic, not a proof that central completion
exists or that inconsistent edges can be removed at affordable cost.

**Follow-up:** [SCALAR-CHART](HEISENBERG-SCALAR-CHART.md) rules out a
universal continuous scalar realization of the weight-one right character.
It gives an explicit discontinuous chart and its dilation carries; local
transition control and useful-mass completion remain unresolved.

**Prescribed-prime follow-up:** [PRESCRIBED-PRIME](HEISENBERG-PRESCRIBED-PRIME.md)
uses GRH modular expansion and a small directed-edge cut to obtain unit
cycle pivots at the SAME supplied prime. Candidates are then unique, but
their remaining constraints may still fail.

Use the SAME odd prime t and canonical B_x,E_x supplied by
[HORIZONTAL-LIFT](HEISENBERG-HORIZONTAL-LIFT.md), pinned at
`294ff9116b3517e28f7f050b469f7d92edec92c5`. Remove edges labelled t as
specified there, so p,q are units modulo t^2. That note's conditional
positive-mass conclusion and dependencies remain unchanged. The algebra
below applies to any fixed canonical horizontal solution on such a graph;
it does not require a new prime selection or an expansion estimate.

This is a written contributor deduction from the exact equations in
[COMMON-FIXED-POINT](HEISENBERG-COMMON-FIXED-POINT.md), at
`152e3ccf` (its equations (4)--(6)). It refines that note's general linear
congruence reduction. No novelty, experiment or formal verification claim.

## Exact separation, with the carry retained

For each actual edge x -> y write its integral right factor as
gamma_e(w)=(A+bw,C+ew,F+gw+r binom(w,2)). Keep its actual coefficients,
and the canonical horizontal integers 0<=B_x,E_x<t. Define

```text
Delta_e=e+qE_x-pE_y in tZ,
U_e=r+2bqE_x-2pB_y Delta_e                         mod t^2,
V_e=g+qE_x(A+b)-C(b+qB_x)                          mod t,
J_x=2G_x-R_x                                      mod t.       (1)
```

Because t is odd, (R,G) -> (R,J) is a bijection from
(Z/t^2 Z) x (Z/t Z) to itself: recover G=(J+(R modt))/2 modulo t.
The two central equations are equivalent to the INDEPENDENT systems

```text
p^2 R_y-q^2 R_x = U_e                             mod t^2,
p J_y-q J_x = W_e                                mod t,
W_e=2g-r+2qE_x A-2C(b+qB_x)                       mod t.       (2)
```

Indeed twice the old linear central equation has left side
pJ_y-qJ_x+p^2R_y-q^2R_x. Substitute the quadratic equation reduced
modulo t; its right side becomes 2V_e-U_e. Expanding gives W_e because
2pB_y Delta_e vanishes MODULO t. This does not remove that carry
MODULO t^2 from U_e. Conversely (2), the inverse change of variables,
and division by2 recover both old central equations.

Thus the nonnormal interaction is recorded in the supplied offsets U,W;
the two unknown central coordinates no longer couple. Changing B,E
changes those offsets and requires a fresh computation. The full coset
space has not become an additive quotient group.

## One root residue per system

Fix any spanning tree of a connected component and a root o. Parallel
edges are allowed. Orient tree traversal away from o, using the inverse
affine equation when an actual edge is traversed backwards. Set

```text
R_v=L_v Z+K_v modt^2,       L_o=1, K_o=0,
J_v=l_v Z'+k_v modt,        l_o=1, k_o=0.                       (3)
```

For a forward tree edge x -> y, the recurrences are

```text
L_y=p^(-2)q^2 L_x,    K_y=p^(-2)(q^2K_x+U_e)       modt^2,
l_y=p^(-1)q l_x,      k_y=p^(-1)(qk_x+W_e)         modt.
```

All L_v,l_v are units. Every Z,Z' satisfies the tree constraints after
this propagation. A non-tree edge imposes precisely

```text
a_e Z=c_e modt^2,
a_e=p^2L_y-q^2L_x,       c_e=U_e+q^2K_x-p^2K_y;

a'_e Z'=c'_e modt,
a'_e=p l_y-q l_x,        c'_e=W_e+q k_x-p k_y.                  (4)
```

Each is the closure condition of that edge's fundamental cycle, expressed
at the common root. A tree component has no closure conditions. Solving
all equations (4) and reconstructing G is necessary AND sufficient for
the fixed horizontal assignment to extend to all edges of this component.
The same formulation applies if actual fine-cell constraints were supplied
and retained; HORIZONTAL-LIFT does not itself promise that retention.

## Complete feasibility test and small obstruction certificates

For the modt^2 equations in (4), use the following exhaustive cases.

1. If some a_i is a unit, compute Z_0=a_i^(-1)c_i. There is a solution
   exactly when every other equation accepts Z_0. A failed equation j
   gives the two-cycle certificate a_i c_j-a_j c_i !=0 modt^2. If they
   all accept, Z_0 is the unique solution.
2. If there is no unit but some a_i is nonzero, every nonzero coefficient
   is t times a unit modulo t. Each c_i for such an equation must be
   divisible by t. A zero coefficient requires c_i=0 modt^2. Violation
   is already a one-cycle certificate. Otherwise divide the nonzero
   equations by t and solve
   (a_i/t) Z=c_i/t modt. All of them must prescribe the SAME residue
   for Z modulo t. Two different prescriptions give a two-cycle
   certificate. Agreement leaves exactly t solutions modulo t^2.
3. If all a_i=0, all c_i must be0 modulo t^2. Any violation is a
   one-cycle certificate; otherwise all t^2 residues solve the system.

Division in case2 means reducing canonical divisible representatives
and is well-defined modulo t. The divided determinant must be checked
modulo t. Testing only the UNDIVIDED determinant modulo t^2 misses
this case: tZ=0 and tZ=t modulo t^2 are inconsistent, while their
undivided determinant is zero modulo t^2. This is an algebraic control,
not a supplied Liouville graph or an executed experiment.

For the modt system, a nonzero coefficient determines Z' uniquely;
check that value against the other equations. If all coefficients vanish,
all right sides must vanish, and then all t values are allowed. Failure
again uses one or two cycle constraints. Thus any failure of the full
central system is certified by at most TWO fundamental cycles of one
of the two characters. If feasible, the number of central completions
per component is the product of the two counts above, one of1,t,t^2,t^3.
No enumeration of those completions is required for this decision.

A loop whose horizontal dilation multiplier v is neither1 nor-1 modulo t
has unit closure coefficients in BOTH central systems: 1-v^2 and1-v,
up to unit changes of root coordinates. Such a loop fixes at most one
central candidate for the component. All other cycle tests still apply.
Existence of such a loop at this specified t is not asserted here; the
different prime selection in ANCHOR-COVERAGE cannot be imported for free.

## What this changes in the next proof attempt

The target is now explicit: on useful retained mass, the actual offsets
U,W must make the scalar cycle constraints agree, including the divided
modt condition in case2. A small-error argument must bound the corresponding
signed cycle offsets or determinants with their ACTUAL coefficients,
primitive factors and domains. Only then can integer or modular rigidity
eliminate an obstruction. Smoothness of the original left errors alone
has not been converted into those bounds here.

Two fundamental cycles can contain long tree paths. A short certificate
in number of constraints is not a short geometric walk, a small coefficient
height, or a bound on the mass lost by removing witnesses. Nor does a
separate useful-mass solution of each character guarantee a common retained
graph. Do not infer fixed-density repair from this finite decision test.
No actual right-factor table or executed arithmetic instance is supplied.

The next bounded task is a SAME-t signed-offset estimate or controlled
repair for (4), starting with the weight-one system while tracking a
common retained graph for the weight-two system. Using a second freely selected
scalar lifting prime would change the problem. The previous primitive
commutator and base rationalization budget stops remain in their scopes.
No full Heisenberg lift, nilsequence/U3 cancellation, quantitative RMS,
full twisted M or Chowla is established. Liouville input production retains
the earlier GRH and contributor quadratic dependencies.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed the
central-coordinate separation and synthesized this note;
`/root/derivative_check` checked the separation and derived the complete
cycle criterion; `/root/derivative_audit` audited the remaining analytic
interface. These are preparation contributors, not independent lab reviewers.
Original/transitive attribution remains in the linked notes. Requested
assessment: (1)--(4), all nonunit cases, and the distinction between finite
obstruction certificates and an unproved useful-mass repair theorem.
