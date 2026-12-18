# Certified evaluation of a causal recurrence field

A logarithmic lag grid can step over a narrow return. Scaling the averaging
window with the tested lag does not by itself bound the width of that return.
This note gives a deterministic certificate for skipping a whole interval of
lags, using the observed sample differences and an explicit variance bound.

The result applies to the finite operator defined below. It is a computational
component for Brooklyn's proposed label-free, multiscale pitch/rhythm
representation. It does not establish perceptual organization, source
separation, prediction quality, or a practical speedup. The argument uses
standard weighted moments, Cauchy--Schwarz and differentiation; no novelty
claim is made. This is author-checked written mathematics, not a compiled
proof or independent assessment. A subsequent [scalar enclosure experiment](recurrence-search/README.md)
implements the uniform-field rule and identifies a binary-input skipping obstruction.

## Observation contract

Fix an observed vector sequence z[0],...,z[n] in real Euclidean d-space,
an integer window H>=1, a lag domain of integers 1<=a<=b<=n-H, and kappa>0.
Use the piecewise-linear interpolant of these samples only as a mathematical
bridge between integer lags. No claim about the unknown analog signal is made.

For j=0,...,H and real tau in [a,b], define

    x_j       = z[n-j],
    y_j(tau)  = z(n-j-tau),
    w_j(tau)  = exp(-j/(kappa*tau)) / Z(tau),
    Z(tau)    = sum_(i=0)^H exp(-i/(kappa*tau)).

The observation horizon H is common to all lags. Every argument is in the
recorded past. These are normalized, finitely truncated exponential weights;
they are not an assertion that a historical streaming implementation used
this exact startup or truncation convention.

Let E_tau mean the weighted sum with weights w(tau). Set

    mu_x = E_tau x,                  mu_y = E_tau y,
    V_x  = E_tau ||x-mu_x||^2,       V_y  = E_tau ||y-mu_y||^2,
    C    = E_tau <x-mu_x,y-mu_y>,
    R(tau) = C / sqrt(V_x*V_y).

This is pooled vector correlation, not an average of channelwise Pearson
correlations. It lies in [-1,1] when defined. If either variance is zero,
report "undefined"; do not silently replace the denominator by a floor.
If the x_j are not all identical, V_x is positive at every lag because all
weights are strictly positive.

Choose any certified bound

    L >= max_i ||z[i+1]-z[i]||

over the sample segments used by the delayed windows in [a,b].
A bound over the entire available sequence also works. The interpolant is
then L-Lipschitz on that region. L is a property of the actual observed
sequence; it is not assumed proportional to 1/tau.

## Interval certificate

Choose an evaluated anchor s in [a,b], with sigma_s=sqrt(V_y(s))>0.
Assume the x_j are not all identical. Define

    h = max(s-a, b-s),
    d_0 = (H/kappa) * max(|1/a-1/s|, |1/b-1/s|),
    c = exp(-d_0/2)*sigma_s - L*h.

If c>0, then every real tau in [a,b] has sqrt(V_y(tau))>=c and

    |R(tau)-R(s)| <= E,
    E = d_0 + L*h/c.                                      (1)

The interval can therefore be represented by the anchor to uniform absolute
error at most E. Intersect score enclosures with [-1,1]. If E is large or
c<=0, the certificate gives no useful skipping permission; subdivide.

The bound includes changes in both the lagged samples and the averaging
weights. Holding the weights fixed while differentiating would omit d_0
and is not a valid argument for this operator.

## Proof

### 1. Reweighting and a variance lower bound

For any tau, set d_tau=(H/kappa)*|1/tau-1/s|.
The unnormalized log-weight ratios range over an interval of width d_tau.
The log of their normalization ratio lies between the extrema. Hence

    exp(-d_tau) <= w_j(tau)/w_j(s) <= exp(d_tau).

For any array q, its weighted standard deviation equals its distance from
the subspace of constant arrays:

    sigma_w(q) = min_v (sum_j w_j ||q_j-v||^2)^(1/2).

Consequently

    sigma_(w(tau))(y(s)) >= exp(-d_tau/2)*sigma_s.

Distance to a fixed subspace is 1-Lipschitz in its ambient norm. Also
||y_j(tau)-y_j(s)||<=L*|tau-s|. Therefore

    sqrt(V_y(tau))
      >= exp(-d_tau/2)*sigma_s - L*|tau-s|
      >= c.                                               (2)

Applying the same weight comparison to x proves its variance stays positive.
Thus R is continuous and piecewise continuously differentiable throughout
the interval when c>0.

### 2. The derivative caused by changing weights

At a differentiability point write

    u_j = (x_j-mu_x)/sqrt(V_x),
    v_j = (y_j-mu_y)/sqrt(V_y).

Their weighted means vanish, each weighted squared norm is 1, and
E_tau <u,v>=R. The logarithmic weight derivative is

    ell_j = w'_j/w_j = (j-E_tau j)/(kappa*tau^2).

