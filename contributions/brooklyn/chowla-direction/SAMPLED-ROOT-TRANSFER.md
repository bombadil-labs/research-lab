# Sampling transfers the unsigned root cut norm at a growing scale

Written contributor deduction, December 10, 2026; awaiting lab assessment.

The question is whether the source's endpoint-adaptive extra roots can be
compared on ordinary intervals while B grows with X. Under the source
inputs specified below, the answer is yes for the unsigned cut norm:
B=(log X)^theta with 0<theta<2/3 is a sufficient range. A bounded sampled
matrix inspects only r=ceil(M B^.18)=O(B^.50) roots. Its expected cut-norm
error is O(B^(-.01)); a positive-cylinder argument compares those adaptive
queries with their actual Haar law. This replaces the proposed growing
moment step and does not require full total variation for all candidates.

The result does not give the signed moving-profile convergence or the
four-Liouville-factor cancellation needed for Chowla. It is a written
deduction from adopted source estimates, not an independent audit of the
upstream proof, a numerical experiment, or a compiled formal proof.

## Source pins, assumptions and requested assessment

Source: OpenAI, *The joint Dickman law for consecutive integers*, commit
[3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections).
The exact arithmetic.tex blob is 5e063702f402648aaf6a954f75212e6d29bea338;
the graph.tex blob is 3fc64698f1ac27dda89aeea8ecde6067fcf49266.

We adopt these specific source statements, with its regularity parameters,
C6 and sufficiently large Cstar fixed before B grows:

- arithmetic.tex, definitions of P0=B^1000, z=exp(4B), R=B/log P0 and
  regular K; equation (8) and the strict weight-exponent choices give
  sup K<=B^.16 eventually. The regularity-loss lemma, particularly its
  independent-prime clause at lines 743-749, applies to probabilities
  1/(2p)+O(p^-2).
- graph.tex, candidate construction at lines 208-230, nonnegative weights
  (17)/(20), polynomial candidate/matrix-mass bounds, and the every-type
  conditional mean (23), which gives E sum L=O(M).
- graph.tex, independent-root comparison (21), proof lines 319-479:
  actual-Haar conditioning over primes, structural exclusions, p-adic
  next-digit handling, conditional coupling, and the bounded expected-cut
  estimate. We do not promote this to an unproved growing-moment bound.
- The [endpoint-site comparison](ENDPOINT-SITE-TRANSFER.md), which gives
  joint-scale arithmetic/Haar comparison of all bounded endpoint tests.
  Switching Haar endpoints to independent sites separately costs
  O(M^2/P0) times the observable amplitude.

Part A is a finite statement requiring none of the source concentration
or regularity results. Part B uses exactly the source inputs above.
The root identities and the extra-root independence are distinct claims:
Part A retains actual Haar dependencies, and only afterward do we invoke
the source's Haar coupling.

The lab is asked to check the positive polynomial remainders, especially
(A5)-(A7), the no-cap sampling argument (B2)-(B4), and the stated source
interfaces. Arbitrary dependence on the averaging variable outside the
specified residue tests is excluded. For varying smooth position s=u/X,
the final section states the additional uniform regularity requirement.
No novelty claim is made for Mobius inversion, CRT, importance sampling,
or Bernstein's inequality.

## Part A: finitely many adaptively selected root tests

### Abstract finite model

Let P be a finite set of primes p>P0, where P0>M, let z=max P,
and let I contain N consecutive integers. The endpoint configuration H(u) records (i,p) with
p dividing u+i, 1<=i<=M. At each prime at most one endpoint hits.
Let K=|H|, sigma=sum_P 1/p, mu=M sigma.

For EVERY possible exact endpoint configuration e, choose deterministically
at most r extra tests per prime. A test is a specified residue class modulo
p or p^2 (or identically zero). Its definition can depend arbitrarily on e.
For that fixed e, each test has Haar probability at most 1/p. Group all its
tests at p into one categorical prime block Z_e,p, with zero meaning no
test hits. Thus P_H(Z_e,p != 0)<=r/p, even when root classes coincide.
Write J_e for the number of nonzero root prime blocks and nu=r sigma.

The arithmetic variable u determines these tests by the SAME fixed residue
conditions. Haar means independent uniform residues modulo p^2 over p.
For any functions f_e of all root prime blocks with |f_e|<=1, consider

    F(u)=f_H(u)(Z_H(u)(u)).

