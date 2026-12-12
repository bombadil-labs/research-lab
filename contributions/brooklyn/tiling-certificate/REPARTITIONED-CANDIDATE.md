# A balanced repartitioning escapes the first obstruction

Written and exact finite contributor deductions, December 10, 2026.

**Subsequent result:** [the family obstruction](FAMILY-OBSTRUCTION.md)
now excludes the desired positive-definite T1/not-T2 complement for this
candidate and every equal partition at the same parameters. The construction
and two missing difference shells below remain valid; the final proposed
full-shell search has since been completed by that stronger certificate.

The earlier [fixed-candidate obstruction](README.md) cannot be extended to
all equal partitions by asserting the same full difference coverage. We
construct different equal partitions of the SAME source transversals for
which two nonorigin difference shells are absent. This is an explicit
alternative set tile, not yet a positive-definite weak-tiling counterexample.
A restricted complement search still has an exact zero bound.

Keep the primes, thresholds, sets U_i, transversals Q_i, fibers and set
complement B from [CONSTRUCTION.md](CONSTRUCTION.md). Only the partitions
of Q_i and the final translation change. The source construction remains
credited to Kiss–Łaba–Marshall–Somlai, arXiv:2507.11672v2, Theorem 10.1.

## What every partition must cover

Write beta_i in {1,2,3,4} for the gcd exponent of a difference in coordinate
i. For beta_i<4, its transversal y-coordinate difference must have
p_i-adic valuation beta_i-1; beta_i=4 requires equality.

An interval of L consecutive integers admits a set of
min(p,ceil(L/p^k)) points with every pairwise difference of valuation k:
take an arithmetic progression of step p^k. This is maximal, since its
points must share a residue modulo p^k and differ modulo p^(k+1).

For Q1, the available capacities at exponents 1,2,3 are (43,43,43)
in coordinate 2, (47,47,1) in coordinate 3 and (53,53,53) in coordinate 4.
Whenever beta3!=3, choose 42 transversal points diagonally through the
active coordinate progressions, keeping inactive coordinates fixed.
Two points share a color among 41 blocks. Their full coordinate-1 fibers
supply the remaining valuation. If only coordinate 1 is active, a single
fiber suffices. This forces 191 of the 255 nonorigin positive-exponent shells.

For beta3=3 and beta1=4, Q2 similarly supplies a 44-point clique: its long
coordinate-3 interval has capacity 47 even at exponent 3, and coordinate
4 has capacity 53. Pigeonhole among 43 colors forces another 16 shells.

Thus **207 shells are present for every partition**, without even using
equal block sizes. The clique argument leaves only

    beta=(a,b,3,d), a in {1,2,3}, b,d in {1,2,3,4}.       (1)

This is not a claim that all 48 remaining shells are avoidable.
`tiling_partition_cliques.py` verifies each claimed diagonal witness and
its exact valuations. It does not rerun a Fourier signature or LP.

## The new zero-color blocks for Q1, Q2 and Q3

Call the block j=p_i color zero; other colors retain their labels j.
Inside each Q_i, take the lexicographically first |Q_i|/p_i points of
the following pool to be its zero block:

| Family | Additional pool conditions in y-coordinates | Pool size | Required block size |
| --- | --- | ---: | ---: |
| Q1 | y2 mod1849 in [47,147), y4 mod2809 in [0,1404) | 695298286800 | 626977620260 |
| Q2 | y1 in [0,100), y4 mod2809 in [1404,2809) | 756936725000 | 529667146750 |
| Q3 | y1 mod1681 in [1505,1545) | 11475439160 | 10036691832 |

Use the original half-open Q_i ranges as well. Each pool has sufficient
capacity, as the displayed integer counts verify. Partition the remaining
points, in lexicographic order, into p_i-1 equal blocks with labels
1,...,p_i-1. These prescriptions uniquely define the first three partitions.

For the prospective holes beta=(3,3,3,3) and (3,3,3,4), there can be no
same-family pair in Q1, Q2 or Q3, regardless of color: respectively their
short y3, y1 and y2 intervals have lengths 2173<47^2, 1505<41^2 and
47<43^2, and hence contain no nonzero difference of the required valuation.