Differentiating the centered covariance and variances while temporarily
holding the samples fixed gives

    R'_weights =
      E_tau [ell_j*(<u_j,v_j>
                   - (R/2)*(||u_j||^2+||v_j||^2))].

Derivatives of the means disappear because centered arrays have mean zero.
The expression multiplying ell has weighted mean zero. We may therefore
replace ell_j by (j-H/2)/(kappa*tau^2), whose absolute value is at most
H/(2*kappa*tau^2). Cauchy--Schwarz yields

    |R'_weights|
      <= H/(2*kappa*tau^2) * (1+|R|)
      <= H/(kappa*tau^2).                                 (3)

No absolute feature-amplitude or lower bound for V_x was inserted here.

### 3. The derivative caused by moving the delayed samples

Holding weights fixed and differentiating y gives

    R'_samples = E_tau <u-R*v, y'> / sqrt(V_y).

Since E_tau ||u-R*v||^2=1-R^2 and ||y'_j||<=L almost everywhere,

    |R'_samples| <= L*sqrt(1-R^2)/sqrt(V_y) <= L/c.          (4)

Combining (3) and (4), then integrating between s and tau, gives

    |R(tau)-R(s)|
      <= (H/kappa)*|1/tau-1/s| + L*|tau-s|/c
      <= d_0 + L*h/c.

The finite interpolation breakpoints do not affect this integral argument.
This proves (1), including the dependence of the normalization on lag.

## Finite adaptive evaluation

Partition the integer lag domain recursively. In a cell [a,b], evaluate
an integer midpoint s and its two variances.

1. If the x window is constant, the entire field is undefined.
2. If the anchor's delayed variance is zero, retain that undefined result
   and subdivide the remaining integers.
3. Otherwise calculate the certificate. If c>0 and E<=epsilon, assign
   R(s) with error E to all integers in the cell.
4. If certification fails, retain the exact anchor and recurse on
   [a,s-1] and [s+1,b], omitting empty cells.

For epsilon>=0 this terminates after at most one evaluation per integer
lag. Singletons are evaluated exactly. Every defined integer score has an
enclosure; undefined scores are identified individually where needed.
There is no assumed minimum peak width and no discarded unexamined cell.

For maximizer search, maintain the largest lower endpoint among evaluated
defined scores. A cell may be eliminated only if its score upper bound is
strictly smaller. This retains every exact maximizing integer lag, including
ties. If the maximum remaining upper bound is within epsilon of the best
evaluated lower bound, the selected evaluated lag is epsilon-optimal.
If all scores are undefined, return no maximizer.

The theorem is an exact-real certificate. A machine implementation must use
enclosures for exponential weights, moments, standard deviations and scores,
an upper bound for L and d_0, and a lower bound for c. Only a certified
positive c permits division. Ordinary floating-point arithmetic plus an
arbitrary tolerance does not implement the guarantee. Inconclusive numerical
enclosures must trigger refinement or an explicitly unresolved output.

## Costs, failures and connection to recent methods

With directly stored d-dimensional windows, one anchor evaluation costs
O(d*(H+1)) arithmetic operations. A maximum-adjacent-difference bound costs
a pass over the relevant samples; it is not free. If K anchors are evaluated,
the direct work is O(K*d*(H+1)) plus that pass and certificate arithmetic.
K may equal the full number of integer lags. High internal variation, nearly
constant delayed windows, or a tight tolerance can force exhaustive work.

Thus constant-cycle averaging is compatible with narrow lag peaks, and the
data-dependent ratio L/c explicitly prevents unjustified coarse sampling.
This certificate is about the field at one fixed time. Reusing it after a new
sample, a changed frontend, or another recursion layer requires new valid
bounds. It does not certify untested analog lags, infinite-history scores,
the historical implementation, or downstream musical labels.

OpenAI's November 24
[finite Fourier-transform manuscript](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/README.md)
and [formalization scope](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/379.md)
concern exact finite-group circuit counts. Our lag-dependent weights and
centered normalization are not already one fixed convolution. No recent
Fourier theorem is needed for (1), and no transfer or runtime improvement is
claimed. A future acceleration needs an explicit reduction or approximation
with its total cost and error paid.

## Provenance and requested check

Brooklyn Rose Ludlow supplied the original label-free multiscale
pitch/rhythm research direction. Its earlier assistant reports described a
narrow-return failure of logarithmic lag sampling and linked two historical
experiment packages. Those original packages were not recovered, so their
numerical claims and exact implementation remain unverified here. The
finite operator, certificate, proof and search rule above are fresh narrower
preparation, not a purported reproduction of those runs.

Derivation and import preparation:
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:/root.
The identity of the historical assistant is not established. Existing
prediction-note and recorded-MIDI contributors retain their separate credits;
their earlier checks do not cover this note.

Requested lab review: independently reconstruct the reweighting variance
bound, both terms of the normalized derivative and the integer-cell search
guarantee; then assess whether conservative bounds permit useful skipping
on a declared operator and input class. The subsequent scalar experiment
checks the finite traversal; general acceleration remains unresolved. This unassessed external contribution
does not close the broader representation or timing-inference problem.