No restriction on the number of possible endpoint branches or the choice
of their selected roots is imposed. There is no external dependence on u
other than the endpoint and residue tests just specified.

The actual source root m=(c(u+i)-b)/(ab) fits: at p not dividing ab its
test is one class modulo p (or impossible if p divides c); at p dividing
ab, squarefreeness and coprimality make its test one class modulo p^2.
These are well-defined extensions of the root test away from the endpoint
congruence gate. On that gate they are the required quotient tests.

### Polynomial construction and positive remainders

Choose nonnegative integers k,d,D. For a compatible endpoint pattern e,
let delta_e be its positive containment event, and chi_e its exact-state
event. Only enumerate e with |e|<=k. The initial discarded error is at
most 1_(K>k), dominated by binom(K,k+1).

Use the truncated absence gate

    G_e = delta_e sum_(j=0..d) (-1)^j binom(K-|e|,j),
    A_e = delta_e sum_(j=0..d) binom(K-|e|,j).

Both binomial expressions expand in endpoint containment monomials outside
e, and are taken as zero when delta_e=0. The elementary alternating-sum
identity gives

    |chi_e-G_e| <= delta_e binom(K-|e|,d+1),
    |G_e| <= A_e <= delta_e 2^(K-|e|).                 (A1)

For fixed e apply categorical Boolean Mobius inversion to f_e: a term
on a prime subset U is the alternating sum of f_e with all prime blocks
outside subsets of U set to zero, retaining their nonzero values on U.
Its coefficient has absolute value <=2^|U|. Keep degrees <=D, calling
the resulting function P_e. Boolean inversion is exact when J_e<=D.
For J_e>=D+1 use

    binom(J_e,j)<=binom(D+1,j)binom(J_e,D+1), 0<=j<=D.

Then |f_e-P_e|<=1+sum_(j<=D)2^j binom(J_e,j), giving the pointwise bound

    |f_e-P_e| <= (1+3^(D+1)) binom(J_e,D+1).           (A2)

This is valid for categorical blocks and does not require their values
to be independent. The final polynomial is Q=sum_(|e|<=k) G_e P_e.
Equations (A1)-(A2) give

    |F-Q| <= R0+R1+R2,
    R0 = binom(K,k+1),
    R1 = sum_(|e|<=k) delta_e binom(K-|e|,d+1),
    R2 = (1+3^(D+1)) sum_(|e|<=k) A_e binom(J_e,D+1). (A3)

Every Rj is a finite polynomial with NONNEGATIVE cylinder coefficients.
This fact will pay the arithmetic remainders without conditioning an
ordinary interval on an exact endpoint state.

### Aggregate Haar error; no multiplication by branch count

Endpoint hit primes are independent Bernoulli(M/p) under Haar. Therefore

    E_H R0 <= mu^(k+1)/(k+1)!,
    E_H R1 <= exp(mu) (2mu)^(d+1)/(d+1)!.              (A4)

For the second inequality enlarge the e-sum to all subsets of H and use
sum_e binom(K-|e|,d+1) <= 2^K binom(K,d+1). The factorial-moment generating
function gives the stated bound. This enlargement is only for the Haar
estimate: the actual polynomial remains truncated at |e|<=k.

For R2 condition only on delta_e, NOT on chi_e. Primes supporting e may
force root blocks, but there are only |e| of them. At every other prime,
write X for its endpoint hit indicator and Y for its root nonzero-block
indicator. No independence between X and Y is needed:

    E_H[2^X 7^Y] = 1+P(X=1)+6P(Y=1)+6P(X=Y=1)
                 <= 1+(M+12r)/p.

Independence across different primes, conditional on the positive endpoint
hits, consequently gives

    E_H[2^(K-|e|) 7^J_e | delta_e]
        <= 7^|e| exp(mu+12nu).

The positive densities of all endpoint branches obey

    sum_e P_H(delta_e) 7^|e|
       <= product_P(1+7M/p) <= exp(7mu).

Since binom(J,D+1)<=7^J/6^(D+1), equation (A3) yields

    E_H R2 <= 2 * 2^(-(D+1)) exp(8mu+12nu).           (A5)

This is the essential adaptive estimate. Rare exact-state probabilities
are never divided out, and the tail is not multiplied by the number of
endpoint branches. Constants in (A4)-(A5) do not depend on how roots are
selected from e or whether their residues coincide.

### Ordinary-interval comparison and degree cost

