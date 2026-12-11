# Gaussian compatibility: preserve refinements and certify the whole phase domain

Brooklyn Rose Ludlow's question is to retain every sufficiently explanatory
rhythmic refitting. The original proposal mentions Gaussian timing clouds and
multiscale accents but does not specify a normalized likelihood. The exact
hard-tolerance atlas in the [README](README.md) solves one specialization.
This note distinguishes two Gaussian models and supplies a certified
set-valued computation for one explicit affinity model.

The model is proposed here, not recovered as the user's unique intended
formula. It does not infer saliences from audio or establish a perceptual law.

## 1. Which direction does the compatibility score measure?

For grid period tau=M/S, let d_tau(t-phi) be distance from event t to the
nearest grid point. Fix supplied nonnegative weights summing to one and
positive widths sigma_i, independently of S. Define the dimensionless affinity

    N_S(phi) = sum_i w_i exp(-d_tau(t_i-phi)^2/(2 sigma_i^2)).      (1)

It lies in (0,1]. Each observed event receives its best grid explanation.
Adding grid points cannot increase any event's nearest distance, so

    N_(kS)(phi) >= N_S(phi).                                    (2)

Thus accepted coarse phases remain accepted under integer refinement at the
same physical phase, reduced modulo the finer period. Both interpretations
are retained. Duplicate times with different widths and weighted repetitions
encode a fixed finite mixture of timing scales. This is not a learned hierarchy
of accents, nor a probability of lying inside a specified timing tolerance.

A different plausible construction starts with a periodic Gaussian density:

    g_M(x) = (sqrt(2pi)*sigma)^(-1)
             sum_(j in Z) exp(-(x+jM)^2/(2sigma^2)),
    O(x) = sum_i w_i g_M(x-t_i),
    C_S(phi) = (1/S) sum_(j=0)^(S-1) O(phi+jM/S).                (3)

C has units inverse time. To compare bounded scores, fix the SAME normalizer
for every S and use H_S=C_S/g_M(0). Positive Gaussian Fourier coefficients
give g_M(x)<=g_M(0), hence 0<=H_S<=1. Direct regrouping gives

    C_(kS)(phi) = (1/k) sum_(j=0)^(k-1) C_S(phi+jM/(kS)).        (4)

Its maximum cannot increase under refinement. Its accepted sets need not
contain the coarse accepted sets. Averaging over predicted grid sites charges
unused sites; explaining each observed event in (1) does not. Neither formula
is selected merely by saying "Gaussian cloud."

### An analytic example that separates the complete phase sets

Take M=1, one event at zero of weight one, sigma=1/10, S=1 or 2, and
threshold 9/10. These definitions and the common normalization are fixed.

For (1), both N_1(0) and N_2(0) equal one. The full accepted set in either
phase circle is

    d_(1/S)(phi) <= (1/10)*sqrt(2 log(10/9)).                     (5)

For H, H_1(0)=1. Positive Fourier coefficients show that H_2 attains its
maximum at zero, where

    max H_2 = (g_1(0)+g_1(1/2))/(2g_1(0)) < 1001/2000.          (6)

Indeed, after cancelling the common Gaussian prefactor, the denominator
g_1(0) is at least one, while

    g_1(1/2) / (1/(sqrt(2pi)*sigma))
      = 2 sum_(j>=0) exp(-(25/2)(2j+1)^2)
      <= 2 exp(-25/2)/(1-exp(-100)) < 1/1000.

The first five Taylor terms show exp(5/2)>10; consequently exp(25/2)>100000,
and exp(-100)<1/2 suffices for the final bound. Every S=2 phase is therefore
rejected by H at threshold 9/10, despite perfect observed-event alignment at
zero. This is a whole-domain argument, not a phase mesh or numerical sweep.

The elementary Fourier identity
C_S(phi)=sum_l O_hat(lS) exp(2pi i*lS*phi/M) does not resolve this model
difference. It is not a new fast-transform result or an implementation speedup.

A literal uncertainty alternative is the probability that a Gaussian-uncertain
event lies in the UNION of epsilon-neighborhoods of grid points. That is bounded
and refinement-monotone, but requires a separate epsilon and counts overlaps
once. It differs from affinity (1). With positive sigma and epsilon=0 its
probability is zero; as sigma tends to zero, an event exactly on a nondegenerate
window boundary contributes one-half rather than the closed hard indicator's
one. This probability model is not implemented by the affinity code.

