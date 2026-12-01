# Covering and regularity for graded quadratic clusters

The ordered graded relation from [QUADRATIC-PATTERNS.md](QUADRATIC-PATTERNS.md)
and the two-path lemma in [QUADRATIC-REPLICATION.md](QUADRATIC-REPLICATION.md)
support an efficient cluster cover and a bound on irregular occurrences.
The output diameters are `64C` for covering and `512C` for regularity.
These statements organize supplied clusters. The complementary
[QUADRATIC-LIFT.md](QUADRATIC-LIFT.md) constructs their common roots under
its stated hypotheses; these ingredients do not yet prove a local structure theorem.

The mechanisms are adapted from Cedric Pilatte,
[arXiv:2604.26564v1, Lemmas 6.9 and 7.1-7.4](https://arxiv.org/html/2604.26564v1#S7).
We give the needed geometric argument and explicit substitute size and
smallness assumptions, rather than invoke the source statements with
their scalar relation unchanged. No novelty claim is made.

## Setup and merging

Let `A` be a finite 1-separated set of normalized real positions, with
physical centers `c_x=ell x`, `ell=P h`, and a quadratic phase at each
point. Let `calP` contain `M>=1` primes in `[P,2P]`, `P>=2`.
A `C`-cluster is a subset of `A times calP` satisfying `R_C` for every
ordered pair, including equal labels. Its normalized root coordinates
`{r x:(x,r) in S}` have diameter at most `CP`. Each prime label occurs
at most `2C+1` times, by 1-separation and the positional relation.

Two sets are **almost disjoint** if their intersection contains occurrences
of at most one prime label. Otherwise they **strongly intersect**: two
shared occurrences have distinct labels. Shared labels without shared
occurrences do not suffice.

Two strongly intersecting `D`-clusters merge into an `8D`-cluster when

```text
D>=1,       h>=P^2,       D^2<=h/(1000P^2).           (1)
```

For any ordered cross-pair, use the two shared occurrences as intermediate
vertices in the two-path lemma. Therefore a chain of three `C`-clusters
with consecutive strong intersections is a `64C`-cluster provided (1)
holds at `D=8C`. This is a bounded chain statement, not an unrestricted
iteration assertion.

## A geometric overlap bound

Fix a constant `K>=1`. Let `(F_i)` be a finite indexed family of pairwise
almost disjoint `C`-clusters, each of size at least `eta M`, where

```text
C>=1,       eta>0,       eta M>=2(2C+1).             (2)
```

For each `i`, let `barF_i` be a `KC`-cluster containing `F_i`. Let `J`
be the ordered pairs `(i,j)` for which `barF_i,barF_j` are almost disjoint.
Then

```text
sum_((i,j) in J) |barF_i intersect barF_j|
  <<_K C^9 eta^(-5) |A|.                            (3)
```

This part uses only the geometry and separation of clusters; it needs no
smallness condition on `h` and no bounded ambient interval for `A`.

Proof. Put `R=1000K` and, for real `z`, define

```text
V_z = {(x,p) in A times calP: |p x-z|<=RCP},
I_i = {z: F_i is contained in V_z},
m(z) = sum_i 1_(I_i)(z).
```

Choose a subset `T_i` of `F_i` containing one occurrence for every label
present in `F_i`. Then
`|T_i|>=|F_i|/(2C+1)>=eta M/(2C+1)>=2`.
The unordered two-element subsets of different `T_i` are disjoint: a
common such pair would exhibit two distinct labels in `F_i intersect F_j`.
At a fixed `z`, the sets `T_i` with `z in I_i` lie in `V_z`, whose size
is at most `(2RC+1)M`. Comparing the number of pairs gives

```text
m(z) * (eta M)^2/[4(2C+1)^2] <= binom(|V_z|,2),
so m(z) <<_K C^4 eta^(-2).                          (4)
```

For each `i`, choose a root coordinate `z_i=p x` from `F_i`. Select a
maximal subfamily whose `z_i` are `RCP`-separated. Its clusters are
disjoint as sets: a shared occurrence would force two chosen roots to be
within `2CP`, less than `RCP`. Thus the number of selected roots is at
most `|A|/eta`. Every `z_i` is within `RCP` of one of them, and every
point of `I_i` is within `RCP` of `z_i`. Consequently

```text
measure(support m) <<_K CP eta^(-1)|A|.              (5)
```

If an expanded almost-disjoint pair has nonempty intersection, take the
root coordinate `w` of a shared occurrence. Each expanded cluster has
all root coordinates within `KCP` of `w`. In particular `I_i intersect
I_j` contains the interval with center `w` and radius `(R-K)CP`.
Their overlap has at most `2KC+1` occurrences, all with one label. Hence

```text
|barF_i intersect barF_j|
  <<_K (1/P) integral 1_(I_i)(z) 1_(I_j)(z) dz.
```

Summing and using (4)-(5) gives
`P^(-1) integral m(z)^2 dz <<_K C^9 eta^(-5)|A|`, proving (3).
Diagonals are absent from `J`: (2) ensures each `F_i`, hence each
`barF_i`, contains at least two labels. The indexed family cannot contain
duplicates under these assumptions.

## Efficient covering

Assume (2), `h>=P^2` and

```text
(8C)^2 <= h/(1000P^2).                              (6)
```

Call a `C`-cluster **eligible** if its size is at least `eta M`, and let
`U` be the union of all eligible clusters. There is a finite collection
of `64C`-clusters `(K_i)` such that:

- For every eligible `S` and every occurrence `v in S`, some `K_i`
  contains `v` and has size at least `|S|`.
- Their total incidence satisfies
  `sum_i |K_i| << |A| M+C^9 eta^(-5)|A|`.

If no eligible cluster exists, take an empty collection. Otherwise choose
`F_1,F_2,...` greedily: at each step take an eligible cluster of maximal
size among those almost disjoint from all previously chosen clusters.
The finite ambient set ensures termination. Each eligible cluster has
two labels by (2), so strongly intersects itself and cannot be selected
again. Maximality implies that every eligible cluster strongly intersects
some selected `F_i`.

For each `v in U`, choose an eligible cluster `S_v` of largest size
containing `v`, and let `i(v)` be the earliest index at which `S_v`
strongly intersects `F_i`. At that greedy step `S_v` was still an
available candidate, so `|S_v|<=|F_(i(v))|`. Set

```text
K_i = F_i union {v in U: i(v)=i}.
```

Any two occurrences of `K_i` lie in a chain `S,F_i,S'` of at most three
`C`-clusters with strong consecutive intersections; an occurrence already
in `F_i` can use `F_i` itself. The merging argument and (6) make `K_i`
a complete ordered `64C`-cluster. The choice of `S_v` proves cardinality
domination. Finally,

```text
sum_i |K_i| <= sum_i |F_i|+|U|
 <= 2|A|M + sum_(i!=j)|F_i intersect F_j|.
```

Apply (3) with `barF_i=F_i` and `K=1`. This proves the total-incidence
bound. Inversion was used at most at diameter `8C`, not at `64C`.

## Regularity

Retain (2), and strengthen (6) to

```text
(64C)^2 <= h/(1000P^2).                             (7)
```

Call an occurrence `(C,eta)`-regular if the union of all eligible clusters
containing it is either empty or a `512C`-cluster. Then all but

```text
O(C^9 eta^(-5)|A|)                                  (8)
```

occurrences in `A times calP` are regular. The implied constant is absolute.

Choose a maximal pairwise almost-disjoint eligible family `(F_i)`. Let
`barF_i` be the union of `F_i` and all `C`-clusters strongly intersecting
`F_i`. The three-cluster argument makes each `barF_i` a `64C`-cluster.
If an occurrence is irregular, two eligible clusters `S_1,S_2` containing
it have a pair violating `R_(512C)`. Choose `F_(j_1),F_(j_2)` strongly
intersecting them; maximality supplies these, and
`S_a` is contained in `barF_(j_a)`.

Those two expanded clusters must be almost disjoint. Otherwise (1) at
`D=64C`, justified by (7), would make their union a `512C`-cluster,
contradicting the violating pair. The irregular occurrence therefore lies
in an expanded almost-disjoint overlap. Sum (3) with `K=64` to obtain
(8). This argument does not apply inversion at diameter `512C`.

## Scope and next step

The proof uses the explicit size requirement (2); it does not silently
drop the source's parameter hypotheses. In particular a family concentrated
on one prime label would invalidate the pair-count argument and maximality
step. These conclusions apply to the graded relation already defined,
with their displayed smallness conditions, and not to an unspecified
quadratic graph.

Covering, regularity and conditional replication are now available as
local ingredients. [QUADRATIC-LIFT.md](QUADRATIC-LIFT.md) supplies the
common-root lift with this same graded relation, real physical anchors
and precise scale conventions. Its smallness condition must be checked
at the actual expanded cluster parameter.
[QUADRATIC-INITIAL-CLUSTERS.md](QUADRATIC-INITIAL-CLUSTERS.md) supplies
initial clusters from a dense graph with sharp positional relations.
[QUADRATIC-EXCEPTIONS.md](QUADRATIC-EXCEPTIONS.md) supplies simultaneous
exception budgets and conditional replication along the selected edges.
Finite propagation and actual lifted-edge preservation remain before
claiming near-all retention. Long propagation, global structure, full
nilsequence control and arithmetic T/M remain unproved.

## Attribution and requested check

Brooklyn supplied the Chowla direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` formulated the
substitute hypotheses and synthesized the proof;
`/root/binary_transfer_audit` checked greedy covering, merging and
regularity; `/root/triple_obstruction` checked the geometric overlap
bound, separation and label thresholds. These are preparation contributors,
not independent lab reviewers. The covering and overlap mechanisms remain
attributed to Pilatte and the works credited there.

Requested lab check: verify the distinct-label pair count, support packing,
greedy cardinality domination and the two different smallness conditions.
Evidence is a written argument with contributor preparation checks, not a
numerical experiment or formal build. No canonical lab state, admission
or Chowla proof is claimed.
