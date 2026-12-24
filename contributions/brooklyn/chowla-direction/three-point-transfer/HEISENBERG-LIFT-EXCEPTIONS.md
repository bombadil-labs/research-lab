# Simultaneous exceptions for one Heisenberg lifting prime

One prime can satisfy the regularity, transport and pattern requirements
for a prescribed finite collection of cluster parameters. The retained
old graph loses at most the explicit combined budget below. Each retained
edge replicates every applicable cover cluster to a target family, and
explicit terminal parameters put source and target families under fixed
regular roots. This does not yet prove that those roots preserve the edges.

**Follow-up:** [HEISENBERG-REGION-LIFT.md](HEISENBERG-REGION-LIFT.md)
supplies fixed roots on a finite reachable region, preserves every internal
retained edge with its original error and gives an absolute boundary bound,
under an explicit finite-depth tolerance and size schedule.

The scalar selection mechanism is Cedric Pilatte,
[arXiv:2604.26564v1, Section 8.4, equations (42)--(45)](https://arxiv.org/html/2604.26564v1#S8.SS4),
as organized in [QUADRATIC-EXCEPTIONS.md](QUADRATIC-EXCEPTIONS.md).
The noncommutative inputs are the contributor claims
[HEISENBERG-COVERING.md](HEISENBERG-COVERING.md), at
`8a2eeb405f4ab7d97cbc6463dafd0d4f4885f9fc`, and
[HEISENBERG-REPLICATION.md](HEISENBERG-REPLICATION.md), at
`4c899f78fd48bfb15102592e1f57b29afb5a477d`.
Their definitions, ordered identities and domain checks remain dependencies.
This is a written contributor deduction awaiting lab assessment, not an
independently validated result, experiment, formal proof or novelty claim.

## Fixed inputs and two sets of parameter levels

Let A be finite, nonempty and normalized 1-separated, N=|A|. Fix Heisenberg
polynomial maps g_x, centers c_x=d x, d=P ell, P>=2, and M prime labels
calP in [P,2P]. Use exactly the relation R(C,epsilon) of REPLICATION:

```text
|r c_x-s c_y|<=CPd,
D_s g_x=E D_r g_y gamma,                       gamma in Lambda,
||log E||_(ell,[c_x/s,c_x/s+ell))<=epsilon.                (1)
```

A complete cluster satisfies (1) for every ordered pair, including
equal labels. Fix a symmetric graph Q subset A^2 times calP^2 with
|p x-q y|<=P/10 on every (x,y,p,q). Write e^op=(y,x,q,p).
Sharp geometry and separation give at most one target for fixed x,p,q
and at most one source for fixed y,p,q. Thus each vertex has at most
M^2 outgoing and M^2 incoming edges.

Fix a nonempty candidate set calS subset calP, s=|calS|, and seeds
B_t subset A of size at least sigma N for each t in calS, sigma>0.
These are supplied data fixed before choosing t. FAMILY-LIFT supplies
candidates and seeds in its own setting; its hypotheses are not inferred
from the abstract graph here.

Let I be a finite nonempty set of regularity levels, and let J subset I
be the nonempty set of levels requiring transport and replication. A
terminal regularity level need not itself be replicated. For every i in I,
fix C_i>=1, epsilon_i>0, eta_i>0 satisfying the full COVERING conditions.
For definiteness it suffices to assume

```text
epsilon_i<=10^(-12) C_i^(-8),   ell>=48P^2,
eta_i M>=2(2C_i+1).                                      (2)
```

Define epsilon_(0,i)=epsilon_i and, for j=0,1,2,

```text
B_(j,i)=8(2^j C_i)^2 epsilon_(j,i),
epsilon_(j+1,i)=2B_(j,i)+4B_(j,i)^2.
D_i=4C_i,                 e_i=epsilon_(2,i).             (3)
```

Before selecting t, fix COVERING's greedy cover (K_(a,i)) at every
level. Each K_(a,i) has size at least eta_i M and satisfies R(D_i,e_i).
Let L_i=sum_a |K_(a,i)|, and let I_i count irregular occurrences at
level i. Here regular means that the union U_(x,t,i) of all eligible
base (C_i,epsilon_i)-clusters through (x,t) is empty or complete
R(8C_i,epsilon_(3,i)). COVERING gives

```text
L_i<=2NM+H_1(C_i,eta_i)N,    I_i<=H_4(C_i,eta_i)N,
H_K(C,eta)=[8R/(R-K)](2KC+1)(2C+1)^4(2RC+1)^4 eta^(-5),
R=1000K.                                                 (4)
```

For every active i in J, require explicitly that ALL oriented edges
of Q satisfy R(D_i,e_i). Symmetry of the set and sharp geometry alone
do not give this analytic requirement; reversed errors must be paid too.
Fix 0<tau_i<=1 and thresholds T_(1,i),T_(2,i)>0. Define REPLICATION's
constants at the actual COVER input, not at C_i:

```text
b_i=20D_i^2 e_i,                f_i=3b_i+12b_i^2,
d_i=6D_i,                      a_i=k(d_i)f_i,
b'_i=8d_i^2 a_i,               nu_i=2b'_i+4(b'_i)^2,
k(D)=1+D+D^2/2.                                         (5)
```

Assume b_i,b'_i<=1/16. Define N_(1,i)(e;t) and N_(2,i)(x,p,q;t)
by REPLICATION (11)--(12) with input (D_i,e_i) and failed target
relation R(6D_i,f_i). Every internal witness is tested in the FULL
polynomial-comparability relation on A times calP. Restricting those
witnesses to Q would not supply the replication claim. The aggregate
bounds, for each fixed t, are 117D_i^3 NM^2 and 1053D_i^5 NM^3.

## One-prime selection and its proof

Use the actual finite counts to define

```text
E_v = (1/s) sum_(i in I) I_i,
E_t = (M^2/s) sum_(i in J) tau_i L_i,
E_p = 2 sum_(i in J) [117D_i^3 NM^2/T_(1,i)
                     +1053D_i^5 NM^3/T_(2,i)].           (6)
```

There exist t in calS, A_reg subset A and a symmetric R subset Q with

```text
|A minus A_reg|<=4E_v,
|B_t intersect A_reg|>=sigma N-4E_v,
|Q minus R|<=8M^2 E_v+E_p+8E_t.                          (7)
```

Every retained edge e=(x,y,p,q) has both endpoints regular at ALL levels
in I. At every active level i, both e and e^op obey N_1<=T_(1,i) and
N_2<=T_(2,i). Moreover, every K_(a,i) containing (x,t) has at least
tau_i|K_(a,i)| occurrences (u,r) with (u,v,p,q) in Q for some v.
The same assertion holds for the reverse and cover clusters through (y,t).

To prove this, choose t uniformly from calS. The expected number of
vertices irregular at any level is at most E_v by the union bound.
For a fixed K=K_(a,i),p,q, set

```text
m_K(p,q)=#{(u,r) in K: (u,v,p,q) in Q for some v in A}.
```

Declare a forward failure when e=(x,y,p,q) is in Q, (x,t) is in K,
and m_K(p,q)<tau_i|K|. The number of pairs (e,t) for this K,p,q is at
most m_K(p,q): each corresponds to a transportable occurrence (x,t),
and its target is unique. On the failure indicator this is at most
tau_i|K|. Sum over covers, active levels and M^2 label pairs, and
divide by s. The expected number of forward failures is at most E_t;
overlapping cover memberships only overcount. Adding reverse failures
bounds the expectation by 2E_t.

Factor-four Markov for these two nonnegative counts gives one t with
at most 4E_v bad vertices and at most 8E_t transport failures in either
direction: each exceptional event has probability at most 1/4. A zero
expectation means the count is identically zero, without division by zero.
For EVERY fixed t, REPLICATION's aggregate pattern counts and the union
over levels and orientations give at most E_p pattern failures.

Remove all edges incident to bad vertices or failing transport or pattern
conditions in either direction. This produces symmetric R. Incident-edge
loss is at most 2M^2(4E_v), proving (7). No independence between the bad
events is used. The seed bound follows by intersection with A_reg.

## Replication for every retained edge and cover

At an active level i assume additionally

```text
tau_i eta_i M>4D_i+2,
T_(1,i)<=tau_i eta_i M/100,
T_(2,i)<=(tau_i eta_i M)^2/100.                           (8)
```

For any retained e=(x,y,p,q) and any cover K through (x,t), take its
transportable subset S. It contains (x,t), because e belongs to Q, and
has n>=tau_i|K|>=tau_i eta_i M. Completeness of K supplies all source
relations R(D_i,e_i); the transports belong to Q and satisfy the same
relation. The retained pattern bounds imply N_1<=n/100 and N_2<=n^2/100.
REPLICATION therefore gives a target family S' containing (y,t), with

```text
S' complete R(12D_i,nu_i)=R(48C_i,nu_i),
|S'|>=tau_i|K|/2.                                       (9)
```

Each member has an actual preimage in S under the same labels p,q.
The auxiliary transport edges need only belong to Q, not R. Inactive
occurrences are allowed. The statement holds for EVERY such cover and
retained edge, not just for a selected family. It is vacuous at an
endpoint with no applicable cover; regularity alone permits an empty union.

For reference, a sufficient stronger active-level tolerance paying (5)
and the individual replica-root condition k(48C_i)nu_i<=1/16 is

```text
epsilon_i<=10^(-19) C_i^(-12).                           (10)
```

Indeed e_i<=1296C_i^4 epsilon_i<=10^(-10)(4C_i)^(-8), so REPLICATION's
fixed certificate applies. Its estimates give

```text
nu_i<=880000D_i^6 e_i<=4.67140608*10^12 C_i^10 epsilon_i,
k(48C_i)nu_i<=5.61035870208*10^15 C_i^12 epsilon_i
             <0.000562.                                (11)
```

Here k(48C)<=1201C^2. These are sufficient fixed bounds, not optimized
constants. Tolerance must be fixed before extraction; a stronger choice
changes its density and scale thresholds and does not improve old data
retroactively. Condition (10) alone does not pay terminal regularity.

## Terminal eligibility and fixed roots

For each active i, suppose a terminal level j=j(i) in I satisfies

```text
C_j>=48C_i,       epsilon_j>=nu_i,
eta_j<=tau_i eta_i/2,                                   (12)
```

as well as its own COVERING hypotheses (2). Both the source cover K
and its replica S' are then eligible BASE clusters at level j. For K,
use D_i<=C_j, e_i<=nu_i<=epsilon_j and |K|>=eta_i M; for S', use
(9). Thus K is contained in U_(x,t,j) and S' in U_(y,t,j). Both unions
are nonempty and regular because x,y are retained endpoints.

Use canonical parents J_(v,t)=[t c_v,t c_v+Pd), separately at v=x,y.
COVERING supplies a root beta_(v,t,j) for the entire terminal union,
exact at (v,t), with member-error bound epsilon_j. This root is fixed
by v,t,j and does not depend on which incoming edge or family is used.
It also agrees with the finer root of each eligible constituent family
constructed on the SAME parent. The latter's common-parent budget is
at most k(C_j)epsilon_j, bounded by terminal COVERING's omega_j<=1/16.
There is a shared non-t occurrence because every terminal-eligible
cluster has at least eta_j M>=2(2C_j+1) members. MERGE identifies the
root cosets and preserves each finer left factor literally. In particular
one may retain the own-family factors for K and S', rather than replacing
them by the larger terminal error. Roots at x and y are not thereby equal.

There is a concrete compatible choice for one active level:

```text
C_*=48C,       epsilon_*=5*10^12 C^10 epsilon,
eta_*=tau eta/2,       epsilon<=10^(-40) C^(-18).          (13)
```

With ell>=48P^2 and M large enough for the terminal size condition,
(13) pays (2), (10) and (12): 5*10^12*48^8*10^(-40)<10^(-12).
For a finite collection one can instead choose a common terminal geometry
C_*>=max_i 48C_i, positive epsilon_*<=10^(-12)C_*^(-8), and
eta_*<=min_i tau_i eta_i/2; then choose the active epsilon_i sufficiently
small that (10) and nu_i<=epsilon_* hold. All of these are fixed BEFORE
the scale limit and the graph must satisfy their analytic input conditions.
This order demonstrates parameter compatibility, not automatic availability
from an arbitrary previously extracted graph.

## Quantitative feasibility and the next obligation

Suppose s>=kappa M and |Q|>=delta NM^2, with fixed positive kappa,delta.
Take the thresholds in (8) at their upper bounds and abbreviate
H_(K,i)=H_K(C_i,eta_i). Equations (4)--(7) give the explicit bound

```text
|Q minus R|/(NM^2) <= (16/kappa) sum_(i in J) tau_i
  +(1/M) [ (8/kappa) sum_(i in I) H_(4,i)
    +2 sum_(i in J) (11700D_i^3/(tau_i eta_i)
                    +105300D_i^5/(tau_i eta_i)^2)
    +(8/kappa) sum_(i in J) tau_i H_(1,i) ].              (14)
```

For a desired relative loss 0<zeta<1, first choose positive transport
fractions with sum_J tau_i<=kappa zeta delta/32. Next fix terminal
parameters (possibly depending on those fractions), and all tolerances.
Finally take M large enough to make the bracketed term divided by M
at most zeta delta/2 and to satisfy all size conditions. Then
|Q minus R|<=zeta|Q|. Also M>=8 sum_I H_(4,i)/(kappa sigma) preserves
at least half the supplied seed count. Large terminal H_K constants
are paid in this last step; they are not suppressed by a growing-parameter
claim. The assumption that the input retains the stated fixed density
after choosing its tolerances remains part of this conditional statement.

This is near-all retention in the OLD graph. Regular seeds need not
retain incident edges, and a regular endpoint need not belong to a cover.
No near-all LIFTED graph or finite propagated region is yet supplied.
The next bounded task is the fixed-terminal-root edge handoff and finite
region: propagate actual cover/replica membership, pay witness-domain
extrapolation at geometry D_i=4C_i, and use the exact-error EDGE-LIFT
identity on the resulting common intervals. Only then assess boundary
loss and a compatible finite-depth parameter schedule. The narrow-window
estimates in INCIDENCE cannot silently be reused at this larger geometry.

Failure controls are explicit: omitting analytic inclusion for Q invalidates
the pattern bounds; restricting internal patterns to Q invalidates their
use for replication; ignoring multiple cover memberships drops L_i;
assuming terminal regularity from (10) drops a stronger smallness test.
A configuration violating (7) or (9) while meeting all displayed inputs
would refute the corresponding claim. This investigation stops at selection,
replication and terminal-root membership, not edge preservation.

No growing tower, full nilsequence/U3 cancellation, quantitative RMS,
full twisted moment M or Chowla follows. These finite implications need
no GRH under their supplied inputs. Producing Liouville inputs retains
GRH and the earlier contributor quadratic-claim dependencies. The stopped
active-only recipe and blind delta^36 iteration are not reopened.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized this
interface; `/root/derivative_audit` checked cover-input tolerances and
terminal roots; `/root/derivative_check` checked simultaneous counting,
replication and fixed-parameter feasibility. These are preparation
contributors, not independent lab reviewers. Earlier notes retain their
transitive attribution. Requested lab assessment: (6)--(14), the separate
regularity/replication index sets, and same-parent terminal-root handoff.
No canonical lab state, admission or scientific approval is changed.
