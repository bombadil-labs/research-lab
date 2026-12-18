# Simultaneous horizontal roots on fixed positive graph mass

Both horizontal root-congruence systems can be solved at the SAME lifting
prime on a graph of fixed positive mass, under the existing scalar lifting
chain's positional-expansion and finite-budget hypotheses. The actual
horizontal left errors and integer right-factor slopes are preserved.
This does not solve the central carry equations or give a full Heisenberg
root assignment.

The route uses two linear phases together in the already constructed
commutative lifting argument. It does not require the unpaid base-scale
rationalization estimate. It selects its own prime and retained graph;
it is not a composition with the particular prime or near-all mass in
[ANCHOR-COVERAGE](HEISENBERG-ANCHOR-COVERAGE.md), at
`cd2aa84001ada5c212d4b239adf1bef408990fb7`.

This is a written contributor deduction conditional on validity of the
earlier scalar finite lemmas cited below, not an independent re-proof of
that entire chain, a numerical experiment or a compiled formal proof.
The two-coordinate extension and exact error handoff are specified here
for assessment. No novelty claim is made. The scalar mechanisms retain
their Pilatte/Walsh provenance and the original/transitive contributors
in the linked notes.

## Inputs and scale identification

Let A be 1-separated in[Y/10,10Y], with N=|A|<=11Y. Use all M primes
in[P,2P] as the AVAILABLE label set; the supplied edges may use a narrower
window. Put physical centers c_x=D x and comparison length ell=D/P.
Let Q_0 be a directed sharp graph satisfying

```text
|Q_0|>=sigma N M^2,       0<sigma<=1 fixed,
|p x-q y|<=P/10,
D_q g_x=E_e D_p g_y gamma_e,       gamma_e in Lambda.      (1)
```

Keep actual orientations and representatives. The log-C2 norm of E_e is
at most rho<=1 at scale ell on its supplied interval. Write the two
horizontal coordinates of g_x as A_x+alpha_x w and C_x+zeta_x w, and
the horizontal slopes of gamma_e as b_e,e_e in Z. The exact identities
give, globally,

```text
q alpha_x-p alpha_y=b_e+s_e,
q zeta_x-p zeta_y=e_e+r_e,
|s_e|,|r_e|<=rho/ell.                                    (2)
```

These derivative bounds are global because the horizontal error coordinates
are affine. No new common-domain or orbit-coefficient bound is inferred.

Assume the positional expansion estimate in
[QUADRATIC-LAYERS](QUADRATIC-LAYERS.md), with its constants E_pos>=1,c>0,
on all subsets of the ambient configuration. Its stated RH-based sufficient
range includes P>=1000, P^3<=Y and a sufficiently large polylogarithmic
lower bound on P. Use the actual finite conditions(1)--(2) and the referenced
uniform prescription of [QUADRATIC-TOWER](QUADRATIC-TOWER.md), with initial
density floor sigma and initial scalar precision h_0=ell. In that notation
the physical length is P h_0=D. These are explicit hypotheses, not a new
unconditional expansion theorem or a choice of M independent of P.

Set, exactly as in that tower,

```text
mu=(0.99/(176 E_pos)) sigma^2.                           (3)
```

The conclusion below uses only the first recorded lift of the tower,
after whatever density restrictions its proof selects.

## Two coordinates in one lifting construction

Represent the horizontal slopes by the two zero-leading quadratic phases

```text
v_x=((0,alpha_x),(0,zeta_x)) in ((R/Z)^2)^2.
```

Use the CONJUNCTION of the two Box predicates and R_C predicates from
[QUADRATIC-PATTERNS](QUADRATIC-PATTERNS.md); equivalently use the maximum
of their separate norm bounds. Dilation acts in each copy by
D_s(a,b)=(s^2 a,s b+binom(s,2)a). On the zero-leading subtorus it is
simply multiplication by s on the linear slope. Thus (2), with rho<=1,
supplies the joint R_1 input at scalar precision ell and physical length D.
Both coordinates use the original SAME Q_0 graph.

