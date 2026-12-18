# Batching the lag-dependent recurrence moments

The [previous interval-skipping rule](recurrence-search/README.md) cannot skip
non-singleton integer cells for binary inputs. This note supplies a different
construction: approximate the positive lag-dependent weights by a finite sum
of separable terms, compute their moments by ordinary convolutions, and bound
the resulting **centered, normalized correlation** error.

The approximation bound does not assume smooth samples, wide peaks or a
positive variance floor. It preserves which scores are mathematically
undefined. Finite-precision evaluation still needs a separate rounding and
denominator certificate. This is an author-checked written construction,
not an implemented fast algorithm, independently reviewed proof or measured
speedup.

## Operator and claim

Use the scalar version of [the finite operator](RECURRENCE-LAG-CERTIFICATE.md):
samples z[0],...,z[n], integer H>=1, kappa>0, and integer lags
1<=a<=tau<=b<=n-H. At this one fixed current time n, let

    x_j = z[n-j],             y_j(tau) = z[n-j-tau],
    lambda(tau) = 1/(kappa*tau),
    p_j(tau) = exp(-lambda(tau)*j),              j=0,...,H.

R(tau) is the weighted centered scalar correlation after normalizing p.
If either sample window is constant, R is undefined.

For the lag band [a,b], put

    lambda0 = 1/(kappa*a),
    u(tau) = H*(lambda0-lambda(tau)),
    U = (H/kappa)*(1/a-1/b).

Choose integer K>=0 and define

    g_k(j) = exp(-lambda0*j)*(j/H)^k,            k=0,...,K,
    c_k(tau) = u(tau)^k/k!,
    q_j(tau) = sum_(k=0)^K c_k(tau)*g_k(j).

The zeroth power is 1, including at j=0. These are strictly positive
approximate weights. Let Rhat be the correlation computed with normalized q.
If rho=U^(K+1)/(K+1)!<1, then, at every defined lag in the band,

    |R(tau)-Rhat(tau)| <= -log(1-rho)
                       <= rho/(1-rho).                         (1)

Both correlations are undefined at exactly the same lags. Three ordinary
convolutions per k, plus the explicitly counted moment preparation and
combination below, compute all approximate moments in the band.

For U<=1, K=4 gives rho<=1/120 and correlation error at most 1/119<0.01.
This covers arbitrary scalar samples, including binary spikes and arbitrarily
small nonzero variances, in exact arithmetic. It does not claim that 120-bit
or any other fixed-precision arithmetic suffices for every such input.

## Positive Taylor approximation gives relative weight control

For v=u(tau)*j/H, we have 0<=v<=U and

    p_j(tau) = exp(-lambda0*j)*exp(v).

Taylor's integral remainder, or the derivative bound exp(t)<=exp(v) on
0<=t<=v, gives

    0 <= exp(v)-sum_(k=0)^K v^k/k!
       <= exp(v)*v^(K+1)/(K+1)!.

Consequently,

    1-rho <= q_j(tau)/p_j(tau) <= 1.                           (2)

The relative bound matters: independently bounding additive errors in the
raw moments would introduce an unnecessary inverse-variance factor into
this analytic approximation step. The Taylor approximation and all moment
calculations must use the **same** q weights.

## Correlation is stable under multiplicative weight changes

Here is the needed general lemma, with the arrays x,y held fixed.

For any strictly positive unnormalized weights p_j,q_j, set

    ell_j = log(q_j/p_j),
    Delta = max_j ell_j - min_j ell_j.

If x and y are nonconstant, their centered correlations obey

    |R_q-R_p| <= Delta.                                       (3)

To prove this, interpolate with normalized weights
w_j(t) proportional to p_j*exp(t*ell_j), for 0<=t<=1.
Positive weights keep both variances positive. Write

    u_j = (x_j-E_w x)/sqrt(Var_w x),
    v_j = (y_j-E_w y)/sqrt(Var_w y).