Each nonzero categorical root value is a union of residue classes modulo
p^2. Expand into those atoms; using up to p^2 atoms per prime is a crude
but sufficient bound. Each product of endpoint and root atoms is either
incompatible or a single CRT class, with local modulus at most p^2.
Its ordinary-interval/Haar probability discrepancy is at most 1/N.

Let L=1+M|P|+sum_P p^2, and let mass mean the sum of absolute cylinder
coefficients before combining identical terms. Direct expansion gives

    mass(Q)  <=(k+1)(d+1)(D+1)2^D L^(k+d+D),
    mass(R0) <=L^(k+1),
    mass(R1) <=(k+1)L^(k+d+1),
    mass(R2) <=(1+3^(D+1))(k+1)(d+1)L^(k+d+D+1).

There are at most (k+1)L^k endpoint branches, at most (d+1)L^d
absence-gate terms per branch, and at most (D+1)L^D root atom terms,
with Mobius coefficient bounded by 2^D. The analogous remainder counts
use one extra degree. Thus a convenient common upper bound is

    mass(Q)+mass(R0)+mass(R1)+mass(R2)
      <= Cpoly := 32(k+1)(d+2)(D+2)(6L)^(k+d+D+2)
       = exp(O((k+d+D+1)log(2L))).                    (A6)

This deliberately loose bound counts each endpoint-selected root list
separately. No global height-dependent root universe is enumerated.

Using positivity for Rj, and the triangle inequality for Q, equations
(A3)-(A6) imply

    |E_I F-E_H F|
      <= 2*[mu^(k+1)/(k+1)!
           +exp(mu)(2mu)^(d+1)/(d+1)!
           +2*2^(-(D+1))*exp(8mu+12nu)]
         +Cpoly/N.                                    (A7)

There is no claim that the displayed coefficient bound is optimal.
It is uniform over interval starting points, all endpoint-selected roots,
and all bounded f_e. Root collisions cost nothing EXTRA in this comparison
because the target is their actual Haar joint law, not independent roots.

For the source P0=B^1000, z=exp(4B), M=ceil(C6 floor(B^.32)),
and sigma=O(log B),
take k,d,D sufficiently large constant multiples of (M+r)log B. Then
the errors in (A7) are

    exp(-c(M+r)log B) + N^-1 exp(O(B(M+r)log B)).       (A8)

When r=O(M), the sufficient joint range theta<25/33 follows for
B=(log X)^theta and N comparable to X. Part B instead uses r=O(B^.50).
Every fixed polynomial amplitude is harmless for these errors. Choosing larger truncation constants can
also pay amplitudes exp(C M log B), for a fixed C, at unchanged power
range; their log-cost must actually be included in the chosen constants.


## Part B: the sampled cut-norm comparison

### Fixed-position model and lower bound for k_B

Fix the smooth position parameter s first. All assertions below are
uniform in this fixed s on the source compact set. Here X denotes our
ambient averaging scale. The source writes s=n'/(T x), so identifying
its n' with u gives X=T x, not x. The fixed-s theorem holds for any
interval I independently of that notation. Varying s=u/X requires the
separate freezing argument stated below.

For an unordered candidate e at sites i<k, write its source weight as

    w_e = a_e(S;s) K(Z_e),   a_e>=0,

where a_e includes all coefficient factors, endpoint quotient factors,
smooth factors, and 1/B, but excludes the extra root K factor. Let

    A=sum_e a_e,   W=sum_e w_e E_e,   Wtot=sum_(i,k) W_ik=2 sum_e w_e,

where E_e has a 1 at (i,k) and (k,i), and zero elsewhere. The latent
matrix is L=k_B sum_e a_e E_e, so its ordered total mass is 2 k_B A.
This factor two must not be dropped when using unordered sampling.

The source defines k_B=E K(S) under independent Bernoulli(1/p) hits.
With K0=R^.5 2^(-|S|), exponential tilting gives exactly

    k_B = [R^.5 product_P(1-1/(2p))] P_tilt(S regular),
    P_tilt(p in S)=1/(2p-1)=1/(2p)+O(p^-2).

The bracket tends to 1/2, since sum_P1/p=log(4R)+o(1) and
sum_P1/p^2=o(1). Arithmetic.tex lines 743-749 give regularity failure
O(epsilon_B+exp(-c3 Cstar)) for precisely this tilted law. Choose the
fixed Cstar sufficiently large, then B large. Consequently

    0<c<=k_B<=C.                                      (B1)