The finite lifting chain extends to this product without a new phase-space
cover or a density intersection loss. The points to check are these:

- Dilation, addition, inversion and the two-coprime-dilation argument act
  componentwise with the same witnesses, centers and constants. A conclusion
  proved in each copy is exactly the joint predicate, with no sum of norms.
- In [QUADRATIC-LIFT](QUADRATIC-LIFT.md), choose the initial exact root
  beta_0 inside the zero-leading subtorus. The small representative E_ab
  has leading coefficient zero: its witnessing integer top correction is
  zero under the lemma's strict smallness bound. The constructed W also
  has leading coefficient zero. D_q is a bijection on the kernel of D_p
  restricted to this subtorus, so the kernel correction stays there.
  Consequently every common root is genuinely linear in both copies.
- The same pair of anchor occurrences and labels is used for both copies.
  The two-path and replication lemmas therefore give joint conclusions;
  they are not two separately selected lifts whose graphs must intersect.
- The overlap, covering and regularity bounds in
  [QUADRATIC-COVERING](QUADRATIC-COVERING.md) use positional separation,
  cluster sizes and strong intersection of actual occurrences. Their
  phase input is the merging property just checked. Applying them to joint
  clusters uses the same bounds and the same geometric constant K.
- Common-neighbor extraction in
  [QUADRATIC-INITIAL-CLUSTERS](QUADRATIC-INITIAL-CLUSTERS.md), the failed-pattern
  counts, and [QUADRATIC-EXCEPTIONS](QUADRATIC-EXCEPTIONS.md) operate on this
  ONE joint graph and its joint clusters/covers. Their injections and
  counting bounds are positional; componentwise algebra provides the same
  implications when a target predicate fails. There is no separate prime
  selection for each coordinate.
- [QUADRATIC-REGION-LIFT](QUADRATIC-REGION-LIFT.md) then chooses joint roots
  on its propagated region. LAYERS and TOWER use only those supplied roots,
  graph inclusions, the finite budgets and positional expansion. Their
  trichotomy, restrictions and density accounting are unchanged.

This describes a two-copy version of the existing construction, including
its common choices. It does not assert that arbitrary dimension-dependent
source estimates can be reused without checking them.

## Positive mass and the actual integer equations

The first recorded product lift gives a prime t in[P,2P], a domain A_1,
and G_1 subset Q_0[A_1], together with two linear slopes alpha'_x,zeta'_x,
such that

```text
|A_1|>=mu Y/(2 E_pos)>=mu N/(22 E_pos),
|G_1|>=mu |A_1|M^2>=mu^2 NM^2/(22 E_pos),
t alpha'_x=alpha_x (mod1),  t zeta'_x=zeta_x (mod1),
||q alpha'_x-p alpha'_y||<=1/(t ell),
||q zeta'_x-p zeta'_y||<=1/(t ell)   on G_1.             (4)
```

All old Heisenberg representatives and edge data remain in place; (4)
constructs only the horizontal roots needed for their prospective lift.
No correlation on a longer physical interval is asserted.

Choose real lifts and integers n_x,m_x with t alpha'_x=alpha_x+n_x and
t zeta'_x=zeta_x+m_x. For an edge let b'_e be an integer with
eta_e=q alpha'_x-p alpha'_y-b'_e, |eta_e|<=1/(t ell).
Equations(2) give

```text
t eta_e-s_e=b_e+q n_x-p n_y-t b'_e in Z.
```

Its magnitude is at most(1+rho)/ell. When ell>1+rho, as at the stated
large scales, this integer vanishes. Thus eta_e=s_e/t LITERALLY, and

```text
p n_y-q n_x=b_e (mod t).
```

The same argument in the second copy gives p m_y-q m_x=e_e modulo t.
Consequently the canonical residues

```text
B_x=n_x modt,         E_x=m_x modt                       (5)
```

