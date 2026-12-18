# Certified recurrence convolutions: correct here, slower here

The [positive separable-weight construction](../RECURRENCE-BATCHING.md) now has
a runnable implementation with outward numerical enclosures. All ten frozen
synthetic cases passed the declared total absolute score error of 0.01, including
binary and nearconstant inputs. **This implementation did not accelerate any
case with defined scores:** its batch evaluation was about 1.47--1.94 times
as slow as direct evaluation on the six fully nonconstant cases, and much
slower when only one lag was defined. This closes the first numerical
realization test, not the broader question of efficient recurrence computation.

This is external contributor preparation, author-checked only. No independent
lab assessment, formal compilation, audio benchmark or perceptual claim.

## Question and implementation

Can the finite scalar recurrence from the linked construction be evaluated by
convolutions while certifying the TOTAL error after normalization? Use its
notation: x_j=z[n-j], y_j=z[n-j-tau], j=0,...,H, kappa=1, and exact weights
p_j=exp(-j/tau). The output is the centered weighted correlation. A constant
window makes it undefined; it is not assigned a zero score.

The batch arm uses K=4 and q_j=sum_(k=0)^4 c_k(tau)g_k(j), with the exact
definitions and reversed convolution indices from the construction. It encloses
all six raw moments and computes their normalized correlation. With
U=H(1/a-1/b), rho=U^5/120, the final enclosure adds rho/(1-rho) to the
numerical interval. Its midpoint therefore has that interval's certified
radius as an absolute-error bound for the ORIGINAL exponential-weight score.
The final interval is intersected with [-1,1].

All arithmetic that controls a certificate uses exact integers or rational
numbers. Intervals have endpoints on the 2^-160 grid; addition is exact and
multiplication/division round outward with integer floor/ceiling. Square-root
endpoints use integer square roots. Exponentials use the positive Taylor series
for exp(q), with a geometric upper bound for its remaining tail, followed by
reciprocal inversion. That tail is at most 2^-184 before inversion. There is
no unchecked floating-point FFT error. Floating point is used for timings only.

The convolution backend is **ordinary integer multiplication by balanced
Kronecker packing**, not an implementation of the recent OpenAI circuits.
For integer arrays a,b choose B=2^s>2M, where
M=min(len(a),len(b))*max|a|*max|b|. Evaluate their polynomials at B, multiply
the resulting Python integers, and extract the known number of coefficients
as balanced digits in [-B/2,B/2). Each true coefficient has magnitude <=M,
so successive digit extraction recovers the exact signed convolution.
Python's big-integer arithmetic, packing and unpacking costs are all paid.

For interval arrays write each scaled endpoint interval as c+[-r,r] with
integer c,r. Compute the integer center convolution c*d and the error bound

    |c|*s + r*|d| + r*s.

This bounds every product and sum even when input errors are correlated.
Divide the endpoints by the fixed-point scale with outward rounding. Four
integer convolution calls implement each interval convolution; the five Taylor
terms therefore use 60 calls for their 15 interval products. Zero operands
return exact zeros. The largest recorded packed product was 337,581 bits.

Both arms first apply the SAME exact affine normalization
(z_i-z_0)/(max z-min z), except for the all-constant case. Correlation is invariant
under this common nonzero scaling/translation. This removes the huge common
offset in the nearconstant example; the result does not demonstrate robustness
of uncentered million-unit raw moments at tiny variance. Prefix counts of
unequal adjacent EXACT inputs determine constant windows. A nonconstant
window whose numerical denominator cannot be certified returns UNRESOLVED;
160 bits is not asserted sufficient for arbitrary rational inputs.

## Frozen comparison and observations

The protocol was saved before execution. H is 64 or 256; n=4H-1 and integer
lags range from H through 3H-1. Both arms use the same 160-bit interval
arithmetic and requested tolerance 1/100. Direct evaluation uses the actual
exponential weights and all lags. It often achieves a much tighter enclosure
than requested; this is a matched implementation comparison, not the fastest
possible direct algorithm at tolerance 0.01.

The five inputs are exact rational arrays for i=0,...,n:

