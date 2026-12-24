# Variable central errors reduce exactly to a same-prime scalar problem

When the horizontal components of each left error are constant, the
remaining Heisenberg lifting problem has an exact additive scalar
description. This includes genuinely nonconstant central errors. The
reduction preserves the prescribed lifting prime, graph and actual errors.
Its quantitative cost is a common horizontal denominator D: the scalar
derivative tolerance becomes D rho. No useful uniform bound on that cost
is established here, so this is not a positive-error lifting theorem.

**Follow-up:** [DENOMINATOR-RESTRICTION](HEISENBERG-DENOMINATOR-RESTRICTION.md)
bounds D independently of Y after a controlled one-time edge deletion.
It also gives a conditional joint tower when D rho<=1 and the earlier
scalar tower's finite hypotheses hold. The further
[CENTRAL-ERROR-TOWER](HEISENBERG-CENTRAL-ERROR-TOWER.md) handles larger
fixed scalar budgets by paying additional initial precision. Variable
horizontal errors remain unresolved.

Use the graph, GRH hypotheses and one-time core Q_* for the prescribed
finite prime set S in [CONSTANT-ERROR-TOWER](HEISENBERG-CONSTANT-ERROR-TOWER.md),
pinned at `54415a95c34e47d1615780f92d66e1eb76bd4f55`. Keep the original
comparison intervals, anchors and length ell. This is written contributor
mathematics awaiting assessment, not a formal proof build, experiment or
novelty claim.

## Exact horizontal localization still holds

Write Z(v)=(0,0,v) and suppose the actual relations are

```text
D_q g_x=E_e(w) D_p g_y gamma_e,
E_e(w)=E_e(0) Z(v_e(w)),       v_e(0)=0, gamma_e in Lambda. (1)
```

Thus only the central coordinate of E_e may vary. Set a_x=g_x(0) and
f_x=a_x^(-1)g_x. The central factor commutes with every element, giving

```text
D_q f_x=Z(v_e) K_e D_p f_y gamma_e,
K_e=a_x^(-1)E_e(0)a_y=gamma_e(0)^(-1) in Gamma.           (2)
```

Write f_x=(alpha_x w,zeta_x w,Q_x(w)), with Q_x(0)=0.
Projection to the two horizontal coordinates discards v_e. The same
nonresonant cycle at every t in S gives
(A-B)alpha=b and (A-B)zeta=e, with t not dividing A-B.
Propagation along unit-labelled tree edges proves that every alpha_x
and zeta_x is rational with denominator coprime to every t in S.

Choose a positive common denominator D for these finitely many horizontal
slopes, with gcd(D,t)=1 for all t in S. Here D is an arithmetic denominator,
not the physical interval length denoted D in HORIZONTAL-LIFT. Nothing
in this argument bounds D uniformly at the required analytic scale.

## The scalar interface costs D, not D squared

Write the actual integral right factor as

```text
gamma_e=(A+bw,C+ew,F+g w+r binom(w,2)).
```

Expanding (2) with the Heisenberg law gives exactly

```text
D_q Q_x-D_p Q_y = v_e + n_e,
n_e = r binom(w,2)+g w+p alpha_y e w^2
      +(p alpha_y C-A p zeta_y-A e)w.                    (3)
```

Only one rational horizontal coefficient occurs in each correction.
Consequently D n_e is an integer-valued polynomial. Let L_c be the
additive group of degree-at-most-two integer-valued polynomials, with
basis 1,w,binom(w,2), and put phi_x=D Q_x. Then

```text
D_q phi_x-D_p phi_y = D v_e + N_e,       N_e=D n_e in L_c. (4)
```

If the actual anchored log-C2 error bound is rho at length ell, its
constant horizontal coordinates imply

```text
|(D v_e)'(u)| <= D rho/ell,
|(D v_e)''|  <= D rho/ell^2                              (5)
```

at the supplied anchor u. These are the scalar derivative budgets modulo
constants; see [QUADRATIC-PATTERNS](QUADRATIC-PATTERNS.md). Subtracting the
value at zero does not change either derivative. No bound on v_e(u), or
on a coefficient at a remote origin, is inferred. Applying the group
endomorphism (x,y,z)->(Dx,Dy,D^2z) would unnecessarily pay D^2 here.

## Exact equivalence at the same prescribed prime

