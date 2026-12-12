# A low-threshold obstruction despite four genuinely absent shells

Written proof and exact rational certificate, December 12, 2026.

At primes `(41,43,47,53)`, every equal partition in the source construction
has the following property: every normalized nonnegative positive-definite
weak complement has zero Fourier values at order `N=41*43*47*53`, provided
the admissible thresholds satisfy

    1928 <= d1 <= 68919,     1 <= d3 <= 3697.             (1)

There is no further restriction on d2 beyond source admissibility. No T1
assumption is needed. This excludes the proposed T1/not-T2 complement in
this region, including the previously uncovered `(10865,1505,47)`.
It does not settle general positive-definite weak tiling or the ordinary
Coven--Meyerowitz conjecture.

The four spatial shells that defeated the previous central certificate
can genuinely be absent at that example. A different rational certificate
uses 175 other shells and still forces the target Fourier value to zero.
Thus absence of the old certificate's premises does not imply feasibility.

## Construction and admissibility

Use Kiss--Laba--Marshall--Somlai, *Lower bounds for mask polynomials with
many cyclotomic divisors*, [arXiv:2507.11672v2](https://arxiv.org/pdf/2507.11672v2),
Theorem10.1, equations(10.2)--(10.5), as reproduced in
[CONSTRUCTION.md](CONSTRUCTION.md) and [PARAMETER-GEOMETRY.md](PARAMETER-GEOMETRY.md).
Set `h_i=p_i^3` and work in the product of the groups `Z/(p_i^4)`.
The transversal boxes are

    Q1: y1=0, y2>=d3, y3<d1, all y4;
    Q2: y2=0, y1<d2, y3>=d1, all y4;
    Q3: y3=0, y1>=d2, y2<d3, all y4;
    Q4: y4=0, either all three coordinates low or all three high.

Here the coordinate order is y1,y2,y3 and their low cuts are d2,d3,d1.
Partition each Qi into pi equal color classes. Set `x_k=p_k*y_k` in every
coordinate. A point of color j supplies the full coordinate-i fiber
`x+j*e_i+p_i*t*e_i`, modulo the prime powers.
Color pi is called zero because its residue modulo pi is zero. Translate
the resulting union as in the source if a set containing zero is desired;
differences and Fourier zeros are unchanged.

Admissibility retains the printed bounds `1<=d_i<p_i^3-1`, the actual
permuted coordinate bounds `0<d2<h1`, `0<d3<h2`, `0<d1<h3`, and

    41 divides (h2-d3)*d1*h4,
    43 divides d2*(h3-d1)*h4,
    47 divides (h1-d2)*d3*h4,
    53 divides d1*d2*d3+(h1-d2)*(h2-d3)*(h3-d1).           (2)

The region (1) does not declare every integer triple admissible. All
partitions below may depend arbitrarily on every transversal coordinate.

## The necessary Fourier system

Write spatial shells and Fourier orders as tuples beta,alpha in
`{0,1,2,3,4}^4`, with spatial origin `o=(4,4,4,4)`. Let

    R(alpha,beta)=product_i rho_(p_i)(alpha_i,beta_i),
    rho_p(a,b)=1 if a<=b; -1/(p-1) if a=b+1; 0 otherwise.

The unit-averaging argument in [CENTRAL-THRESHOLDS.md](CENTRAL-THRESHOLDS.md)
gives shell masses x and Fourier values G satisfying

    x>=0, sum x=N, x_o=1, G=R*x>=0,
    G_alpha=0 for alpha in {0,1}^4 with 0<sum(alpha)<4.   (3)

Every shell containing a nonzero difference of the source set forces
`x_beta=0`. Indeed nonnegative convolution and the term f(0)=1 leave no
positive mass at any such difference. Equal source color-class sizes give
the fourteen proper squarefree equations in (3). Unit averaging preserves
the convolution constraints because integer masks have complete
cyclotomic zero classes. A zero averaged value at order N then forces
every original value there to vanish, since all are nonnegative.

## The 175 required spatial zeros

Let D={1,2,3,4}. The positive-exponent set is

    Zpos={(a,b,c,d): a,b,d in D, c in {1,2,4},
                    and (b!=1 or c=4)} minus {o}.       (4)

It has159 elements. Q1 actually supplies the larger191-element set with
all b in D and c in{1,2,4}. To see this, choose42 diagonal transversal
points with indices0,...,41. In each active coordinate use step
`43^(b-1)`, `47^(c-1)`, or `53^(d-1)`; exponent4 means hold that coordinate
fixed. The required spans are bounded by

    41*43^2=75809 < h2-d3,
    41*47=1927 < d1,
    41*53^2=115169 < h4.                                (5)

Two points share one of41 colors. Their nonzero index difference is less
than43,47,53, giving exactly the active valuations. Their common color
allows the two coordinate-1 long fibers to supply any prescribed positive
exponent a. If all transversal coordinates are inactive, one long fiber
supplies the nonorigin cases directly. This proves (4) without choosing
special partitions.

The remaining sixteen required shells are

    Zcross={(0,0,b,d): b in{1,2,3}, d in D}
           union {(0,1,0,d): d in D}.                   (6)

For completeness, the low/high zero-color edge criterion used here joins
u in[0,L) and v in[L,p^3) when their difference is divisible by
`m=p^(b-1)` but not pm. Put H=p^3-L. If E is its edge count and DeltaL,
DeltaH its maximum degrees, an edge survives both zero-color classes when

    E > L*DeltaL/cL + H*DeltaH/cH.                      (7)

Restoring the other transversal coordinates and the regular y4 relation
multiplies the total edge count and the two zero-class deletion budgets
by the same factor. Thus (7) permits arbitrary color dependence. Safe
residue counts give

    E>=LH(1-1/p)/m-2L,
    DeltaL<=H(1-1/p)/m+2, DeltaH<=L(1-1/p)/m+2.

A sufficient condition is consequently

    (1-1/p)(1-1/cL-1/cH)
      > (2m/H)(1+1/cL)+2m/(L*cH).                       (8)

For A1/A2, use p=47,L=d1,cL=41,cH=43 and b=1,2,3. Throughout(1),
L>=1928,H>=34904,m<=2209. The right side of(8) is at most

    (4418/34904)*(42/41)+4418/(1928*43)
       =1356610961/7415058116 < 1/5.

For A3/A1, use p=43,L=d3,cL=47,cH=41 and b=1 only. Here L>=1,H>=75810,
so its right side is at most

    (2/75810)*(48/47)+2/41 =1188346/24347645 < 1/20.

The left side of(8) in both cases is at least1560/1681. These strict
comparisons prove all sixteen shells in(6), including y4 equality(d=4).
No A2/A3 edge or highest-valuation A1/A3 shell is required.

## Exact rational implication

The [sparse certificate](tiling-boundary-certificate.json) gives twelve
nonnegative Fourier multipliers lambda_alpha, eight signed multipliers
z_alpha on the proper squarefree equations, and

    z_mass=-1/4018560, z_origin=4391633/4018560.

For every one of the625 spatial columns define

    S_beta=z_mass+z_origin*1_(beta=o)
           +sum_proper z_alpha R(alpha,beta)
           -sum_alpha lambda_alpha R(alpha,beta)
           -R((1,1,1,1),beta).                          (9)

Exact rational checking shows that the negative-slack set is precisely
Zpos union Zcross, the other450 slacks are nonnegative, and
`N*z_mass+z_origin=0`. Multiplying(9) by x_beta and using(3)--(6) gives

    G1111 + sum_alpha lambda_alpha G_alpha
            + sum_(beta outside Zpos union Zcross) S_beta*x_beta = 0.

Every term is nonnegative. Hence G1111=0, without T1 or a strict
higher-prime-power margin. The product baseline with local masses
`x_i(0)=p_i-1`, `x_i(4)=1` is feasible for this necessary system and has
target zero. The result is Fourier vanishing, not infeasibility of all
weak complements.

## The four holes are real

At `(d1,d2,d3)=(10865,1505,47)`, the old central certificate needed
`(0,3,0,d)` for every d in D. They can all be absent simultaneously.
Put the entire Q3 slice y2=0 into its zero color: this is exactly1/47
of Q3. Put into Q1's zero color all layers

    y2=r+1849*k, 1<=r<=46, 1<=k<=42,

with every y3,y4. These1932 layers fit its zero quota. Fill the remaining
quota with the six full layers y2=47,...,52, then y2=53 with0<=y3<530
and all y4. The equality

    1938*10865+530 = 79460*10865/41

checks the exact Q1 quota. Split the remaining points into equal nonzero
colors, and choose any equal partitions for Q2,Q4; (2) holds at this triple.

A difference with units in coordinates1 and3 must use A1/A3 with both
own colors nonzero. For their y2 difference to have43-adic valuation2,
the low value r in[0,47) must pair with r+1849*k, 1<=k<=42. If r=0,
the Q3 color is zero; otherwise the Q1 color is zero. This excludes all
four shells regardless of y4. It is a geometric escape from the old
central certificate, not a positive-definite complement. The new theorem
still excludes the entire threshold family, including these partitions.

## Reproduction, scope and credits

Run `python tiling_boundary_check.py` without `-O`. It uses only the
standard library and the sparse certificate. It verifies all625 rational
columns, the affine identity, the feasible baseline, three deliberately
corrupted certificates, the uniform comparisons, and the fixed example's
admissibility and hole quotas. The written geometry supplies the
all-partitions and whole-region quantifiers; no threshold grid is used.

Discovery used one conventional SciPy/HiGHS LP with227 justified zeros
(195 positive and32 cross-family), followed by exact reconstruction.
Only the175 displayed premises occur in the final certificate. The
standalone check does not import the solver or reconstruction code. This
is not an implementation or verification of OpenAI's recent LP algorithm,
nor a Lean proof, novelty claim, human peer review or independent lab assessment.

Brooklyn Rose Ludlow supplied the original research agenda. The cited
authors retain construction and prior-method credit; unit averaging,
Ramanujan transforms and rational LP duality are established tools.
Preparation session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`:
root proposed the actual boundary coloring, stronger clique set, LP and
uniform region, and assembled this note; derivative_audit supplied the
exact filler, sharp zero-quota analysis and uniform geometric proof;
codec_design_review checked the geometry and all rational columns and
prepared the standalone checker. Earlier packet contributors retain
credit for adopted reductions and source recovery. These contributors
are ineligible to independently assess their own contribution.

Requested lab check: verify the geometric175-shell implication and the
exact certificate, preserving the genuine four-hole construction and
the distinction between this fixed-prime region and the general open problem.
