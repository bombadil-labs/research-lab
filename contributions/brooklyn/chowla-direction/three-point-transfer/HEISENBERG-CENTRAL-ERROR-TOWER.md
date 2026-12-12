# A full tower for constant-horizontal errors with any fixed error budget

The extra condition D rho<=1 in
[DENOMINATOR-RESTRICTION](HEISENBERG-DENOMINATOR-RESTRICTION.md), pinned at
`ec29a6dee95f5a4a60e7539a2be453181384b32b`, can be replaced by a larger
explicit precision requirement. The scalar construction permits a common
analytic factor B_0>=1 without changing its geometry or density estimates.
Taking B_0=max(1,D rho) gives a full joint Heisenberg tower for the subcase
where horizontal error components are constant and central errors may vary.

This remains a supplied-configuration theorem under the recorded GRH,
denominator-restriction and scalar finite hypotheses. Horizontal error
components that vary with the input are outside the theorem. No Liouville
extraction, nilsequence cancellation or Chowla proof is asserted.

The proof checks the fixed-factor extension of the earlier contributor
scalar chain. Its original Pilatte/Walsh provenance and transitive
contributors remain in the linked notes. This is written mathematics,
not a formal build, numerical experiment, independent lab assessment or
novelty claim.

## Keep the lattice, geometry and anchors unchanged

Use quadratic phases v=(a,b) representing a binom(w,2)+b w modulo
constants and integer-valued polynomials. Keep the original dilation
D_s(a,b)=(s^2a,sb+binom(s,2)a) and the same Box definition. For a fixed
B_0>=1 define

```text
R_C^(B_0)(r,s;x,y):
  |r c_x-s c_y| <= C P^2 h,
  D_s v_x-D_r v_y in Box_(h,c_x/s)(B_0 C,B_0 C^2).        (1)
```

Here c_x=P h x, as before. Only the bounds on the chosen real residual
are multiplied by B_0. We do not divide torus phases by B_0, change the
integer lattice, shrink h, move anchors or rescale normalized positions.

Dilation, addition, subtraction and resizing are linear operations on
these residual bounds. An anchor displacement of order C h multiplies
the top residual by a factor of order C, not B_0 C. It therefore keeps
one factor B_0. This observation alone is not enough for the extension:
integer uniqueness and the subsequent counting also have to be checked.

## Local integer tests and exact sharp-edge preservation

For the asymmetric two-prime inverse in
[LIFT](QUADRATIC-LIFT.md), suppose the two child comparisons have budgets
B_0(A_p,D_p) and B_0(A_q,D_q), at the same corresponding physical anchors.
The required integer-discrepancy tests become

```text
B_0 p^2 q^2(A_p+A_q)/H^2 < 1,
B_0 p q(D_p+D_q)/H < 1.                                (2)
```

When these hold, the same integer representative satisfies B_0 times
the coordinatewise minimum budgets. The torsion kernel and its cardinality
p^3 are unchanged. A sufficient local replacement throughout is

```text
h >= P^2,       B_0 C^2 <= h/(1000P^2),                  (3)
```

with C enlarged to the largest parameter used by that particular lemma.

The actual local calculations give the following checks.

- [PATTERNS](QUADRATIC-PATTERNS.md): the three transported rows are
  B_0(4C,6C^2), B_0(4C,6C^2), B_0(4C,10C^2). Its integer tests are
  384 B_0 P^4 C/h^2<1 and 176 B_0 P^2 C^2/h<1, both paid by (3).
  The output is still R_(12C)^(B_0), with the sharper phase bound
  B_0(12C,22C^2).
- LIFT: the second branch has B_0(8C,6C^2), while the exact anchor
  branch retains B_0(C,C^2). The compatibility tests are bounded by
  36 B_0 P^2 C/h^2 and 14 B_0 P C^2/h. The uniqueness tests
  2B_0 C/h^2<1 and 2B_0 C^2/h<1 also follow from (3).
  The member-anchor bound is B_0(C,2C^2).
- [REPLICATION](QUADRATIC-REPLICATION.md): the two-path output is
  B_0(8C,8C^2). Its tests 256 B_0 P^4 C/h^2<1 and
  64 B_0 P^2 C^2/h<1 hold under (3). The selected cluster retains
  parameter 192C, with the original geometric multiplicity bounds.
