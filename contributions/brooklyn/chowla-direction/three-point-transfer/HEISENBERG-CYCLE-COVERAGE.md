# A linear coverage test for the actual Heisenberg root transports

The root permutations in this problem lie in a finite solvable group.
Consequently, certified cycles spanning the graph's INTEGER cycle lattice
force every cycle permutation to be the identity. This gives a linear
algebra target for global compatibility; it does not prove that the actual
graph has enough certified cycles. No edges or cell pairs are lost if the
test passes on the supplied graph.

This follows [CYCLE-CERTIFICATE](HEISENBERG-CYCLE-CERTIFICATE.md), pinned at
`37caa153b7e2fe02057782d0c288308a3a2922cd`, and the actual bijections in
[FLEXIBLE-ROOTS](HEISENBERG-FLEXIBLE-ROOTS.md). We retain the coset conventions
and attribution of [ROOTS](HEISENBERG-ROOTS.md). The original polynomial
comparison convention is MRTTZ, [arXiv:2007.15644v3, Definition 4.9 and
Appendix C](https://arxiv.org/html/2007.15644v3). The finite group deduction
below is contributor written mathematics awaiting assessment, not a claim
from that source, a numerical experiment, a formal build or a novelty claim.

**Follow-up:** [COMMON-FIXED-POINT](HEISENBERG-COMMON-FIXED-POINT.md)
stops full-rank coverage using ONLY balanced cycles at fixed density:
the retained directed Q graph would have fewer than16NM(ceil(log_2 N)+1)
edges. The criterion here remains valid, but the next target is a shared
fixed point, permitting nonidentity cycle actions. Exact congruences for
that target are given there; feasibility remains unproved.

## Actual edge permutations in a common coordinate system

Fix an ODD prime t, absent from every used prime label. Let Lambda consist
of the polynomial maps

```text
h(w)=(A+Bw, C+Ew, F+Gw+R binom(w,2)),    A,B,C,E,F,G,R in Z.
H_t=D_t Lambda={h in Lambda: t divides B,E,G; t^2 divides R}.
Omega=Lambda/H_t={h H_t: h in Lambda}.                    (1)
```

The group law is (x,y,z)(x',y',z')=(x+x',y+y',z+z'+xy').
Constants in H_t are unrestricted. Omega is a coset SET of size t^5;
H_t is not assumed normal. For each fixed old representative g_v, identify
its root fiber with this same set by
beta_v(w)=g_v(w/t)h_v(w/t), modulo Lambda.

For an actual edge, in its chosen orientation, write

```text
D_q g_x=E_e D_p g_y gamma_e,             gamma_e in Lambda.
```

Substitution into the lifted edge identity, followed by dilation by t,
gives precisely

```text
D_p h_y H_t = gamma_e D_q h_x H_t.                       (2)
```

The order in (2) matters. The old smooth factor cancels because the lift
preserves that SAME factor E_e(w/t). No boundedness of gamma_e's coefficients
or conjugation of an unbounded orbit is used.

For any integers n,n' with n=n' modulo t^2, D_n and D_n' induce the same
map on Omega. Indeed the coefficients of h(nw) and h(n'w) are congruent
modulo t^2: the only apparent denominator is in binom(n,2), and 2 is
invertible modulo t^2. Their quotient has all seven coefficients divisible
by t^2, hence belongs to H_t. Also D_n sends H_t into H_t. If n is a unit
modulo t^2, choose u with un=1 modulo t^2; D_u is the inverse permutation.
Thus (2), with up=1 modulo t^2, gives the explicit transport

```text
T_e = L_(D_u gamma_e) D_(uq),     L_h(k H_t)=hk H_t.      (3)
```

Actual fine cell-pair comparisons have the same form and are covered by
(3). Use a graph on the base vertices with a separate tagged edge for each
such pair and each Q constraint. Parallel constraints remain separate.
Within a fine-complete cell, satisfying all its pair edges is equivalent
to the coherent lift of FLEXIBLE-ROOTS. Reversed edges act by inverse
bijections; analytic certification still requires the actual domains and
bounds in every used orientation.

## Why the permutation group is solvable

Let C_t be the subgroup of Lambda whose seven coefficients are divisible
by t^2. Reduction of these coefficients modulo t^2 is a group homomorphism:
the multiplication and inverse formulas in the binomial basis have integer
coefficients. Hence C_t is normal, has index t^14, and is contained in H_t.
Its normality implies that C_t acts trivially on every coset in Omega.

Let N_t be the image of Lambda under left multiplication on Omega. It is
a quotient of the finite group Lambda/C_t, so it is a finite t-group of
nilpotency class at most two. This uses a NORMAL subgroup C_t inside H_t;
it does not replace the nonnormal coset space by a quotient group.

Unit dilations form an abelian permutation group U_t, a quotient of
(Z/t^2 Z)^*, and normalize N_t:

```text
D_u L_h D_u^(-1)=L_(D_u h).
S_t=<N_t,U_t>=N_t U_t,
S_t/N_t abelian,   S_t' subset N_t,
S_t'' subset [N_t,N_t],   S_t'''=1.                     (4)
```

All actual edge permutations (3), and hence all cycle permutations, lie
in S_t. Its order has no prime divisors outside those of t(t-1), since
|N_t| divides t^14 and |U_t| divides t(t-1). The large upper bound t^14
is sufficient here; no enumeration of the t^5 root classes is required.

## The integer cycle-lattice certificate

Work in one connected component of the actual constraint multigraph.
Choose an orientation of its edges and a spanning tree. If it has e edges
and v vertices, its integral cycle lattice has rank r=e-v+1. The signed
non-tree-edge counts of a closed walk give its coordinates in Z^r.

Supply a finite collection of closed walks whose permutations have already
been proved to be the identity on EVERY root class. These may come from
CYCLE-CERTIFICATE with all its balance/domain/error/primitive-length tests,
or from an exact common-root factorization. Put their signed cycle vectors
as the columns of an integer matrix B with r rows. If

```text
B Z^(number of supplied walks)=Z^r,                     (5)
```

then EVERY cycle permutation is identity. Every root choice at a component
base vertex extends throughout the component and preserves all its actual
Q edges and fine cell pairs with the original left factors.

Here is a group-theoretic proof, including the noncommutative point. The
graph's fundamental group is free on the non-tree edges. Base each supplied
walk at the tree root by a tree path. Its permutation remains identity,
since this only conjugates it. Quotient the free group by the NORMAL
closure of these based walks. Condition (5) says that this quotient has
trivial abelianization: its abelianization is exactly Z^r/im B.
Its image under cycle transport is a subgroup of the solvable group S_t,
and also has trivial abelianization, being a quotient of this group.
A group equal to its own commutator subgroup has a constant derived series;
if it is solvable that series also reaches 1. The image must therefore be 1.

Thus arbitrary permutations would require a stronger argument, but the
ACTUAL algebra makes integer homology coverage sufficient. This is not a
claim that a binary cycle-space basis suffices, or that arbitrary products
of approximate comparisons have small errors. The supplied walks have
already become exact identities; combining their consequences incurs no
new analytic error or primitive-denominator cost.

A useful relaxation is also available. If B has full row rank and

```text
d=[Z^r:im B],             gcd(d,t(t-1))=1,                (6)
```

the same conclusion holds. The abelianization of the holonomy image is
then a quotient of a group of order d. Its order also divides the order
of that finite image, whose prime divisors divide t(t-1). It must be
trivial; solvability finishes the argument as before. For r=0 set d=1.
One can check (6) by Smith normal form, or equivalently require full row
rank modulo each prime dividing t(t-1). A single r-by-r minor with
determinant coprime to t(t-1) is sufficient, since d divides that determinant.
Rational full rank alone is not
the test: torsion in the cokernel must be checked.

## Which cycles must be counted

Density and degree alone do not guarantee the particular independent-ratio
commutation squares displayed in CYCLE-CERTIFICATE. Apply the EXISTING
two-color thinning of [COVERAGE-OBSTRUCTION](HEISENBERG-COVERAGE-OBSTRUCTION.md):
retain (x,y,p,q) exactly when c(x)=h(p), c(y)=h(q), c(x)!=c(y).
For a symmetric nondegenerate graph with |Q|>=delta N M^2, some coloring
keeps at least delta N M^2/8 directed edges and all their old analytic data.
Delete vertices of current outgoing degree below delta M^2/32. At most
delta N M^2/16 directed edges are lost, so a nonempty core retains at least
delta N M^2/16 edges and has minimum degree at least delta M^2/32.

There is no four-step word (p,q),(r,s),(q,p),(s,r) in this core. After
two steps the vertex color returns to its starting value, whereas the
third step's first label q has the opposite value. This is a new consequence
of the earlier thinning, not a second independent construction. It preserves
edgewise auxiliary witnesses but need not preserve the complete incidence
buckets of the unthinned extraction. It is not a counterexample to coverage
using other cycles or stronger unpruned incidence information.

In particular, other short balanced cycles survive. With distinct narrow
primes a,d of one label color and b,c of the other, the vertices
(bZ,aZ,cZ,dZ), Z>=1, colored opposite their prime factors, admit the word
(a,b),(c,a),(d,c),(b,d). It has exact geometry and primitive factors
kappa_i=1 for all four edges, with endpoint dilation b. Identity old maps
and zero errors realize its polynomial comparisons; choosing Z large makes
the vertices separated and inside a narrow common band. This is a local
control for the distinction between cycle types, not a dense Liouville input.

## Compressing exact buckets before the coverage test

Use the actual unthinned extraction structure before testing (5) or (6). In
[EXTRACTION](HEISENBERG-EXTRACTION.md), a bucket consists of assignments
u_i=epsilon_i u_B gamma_i and retains ALL distinct pairs in that bucket.
Their left factors are epsilon_i epsilon_j^(-1). Excluding t labels,
a single root of u_B induces compatible roots at all bucket members;
all cycles within a bucket are therefore exact identities. These are
division-incidence buckets, not the product-coordinate FAMILY cells.
Vertex-core restriction preserves complete induced subcliques; arbitrary
edge thinning need not do so.

More explicitly, a bucket's member assignments have
D_(q_i)g_i=epsilon_i u_B gamma_i. Give the bucket a new variable
eta_B in F_t(u_B Lambda). The incidence relation is

```text
D_(q_i) beta_i Lambda=epsilon_i(./t) eta_B Lambda.        (7)
```

It is a bijection because q_i!=t. Eliminating eta_B between two members
recovers the original pair factor epsilon_i epsilon_j^(-1), so the star
of incidences is equivalent to the entire clique, with no Q edges dropped.
In the common h coordinates its map from the bucket to member i is
D_(q_i)^(-1) L_(gamma_i^(-1)), which belongs to S_t as well.

Every extraction occurrence (x,q) has one bucket assignment. Thus there
are S_Q<=NM vertex--bucket incidences. Discard empty buckets and use only
represented vertices when counting. If their bipartite incidence graph
has N_Q base vertices, B_Q bucket vertices and c_Q components, its cycle
rank is exactly

```text
r_Q=S_Q-N_Q-B_Q+c_Q <= NM.                              (8)
```

This compresses the potentially O(NM^2) edge description to at most NM
independent mixed cycle obligations. It can also be seen by imposing the
already trivial intra-bucket cycle relations and replacing each complete
graph by a star. It is not an assertion that those remaining cycles pass
the analytic test.

If the occurrence-disjoint fine cells of FLEXIBLE-ROOTS are also required,
give each its own root variable and use its already proved incidence
bijections. They add S_C<=NM incidences. The combined graph has cycle rank
S_Q+S_C-N-B_Q-B_C+c<=2NM, with N counting represented base vertices and c
its components. Each cell incidence is L_h D_r in common coordinates, so
the same solvable-group and cycle-matrix argument applies. A passage through
a bucket or cell must be expanded to its actual member-pair comparison
before applying any analytic cycle certificate; the expansion retains
that pair's true tolerance and domains.

These are counts of certification obligations, NOT deletion-cost bounds.
Removing one incidence can discard up to M-1 unordered pairs, hence up to
2(M-1) directed Q edges or ordered fine cell pairs. Passing (5) or (6) on
the FULL compressed graph keeps every original
constraint; testing a subgraph requires a separate weighted loss account.

## Next bounded task and scope

The next obligation is the cycle matrix of this compressed incidence graph,
together with enough genuinely certified mixed cycles to pass (5) or (6).
Count retained Q edges, tagged fine-cell pairs and degree if deleting
constraints. No full-rank, small-index, or useful weighted-retention bound
for that residual lattice has been proved here. An index computed on one
finite graph would certify that graph only, not the whole asymptotic family.
Do not assume most primes avoid an unknown index, or bound it using the
left-error catalog. The previous PATH-BUDGET and depth stops remain.

Full nilsequence/U3 cancellation, quantitative RMS, full twisted M and
Chowla remain unresolved. Local algebra above needs no GRH; production of
the Liouville input retains GRH and the earlier contributor quadratic
claims. No correlations on enlarged parent intervals are inferred.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` derived the solvable
transport and homology criterion; `/root/derivative_audit` checked the
transport algebra and identified the square-thinning and extraction-bucket
distinctions; `/root/derivative_check` checked the group and counting
interfaces. They are preparation contributors, not independent lab
reviewers. Earlier notes retain original/transitive attribution. Requested
assessment: (1)--(8), including the normal-subgroup and finite-index steps,
and the unproved residual coverage obligation. No canonical lab state changes.
