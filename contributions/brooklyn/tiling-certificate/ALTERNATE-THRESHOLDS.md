# A 75-shell obstruction beyond the canonical thresholds

Written proof and exact rational certificate, December 11, 2026 UTC.

The thresholds `(1,2021,705)` genuinely escape four shells used by the
[canonical parameter proof](PARAMETER-GEOMETRY.md). Nevertheless, **every
equal partition at these thresholds is also excluded**: every normalized
nonnegative positive-definite weak complement has zero Fourier values at
order `N=41*43*47*53`. A different, smaller set of 75 forced spatial zeros
suffices. No T1 assumption is needed for the vanishing result.

The same certificate proves a wider fixed-prime result. Keep the source
construction and primes `(41,43,47,53)`. For any admissible thresholds with

    1 <= d1 < 8836,       1681 <= d2 <= 62197,             (1)

every equal partition has the same exclusion, regardless of d3. Here
**admissible** retains all printed and actual coordinate bounds and the
four equal-block divisibility conditions; it does not mean every triple
in the displayed rectangle. This is not a theorem for arbitrary primes,
arbitrary thresholds, or general positive-definite weak tilings.

The source is Kiss–Laba–Marshall–Somlai, arXiv:2507.11672v2, Theorem 10.1,
equations (10.2)–(10.5), as reproduced in [CONSTRUCTION.md](CONSTRUCTION.md).
The earlier construction, canonical proof, and absent-shell example remain
unchanged. The new obstruction does not assert that those absent shells
were present after all.

## 1. Exact necessary Fourier problem

Use the normalization in [FAMILY-OBSTRUCTION.md](FAMILY-OBSTRUCTION.md),
but set `x_beta=N*y_beta`. Write `beta,alpha` in `{0,1,2,3,4}^4`,
`o=(4,4,4,4)`, and

    R(alpha,beta) = product_i rho_(p_i)(alpha_i,beta_i),
    rho_p(a,b) = 1                 if a<=b,
               -1/(p-1)          if a=b+1,
                0                otherwise.

For the unit-averaged complement, put `G_alpha=sum_beta R(alpha,beta)x_beta`.
Then

    x>=0, sum x=N, x_o=1, G>=0,
    G_alpha=0 for 0<sum(alpha)<4, alpha in {0,1}^4.         (2)

The last fourteen equations follow from equal block sizes: on the product
quotient of prime orders, each source family contributes a uniform axis.
Its Fourier amplitude is the sum of the positive family sizes on the
coordinates where the character is trivial. Thus A has no proper nonempty
squarefree zero. Its sole possible mixed T2-failure order is N.

Nonnegativity and `1_A*f=1`, evaluated at a point of A with `f(0)=1`, force
f to vanish on every nonzero difference of A. Unit averaging therefore
forces x to vanish on any shell containing such a difference. Unit
averaging preserves the convolution constraint because an integer set
mask has complete cyclotomic classes of zeros. Finally, if the averaged
order-N Fourier value vanishes, every original value there vanishes:
positive definiteness makes each value nonnegative.

## 2. Only 75 spatial zeros are needed

The required set is

    Z1 = {(4,b,c,d): b,c,d in {1,2,3,4}} minus {o},
    Z2 = {(b,0,0,d): b in {1,2,3}, d in {1,2,3,4}}.       (3)

Their sizes are 63 and 12. Colors may depend arbitrarily on every
transversal coordinate; no product or lexicographic partition is assumed.

For Z1, fix y1 in Q2. The y3 interval has length `47^3-d1`; y4 ranges over
its full interval of length `53^3`. For any desired positive exponents in
coordinates 3 and 4, use 44 diagonal points with steps `47^(c-1)` and
`53^(d-1)`, holding a coordinate fixed when its exponent is 4. Such points
fit whenever

    47^3-d1 > 43*47^2,       53^3 > 43*53^2.             (4)

Among 44 points, two share one of the 43 colors. Their nonzero index
difference is at most 43, smaller than both 47 and 53, giving exactly the
required valuations. Their long coordinate-2 fibers supply any positive
exponent there independently. When both transversal coordinates are fixed,
one long fiber supplies the nonorigin cases. The y1 coordinate is equal.
This proves Z1. Condition (4) is exactly `d1<8836` in (1).

For Z2, pair A2 and A3. Their shared y1 coordinate ranges over the low and
high intervals `[0,L)` and `[L,41^3)`, where `L=d2`, `H=41^3-L`. Connect
two values when their difference is divisible by `m=41^(b-1)` but not
`41*m`. Let C be the number of such edges and let DeltaL,DeltaH be the
maximum degrees on the two sides. The zero-color blocks occupy fractions
1/43 and 1/47 of their complete transversals. They cannot cover every
edge if

    C > L*DeltaL/43 + H*DeltaH/47.                        (5)

