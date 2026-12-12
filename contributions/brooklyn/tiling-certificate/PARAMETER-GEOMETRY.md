# Uniform geometry and an explicit threshold escape

This is the geometric part of [the parameter-family obstruction](PARAMETER-FAMILY.md).
It proves239 forced difference shells for every canonical source choice
and every equal partition. It also constructs admissible different
thresholds where four of these shells are absent. The latter proves no
positive-definite complement or T2 counterexample.

## Source and result

Read the primary [arXiv:2507.11672v2 PDF](https://arxiv.org/pdf/2507.11672v2), Theorem 10.1 and equations (10.1)-(10.5), printed pp.38-40, plus public CONSTRUCTION.md and FAMILY-OBSTRUCTION.md. The primes satisfy p1>40 and p_i<p_(i+1)<2p_i. Its canonical recipe is

    d1=p1*p4, d2=k*p2, d3=p3,
    1<=k<=p4, p4 divides p1^3-k*p2.                       (1)

For general thresholds, separately require actual box bounds 0<d2<p1^3, 0<d3<p2^3, 0<d1<p3^3, as well as printed (10.3), 1<=di<pi^3-1, and equal-block divisibility pi divides |Qi|. Equation (10.4) puts thresholds on permuted axes. Recipe (1) meets both range conditions.

RESULT: all canonical source choices force the same 239 zeros for every equal partition. The separate symbolic certificate in PARAMETER-FAMILY.md supplies the PD implication. Section 5 proves that arbitrary admissible thresholds need not force the same pattern.

## 1. Uniform 207-clique argument

For arbitrary admissible thresholds, sufficient conditions are

    p2^3-d3 > p1*p2^2,
    d1 > p1*p3,
    p3^3-d1 > p2*p3^2.                                  (2)

An interval of length ell contains a diagonal clique of p_i+1 points at step p_j^(beta_j-1) if ell>p_i times that step and p_j>p_i. Pairwise index differences are between 1 and p_i<p_j, so the shared coordinate has the exact desired valuation. Two points share one of the p_i colors; their long fibers supply any positive fiber exponent. Inactive coordinates are held equal. Colors may depend on all transversal coordinates.

Q1 then covers every nonorigin positive-exponent shell with beta3!=3. Q2 covers beta3=3 when beta1=4. Single-fiber cases are included. The 48 remaining possible shells are (a,b,3,d), a=1,2,3 and b,d=1,2,3,4. Thus 4^4-1-48=207 shells are forced.

For (1), distinct odd-prime gaps imply (2):

    p2^2*(p2-p1)>=2*p2^2>p3,
    p1*p4>p1*p3,
    p3^2*(p3-p2)>=2*p3^2>p1*p4.

## 2. General sufficient edge inequality

For low [0,L), high [L,p^3), H=p^3-L, color counts cL,cH, and m=p^(b-1), connect points whose difference is divisible by m but not pm. If C is edge count and DeltaL,DeltaH maximum degrees, the zero blocks cannot cover every edge if

    C > L*DeltaL/cL + H*DeltaH/cH.                        (3)

The fourth-coordinate regular graph, including equality, and unrelated coordinate factors cancel. Using maximum degrees makes (3) valid for arbitrary dependence of colors on other coordinates.

The residue floor/ceiling bounds give C>=LH(1-1/p)/m-2L, DeltaL<=H(1-1/p)/m+2 and DeltaH<=L(1-1/p)/m+2. Hence a sufficient analytic criterion is

    (1-1/p)*(1-1/cL-1/cH)
        > (2m/H)*(1+1/cL)+2m/(L*cH).                    (4)

The eight needed cases are:

| Pair | p | L | H | cL | cH | b |
|---|---|---|---|---|---|---|
|12|p3|d1|p3^3-d1|p1|p2|1,2,3|
|13|p2|d3|p2^3-d3|p3|p1|1,2|
|23|p1|d2|p1^3-d2|p2|p3|1,2,3|

Together with (2), these edge conditions, positive boxes and equal-block divisibility suffice for 239 zeros. They are sufficient, not necessary, geometric conditions.

## 3. Seven uniform canonical edge cases

Write q=p1>=41. The left side of (4) is at least (1-1/q)(1-2/q)>=1560/1681. The following right bounds decrease with q, so their rational comparisons at q=41 establish the whole range, not a parameter grid.

Pair12: p=p3, L=q*p4<2p^2, H>p^2(p-2), m<=p^2. Since p4>p and p<2p2, the right side of (4) is less than

    2*(1+1/q)/(q-2)+4/q <=80/533<1560/1681.              (5)

Pair13: p=p2, L=p3>p, H>p(p^2-2), m<=p. The right side is less than

    2*(1+1/q)/(q^2-2)+2/q <=3442/68839<1560/1681.        (6)

Pair23 with b<=2: p=p1, L=k*p2<=p4*p2<16p^2, H>p^2(p-16), m<=p and L>=p2>p. Its right side is less than

    2*(1+1/p)/[p(p-16)]+2/p <=2134/42025<1560/1681.      (7)

This proves seven cases.

## 4. Remaining pair23,b=3 case

Let p=p1,s=p2,r=p3,L=k*s,m=p^2,j=floor(L/p^2). Because L<16p^2, 0<=j<=15. Each residue class modulo m is a complete p-point graph for exact valuation 2. Its low part has j or j+1 points.

If j=0, exactly C=L(p-1), DeltaL=p-1 and DeltaH=1. After moving H=p^3-L to the left, (3) is increasing in L, so it suffices to use L=s. It becomes

    r*(p-1)*(s-1)+s > p^3.

Since s>=p+2 and r>=p+4, the left side is at least (p+4)(p-1)(p+1)+(p+2)=p^3+4p^2-2, proving it.

If j>=1, sum l(p-l) over residue classes with l low points to obtain

    C>=L(p-j-1)>=25L.

But DeltaL<p, DeltaH<=j+1 and s,r>p give

    L*DeltaL/s+H*DeltaH/r < L+p^2(j+1)<=3L,

using L>=j*p^2 and (j+1)/j<=2. This proves (3) for every k allowed by (1), not just the selected congruence residue.

All eight cases hold for fourth-coordinate exponents d=1,2,3,4. They give the 32 shells (0,0,b,d),(b,0,0,d), b<=3, and (0,b,0,d), b<=2. Together with Section1, the canonical 239 geometry is proved for every prime choice, equal partition and translation.

## 5. Actual geometric escape for broader thresholds

At primes (41,43,47,53), choose

    (d1,d2,d3)=(1,2021,705).                              (8)

This follows from congruences, not a scan: take d3=47*15 so that 41 divides 43^3-d3. Set d2=43k and solve the linear Q4 condition modulo53; it gives k=47. The transversal cardinalities are

    |Q1|=(43^3-705)*53^3,
    |Q2|=2021*(47^3-1)*53^3,
    |Q3|=(41^3-2021)*705*53^3,
    |Q4|=2021*705+(41^3-2021)*(43^3-705)*(47^3-1).

Direct exact modular checks return four zeros for |Qi| modulo pi. The printed threshold bounds and actual coordinate bounds both hold; all boxes are nonempty. This is not recipe (1).

Every Q1 point has y3=0. In Q2, place every point with

    y3 in {47^2,2*47^2,...,46*47^2}

in its zero-color block Q_(2,43). These points use fraction 46/(47^3-1)<1/43, because 43*46=1978<103822. Fill that block to exactly |Q2|/43, then divide the rest into 42 equal blocks. All other Qi can be divided into arbitrary equal blocks.

Then NONE of (0,0,3,d), d=1,2,3,4, occurs in A-A. Units in both coordinates1 and2 require an A1/A2 pair with nonzero colors on both: every other family pair changes at most one of these coordinates modulo its prime. For A1/A2, exponent3 in coordinate3 requires the A2 y3 to be one of the 46 values above, since A1 has y3=0. But all those A2 fibers have color43, making their coordinate2 divisible by43, so its difference from A1 cannot be a unit there. This exhausts all family pairs, not only the edge-cover witness construction. Fourth-coordinate choices and final translation do not affect the exclusion.

Thus this is actual absence of required shells for a valid equal-partition tile, not merely failure of a sufficient inequality. Range and divisibility alone do not force the canonical239 pattern. No PD weak complement failing T2 has been constructed or asserted for (8).

## Relation to the symbolic certificate

PARAMETER-FAMILY.md proves the projected Fourier obstruction for all the
canonical primes once these geometric zeros hold. The fixed numerical
certificate is not reused with substituted primes; a separate polynomial
identity proves the parameter extension. For general thresholds, the
geometric premises must still be established. Example(8) is a rigorous
scope limit and a concrete next construction to investigate, not a reason
for a blind parameter sweep.

Preparation contributors, all in session
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a: continuation derived the
uniform edge inequalities and alternate thresholds; root supplied the
uniform207-clique argument and a hard-edge bound; derivative_audit checked
the complete geometry and exact arithmetic. Source authors retain the
set-construction credit. These checks are not independent lab validation.