- [EDGE-LIFT](QUADRATIC-EDGE-LIFT.md): write K>=2 for its member
  parameter, avoiding confusion with B_0. Member errors have budgets
  B_0(K,K^2); its actual auxiliary comparison becomes
  B_0(16K,20K^2). For old budgets 0<=A_0<=2B_0 and
  0<=D_0<=4B_0, the two integer tests are bounded by
  72 B_0 P^2 K/h^2 and 48 B_0 P K^2/h. Hence
  B_0 K^2<=h/(1000P^2) preserves the old A_0,D_0 EXACTLY.

In particular reversal still takes R_C^(B_0) to R_(2C)^(B_0), and
the sharp original graph returns with R_1^(B_0), not an increasing
analytic factor at every lift.

## Counting, coverings and exceptional records

The following table records sufficient precision numerators; each is
required to be at most h/(1000P^2), retaining h>=P^2.

| Step | Precision numerator |
| --- | --- |
| [Initial extraction](QUADRATIC-INITIAL-CLUSTERS.md) | 4 B_0 |
| Lifting its 16-clusters | 256 B_0 |
| Replication at C | B_0(24C)^2 |
| [Covering](QUADRATIC-COVERING.md) | B_0(8C)^2 |
| Cover regularity | B_0(64C)^2 |
| [Exception selection](QUADRATIC-EXCEPTIONS.md) | B_0(64C)^2 |
| Replication from a cover, D_C=64C | B_0(24D_C)^2 |

After the local implications above, the actual counting proofs depend on
unchanged positional windows, fixed-label multiplicity and incidences.
Thus the seed sizes and candidate-prime fraction, multiplicity 2C+1,
failed-pattern estimates 117C^3 NM^2 and 1053C^5 NM^3, and covering bounds

```text
I_C <= K_cov N C^9 eta_C^(-5),
L_C <= K_cov N[M+C^9 eta_C^(-5)]                         (4)
```

retain their constants. The cover/regularity output parameters remain
64C and 512C. The exception formulas E_v,E_t,E_p, including both
orientations and all records incident to excluded vertices, are unchanged.

These are unchanged UNIFORM ESTIMATES. The phase relation has changed,
so its selected covers, clusters and actual counts need not be identical.
No phase-space packing step, prime thinning or B_0-dependent density
loss is inserted. All M available primes remain available.

## One stronger precision bound pays the entire tower

In [REGION-LIFT](QUADRATIC-REGION-LIFT.md), keep

```text
Lambda=12288,  C_j=16 Lambda^j,  C_star=16 Lambda^(L+1),
K_star=512 C_star.
```

Replace its last smallness condition, and the last line of
[LIFT-OR-RESTRICT(9)](QUADRATIC-LIFT-OR-RESTRICT.md), by

```text
h_0 >= 1000 B_0 P^2 (512 C_star)^2.                    (5)
```

Keep every other finite hypothesis, including all prime-count, seed,
cover-size, transport-fraction and exception-budget conditions. In
particular B_0 is not substituted for a cluster parameter C.

The terminal root construction now gives member bounds
B_0(K_star,K_star^2). Each replicated source and target cluster still
belongs to its terminal eligible union and still has the required
distinct witness label. EDGE-LIFT therefore preserves the same sharp
R_1^(B_0) records. All region propagation and boundary counts remain valid.

The formulas for F,F_star,G,H_budget and Delta in LIFT-OR-RESTRICT
depend only on the unchanged estimates (4), cluster parameters and
combinatorial thresholds. Thus its entire prime-count prescription
is unchanged. [LAYERS](QUADRATIC-LAYERS.md) uses only retained sharp
geometry, edge counts and positional expansion, so its trichotomy and
relative losses are unchanged as well.

Consequently [TOWER](QUADRATIC-TOWER.md) applies with R_1 replaced
throughout by R_1^(B_0), all its original finite hypotheses retained,
and its inherited precision condition strengthened to (5). For initial
density sigma it still gives

```text
T=floor((logY)^10),       mu=0.99 sigma^2/(176 E_pos),
|G_j| >= mu |A_j| M^2,   |A_j| >= mu Y/(2 E_pos),
D_(t_j) v_(j,x)=v_(j-1,x),
h_j=h_0 product_(i=1)^j t_i.                            (6)
```

