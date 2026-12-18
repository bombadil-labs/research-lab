# When does rational rhythm resolution have a fourth-root law?

The recovered periodicity-grammar draft proposes that repeated timing evidence
certifies rational relations to depth `q_max proportional to N^(1/4)/sqrt(sigma)`.
The meaningful question is which competing relations the observations can
distinguish. Here is a precise conditional version and a sequential reporting
rule that retains the unresolved alternatives.

This is a self-contained application of elementary rational separation and
Gaussian testing, not a new statistical theorem, a recent AI theorem transfer,
an empirical result, or independent lab assessment. It does not infer the clock
or event correspondence missing from the earlier timing experiments.

## Observation and decision contract

Fix a known period `P>0`, known cycle/event correspondence, and an unwrapped
phase coordinate. Observe `Y_i=theta+epsilon_i`, where the errors are independent
`Normal(0,s^2)` and `s>0` is known. If timing jitter is measured in seconds with
standard deviation `sigma`, then `s=sigma/P` is dimensionless. Dividing by an
estimated period is not covered by this model.

Fix **before interpreting a certificate** an integer `Q>=2`, and assume the
true phase belongs to

    F_Q = {a/b in [0,1]: gcd(a,b)=1, 1<=b<=Q}.

The decision is exact identification of that fraction, with worst-case error
probability at most `alpha`, where `0<alpha<1/2`. Endpoints zero and one are
distinct in this unwrapped model. Phase modulo one needs its circular metric
and identified endpoint, not this unchanged statement.

For the fixed-N classification bounds, the rule outputs one fraction after
exactly N observations; any abstention counts as a failure to identify it.
The confidence-set procedure below may instead withhold a decision.

The denominator bound is a model assumption, not a fact established by the
noise level. A certificate below is conditional on that assumption and on the
observation law. The physiological or musical meaning of a fraction is not
part of the statistical conclusion.

## Exact finite-class separation

The minimum separation of distinct fractions in `F_Q` is

    delta_Q = 1/[Q(Q-1)].

For unequal denominators `b,d`, the nonzero integer `ad-bc` gives a distance
at least `1/(bd)>=1/[Q(Q-1)]`. For equal denominators the distance is at least
`1/b>=delta_Q`. The pair `1/Q, 1/(Q-1)` attains the bound, including `Q=2`.

Write `Phi` for the standard normal distribution function and `z_p=Phi^-1(p)`.
At a fixed sample size `N`, any decision rule with the stated uniform error
guarantee must satisfy

    N >= 4 s^2 Q^2(Q-1)^2 z_(1-alpha)^2.                 (1)

To prove necessity, restrict to the closest pair with equal prior weights.
The likelihood-ratio test compares the sample mean with their midpoint; its
minimum average error is `Phi(-delta_Q sqrt(N)/(2s))`. A multiclass rule with
error at most alpha at every fraction would give a binary rule with average
error at most alpha (map its first-pair output to that endpoint and all other
outputs to the second). This proves (1), including randomized procedures.

Conversely, choosing the nearest member of `F_Q` to the sample mean succeeds
whenever `|Ybar_N-theta|<delta_Q/2`. Therefore

    N >= 4 s^2 Q^2(Q-1)^2 z_(1-alpha/2)^2               (2)

is sufficient. Ties have probability zero under the stated positive-variance
model. Integer sample sizes use the corresponding ceiling.

Thus a fourth-root relation is a valid **worst-case, fixed-confidence scaling
for this specified finite class**: for large Q the sample requirement is of
order `s^2 Q^4`. It is not a universal resolution law determined by N and
performer jitter alone. In seconds the corresponding scale contains
`sqrt(P/sigma)`, not a dimensional `1/sqrt(sigma)` without a period unit.

For a particular fraction, its actual nearest competitors matter. For example,
when `Q>=3` is odd, the neighbors of `1/2` in `F_Q` are
`(Q-1)/(2Q)` and `(Q+1)/(2Q)`, reduced to denominator Q; their distance is
`1/(2Q)`. Its nearest-neighbor error is therefore
`2 Phi(-sqrt(N)/(4Qs))`, requiring order `s^2 Q^2` observations at fixed error.
This target-specific calculation is different from the uniform Q^4 guarantee.
Comparing only with smaller-denominator candidates is also a different class.

## Retain alternatives, including at a data-dependent stopping time

