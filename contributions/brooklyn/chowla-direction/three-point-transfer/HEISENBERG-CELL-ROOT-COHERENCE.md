# Exact cell lifts and the shared-root compatibility requirement

A fine-complete cell can be lifted to roots with ALL its original error
factors retained exactly, without splitting the cell or enlarging its
fine tolerance. The choices are coherent within that cell. They need not
agree with choices imposed by other cells or by graph edges. An explicit
finite control shows that even one preserved private edge at each of two
anchors can obstruct lifting their exact old-map cell together.

This separates two operations in
[JOINT-INCIDENCE](HEISENBERG-JOINT-INCIDENCE.md), pinned at
`336cc98849a9591fc40316925515390014ea3bd0`: transporting cells among the
OLD maps g_x and constructing cells among the NEXT maps beta_x.
Recutting the first kind of cell does not automatically give the second.
The results below use [FAMILY-LIFT](HEISENBERG-FAMILY-LIFT.md),
[ROOTS](HEISENBERG-ROOTS.md), and JOINT-INCIDENCE's one-dilation
certification, with their original/transitive MRTTZ and Pilatte/Walsh
attribution. These are written contributor deductions awaiting assessment,
not an experiment, compiled proof, independent validation or novelty claim.

**Follow-up:** [FLEXIBLE-ROOTS](HEISENBERG-FLEXIBLE-ROOTS.md) removes
the lifting-prime label at an explicit O(NM) edge/pair cost. Remaining
cells extend any one prescribed root uniquely, and actual edges become
bijective constraints. Compatibility around inter-cell cycles remains
unproved; this cut does not retain the prior selected-anchor certificate.

## A coherent lift of one fine-complete cell

Supply a finite cell B={(x_i,r_i)} with at least two distinct prime
labels in [P,2P], distinct vertices within the cell, and root-coordinate
diameter max r_i x_i-min r_i x_i<=P/2. Use c_i=d x_i, d=P ell,
ell>=48P^2. Every ordered pair has its supplied comparison

```text
D_(r_j)g_i=E_ij D_(r_i)g_j gamma_ij,       gamma_ij in Lambda,
||log E_ij||_(ell,[c_i/r_j,c_i/r_j+ell))<=s,
0<s<=1/26.                                                (1)
```

Choose any positive integer t. There are roots beta_i with

```text
D_t beta_i=g_i h_i,                       h_i in Lambda,
D_(r_j)beta_i(w)=E_ij(w/t) D_(r_i)beta_j(w)                 (2)
```

for every ordered pair. The second identity has right factor IDENTITY.
On [t c_i/r_j,t c_i/r_j+t ell), at norm scale t ell, its fine budget
is exactly the original s, and its entire supplied left factor is kept.
All members, labels and normalized positions remain. This is a joint
choice for ONE cell, not a statement about previously chosen roots.

Put L=P^2 ell, u=min_i r_i c_i and J=[u,u+L). On J/(r_i r_j),
the old normalized starting offset is
(u-r_i c_i)/(r_i r_j ell), lying in [-1/2,0], and the length ratio
is P^2/(r_i r_j)<=1. Quadratic Taylor extension bounds every supplied
comparison there by

```text
omega=(13/8)s<=1/16.                                     (3)
```

Indeed value, first derivative and second derivative costs are at most
13/8, 3/2 and1. FAMILY now gives one polynomial gamma and integral h_i
with

```text
D_(r_i)gamma=e_i g_i h_i,
||log e_i||_(L/r_i,J/r_i)<=omega.                         (4)
```

The common-parent length hypothesis holds because
L/r_i>=P ell/2>=24P^3>=3r_a r_b for its two anchor labels.
Define explicitly

```text
beta_i(w)=e_i(w/t)^(-1) gamma(r_i w/t).                   (5)
```

Then D_t beta_i=g_i h_i. Eliminating gamma between two such formulas
gives (2) initially with left factor

```text
F_ij(v)=e_i(r_j v)^(-1)e_j(r_i v)
```

in place of E_ij. Eliminating gamma from (4) also gives
D_(r_j)g_i=F_ij D_(r_i)g_j[(D_(r_i)h_j)(D_(r_j)h_i)^(-1)].
This is an integral comparison in the same orientation as (1).
On J/(r_i r_j), F_ij has log-C2 norm at most
2omega+4omega^2<=9/64, while E_ij has norm at most omega.
That interval has length at least ell/4>=3. The common-grid argument
with dilation1 identifies their small left factors at three integers,
and hence as polynomial maps: F_ij=E_ij identically. This proves (2).

In particular the temporary conversion (3) does not become the final
error budget. No primeness or coprimality condition on t was used in
this construction. Exact-zero input is also allowed: use a positive
admissible envelope in FAMILY while retaining its actual zero first-
anchor factors. Formula (5) then yields the same zero-error conclusion.

Distinct vertices within a cell prevent two occurrences from prescribing
two roots for the same vertex already inside (5). In the intended
positive normalized range min x>P/2, distinct prime labels and the
P/2 root diameter guarantee this condition. Occurrence-disjoint cells
can nevertheless share vertices with DIFFERENT labels; (5) does not
resolve that cross-cell conflict or preserve arbitrary graph edges.

## What transfers to a fixed lifted graph

If global roots beta_x have already been chosen, an old fine comparison
only gives its t-dilated analogue. Its pulled right factor can be integral
on tZ without belonging to Lambda. One cannot apply one-dilation
certification until a coarse INTEGRAL comparison between those actual
beta maps is available on the same lifted interval. If such a comparison
has sup log norm<=1/4, the old fine factor, also <=1/4, is retained
literally by that certification. This gives a precise alternative to
constructing the roots jointly by (5), but does not supply coarse root
compatibility for a positive fraction of old cell pairs.

