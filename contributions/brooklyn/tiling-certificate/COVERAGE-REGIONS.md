# Wider threshold coverage from the existing exact certificates

Subsequent high-threshold result: [HIGH-THRESHOLD-HOLES.md](HIGH-THRESHOLD-HOLES.md)
constructs a legal equal partition at `(10865,1505,77785)` with all four
`(3,2,4,d)` shells absent. That case remains outside the proved exclusion
regions; this construction shows a genuine gap in the central certificate's
premises, not a positive-definite weak complement.

Subsequent result: [LOW-THRESHOLD-REGION.md](LOW-THRESHOLD-REGION.md)
adds `1928<=d1<=68919`, `1<=d3<=3697`, with arbitrary admissible d2.
It closes the example `(10865,1505,47)` in the remaining-region discussion
below. The three certificates and historical coverage calculation here
remain unchanged; that discussion precedes the new 175-shell certificate.

Written contributor deductions, December 11, 2026. Fix primes
`(p1,p2,p3,p4)=(41,43,47,53)`. For every admissible threshold triple in
ANY of the following three regions, and every equal partition in the
source construction, every normalized nonnegative positive-definite weak
complement has zero Fourier values at order N=41*43*47*53:

| Region | d1 | d2 | d3 |
|---|---|---|---|
| A | [1,8835] | [38,68880] | Any admissible value |
| C | [1928,68919] | [38,68880] | [48,77743] |
| T | [16,40] | [1,40] | [7396,72111] |

All endpoints are inclusive integers. Admissibility below is essential;
these are not assertions that every point of a rectangle has equal blocks.
No T1 assumption is needed for the vanishing conclusion. This extends
the domains of the existing 75-shell, 123-shell and two-branch thin
certificates. No new LP, dual reconstruction or threshold grid is used.
General positive-definite weak tiling remains open.

## 1. Source construction and exact admissibility

