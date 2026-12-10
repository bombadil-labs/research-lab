# An obstruction for every balanced partition at these parameters

Written deductions and an exact rational certificate, December 10, 2026.

Keep the primes (41,43,47,53), thresholds (2173,1505,47), and source
transversals U_i,Q_i from [CONSTRUCTION.md](CONSTRUCTION.md). Allow ANY
partition of each Q_i into p_i equal blocks, and any final translation.
For every resulting set A, every normalized nonnegative positive-definite
weak complement has zero Fourier coefficients at order N=4391633.
Consequently none of these partitions supplies a complement satisfying
(T1) and violating (T2).

This includes the [balanced alternative](REPARTITIONED-CANDIDATE.md),
although it avoids the earlier full-H coverage obstruction. This result
does not exclude other primes, thresholds or set constructions. The
ordinary set complement and its normalized autocorrelation still exist;
we exclude the desired T2 violation, not all complements.

## The necessary Fourier problem

Average a proposed complement over multiplication by units as in the
README. This preserves its constraints. Let beta in {0,1,2,3,4}^4 index
a spatial gcd shell, and alpha index a character order. Define

    y_beta = phi(M/d) fbar(d)/N,   d=product p_i^beta_i,
    g_alpha = F_(product p_i^alpha_i)/N.

Then y>=0, sum y=1, and y4444=1/N. The exact transform is

    g_alpha = sum_beta R(alpha,beta)y_beta,
    R(alpha,beta) = product_i r_(p_i)(alpha_i,beta_i),
    r_p(a,b) = 1 if a<=b; -1/(p-1) if a=b+1; 0 otherwise.

Positive definiteness requires every g_alpha>=0. Equal block sizes in the
source construction force g_alpha=0 on the fourteen nonempty proper
squarefree orders alpha in {0,1}^4. The only possible T2 violation for
the required T1 signature is g1111>0.

Normalization and convolution also force y_beta=0 whenever that shell
contains a nonzero A-A difference. The earlier clique proof supplies
207 such shells for every partition: all nonorigin positive-exponent
shells except (a,b,3,d), a=1,2,3 and b,d=1,2,3,4.
We now add 32 partition-independent constraints outside this set.

## A zero-block edge-cover bound

For two families i,j among 1,2,3, take a transversal pair with both
colors nonzero (the zero color is label p_i or p_j). Their two fiber
coordinate differences then have gcd exponent zero. Their shared fourth
coordinates range over the full interval [0,53^3). The other shared
coordinate ranges over disjoint low and high intervals:

| Pair | Shared prime | Low length L and color count c_L | High length H and color count c_H |
| --- | ---: | --- | --- |
| 1,2 | 47 | 2173, 41 | 101650, 43 |
| 1,3 | 43 | 47, 47 | 79460, 41 |
| 2,3 | 41 | 1505, 43 | 67416, 47 |

The low intervals start at zero; the high intervals start at L and end
at p^3. In pair 1,3 the low family is Q3, not Q1.

For a desired shared exponent b=1,2,3, put m=p^(b-1). Join two shared
coordinate values if their difference is divisible by m but not pm.
Its number of edges C and maximum degrees satisfy

    C >= L*(floor(H/m)-ceil(H/(pm))) = C_lower,
    Delta_L <= ceil(H/m)-floor(H/(pm)),
    Delta_H <= ceil(L/m)-floor(L/(pm)).                  (1)

These follow by counting a residue class in an integer interval. For
fourth-coordinate exponent d=1,2,3 the full fourth-coordinate graph is
regular of degree 52*53^(3-d); for d=4 it is the equality graph of degree
one. The remaining unrelated transversal-coordinate counts multiply
both the edge count and all deletion bounds by the same factor.

The two zero-color blocks have fractions 1/c_L and 1/c_H of their full
transversals. Edges incident to these blocks number at most their sizes
times the corresponding maximum degrees. Thus they cannot cover every
edge if

    C > (L/c_L)*Delta_L + (H/c_H)*Delta_H.               (2)

An uncovered edge has two nonzero colors and realizes the required
difference. This remains true when colors depend arbitrarily on every
transversal coordinate; no uniformity of color projections is assumed.

Using (1), the integer sufficient margin

    c_L*c_H*C_lower - c_H*L*Delta_L - c_L*H*Delta_H

