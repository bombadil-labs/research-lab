# Cheap removal of pinned labels and the remaining cycle constraints

Removing the selected lifting prime from cell occurrences and graph-edge
labels costs only O(NM) graph edges and cell pairs. Every remaining cell
then allows ANY root choice at one member to extend uniquely throughout
the cell, and every remaining graph edge defines a bijection between
endpoint root fibers. This removes the pinning mechanism of the previous
finite control at a vanishing relative cost on fixed-density inputs.
It does not settle compatibility around cycles or retain JOINT's chosen
anchor events. Those are different requirements.

This continues [CELL-ROOT-COHERENCE](HEISENBERG-CELL-ROOT-COHERENCE.md),
pinned at `ec56fd11508b140dcb8ad7a68ef35359c54d06cb`, using its exact
cell lift, the coprime fiber bijection in
[FAMILY-LIFT](HEISENBERG-FAMILY-LIFT.md), and the fiber conventions of
[ROOTS](HEISENBERG-ROOTS.md). Original/transitive source attributions in
those notes remain in force. This is written contributor work awaiting
assessment, not an experiment, compiled proof, independent validation
or novelty claim. No near-all compatible assignment is asserted.

**Follow-up:** [CYCLE-CERTIFICATE](HEISENBERG-CYCLE-CERTIFICATE.md)
gives a sufficient test for an actual balanced cycle to act identically
on every root class, with primitive integer dilations and explicit
error/length costs. Coverage by such cycles remains unproved.

## Uniform loss and degree budget

Let Q be a supplied sharp graph on N normalized 1-separated vertices,
with M available prime labels in [P,2P]. Let B_j be pairwise disjoint
occurrence cells, with at most one occurrence of each label in each
cell, sizes n_j>=eta M, total mass S>=sigma NM, and the fine-complete
hypotheses of CELL-ROOT. Suppose every vertex has actual Q outgoing
degree at least mu M^2. Fix ANY available lifting prime t.

Delete from Q all edges (x,y,p,q) with p=t or q=t. Delete all cell
occurrences (x,t). Write Q^-, B_j^- for the restrictions. Then

```text
|Q minus Q^-|<=2NM,
deg_(Q^-)(x)>=mu M^2-2M,
sum_j |B_j^-|>=S-N,
|B_j^-|>=n_j-1.                                          (1)
```

For each source x, sharp geometry permits at most one target for each
(p,q), leaving at most2M outgoing edges with a t-label. Disjoint cells
contain at most N occurrences labeled t. Each affected cell loses at
most2(n_j-1)<=2M ordered distinct pairs, so their total pair loss is
at most2NM. All retained geometry, fine comparisons, integral factors
and extraction metadata are inherited unchanged. Symmetry is retained
if Q was symmetric. No vertices are removed.

In particular, for

```text
M>=max(4/mu, 2/sigma, 3/eta),                            (2)
```

the minimum degree stays at least mu M^2/2, cell mass is at least
sigma NM/2, every cell retains at least eta M/2 members and at least
two members. There is no new vertex-core pruning at this step. For a
graph of density delta, the edge-loss fraction is at most2/(delta M).
If the original ordered cell-pair mass is comparable to NM^2, its lost
fraction is O(1/M) as well. These are fixed-parameter scale estimates.

These statements do NOT preserve JOINT-INCIDENCE's previously selected
t-anchor events: those events use precisely the occurrences (x,t)
deleted here. A vertex represented only by that occurrence also loses
its cell representation. Total remaining represented vertices number
at least(S-N)/M, but a particular seed set need not survive. The present
reduction is an alternative gluing interface, not automatic composition
with the earlier designated-anchor lift.

For a candidate set of K lifting primes, fixed nonnegative edge weights
have average deleted weight at most2W_Q/K. This follows because each
edge has at most two labels. Fixed occurrence weights have average loss
at most W_occ/K; fixed ordered distinct cell-pair weights have average
loss at most2W_pair/K. If these totals are positive, summing the three
normalized losses shows that some candidate has each loss at most
5/K of its respective total. Omit zero-total terms. The weights must
be fixed BEFORE choosing t, and this does not preserve a t-dependent
anchor certificate. If a chosen prime occurs in none of the relevant
labels, these cuts are empty, but global compatibility still needs proof.

## Every remaining cell has unrestricted choice at one member

Write F_t(g Lambda) for the finite set of exact t-root cosets of
g Lambda. It has t^5 elements; it is a coset set, not a quotient group.
For one remaining cell use CELL-ROOT's supplied common-root data

```text
D_(r_i)gamma=e_i g_i h_i,                  h_i in Lambda,
F_ij(v)=e_i(r_jv)^(-1)e_j(r_iv)=E_ij(v).                  (3)
```

For ANY root class eta in F_t(gamma Lambda), define a member class by

```text
Phi_i(eta)= e_i(./t)^(-1) D_(r_i)eta Lambda.              (4)
```

This is well-defined: changing an eta representative by a right Lambda
factor changes (4) only by an integral right factor. Its t-dilate is
g_i modulo Lambda, by (3). Its pair comparisons retain E_ij(./t)
literally, since the two dilations of eta commute and cancel in order.

Since r_i!=t, the coprime map D_(r_i) is a bijection between the
corresponding t-root fibers. Left multiplication by the fixed factor
e_i(./t)^(-1) is also a bijection of the relevant fibers. Consequently

```text
Phi_i: F_t(gamma Lambda) -> F_t(g_i Lambda)
is a bijection for EVERY remaining member i.              (5)
```

