# Selecting a replicated quadratic cluster

The preceding [pattern and counting note](QUADRATIC-PATTERNS.md) supplies
local closure and two exceptional-pattern counts. Here we prove a conditional
selection step: a complete source cluster whose occurrences transport along
fixed edge labels contains a subset of at least half its size whose images
form a complete target cluster. The target includes the designated root and
has parameter at most `192C`, under explicit smallness and failure-count
hypotheses. This does not establish those hypotheses for most edges of an
extracted graph, or construct a long tower.

The scalar mechanisms are Cedric Pilatte,
[arXiv:2604.26564v1, Lemmas 6.2 and 8.4](https://arxiv.org/html/2604.26564v1),
with the earlier works credited there. We adapt their two-path and
high-degree selection arguments to the ordered quadratic relations. No
novelty claim, new arithmetic cancellation estimate or formal build is made.

## Setup

Use the definitions of `Box_(H,u)(A,D)`, `Grade_(H,u)(C)` and `R_C`
from the preceding note. In particular, `Grade(C)=Box(C,C^2)` uses one
integer-valued lattice correction for both coefficients. Let `A` be a
finite 1-separated set of normalized positions, with physical centers
`c_x=ell x`, `ell=P h`, and a phase `v_x` at each point. The allowed
labels `calP` are primes in `[P,2P]`, where `P>=2`.

A `C`-cluster is a set `S` of occurrences `(x,r) in A times calP` such
that `R_C(r,s;x,y)` holds for **every ordered pair** of its occurrences,
including pairs with equal prime labels. The order matters because reversal
of `R_C` is only guaranteed at parameter `2C`.

## Two-path closure

Suppose `D>=1`, `h>=P^2`, `D^2<=h/(1000P^2)`, and `q_1!=q_2` are
allowed primes. If for `j=1,2`

```text
R_D(r,q_j;x,y_j),       R_D(q_j,s;y_j,z),             (1)
```

then `R_(8D)(r,s;x,z)` holds. Its phase budgets can be taken to be
`(8D,8D^2)` and its positional parameter is at most `2D`.

Proof. Put

```text
E = D_s v_x-D_r v_z,
e_(1,j) = D_(q_j) v_x-D_r v_(y_j),
e_(2,j) = D_s v_(y_j)-D_(q_j) v_z.
```

Then `D_(q_j) E=D_s e_(1,j)+D_r e_(2,j)`. Compare the two terms at
length `h/q_j` and anchor `c_x/(s q_j)`. The first term has exactly that
natural anchor. The second has natural anchor `c_(y_j)/(r s)`, differing
by at most `D h/P`, by the first positional relation in (1).
Dilation, rescaling and derivative transport give budgets

```text
D_s e_(1,j): (4D,2D^2),
D_r e_(2,j): (4D,6D^2).
```

Thus `D_(q_j) E` has budgets `(8D,8D^2)`. The separate-budget inverse
in the preceding note applies: its two integer discrepancies are at most
`256P^4 D/h^2<=0.256` and `64P^2 D^2/h<=0.064`.
It gives the same budgets for `E` at `(h,c_x/s)`. Also

```text
|r c_x-s c_z|
 <= |r c_x-q_j c_(y_j)|+|q_j c_(y_j)-s c_z|
 <= 2D P ell.
```

Both conclusions fit `R_(8D)`. Only the two intermediate labels must be
distinct; the other labels and points need not be distinct.

## Replication statement

Let `C>=1`, `h>=P^2`, and

```text
(24C)^2 <= h/(1000P^2).                             (2)
```

Let `S` be a `C`-cluster of size `n>4C+2` containing `(x,pstar)`.
Fix transport labels `p,q in calP`. Suppose that for every occurrence
`(a,r) in S` there exists `b in A` such that

```text
|p a-q b| <= P/10,       R_C(p,q;a,b).                (3)
```

Write `y` for the image of the designated point `x`. With `N_1,N_2`
defined exactly in the counting section of QUADRATIC-PATTERNS.md, assume

```text
N_1((x,y,p,q);pstar) <= n/100,
N_2(x,p,q;pstar) <= n^2/100.                         (4)
```

Then there is a `192C`-cluster `S'` such that

```text
(y,pstar) is in S',
|S'| >= n/2,
each (b,r) in S' is the image of (a,r) in S
  under the same transport (3).                     (5)
```

These are pointwise hypotheses for the selected cluster and edge. The
aggregate counting bounds do not by themselves establish (3)-(4) for a
specified cluster. In (3), sharpness is required of the positional bound;
we do not infer a sharp phase relation from the weaker `R_C` condition.

## Proof of selection

First, (3) gives a unique `b` for each `a`: its interval of possible values
has length `P/(5q)<=1/5`, while `A` is 1-separated. It is also injective
in `a`, since for fixed `b` the possible source interval has length
`P/(5p)<=1/5`. Thus transporting occurrences preserves their number,
including when different occurrences have the same prime label.

Let `V` be the set of transported triples `(a,b,r)` from `S`, so
`|V|=n`. Make a symmetric adjacency relation on `V` by requiring **both**

```text
R_(24C)(r_1,r_2;b_1,b_2),
R_(24C)(r_2,r_1;b_2,b_1).                            (6)
```

Include every vertex as its own neighbour; these loops satisfy (6).
Neighbour counts below include this loop once.

If either orientation holds at parameter `12C`, its reverse holds at
`24C`, so (6) holds. Consequently a missing adjacency implies failure of
`R_(12C)` in **both** orientations. Each ordered missing pair in `V^2`
is therefore counted by `N_2`: the required source-side and incoming
relations hold because `S` is a complete ordered cluster, and the two
transport relations are supplied by (3). The correspondence to counted
tuples is injective. Likewise each missing neighbour of `(x,y,pstar)`
is counted by `N_1`. By (4), there are at most `n^2/100` ordered missing
pairs and at most `n/100` missing neighbours of the designated vertex.

Let `V'` consist of vertices with at least `3n/4` neighbours in `V`.
The designated vertex has at least `99n/100` neighbours, so belongs to
`V'`. Every excluded vertex has more than `n/4` missing neighbours;
summing over ordered missing pairs shows that fewer than `n/25` vertices
are excluded. In particular `|V'|>=n/2`. Any two vertices in `V'` have
at least `n/2` common neighbours in `V`.

There are at most `2C+1` source occurrences with any fixed label `t`:
compare them to a fixed occurrence `(a_0,r_0)` of `S`. Their positions
satisfy `|r_0 a_0-t a|<=CP`, an interval of length at most `2C`.
The same label multiplicity bound holds in `V`. Since `n/2>2C+1`,
two common neighbours can be chosen with distinct prime labels.

For any ordered pair of vertices in `V'`, use those two common neighbours
to supply the two directed paths (1), now with `D=24C` and target points
in place of source points. Both needed directions are available from (6).
Condition (2) permits the two-path lemma, giving `R_(192C)` between the
two target occurrences. The images of `V'` therefore form the required
complete ordered cluster `S'`. Injectivity gives its size, the designated
vertex gives root inclusion, and all surviving transports still satisfy
(3). This proves (5).

## Remaining obligations

The selection step is now established for the stated inputs, including
explicit orientation and multiplicity handling. A repeated application
would need fresh hypotheses at its enlarged diameter; (2) is not claimed
for `192C` merely because it holds for `C`.

The next issue is to organize the source clusters so that enough edges
have the transports and small failure counts simultaneously. This requires
covering and regularity estimates for the same ordered graded relation.
The earlier common-root lifts must also be reconciled with these graded
clusters before assembling a local structure theorem. We have not proved
near-all edge retention, a quantitative long tower, global structure,
nilsequence uniformity, or the arithmetic estimates T and M.

Follow-up: [QUADRATIC-COVERING.md](QUADRATIC-COVERING.md) proves covering
and regularity estimates for these graded clusters under explicit size
and smallness assumptions. Common-root lifting and the remaining inputs
to near-all edge retention still require a compatible assembly.

## Attribution and requested check

Brooklyn supplied the Chowla direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed the
two-path constants and the mutual-adjacency selection, and synthesized
this note; `/root/binary_transfer_audit` checked the two-path proof and
smallness conditions; `/root/triple_obstruction` audited the selection,
loop convention, label multiplicities and map injectivity. These are
preparation contributors, not independent lab reviewers. Source mechanisms
remain attributed to Pilatte and the works credited there.

Requested lab check: verify the two-path anchor transport, the injection
into `N_1,N_2`, and the distinct-label common-neighbour step. Then assess
which covering or regularity input is needed to supply (3)-(4). Evidence
is a written argument with contributor preparation checks, not a numerical
experiment or formal verification. No canonical lab state or admission is
changed, and no Chowla proof is claimed.