## A balanced proper coloring of Q4

Represent the first three y-coordinates as

    y1=r1+1681 k1, y2=r2+1849 k2, y3=r3+2209 k3,
    0<=r1<1681, 0<=r2<1849, 0<=r3<2209.

For fixed r=(r1,r2,r3), the upper box of Q4 consists of the Cartesian
product eps_i<=k_i<p_i, where

    eps1=1_(r1<1505), eps2=1_(r2<47), eps3=1_(r3<2173).

If all three epsilons are one, the lower box adds the singleton k=(0,0,0).
Different r-components cannot produce the required three simultaneous
valuations. Within one component, two high points sharing k1 also cannot.
Therefore it suffices to give the 40 or 41 high k1-planes distinct colors
and give the possible low singleton a color unused by those planes.

The initial high-plane color is y1 modulo 53. This is injective in k1
because 1681 is a unit modulo 53 and k1 ranges over at most 41 values.
Moreover the upper-box y1 interval has length 67416=53*1272, so every
high color has the same GLOBAL cardinality before modification.

Color zero is forbidden on a component if any of these conditions holds:

    47<=r2<147 and r3<2173;
    r1<100;
    1505<=r1<1545 and r2<47.                              (2)

The deterministic integer-flow construction in
`tiling_q4_balanced_coloring.py` removes zero from such components while
preserving every high color's total cardinality. It groups components by
the threshold intervals, r1 modulo 53, and their high-plane weight
(43-eps2)(47-eps3). It pairs a forbidden component containing zero with
an allowed component lacking zero, of the same plane weight. A color
unused by the former and used by the latter replaces zero in the former
and is replaced by zero in the latter. This keeps the plane colors
distinct and balances both affected color counts exactly.

The four integer flows saturate their required component counts:

| Plane weight | Required and achieved flow |
| ---: | ---: |
| 1932 | 10825886 |
| 1974 | 179352 |
| 1978 | 553789050 |
| 2021 | 4865400 |

A final integer flow assigns low singletons to unused colors, allowing
zero only outside (2). Each color receives exactly 2900135 low points.
Its high count is 10274082648000, giving equal total block size

    |Q4|/53 = 10274085548135.

The saved construction uses 1194 component types and 1290 lexicographic
rank segments. Within each type, order r lexicographically, using the
specified arithmetic progression for r1. Each segment applies its color
replacement to the unique plane of the removed color. For low singletons,
split the segment's ranks into consecutive chunks in the receipt's
`low_assignment` list order, with the recorded counts and colors. These
rules remove any choice from the construction. Map color 0 to label 53
and colors 1,...,52 to their same labels in the source's fiber formula.

The low point r=(0,0,0) has color 6 in this exact construction. Thus A0
contains 6e4. Set **A=A0-6e4** to place zero in A. The old translation
by -e4 must not be reused. The source's fiber argument still proves
A+B=G uniquely; all block cardinalities and squarefree Fourier facts
are preserved. No large point set is enumerated.

## Why the two holes are genuine

A cross-family pair whose difference has positive gcd exponents in all
coordinates must use both families' zero colors. Otherwise one of the
distinct fiber coordinates has a nonzero residue modulo its prime.

For families 1 and 2, the zero pools have disjoint r4 ranges. This forbids
both valuation beta4=3 and equality beta4=4. For families 1 and 3, their
r2 ranges are disjoint. For families 2 and 3, their r1 ranges are disjoint.
The three forbidden regions (2) are exactly the projections of the zero
pools of families 1,2,3 onto their shared coordinates with family 4.
They therefore exclude all three remaining cross-family possibilities.

Same-family cases 1,2,3 were excluded by the short intervals above.
Same-family 4 is excluded by its proper coloring of high planes and low
singletons. Its long fourth fiber introduces no exception. Hence

    (A-A) has no point in either shell 3333 or 3334.       (3)

