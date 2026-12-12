# Finite SVD probe on weighted Vaughan boxes

This finite contributor-side diagnostic tests the extra sign
`H(m,n)=lambda(mn+2)` left by the Vaughan alternative for the fixed triple
`lambda(u)lambda(u+1)lambda(u+2)`. The tested SVD approximations retain substantial
weighted error as the boxes grow. This supplies a reproducible reason to
deprioritize this particular approximation strategy; it does not disprove any
asymptotic approximation theorem or provide a Chowla cancellation estimate.

The parent PR head is `f4ccbdb92dc498d01167837d79091a005bb67a9b`.
This experiment is separate from its conditional fully-lit-vector reduction:
it neither proves its remaining LIT bound nor corrects that reduction.

## Construction and reproducibility

[PROTOCOL.md](PROTOCOL.md) fixes the five scales, profile, coefficients,
measurements and stopping condition before computation.
Run `python probe.py` with NumPy installed from this directory.
[probe.py](probe.py) writes [results.json](results.json), including its own and
the protocol's SHA256, the full singular spectra, validation results and environment.
The recorded run used Python 3.14.2 and NumPy 1.26.4 on Windows.

We use [Pouly's coefficient definitions, pp.1-2](https://hexagonmath.org/pdf/2611.01200v1),
with a fixed smooth profile, zeta=1/4, theta=0.24, one cutoff and C=6.
For X=M^2, take the full rectangle M<m,n<=floor(sqrt(2X)), and delete only
zero-coefficient rows and columns. Every product lies in (X,2X]. Put

    H(m,n) = lambda(mn+2),   p_m = |b_U(m)|,   q_n = |B_{U,C}(n)|,
    A(m,n) = sqrt(p_m q_n) H(m,n),   mass = (sum p_m)(sum q_n).

The coefficients are explicitly specified in the protocol and implemented by
divisor convolution. No source approximation or cancellation theorem is used
to produce these numerical observations. No typical-integer pattern gate is
included. The ungated weighted absolute residual bounds from above the error
after any gate of modulus at most one. The rank/cost lower bounds concern the
ungated measure used here and need not survive restricting to a pattern.

## Observations

The energy rank is the least rank capturing 90% of the weighted squared norm.
The errors below are for the computed SVD approximants, measured as
`sum p_m q_n |H-F| / mass`. They are not optimized weighted absolute errors.

| M | Nonzero rows x columns | mass/X | 90% energy rank | Rank-16 absolute error | Rank-64 absolute error |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 256 | 26 x 29 | 0.010346 | 15 | 21.60% | full rank used |
| 512 | 53 x 56 | 0.009567 | 27 | 42.55% | full rank used |
| 1024 | 108 x 113 | 0.009106 | 53 | 62.24% | 16.52% |
| 2048 | 186 x 193 | 0.007233 | 93 | 73.99% | 38.53% |
| 4096 | 376 x 388 | 0.006915 | 181 | 84.38% | 58.09% |

At M=4096 the rank-64 fit has absolute residual `0.00401712 X` and retains
49.71% of the original weighted squared norm as error. Its particular SVD
factorization has sup-plus-variation times supremum cost about 7354.36.
This is an upper cost for this construction, not a lower bound on every
factorization. The different, unrestricted bounded-factor lower bound for
any approximation with at most 10% relative weighted absolute error is 8.4873.
These two numbers address different optimization problems and must not be
presented as a tight gap or as an asymptotic obstruction.

The exact signed test sum on the largest rectangle, with multiplier
`b_U(m)B_{U,C}(n)lambda(mn+1)`, divided by X is about `-0.0000492719`.
After the rank-64 replacement its signed residual is about `-0.0000407334 X`.
Small signed values do not justify deleting the sign: that would require
controlling this cancellation uniformly, including the omitted regions.

## What the inequalities establish

Write sigma_j for the singular values of A and
`tail_r = sum_(j>r) sigma_j^2`. Weighted diagonal scaling preserves rank,
so the best rank-r weighted squared approximation error is exactly tail_r.
For the recovered SVD approximant F_r, Cauchy gives

    E1(F_r) := sum p_m q_n |H-F_r| <= sqrt(mass * tail_r).

More generally, any rank-r F with |F|<=K satisfies
`E1(F) >= tail_r/(1+K)`, since `|H-F|^2 <= (1+K)|H-F|`.
For example, the largest box's spectrum gives an approximately 24.85% relative
absolute-error lower bound for any rank-64 approximation bounded by one.
Our SVD fit is not bounded by one (its supremum is about 2.618), and clipping it
would not preserve rank. All numerical evaluations here use floating point,
not certified interval bounds.

For any representation F=sum_l a_l(m)c_l(n), let
`K_infinity=sum_l ||a_l||_infinity ||c_l||_infinity`. Pairing F with H yields

    K_infinity >= (mass-E1(F))_+ / (sigma_1 sqrt(mass)).

Indeed, the weighted pairing of one bounded atom with H is at most
`sigma_1 sqrt(mass) ||a_l||_infinity ||c_l||_infinity`, while the pairing of
H with itself is mass. This bound allows any number of atoms, including
bounded modulated atoms. It says nothing about its own growth rate as X grows.

For the computed SVD decomposition, divide its left and right singular vectors
by sqrt(p) and sqrt(q). We report the explicit multiplier cost

    sum_(j<=r) sigma_j (||u_j/sqrt(p)||_infinity + Var(u_j/sqrt(p)))
                         ||v_j/sqrt(q)||_infinity.

Variation is along the ordered nonzero row support; gaps permit constant/monotone
extensions without extra variation. At these scales the original row profile
is identically one. The original second coefficient B_C is retained separately;
its bound by (log X)^6 is not removed from any proposed source estimate.
This cost is an admissibility diagnostic, not an invocation of a Type II theorem.

## Validation and limitations

The script passed: Liouville sieve comparison with trial factorization through
2048; deterministic sampled product/corner checks at every scale; direct divisor
convolution versus the independently evaluated coefficient formula; Parseval,
full reconstruction and weighted error inequalities. All five separable controls
`lambda(m)lambda(n)` had rank-one residual below 6e-14 relative to their leading
singular value. Liouville values were computed through 33,554,434. The exact
formulas above are elementary deductions; the run checks their implementation
with floating-point tolerances. No interval arithmetic or formal proof was run.

The finite regime is substantially restricted: W<2, so the smooth part f is
delta_1 and both coefficient variables are rough; the first cutoff profile is
already one on the row interval. The second coefficient's short-divisor part
contains only prime divisors. Prime 7 leaves the rough support at M=2048.
These facts prevent interpreting the table as a fitted asymptotic law.
Only one rectangle per scale is tested, with mass at most 1.04% of X;
neither small mass nor small signed sums control the entire reduction.

The tested strategy has not produced a useful uniformly controlled
approximation. Do not enlarge the numerical grid just to restate this observation.
The next proof-directed target remains an estimate for the signed, product-twisted
bilinear form with its actual coefficients and pattern gates. A proposed new
argument must exploit cancellation or supply an approximation with both a paid
coefficient norm and a weighted residual bound over all required boxes.

Root designed and implemented this probe. Preparation contributors
/root/binary_transfer_audit checked the weighted inequalities, and
/root/derivative_check checked coefficient fit and supplied the exact smooth
profile. Source session: codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a.
Both preparation agents inspected these artifacts and recorded results; they
did not rerun the five scales. Root corrected the gate-scope wording identified
by binary_transfer_audit: only the upper residual bound transfers to arbitrary
bounded gates. The protocol and script hashes match the executed fixture.
The inspected Pouly PDF has SHA256
`5f14d500f33e176b767238f565f57123e93ae46225b4af6495139bde4f36b428`.
Pouly retains credit for the coefficient construction. This is external
preparation, not independent lab assessment, admission, or scientific approval.