Fix t in S and canonical horizontal corrections B_x,E_x in[0,t), with
alpha_x+B_x and zeta_x+E_x in t Z_(t). They are the prescribed horizontal
solution by core uniqueness. The rooted slopes

```text
alpha'_x=(alpha_x+B_x)/t,       zeta'_x=(zeta_x+E_x)/t
```

still have denominators dividing D: D alpha_x+D B_x is an integer
divisible by t, and similarly for zeta_x.

On any retained subset of Q_*, suppose one supplies ACTUAL scalar roots
b_x and integral polynomials k_x,m_e satisfying

```text
D_t b_x=phi_x+k_x,                  k_x in L_c,
D_q b_x-D_p b_y=D v_e(w/t)+m_e,      m_e in L_c.           (6)
```

Normalize b_x(0)=0 by subtracting its integer constant; this only adjusts
k_x and m_e integrally. Then full Heisenberg roots with these horizontal
branches exist on exactly the same retained records, as follows.

The finite additive quotient L_c/D_t L_c has order t^3. Multiplication
by D is invertible on it, since gcd(D,t)=1. Choose h_{c,x} in L_c with
zero constant term such that

```text
D h_{c,x} = k_x-D alpha_x E_x w^2  modulo D_t L_c.        (7)
```

Set h_x=(B_x w,E_x w,h_{c,x}) and beta_x^f=D_(1/t)(f_x h_x).
Equation (7) says that D times the central coordinate of beta_x^f differs
from b_x by an element of L_c. Its actual edge factor is

```text
delta_e=D_(1/t)[(D_p h_y)^(-1) gamma_e D_q h_x],
D_q beta_x^f=Z(v_e(w/t)) K_e D_p beta_y^f delta_e.         (8)
```

The horizontal coefficients of delta_e are integers by the prescribed
horizontal equations; its central binomial coefficients lie in Z[1/t].
Expand (8) as in (3). All cross terms multiplied by D are integer-valued,
since D alpha'_y,D zeta'_y and the horizontal data of K_e,delta_e are
integers. Thus (6) forces D times the central coordinate of delta_e to
belong to L_c. Each central binomial coefficient belongs both to Z[1/t]
and to (1/D)Z. Their intersection is Z, so delta_e is in Lambda.

Finally set beta_x=a_x beta_x^f. Then D_t beta_x=g_x h_x, and the new
comparison retains the actual left error E_e(w/t) literally.

Conversely, a full compatible lift with these horizontal branches,
in normalized root representatives h_x=(B_x w,E_x w,h_{c,x}), gives
b_x=D times its normalized central coordinate. The correction
D h_{c,x}+D alpha_x E_x w^2 is integer-valued, so the root identity in
(6) holds; expanding the integral edge factor gives its comparison.
Right normalization of integral constants does not change this conclusion.
Thus (6) is an equivalent remaining problem, not merely a necessary test.

## What the reduction does and does not pay

There is no additional edge deletion in (3)--(8). Once successful, the
same D still clears the next horizontal slopes, so denominator inflation
is not compounded algebraically at each level. The variable-central,
constant-horizontal form of the left errors is also preserved.

However, the initial factor D rho in (5) is unpaid. The unit-cycle proof
provides a finite denominator, not a bound small enough for the existing
scalar lifting budgets. Those scalar arguments also cannot be assumed to
produce roots at an arbitrary prescribed prime while retaining the exact
scaled errors in (6). The CRT reconstruction does not fix either issue.
No claim that D is unbounded on a fixed finite labelled graph is needed.

Next bounded question: can the actual dense graph force an analytically
usable common denominator, or can one implement (6) without amplifying
the errors? Any answer must keep the original intervals, exact errors,
same-prime requirement and whole-tower edge budget. A new scalar prime or
a qualitative rationality statement alone does not finish this step.
Errors with variable horizontal components remain outside this reduction.
No general Heisenberg tower, nilsequence/U3 cancellation, RMS, full M or
Chowla is established; the earlier conditional arithmetic inputs remain.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed the
denominator reduction and same-prime reconstruction; `/root/derivative_check`
derived the linear-D interface and checked its derivative budgets and CRT
equivalence; `/root/derivative_audit` checked the central normalization and
localization boundary. These are preparation contributors, not independent
lab reviewers. Original/transitive attribution remains in the linked notes.
Requested assessment: (2)--(8), with the unpaid D rho and scalar-root
existence requirements kept explicit.