Differentiating the centered correlation at fixed arrays gives

    dR/dt = E_w[(ell_j-E_w ell) *
                 (u_j*v_j - R*(u_j^2+v_j^2)/2)].

The second factor has weighted mean zero. Replace ell_j-E_w ell by
ell_j-(max ell+min ell)/2 without changing the expectation. This first
factor is bounded by Delta/2, while Cauchy--Schwarz gives

    E_w |u*v-R*(u^2+v^2)/2| <= 1+|R| <= 2.

Hence |dR/dt|<=Delta. Integration proves (3). No sample amplitude or
quantitative lower variance bound was used. If either array is constant,
both endpoint correlations are undefined, since every weight is positive.

Applying (3) to (2) gives Delta<=-log(1-rho), proving (1).
The final inequality in (1) follows by integrating 1/(1-t) on [0,rho].

This differs from moving the delayed window across a skipped lag cell:
at each lag, the exact and approximate calculations use identical samples.
Only their weights change. The previous binary skipping obstruction does
not apply to this construction.

## Exact convolution layout

Let W=b-a+1 and define the cropped past array

    r[t] = z[n-a-t],                   t=0,...,W+H-1.

For each k prepare three lag-independent numbers,

    P0_k  = sum_(j=0)^H g_k(j),
    Px_k  = sum_(j=0)^H g_k(j)*x_j,
    Pxx_k = sum_(j=0)^H g_k(j)*x_j^2,

and reversed kernels

    G_k[l] = g_k(H-l),
    F_k[l] = g_k(H-l)*x_(H-l),         l=0,...,H.

Compute three **ordinary, zero-padded linear convolutions**:

    A_k = G_k * r,
    B_k = G_k * (r^2),
    C_k = F_k * r,

where r^2 means pointwise square. At lag tau=a+t, read coefficient t+H.
The reversal is explicit:

    A_k[t+H] = sum_(j=0)^H g_k(j)*r[t+j].

The analogous identities for B_k and C_k give the delayed second moment
and cross moment. Combine these outputs with c_k(tau):

    Z  = sum_k c_k*P0_k,       X  = sum_k c_k*Px_k,
    XX = sum_k c_k*Pxx_k,      Y  = sum_k c_k*A_k[t+H],
    YY = sum_k c_k*B_k[t+H],   XY = sum_k c_k*C_k[t+H].

These are exactly the six unnormalized q moments. Where defined,

    Rhat = (Z*XY-X*Y) /
           sqrt((Z*XX-X^2)*(Z*YY-Y^2)).                        (4)

Every data index is already observed; no future padding is interpreted as
data. Zero padding is only an algebraic device for the finite convolution.
For a nonconstant x window, delayed constant windows can be identified by
prefix counts of adjacent unequal samples in r, using O(W+H) data comparisons.
This is an exact input-equality check, not a numerical variance threshold.

## Costs and the recent Fourier source

Let M(N) be the arithmetic cost of an exact ordinary convolution of two
arrays padded to length N. Here N=W+H suffices for both operands. The
polynomial part costs

    O((K+1)*(M(W+H)+W+H)).                                    (5)

This includes three convolution calls per k, construction of all kernels,
the three P moments, pointwise input squares, coefficients c_k and combining
the six outputs. One exp(-lambda0) and O(H) repeated multiplications create
the base exponential kernel. The powers (j/H)^k and coefficients u^k/k!
can be generated recursively in O((K+1)*(H+W)) arithmetic operations.
With reciprocal factorials prepared once, there are additionally O(K+W)
scalar divisions and O(W) square roots for the rates and normalization,
plus O(H+W) exact input-equality comparisons. Those operations
are not silently counted as division-free convolution gates.

The source can now be matched to an actual computation. OpenAI's November 24
[formalization scope](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/379.md)
states an O_eta(N*(1+log N)^(1/2+eta)) upper bound, eta>0, for formal
polynomial multiplication by integer-coefficient circuits specializing to
every field. The actual
[integralConvolutionBound declaration](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/LinearAlgebra/FiniteFourier/IntegralConvolutionTheorem.lean)
was inspected. Its proof depends on imported circuit estimates; no full
transitive proof audit or local Lean compilation was performed here.

