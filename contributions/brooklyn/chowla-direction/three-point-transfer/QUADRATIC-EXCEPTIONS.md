# Simultaneous exceptions for one quadratic lifting prime

This note combines the existing regularity, pattern-count and covering
estimates to choose one prime with a controlled exceptional set. It also
turns the conditional replication lemma into a conclusion for every edge
outside that set, under additional displayed thresholds. It does not yet
show that the actual lifted phases preserve those edges.

The model is Cedric Pilatte,
[arXiv:2604.26564v1, Section 8.4, equations (42)-(45)](https://arxiv.org/html/2604.26564v1#S8.SS4).
The adaptation below retains the ordered quadratic relation, the cover's
actual parameter, and explicit error budgets rather than adopting the
source's scalar constants unchanged. No novelty claim is made.

## Inputs and budgets

Use the finite nonempty 1-separated configuration `A`, prime set `calP`
of size `M`, phases, physical centers `c_x=ell x`, `ell=P h`, and ordered
relations `R_C` defined in [QUADRATIC-PATTERNS.md](QUADRATIC-PATTERNS.md).
Assume `P>=2` and `h>=P^2`. Start with any directed graph
`Q_0 subset A^2 times calP^2` whose quadruples satisfy

```text
|p x-q y|<=P/10,          R_1(p,q;x,y).
```

Write `e^op=(y,x,q,p)` for `e=(x,y,p,q)` and put
`Q=Q_0 union {e^op:e in Q_0}`. Reversal of `R_1` implies `R_2`, so
`Q` is symmetric and every edge satisfies `R_2` as well as the same
sharp positional bound. We do not assert that reversed edges satisfy
`R_1`. Sharp geometry implies that fixed `x,p,q` permit at most one
target `y`: the allowed interval has length `P/(5q)<=1/5`.
The analogous uniqueness holds for incoming edges.

Let `calS` be a nonempty subset of the prime labels, of size `s`. For
each `r in calS`, suppose a set `B_r subset A` of seed points has size at least
`sigma |A|`, where `sigma>0`. These seeds and the set `calS` are fixed
before selecting the lifting prime. The preceding
[initial-cluster note](QUADRATIC-INITIAL-CLUSTERS.md) supplies such data,
with `s>=kappa M`, `sigma=kappa=3 delta^5/200000`, under its hypotheses.
Its original clusters remain available after symmetrizing the edge set.

Fix a finite nonempty set `calC` of parameters `C>=2`. For each `C`,
choose `eta_C>0`, `0<tau_C<=1`, and thresholds `T_(1,C),T_(2,C)>0`.
Assume

```text
eta_C M >= 2(2C+1),
(64C)^2 <= h/(1000P^2).                              (1)
```

Before choosing the prime, fix a cover `(K_(i,C))` from
[QUADRATIC-COVERING.md](QUADRATIC-COVERING.md).
Each of its clusters has parameter `D_C=64C` and size at least `eta_C M`.
It covers every eligible `C`-cluster occurrence with cardinality domination.
Let `L_C=sum_i |K_(i,C)|`. Let `I_C` be the number of occurrences that
are not `(C,eta_C)`-regular, with regularity defined in that note: the
union of eligible clusters through the occurrence is empty or a
`512C`-cluster. The proved estimates give

```text
L_C << |A|M+C^9 eta_C^(-5)|A|,
I_C << C^9 eta_C^(-5)|A|.                             (2)
```

The actual finite counts, rather than unspecified implicit constants,
define the following budgets:

```text
E_v = (1/s) sum_C I_C,
E_t = (M^2/s) sum_C tau_C L_C,
E_p = 2 sum_C [117 D_C^3 |A| M^2/T_(1,C)
             +1053 D_C^5 |A| M^3/T_(2,C)].           (3)
```

## Selection statement

There exists `pstar in calS`, a regular set `A_reg subset A`, and a
symmetric subset `R subset Q` such that

```text
|A minus A_reg| <= 4 E_v,
|B_pstar intersect A_reg| >= sigma |A|-4 E_v,
|Q minus R| <= 8 M^2 E_v+E_p+8 E_t.                 (4)
```

Every edge `e=(x,y,p,q)` in `R` has `x,y in A_reg`. For every `C in calC`,
both `e` and `e^op` satisfy the pattern-count bounds

```text
N_1(e;pstar;D_C) <= T_(1,C),
N_2(x,p,q;pstar;D_C) <= T_(2,C),                     (5)
```

These counts keep all relation witnesses in the full configuration;
`Q` is only their outer base-edge set. The final argument specifies the
parameter used in the definitions
in QUADRATIC-PATTERNS.md. Moreover, every cover cluster `K_(i,C)`
containing `(x,pstar)` has at least `tau_C |K_(i,C)|` occurrences `(a,r)`
for which `(a,b,p,q) in Q` for some `b in A`. The reversed statement
holds for every cover cluster containing `(y,pstar)`.

The right sides in (4) are not automatically small. For example,
`E_v<=sigma |A|/8` preserves at least half the seed lower bound.
For a loss fraction at most `epsilon` relative to `Q`, one must separately
verify `8M^2 E_v+E_p+8E_t<=epsilon |Q|`. If only the density bound
`|Q|>=delta |A|M^2` is used, replacing `|Q|` by that lower bound is a
sufficient condition. No density denominator is suppressed.
Regular seed points need not retain incident edges in `R`, or belong to
an eligible cover cluster. In the initial-cluster application, seed
membership refers to the original phase clusters, not to a cluster
formed from retained graph edges.

## Proof: regularity and pattern failures

Choose `pstar` uniformly from `calS`. Declare `x` bad if `(x,pstar)`
is irregular for at least one parameter in `calC`. The union bound gives
an expected number of bad vertices at most `E_v`.

For every fixed `pstar`, the two pattern-count estimates applied to `Q`
at parameter `D_C` bound the number of edges violating (5) by

```text
117 D_C^3 |A|M^2/T_(1,C)
 +1053 D_C^5 |A|M^3/T_(2,C).
```

These applications are valid because `Q` satisfies `R_2`, hence `R_(D_C)`,
and (1) supplies the inversion smallness at `D_C`. Taking the union over
`C` and both orientations gives at most `E_p` failures. This bound holds
for every prime in `calS`, with no probabilistic independence needed.

## Proof: transport failures and the same prime

For a fixed cover cluster `K=K_(i,C)` and fixed labels `p,q`, let

```text
m_K(p,q) = #{(a,r) in K: (a,b,p,q) in Q for some b in A}.
```

Call `e=(x,y,p,q)` forward-bad at `pstar` if some cover cluster `K_(i,C)`
contains `(x,pstar)` and has `m_K(p,q)<tau_C |K|`. For fixed `K,p,q`,
the number of pairs `(e,pstar)` with `e in Q`, `pstar in calS`, and
`(x,pstar) in K` is at most `m_K(p,q)`. Indeed each such pair corresponds
to one transportable occurrence in `K`, and the target `y` is unique.
Thus on this cluster's bad indicator the count is at most `tau_C |K|`.
Summing over the `M^2` label pairs and all clusters, then dividing by
`s`, bounds the expected number of forward-bad edges by `E_t`.
Multiple cover memberships only overcount in this union bound.

Because `Q` is symmetric, the expected number of edges that are
forward-bad themselves or whose reverses are forward-bad is at most
`2E_t`. Markov's inequality at factor four gives, simultaneously for
at least one prime,

```text
number of bad vertices <= 4E_v,
number of bad transport edges in either direction <= 8E_t.
```

Each failure event has probability at most `1/4`, so their union cannot
exhaust `calS`. A zero expected budget means the corresponding count
vanishes for every prime and requires no division by zero.

Fix such a prime, let `A_reg` be the complement of its bad vertices,
and remove from `Q` all edges incident to a bad vertex, failing either
direction of (5), or bad for transport in either direction. The result
is symmetric. Each vertex has at most `M^2` outgoing and `M^2` incoming
edges by sharp target uniqueness. Incident-edge losses are therefore
at most `2M^2(4E_v)`. Adding the other losses proves (4). Intersecting
the original seed set with `A_reg` proves the seed bound.

## Consequence for replication inside the cover

For a particular `C`, suppose in addition that

```text
(24D_C)^2 <= h/(1000P^2),
tau_C eta_C M > 4D_C+2,
T_(1,C) <= tau_C eta_C M/100,
T_(2,C) <= (tau_C eta_C M)^2/100.                    (6)
```

Take a retained edge `(x,y,p,q)` and any `K=K_(i,C)` containing
`(x,pstar)`. Its transportable subset `S_1` contains `(x,pstar)` because
the edge belongs to `Q`, has size `n>=tau_C |K|`, and is a complete
`D_C`-cluster. Every occurrence has a unique sharp transport supplied
by `Q`, with relation `R_2`, hence `R_(D_C)`. By (5)-(6), its two failure
counts are at most `n/100` and `n^2/100`. The selection lemma in
[QUADRATIC-REPLICATION.md](QUADRATIC-REPLICATION.md) therefore produces
a target cluster containing `(y,pstar)`, of size at least
`tau_C |K|/2` and parameter `192D_C=12288C`.

This is a conclusion for every retained edge and every such cover
cluster, when (6) holds. It does not require the individual transport
edges to belong to `R`; membership in `Q` supplies their comparisons.
Repeated uses need new size and smallness checks. The output parameter
must not be confused with the parameter `D_C` used in the pattern counts.

These requirements are compatible for a fixed finite parameter family:
if `s>=kappa M` with fixed `kappa>0`, and `C,eta_C,sigma` are fixed,
then (2) makes `E_v/|A|=O(1/M)`. Choose fixed small `tau_C>0` and take
the thresholds in (6) at their upper bounds. Then
`E_p/(|A|M^2)=O(1/M)` and
`E_t/(|A|M^2)=O(sum_C tau_C/kappa)` as `M` grows, with constants depending
on the fixed family. First choosing the transport fractions small and
then `M` large makes the relative loss small for a fixed positive edge
density, while preserving seeds and satisfying the size conditions.
The separate hypotheses on `h` must also hold. This observation does
not cover a growing family, growing diameters or arbitrarily long towers.

## Controls, remaining work and attribution

Using only directed `Q_0` would not justify a symmetric retained set or
the bound for reversed failures. Omitting sharp geometry would lose the
unique-target transport count and the `M^2` vertex-degree bound. A large
number of memberships in overlapping cover clusters is paid for by
`L_C`; it is not assumed to be one. These are explicit failure controls.
A supplied configuration violating (4) under these hypotheses would
refute the selection claim. This bounded investigation stops at the
selection estimate and its conditional replication consequence.

[QUADRATIC-EDGE-LIFT.md](QUADRATIC-EDGE-LIFT.md) now proves the sharp
actual lifted-edge comparison from a supplied replicated witness.
[QUADRATIC-REGION-LIFT.md](QUADRATIC-REGION-LIFT.md) supplies compatible
fixed roots on a finite reachable region, under explicit terminal-scale
and size conditions. It preserves every internal retained edge and gives
an absolute boundary bound. Quantitative depth and iteration losses
remain to be assessed. A long tower, global structure, full nilsequence control,
weighted RMS centering and the full twisted moment M also remain open
obligations of this research route. No new arithmetic cancellation is
established here.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` formulated the
combined budgets, symmetrization and replication consequence;
`/root/binary_transfer_audit` checked the counting and simultaneous
selection; `/root/triple_obstruction` checked scope, orientation and the
replication thresholds. They are preparation contributors, not independent
lab reviewers. The source mechanism remains attributed to Pilatte and
the works credited there.

Requested lab check: verify the unique-target incidence count, the
factor-four selection, both orientations, seed depletion and the use of
`D_C=64C` in (5)-(6). Evidence is a written deduction with contributor
checks, not a numerical experiment, formal build or independent lab
validation. No canonical lab state, admission or Chowla proof is claimed.
