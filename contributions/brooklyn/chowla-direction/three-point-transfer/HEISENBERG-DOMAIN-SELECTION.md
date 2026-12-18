# Actual comparison domains and the anchor-selection obstruction

EXTRACTION's supplied three-length interval can remove the quadratic
displacement cost from a transport factor, provided its actual arguments
stay inside that interval. We give the exact gates, the resulting mixed
error bounds, and a small-diameter selection sufficient for those gates.
But a prescribed anchor can retain only one of arbitrarily many members,
even at fixed geometry C=8 with exact comparisons and transports. Thus
discarding domain failures needs a joint incidence argument; the earlier
pattern-failure counts do not pay for it.

This completes the domain test proposed in
[ANCHORED-REPLICATION](HEISENBERG-ANCHORED-REPLICATION.md), pinned at
`24f87e00521768d4736982c53fd63be488b902d3`. Dependencies are that note,
[EXTRACTION](HEISENBERG-EXTRACTION.md),
[EDGE-LIFT](HEISENBERG-EDGE-LIFT.md),
[ROOTS](HEISENBERG-ROOTS.md), and
[COVERING](HEISENBERG-COVERING.md). Their original and transitive source
attributions remain in force, including the MRTTZ comparison framework,
[arXiv:2007.15644v3, Definition 4.9](https://arxiv.org/html/2007.15644v3).
These are written contributor deductions awaiting lab assessment, not an
experiment, a compiled proof, independent validation or a novelty claim.

**Follow-up:** [JOINT-INCIDENCE](HEISENBERG-JOINT-INCIDENCE.md) counts
actual co-transports with weighted fine-pair defects, charges coarse
selection loss, and certifies fine target errors from a single path once
a coarse integral comparison exists. Its cell/defect inputs and global
root compatibility remain separate obligations.

## Target and supplied metadata

Use the previous finite normalized 1-separated set A, physical centers
c_x=d x, d=P ell, and prime labels in [P,2P]. A complete R(C,e) family
has root coordinates r x of diameter at most CP and all ordered analytic
comparisons from ANCHORED-REPLICATION(1). Retain an ACTUAL chosen grid
point z_e and left factor E_e for each supplied transport e=(u,v,p,q):

```text
D_q g_u=E_e D_p g_v gamma_e,                 gamma_e in Lambda,
alpha_e=(c_u/q-z_e)/ell in [0,theta),
beta_e =(c_v/p-z_e)/ell in [0,theta),
||log E_e||_(ell,[z_e-ell,z_e+2ell]) <= rho.                (1)
```

Here theta<=1/100, as in EXTRACTION after relabeling its primes. The
grid and factor are part of the supplied data, not a new centered domain
chosen after seeing the desired argument. EXTRACTION also puts its
transport primes p,q in [P,(1+theta)P). It does not automatically put
every later member/lifting label r,t in that narrower interval. We state
that additional restriction wherever used below. All identities are
global polynomial identities; only the norm bounds have limited domains.

The proposed target was a lower bound independent of family size for the
fraction of transported members satisfying the domain gates at a fixed
designated anchor. Section 4 disproves that target for this abstract input
class. It does not disprove retention for actual Liouville-correlated data.

## Exact gate for the auxiliary factor in an edge lift

For anchor (x,t), member (u,r) and its supplied transport (u,v,p,q),
EDGE-LIFT uses F(w/r)=E_e(w/r) on
I=[t c_x/q,t c_x/q+t ell), with norm scale H=t ell. Define

```text
Delta=(t c_x-r c_u)/(qr ell),
xi=alpha_e+Delta,                 lambda=t/r.
```

The closure of the required argument interval lies inside the supplied
closed interval [z_e-ell,z_e+2ell] if and only if

```text
-1 <= xi,                 xi+lambda <= 2.                (2)
```

This follows by taking the two endpoints after division by r and
normalizing at z_e with scale ell. It also characterizes containment for
the half-open argument interval by continuity. Under (2), the chain rule
gives

```text
||log F(./r)||_(H,I) <= max(1,lambda^2)rho <= 4rho.        (3)
```

If t,r lie in the same narrow prime window, the final constant is
(1+theta)^2 instead of 4. No extrapolation and hence no C^2rho cost
is needed for this factor. The other two member factors in EDGE-LIFT
still need their own domain and smallness bounds. Nor does (2) provide
a witness r different from t, fixed compatible roots, or correlations
on a lifted interval.

For a finite transported family of size n, the number discarded by this
filter is EXACTLY the number of members satisfying
xi<-1 or xi+lambda>2. This union is counted once, including if both
inequalities fail. The identities and norm data (1) alone do not bound
that number by any fixed fraction smaller than n; see Section 4.

## Gates for anchored replication and their error budgets

Keep anchor (x,t), member (u,r), anchor image y and member image v.
In the two-path calculation, each outer witness i has source x_i,u_i,
outer primes p_i,q_i, anchor transport factor E_i and member transport
factor F_i, with actual grid points z_i,z_i'. On the common target
interval I'=[c_y/r,c_y/r+ell), the ordered left product is

```text
E_i(r w/p_i)^(-1) f_i(q_i w/p_i) F_i(t w/p_i),            (4)
```

where f_i is the supplied source-star factor of anchored norm <=s.
The exact two transport gates are

```text
xi_1=(c_y/p_i-z_i)/ell,           lambda_1=r/p_i,
xi_3=(t c_y/(r p_i)-z_i')/ell,    lambda_3=t/p_i,
-1<=xi_j,   xi_j+lambda_j<=2                       (j=1,3). (5)
```

When both gates hold for each of TWO DISTINCT outer primes p_1,p_2,
the transport factors have bounds <=4rho, while the earlier source
bound 5s remains valid. Step-two BCH and common-grid rigidity give

```text
G(s,rho)=5s+8rho+64rho^2+160s rho.                        (6)
```

The output is the same target R(6C,G), provided ell>=12P^2 and the
pulled products are <1/4, as required by ROOTS. The old coarse smallness
tests suffice when 0<=s,rho<=e_c: (6) is at most the earlier F_C.
This statement requires both actual gated paths. It is not a claim
that every transported pair supplies them or that the old ungated
failure count now certifies (6).

There is a sharper narrow-window budget. Suppose ALL labels in (4)
lie in [P,mP), m=1+theta, and retain both base alignment offsets in (1).
Then xi_1=beta_i in [0,theta), so its gate is automatic. The source
factor starts at normalized offset
(q_i/r)(beta_i-alpha_i), of absolute value <=m theta, and has length
ratio q_i/p_i<=m. Its distance from the old unit interval is at most
m^2-1. Quadratic Taylor extension and the chain rule bound its value
by [1+(m^2-1)+(m^2-1)^2/2]s<=m^4s, its first derivative by m^3s,
and its second by m^2s. If the remaining gate holds, each transport
factor costs at most m^2rho. Thus (6) improves to

```text
G_narrow(s,rho)=m^4s+2m^2rho+4m^4rho^2+8m^6s rho.         (7)
```

This is independent of C and has a source multiplier near one. It still
has a transport floor, needs the coarse root/completion budgets when
used in replication, and assumes narrow member labels as well as narrow
transport labels. No iteration or near-lossless graph selection follows.

## Fixed-geometry control: only the designated member passes

Supply n>=35 distinct primes in a set calR contained in
[P,(1+theta)P), including t, and two other primes p,q in the same
window, outside calR. Let X>=256P^2, ell>=48P^2, d=P ell, and set

```text
u_t=X,       u_r=(tX+8P)/r  for r!=t,
v_r=(p/q)u_r,               r in calR.                   (8)
```

All 2n source and target positions are distinct and 1-separated. For
completeness, their slopes as functions of X are t/r and pt/(qr).
Distinct source slopes differ by at least1/(4P), distinct target slopes
by at least1/(8P), and cross slopes by at least1/(8P^2): the cross
numerator contains qs-pr, which is nonzero because p,q are excluded
from calR. Each offset lies in [0,16], so X>=256P^2 makes the smallest
cross separation at least32-16>=1, and within-family separation larger.

All source root coordinates equal tX+8P except the anchor's tX, so
the family is complete R(8,0) when every polynomial map is the identity.
Every source star is exact. All transports are geometrically exact,
p u_r=q v_r, with zero errors and identity integral factors. Assign
the ACTUAL grid metadata by

```text
z_r=theta ell floor(c_(u_r)/(q theta ell)).               (9)
```

Both aligned starts c_(u_r)/q and c_(v_r)/p coincide, so (1) holds
with alpha_r=beta_r in [0,theta) and zero error on the entire supplied
domain. No artificially shifted grid is used.

At anchor (u_t,t), each nonanchor has

```text
Delta_r=(t c_(u_t)-r c_(u_r))/(qr ell)
       =-8P^2/(qr) <= -2.                               (10)
```

Therefore xi_r=alpha_r+Delta_r<-1. All n-1 nonanchors fail (2), whereas
the anchor has xi=alpha_t and lambda=1 and passes. The third replication
gate fails for the same members: exact base transport makes its xi_3
equal to alpha_r+Delta_r. The anchor passes that gate as well because
t/p<=1+theta. Thus each filter retains exactly1/n of this family, tending
to zero while C stays8 and n>4C+2.

All standard coarse/fine pattern-failure counts from ANCHORED-REPLICATION
vanish here: polynomial comparisons are exact, and a witnessed target
pair has the required target geometry by the two transports and the
source comparison. With sufficiently small positive e_c, the coarse
smallness tests also hold. Those counts do not detect the domain loss.

This is a failure of a CONTAINMENT SELECTION rule, not an analytic error
counterexample: the identity factors actually have zero norm everywhere.
It is also not a claim that (8) is the output of the greedy cover or of
Liouville extraction. No positive-density original correlation hypothesis
or actual correlated-source graph is asserted. The construction disproves
the inference from the displayed abstract family/transport/metadata
hypotheses to fixed-anchor positive-fraction domain retention.

## A useful free-anchor selection and the remaining incidence target

Suppose all labels involved are in [P,(1+theta)P), theta<=1/100.
The simple symmetric condition

```text
|t x-r u| <= P/2                                          (11)
```

is sufficient for BOTH the lift gate and the third replication gate,
for any supplied metadata (1). For the lift, |Delta|<=1/2 and
t/r<=1+theta. For replication, writing the base alignment offsets as
alpha_0,beta_0, its third starting coordinate is exactly

```text
xi_3=alpha_e+Delta+(t/r)(beta_0-alpha_0).
```

It lies between -1/2-(1+theta)theta and
theta+1/2+(1+theta)theta. Adding t/p<=1+theta gives an upper endpoint
at most3/2+3theta+theta^2<2; the lower endpoint exceeds -1. The first
replication gate is already automatic. These are domain assertions,
not new fine analytic comparisons between family members.

Partition a family's root-coordinate span, of length at most CP, into
half-open cells of width P/2, starting at its minimum. Include the final
endpoint in its assigned cell. There are at most K=floor(2C)+1 cells.
If their occupancies are n_j, then

```text
sum_j n_j^2 >= n^2/K,
at least n/2 occurrences lie in cells with n_j>=n/(2K).   (12)
```

The first bound is Cauchy--Schwarz. Cells below the second threshold
contain fewer than K n/(2K)=n/2 occurrences. Every cell has at most
one occurrence of each prime label: same-label positions there have
distance at most1/2, contradicting 1-separation unless identical.
Every ordered pair within a cell satisfies (11). In particular a freely
chosen anchor in a large cell has many domain-admissible candidate
members. A cell containing a PRESCRIBED anchor can still be a singleton,
exactly as (8) illustrates. Self pairs in (12) do not supply a distinct
witness; a cell needs at least two members for that purpose.

Clipping to such a cell preserves any comparisons already supplied on
its members. Moving to a different anchor does not supply its outgoing
fine star: a family with one fine star and coarse other comparisons
only guarantees those coarse comparisons at the new anchor. Nor does
(12) count actual transports in Q. COVERING's cardinality domination
does not provide either missing input, or whole-family containment.

The next bounded task is a JOINT incidence estimate for actual
anchor/member/transport configurations in these small-diameter cells,
with supplied fine outgoing comparisons and r!=t. State the required
weighted count before selecting roots: the cell pair count (12) and a
separate transport density cannot simply be multiplied. Track narrow
label eligibility, the cell loss K, anchor eligibility, and the unchanged
coarse budgets against the stopped seed/depth certificate. If no such
incidence bound follows, preserve a control for those exact hypotheses
or identify additional correlated-input structure; do not repeat the
disproved fixed-anchor retention assertion.

Full nilsequence/U3 cancellation, quantitative RMS, full twisted M and
Chowla remain unresolved. Liouville input production retains GRH and the
earlier contributor quadratic-claim dependencies. Neither fixed-depth
input bounds nor this domain test establish an unbounded-depth theorem.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the
domain/selection interface; `/root/derivative_audit` derived the exact
gates and mixed/narrow budgets; `/root/derivative_check` derived the
fixed-C control and free-anchor cell count. These are preparation
contributors, not independent lab reviewers. Requested lab check:
(2)--(12), the separation of domain loss from pattern failures, and the
missing joint incidence. No canonical lab state or approval is changed.