has the following strictly positive values:

| Pair | b=1 | b=2 | b=3 |
| --- | ---: | ---: | ---: |
| 1,2 | 362973946731 | 7708872972 | 163835672 |
| 1,3 | 6707888457 | 152437074 | not certified |
| 2,3 | 191138553563 | 4654904284 | 112823572 |

Every certified case holds for all d=1,2,3,4, including equality in
coordinate four. Therefore these 32 shells always contain differences:

    (0,0,b,d), (b,0,0,d), b=1,2,3 and d=1,2,3,4;
    (0,b,0,d), b=1,2 and d=1,2,3,4.                    (3)

Do not include the omitted pair 1,3 case b=3. Its sufficient margin is
-104152, and even its exact edge count does not beat the deletion bound.
Together with the previous 207 shells, (3) gives 239 required zeros.

## The exact rational identity

The certificate in `tiling-family-certificate.json` supplies rational
coefficients z for the sixteen equalities, and nonnegative coefficients
lambda_alpha for Fourier inequalities. Let P be the fourteen proper
squarefree orders, let o=(4,4,4,4), and set

    s_beta = z0 + z1*1_(beta=o)
             + sum_(alpha in P) z_alpha R(alpha,beta)
             - sum_alpha lambda_alpha R(alpha,beta)
             - R(1111,beta).                          (4)

Exact arithmetic verifies

    z0 + z1/N = 0,
    lambda_alpha >= 0,
    s_beta >= 0 outside the 239 forced-zero shells.    (5)

Multiply (4) by y_beta and sum. The equalities and forced zeros give

    g1111 + sum_alpha lambda_alpha g_alpha
            + sum_(beta not forced) s_beta y_beta = 0. (6)

Every term on the left is nonnegative. Hence g1111=0. No strict
prime-power margin or T1 assumption is needed for this vanishing step.
Every original Fourier value at order N is nonnegative and their unit
average is zero, so each original value also vanishes.

For completeness, an exact feasible baseline is supported on {0,4}^4:

    y_beta = product_i [(p_i-1)/p_i if beta_i=0,
                       1/p_i if beta_i=4],

and zero elsewhere. Its transform is nonnegative, its origin mass is
1/N, and every order with an exponent one is zero. Thus the certified
zero bound is attained. This baseline is the unit average of the
normalized autocorrelation of the common set complement B.

## Discovery, checks and next direction

The first full-shell relaxation used only the 207 original zeros. It
had an exactly verified positive rational point with margin 1/100464.
That point was not a complement: it placed positive mass on additional
universally occupied shells, including 0011 from (3). It motivated the
new geometric constraints rather than a claim of a counterexample.

We also proved four connector shells 0111,1011,1101,1110 are always
occupied. Each Q_i contains a box covering every residue class of each
transverse prime. Any two differently colored points have a common
neighbor whose three residues avoid both of theirs; one connecting edge
changes color, giving the stated shell. The strengthened numerical
search included these four zeros (243 in total), but the exact identity
(4) is already nonnegative on their columns. Thus only the 239 zeros
proved above are needed. Removing those four constraints requires no
new numerical optimization.

From this directory run ordinary Python without `-O`:

```text
python tiling_family_check.py
```

The standard-library checker verifies the geometric integer controls,
the rational identity on every free shell, all Fourier coefficients of
the baseline, and deliberate corruption rejection. Floating-point
optimization proposed the coefficients; rational arithmetic establishes
the result. The full numerical attempts and rejected reconstructions
were retained locally. This is an exact finite certificate with written
geometric proofs, not a Lean build or an independent lab assessment.

Changing the balanced partitions alone is now an exhausted direction at
these parameters. A new candidate must change a hypothesis of this
family obstruction. The next useful question is which parts extend to
other source parameters, before trying another numerical parameter grid.
The general positive-definite weak-tiling question remains open here.

Source construction credit remains with Kiss, Laba, Marshall and Somlai,
arXiv:2507.11672v2, Theorem 10.1. Brooklyn supplied the research objective;
root derived the edge-cover and connector criteria; codec_design_review
checked the geometry and independently reconstructed the rational
certificate using Ramanujan arithmetic; codec_engine implemented the
relaxations, reconstruction and checker. These are preparation
contributors from codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a,
not independent lab reviewers.
