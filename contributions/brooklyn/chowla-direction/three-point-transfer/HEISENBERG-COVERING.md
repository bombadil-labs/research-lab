# Efficient covering and regular unions of Heisenberg clusters

At fixed geometry, error and minimum-size parameters, all but an explicitly
bounded O(N) set of occurrences have a compatible union of every sufficiently
large cluster through them. That union has one root exact at the designated
occurrence, retaining the member comparisons of its constituent roots.
An efficient cover also controls total incidence and dominates the size
of every eligible cluster at each of its occurrences.

This supplies the local covering interface proposed in
[HEISENBERG-DEPTH-BUDGET.md](HEISENBERG-DEPTH-BUDGET.md), at
`b1e91a4cd76edef14add7945bbb84542c28fde6a`. It removes root ambiguity
outside a small exceptional set at ONE common parameter level. It does
not yet construct a near-lossless graph lift, a finite propagated region
or a growing-height tower. Fixed-parameter estimates must not be used
uniformly over growing parameters without checking their displayed costs.

**Follow-up:** [HEISENBERG-LIFT-EXCEPTIONS.md](HEISENBERG-LIFT-EXCEPTIONS.md)
combines regularity, transport and pattern failures for one prime across
a fixed finite parameter family. It supplies replicated targets and explicit
terminal-root eligibility, stopping before actual lifted-edge preservation.