This proves that changing balanced partitions can escape the earlier
full-H difference-coverage obstruction. It does not establish a PD
complement, or classify the other difference shells of this new A.

## A restricted-support obstruction still remains

There are 37 shells, including the origin, known to be free of nonzero
A-A differences for every equal-partition instance of this source:

* The 16 shells {0,4}^4, including the origin. Unit averaging the normalized
  autocorrelation of the supplied complement B gives a nonnegative PD
  complement positive on these shells; its normalization forces the
  nonorigin shells to avoid A-A.
* Twelve further shells with at least three zero exponents. Modulo the
  four primes, A0 lies on coordinate axes; translation cancels in A-A,
  so its differences have at most two nonzero coordinates.
* Nine shells (0,0,4,k), (0,4,0,k), (4,0,0,k), k=1,2,3. Their two
  nonzero residues force the corresponding pair of families. Equality
  in the remaining coordinate would equate points from the disjoint
  low and high source intervals, which is impossible.

Add the two holes in (3). Consider f supported only on these 39 shells.
Average f over units as in the README; this preserves the complement
conditions and keeps its support within the same shell union.
Use shell masses y_beta=phi(M/d) f(d)/N, d=product p_i^beta_i, and normalized
Fourier values g_alpha=fhat(order product p_i^alpha_i)/N. Write
z=y3333+y3334 and u_k=y_(0,0,k,0). The normalized Ramanujan formula gives
the exact coefficient identity on this restricted support:

    g1140 = (g1100+46 g1110)/47
             -47z/46 -(u1+u2)/1680 -47u3/77280.          (4)

To see it directly, collapse each positive beta_i to 4. The collapsed
row1140 is (row1100+46 row1110)/47. The only differences on the 39
allowed columns are the five negative terms displayed in (4).
Convolution forces the proper squarefree values g1100 and g1110 to zero.
Nonnegativity and positive definiteness therefore force z=0. The other
proper squarefree constraints and the origin normalization then give

    g1111 = N*z/product_i(p_i-1) = 0.

Thus this **39-shell search** cannot provide a T2 violation. An exact
autocorrelation baseline attains zero. This is not an exclusion of
complements using additional free shells of the repartitioned A.

There is a useful general support criterion: if f>=0, fhat>=0, f(0)=1,
sum f=N and f vanishes on all nonzero A-A differences, then A*f=1.
Indeed sum_(a,a' in A) f(a-a')=|A|, while Fourier inversion expresses
it as M^-1 sum |Ahat|^2 fhat. The trivial character already contributes
|A|, so positivity kills all the remaining products. This criterion
allows a verified support search without first computing A's entire
new Fourier signature; it does not make unknown free shells available.

## Reproduction, checks and next question

From this directory, run ordinary Python without `-O`:

```text
python tiling_partition_cliques.py
python tiling_q4_balanced_coloring.py
python tiling_repartitioned_qa.py
```

The full coloring allocation is generated locally and ignored by Git;
the small QA receipt pins its canonical mathematical digest. The verifier
reads the allocation without importing the flow solver, checks all type
and segment coverage, equal color counts, unused-color rules, zero-pool
capacities, the translation anchor, and the 39-column identity. The
proof above supplies the global difference exclusion. These are exact
integer/rational checks and preparation review, not a Lean build or
independent lab assessment. The source method and original frozen
certificates remain unchanged.

The proposed continuation was a full-shell relaxation using the 207
forced shells. That search has now been completed: its positive rational
point required further holes that cannot occur. Additional geometric
constraints then yielded the exact [family obstruction](FAMILY-OBSTRUCTION.md).
The exclusion therefore uses that stronger argument, rather than the
restricted search (4). The complete difference support of this candidate
has not been classified, but it is no longer needed for the exclusion.

Brooklyn supplied the research direction. Root derived the zero-pool
design, compressed recoloring scheme and support-search interface;
`codec_engine` implemented the exact construction and restricted searches;
`codec_design_review` independently checked allocations, source geometry
and the sparse obstruction. These are preparation contributors from
session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, not independent
lab reviewers. The original source authors retain construction credit.
