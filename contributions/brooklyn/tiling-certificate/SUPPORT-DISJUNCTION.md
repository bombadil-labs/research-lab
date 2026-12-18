# A conditional support obstruction at the thin thresholds

Contributor preparation, December 11, 2026 UTC. Fix primes
`(41,43,47,53)` and thresholds `(21,1,62369)`. For every equal partition
in the source fiber construction, the following implication holds:

    shell 0031 absent from A-A
      => all sixteen shells (0,b,3,d), b,d in {1,2,3,4}, present.       (1)

This rejects the necessary-relaxation point described below. It does not exclude
all partitions, all weak complements, or the entire thin-threshold family.
The support proof requires no linear-programming calculation.

## 1. Source definitions and the layer bound

Use the source fiber formula of Kiss--Laba--Marshall--Somlai,
[arXiv:2507.11672v2](https://arxiv.org/pdf/2507.11672v2), Theorem 10.1,
equations (10.2)--(10.5), also described in [CONSTRUCTION.md](CONSTRUCTION.md),
with the current thresholds and arbitrary equal color blocks. The fixed
numerical thresholds and lexicographic coloring in that companion note
are not assumed here. All definitions needed for this implication follow.

Set h_i=p_i^3, N=product p_i, and M=N^4. Work in
G=product_i Z/(p_i^4), identified with Z/M by the source array isomorphism.
Transverse coordinates are x_i=p_i*y_i, 0<=y_i<h_i. The conditions for
the four families are respectively

    U1: y2>=62369, y3<21;
    U2: y1<1, y3>=21;
    U3: y1>=1, y2<62369;
    U4: all three coordinates below these respective thresholds,
        or all three at or above them.

These conditions partition the transverse box. Let Q_i be the slice
y_i=0 of U_i, partitioned into p_i equal color blocks. Their sizes are
53580534546, 15453730354, 639943538527960, 122605833259669, respectively;
each is divisible by its own prime. For a point x in color j of Q_i,
include the entire fiber

    x + (j+p_i*t)e_i,  0<=t<p_i^3,  1<=j<=p_i.

The union is A0; any common translate A has the same difference set.
Color p_i gives all multiples of p_i in its own fiber, and the other
colors give unit coordinates. Shell beta records coordinatewise p-adic
valuation, capped at four; beta_i=4 means zero modulo p_i^4.

For Q1, each layer y3=r, r=0,...,20, has

    y2 in [62369,79507), y4 in [0,148877),
    L=17138*148877 points.

Its entire family's zero-color block has size 21L/41. Thus every single
layer has at least

    L-21L/41 = 20L/41 > L/53                           (2)

nonzero-color points. This uses only the full quota, allowing the worst
possible concentration of zero color in that layer. A fixed residue y4
modulo 53 has exactly L/53 points because 148877=53^3. Consequently,
for every prescribed z4 there is a nonzero-color Q1 point in this layer
whose y4 is different from z4 modulo 53. No independence of y2, y3,
y4 or colors is required.

## 2. Absence of 0031 forces complete Q2 layers to zero color

Q2 has y1=0, y3 in [21,103823), and y4 arbitrary in [0,148877).
For each r=0,...,20 and ell=1,...,46, put

    z3=r+2209*ell.

These are 966 distinct admissible y3 values. Suppose any Q2 point with
this z3 and any z4 had nonzero color. Choose the nonzero-color Q1 point
provided by (2) with y3=r and y4 different from z4 modulo 53. The two
long-fiber points then have difference valuations:

- coordinate 1: a unit, since the Q1 color is nonzero and Q2 y1=0;
- coordinate 2: a unit, since the Q2 color is nonzero and Q1's transverse
  coordinate is divisible by 43;
- coordinate 3: exactly 3, since the difference is 47^3*ell and
  1<=ell<=46;
- coordinate 4: exactly 1, since y4-z4 is not divisible by 53.

This gives a difference in 0031, a contradiction. Therefore absence of
0031 forces **every point** in all 966 Q2 layers to have zero color 43.
This necessary condition is compatible with the quota: Q2's zero block
has 2414 complete-layer equivalents. Compatibility alone is not an
existence proof and is not used in the implication.

## 3. Those zero layers force all sixteen target shells

Choose any nonzero-color Q1 point q in any layer r; existence follows
from (2). Fix b,d in {1,2,3,4}. Set z3=r+2209, one of the forced zero
layers. Choose z4 modulo h4=53^3 by

    z4=y4+53^(d-1) mod h4   if d<4,
    z4=y4                  if d=4.

The selected Q2 point has zero color for every such z4. Its own long
fiber `43+43*t`, t=0,...,43^3-1, runs over ALL multiples of 43 modulo
43^4. Choose its coordinate 2 to equal Q1's transverse coordinate
`43*y2 + 43^b` modulo 43^4 if b<4, or `43*y2` if b=4.

The private first coordinate remains a unit because q's color is nonzero.
The other coordinates now have valuations exactly b,3,d. Modular wrap
does not change these valuations. This produces (0,b,3,d) for every pair
(b,d) and proves (1). The common translation A=A0-e4 does not change A-A.

## 4. Consequence for radial weak complements and this relaxed point

This conclusion needs only a normalized nonnegative weak complement:
f>=0, f(0)=1 and 1_A*f=1 under unnormalized convolution on G. Positive
definiteness and (T1) are not required. To justify the radial reduction,
average f under multiplication by units modulo M, obtaining fbar.
Nonnegativity and fbar(0)=1 are preserved. The integer set mask of A has
complete cyclotomic order classes of zeros: if it vanishes at one
primitive root of an order, it vanishes at all of that order. Therefore
the Fourier relation Ahat*fhat=M*delta_0 is preserved under unit averaging,
so 1_A*fbar=1 as well. For every a in A,

    1=(1_A*fbar)(a)=fbar(0)+sum_(a' in A, a'!=a) fbar(a-a').

All summands are nonnegative, so fbar vanishes on every nonzero difference.
It is constant on each shell. Put x_beta=|shell beta|*fbar(beta), a
positive rescaling of the radial value. A positive x_beta thus requires
that the entire shell be absent from A-A. Consequently (1) implies

    x0031=0  OR  x0b3d=0 for ALL b,d in {1,2,3,4},                (3)

equivalently, the sixteen constraints

    x0031*x0b3d=0.                                             (4)

An exact point of a necessary linear relaxation, using this shell-mass
normalization, had

    x0031 = 7756359254/4723735 > 0,
    x0432 = 328/20101 > 0.

It violates (4), so no equal partition at these thresholds can realize
this particular point. This contradiction depends only on the two
displayed masses and the proof, not on the details of that LP. Previously
proved unconditional zeros remain valid; these new constraints are
conditional and cannot simply be imposed as sixteen unconditional zeros. A future exact branching calculation could
use the two branches in (3), but none is performed here.

## 5. Preparation checks and lineage

Local exact arithmetic checks verified the layer quota/capacity
inequality, all 966 layer indices, the sixteen valuation targets for
every nonzero Q1 color, and the two displayed masses against the saved
relaxation point. The proof above contains all definitions and arguments
needed to verify the implication without those local artifacts. The
checks do not enumerate arbitrary colorings.

Contributor-declared session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`:
`/root` proposed the implication and branching interpretation;
`/root/continuation` derived this full fiber proof and exact controls;
`/root/derivative_audit` independently checked the arithmetic and geometric
implication. Brooklyn Rose Ludlow supplied the research agenda; the cited
authors retain credit for their fiber construction. This is contributor
work, not independent lab assessment or maintainer approval.