Source equation (8) and its strict exponent choices permit the convenient
bound F=sup K<=B^.16 for all sufficiently large B. The source's uniform
polynomial matrix-mass bound supplies a uniform polynomial bound for A
through (B1) and the latent total mass. All these are source inputs;
this note is not an independent audit of their arithmetic proofs.

### Conditional sampling inequality

If A=0 take the sampled matrix to be zero. Otherwise choose r iid
candidate indices J_1,...,J_r with q_e=a_e/A and set

    What=(A/r) sum_(t=1..r) K(Z_(J_t)) E_(J_t).

Condition on BOTH the endpoint sets and every actual root value: sampling
is now the only randomness. Then E_sample What=W. For fixed testing
signs epsilon,delta, the sign attached to e is

    eta_e=epsilon_i delta_k+epsilon_k delta_i,   |eta_e|<=2.

One sampled scalar is Y=A eta_J K(Z_J). Its centered absolute bound is
at most 4AF and its variance is at most

    E Y^2 <=4A sum_e a_e K(Z_e)^2 <=2AF Wtot.

Bernstein, union over at most 2^(2M) sign pairs, and integration of the
tail give, for the source normalization ||H||cut=M^-1 max|sum H_ik eps_i del_k|,

    E_sample ||What-W||cut
      <= C[sqrt(A F Wtot/(r M)) + A F/r].             (B2)

The constants absorb the two orientations and the absolute-value tail.
No distributional assumption on the fixed roots entered (B2).

If a probability law on endpoints/roots satisfies EA=O(M) and
E Wtot=O(M), Cauchy-Schwarz directly yields

    E E_sample ||What-W||cut
      <= C[sqrt(F M/r)+F M/r].                       (B3)

Indeed E sqrt(A Wtot)<=sqrt((EA)(E Wtot)). There is no cap on A,
no exceptional endpoint event, and no second-moment assumption here.

### First moments before the cut-norm comparison

The needed means do not assume the desired arithmetic cut theorem.

1. Under independent endpoint sites, graph.tex's uniform conditional-row
   mean gives E sum L=O(M), hence EA=O(M) by (B1). Its endpoint-only
   polynomial bound permits the source endpoint coupling and the already
   proved joint-scale endpoint transfer to give EA=O(M) under actual Haar
   and under the ordinary interval law as well.

2. The source's ACTUAL-HAAR conditional root coupling, together with its
   polynomial mass control and small failure probability, gives
   E_H Wtot=O(M). Equivalently use the fixed-Haar independent-root
   comparison with comparison matrix zero; positivity identifies cut norm
   with Wtot/M. The source site-square error is included when passing
   between its original matrix and the candidate-defined W.

3. To obtain the ARITHMETIC first moment, use only ONE sampled candidate.
   Conditional on the arithmetic data, the sampling expectation of

       2 A K(Z_J)/M

   is Wtot/M. This observable has deterministic polynomial amplitude and
   inspects just one endpoint-selected root. Fix the auxiliary uniform
   sampling seed; candidate selection is then a deterministic function of
   the endpoint pattern. Apply Part A with r=1, uniformly in that seed,
   and integrate the seed afterward.
   This transfers its mean to actual Haar. Thus E_I Wtot=O(M), using the
   already known Haar first moment. This is not a circular invocation of
   a full-cut arithmetic comparison.

The endpoint-only first-moment coupling has polynomial amplitude of the
source size; its error O(M^2/P0) times that amplitude tends to zero.

### A bounded test of r selected roots

Let C(S;s) be any fixed endpoint-only comparison matrix of deterministic
polynomial total absolute mass. For every fixed r-tuple of independent
uniform sampling seeds, the observable

    ||What-C(S;s)||cut

is a function of the endpoint pattern and at most r selected roots. Its
amplitude is polynomial: ||What||cut<=2AF/M and the comparison matrix has
the assumed bound. Selection may be arbitrarily discontinuous in the
endpoint sets; no continuity in the sampling probabilities is needed.

Apply the adaptive-root lemma to this bounded observable, then average
the seeds. The norm's reverse triangle inequality and (B3), under each
law separately, prove

    |E_I ||W-C(S;s)||cut - E_H ||W-C(S;s)||cut|
      <= O(sqrt(F M/r)+F M/r) + adaptive_transfer_error. (B4)

