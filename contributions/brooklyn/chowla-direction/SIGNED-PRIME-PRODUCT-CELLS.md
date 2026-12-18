# Signed prime-product cells: a uniform model estimate

Written contributor deduction, December 10, 2026. Awaiting lab assessment.
This note proves a local estimate for an independent random prime product.
It does not prove a correlation estimate for consecutive integers or Chowla.
The arithmetic amplification and its connection to our eight-origin family
remain separate, unverified steps. No RH or GRH assumption is used here.

## Claim and source interface

Let B tend to infinity and put

    alpha = 1/4, P0 = B^1000, a = log(P0)/B, R = 1/a,
    theta = B^(-1/10).

Independently include each prime P0 < p <= exp(4B) with probability alpha/p,
and let E be the product of the included primes. The empty product is 1.
Write L = log(E)/B and lambda(E) = (-1)^(number of included primes).
For every integer 1 <= d <= B, every unit residue r modulo d, and every
interval J contained in [theta,3], we claim

    |E[lambda(E) 1_(L in J) 1_(E = r mod d)]|
      << |J|/phi(d) * R^(-1/2) * theta^(-5/4) + B^(-80).       (1)

The implied constant is independent of B,d,r,J for sufficiently large B.
The threshold may be ineffective because of Siegel–Walfisz. For d=1 the
residue group has one element and phi(1)=1. Any consistent endpoint convention
is allowed, including intervals shorter than a full cell.