The covering and regularity strategy is Pilatte,
[arXiv:2604.26564v1, Lemmas 6.9 and 7.1--7.4](https://arxiv.org/html/2604.26564v1#S7),
also written for the earlier graded relation in
[QUADRATIC-COVERING.md](QUADRATIC-COVERING.md). The geometry below is
independent of polynomial phases. We supply the Heisenberg closure budgets
and root domains using [HEISENBERG-REPLICATION.md](HEISENBERG-REPLICATION.md),
[HEISENBERG-FAMILY-LIFT.md](HEISENBERG-FAMILY-LIFT.md) and
[HEISENBERG-MERGE.md](HEISENBERG-MERGE.md). Those contributor claims are
explicit dependencies. No scalar subtraction or normal quotient group
is used. No novelty, independent validation, experiment or formal proof
is claimed; this is written contributor work awaiting lab assessment.

## Relation and finite closure budgets

Let A be a finite normalized 1-separated set, N=|A|, with fixed Heisenberg
polynomial maps g_x, physical starts c_x=d x and d=P ell. Let calP have
M primes in [P,2P], P>=2. Use the ordered relation R(C,epsilon):

```text
|r c_x-s c_y|<=CPd,
D_s g_x=E D_r g_y gamma,                         gamma in Lambda,
||log E||_(ell,[c_x/s,c_x/s+ell))<=epsilon.                (1)
```

An (C,epsilon)-cluster requires (1) for EVERY ordered pair of its
occurrences, including equal labels. Its normalized root coordinates
r x have diameter at most CP. There are at most 2C+1 occurrences per
label. Two clusters are almost disjoint when their intersection contains
at most one label; otherwise they strongly intersect. The latter requires
two shared ACTUAL occurrences with different labels.

Fix C>=1, eta>0, and set

```text
C_j=2^j C,       epsilon_0=epsilon,
B_j=8 C_j^2 epsilon_j,
epsilon_(j+1)=2B_j+4B_j^2                    (j=0,1,2).  (2)
```

The closure statements need ell>=12P^2 and B_0,B_1,B_2<=1/16.
For the cover and regularity assume additionally eta M>=2(2C+1).
For their root conclusions require ell>=48P^2 and

```text
omega=k(8C)epsilon_3<=1/16,       k(D)=1+D+D^2/2.         (3)
```

One convenient simultaneous certificate is

```text
0<epsilon<=10^(-12) C^(-8),
ell>=48P^2,                 eta M>=2(2C+1).              (4)
```

Indeed at B_j<=1/16, epsilon_(j+1)<=18 C_j^2 epsilon_j.
Successive bounds are

```text
epsilon_1<=18C^2epsilon,
epsilon_2<=1296C^4epsilon,
epsilon_3<=373248C^6epsilon,
omega<=15303168C^8epsilon<=1.5303168*10^(-5).             (5)
```

These bounds can be verified inductively: (4) first gives
B_0<=8*10^(-12)C^(-6), then B_1<=5.76*10^(-10)C^(-4), and finally
B_2<=1.65888*10^(-7)C^(-2), each below 1/16. The last line uses
k(8C)<=41C^2. These are sufficient bounds, not optimized constants.

## Ordered two-path closure and bounded chains

For two paths through distinct labels q_1,q_2, write their ordered
relations as

```text
D_(q_i)g_x=a_i D_r g_(y_i) alpha_i,
D_s g_(y_i)=b_i D_(q_i)g_z beta_i.
```

With U=D_s g_x and V=D_r g_z, the composed right factor is
(D_r beta_i)(D_s alpha_i), and the left factor is (D_s a_i)(D_r b_i).
On the physical interval [c_x/s,c_x/s+ell), pulling back by q_i bounds
the input factors by 4epsilon_j and 6C_j^2epsilon_j. The common safe
bound is B_j. These are the actual anchor and domain calculations in
REPLICATION. BCH bounds their product by epsilon_(j+1); the interval
contains three multiples of q_1q_2 because ell>=12P^2. ROOTS produces
R(2C_j,epsilon_(j+1)), with the displayed right-factor order.

Consequently two strongly intersecting (C_j,epsilon_j)-clusters merge
into a (C_(j+1),epsilon_(j+1))-cluster. For each ordered cross-pair, the
two shared occurrences provide those two paths. Pairs within one cluster
remain valid at the larger parameters. All directions were supplied, so
there is no implicit reversal-cost assumption.

A chain S,F,S' of three (C,epsilon)-clusters with consecutive strong
intersections therefore lies in a (4C,epsilon_2)-cluster: merge S,F,
promote S' to the level-one parameters, then merge again. This argument
uses TWO merges, not one merge per member or per family in a union.
Two strongly intersecting (4C,epsilon_2)-clusters merge at the third
level into (8C,epsilon_3).

## An explicit geometric overlap bound

For K>=1 put R_K=1000K and define

```text
H_K(C,eta)= [8R_K/(R_K-K)] (2KC+1)(2C+1)^4
                         *(2R_K C+1)^4 eta^(-5).        (6)
```

Let (F_i) be pairwise almost-disjoint (C,epsilon)-clusters of size
at least eta M. For each i supply an expanded set barF_i subset A times
calP containing F_i
whose root-coordinate diameter is at most KCP. For the ordered pairs
J={(i,j):barF_i and barF_j are almost disjoint},

```text
sum_((i,j) in J) |barF_i intersect barF_j| <= H_K(C,eta) N. (7)
```

No analytic error or phase condition on the expansions is needed here.
To prove it, write R=R_K and set
V_z={(x,p):|p x-z|<=RCP}, I_i={z:F_i subset V_z},
m(z)=sum_i 1_(I_i)(z). Each label contributes at most 2RC+1 points
to V_z. Choose T_i subset F_i with one occurrence per label; then
|T_i|>=eta M/(2C+1)>=2. Distinct T_i cannot share an unordered pair:
that would give two different labels in F_i intersect F_j.
Since binom(n,2)>=n^2/4 for n>=2, counting these pairs yields

```text
m(z) <= 2(2C+1)^2(2RC+1)^2 eta^(-2).                   (8)
```

Choose a root coordinate z_i from each F_i, and a maximal subcollection
whose z_i are RCP-separated. Its clusters are disjoint: a shared occurrence
would put their selected roots within 2CP<RCP. There are at most N/eta
selected roots, since their clusters each have at least eta M members
and the whole occurrence space has size NM. Every z_i lies within RCP
of a selected root, and every point in I_i lies within RCP of z_i.
Thus the support of m has measure at most 4RCP N/eta.

For an expanded almost-disjoint pair with nonempty intersection, choose
a shared root coordinate w. Both I_i and I_j contain the interval of
radius (R-K)CP around w. The shared occurrences have a single label
and number at most 2KC+1. Therefore their number is bounded by
(2KC+1)/(2(R-K)CP) times the measure of I_i intersect I_j. Sum over
the ordered pairs, bound the integral of m^2 by (8) squared times its
support measure, and obtain exactly (6)--(7). Diagonal pairs are absent
because every F_i has at least two labels. For fixed K, H_K is
O_K(C^9 eta^(-5)), but (6) keeps an explicit constant available.

## Efficient covering with size domination

Call a base (C,epsilon)-cluster eligible if its size is at least eta M,
and let U be the union of all eligible clusters. If none exist, use an
empty cover. Otherwise greedily choose F_1,F_2,..., each of maximum size
among eligible clusters almost disjoint from all earlier choices. Finiteness
and the two-label size condition ensure termination and prevent duplicates.
Every eligible cluster strongly intersects a chosen F_i.

For each v in U, choose a largest eligible cluster S_v containing v,
and assign v to the earliest i for which S_v strongly intersects F_i.
At that greedy stage S_v was still an available candidate, so
|S_v|<=|F_i|. Set K_i=F_i union {v assigned to i}.

Any ordered pair in K_i belongs to some three-cluster chain S,F_i,S'
with consecutive strong intersections. The preceding closure gives
complete R(4C,epsilon_2) on K_i. Moreover, for EVERY eligible S and
v in S, its assigned K_i contains v and satisfies |K_i|>=|S|.
Finally, incidence counting and (7) at K=1 give

```text
sum_i |K_i| <= sum_i |F_i|+|U| <= 2NM+H_1(C,eta)N.       (9)
```

This is a cover with cardinality domination, not a partition or a claim
that each eligible cluster lies entirely inside a single cover member.

## Regular unions outside O(N) occurrences

For an occurrence v let U_v be the union of all eligible base clusters
containing v. Call v regular when U_v is empty or is a complete
R(8C,epsilon_3)-cluster. Then

```text
#{irregular occurrences in A times calP} <= H_4(C,eta)N. (10)
```

Choose a maximal pairwise almost-disjoint family of eligible F_i, and
let barF_i be F_i together with all base (C,epsilon)-clusters strongly
intersecting F_i. Each barF_i is complete R(4C,epsilon_2): any ordered
pair again lies in a three-cluster chain, regardless of the number of
clusters in the union.

If v is irregular, two eligible clusters S_1,S_2 through v contain
an ordered pair violating R(8C,epsilon_3). By maximality each S_a
strongly intersects some F_(j_a), and hence lies in barF_(j_a).
Those two expanded clusters must be almost disjoint. Otherwise their
strong merge would give R(8C,epsilon_3) for the violating pair.
Thus v lies in an almost-disjoint expanded overlap. Sum (7) at K=4
to prove (10). This bounds actual bad occurrences, with possible multiple
counting in the upper bound; no probabilistic independence is needed.

For any preselected nonempty candidate prime set calS subset calP, the total number
of bad vertices summed over t in calS is at most H_4(C,eta)N. Therefore
some candidate has at most H_4(C,eta)N/|calS| bad vertices. If
|calS|>=kappa M, this is O_(C,eta,kappa)(N/M). Simultaneously satisfying
transport and pattern conditions will require a combined exception budget;
that conclusion is not silently included here.

## One root for every constituent at a regular occurrence

Let v=(x,t) be regular with U_v nonempty. Put J_v=[t c_x,t c_x+Pd),
L=Pd. Moving any R(8C,epsilon_3) pair of U_v to J_v/(rs) changes its
starting normalized argument by at most 8C and its scale ratio by at
most one. Its log-C2 bound becomes omega=k(8C)epsilon_3 from (3).
The union contains an eligible cluster through v, so it has another
prime label besides t. Under ell>=48P^2 and omega<=1/16, FAMILY-LIFT
gives one root beta_v, exact at v, with member comparisons for ALL U_v
on J_v/r. There is no loss of members, and their error can be bounded
by the ORIGINAL epsilon, not just omega. Indeed each member (a,r) belongs
to an original eligible cluster through (x,t), so it supplies an original
R(C,epsilon)(t,r;x,a) comparison. On J_v/(tr), the interval starts
exactly at c_x/r and its scale ratio is P^2/(tr)<=1. Its error is still
at most epsilon. Choose these as FAMILY's first-anchor comparisons and
use the coarse complete-union comparisons for its other links. FAMILY
retains each chosen first-anchor factor literally on J_v/r. The larger
omega is an existence certificate, not a member-error loss in this union.

This root coset is unique among roots exact at v with such errors on
these common domains. Two candidates share v and a non-t occurrence;
L>=48P^4 pays the common-grid length, and MERGE applies. In particular,
if each constituent base cluster has its own root exact at v, constructed
on the SAME J_v with member bounds at most omega, all these roots agree
as cosets. Changing representatives retains each constituent's original
left errors literally. Such constituent roots are available from its
base comparisons, with the smaller bound k(C)epsilon<=omega.

The particular greedy cover has additional coherence at v. For EVERY
constructed K_i containing v, either v belongs to F_i, in which case
the eligible F_i is contained in U_v, or v was assigned to i, in which
case S_v is contained in U_v and strongly intersects F_i subset K_i.
In either case U_v and K_i share actual occurrences with two different
labels. They also both contain v. Construct K_i's root exact at v on
J_v using its complete R(4C,epsilon_2) comparisons; the common-parent
budget is k(4C)epsilon_2<=16848C^6epsilon<=omega. MERGE identifies that
root with beta_v using a shared label different from t. Thus this ONE
root also retains the member comparisons of EVERY constructed cover
cluster through v, with their respective budgets unchanged. This argument
uses the greedy-cover witness; it does not apply to an arbitrary enlarged
cluster merely because it contains v.

This removes the multiple-branch loss at regular occurrences for this
common parameter level. It does not identify roots exact at different
designated labels, give roots to empty unions, or make arbitrary families
outside this eligible class compatible. The designated-only controls in
MERGE remain valid at exceptional occurrences or outside these hypotheses.

## What remains before improved edge retention

The estimates use only three bounded closure levels. They do not repeatedly
merge one family at a time, which would accumulate an unbounded error.
Their exceptional proportion is at most H_4/M among all NM occurrences;
the fixed-parameter assumption is essential. A growing C or shrinking eta
changes H_K and the smallness requirement epsilon<=10^(-12)C^(-8).
No uniformity for a growing propagation depth follows merely from (10).

The next bounded task is the simultaneous exception interface: choose one
lifting prime controlling irregular vertices, cover-cluster transport
failures and N_1/N_2 pattern failures for a prescribed finite collection
of parameter levels. Use the ACTUAL cover size bound (9), its parameters
(4C,epsilon_2), the regular-union parameters (8C,epsilon_3), and the
subsequent replication parameters. Track the thresholds needed for a
replicated target to enter a common terminal eligible class before using
its fixed regular root. Stop at a checked selection/replication interface,
then assess finite-region preservation and growing-depth budgets separately.

This does not revive the stopped active-only coverage recipe or blind
iteration of the delta^36 floor. No near-lossless lift, tall Heisenberg
tower, full nilsequence/U3 cancellation, quantitative RMS, twisted moment
M or Chowla is established. Liouville input production retains GRH and
earlier quadratic-claim dependencies. The local geometric and algebraic
claims are unconditional under their displayed supplied inputs.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the
covering and regular-root interface; `/root/derivative_audit` checked
ordered closure, tolerances and roots; `/root/derivative_check` checked
geometric overlap constants, greedy covering and exceptional counts.
These are preparation contributors, not independent lab reviewers. Prior
notes retain transitive attribution. Requested lab assessment: (1)--(10),
the common-parent root handoff and fixed versus growing parameters.
No canonical lab state, admission or scientific approval is changed.