solve BOTH horizontal systems of COMMON-FIXED-POINT(4) on G_1 at this
same t. This preserves the actual supplied right slopes, not merely
some integer approximants to them. Reducing n_x,m_x to canonical residues
is required before forming the later central carry. Horizontal constants
give no new congruence: normalized h_x leaves the old constant coordinates
unchanged, and the original constant integer corrections remain available.

If needed for the full fiber-bijection formulation, remove from G_1 the
edges with p=t or q=t. This costs at most2|A_1|M directed edges, leaving
at least(mu-2/M)|A_1|M^2, hence at least(mu/2)|A_1|M^2 when M>=4/mu.
The horizontal equations themselves held even on those deleted edges.
The new t is not promised to be the prime selected by ANCHOR-COVERAGE,
and no retention of its particular pivots or fine-cell-pair mass follows.

## The finite budgets fit the recorded fixed-density scales

The hypotheses refer to the full prescription(9) in
[QUADRATIC-LIFT-OR-RESTRICT](QUADRATIC-LIFT-OR-RESTRICT.md) through TOWER;
they must not be replaced by the stopped Heisenberg seed/depth prescription.
At fixed sigma and expansion constants, TOWER's choice
L=floor((log P)/(1000 log log Y)), with its stated tau,zeta and fixed mu,
pays the prime-count conditions when log P/log log Y tends to infinity.
Its physical requirement is

```text
D>=1000(8192 Lambda)^2 P^3 Lambda^(2L),   Lambda=12288.   (6)
```

This holds eventually for the extraction scales D^a<=P<=D^(1/10), with
fixed a>0 and logD/loglogX tending to infinity while logD/logX tends to0.
Indeed Lambda^(2L)=P^o(1), whereas D/P^3>=D^(7/10). Also P^3<=Y=X/D
eventually, and the full prime count grows faster than any fixed power
of logY. The remaining tower budgets are the ones already verified in
that note, with h_0=D/P; no shrinking-density uniformity is claimed.

The tolerance is the fixed scalar R_1 tolerance, not a Heisenberg smooth
error budget propagated through many nonlinear steps. Integer uniqueness
in the preceding section recovers the smaller original horizontal errors
AFTER the lift. This is why no new fine-tolerance/seed-depth loop is used.

## The remaining central problem

**Follow-up:** [CENTRAL-CHARACTERS](HEISENBERG-CENTRAL-CHARACTERS.md)
separates the fixed-horizontal central equations into two independent scalar
systems and gives one/two-cycle infeasibility certificates. Feasibility or
useful-mass repair still needs a new estimate.

For the resulting t, B_x,E_x and graph, form the actual
Delta_e=e_e+qE_x-pE_y and substitute these canonical horizontal values in
COMMON-FIXED-POINT(5)--(6). The remaining equations in R_x modulo t^2
and G_x modulo t are linear, but their solvability is not proved here.
The nonnormal carry term must remain. Applying a scalar central lift at
another freely selected prime would not solve this specified system.

The next task is a central consistency or repair theorem at the SAME t
and on useful mass of this retained graph. Track any additional losses
and the actual old right factors. Full candidate agreement from
ANCHOR-COVERAGE remains a separate possible route; the two results cannot
be combined by silently identifying their chosen primes or graphs.

No full Heisenberg lift, nilsequence/U3 cancellation, quantitative RMS,
full twisted M or Chowla is established. Positional expansion and the
earlier contributor scalar claims are explicit dependencies of this
handoff. Producing the original Liouville input additionally retains its
GRH and earlier quadratic-claim dependencies. No canonical lab state changes.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed the joint
horizontal lift and synthesized the handoff; `/root/derivative_audit`
checked the zero-leading construction, product chain and exact right-slope
preservation; `/root/derivative_check` checked the simultaneous and
quantitative interfaces. They are preparation contributors, not independent
lab reviewers. Requested assessment: the two-copy extension, (1)--(6),
and the distinction between solved horizontal and unresolved central
equations. Earlier notes retain original/transitive attribution.