The density first-crossing proof and termination require no phase-size
estimate. The same B_0 is used at EVERY level, while h_j grows. Neither
the precision threshold nor the prime-count budget is multiplied by T.

For the recorded physical length H_phys=P h_0, condition (5) is

```text
H_phys >= 1000 B_0 (8192 Lambda)^2 P^3 Lambda^(2L).      (7)
```

For fixed B_0 and fixed positive density, the earlier choice
L=floor(logP/(1000loglogY)) and its full M supply meet the unchanged
combinatorial bounds. In the recorded physical regime
H_phys/P^3 grows faster than Lambda^(2L), so (7) also holds eventually.
For scale-dependent B_0 one must check (5) directly; no uniform
asymptotic assertion for arbitrarily growing B_0 is being made.

## Return to the actual Heisenberg errors

Apply DENOMINATOR-RESTRICTION once, with eta<delta and P>L_den,
where L_den=floor(2F^2) and D=lcm(1,...,L_den). Put

```text
0<sigma<=delta-eta,    B_0=max(1,D rho),       h_0=ell.    (8)
```

Assume the actual constant-horizontal, variable-central error input
of [CENTRAL-ERROR-REDUCTION](HEISENBERG-CENTRAL-ERROR-REDUCTION.md), with
physical centers P ell x and supplied anchors c_x/q. Its phase phi_x=D Q_x
has derivative budgets D rho, hence supplies R_1^(B_0) on the retained
graph. Require all finite tower hypotheses just stated, including (5).
No condition D rho<=1 is needed. In an asymptotic application choose a
fixed density floor, for example sigma=delta-eta_0 when the restriction
was prescribed to cost at most a fixed eta_0<delta.

The lift preserves the literal scaled error. Let kappa_0=D rho<=B_0.
Subtract the old actual error at w/t and the new integer witness from
the lifted scalar comparison. The resulting zero-constant polynomial R
satisfies D_t R in L_c. Its quadratic binomial coefficient has the form
integer/t^2 with numerator bounded by (B_0+kappa_0)/h^2. Once that
vanishes, its slope has the form integer/t with numerator bounded by
(B_0+kappa_0)/h at the actual shared anchor. Thus h>2B_0 forces R=0.
Condition (5) implies this strict bound, and later h only increases.

At each scalar-selected prime t_j, D is a unit because P>L_den.
The exact canonical horizontal roots retain denominator D. The already
proved same-prime CRT reconstruction supplies full Heisenberg roots,
with D times their normalized central coordinate agreeing with the
scalar phase modulo L_c. This maintains the induction through (6).
Every retained record keeps its original error
E_e(w/(t_1...t_j)) literally, without another central edge cut.

For any fixed input density and fixed finite rho, D and B_0 are fixed
before taking the large-scale limit. No extraction tolerance is chosen
after D, so there is no circular smallness choice. The one-time
denominator restriction and the scalar tower's stated density/vertex
losses remain the full costs for this subcase. This is a joint choice
of lifting primes, not a theorem about arbitrary preassigned primes.

## Remaining boundary and attribution

The exact horizontal equations (1) of DENOMINATOR-RESTRICTION are still
essential. If horizontal error components have nonzero slopes, those
equations acquire real remainders; the exact closed walks no longer
force bounded rational denominators. The present argument does not
discard those remainders, control the resulting noncentral terms or
produce the actual Liouville configuration.

The next bounded task is that variable-horizontal boundary: identify a
controlled exact normalization or a replacement for rational horizontal
transport which preserves the actual errors and the whole-tower edge
budget. The older continuous-chart and remote-origin failures remain
valid and should not be repeated as new results. No general Heisenberg
tower, nilsequence/U3 cancellation, RMS, full twisted M or Chowla follows.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed the common
analytic factor and checked region/tower budgets; `/root/derivative_check`
checked the local inversions, root construction and literal error handoff;
`/root/derivative_audit` checked cluster, covering, replication and exception
counts; `/root/binary_transfer_audit` checked global composition. They are
preparation contributors, not independent lab reviewers. Original and
transitive attribution remains in the linked notes. Requested assessment:
(1)--(8), especially unchanged geometry, all integer thresholds and the
distinction between constant and variable horizontal error components.