The shared fourth-coordinate relation is regular, including equality for
d=4. Its degree and the unrelated coordinate multiplicities cancel from
both the total-edge and deleted-edge bounds. Consequently (5) remains
valid for arbitrary color dependence. An uncovered pair has nonzero
colors in both families, making coordinate-2 and coordinate-3 differences
units; the long fibers allow their lifts without changing y1 or y4.

At `d2=2021`, exact residue counts give:

| b | C | DeltaL | DeltaH | margin in (5) |
|---|---:|---:|---:|---:|
|1|131907228|65269|1972|5923533695/47|
|2|3217512|1593|49|144426027/47|
|3|80160|40|2|3545360/47|

All margins are positive, proving the twelve Z2 zeros.

For the whole interval in (1), the interval residue bounds from
[PARAMETER-GEOMETRY.md, Section 2](PARAMETER-GEOMETRY.md) give the sufficient
condition

    (1-1/41)(1-1/43-1/47)
      > (2m/H)(1+1/43) + 2m/(47*L).                      (6)

Since `m<=41^2`, `L>=41^2`, and `H>=4*41^2`, the right side is at most
`1/2+5/(2*41)=23/41`, whereas the left side is at least `1560/1681`.
The strict rational comparison proves (6) throughout the stated interval.
The d3-dependent positive factors cancel, so d3 imposes no further
condition in this argument beyond source admissibility.

## 3. Rational dual identity

[tiling-alternate-certificate.json](tiling-alternate-certificate.json)
contains fourteen nonnegative Fourier multipliers lambda_alpha, signed
multipliers z_alpha on some of the fourteen proper squarefree equations,
and two equality multipliers

    z_mass = -1/4018560,       z_origin = 4391633/4018560.

For every one of the 625 columns define

    S_beta = z_mass + z_origin*1_(beta=o)
             + sum_proper z_alpha R(alpha,beta)
             - sum_alpha lambda_alpha R(alpha,beta)
             - R((1,1,1,1),beta).                        (7)

Exact rational arithmetic verifies `S_beta>=0` outside Z1 union Z2, and
`N*z_mass+z_origin=0`. The negative-slack set is exactly those 75 shells.
Multiplying (7) by x_beta, summing, and using (2) and the forced zeros gives

    G_(1,1,1,1) + sum_alpha lambda_alpha G_alpha
                   + sum_(beta outside Z1 union Z2) S_beta*x_beta = 0.

Every term is nonnegative. Thus `G_(1,1,1,1)=0`, as required. This is a
direct bound on the target; it does not depend on strict higher-prime-power
Fourier margins, a T1 assumption, or a numerical solver tolerance.

The constraints are feasible. The product baseline with local masses
`x_i(0)=p_i-1`, `x_i(4)=1`, and zero elsewhere has mass N, origin mass 1,
nonnegative Fourier transform, all proper squarefree values zero, and
vanishes on the 75 shells. Its target value is zero. The theorem excludes
a T2 violation, not the existence of positive-definite weak complements.

## 4. Reproduction and evidence

Run `python tiling_alternate_check.py` without `-O`. It uses only the Python
standard library and the sparse static certificate. It checks all 625
columns, the 550 free-column signs, affine zero, the exact edge margins,
equal-block arithmetic for `(1,2021,705)`, the wider range comparison, and
three deliberately corrupted inputs. The written clique and covering
arguments supply the geometric implications; the checker does not pretend
to enumerate all partitions.

Discovery used one necessary 625-shell LP with a larger provisional set
of geometric zeros. Exact reconstruction produced a rank-25 rational
identity whose negative slack needed only these 75 shells. The stronger
provisional premises were discarded from the final proof. Separate direct
rational-column and residue calculations checked the certificate without
importing its reconstruction routine. No new prime grid, full Fourier
signature, proof-assistant build, or physical experiment is required or
claimed. The general weak-tiling problem remains open.

Brooklyn Rose Ludlow supplied the agenda. The source authors retain
construction credit; Fourier order reduction and LP duality retain their
established prior art. Preparation session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`: codec_design_review derived
the necessary relaxation and exact sparse dual; continuation completed
the explicit alternate partition and derived the wider geometric range;
derivative_audit independently checked the minimal geometry and rational
columns; root checked explicit first-partition witnesses, assembled the
public proof and separate checker, and integrated the result. These are
contributor checks, not independent lab review or a priority claim.
