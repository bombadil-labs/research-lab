# Constant left errors are preserved through arbitrary finite lifting height

The arbitrary-height theorem extends from identity errors to ALL constant
left factors. They need not be small or form a global coboundary. One core
supports every finite sequence from the specified small prime set, and
each supplied constant error is retained literally at every level.
Errors that depend on the real variable remain unresolved.

Use exactly the graph, GRH, finite prime set S and numerical hypotheses of
[ZERO-ERROR-TOWER](HEISENBERG-ZERO-ERROR-TOWER.md), pinned at
`870527024757e788b4f7720c84635e8a75058a5e`. Its one-time S-label cut and
current-degree pruning give the same core Q_* and loss
(tau+2|S|/M)NM^2. Its unit cycles for all t in S are independent of the
polynomial maps. The arithmetic source remains Pilatte's GRH modular
expansion through [PRESCRIBED-PRIME](HEISENBERG-PRESCRIBED-PRIME.md).

Replace the input relation by

```text
D_q g_x=E_e D_p g_y gamma_e,
gamma_e in Lambda,       E_e in G CONSTANT in w.          (1)
```

No coboundary or smallness hypothesis is added. The deduction below is
written contributor mathematics, not an experiment, compiled formal proof,
independent lab review or novelty claim. It does not strengthen the source
expansion theorem or infer any Liouville correlation on enlarged intervals.

## Vertexwise normalization keeps integral factors on both sides

Set a_x=g_x(0) and f_x=a_x^(-1)g_x. Thus f_x(0)=1, without requiring
the a_x to share a lattice coset. Evaluating(1) at zero gives

```text
K_e=a_x^(-1)E_e a_y=gamma_e(0)^(-1) in Gamma,
D_q f_x=K_e D_p f_y gamma_e.                             (2)
```

The normalized left factor is an INTEGER CONSTANT. Integer dilations
leave it unchanged. Consequently composition along a cycle, with the
actual factor order retained, gives

```text
D_A f_o=K D_B f_o gamma,       K in Gamma, gamma in Lambda.
```

At zero, K=gamma(0)^(-1). Choose a nonresonant cycle for the prescribed
t in S, so t does not divide AB(A-B)(A+B). Write

```text
f_o(w)=(alpha w,zeta w,(L/2)w+(R/2)w^2),
gamma(w)=(A_0+bw,C_0+ew,F_0+gw+r binom(w,2)).
```

Expanding gamma(0)^(-1) D_B f_o gamma yields

```text
(A-B)alpha=b,       (A-B)zeta=e,
(A^2-B^2)R=r+2B alpha e,
(A-B)L=2g-r+2B alpha C_0-2A_0 B zeta-2A_0 e.            (3)
```

All coefficients of gamma are integers. First solve for alpha,zeta in
Z_(t), then for R,L in that ring, where Z_(t) consists of rational numbers
with denominator coprime to t. The extra terms in the last equation cause
no difficulty: their coefficients are integral and alpha,zeta are already
in the ring. Unit-labelled tree edges in(2), including their integral left
constants, propagate the same conclusion to every f_x in the component.

This step does not conjugate an error by an uncontrolled real orbit.
Only the normalized integral K_e and the explicitly displayed coefficients
are used. As before, there is no coefficient-height requirement because
these identities are exact.

## Lift and restore the original constant errors

Apply the correction prescription of ZERO-ERROR-TOWER(7) to each f_x:
choose integral h_x so beta_x^f=D_(1/t)(f_x h_x) has all binomial
coefficients in Z_(t). The actual relation is now

```text
D_q beta_x^f=K_e D_p beta_y^f D_(1/t)eta_e,
eta_e=(D_p h_y)^(-1) gamma_e D_q h_x in Lambda.            (4)
```

On the one hand D_(1/t)eta_e has binomial coefficients in Z[1/t],
including the odd-t parity term already checked in ZERO-ERROR-TOWER.
On the other hand