In particular, (1) supplies the model bound in Appendix B, equation (9), of
Brice Pouly, [*Joint cofactor signs in prime-factor windows on consecutive
integers*, 2611.01204v1](https://hexagonmath.org/pdf/2611.01204v1), with
cell length Delta comparable to B^(-11/10). That source states this local
estimate as unproved and treats its arithmetic insertion separately. We
address the displayed independent model only. No novelty claim is made for
the classical inputs or the delay-equation method, and no full audit of the
source's conditional operator argument is asserted.

The useful step is to retain the lower primes exactly and smooth only the
higher ones. Replacing the entire prime band by a continuum at once would
not automatically provide the necessary small-cell error.

## 1. Split the product and keep the low-prime cancellation

Set h=B^(-1/2) and Q=exp(Bh)=exp(sqrt(B)). For sufficiently large B,

    P0 < Q,  a < h,  theta > 8h,  and d < P0.

Write E=E_lo E_hi using primes at most Q and above Q, respectively. These
products are independent. Let S=log(E_lo)/B, sigma=lambda(E_lo), and let
u be its unit residue modulo d. The residue is a unit because all primes
exceed d. Three estimates for the exact low-prime law suffice:

    m_lo := E sigma = product_(P0<p<=Q)(1-2alpha/p)
             << (a/h)^(2alpha),                              (2)
    E S = (alpha/B) sum_(P0<p<=Q) log(p)/p << h,               (3)
    P(S > theta/2) << exp(-theta/(2h)).                       (4)

For (2), the factors are positive and log(1-2alpha/p)<=-2alpha/p.
Mertens' reciprocal-prime estimate gives
sum_(P0<p<=Q)1/p = log(log Q/log P0)+O(1), uniformly here.
The usual bound sum_(p<=Q)log(p)/p << log Q gives (3).
For (4), every low jump t=log(p)/B lies in [0,h], so

    log E exp(S/h)
      <= sum_(P0<p<=Q) (alpha/p)(exp(t/h)-1)
      <= (e-1) E S/h << 1.

Apply Markov's inequality. Since theta/h=B^(2/5), the tail in (4) is
smaller than any fixed inverse power of B. None of these estimates requires
a continuum approximation to the low primes or equidistribution of u.

## 2. The signed continuum density and its derivative

Consider a Poisson point process on [h,4] of intensity alpha dt/t. Let T be
the sum of its points, N their number, and define the signed measure

    nu_h(A) = E[(-1)^N 1_(T in A)].

Its atom at zero has mass m0=(h/4)^alpha. Write f_h for its continuous
density on positive arguments. Below 4 its cumulative signed mass is

    nu_h([0,x]) = m0 F(x/h),

where F(v)=0 for v<0, F(v)=1 for 0<=v<=1, and

    v F'(v) = -alpha F(v-1),  v>1.                           (5)

One derivation is the compound-Poisson convolution identity
x f_h(x) = -alpha nu_h([0,x-h]) for h<x<4: distinguish one jump and
multiply its intensity by its size. The factor t cancels the 1/t intensity;
the sign of the distinguished jump is negative. The atom is retained in
the cumulative mass. This also constructs (5) successively on unit intervals.

The following positivity argument concerns F, not the signed density.
Integrating (5), including the constant segment [0,1], gives

    v F(v) = integral_(v-1)^v F(t) dt
             + (1-alpha) integral_0^(v-1) F(t) dt, v>=1.     (6)

For 0<alpha<1, a first zero of F would have a strictly positive right
side in (6), a contradiction. Thus F>0. Equation (5) makes F decreasing,
and F(v-1)>=F(v) implies (v^alpha F(v))'<=0. Consequently

    0 < F(v) <= v^(-alpha), v>=1.

For 4h<=x<4 this gives

    f_h(x) = -alpha*m0/x * F(x/h-1),
    |f_h(x)| << h^(2alpha) x^(-1-alpha),
    |f_h'(x)| << h^(2alpha) x^(-2-alpha).                    (7)

For clarity, differentiating the displayed formula yields two nonnegative
terms for f_h': alpha*m0*F(x/h-1)/x^2 and
alpha^2*m0*F(x/h-2)/(x*(x-h)). The preceding bound on F controls both.
We only use (7) at x>=theta/2>4h and x<=3, away from the lower jumps and
the upper cutoff 4.

Independently give each point a uniform mark in G_d=(Z/dZ)^times. If N>=1,
the product of these marks is uniform in G_d conditional on N and all point
sizes. Therefore the joint signed density at every positive x and residue
r is exactly f_h(x)/phi(d). The zero-point atom is at (0,1) and is not
uniform over residues; it will be paid for separately.

## 3. Couple the high primes, preserving parity and residues

The analytic input is the classical Siegel–Walfisz theorem in the range
d<=(log x)^2, for reduced classes, together with the prime number theorem
when d=1. For a direct statement of the input, see Adam J. Harper,
[*Elementary Analytic Methods*, notes 2, section 7, p.11](https://warwick.ac.uk/fac/sci/maths/people/staff/harper/elementarymethodsnotes2.pdf).
We adopt this standard theorem, not a new zero-free-region assertion or an
effective version. Its usual exponential remainder implies every fixed
inverse power of log x in this fixed modulus range.

Partial summation, uniformly for h<=v<=w<=4 and r in G_d, gives for every
fixed A>0

    |sum_(exp(Bv)<p<=exp(Bw), p=r mod d) alpha/p
      - alpha/phi(d) * integral_v^w dt/t| <<_A B^(-A).        (8)

Indeed every endpoint is at least Q, and d<=B=(log Q)^2. Apply the prime
counting error O_K(x/(log x)^K) uniformly for all x>=Q. The reciprocal
partial-summation error is bounded by its endpoint errors plus
O_K(integral_Q^infinity dx/(x(log x)^K)), hence by
O_K((log Q)^(1-K)). Choose K>2A+1. This is an absolute error per residue,
not an unproved relative error on tiny intervals.

First replace each high Bernoulli inclusion by an independent Poisson
count of mean alpha/p. They can be coupled with failure probability

    O(sum_(p>Q) (alpha/p)^2) = O(Q^(-1)).

On success every count agrees, so parity and the residue product agree.
Next partition [h,4] into intervals of length at most epsilon=B^(-300),
using at most O(B^300) intervals and consistent endpoints. In each interval
and each unit residue, couple its Poisson count for the prime intensity to
the count for alpha dt/t times uniform residue measure. Poisson variables
of means m,m' have a coupling with mismatch probability at most |m-m'|.
By (8), with A=500, the union of all count mismatches has probability

    O(B^300 * phi(d) * B^(-500)) = O(B^(-199)).

Conditional on matched counts, pair the locations within each interval.
Every paired point retains its residue and moves by at most epsilon.
The continuum high count has mean alpha log(4/h)=O(log B); its chance
of exceeding B is smaller than B^(-100) for sufficiently large B. Outside
these failures the entire logarithmic sum moves by at most
delta=B*epsilon=B^(-299), with parity and product residue unchanged.

An endpoint crossing is controlled by the UNSIGNED continuum law of T.
Its density off zero is bounded by alpha/h: writing k_h(t)=alpha/t on
[h,4] and Lambda=integral k_h, the convolution series and
||k_h^{*j}||_infinity <= (alpha/h)*Lambda^(j-1) give

    ||density(T)|_(0,infinity)||_infinity
       <= (alpha/h)*(1-exp(-Lambda))/Lambda <= alpha/h.      (9)

For S<=theta/2, both endpoints of J-S lie at least theta/2. The atom at
zero cannot enter their delta-neighborhoods. Thus the probability of a
crossing is at most 4delta*alpha/h << B^(-100). This bounds the difference
of the signed indicator expectations as well, since their absolute values
are at most one (a mismatch costs at most twice its probability).

Consequently the high Bernoulli statistic can be replaced by the marked
continuum statistic, uniformly for all the required translated or partial
cells and all low realizations with S<=theta/2, at error O(B^(-100)).
We have not claimed total-variation proximity between discrete and continuous
location laws. This is a coupling with small location displacement, followed
by an unsigned endpoint estimate. Arbitrary bounded location tests would
not enjoy the same conclusion.

## 4. Convolve and pay the displacement of the low product

Discard S>theta/2 using (4). For the remaining low realizations, the high
zero-point atom cannot reach J. Uniformity of the product mark removes the
low residue u by rotation. The expectation in (1) is therefore

    1/phi(d) * E[sigma 1_(S<=theta/2) integral_J f_h(x-S) dx]
      + O(B^(-100)).

Replace f_h(x-S) by f_h(x) using (7) and the unsigned mean (3). Replace
E[sigma 1_(S<=theta/2)] by m_lo using (4). All exponentially small tails
remain O(B^(-100)), even after the polynomial density bounds. We obtain

    |expectation| << |J|/phi(d) *
       [a^(2alpha)*theta^(-1-alpha)
        + h^(1+2alpha)*theta^(-2-alpha)] + B^(-100).          (10)

The first term uses the signed mass (2); the second takes absolute values
only after subtracting the common density. At alpha=1/4, the ratio of the
second bracketed term to the first is

    h^(3/2)/(a^(1/2)*theta)
       = B^(-3/20)/sqrt(1000 log B) -> 0.

Thus (10) proves (1), with room in the additive error. In particular
|J|<=Delta gives the stated shrinking-cell estimate, including arbitrary
translations and truncations that leave J inside [theta,3].

## Scope, checks and next step

This is a written asymptotic proof using classical prime-distribution inputs.
There is no numerical estimate for the sufficiently-large-B threshold,
formal compilation, raw-integer correlation experiment or independent lab
assessment. The output is confined to the independent product model.

The proof retains several failure controls: the empty-product atom is not
uniform in residues; endpoint errors use unsigned density; the small primes
are not globally smoothed; signed low mass is used before absolute values;
and residue errors are summed over the entire coupling partition. Removing
any of these safeguards would leave a different, unjustified argument.

Requested lab check: verify (5)-(10), especially the positivity identity,
uniform partial-summation/coupling ledger and the low-shift error. After that,
audit the source's channel implication and its actual arithmetic amplification,
retaining all observations, normalizations and orders of limits. An estimate
for this random model alone supplies no bound for Qsmooth, Qmu, LIT or the
eight coupled affine signs in our fixed-prime CRT family.

Brooklyn Rose Ludlow originated the broader research direction. Pouly supplied
the precise model target; classical Mertens and Siegel–Walfisz estimates are
adopted inputs. In source session codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a,
/root developed the low/high split, residue extension and written assembly;
/root/recent_methods derived the positive delay-equation bound and checked
the convolution; /root/binary_transfer_audit supplied the explicit partition
coupling and endpoint ledger. These are preparation contributors, not
independent lab reviewers. No source proof archive or implementation was copied.

Actual-artifact preparation QA: recent_methods and binary_transfer_audit each
read this completed proof and the README summary and returned PASS on the
displayed bounds, coupling costs and scope. This is not formal verification.