For any Q edge that IS preserved with its original left factor E,
all its extraction metadata transfers without loss:

```text
c'_x=t c_x, d'=td, ell'=t ell, z'=tz, E'(w)=E(w/t).
```

The offsets (c_x/q-z)/ell and (c_y/p-z)/ell are unchanged, as are
all scaled derivatives on [z'-ell',z'+2ell']. The retained error is a
global polynomial identity, so proving its eligibility on a smaller
anchored interval does not restrict this inherited bound. Normalized
positions c'_x/d'=x and root-coordinate diameters also remain unchanged.
Thus there is no intrinsic error or geometric inflation for a coherently
lifted cell; compatibility and retained graph mass are the obligations.

## A finite control with large private families and preserved edges

Choose distinct odd primes t,r,s in a narrow window [P,(1+theta)P),
theta<=1/100. Choose a set calL of n>=2 primes in the same window,
containing t and excluding r,s. Let Z>=32P^3 and put

```text
x=Z/r, y=Z/s,
x_l=tZ/(r l),        y_l=tZ/(s l)             (l in calL).
```

Thus x_t=x and y_t=y. All2n positions are distinct and 1-separated:
cross-family slopes as functions of Z differ by at least1/(16P^3),
since sk-rl cannot vanish for l,k in calL; within-family slope gaps
are at least1/(8P^2). The stated Z pays both separations.

Set g_(x_l)=1 for all l, set g_y=1, and for l!=t set
g_(y_l)(w)=(lw/t,0,0). The private occurrence families
{(x_l,l)} and {(y_l,l)} have exact root geometry, complete comparisons
with zero errors, and common roots 1 and (w/t,0,0), respectively.
At the y anchor the latter root's t-dilate is (w,0,0), an integral
right factor of g_y=1. Each private family can therefore be arbitrarily
large while retaining exact member-root comparisons.

Let Q contain all directed edges within each private family, with
edge labels (l,k) on (x_l,x_k) and (y_l,y_k), l!=k. These have exact
geometric alignment and zero left errors. Actual extraction-style
metadata is supplied by the grid
z=theta ell floor(c_(x_l)/(k theta ell)), and similarly for y;
the two aligned starts coincide. Right factors are integral, including
edges incident to the t-anchor. The following GLOBAL roots preserve
every supplied edge with zero left error:

```text
beta_(x_l)=1,
beta_(y_l)(w)=(lw/t^2,0,0)               for ALL l in calL. (6)
```

They are exact t-roots of their corresponding g maps modulo Lambda.
For example D_k beta_(y_l)=D_l beta_(y_k), so all private edges survive.
The two private cells and the cross-anchor cell are DISJOINT AS
OCCURRENCE SETS, since r,s are excluded from calL, but share base vertices.
Yet the old cross-anchor cell {(x,r),(y,s)} has g_x=g_y=1 and exact
geometry rx=sy=Z, while its beta comparison has horizontal discrepancy
-rw/t modulo integral polynomial maps. Across any t consecutive integer
arguments its distance from the integers reaches

```text
(t-1)/(2t)>=1/3.                                         (7)
```

Thus that old exact cell is not even coarse-compatible with error<=1/4
under these roots on any such interval.

The conflict is forced by the edge requirements, not just a poor choice
in (6). For ANY exact t-root at an identity anchor its first horizontal
coordinate is A+(b/t)w with A,b integers. Preserving one private anchor
edge (t,l), l!=t, with zero error forces b_x=0 modulo t in the x-family
and b_y=1 modulo t in the y-family. In the latter case the slope test is
l(b_y-1)/t-k_l integral, where k_l is the integer slope adjustment in
the private member's root; l is invertible modulo t. The former case
has the same test without the -1. Consequently every such choice has
cross-cell slope congruent -r/t modulo integer slopes. Integral constants,
central coordinates and integral right factors cannot remove (7).

This is a finite, sparse polynomial/root control. It has no asserted
fixed positive density as the prime set grows, and no Liouville
correlation hypothesis. Removing the private anchor edges is an available
escape: there are only O(n) of those among the O(n^2) supplied edges.
It therefore does NOT obstruct near-all retention, or a weighted choice
that discards inexpensive conflicts. It shows why a quantitative choice
is needed instead of identifying old cells with lifted cells automatically.

## The next quantitative obligation

The next test should couple the cellwise root assignments (5) to retained
graph edges: bound the mass of fine cells/pairs compatible with ONE root
choice at each shared vertex, charging any incompatible edges and core
restrictions. Alternatively prove that enough old fine pairs already
have small coarse comparisons in the ACTUAL fixed-root graph, then use
one-dilation certification. Include cell/vertex overlap and target degree;
a count of tagged cells or old-map pairs alone is insufficient.

The control suggests investigating whether conflicts can be charged to
a small edge boundary, but supplies no such estimate. Rebuilding cells
from a lifted graph remains valid under its inputs, with the previously
recorded density costs. Do not repeat initial cell production, charge
the old-map recut as though it settled root compatibility, or claim the
stopped depth certificates are repaired by this local exact lift.

Full nilsequence/U3 cancellation, quantitative RMS, full twisted M and
Chowla remain unresolved. Liouville inputs retain GRH and the earlier
contributor quadratic-claim dependencies; no correlations on enlarged
intervals are asserted.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` identified the
old-map versus root-map interface and proposed the cellwise construction;
`/root/derivative_audit` derived its exact domain and error retention;
`/root/derivative_check` derived and checked the private-family control
and its forced congruences. All are preparation contributors, not
independent lab reviewers. Requested assessment: (1)--(7), the global
compatibility boundary and the finite control's limited scope.
No canonical lab state, admission or approval is changed.
