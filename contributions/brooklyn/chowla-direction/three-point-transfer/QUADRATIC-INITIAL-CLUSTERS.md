# Extracting initial quadratic clusters from sharp relations

The preceding notes organize and lift complete graded clusters. This note
shows how to obtain many disjoint such clusters from a supplied dense
graph of sharp local relations. It also supplies many candidate lifting
primes. It does not prove that most edges survive a lift or that Liouville
supplies the input graph at the needed scales.

The window and common-neighborhood mechanism is adapted from Cedric
Pilatte, [arXiv:2604.26564v1, Section 8.1, Lemma 8.1](https://arxiv.org/html/2604.26564v1#S8.SS1),
which credits Walsh's Corollary 4.10. We give explicit substitute constants
for the ordered quadratic relation; the scalar diameter conclusion is
not invoked unchanged. No novelty claim is made.

## Setup and statement

Let `A` be a finite nonempty 1-separated subset of the real line, and let
`calP` contain `M` primes in `[P,2P]`, `P>=2`. Put `ell=P h`, `c_x=ell x`,
and assign a quadratic phase `v_x` to each `x`. Use `Box`, `Grade` and
the ordered relation `R_C` from [QUADRATIC-PATTERNS.md](QUADRATIC-PATTERNS.md):

```text
R_C(p,q;x,y) means
  |p c_x-q c_y| <= C P ell,
  D_q v_x-D_p v_y in Box_(h,c_x/q)(C,C^2).
```

Suppose `h>=P^2` and `4<=h/(1000P^2)`. Let
`Q` be any subset of `A^2 times calP^2` such that every `(x,y,p,q)` in `Q`
satisfies

```text
|p x-q y| <= P/10,             R_1(p,q;x,y).          (1)
```

No symmetry assumption on `Q` is imposed. Assume

```text
|Q| >= delta |A| M^2,       0<delta<=1,
delta >= 10/sqrt(M).                                 (2)
```

Then there is a family of pairwise disjoint subsets of `A times calP`
with the following properties:

```text
number of clusters >= 3 delta |A|/20,
size of every cluster >= delta^4 M/5000,
every ordered pair in each cluster satisfies R_16.   (3)
```

Each cluster has at most one occurrence of each prime label, and its
normalized root coordinates `{p x:(x,p) in S}` have diameter at most
`P/2`. Disjointness here means disjoint occurrences, not disjoint
projections onto `A`.

Furthermore, a set `calPstar` of at least `3 delta^5 M/200000` primes
has the following property: for each `p` in `calPstar`, at least
`3 delta^5 |A|/200000` distinct points `x` have `(x,p)` in these clusters.

## Many dense windows

For every real `z`, define

```text
V_z = {(x,p) in A times calP: |p x-z|<=P/4},
Q_z = {((x,p),(y,q)) in V_z^2: (x,y,p,q) in Q}.
```

For a fixed prime `p`, two distinct points would have root coordinates
at distance at least `p>=P`, whereas the window has width `P/2`.
Thus `|V_z|<=M`, with at most one occurrence per prime label.
All integrals below are over the real line; the finite configuration
makes their support bounded. Counting each occurrence gives

```text
integral |V_z| dz = (P/2)|A|M.                       (4)
```

Each edge in (1) belongs to `Q_z` for a set of centers of length
`P/2-|p x-q y|>=2P/5`. Therefore

```text
integral |Q_z| dz >= (2P/5)|Q|
                  >= (2/5) delta P |A| M^2.         (5)
```

Set `epsilon=delta^2/25` and let
`B={z: |Q_z|>=epsilon M^2}`. On its complement,
`|Q_z|<=sqrt(epsilon) M sqrt(|Q_z|)<=sqrt(epsilon) M |V_z|`.
By (4), the integral over that complement is at most
`delta P |A| M^2/10`. Since `|Q_z|<=M^2`, (5) implies

```text
measure(B) >= 3 delta P |A|/10.                     (6)
```

Choose a maximal `P`-separated subset `Z` of `B`. It is finite, and
intervals of radius `P` about its elements cover `B`, so
`|Z|>=measure(B)/(2P)>=3 delta |A|/20`.
The windows `V_z`, `z in Z`, are pairwise disjoint: a common occurrence
would force two centers to be at distance at most `P/2`.

## A complete cluster inside each dense window

Fix `z in Z`, write `N=|V_z|`, and form a simple undirected graph on
`V_z`. Join distinct occurrences whenever either directed ordering
belongs to `Q_z`. Remove the diagonal. If `S` denotes the sum of its
degrees, then

```text
S >= |Q_z|-N >= epsilon M^2-M >= epsilon M^2/2.
```

Indeed each undirected edge accounts for at most two directed entries,
and its contribution to the degree sum is two. By (2),
`epsilon M>=4`, whence `S>=2M>=2N`. Cauchy-Schwarz gives

```text
sum_u deg(u)(deg(u)-1)
  >= S^2/N-S >= S^2/(2N) >= epsilon^2 M^3/8.         (7)
```

The left side counts common neighbors over all ordered pairs of distinct
vertices. There are at most `M^2` such pairs. Hence two distinct vertices
`(y_1,q_1),(y_2,q_2)` share a neighborhood `T_z` of size at least
`epsilon^2 M/8=delta^4 M/5000`. Their labels are distinct by the
one-occurrence-per-label property of `V_z`.

An undirected edge supplies both ordered `R_2` relations: one direction
has `R_1` by (1), and reversing it costs at most a factor of two, as
proved in QUADRATIC-PATTERNS.md. Thus for any `(x,r),(w,s)` in `T_z`,
and each `j=1,2`,

```text
R_2(r,q_j;x,y_j),          R_2(q_j,s;y_j,w).
```

The two-path lemma in [QUADRATIC-REPLICATION.md](QUADRATIC-REPLICATION.md)
at `D=2` gives `R_16(r,s;x,w)`. Its smallness condition is exactly
`4<=h/(1000P^2)`, as assumed. This works in both orders; self-pairs
also satisfy the relation. Since `T_z` lies in `V_z`, its root diameter
is at most `P/2`. Taking the `T_z` for all `z in Z` proves (3).

## Candidate lifting primes

For a prime `p`, let `n_p` be the number of extracted clusters containing
an occurrence labeled `p`. Each cluster contains at most one, and the
clusters are disjoint, so `n_p<=|A|` and these occurrences have distinct
base points. By (3),

```text
sum_p n_p >= (3/100000) delta^5 |A| M.
```

Put `t=(3/200000)delta^5 |A|`, and take
`calPstar={p: n_p>=t}`. The complementary labels contribute at most `Mt`,
while the selected labels contribute at most `|calPstar||A|`. The stated
lower bound for `|calPstar|` follows. This is a supply of possible labels;
it does not yet choose a label satisfying all later edge conditions.

## Controls, scope and next step

The quantitative lower bound for a cluster's size can be below two.
One must not infer two labels merely from (2). For example,
`delta^4 M>=10000` suffices to make every extracted cluster have at least
two labels. To apply [QUADRATIC-LIFT.md](QUADRATIC-LIFT.md) to these
`16`-clusters, one must additionally check `256<=h/(1000P^2)`.
The extraction itself used inversion only at `D=2`.

Diagonal-only input is excluded by (2): it has at most `|A|M` edges,
whereas (2) demands strictly more. Dropping 1-separation would invalidate
the distinct-witness-label argument. Dropping the sharp positional
condition in (1) would invalidate the lower bound (5), even if the
coarser `R_1` geometry remained. These delimit the claimed implication.
A finite configuration satisfying (1)-(2) and the scale conditions but
violating (3) would refute it. The bounded investigation stops at this
written extraction and its contributor checks.

[QUADRATIC-EXCEPTIONS.md](QUADRATIC-EXCEPTIONS.md) now combines this
candidate-prime supply with regularity, pattern counts and transport
failures in the cover. It selects one prime under explicit combined
budgets. Finite propagation and actual lifted-edge preservation still
require proof before a local structure theorem. Long propagation,
global structure, full nilsequence control,
weighted RMS centering and the full twisted moment M remain unproved.

## Attribution and requested check

Brooklyn supplied the research direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the
graded extraction, all-real window estimates and explicit constants;
`/root/binary_transfer_audit` checked the graph count, orientation costs
and candidate-prime averaging; `/root/triple_obstruction` checked the
geometric packing, label thresholds and scope. They are preparation
contributors, not independent lab reviewers. The underlying window and
common-neighborhood mechanism remains attributed to Pilatte/Walsh.

Requested lab check: verify (4)-(7), symmetrization and two-path closure,
the two different smallness requirements, and the incidence averaging.
Evidence is a written deduction with contributor preparation checks, not
a numerical experiment, formal build or independently validated result.
No canonical lab state, admission or Chowla proof is claimed.