```text
D_(1/t)eta_e=(D_p beta_y^f)^(-1) K_e^(-1) D_q beta_x^f
```

has binomial coefficients in Z_(t), because K_e is integral. Their
intersection is Z, proving D_(1/t)eta_e in Lambda.

Restore beta_x=a_x beta_x^f. Then

```text
D_t beta_x=g_x h_x,
D_q beta_x=E_e D_p beta_y D_(1/t)eta_e.                   (5)
```

The supplied E_e is literally unchanged, since a_x K_e=E_e a_y.
Also beta_x(0)=a_x. All comparisons on Q_* survive, and all left errors
remain constant. Reapply the argument for any finite sequence of primes
from S on this SAME graph, without further cuts.

Left constant normalization does not change horizontal slopes or the
horizontal slopes b,e of the right factors. The constructed horizontal
residues therefore agree with any prescribed canonical solution, by the
zero-kernel theorem on Q_*. There is no independent horizontal branch or
new prime-selection step.

## Why global removal of the errors is not required

A proposed stronger route would demand polynomial maps s_x with
E_e=(D_qs_x)(D_ps_y)^(-1). Such a coboundary could indeed be stripped,
the zero-error result applied, and the gauge restored. But smallness alone
does not supply it, and the current theorem does not need it.

For an explicit sparse control, choose k>=4 distinct primes r_i in[P,2P]
cyclically, Y>=P^3, and Z=P^2Y. Put

```text
x_i=Z/(r_i r_(i+1)),      (p_i,q_i)=(r_i,r_(i+2)),
g_i(w)=(0,0,i/k),         E_i=(0,0,-1/k).
```

These vertices lie in[Y/4,Y] and are 1-separated for sufficiently large P.
Indeed distinct adjacent prime products differ by at least1, giving
separation at least Y/(16P^2). Edge geometry is exact:
p_i x_i=q_i x_(i+1)=Z/r_(i+1). Right factors are identity except the
wrap edge, whose central constant is+1. Thus(1) holds exactly, and the
left log-C2 norms are1/k on every interval and at every scale. Taking
k>=1/rho makes them at most any prescribed rho>0 when enough labels exist.

A coboundary evaluated at zero would telescope around the cycle to1.
Instead the ordered product of E_i is the central element(0,0,-1).
The extraction centers x_i/q_i=x_(i+1)/p_i equal
Z/(r_i r_(i+1) r_(i+2)). These are distinct for k>=4, so this is not one
complete extraction clique with inconsistent pair factors. Nevertheless
beta_i=g_i lifts the whole control at every prime, since the maps are
constant. This control refutes automatic coboundary normalization, not
lifting or a dense-input theorem; it is not a Liouville instance.

## Remaining boundary

For variable E_e(w), evaluation at zero only identifies its value there.
After normalization, a nonconstant real left factor remains; it is not
an integral constant as in(2). The coefficient-ring argument above then
has an unproved premise. Small derivatives on the supplied distant
interval do not erase that factor or force rational coefficients.

The next task is to control these genuinely nonconstant errors and the
resulting candidate rejections with a summable edge cost. A useful bounded
subcase is variable central errors with constant horizontal components,
but no theorem for that subcase is asserted here. The follow-up
[CENTRAL-ERROR-REDUCTION](HEISENBERG-CENTRAL-ERROR-REDUCTION.md) gives an
exact same-prime scalar equivalence for this subcase; its denominator
cost and scalar-root existence remain unpaid. No general-error
Heisenberg tower, nilsequence/U3 cancellation, RMS, full M or Chowla proof
is obtained. The earlier positive-error stops retain their precise scope.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed the
constant-error extension; `/root/derivative_check` checked factor order,
ring intersection and restoration; `/root/derivative_audit` checked the
cycle coefficients and supplied the mixed-bucket coboundary control.
They are preparation contributors, not independent lab reviewers.
Original/transitive attribution remains in the linked notes. Requested
assessment: (1)--(5), especially integral left normalization and literal
preservation of E_e, with the variable-error boundary kept explicit.
