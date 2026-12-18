# Scalar recurrence search: enclosure check and a skipping obstruction

The first implemented test of the [lag certificate](../RECURRENCE-LAG-CERTIFICATE.md)
preserves all checked scores, but saves evaluations only on the smooth ramp at
the looser tolerance. It skips **63 of 128 lags** there; it skips **none** on
the periodic pulse, nearly constant periodic signal, or at the tighter
tolerance. The binary-signal failure has a structural explanation below,
independent of these particular numerical parameters.

This is external preparation for Brooklyn's label-free multiscale recurrence
question. It tests the newly specified finite scalar operator, not the
unrecovered historical implementation, recorded audio, musical perception,
or the earlier MIDI timing experiments. No new Fourier algorithm is used.

## Frozen check

Before running, we fixed n=255, H=64, kappa=1 and integer lags 64..191.
At each lag, the window has 65 samples and weights proportional to
exp(-j/lag). Both methods satisfy absolute score error epsilon, tested at
1/10 and 1/100. The exact rational input z[i], for 0<=i<=255, is:

| Case | Input |
| --- | --- |
| ramp | i |
| pulse13 | 1 if i mod13=0, otherwise 0 |
| nearconstant7 | 1000000+(i mod7)/10^12 |
| constant | 1 |
| flatpast | 0 if i<191, otherwise (-1)^i |

The adaptive method recursively tests an integer midpoint and the published
cell certificate. It includes the anchor enclosure's radius in the error
budget. Failed cells subdivide; singletons retain the directly computed
score. A zero-variance window is exactly undefined. The exhaustive baseline
uses the same score implementation and arithmetic precision at every lag.

This is a uniform field approximation, not an implementation of the separate
maximum-only pruning rule. All exact ramp ties and periodic unit returns are
explicitly checked. The all-constant case is deliberately evaluated through
the same per-anchor path; neither method has the obvious whole-field shortcut.

Run with Python's standard library, without optimized mode:

    python run.py

The ten JSON lines in [results.jsonl](results.jsonl) are the saved successful
run. No input or tolerance was selected after seeing the results. The local
protocol was saved before the first run; this document restates it with the
implementation correction disclosed below.

## Arithmetic and verification boundary

[run.py](run.py) uses rational interval endpoints rounded outward to a
120-fractional-bit dyadic grid after arithmetic. Floating point is used only
for wall-clock reporting, never for certificate decisions. Exact rational
sample values are shifted by a window reference before forming moments.

For q>=0, the exponential routine sums the positive exp(q) Taylor series.
After term k, if r=q/(k+2)<1, the remaining tail is bounded by the next
term divided by 1-r. Once this bound is at most 2^-140, reciprocal endpoints
enclose exp(-q). Integer square roots give exact outward dyadic square-root
bounds. Repeated interval multiplication builds the exponential weight
sequence; normalization, moments, covariance and divisions remain enclosed.
A nonpositive lower variance or denominator bound reports unresolved
precision rather than imposing a variance floor.

The first local implementation formed sqrt(Vx*Vy) directly. Its fixed
absolute grid could not resolve the variance product near 10^-48 in the
nearconstant case, even though the individual variances were resolved.
It stopped at the positive-denominator check after four case/tolerance
checks passed. The corrected implementation computes sqrt(Vx)*sqrt(Vy),
which avoids that intermediate under-resolution without changing the
precision, data, tolerance, operator or mathematical certificate.
The full frozen set was rerun after this implementation correction.

The executable checks:

- elementary interval products, division, square-root brackets and exponential bounds;
- complete lag coverage and identical undefined sets;
- radius at most epsilon for every reported defined score;
- containment of every exhaustive score interval in the corresponding adaptive interval;
- inclusion of exactly 1 at all ramp lags and every applicable exact periodic return.

