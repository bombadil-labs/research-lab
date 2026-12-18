# Frozen four-prime tile

## Primary source and intended scope

Gergely Kiss, Izabella Laba, Caleb Marshall, Gabor Somlai,
*Lower bounds for mask polynomials with many cyclotomic divisors*,
[arXiv:2507.11672v2](https://arxiv.org/pdf/2507.11672v2),
Theorem 10.1, Eqs. (10.2)--(10.5), printed pp. 38--41; discussion in
Section 10.2, printed p. 42. The version identifier is the source pin.
The PDF identifies v2 as March 22, 2026 and prints March 24, 2026 on its
first page; the HTML render inspected gives a different document date.
Do not infer another revision from that rendering discrepancy.

The source constructs proper set tiles with an unsupported mixed
cyclotomic divisor. The following fixes all parameters and previously
arbitrary equal partitions. It is an instance of that construction,
with independent checks below, not an original construction.

Our target is a normalized nonnegative positive-definite weak complement
of this fixed set, satisfying T1 but failing T2. It is not an ordinary
set-tiling counterexample. See [README.md](README.md) for the precise
target, prior art and the resulting fixed-candidate obstruction.

## Completely specified symbolic input

Set

    (p1,p2,p3,p4) = (41,43,47,53),
    N = p1*p2*p3*p4 = 4,391,633,
    M = N^4,
    hi = pi^3,
    Mi = M/pi^4.

All four numbers are primes; p1>40 and pi<p(i+1)<2*pi, as required by
Theorem 10.1. Work in the product group

    G = product_(i=1..4) Z_(pi^4).

Identify a tuple z with sum_i zi*Mi modulo M. This is a group isomorphism:
Mi is a unit modulo pi^4 and vanishes modulo each other prime-power
factor. These are the paper's array coordinates, not literally the
ordinary residues of the resulting integer modulo each pi^4. Let ei
be the unit vector in coordinate i; it maps to Mi in Z_M.

Use the fixed thresholds

    d1 = 41*53 = 2173,
    d2 = 35*43 = 1505,
    d3 = 47.

Let U consist of tuples xi=pi*yi with 0<=yi<hi. Partition U into four
parts using these mutually exclusive conditions:

1. U1: y2>=d3 and y3<d1.
2. U2: y1<d2 and y3>=d1.
3. U3: y1>=d2 and y2<d3.
4. U4: either all of y1<d2, y2<d3, y3<d1, or all of
   y1>=d2, y2>=d3, y3>=d1.

Unmentioned coordinates range over their entire intervals. Each condition
for Ui is independent of yi. Define Qi to be the transversal of Ui with
yi=0. Order the tuples in Qi lexicographically in coordinate order
(x1,x2,x3,x4), using the ordinary nonnegative representatives. Divide this
ordered list into pi consecutive equal blocks Qi,j, indexed j=1,...,pi.
This is a deterministic definition of finite sets; it is not an instruction
to materialize the lists.

Define, with all coordinate operations taken modulo their prime powers,

    Ai = union_(j=1..pi) union_(x in Qi,j)
             { x + j*ei + pi*t*ei : 0<=t<hi },
    A0 = union_(i=1..4) Ai,
    A = A0 - e4,
    B = product_(i=1..4) {0,1,...,pi-1}.

The same symbols A and B also denote their images in Z_M. These formulas
fix an exact set and exact complement, even though the set is too large
for explicit-list input.

## Arithmetic and partition checks

The coordinate bounds are

    (h1,h2,h3,h4) = (68921,79507,103823,148877).

Every threshold is positive and lies strictly inside its corresponding
coordinate interval. The source's congruence choice is k=35:

    41^3 - 35*43 = 67416 = 53*1272.

The transversal cardinalities are

    |Q1| = (h2-d3)*d1*h4,
    |Q2| = d2*(h3-d1)*h4,
    |Q3| = (h1-d2)*d3*h4,
    |Q4| = d1*d2*d3 + (h1-d2)*(h2-d3)*(h3-d1).

They are divisible by 41,43,47,53 respectively: use 41|d1,
43|d2, 47|d3, and, for Q4, 53|d1 and 53|(h1-d2).
Thus all the equal blocks in the definition exist and are nonempty.

To check the partition of U, first separate y1<d2 from its complement.
In the first case, y3>=d1 gives U2, and otherwise y2 separates U1
from U4. In the second case, y2<d3 gives U3, and otherwise y3
separates U1 from U4. This also proves disjointness without enumeration.

The zero tuple is the first lexicographic point of Q4 and belongs to
Q4,1. Therefore e4 belongs to A0, so the translated set A contains zero.

## Independent symbolic tiling certificate

U+B=G is a unique tiling, by division with remainder by pi in each
coordinate. For a fixed x in Qi, consider its entire long fiber

    x + pi*Z_(pi^4)*ei.

Adding the i-th coordinate of B covers the entire i-th cyclic coordinate
exactly once. Translating this fiber by j*ei preserves both that covered
region and uniqueness. Its other coordinates and their contributions
from B are unchanged.

Before any shifts, the fibers over all Qi partition U. Their regions
after adding B partition G because U+B was unique. Shifting each fiber
therefore preserves those disjoint regions and unique representations.
Consequently A0+B=G uniquely. In particular the shifted fibers do not
overlap each other. Translating A0 by -e4 preserves tiling of the whole
group with the same B, proving A+B=G uniquely.

It follows that

    |A| = N^3, |B| = N, |A|*|B| = M.

This is a genuine set tile. In particular it cannot be a dilation of
the excluded five-point set {0,2,3,4,6}: its cardinality is not five.

## Prime-power signature and the sole candidate mixed order

In coordinate i, the mask of B is a sum of pi consecutive characters.
At a character of coordinate order pi^alpha, it vanishes exactly when
alpha=1. Thus for an order s=product_i pi^alpha_i dividing M,

    Bhat vanishes iff at least one alpha_i equals 1.

The tiling identity therefore forces Ahat to vanish at every nontrivial
order whose exponents all belong to {0,2,3,4}. In particular

    S_A = { pi^2, pi^3, pi^4 : i=1,...,4 }.

There can be no additional prime-power zero: these factors already
account for |A|=N^3 in the ordinary set-tiling T1 allocation. They also
give every mixed zero required for T2 of A. Translation does not change
the zeros at orders dividing M.

The forced T1 signature for a weak complement is consequently

    S = {41,43,47,53}.

To determine which mixed products of S could fail T2, reduce A0 in the
product quotient product_i Z_pi, of order N. The long fiber over x in
Qi,j reduces to j*ei with multiplicity hi. Equal block cardinalities
therefore make the reduction of Ai a uniformly weighted i-axis fiber.

Let J be the set of coordinates on which a quotient character is
nontrivial. The contribution from Ai is zero for i in J and |Ai| for
i outside J. Hence

    A0hat(character) = sum_(i not in J) |Ai|.

This is positive whenever J is a proper subset, and zero when J is all
four coordinates. Translation of A0 only multiplies each coefficient by
a nonzero phase. Therefore among the squarefree mixed products of S,
the only zero of A is

    q = N = 4,391,633.

All other mixed products are forced zeros of every weak complement by
the tiling equation. The single possible T2-violation target is F_N>0.
This conclusion does not require evaluating the other divisor classes.
