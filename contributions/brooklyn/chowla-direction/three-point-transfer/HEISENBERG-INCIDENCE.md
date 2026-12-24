# A positive-density one-step Heisenberg lift

A dense supplied comparison graph has a one-step lift retaining a fixed
positive density of its directed edges, under the explicit length, tolerance
and prime-count conditions below. The new ingredient is to prune low-degree
vertices before constructing seeds. Seeds then meet many old edges, and
transport averaging supplies many replicated witnesses. Target occurrences
can be inactive. Bounded root lists give a simultaneous choice at vertices.

This completes the one-step eligible-edge question posed in
[HEISENBERG-MERGE.md](HEISENBERG-MERGE.md), at
`10af2101f12445a4cb85b81bcf1f275919f7cdc9`. It does not prove near-all
retention or a growing-height lifting tower. The density certificate is a
constant times delta^36, so repeated use introduces a serious density cost.
No correlation on an enlarged parent interval is inferred.

**Follow-up:** [HEISENBERG-DEPTH-BUDGET.md](HEISENBERG-DEPTH-BUDGET.md)
retains both supplied edge orientations without increasing the error,
then shows that blind iteration of this density floor certifies only
O(log log M) levels. This is a certificate limit, not actual impossibility.

The source strategy is Pilatte,
[arXiv:2604.26564v1, Section 8.4](https://arxiv.org/html/2604.26564v1#S8.SS4),
including its transport-failure count. The finite averaging mechanism is
also written in [QUADRATIC-EXCEPTIONS.md](QUADRATIC-EXCEPTIONS.md).
Here disjoint initial clusters, a minimum-degree core and bounded root lists
replace a general cluster cover for ONE step. The Heisenberg polynomial
conventions are MRTTZ,
[arXiv:2007.15644v3, Definition 4.9 and Appendix C](https://arxiv.org/html/2007.15644v3).
The specific noncommutative inputs are the contributor FAMILY-LIFT,
REPLICATION, ROOTS, EDGE-LIFT and MERGE notes linked below. Their validity
is an explicit dependency, not independently re-proved here.

This is written contributor work awaiting lab assessment. No novelty,
independent validation, numerical experiment or compiled formal proof is
claimed. The finite implication needs no GRH under its inputs; producing
the Liouville input graph retains GRH and the earlier quadratic-claim
dependencies. Full nilsequence/U3 cancellation, RMS, M and Chowla remain open
obligations of this contribution.

## Inputs, constants and conclusion

Let A be a finite nonempty 1-separated set of normalized positions, N=|A|,
with fixed Heisenberg polynomial maps g_x, physical starts c_x=d x,
d=P ell and P>=2. Let calP contain M primes in [P,2P]. Supply a SYMMETRIC
directed graph Q subset A^2 times calP^2 with distinct endpoint vertices,
at least delta N M^2 edges, and 0<delta<=1. Every e=(x,y,p,q) supplies

```text
|p x-q y|<=P/10,
D_q g_x=E_e D_p g_y Gamma_e,                   Gamma_e in Lambda,
||log E_e||_(ell,[c_x/q,c_x/q+ell)) <= 10rho.              (1)
```

All identities are polynomial identities on R; the norm is the scaled
log-C2 norm from REPLICATION. Require ell>=48P^2 and 0<rho<=10^(-15).
Symmetrization of the original 9rho graph is permitted by EDGE-LIFT, but
the proof below uses the displayed symmetric 10rho input throughout.

Define the fixed constants

```text
delta_0=delta/2,        alpha=delta_0^4/5000,
kappa=3 delta_0^5/200000,
tau=kappa^2 delta/16,   eta=tau alpha,
A_eta=11700/eta+105300/eta^2.                            (2)
```

Assume

```text
M >= max(10000 delta_0^(-4), 100/eta, 16 A_eta/(kappa delta)). (3)
```

There is a nonempty core A' subset A, N'=|A'|, a prime t in calP,
a vertex set V subset A', one fixed root beta_x for each x in V, and a
directed edge set E_lift subset Q with endpoints in V such that

```text
D_t beta_x = g_x h_x,                         h_x in Lambda,
|E_lift| >= kappa delta eta^2 N' M^2 / 80000,
D_q beta_x(z)=E_e(z/t) D_p beta_y(z) gamma_e(z),
gamma_e in Lambda,                           e=(x,y,p,q) in E_lift. (4)
```

The error E_e(z/t) is retained LITERALLY. On
[t c_x/q,t c_x/q+t ell), at scale t ell, it has exactly the old norm
bound. Physical starts and scale lift to c'_x=t c_x, d'=t d,
ell'=t ell, preserving sharp geometry. Since |V|<=N', (4) also supplies
the displayed fixed positive density relative to |V|. No symmetric output
set is asserted; the conclusion counts directed labelled edges.

## Pruning makes seed cardinality useful

Iteratively delete a vertex whose current outgoing degree is less than
delta M^2/4, along with its incident edges. Symmetry makes incoming and
outgoing degrees equal. At each deletion fewer than delta M^2/2 directed
edges are removed. Thus, in total, fewer than delta N M^2/2 edges are
deleted. The remaining induced symmetric graph Q' is nonempty, and

```text
|Q'| >= delta N M^2/2 >= delta_0 N' M^2,
deg_out,Q'(x) >= delta M^2/4              for every x in A'. (5)
```

Restriction preserves the fixed polynomial maps, actual errors and every
retained analytic datum. No new graph edges are declared. All further
comparability counts are taken in A', with N' as the ambient cardinality.

Apply [HEISENBERG-FAMILY-LIFT.md](HEISENBERG-FAMILY-LIFT.md) to Q' at
density delta_0. To match its original 9rho notation without dropping a
reversal cost, use

```text
rho_F=10rho/9,
sigma=24rho_F+576rho_F^2,
epsilon=20sigma < 10^(-12).                             (6)
```

Then 9rho_F=10rho, and its length, tolerance and size conditions follow
from (3) and the displayed input bounds. It supplies disjoint occurrence
clusters K, each with at least n_0=alpha M members, at most one per label,
and a candidate set calS of at least kappa M primes. For each t in calS,
the seed set B_t={x:(x,t) belongs to a selected K} has size at least
kappa N'. The actual family maps and comparison windows are retained.
REPLICATION's source-domain conversion makes every K a complete
R(1,epsilon)-cluster; do not replace epsilon by sigma.

By (5), for EVERY candidate t the number of directed old edges leaving
B_t is at least kappa delta N'M^2/4. Their other endpoints need not be
seeds. This one-sided incidence is the reason the active-only coverage
obstruction does not prevent the present argument.

## Transport failures averaged over the same seed labels

For a selected cluster K and fixed p,q, let m_K(p,q) be the number of
occurrences (a,r) in K with (a,b,p,q) in Q' for some b. Sharp geometry
and 1-separation make b unique. For e=(x,y,p,q) with x in B_t, the
cluster K_t(x) containing (x,t) is unique by disjointness.
Call this edge transport-bad if m_(K_t(x))(p,q)<tau |K_t(x)|.

For fixed K,p,q, each pair (e,t) counted in this bad event corresponds
to a transportable occurrence (x,t) in K. There are at most m_K(p,q)
such pairs, hence fewer than tau |K| on the bad indicator. Consequently

```text
sum_(t in calS) #{transport-bad edges at t}
 <= tau M^2 sum_K |K| <= tau N'M^3.                    (7)
```

Choose a candidate t with at most the average number of bad edges. Since
|calS|>=kappa M, its loss is at most
tau N'M^2/kappa=kappa delta N'M^2/16. No independence or Markov factor
is needed. Its seed edge lower bound still holds, since it holds for all
candidates.

Use [HEISENBERG-REPLICATION.md](HEISENBERG-REPLICATION.md) at C=1,
epsilon from (6), on Q' and A'. Every graph edge satisfies R(1,epsilon)
because 10rho<=epsilon. For this FIXED t, discard edges failing either
threshold N_1<=eta M/100 or N_2<=eta^2 M^2/100. Its actual pattern-count
sums bound this additional loss by

```text
A_eta N'M <= kappa delta N'M^2/16.                     (8)
```

The last inequality is (3). These counts use the full comparability
relation on A', not just its Q' edges. They count pattern failures;
(7), separately, counts missing transports. Only the forward direction
is required here. At least

```text
|E_good| >= kappa delta N'M^2/8                        (9)
```

outgoing seed edges survive both losses.

## Actual transported witnesses and roots on canonical parents

For e=(x,y,p,q) in E_good, let S_e be the transportable subset of K_t(x).
It contains (x,t), has size n>=tau |K_t(x)|>=eta M, and inherits complete
R(1,epsilon). Every member has its actual sharp Q' transport. By (3),
eta M>=100>6, so REPLICATION applies with the thresholds just enforced.
It supplies a complete R(12,nu) target S'_e containing (y,t), of size
at least eta M/2, with an actual source preimage for every member.
The inherited one-per-label property ensures a member with label r!=t.

We choose all roots on canonical parent intervals J_v=[t c_v,t c_v+L),
L=Pd=P^2 ell. For each seed x choose a root for its FULL source cluster,
exact at (x,t), rather than choosing a root anew for each outgoing edge.
Convert its R(1,epsilon) pair comparisons to J_x/(rs). The starting
normalized offset is at most one, and the scale ratio is at most one,
so the error is at most k(1)epsilon=(5/2)epsilon. FAMILY-LIFT's two-anchor
lemma yields a root whose member errors on J_x/r have that bound.
All required lengths are paid by L>=48P^4. Source clusters have at least
two distinct labels.

For each target S'_e, REPLICATION already gives this same canonical
construction on J_y, with member error at most k(12)nu=85nu.
Its constants at C=1 obey

```text
f<=61epsilon,       B_2<=439200epsilon,
nu=2B_2+4B_2^2 <=880000epsilon,
omega=75000000epsilon <=7.5*10^(-5).                   (10)
```

Thus omega bounds both the source and target member errors. The B,B_2
smallness conditions, root tolerance <=1/16, and all length conditions
are satisfied. This prescribes a smaller FIXED initial tolerance, with
its corresponding extraction density and threshold costs. It does not
improve an already produced coarse graph retrospectively.

## Checking edge eligibility on the actual intervals

For a good edge choose one target member (b,r), r!=t, and its actual
preimage (a,r). Let beta_x be its source seed root and beta_y its target
family root. The member and witness comparisons are

```text
D_r beta_x=a_0 g_a A_0,       D_r beta_y=b_0 g_b B_0,
D_q g_a=F D_p g_b C_0,                A_0,B_0,C_0 in Lambda. (11)
```

The member errors have norm <=omega on J_x/r and J_y/r at scale L/r.
F has norm <=10rho<=epsilon on [c_a/q,c_a/q+ell). On the lifted base
interval I=[t c_x/q,t c_x/q+t ell), use the ordered identity from
[HEISENBERG-EDGE-LIFT.md](HEISENBERG-EDGE-LIFT.md). Its auxiliary pulled
left factor is

```text
a_0(qz/r) F(z/r) b_0(pz/r)^(-1).                       (12)
```

Relative to their original intervals, the three normalized argument
ranges are respectively [0,4], [-1,3], and [-1/5,21/5]; scale ratios
are at most 4,2,4. The second bound uses
|t c_x-r c_a|<=Pd from the SOURCE cluster. The third uses the base sharp
geometry |p c_x-q c_y|<=Pd/10. No narrow-window assertion about the
replicated target member b is needed.

Taylor extension of degree-two log coordinates gives respective norm
bounds 16omega, 6epsilon, and 17omega. Each is at most 20omega. Step-two
BCH bounds the log-C2 norm of (12) by

```text
60omega+4800omega^2 <=0.004527 <1/4.                   (13)
```

The old pulled error E_e(z/t) has norm <=10rho<1/4. The common interval
has length t ell>=3tr, since ell>=48P^2>=3r. ROOTS therefore applies
to the two dilation labels t,r and gives the last line of (4), with
the old error unchanged. The right factor is only proved integral;
no H_Q refinement or longer-interval correlation is asserted.

## One fixed root per vertex

At each vertex v collect its seed family, if present, and every incoming
S'_e, e in E_good. Each is exact at (v,t), uses the same J_v, has size
at least eta M/2, and obeys |r c_a-t c_v|<=12Pd. All member errors are
bounded by omega. These lists are finite and fixed before branch selection.

Apply [HEISENBERG-MERGE.md](HEISENBERG-MERGE.md) with D=12, B=25 and
minimum size eta M/2. The hypothesis M>=100/eta in (3) gives at most
K_0=100/eta distinct root classes per vertex. Selecting a representative
of a class changes only integral right factors in member and edge
comparisons, preserving their left factors and eligibility.

Every edge in E_good has a certified pair of endpoint classes by
(11)--(13). Choose one class uniformly and independently at each vertex
having a nonempty list. Since endpoints are distinct, each good edge is
retained with probability at least K_0^(-2). Some joint choice retains
at least |E_good|/K_0^2, which by (9) is the count in (4). Keep its actual
certified edges and use the selected root once per vertex. This establishes
positive eligible mass AND a simultaneous fixed-root lift for one step.

## Limits and the next decision

The minimum-degree restriction was essential to the incidence argument:
seed cardinality in the unpruned graph alone did not bound seed edge mass.
Requiring both endpoints to be original seeds would reintroduce the
active-only obstruction. Replacing actual transports by shared labels
would invalidate (7), (11), and the witness claim. Ignoring branch choices
would not give one fixed root at a vertex. The displayed calculations
account for each of these issues separately.

For fixed delta, the thresholds and density losses are fixed before the
scale limit. However alpha is a constant times delta^4, kappa a constant
times delta^5, tau a constant times delta^11 and eta a constant times
delta^15. Thus the output density certificate in (4) is a constant times
delta^36. This is a lower-bound certificate, not an upper bound on actual
retained density. It cannot be treated as retaining one fixed density
through a number of steps tending to infinity.

The next bounded task is to audit composition at the actual required
height and identify the best density-preserving improvement. In particular,
compare this branch selection with a regular-union construction that could
make roots unique outside a small exceptional set; account for covering,
transport and interval losses instead of iterating (4) blindly. Check which
growth of depth the present density/prime-count certificates permit before
proposing a new theorem. Stop at that budget or improved retention interface.
The present result does not itself supply a tower, global nilsequence
structure, full U3 decay, quantitative RMS, moment M or Chowla.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` formulated the
core/seed route and canonical-domain synthesis; `/root/derivative_audit`
also derived the core/transport argument and checked tolerance and density
costs; `/root/derivative_check` checked counting, witnesses and branch
selection. These are preparation contributors, not independent lab reviewers.
Earlier notes retain transitive attribution. Requested lab assessment:
(1)--(13), especially the positive eligible-edge count and actual domain
handoff, keeping a one-step lift distinct from a growing-height tower.
No canonical lab state, admission or scientific approval is changed.
