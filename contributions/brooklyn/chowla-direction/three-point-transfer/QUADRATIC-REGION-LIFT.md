# Compatible quadratic roots on a finite propagated region

The preceding notes separately supply clusters, a prime with controlled
exceptions, replication, and a sharp edge comparison from a supplied
witness. This note chooses one root at each vertex of a finite reachable
region and proves that those fixed roots preserve every internal retained
edge. A common terminal scale makes the source and target witness clusters
eligible for the same root construction.

The model is Cedric Pilatte,
[arXiv:2604.26564v1, Section 8.4, Claims 1-2 and the subsequent root construction](https://arxiv.org/html/2604.26564v1#S8.SS4).
Our elementary adaptation uses the graded quadratic constants proved in
the preceding notes and a common terminal parameter. No novelty claim
is made. This is an induced-region statement with explicit finite-depth
conditions, not all-graph edge retention or a long-tower theorem.

## Inputs and parameter conditions

Use the setup of [QUADRATIC-INITIAL-CLUSTERS.md](QUADRATIC-INITIAL-CLUSTERS.md):
a finite nonempty 1-separated set `A`, `M` prime labels in `[P,2P]`,
`P>=2`, physical centers `c_x=ell x`, `ell=P h`, and quadratic phases.
The supplied directed graph `Q_0 subset A^2 times calP^2` has

```text
|p x-q y|<=P/10,             R_1(p,q;x,y),
|Q_0|>=delta |A|M^2,         10/sqrt(M)<=delta<=1.
```

The definitions of `R_C`, `Box` and dilation `D_s` are unchanged.
Symmetrize to `Q=Q_0 union Q_0^op`, which has sharp positional relations
and satisfies `R_2`. Let

```text
n_0 = delta^4 M/5000,
kappa = 3 delta^5/200000.
```

Fix an integer `L>=0`, a number `0<tau<=1`, and `eta>0`. Define

```text
Lambda = 12288,
C_k = 16 Lambda^k              (0<=k<=L),
C_star = Lambda C_L,
eta_star = tau eta/2,
B = 512 C_star.
```

Assume

```text
eta M <= n_0 (tau/2)^L,
eta_star M >= 2(2C_star+1),
h>=P^2,          B^2<=h/(1000P^2).                  (1)
```

Apply [QUADRATIC-EXCEPTIONS.md](QUADRATIC-EXCEPTIONS.md) to the family
`calC={C_0,...,C_L,C_star}`, using `eta_C=eta` at the first `L+1`
parameters and `eta_(C_star)=eta_star`. Set all transport fractions to
`tau`, and set

```text
T_(1,C)=tau eta_C M/100,
T_(2,C)=(tau eta_C M)^2/100.                         (2)
```

Take the candidate-prime and seed sets from the initial-cluster note:
each candidate prime has at least `kappa |A|` seed points, each lying
in a `16`-cluster of size at least `n_0`. Let `E_v,E_t,E_p` be the actual
budgets defined in the exceptions note for these fixed covers and
thresholds. Require additionally

```text
E_v <= kappa |A|/8,
Delta = 8M^2 E_v+E_p+8E_t.                          (3)
```

All applications used here are permitted by (1). In particular,
`eta_C M>=2(2C+1)` for every parameter, and every cover/regularity
inversion parameter `64C` is at most `B`. For replication at `C_k`,
write `D_k=64C_k`. Then

```text
24D_k <=1536C_L < B,
tau eta M = 2 eta_star M >=8C_star+4 >4D_k+2.        (4)
```

Together with (2), these are the extra replication conditions. No
replication at the terminal parameter `C_star` is required. The initial
extraction's smallness condition also follows from (1).

## Region and conclusion

The exception lemma selects a prime `t`, a regular vertex set `A_reg`
and a symmetric retained graph `R subset Q` with `|Q minus R|<=Delta`.
Let `A_0` be the selected prime's original seed set intersected with
`A_reg`. By (3), `|A_0|>=kappa |A|/2`.

Form the undirected graph on `A_reg` in which two vertices are adjacent
when at least one labeled edge of `R` joins them. Let `V_j` be the set
of vertices of distance at most `j` from `A_0`, including isolated seeds.
There exist phases `beta_x` for all `x in V_L` such that

```text
D_t beta_x=v_x,
every edge of R with both endpoints in V_L satisfies R_2
  in the lifted configuration (c_x'=t c_x, h'=t h),
every edge of Q_0 intersect R with both endpoints in V_L
  retains its sharper R_1 condition.                (5)
```

In particular, at most `Delta` edges of `Q` internal to `V_L` are
excluded from the preservation assertion. This is an absolute count;
it is not a relative error bound in the number of internal edges.
The new interval length is `ell'=t ell`, so normalized positions remain
unchanged. No longer-interval Liouville correlation is inferred.

## Propagation to the terminal scale

We prove that a vertex at distance `k<=L` has a `C_k`-cluster through
its root occurrence `(x,t)`, of size at least `n_0(tau/2)^k`.
For `k=0`, the original seed cluster supplies this. For the induction,
choose an edge of `R` from a distance-`k` vertex `x` to a distance-`k+1`
vertex `y`. Symmetry permits this orientation. The source cluster has
size at least `eta M`, by (1), so the `C_k` cover supplies a cluster
`K` containing `(x,t)` with size at least that source size.

This cover cluster has parameter `64C_k`. The replication consequence
of QUADRATIC-EXCEPTIONS.md, valid by (2)-(4), supplies a target cluster
through `(y,t)` with parameter `12288C_k=C_(k+1)` and size at least
`tau |K|/2`. This proves the induction. Transporting comparisons use
`Q`; they need not themselves belong to `R`.

Every resulting cluster is also a `C_star`-cluster of size at least
`eta_star M`. For each `x in V_L`, define `U_x` to be the union of
**all** `C_star`-clusters of size at least `eta_star M` containing
`(x,t)`. This union is nonempty. Terminal regularity at `x` makes it a
complete `B=512C_star` cluster. Any one of its eligible constituent
clusters has at most `2C_star+1` occurrences per prime label, while its
size is at least `2(2C_star+1)`. Hence `U_x` has at least two labels.

Apply [QUADRATIC-LIFT.md](QUADRATIC-LIFT.md) once to `U_x`, exactly at
`(x,t)`. Its smallness condition is (1). This defines a single root
`beta_x`, before any particular incident edge is checked, and gives

```text
D_r beta_x-v_a in Box_(t h,t c_x/r)(B,B^2)
  for every (a,r) in U_x.                            (6)
```

## Every internal retained edge uses these fixed roots

Fix `e=(x,y,p,q) in R` with both endpoints in `V_L`. The propagated
cluster at `x` has parameter at most `C_L` and size at least `eta M`.
Use it as a `C_L`-cluster and choose its cover cluster `K` with
`(x,t) in K`. Then

```text
parameter(K)=64C_L<C_star,       |K|>=eta M.
```

Consequently `K` is itself eligible for the terminal union at `x`, so
`K subset U_x`. Replicating along `e` supplies a cluster `S'` through
`(y,t)` with

```text
parameter(S')=C_star,
|S'|>=tau |K|/2>=eta_star M.
```

Thus `S' subset U_y`. Its size exceeds the per-label bound
`2C_star+1`, so choose an occurrence `(b,r) in S'` with `r!=t`.
The replication construction supplies its paired source occurrence
`(a,r) in K` and an edge `(a,b,p,q) in Q`.

Formula (6) supplies the two member-error bounds for this pair. Since
`(x,t),(a,r)` belong to the complete `B`-cluster `U_x`, it also gives
the source positional bound `|t c_x-r c_a|<=B P^2 h`. The base edge is
sharp geometrically, and the witness transport satisfies `R_2` because
it belongs to `Q`. All hypotheses of
[QUADRATIC-EDGE-LIFT.md](QUADRATIC-EDGE-LIFT.md) now hold for the same
roots already fixed at `x,y`. It preserves the base edge's budgets
exactly: `(2,4)` for `Q`, or `(1,1)` if the edge was in `Q_0`.
This proves (5) simultaneously for all internal edges of `R`.

The argument uses containment in the terminal eligible unions, not a
claim that arbitrary overlapping clusters have the same root. No root
is chosen anew for a particular edge.
Witness and cluster members may lie outside `V_L` or `A_reg`: all
terminal unions and old phase comparisons use the full original `A`.

## A boundary consequence

If `L>=1`, some `j in {0,...,L-1}` satisfies

```text
#{e in R: exactly one endpoint lies in V_j} <= |R|/L,
#{e in Q: exactly one endpoint lies in V_j} <= |R|/L+Delta. (7)
```

Indeed adjacent vertices have distances from `A_0` differing by at most
one. A directed labeled edge of `R` therefore crosses at most one of
these cuts. Edges between unreachable vertices cross none, and no edge
joins a reachable vertex to an unreachable one. Summing the crossing
counts over `j` gives at most `|R|`; averaging proves the first bound.
The second adds at most `|Q minus R|`. Both orientations are counted as
separate directed edges throughout, so no additional factor of two is
required. Restricting the already chosen roots to this `V_j` preserves
its internal `R`-edges and retains at least `kappa |A|/2` vertices.

This is an absolute boundary bound. It does not supply a lower bound
for internal edge density or normalize the loss by `|V_j|`.

## Scope, controls and next step

The terminal enlargement is essential to this proof: the source cover
has parameter `64C_L` and its replicated target has parameter
`12288C_L`. Regularity only at the source parameter `C_L` would not
justify putting either whole cluster in the root's eligible union.
Likewise, a small seed count or a one-label target would not supply the
distinct witness required for sharp preservation.

All depth-dependent costs are displayed in (1)-(3). As `L` increases,
`C_star` grows geometrically and `eta` must shrink at least as fast as
the propagated size bound permits. The exceptional budgets, especially
their `eta_C^(-5)` and diameter factors, must be checked again. A claim
that these costs allow a particular growing depth or a repeated lift
does not follow from the finite argument alone.

A counterexample satisfying the inputs and budgets but admitting no
root assignment (5) would refute this deduction. This bounded study
stops at the compatible-region lift and the cut estimate (7). Next,
quantify the depth and boundary tradeoff and determine whether a lifted
region has sufficient edge density for an iterative lift-or-restrict
argument. A long tower, global structure, full nilsequence control,
weighted RMS centering and the full twisted moment M remain unproved.
No arithmetic cancellation estimate is established here.

[QUADRATIC-LIFT-OR-RESTRICT.md](QUADRATIC-LIFT-OR-RESTRICT.md) now supplies
the density alternative and a uniform sufficient cost calculation. It
tracks the original sharp graph and exposes the large depth dependence;
an iteration compatible with the required arithmetic scales is still pending.

## Attribution and requested check

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` formulated the
common terminal scale and synthesized the construction;
`/root/binary_transfer_audit` checked propagation, thresholds and fixed
root compatibility; `/root/triple_obstruction` checked the containment
argument, witness labels, boundary counting and scope. They are
preparation contributors, not independent lab reviewers. The scalar
propagation mechanism remains attributed to Pilatte and its cited work.

Requested lab check: verify (1)-(4), terminal eligibility of both witness
clusters, use of the same roots for all edges, and the directed cut count.
Evidence is a written deduction with contributor checks, not a numerical
experiment, formal build or independent lab validation. No canonical
lab state, admission or Chowla proof is claimed.
