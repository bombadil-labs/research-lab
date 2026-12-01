# A common denominator for the leading quadratic coefficient

A dense sharp quadratic configuration with sufficiently high precision
forces its leading coefficients to be close to rationals with one common
denominator on a component retaining positive edge density. The retained
edges satisfy an exact squared-prime congruence. Under the separate GRH
expansion estimate already recorded, that denominator is bounded in terms
of the density alone. This concerns the leading coefficient; the coupled
derivative coordinate and global phase structure remain unresolved.

The graph exploration and maximal-denominator selection follow the scalar
model in Pilatte,
[arXiv:2604.26564v1, Section 4, Lemmas 4.4-4.7](https://arxiv.org/html/2604.26564v1).
We give the squared-prime argument and its changed bounds explicitly.
We use a coarse polynomial denominator bound, not the source's sharper
scalar denominator estimate. No novelty claim is made.

**Follow-up:** [QUADRATIC-REAL-PART.md](QUADRATIC-REAL-PART.md) now
derives an inverse-square formula for these real leading-coefficient
residuals on a graph ball retaining edge density, with a positional
RH bound on its real parameter. The full derivative coordinate remains
unresolved.

## Finite claim and explicit thresholds

Let `P>=1000`, `Y>=P^3`, and let `A subset [Y/10,10Y]` be finite,
nonempty and 1-separated, of size `N`. Use all `M` primes in `[P,2P]`.
Supply quadratic phases `v_x=(a_x,b_x)` in the binomial basis, physical
centers `c_x=ell x`, `ell=P h`, and a directed sharp graph `G` with

```text
|G|>=delta NM^2,             0<delta<=1,
|px-qy|<=P/10,               R_1(p,q;x,y) for every edge.
```

In particular its leading coefficients satisfy

```text
||q^2 a_x-p^2 a_y||_(R/Z) <= h^(-2).                (1)
```

Choose an integer `k>=1` and define two real upper bounds

```text
Q=(2P)^(4k),       B=2k(2P)^(4k-2).
```

Assume

```text
M>=4/delta,
k<=delta M/32,
(delta M^2/16)^k > (k!)^2 N,
2 log Q/log P <= delta M/16,
h^2 > 2(1+8P^2 B)Q^2.                              (2)
```

Then there is a nonempty subset `A_2 subset A`, an integer `1<=m<=Q`,
integers `u_x` coprime to `m`, and real `beta_x` such that

```text
a_x=u_x/m+beta_x (mod 1),        |beta_x|<=B/h^2     (x in A_2).
```

There is a simple undirected graph on `A_2` with minimum degree at least
`delta M^2/16`. Each oriented edge has unique labels `p!=q` satisfying

```text
|px-qy|<=P/10,             gcd(pq,m)=1,
q^2 u_x = p^2 u_y (mod m),
|q^2 beta_x-p^2 beta_y|<=h^(-2).                    (3)
```

Every undirected edge comes from at least one direction of the original
sharp graph. Keeping those original directed edges therefore gives a
graph `G_2 subset G[A_2]` with

```text
|G_2| >= (delta/32)|A_2|M^2.                        (4)
```

These original edges retain the complete `R_1` predicate. Reverse edges
used for exploration retain (1), but are not asserted to retain the same
sharp derivative budget. This distinction is essential.
For `m=1`, coprimality and the unit-residue convention are interpreted
in the trivial group, as in QUADRATIC-EXPANSION.md.

## Removing loops and obtaining a dense core

If `p=q`, sharp geometry and separation force `x=y`. Conversely if
`x=y`, then `p!=q` would give `|px-qx|>=x>=Y/10>P/10`.
Thus all loops have equal labels and there are at most `NM` of them.

For distinct `x,y`, the labels are unique. Indeed sharp geometry gives
`|p/q-y/x|<=1/Y`. Two different rational ratios would be within `2/Y`
but at distance at least `1/(4P^2)`, impossible since `Y>=P^3` and
`P>=1000`. Equal ratios with distinct prime numerator and denominator
force equal ordered label pairs. Also for fixed `x,p,q`, the possible
`y` lies in an interval of length at most `1/5`, so is unique.

Form a simple undirected graph by joining distinct endpoints whenever
at least one original direction occurs. Its top-coefficient comparisons
are symmetric, and it has at least

```text
(|G|-NM)/2 >= (3delta/8)NM^2
```

edges. Repeatedly remove vertices of degree less than `delta M^2/8`.
This removes fewer than `delta NM^2/8` edges in total, so a nonempty
induced core `A_1` remains, with minimum degree at least `delta M^2/8`.
The positional label uniqueness remains valid on the core.

## Paths and rational approximations at every core vertex

For a directed traversal of a core edge, orient its labels so that (1)
holds. If a path of length `j` has prime products
`R=product_i p_i`, `S=product_i q_i`, multiplying its edge comparisons
by the integer squares of the preceding `p`-products and succeeding
`q`-products makes them telescope. Each multiplier is at most
`(2P)^(2(j-1))`. Hence

```text
||S^2 a_(x_0)-R^2 a_(x_j)||
 <= j(2P)^(2(j-1))/h^2.                             (5)
```

Paths may repeat vertices. Call a path typical when its two prime
products are coprime. At a typical prefix of length `i<k`, at most
`2iM` outgoing neighbors violate this coprimality on extension: exclude
new `p` equal to an earlier `q`, or new `q` equal to an earlier `p`.
The new labels are already distinct because the graph has no loops.
By (2), at least `delta M^2/16` choices remain at every extension.
Thus each fixed starting vertex has at least `(delta M^2/16)^k`
typical paths of length `k`.

Given the starting vertex and both ordered prime sequences, a path is
unique by positional uniqueness. Given just its two products, at most
`(k!)^2` ordered pairs of sequences are possible. The strict counting
condition (2) therefore supplies two typical paths from any chosen
`x in A_1` to one common endpoint, with different product pairs
`(R_1,S_1)` and `(R_2,S_2)`. Coprimality makes their ratios different.
Following the first path and reversing the second gives a closed walk
of length `2k` whose products `R=R_1 S_2`, `S=R_2 S_1` are distinct.

Apply (5) to this walk. The nonzero integer `D_x=S^2-R^2` satisfies

```text
1<=|D_x|<=Q,              ||D_x a_x||<=B/h^2.
```

Choosing a closest integer to `D_x a_x` and reducing the resulting
rational gives

```text
a_x=u_x/m_x+beta_x (mod 1),
gcd(u_x,m_x)=1,           1<=m_x<=Q,
m_x divides |D_x|,       |beta_x|<=B/h^2.            (6)
```

This is where the squared-prime calculation differs from the scalar
one: the denominator divides a difference of squares, not just `R-S`.
No bound for the extra factor `R+S` has been suppressed.

## Exact rational compatibility and one common denominator

For any core edge, (1) and (6) imply

```text
||q^2 u_x/m_x-p^2 u_y/m_y|| <= (1+8P^2 B)/h^2.
```

A nonzero distance here is at least `1/(m_x m_y)>=1/Q^2`.
The precision condition (2) therefore forces exact equality modulo one.
Also `|q^2 beta_x-p^2 beta_y|<=8P^2 B/h^2<1/2`, so (1) becomes the
ordinary real inequality in (3).

Choose `m=max_(x in A_1) m_x` and discard every core edge whose labels
include a prime dividing this fixed `m`. The number of such primes in
`[P,2P]` is at most `log m/log P`. Label uniqueness bounds the removed
neighbors at every vertex by

```text
2M log m/log P <= delta M^2/16.
```

The remaining graph consequently has minimum degree at least
`delta M^2/16`. Let `A_2` be the connected component of a vertex with
denominator `m`. If a neighbor `y` is joined to a vertex `x` with
`m_x=m`, exact rational compatibility gives

```text
q^2 u_x m_y-p^2 u_y m = 0 (mod m m_y).
```

Since both `q` and `u_x` are coprime to `m`, this forces `m|m_y`.
Maximality of `m` then forces `m_y=m`. The same property propagates
through the component. This proves the common denominator, coprime
labels and congruences in (3).

All remaining undirected edges still have at least one original sharp
direction. Their count is at least half the sum of degrees, yielding
(4). The component need not contain a fixed fraction of the original
vertices from this finite graph argument alone; retained edge density
and retained vertex fraction are different statements.

## Compatibility with the tower's scale and precision

Fix `delta>0` and take the full prime set in the regime
`P^3<=Y`, `log P/log log Y -> infinity`. A convenient coarse choice is

```text
k=ceil(2 log(11Y)/log M).
```

Then `log k=o(log M)`, so the path count and the other combinatorial
conditions (2) hold eventually. For example, eventually
`delta M>=16k^2` and `k>=2`; thus `k<=delta M/32` and

```text
(delta M^2/16)^k/(k!)^2 >= M^k >= (11Y)^2 > N.
```

Using `M~P/log P` gives the deliberately loose bounds

```text
Q<=Y^20,                  B<=Y^21                  (7)
```

for sufficiently large `Y`. Indeed
`log Q=4k log(2P)<=8(1+o(1))log(11Y)+4log(2P)`, and
`log P<=log Y/3`. Also `B<=2kQ`, and `log k=o(log Y)`.
The bad-label threshold follows from `log Q/log P=O(log Y/log P)`
and `M` growing faster than any fixed power of `log Y`.

At the top of [QUADRATIC-TOWER.md](QUADRATIC-TOWER.md), take its fixed
density floor as `delta`. The precision satisfies
`h_T>=P^(floor((log Y)^10))h_0`, which eventually pays the polynomial
precision requirement in (2). Thus the finite rationalization applies
to the supplied top configuration. It does not yet descend a global
quadratic formula through the tower.

## GRH corollary: the modulus is bounded by the density

The result now supplies the hypotheses that were missing for the
squared-congruence count in
[QUADRATIC-EXPANSION.md](QUADRATIC-EXPANSION.md): unit residues modulo
one common `m`, labels not dividing `m`, and `m<=Y^20` in (7).
Assume GRH and the prime-scale lower bound for exponent `B0=20` in
that note. Let `E_2>=1,c_2>0` be constants such that its count, with
unit tolerance and fixed unit-interval occupancy absorbed, is at most

```text
E_2 [ |A_2| P^(2-c_2)
       + |A_2|^2 M^2 kappa(m)/(Y phi(m)) ].
```

Both orientations of the remaining simple graph are counted, giving
at least `(delta/16)|A_2|M^2` admissible quadruples. If

```text
E_2 P^(2-c_2)/M^2 <= delta/32,
```

then `|A_2|/Y<=11` implies

```text
phi(m)/kappa(m) <= 352E_2/delta,
m <= 30(352E_2/delta)^2.                            (8)
```

The last step uses the elementary square-subgroup bound proved in the
expansion note. The error condition holds eventually in the same fixed-
density regime. This is a modulus bound for leading coefficients,
not a bound for the entire quadratic phase or a replacement for the
remaining global-structure argument.

## Scope, next question and attribution

The next bounded task is the archimedean part of the leading coefficient:
use the small real errors `beta_x` and their squared-prime relations to
derive a controlled global formula on a dense subset. Track path errors,
geometric approximation, and any expansion needed to bound the resulting
real parameter. The derivative coordinate and its real anchors remain
separate; a top-coefficient formula alone is not quadratic uniformity.

A qualifying finite input without the common-denominator component and
edge density (3)-(4) would refute the finite claim. Failure of a precision,
path-count, bad-label or modular-error threshold invalidates that
application. This study stops at rationalization and the conditional
modulus bound. Liouville extraction, full nilsequence control, weighted
RMS centering and the twisted moment M remain unproved.

Brooklyn supplied the research direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the
squared path estimate, finite claim and modular application;
`/root/binary_transfer_audit` checked graph pruning, labels and collisions;
`/root/triple_obstruction` checked maximal-denominator propagation,
retained density and the modular hypotheses. They are preparation
contributors, not independent lab reviewers. The scalar framework and
analytic inputs remain attributed to Pilatte, Walsh and their cited work.
Requested lab check: verify the graph conventions, (2), (5)-(8), and the
distinction between top-coordinate reversal and original sharp edges.
Evidence is a written argument with contributor checks, not a numerical
experiment, formal build or independent lab validation. No canonical lab
state or admission is changed.