Thus prescribing ANY exact t-root at one member chooses a unique eta
class and uniquely determines the other member classes. Conversely any
assignment preserving all the cell pair comparisons agrees with this
extension: the two non-t pair labels give the same endpoint bijections.
There is no t^5 pigeonhole loss in extension from one prescribed member.
Arbitrary representatives may add integral right factors to the pair
identities; their left factors remain exactly the supplied ones.

Before deletion, a member label r_i=t could instead pin its output
class, because D_t eta has a fixed coset. This is exactly why deleting
that label changes the local compatibility problem. Two prescribed
member roots can still disagree: flexibility at ONE member is not
extension of an arbitrary assignment at several members.

## Each remaining actual graph edge is a bijective constraint

For e=(x,y,p,q) in Q^-, keep its original ordered identity

```text
D_q g_x=E_e D_p g_y gamma_e,              gamma_e in Lambda.
```

Given beta_x in F_t(g_x Lambda), form

```text
zeta=E_e(./t)^(-1)D_q beta_x Lambda.
```

Its t-dilate is D_p g_y modulo Lambda. Since p!=t, the bijection D_p
on t-root fibers gives a UNIQUE beta_y with D_p beta_y Lambda=zeta.
Because q!=t too, the resulting map

```text
T_e: F_t(g_x Lambda) -> F_t(g_y Lambda)                   (6)
```

is a bijection. Satisfying (6) is precisely preserving the edge with
its original left factor E_e(./t) and an integral right factor.
Its metadata and full enlarged-domain norms then transfer exactly by
CELL-ROOT. No numerical enumeration of the t^5 classes is needed to
state or prove this reduction. Choosing a root arbitrarily at each
vertex does not in general satisfy these constraints.

## Where the remaining compatibility resides

Use one variable with domain F_t(g_x Lambda) for each graph vertex,
and one variable with domain F_t(gamma_j Lambda) for each cell.
Each retained cell occurrence imposes the bijection (4), and each
retained Q edge imposes (6). Root choices satisfying all these constraints
give simultaneous exact cell lifts and preserved graph edges.

In a connected component choose a spanning tree and a root variable.
Tree propagation gives, for every variable v, a bijection tau_v from
the root variable's fiber to v's fiber. For every non-tree constraint
T:v->w, define the permutation of the root fiber

```text
H_T=tau_w^(-1) T tau_v.                                  (7)
```

All constraints are simultaneously satisfiable if and only if the
permutations H_T have a COMMON fixed point. This follows directly from
substitution; tree constraints hold by construction. The permutations
describe the effect of following constraints around cycles, often called
holonomy. Individual fixed points for separate cycles are insufficient
unless one root class is fixed by them all. The formulation uses finite
bijections, not a normal-subgroup or additive-kernel assumption.

Within a single cell all such cycle constraints are consistent, by
(4)--(5); all t^5 choices at one member extend. Cycles passing through
different cells or actual graph edges are the remaining issue. The
current hypotheses do not establish that their H_T are identities,
have a common fixed point, or can be repaired at small weighted cost.
Generic arbitrary permutations are not claimed to be realizable by
the present polynomial/geometric data.

Retaining a spanning tree alone does not retain a useful fraction of
a dense graph. Also deleting one cell incidence can lose many fine
pairs, so an unweighted count of deleted constraints is not the needed
research budget. Any further selection must price actual Q edges,
cell pair/member mass and the resulting degree together. No generic
random-fiber argument with a t^5-dependent loss is a substitute.

## The preceding obstruction is paid for, not amplified

In CELL-ROOT's two-private-family control, forcing the cross-anchor
cell to lift requires deleting all2(n-1) directed anchor edges in at
least one private family: keeping even one at each anchor forces its
contradictory residues. Deleting the y-anchor star is sufficient, by
setting beta_y=1 and retaining all other old roots. The exact minimum
is therefore2(n-1) out of2n(n-1), or1/n of its Q edges. Dropping that
anchor occurrence from its private cell leaves an exact n-1 member
cell and permits the cross-anchor cell to lift. The t-label cut in (1)
deletes both anchor stars and their private occurrences, also at O(1/n)
relative cost, so that construction does not refute the present route.

Each private vertex in that control has degree n-1<=M and the graph
has density(n-1)/M^2<=1/M. Stacking such private families does not
produce a fixed muM^2 degree core or a fixed-density obstruction.
Conversely, this cheap repair does not show that EVERY possible root
conflict is incident to a t-label; the inter-cell cycles in (7) remain.

The next bounded test is a cycle-consistency or weighted repair estimate
for these ACTUAL bijections. Before proposing one, state the cycle's
ordered dilations, errors, right factors and common domain. In particular,
balanced scalar label products alone do not yet prove trivial holonomy.
If using avoidance of exceptional primes, first exhibit an integral
obstruction invariant and a proved coefficient-height bound: the current
left-error catalog does not bound orbit/right-factor coefficients.
Do not infer that most lifting primes avoid every obstruction without it.

Full nilsequence/U3 cancellation, quantitative RMS, full twisted M and
Chowla remain unresolved. Liouville inputs retain GRH and the earlier
contributor quadratic-claim dependencies. Neither the stopped density
iteration nor the coupled seed/depth prescription is repaired here.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the
fiber-constraint and cycle formulation; `/root/derivative_audit` derived
the flexible-cell parameterization and pruning/degree bounds;
`/root/derivative_check` derived the exact repair cost and checked the
sparse-control and coefficient-height limitations. They are preparation
contributors, not independent lab reviewers. Requested assessment:
(1)--(7), the distinction from selected-anchor incidence, and the
remaining weighted cycle requirement. No canonical lab state is changed.