**Conditional on that source result**, each of our three polynomial
products per k is a valid specialization over the reals, after preparing
the coefficient arrays. Thus (5)'s polynomial gate count becomes

    O_eta((K+1)*(W+H)*(1+log(W+H))^(1/2+eta)).                  (6)

The arrays may contain exponential values: they are prepared real inputs
to the polynomial circuit, not integer-only observations. Preparation and
the nonlinear readout retain the separate costs stated above.
This is a conditional circuit-count consequence, not a runnable implementation
of the new convolution circuits, a bit-complexity bound, or a latency claim.
It uses only an upper bound; no independent-product lower bound is inferred
for these shared-data convolutions.

The reduction (1)--(5) is independent of that recent theorem. It can use any
valid convolution implementation, including direct convolution. A faster
convolution engine changes M; it does not replace the approximation proof,
input preparation or numerical error analysis.

## Larger lag ranges and numerical obligations

If U is too large for a small K, take J=max(1,ceil(U)) equal bins in the
interval of reciprocal rates, each of width at most 1/H. If U=0, use one
degenerate bin. Assign boundary lags once and discard empty bins, leaving
at most J contiguous integer lag sets. Within each nonempty bin choose
lambda0 at its smallest lag.
Then its own U is at most 1. Sum (5) over the bins. In particular, repeating
the horizon-H setup is paid per bin; small lags need not admit a cheap
global batch. No claim is made that K or the bin count is always small.

In exact arithmetic, positive multiplicative approximation controls the
normalization without a variance floor. Rounding errors in the convolutions
are a different issue: they need not be coherent perturbations of q.
An implementation must enclose the six moments, certify positive
denominators, and add its readout uncertainty to (1). Cancellation or tiny
variance may require more precision or an unresolved result. Fixed floating
precision, or the earlier prototype's 120-bit grid, is not a universal answer.

All results are at one current time n. The cross kernels depend on x_j;
they change when n advances. No free streaming update, infinite-history
equivalence, perceptual hierarchy or timing denoising benefit follows.

## Status and next test

The construction, correlation perturbation proof and convolution indices
are author-checked written mathematics. A supplementary exact rational check
compared direct and convolution-assembled moments at 840 lag configurations:
H=1,...,6, W=1,...,7, K=0,...,4, every t=0,...,W-1, using
x[j]=((j*j+3*j) mod 11-5)/7, r[i]=((i*i+5*i) mod 13-6)/3,
g_k(j)=(2/3)^j*(j/H)^k and c_k=(t/W)^k/k!.
All 5040 moment equalities passed. The rational base tests the algebraic
layout, not the exponential approximation, source theorem or all real inputs.
The recent circuit-count substitution
is explicitly conditional on the pinned source. There is no fast numerical
implementation in this derivation itself, and no novelty claim. The later
[integer-convolution implementation](recurrence-convolution/README.md)
certifies ten fixed numerical cases but is slower than its direct comparator
on every case with defined scores. It does not implement the source circuits.

The first numerically enclosed realization and equal-tolerance comparison
are now complete in that follow-up, including preparation, precision and
normalization costs. A further speed claim needs a different costed backend
or workload premise; repeating this comparison or retuning the completed
lag-skipping experiment is not another deciding step.

Brooklyn Rose Ludlow supplied the original label-free multiscale recurrence
direction. Preparation and derivation:
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:/root.
The Taylor and correlation tools are standard; OpenAI retains attribution
for the conditional convolution-circuit input. Prior harmonic-memory and
MIDI work have separate claims and credits.

Requested lab review: reconstruct the positive relative remainder, the
weight-interpolation derivative, all six moment identities and reversal
indices, bin counting and costs; assess the exact scope of the conditional
source substitution before any implementation or practical speed claim.