All ten checks pass. The exhaustive comparison shares the score routine;
it is not an independent arithmetic implementation or formal verification.
It checks the adaptive traversal/enclosures, while analytic controls and
the rational arithmetic construction supply additional, narrower checks.
Both methods over-resolve evaluated anchors at 120 bits; this is not a
comparison against the fastest possible epsilon-accurate exhaustive method.

## Results

| Input | Epsilon | Adaptive anchors / 128 | Skipped | Undefined lags |
| --- | ---: | ---: | ---: | ---: |
| ramp | 0.1 | 65 | 63 | 0 |
| ramp | 0.01 | 128 | 0 | 0 |
| pulse13 | both | 128 | 0 | 0 |
| nearconstant7 | both | 128 | 0 | 0 |
| constant | both | 128 | 0 | 128 |
| flatpast | both | 128 | 0 | 127 |

The saved single-run ramp timings at epsilon 0.1 were 0.732 s adaptive and
1.405 s exhaustive. Adaptive multiplication count was 42635 versus 83712.
At epsilon 0.01 the ramp needed 128 anchors, with 64 additional exponential
evaluations for attempted cell certificates. The other nonconstant periodic
cases also needed 128 anchors and 64 additional exponentials.

Timings include the adaptive global adjacent-difference scan, score
calculations, failed certificates and result construction. Input generation
and the subsequent exhaustive-containment assertions are excluded from both
method timings. Operation counters count selected interval operations, not
all rational/integer work. Runs are single measurements in fixed order,
not a statistical benchmark, production comparison or general speedup claim.

## Why this bound cannot skip binary integer-lag cells

Let the entire scalar input lie in an interval of width D and use a global
adjacent-difference bound L. Every weighted delayed standard deviation
satisfies sigma_s<=D/2, regardless of positive normalized weights.

Indeed, for endpoints m,M, the pointwise inequality
(y-m)(M-y)>=0 implies Var(y)<=(M-mu)(mu-m)<=D^2/4.
For a non-singleton integer cell and an integer anchor, h>=1. Therefore
the certificate's lower bound obeys

    c = exp(-d0/2)*sigma_s - L*h
      <= D/2 - L.

If L>=D/2, it cannot be strictly positive. Such a cell cannot be skipped
by this certificate, for any H, kappa or epsilon. This is a limitation of
this specific global Lipschitz/variance certificate, not an impossibility
for adaptive recurrence computation.

For a nonconstant binary input with values 0 and 1, an adjacent transition
gives D=L=1, so the obstruction applies. For the frozen nearconstant
sawtooth, D=L=6/10^12, so amplitude rescaling or removing the large offset
cannot rescue this skipping rule. The ramp has D=255 and L=1 and is not
excluded by this bound. Its actual acceptance still depends on H and lag.

## Decision and next useful question

The certificate is usable as a correctness fallback, but this test and the
binary obstruction reject treating it as a general acceleration mechanism
for spiky recurrence features. Changing epsilon or kappa cannot repair the
binary-cell obstruction. The original recurrence-representation question
remains open.

A substantive next route is batching the actual weighted moments across
lags, with a proved approximation error that survives centered normalization
and small variance. Lag-dependent exponential weights are not one fixed
convolution; a proposed expansion must pay its rank, precision and moment
errors. Recent exact Fourier circuit bounds supply none of those premises
automatically. No batching reduction, improved algorithm or speedup has
yet been established here. The subsequent [batching construction](../RECURRENCE-BATCHING.md)
supplies a positive-weight approximation and exact convolution layout with
a correlation-error bound. Its numerical realization and practical cost
remain untested; it does not change the negative skipping result above.

Brooklyn Rose Ludlow supplied the original research direction. The finite
operator/certificate, this scalar implementation, experiment and obstruction
were prepared by codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:/root.
No historical source code was adopted. The earlier MIDI contributors retain
their separate credits. This is author-checked external work, with no
independent lab assessment or novelty claim.

Requested review: reconstruct the interval bounds and cell coverage,
check the scalar variance obstruction, and assess whether a genuinely
different batching construction warrants a next step.