The adaptive lemma compares to actual Haar, retaining all its correlated
root tests. Equation (B4) allows a general endpoint-only C(S;s). Applying
the source's comparison (21) afterward requires its narrower class:
pair-local entries C_ik(S_i,S_k;s), symmetric, zero on nonallowed pairs,
and total absolute mass O(B^10) uniformly in the endpoint arguments.
Only polynomial amplitudes enter; a polynomial coupling failure is never
multiplied by a growing high moment. The earlier concern about amplified
rare coupling failures is therefore bypassed, not assumed away.

Equation (B4) permits any fixed polynomial comparison-matrix amplitude.
The further switch from actual Haar endpoints to independent sites must
still pay its O(M^2/P0) error with that amplitude. In the source's stated
O(B^10) class this is harmless. Do not extend that latter claim to
arbitrarily large polynomial exponents while keeping P0=B^1000 fixed.

### A concrete unoptimized joint range

Take

    r=ceil(M B^.18),   F<=B^.16,   M=ceil(C6 floor(B^.32)).

Then r=O(B^.50), and the sampling error in (B4) is
O(B^(-.01)+B^(-.02)). The adaptive lemma, with truncation orders a
sufficiently large constant times (M+r)log B, has errors

    exp(-c B^.50 log B) + N^-1 exp(O(B^1.50 log B)),   (B5)

after the fixed polynomial amplitude is included. Thus for N comparable
to X and B=(log X)^theta the comparison tends to zero whenever

    0<theta<2/3.

The illustrative overlap (5/8,2/3) is nonempty; its lower endpoint is
not needed for this unsigned theorem. Choosing a sharper exponent can
enlarge the upper endpoint, but no optimization is required here.

The original arithmetic matrix agrees with the candidate-defined matrix
away from endpoint site squares. Uniformly over a length-N interval,

    P_I(any site square) <= M sum_P 1/p^2 + M|P|/N.

Multiplication by the source O(B^10) mass bound is negligible in the
stated joint range, since P0=B^1000 and |P|<=exp(4B). Under Haar the
second term is absent. This error is paid separately; square absence is
not used to condition the p-adic next digits in the root lemma.

### Position variation and remaining signed work

All sampling and arithmetic comparison above first fix s. To handle
s=u/X, a sufficient additional assumption is a uniform polynomial
Lipschitz bound in cut norm or dominating total mass for the original
and comparison kernels. Freeze s on polynomially many common bins so
that the resulting freezing error tends to zero, and run the construction
independently on each bin. An alternative is a common bounded-variation
measure, with polynomial total mass, dominating all these kernels'
variation uniformly in the endpoint/root configurations, together with
a paid common-partition freezing bound. A separate BV bound for each
configuration does not by itself provide that common partition.

Freeze the actual kernel before defining the candidate sampling
probabilities; their inverse-CDF discontinuities then cause no issue.
The bin count multiplies the 1/N term in (B5). Both that count and the
kernel freezing error must be paid. Mere pointwise uniformity in s,
or unquantified smoothness, is insufficient. The scale X here remains
the ambient averaging scale, equal to T x in the source's notation.

The source conditional mean, regularity-loss, Haar root coupling and
endpoint sampling assertions remain adopted inputs. This result pays
an unsigned growing-scale cut comparison; it supplies neither signed
moving-profile convergence nor cancellation of the actual four Liouville
cofactors on their sparse progressions. The 5/8 local-uniformity range
for polynomial phases must not be relabeled a full higher-Gowers result.


## Preparation and limits of attribution

Brooklyn Rose Ludlow supplied the research objective. OpenAI supplied the
source weights, regularity estimates, conditional means, Haar root coupling
and graph architecture. In preparation session
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, /root proposed the adaptive
branch-truncation route and the bounded candidate-sampling application;
/root/codec_design_review derived the aggregate positive remainders,
checked the sampling variance and first-moment closure, and assembled
and checked the resulting note and pinned source paths. /root also
checked the assembled derivation and its fixed-position scope. These
are author-side preparation checks, not independent validation.
The endpoint-only lemma used here was derived by
/root/continuation, with preparation checks by /root, /root/derivative_audit
and /root/binary_transfer_audit as attributed in that note. These are
preparation contributors, not independent lab reviewers.

The earlier six-mask approximation remains a covariance result; no
fixed-r error estimate has been substituted for a growing-Lr theorem.
The present bounded sampling construction avoids that substitution and
avoids amplifying rare coupling failures by a high moment. A genuine
quantitative signed arithmetic estimate remains the next mathematical
obligation; successful unsigned transfer does not establish it.
