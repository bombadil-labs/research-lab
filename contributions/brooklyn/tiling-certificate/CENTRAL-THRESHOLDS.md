# A central-threshold obstruction from 123 spatial shells

Written proof and exact rational certificate, December 11, 2026 UTC.

At primes `(41,43,47,53)`, every equal partition in the source construction is excluded as a source of the desired positive-definite T1/not-T2 weak complement whenever the admissible thresholds satisfy

    2209 <= d1 <= 68919,
    1681 <= d2 <= 67240,
    1849 <= d3 <= 77658.                                 (1)

Here admissible retains all printed and actual coordinate bounds and all four equal-block divisibility conditions. The upper endpoint for d1 already incorporates the stricter printed bound `d1<41^3-1`; the geometric argument alone allows d1 up to 101614. The rectangle does not assert that every threshold triple in it admits equal blocks. The central triple `(51906,34443,40185)` does and is covered.

Every normalized nonnegative positive-definite weak complement has zero Fourier values at order `N=41*43*47*53`. No T1 hypothesis is needed for this vanishing. This is a fixed-prime threshold theorem, not a solution of general positive-definite weak tiling or a theorem for arbitrary primes.

The set construction is due to Kiss–Laba–Marshall–Somlai, *Lower bounds for mask polynomials with many cyclotomic divisors*, [arXiv:2507.11672v2](https://arxiv.org/pdf/2507.11672v2), Theorem 10.1, equations (10.2)–(10.5), reproduced in [CONSTRUCTION.md](CONSTRUCTION.md). The new result extends the threshold regions treated in [ALTERNATE-THRESHOLDS.md](ALTERNATE-THRESHOLDS.md). The earlier examples and their genuinely absent shells remain unchanged.

## 1. Exact necessary Fourier problem

Use the shell normalization from [FAMILY-OBSTRUCTION.md](FAMILY-OBSTRUCTION.md) and ALTERNATE-THRESHOLDS.md. For `alpha,beta` in `{0,1,2,3,4}^4`, put `o=(4,4,4,4)` and

    R(alpha,beta)=product_i rho_(p_i)(alpha_i,beta_i),
    rho_p(a,b)=1 if a<=b; -1/(p-1) if a=b+1; 0 otherwise.

For the unit-averaged complement, use masses `x=N*y` and write `G=R*x`. Necessary constraints are

    x>=0, sum x=N, x_o=1, G>=0,
    G_alpha=0 when alpha in {0,1}^4 and 0<sum(alpha)<4.     (2)

Equal block sizes make each source family a uniform coordinate axis in the prime-order quotient. Every proper nonempty squarefree Fourier order is therefore nonzero for A and forced to zero for its complement; the only possible missing mixed T2 order is N.

Unit averaging preserves the convolution equation because integer set masks have complete cyclotomic zero classes. Applied to the averaged complement, nonnegativity, normalization at zero and `1_A*f=1` force zero on every shell containing a nonzero difference of A. Positive definiteness makes each original Fourier value nonnegative, so zero averaged value at order N forces every original value there to vanish. These are the same established reductions as in the preceding certificates.

## 2. The 87 positive-exponent shells

Let `D={1,2,3,4}` and `E={1,2,4}`. Define Zpos as the union of

    {(a,b,4,d): a,d in D, b in E},
    {(a,4,c,d): a,d in D, c in E},
    {(4,b,4,d): b,d in D},
    {(4,4,c,d): c,d in D},                               (3)

with the origin removed. This gives 87 distinct shells.

The source Q1 transversal has y2 in `[d3,43^3)`, y3 in `[0,d1)`, and full y4. Its long fiber is coordinate 1. Fix y3 and choose 42 diagonal points indexed 0,...,41 in active y2/y4 coordinates, at steps `43^(b-1)` and `53^(d-1)`; hold a coordinate fixed if its exponent is 4. These points fit when

    43^3-d3 > 41*43,       53^3 > 41*53^2.              (4)

Two points share one of 41 colors. Their index difference is at most 41 and hence a unit modulo 43 and 53, giving exactly the desired transversal valuations. Their coordinate 1 long fibers give any desired positive exponent independently. This proves the first set in (3).

Fix y2 instead and use y3/y4 to prove the second set, under

    d1 > 41*47,           53^3 > 41*53^2.               (5)

The bounds in (1) imply `43^3-d3>=1849>1763=41*43` and `d1>=2209>1927=41*47`. Thus (4)–(5) hold throughout the claimed region. Both arguments use only one of y2,y3 actively, not a missing large-valuation clique in both.

For the third set in (3), fix y1,y3 in Q2 and use 44 y4 points. Their span is at most `43*53^2<53^3`; two share one of 43 colors. The coordinate 2 fiber supplies its positive exponent. For the fourth set, fix y1,y2 in Q3 and use 48 y4 points, since `47*53^2<53^3`; use the coordinate 3 fiber. When every transversal coordinate is inactive, one long fiber supplies the remaining nonorigin cases. Admissibility ensures all needed source boxes are nonempty.

These are ordinary same-color pigeonhole arguments and allow arbitrary dependence of every color on every transversal coordinate. No special coloring, lexicographic partition or equal-block component lemma is used here.

## 3. The 36 two-zero shells

The remaining set is

    Zcross={(0,0,b,d),(0,b,0,d),(b,0,0,d):
             b in {1,2,3}, d in D}.                      (6)

For each pair of families, apply the low/high edge argument from PARAMETER-GEOMETRY.md:

| pair | shared prime p | low length L | low/high color counts |
|---|---:|---:|---|
|A1,A2|47|d1|41,43|
|A1,A3|43|d3|47,41|
|A2,A3|41|d2|43,47|

Let `H=p^3-L`, `m=p^(b-1)`. Join low/high y values when their difference is divisible by m but not pm. If C is the edge count and DeltaL,DeltaH are maximum degrees, the zero-color blocks cannot cover all edges when

    C > L*DeltaL/cL + H*DeltaH/cH.                       (7)

This uses equal block sizes, not a uniform distribution of their locations. To see the arbitrary-dependence scope, first restore the other transversal coordinates and the shared y4 relation. That relation is regular, including equality for d=4. Total edges and maximum-degree deletion bounds acquire the same positive multiplicity factors, which cancel to (7). An uncovered edge has nonzero colors in both families, hence unit differences in their two fiber coordinates, and the required shared and fourth-coordinate exponents.

The exact residue floor/ceiling bounds give the sufficient condition

    (1-1/p)(1-1/cL-1/cH)
       > (2m/H)(1+1/cL) + 2m/(L*cH).                    (8)

For every shared axis, (1) gives `p^2<=L<=p^3-p^2`. If necessary reflect both intervals by `y -> p^3-1-y` and exchange their color counts; this preserves all exact valuation edges and (7). We may therefore arrange `p^2<=L<=H` and `H>=p^3/2`. Since `m<=p^2` and all shared/color primes are at least 41, the right side of (8) is at most

    (4/41)*(42/41)+2/41 = 250/1681,

whereas its left side is at least

    (40/41)*(39/41) = 1560/1681.

The strict rational comparison proves all nine edge cases and hence all 36 shells in (6), uniformly throughout (1). No threshold grid or per-partition experiment is required.

For the central triple, direct integer residue counts give these positive margins in (7):

| pair | b=1 | b=2 | b=3 |
|---|---:|---:|---:|
|12|108007459638/43|2297949386/43|49880304/43|
|13|60389858538/41|1404355334/41|33387464/41|
|23|52027466538/47|1268912315/47|31668315/47|

The central transversal cardinalities are 303865063196964, 266218461619587, 206268849763110, 142228833903202; they are respectively divisible by 41, 43, 47, 53. The exact checker verifies these arithmetic facts separately from the uniform proof.

## 4. Exact rational dual

The [sparse certificate](tiling-central-certificate.json) gives 24 nonnegative Fourier multipliers lambda_alpha, signed multipliers z_alpha on proper squarefree equations in (2), and

    z_mass=-76753517/7337961225504,
    z_origin=337073278123261/7337961225504.

For each of 625 columns define

    S_beta = z_mass + z_origin*1_(beta=o)
             + sum_proper z_alpha R(alpha,beta)
             - sum_alpha lambda_alpha R(alpha,beta)
             - R((1,1,1,1),beta).                        (9)

Exact rational checking proves `S_beta>=0` off `Zpos union Zcross`, that the negative-slack set is precisely those 123 shells, and that `N*z_mass+z_origin=0`. Multiply (9) by x_beta, sum, and use (2) and the 123 forced spatial zeros. The result is

    G1111 + sum_alpha lambda_alpha G_alpha
          + sum_(beta outside Zpos union Zcross) S_beta*x_beta = 0.

Every term is nonnegative. Therefore `G1111=0` directly. The target coefficient is 1; no strict higher-prime-power margin or T1 assumption is needed.

The usual product baseline, local masses `x_i(0)=p_i-1`, `x_i(4)=1` and zero elsewhere, has mass N, origin mass 1, nonnegative Fourier transform, proper squarefree zeros, and zero on all 123 shells. It attains target zero. Thus the theorem excludes a T2 violation rather than claiming the necessary system is infeasible.

## 5. Reproduction, scope and attribution

Run `python tiling_central_check.py` without `-O`, using the sparse static certificate. The check uses only exact standard-library arithmetic and passes all 625 columns, 502 free-column signs, 123 forced shells, the affine identity, nine central edge margins, admissibility, the uniform-region bound, a feasible baseline, and three deliberately corrupted certificates. The written geometry proves its applicability to arbitrary equal partitions; no checker enumerates those partitions.

Discovery used one central-threshold necessary LP with 244 provisional spatial zeros. Exact reconstruction produced a rank 39 identity using only 123 of them. The additional one-zero/component and connected-graph premises were discarded from this proof. Their presence in discovery is not a premise of the final theorem. No full Fourier signature, prime grid, new large-set construction, formal proof-assistant verification or independent lab review is claimed. The general positive-definite weak-tiling question remains open.

Brooklyn Rose Ludlow supplied the agenda. The source authors retain construction credit; unit averaging, Fourier order reduction and LP duality retain their established prior art. Preparation session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`: continuation derived central geometry and threshold bounds; codec_design_review derived the necessary relaxation, exact sparse dual and symmetric interval extension; derivative_audit independently checked geometry and rational columns; root checked the argument and prepared public integration and a separate checker. These are contributor checks, not a priority claim or independent lab assessment.