## 2. A complete certified enclosure for the proposed affinity

The new computation covers the ENTIRE phase interval [0,tau] with closed cells.
Each cell records rational endpoints, a certified lower/upper score bound and
one of three labels:

- accepted: the lower bound is at least theta;
- rejected: the upper bound is strictly below theta;
- unresolved: neither statement has been certified at the chosen limits.

Let A={phi:N_S(phi)>=theta}. The returned unions satisfy

    union(accepted cells) subset A
       subset union(accepted and unresolved cells).             (7)

An empty accepted union is not a no-solution certificate. An empty outer union
is. Equality solutions, including isolated maxima, are never discarded merely
because a numerical evaluation did not reach the threshold.

The cells' interiors partition the domain; neighboring closed cells share
endpoints. Zero and tau denote one phase. Accepted and rejected cells cannot
disagree at a shared endpoint, although unresolved cells can share points whose
status is known from another cell. The enclosure need not be equally tight at
the two seam representatives; it remains sound at both.

Inputs are exact integers or Fractions, with positive period and widths,
nonnegative normalized weights and a rational threshold. Booleans and binary
floating-point inputs are rejected. The depth and exponential-precision
parameters bound computation and leave uncertainty visible. All admissible
subdivisions are retained by the atlas; no penalty or preferred phase is added.

### Exact geometry and numerical error

On a closed cell I=[a,b], the minimum circular distance to an event is zero if
I contains a congruent event center, and otherwise is the smaller endpoint
distance. The maximum is tau/2 if I contains an antipode, and otherwise is the
larger endpoint distance. Center and antipode containment use exact rational
modulo and interval comparisons; endpoint distances handle the identified seam.
These exhaust the extrema because circular distance
is piecewise affine between its centers and antipodes.

If d_min,d_max are those extrema, monotonicity yields for every phi in I

    exp(-d_max²/(2sigma_i²))
      <= exp(-d_tau(t_i-phi)²/(2sigma_i²))
      <= exp(-d_min²/(2sigma_i²)).                              (8)

Certified rational exponential enclosures at the two arguments, followed by
nonnegative weighted summation, give the cell's bounds. Termwise extrema need
not occur at the same phase; their sum is a safe enclosure, not an asserted
exact extremum of the mixture. Exponentials are never silently rounded to zero.

For requested p-bit exponential error, x>=p has enclosure [0,2^-p], since
exp(1)>2. Otherwise halve x h times to reach x/2^h<=1/2. Odd and even
alternating Taylor partial sums bracket exp(-x/2^h); stop when their width
is at most 2^(-p-h), then square both endpoints h times. Each squaring on
[0,1] increases width by at most two, so the final width is at most 2^-p.
The computation is exact rational arithmetic; x=0 returns [1,1].

Bisect only unresolved cells and stop at the specified maximum depth. The
result is finite, including when every cell is unresolved. With depth d there
are at most 2^d leaves. Rational arithmetic and exponential evaluation have
additional costs; no linear-time or bit-complexity bound is asserted.

A safe rational Lipschitz constant for (1) is L=sum_i w_i/sigma_i. If each
endpoint exponential enclosure has width at most epsilon_num, a cell obeys

    upper-lower <= L*(b-a)+2epsilon_num.                         (9)

Thus reducing both cell size and exponential error resolves neighborhoods
strictly above or below threshold. Fixed numerical precision alone need not
resolve arbitrarily small gaps. Threshold-equality cells may remain unresolved
indefinitely; exact finite root enumeration is not claimed. This is standard
interval certification applied to the stated model.

## 3. Implementation and evidence

The callable implementation, examples and executed checks are described in the
updated [README](README.md). The previous hard-tolerance solver remains a
separate exact-set API. Its tests do not certify the Gaussian implementation.

The analytic guarantees above concern the supplied affinity model. They do not
establish auditory equivalence, preferred meters, accent extraction, variable
meter durations, a perceptual subdivision limit, or a recent Fourier speedup.
The same weights and widths must be used across subdivisions for (2).

Brooklyn Rose Ludlow supplied the all-compatible-refittings agenda. In external
preparation session codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, root selected the
certified affinity continuation and integrated the contribution;
codec_design_review derived the model comparison and analytic example;
continuation derived the enclosure proof and independent controls;
derivative_audit implemented the certified arithmetic and phase subdivision.
The interval/Taylor/Fourier methods are established mathematics, not a novelty
claim. Preparation checks are separate from independent lab assessment.