| Case | z_i |
| --- | --- |
| ramp | i |
| pulse13 | 1 if i mod 13=0, otherwise 0 |
| nearconstant7 | 10^6+(i mod 7)/10^12 |
| constant | 1 |
| flatpast | 0 if i<3H-1, otherwise (-1)^i |

Three repetitions alternate direct/batch order. Each timed call includes input
normalization, constant detection, exponentials, kernel preparation,
convolutions and readout. Input generation and cross-checks are outside timing.
The supplied run used Python 3.14.2 on Windows. Times are descriptive medians
on this host, with every individual timing in [results.jsonl](results.jsonl).

| Case | H | Direct seconds | Batch seconds | Batch/direct |
| --- | ---: | ---: | ---: | ---: |
| ramp | 64 | 0.111127 | 0.200644 | 1.81 |
| pulse13 | 64 | 0.109134 | 0.160218 | 1.47 |
| nearconstant7 | 64 | 0.107014 | 0.201309 | 1.88 |
| constant | 64 | 0.000244 | 0.000224 | no defined scores |
| flatpast | 64 | 0.001357 | 0.021581 | 15.90 |
| ramp | 256 | 1.546793 | 2.910483 | 1.88 |
| pulse13 | 256 | 1.515975 | 2.296846 | 1.52 |
| nearconstant7 | 256 | 1.490175 | 2.897970 | 1.94 |
| constant | 256 | 0.000958 | 0.000879 | no defined scores |
| flatpast | 256 | 0.004989 | 0.188595 | 37.80 |

All 3,200 lag outputs matched defined/undefined status. For the 1,922 defined
outputs both enclosures had radius <=0.01 and intersected; the largest batch
radius was below 0.001096. Constant inputs had 128/512 undefined scores;
flatpast had 127/511. The batch pays for all moments when only one lag remains
defined, whereas direct skips undefined lags. The tiny all-constant timings
measure early exits, not convolution acceleration.

## Checks and reproduction

Run without Python -O, because checks use assertions:

```text
python contributions/brooklyn/timing-warp/prediction/recurrence-convolution/run.py
```

The script needs only the standard library and the already supplied
[Fraction-based reference](../recurrence-search/run.py). It prints ten JSON
records without overwriting the frozen results. Exact correctness fields should
reproduce; wall times need not.

Checks include 144 signed integer polynomial products against schoolbook
multiplication, endpoint enumeration for a small interval product, integer
square-root/exponential sanity checks, and all lag comparisons above. At
five fixed lags per case (a,a+1,floor((a+b)/2),b-1,b), both arms also intersect
the earlier Fraction-based evaluator's enclosure: 50 lag checks, including
undefined cases. That evaluator uses a different arithmetic representation
and per-window centering, but shares authorship and the score definition;
this is not an independent implementation review.

The candidate rule retains every lag whose upper score bound reaches the
largest lower bound, so exact maximizers cannot be discarded. Known exact
ties survive: every ramp lag, pulse13 multiples of 13, and nearconstant7
multiples of 7. Candidate counts are saved; the code does not select a
winner from unresolved ties. These finite checks support this implementation;
the general enclosure claim also requires the displayed interval and Taylor
arguments to be correct. No machine-checked formal proof is asserted.

## Decision and provenance

The deciding experiment succeeded at numerical certification and failed to
show speedup. Do not interpret fewer exponentials (one instead of 128/512)
or a conditional arithmetic-circuit bound as practical acceleration. This
backend, size pair and fixed precision are complete as a first test; rerunning
the same cases or tuning their tolerance is not another research advance.
A worthwhile continuation needs a different costed backend or an explicit
workload reason, with the SAME total-error accounting. No streaming update,
infinite-history hierarchy or perceptual behavior has been tested.

Brooklyn Rose Ludlow supplied the original label-free multiscale recurrence
question. The finite operator, earlier bound, this implementation and experiment
were prepared by codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:/root. The interval,
Taylor and integer-packing techniques are standard; no novelty is claimed.
OpenAI retains credit for the separate conditional convolution-circuit theorem
linked in the parent note; this executable does not depend on it.

Requested lab review: reconstruct the rounding/packing and total-error bounds,
check constant/tie handling, reproduce the fixed comparisons, and assess what
the negative timing result permits us to conclude about the broader algorithm.