The construction is due to Kiss–Laba–Marshall–Somlai,
[arXiv:2507.11672v2, Theorem 10.1](https://arxiv.org/pdf/2507.11672v2),
equations (10.2)–(10.5); see [CONSTRUCTION.md](CONSTRUCTION.md).
Its prime assumptions are p1>40 and p_i<p_(i+1)<2p_i. Write h_i=p_i^3.
Keep BOTH the printed bounds 1<=d_i<p_i^3-1 and the actual coordinate
bounds 0<d1<h3,0<d2<h1,0<d3<h2. For our fixed primes these become

    1<=d1<=68919, 1<=d2<=68920, 1<=d3<=79506.            (1)

The full transversal sizes are

    Q1=(h2-d3)d1*h4,
    Q2=d2(h3-d1)*h4,
    Q3=(h1-d2)d3*h4,
    Q4=d1d2d3+(h1-d2)(h2-d3)(h3-d1).

Require p_i|Q_i for each i. Equivalently, in addition to (1),

    d1=0 mod41 OR d3=8 mod41;
    d2=0 mod43 OR d1=21 mod43;
    d3=0 mod47 OR d2=19 mod47;
    d1d2d3+(21-d2)(7-d3)(49-d1)=0 mod53.                (2)

The last line uses (h1,h2,h3)=(21,7,49) modulo53. All colors may depend
arbitrarily on the transverse coordinates. A point of color j in Qi
supplies the whole own-coordinate fiber j+p_i*t,0<=t<p_i^3.
Color p_i supplies all multiples of p_i; other colors supply units.
The complete zero-color quota is always |Qi|/p_i, including BOTH Q4 boxes.

The Fourier reduction and static identities are already proved in
[ALTERNATE-THRESHOLDS.md](ALTERNATE-THRESHOLDS.md),
[CENTRAL-THRESHOLDS.md](CENTRAL-THRESHOLDS.md) and
[THIN-THRESHOLDS.md](THIN-THRESHOLDS.md). They depend only on the fixed
primes, the listed occupied shells, and (for the thin identity) its support
disjunction. Equal block sizes still force the fourteen proper squarefree
Fourier equalities. Thus we need only prove their geometric premises on
the larger regions. Each exact certificate and feasible baseline is reused
unchanged; the arbitrary-color arguments are supplied below.

## 2. Exact low/high boundary margins

For a shared prime p, join [0,L) to [L,p^3) when the transverse difference
has valuation b-1, b=1,2,3. Put H=p^3-L, with color counts cL,cH.
If E is the edge count and DeltaL,DeltaH are maximum degrees, nonzero
colors survive whenever

    E-L*DeltaL/cL-H*DeltaH/cH>0.                        (3)

The remaining full fourth-coordinate relation is regular, including
equality, and other multiplicities cancel. Full quotas make (3) valid for
arbitrary color dependence, as in PARAMETER-GEOMETRY.md.

For b=3 and 1<=L<p^2, exact residue counts give
E=(p-1)L,DeltaL=p-1,DeltaH=1. Hence (3) is equivalent to

    L>cL*p^3/[(p-1)(cL-1)cH+cL].                      (4)

For 1<=H<p^2 the reflected condition is

    H>cH*p^3/[(p-1)(cH-1)cL+cH].                      (5)

When L,H>=p^2, reflect to place the shorter side first. The published
sufficient residue bound has right side at most250/1681 and left side
at least1560/1681, so (3) holds. Combining the three cases gives:

| Pair | (p,cL,cH) | Exact lower threshold for L | Exact lower threshold for H | Entire b=3 range |
|---|---|---|---|---|
|12|(47,41,43)|4256743/79161|4464389/79255|54<=d1<=103766|
|13|(43,47,41)|3736829/79259|3259787/79001|48<=d3<=79465|
|23|(41,43,47)|2963603/79003|3239287/79167|38<=d2<=68880|

These ranges are intersected with (1). For b=1,2, the same sufficient
inequality has right side

    (2m/H)(1+1/cL)+2m/(L*cH), m=p^(b-1).

After reflection throughout the table, m<=p<=47, the shorter length is
at least38, the longer is at least p^3/2, and both colors are at least41.
Therefore it is at most

    168/68921+47/779 <13/200<1560/1681,                 (6)

below the left side. This proves all three shared valuations without a
parameter scan. For example the pair23 b=3 margin numerator is
79003L-2963603 near the lower boundary and79167H-3239287 near the upper
boundary, over denominator2021. Strict positivity first holds at L=38
and H=41, explaining the endpoints rather than rounding them informally.

## 3. Regions A and C

The 75-shell certificate needs its Q2 same-color positive shells and
the twelve pair23 shells. The former requires only

    47^3-d1>43*47^2, namely d1<=8835.

The pair23 row of the table proves the latter throughout38<=d2<=68880.
There is no additional d3 condition after admissibility. This proves A.

The 123-shell certificate needs its 87 positive shells and all36
pair12/13/23 shells. Its Q1 cliques require only

    d1>41*47=1927, 43^3-d3>41*43=1763.

The Q2/Q3 full-fourth-coordinate cliques require nonempty boxes.
Intersecting these conditions with the edge table and (1) gives exactly
region C. The stronger d1 lower and d3 upper bounds here come from
positive cliques, not from the edge table. The existing duals therefore
force the order-N Fourier value to zero in both regions.

## 4. Region T: symbolic cross-family bounds

Write (p,q,r,s)=(41,43,47,53), x=d2,y=d3,z=d1 and

    H1=p^3-x, H2=q^3-y, H3=r^3-z,
    V4=xyz+H1*H2*H3, tau4=V4/(H1*H2*H3).

The T rectangle has16<=z<=40,1<=x<=40 and4q^2<=y<=q^3-4q^2.
The source transversals are

    Q1: y1=0, y2 high H2, y3 low z, y4 full;
    Q2: y2=0, y1 low x, y3 high H3, y4 full;
    Q3: y3=0, y1 high H1, y2 low y, y4 full;
    Q4-high: y4=0, y1 high H1, y2 high H2, y3 high H3.

For complementary intervals at prime l write E_l(n;j),D_l^L,D_l^H for
the edge count and degrees of valuation j-1. For a same-interval graph
of length H, including equality, let kappa_l(H) be a lower bound for
E/(H*Dmax). The product-edge calculation with full quotas gives:

| Pair | j | Sufficient strict inequality |
|---|---|---|
|12|1,2|E_r(z;j)>(z/p)D_r^L+(H3/q)D_r^H|
|23|1,2|E_p(x;j)>(x/q)D_p^L+(H1/r)D_p^H|
|13|1,2,3|E_q(y;j)>(y/r)D_q^L+(H2/p)D_q^H|
|14|1,2|kappa_q(H2)E_r(z;j)>(z/p)D_r^L+(tau4*H3/s)D_r^H|
|24|1,2|kappa_r(H3)E_p(x;j)>(x/q)D_p^L+(tau4*H1/s)D_p^H|
|34|1,2,3|kappa_p(H1)E_q(y;j)>(y/r)D_q^L+(tau4*H2/s)D_q^H|

For the first three pairs the fourth-coordinate regular relation cancels.
For the last three, the other shared coordinate lies in the same high
interval, giving kappa. Dividing Q4's FULL quota by the chosen high-box
multiplicities gives tau4, not1. Thus no low-box zero quota is omitted.

Throughout T, x/H1<1/1000,z/H3<1/1000,y/H2<10, so tau4<101/100=:C4.
For m=l^(j-1),j<=3, every same-interval degree lies between t-2 and t+2,
where t=(1-1/l)H/m. Hence its efficiency is at least(t-2)/(t+2).
Equality has efficiency1. Since H2>=4q^2 and H1>=p^3-40,H3>=r^3-40,

    kappa_q(H2)>=3/10, kappa_p(H1),kappa_r(H3)>=9/10.   (7)

For1<=n<l the complementary thin-interval counts are exactly

    j=1: D_l^L=(l-1)l^2-n+1, D_l^H=n, E_l=n*D_l^L;
    j=2: D_l^L=l(l-1), D_l^H=1, E_l=n*l(l-1).          (8)

For y,H2>=4q^2, all j<=3 instead satisfy

    E_q(y;j)>(4/5)yH2/m,
    D_q^L<=(5/4)H2/m, D_q^H<=(5/4)y/m.                (9)

Indeed orient the larger interval as length at least q^3/2. Its minimum
degree gives E>=(yH2/m)(1-5/q), and the upper degrees follow from
length/m+1. Since q=43, (9) follows.

Put Ar=(r-1)r^2-39 and Ap=(p-1)p^2-39. Substitution of the adverse
endpoints into the six inequalities reduces them to these positive constants:

| Case | Lower constant | Exact value |
|---|---|---|
|12,j1|(1-1/p)Ar-r^3/q|170452257/1763|
|12,j2|16r(r-1)(1-1/p)-r^3/q|55241497/1763|
|23,j1|(1-1/q)Ap-p^3/r|129691171/2021|
|23,j2|p(p-1)(1-1/q)-p^3/r|273757/2021|
|14,j1|(3/10-1/p)Ar-C4*r^3/s|5653395707/217300|
|14,j2|(3/10-1/p)16r(r-1)-C4*r^3/s|1641783837/217300|
|24,j1|(9/10-1/q)Ap-C4*p^3/s|13128107907/227900|
|24,j2|(9/10-1/q)p(p-1)-C4*p^3/s|28364497/227900|
|13|4/5-(5/4)(1/r+1/p)|7158/9635|
|34|(9/10)(4/5)-(5/4)(1/r+C4/s)|667173/996400|

The j1 cases have an additional positive factor x or z; the j2 bounds
use their minimum values1 and16. Cases13,34 have positive factor yH2/m.
These constants prove the 54 cross-family shells used in
THIN-THRESHOLDS.md, together with (1,3,0,0) and (2,3,0,0),
for every threshold in T.

## 5. Region T: zero-color transfer replaces component divisibility

Let S be the y4 projection of the ZERO-color Q1 points. Its full quota
is H2*z*h4/41, so |S|>=h4/41. For d=1,2,3 let Nd(S) be its exact
valuation d-1 neighborhood in Z/(53^3), and let N4(S)=S. The relation
is regular of positive degree on both sides, including degree1 for equality.
Counting edges leaving S gives |Nd(S)|>=|S|.

For each z4 in Nd(S), choose an actual zero-color Q1 witness q. There
are at least H3-ceil(H3/47) high y3 values not congruent to q3 modulo47.
A nonzero-color Q2 point at any such y3, any low y1 and z4 would give
shell(4,0,1,d): Q1's zero-color long fiber matches coordinate1 exactly,
Q2's own color supplies the unit in coordinate2. Absence therefore forces
at least x*(H3-ceil(H3/47))*|Nd(S)| points into Q2's zero-color block.
This exceeds its FULL quota x*H3*h4/43 whenever

    (1-ceil(H3/47)/H3)/41>1/43.                        (10)

In fact (10) holds for every source-admissible d1: H3>=34904 and
ceil(H3/47)/H3<=1/47+1/H3<2/43.

Similarly, for each z4 choose q and at least y-ceil(y/43) low y2 values
not congruent to q2 modulo43. A nonzero-color Q3 point there would give
(4,1,0,d), matching coordinate1 using Q1's zero-color fiber. Its absence
would contradict the Q3 zero quota if

    (1-ceil(y/43)/y)/41>1/47.                          (11)

This holds for every integer y>=8: ceil(y/43)/y<=1/8<6/47. For the first
ceiling block use y>=8; for ceiling j>=2 use y>=43j-42>=8j.
Consequently all eight one-zero shells hold throughout T. No component
count or valuation-of-volume divisibility hypothesis is used.

The remaining63 positive shells follow from the unchanged Q2 clique:
H3>=47^3-40>43*47^2 and the full fourth interval fits44 diagonal points.
Thus the complete125 unconditional zeros of the existing thin certificate
are present throughout T.

## 6. Region T: the four-trigger disjunction on a fixed slice

The NONZERO-color Q2 points occupy fraction42/43 of Q2. Average over
its y1 slices and choose r0 in[0,x) whose nonzero fraction is at least
42/43. Project that fixed slice onto y4 to obtain S with

    |S|>=(42/43)53^3>53^2.                            (12)

Fixing the slice matters: a projection mixing different y1 values would
not guarantee the same first-coordinate valuation in the final pair.
The finite neighborhood lemma in THIN-THRESHOLDS.md applies to (12):
there is q4 in S such that every Nt(S),t=1,...,4, meets every exact
distance shell around q4, including equality. For completeness, choose
a mod53 class containing more than53 points of S, then a mod53^2 child
containing at least two, and take q4 there. S also has a point outside
each chosen ancestor. The ultrametric then supplies every required
trigger/target distance; N4(S)=S.

If shell(3,0,0,t) is absent, every Q3 point with

    y1=r0+41^2*l, 1<=l<=40, y4 in Nt(S),

and arbitrary low y2 must have zero color. Otherwise its pairing with
a nonzero-color Q2 witness from the FIXED y1=r0 slice gives the absent
shell. These Q3 layers are valid: r0<=39, their minimum is>=1681>x,
and maximum<=39+40*1681=67279<68921.

Choose the nonzero Q2 point at q4 from that same slice. The neighborhood
lemma provides a forced-zero Q3 point with any desired fourth-coordinate
exponent; its own zero-color long fiber gives any positive exponent in
coordinate3. Coordinate1 has exact exponent3 and coordinate2 is a unit.
Thus absence of ANY (3,0,0,t) forces all16(3,0,b,d),b,d=1,...,4, present.
Only neighborhoods, not entire layers, are forced when t>1.

For a radial nonnegative complement this gives the same exhaustive
support branches as before: either all four trigger masses vanish, or
all sixteen consequence masses vanish. The unchanged two rational
certificates, together with the125 unconditional zeros, force F_N=0.
This proves region T for arbitrary equal partitions.

## 7. Exact coverage map and remaining scope

The union of A and C is exactly the admissible part of

    38<=d2<=68880 AND [d1<=8835 OR 48<=d3<=77743].        (13)

Within T, admissibility forces d1=21, because d2<=40 is not divisible
by43 and16<=d1<=40 must equal21 modulo43. Its genuinely additional
coverage is therefore the admissible part of

    d1=21, 1<=d2<=37, 7396<=d3<=72111.                 (14)

The original thin point lies here. The fixed-prime canonical point
(2173,1505,47) already lies in A. Outside (13)–(14), the remaining
admissible parameter geometry is:

- d2<=37, excluding (14), or d2>=68881;
- 38<=d2<=68880, d1>=8836 and either d3<=47 or d3>=77744.

A newly covered example is (21,19,7593). With d1=21,d2=19, conditions
(2) reduce to d3=8 mod41 and d3=14 mod53; the third condition is already
paid by d2=19 mod47. Taking d3=1074+3*(41*53)=7593 gives the example
without a scan. Its four transversal sizes are224833152138,
293620876726,77888409749022,514340825892863, respectively divisible by
41,43,47,53. Here47 divides68921-19, so the old Q3 component-count
nondivisibility argument is unavailable. The zero-color transfer proves
the needed shells without that premise.

These strips are not empty by congruence restrictions. For example
(10865,1505,47) and (10865,1505,77785) satisfy all four divisibilities:
d1=5*41*53,d2=35*43, d3 is a multiple of47, and h1-d2 is divisible53.
The former fails the central pair13 edge margin at d3=47; the latter
has Q1 high y2 length1722, below its required clique span. Both fail the
alternate Q2 clique because d1>8835. The admissible triple(451,68920,799)
has pair23 high length1, below its strict edge-margin range.

Failure of these sufficient arguments proves neither actual absent shells
nor a complement with nonzero order-N value. Other geometry may cover
more. For other source prime quadruples the canonical symbolic theorem
and its stated conditional239-shell geometry remain as previously proved;
these fixed-prime certificates are not silently extended to new primes.

## 8. Evidence and attribution

The new calculations are exact boundary formulas, ten fixed positive
rational constants and written arbitrary-color arguments. No new LP,
parameter grid, numerical dual, full tile enumeration or proof-assistant
build is used. The three static certificate files/checkers in the linked
prior notes remain unchanged; they verify finite rational identities, while
the geometry here establishes their applicability to the larger domains.
Root separately checked36 exact edge cases,12 boundary-cutoff cases and
the ten positive constants. These finite checks support the displayed
arithmetic; the uniform interval proofs do not rely on parameter sampling.

Brooklyn Rose Ludlow supplied the research agenda. The source authors
retain construction credit, and the earlier notes retain their Fourier
and certificate provenance. Contributor session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`: `/root` proposed the exact
boundary and zero-color transfers and directed assembly;
`/root/derivative_audit` independently derived the boundary endpoints,
audited zero-color transfer and assembled this coverage map;
`/root/codec_design_review` derived the symbolic thin cross-edge bounds;
`/root/continuation` developed and checked the slice support geometry.
These are contributor preparation checks, not independent lab assessment,
a novelty claim, or a solution of general weak tiling.