For fixed N, intersect `F_Q` with
`[Ybar_N-z_(1-alpha/2)s/sqrt(N), Ybar_N+z_(1-alpha/2)s/sqrt(N)]`.
This confidence set contains the true fraction with probability at least
`1-alpha`. A singleton licenses the conditional identification; several
members mean the evidence has not resolved the alternatives. This is frequentist
coverage, not a posterior probability conditional on the displayed set.

Repeatedly checking those fixed-N intervals does not inherit simultaneous
coverage. A simple conservative sequential replacement is

    r_n = s sqrt(2 log(2 n(n+1)/alpha)/n),
    I_n = [Ybar_n-r_n, Ybar_n+r_n],
    C_n = F_Q intersect I_1 intersect ... intersect I_n.

The Gaussian tail bound gives
`P(theta not in I_n)<=alpha/[n(n+1)]`. Summing these probabilities proves
`P(theta in C_n for every n)>=1-alpha`. No independence between the intervals
is needed. Consequently the first singleton, or a singleton inspected at any
other stopping time, cannot identify a wrong fraction on this simultaneous
coverage event. The probability of any wrong certification is at most alpha.

On the same event, `2r_n<delta_Q` guarantees a singleton by time n; `r_n` tends
to zero. An empty set is not permission to pick its nearest former candidate:
report no certificate and flag the failed compatibility check. Such a failure
can arise on the allocated error event even when the model is true; it does
not by itself diagnose the cause. The sets are nested because they retain all
previous constraints. This construction is deliberately simple and not an
optimal sequential sample-complexity claim.

Time-uniform confidence sequences are established statistical methodology;
see Howard, Ramdas, McAuliffe and Sekhon, [*Time-uniform, nonparametric,
nonasymptotic confidence sequences* (2021)](https://doi.org/10.1214/20-AOS1991).
The summable-error construction above is proved here rather than importing a
stronger boundary from that paper. It also works for independent mean-zero
errors with a known common sub-Gaussian variance proxy s^2, while (1) and the
exact normal-quantile calculations specifically use Gaussian errors.

## What this does not certify

With no denominator bound, rational alternatives are arbitrarily close. The
same binary test proves that no finite fixed N can give a uniform exact-label
error below one half over all rational phases when s>0. Approximate numerical
phase estimation remains possible; this is not an impossibility of useful
rhythm inference.

If every error equals one common `Z~Normal(0,s^2)`, individual errors have the
same marginal variance but their mean retains variance s^2, so the independent
sample improvement fails. Unknown correspondence, drifting phase, estimated
jitter and an inferred clock likewise require their own analysis. In the
idealized zero-noise, known-coordinate model one observation gives theta
exactly; that does not establish instantaneous recovery of a latent rhythm
graph from an audio waveform.

Residual autocovariance at nonzero lags is not an exact fraction certificate:
subtracting a wrong constant phase from independent Gaussian observations
leaves independent residuals with a nonzero mean. Testing their mean as well
still requires an explicit error budget and alternative class. Defining a
residual as unstructured does not verify those premises from the sample.

The useful next inference step is to carry uncertainty in the clock and
correspondence into the relation confidence set. Substituting a fitted clock
into these formulas without paying its uncertainty would remove the very
information limitation the preceding experiments exposed.

## Source, attribution and requested review

Brooklyn's original *Sparse Compositional Periodicity Grammar* conversation
(`6a1e885b-82ec-832d-b453-361fd0ac8579`) supplied the draft
`sparse-compositional-periodicity-grammar-3.md`; the recovered attachment has
SHA256 `9a38a256004f477824742a8f945e9a2bcbefe5c01fa485f168bd259709b342ce`.
The relevant source sections are *Rhythmic uncertainty*, *The inverse-limit
tower*, and *Repeated timing is structure*. The attachment is retained in the
contributor's local source archive, not redistributed here; its sentence-level
authorship is not independently established. Its broad inference claims remain
distinct from the narrower Gaussian decision problem defined above.

Within source session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root`
specified and wrote this application and `/root/codec_design_review` checked
the deductions in preparation. The classical statistical ingredients are not
claimed as their inventions. This is a written argument, not a proof-assistant
build, empirical benchmark or independent laboratory assessment.

Please check the closest-pair lower bound, the local versus uniform decision
classes, and the sequential coverage argument before adopting these as an
inference contract. None of the completed recorded-MIDI outcomes changes.
