# Weighted shifted-sign approximation: finite probe

Frozen before computation, 2026-12-04. External contributor preparation for
PR41, parent f4ccbdb92dc498d01167837d79091a005bb67a9b and the local
chowla-vaughan-interface-checkpoint.md. This is not admitted lab execution.

Question: does a low-rank approximation of H(m,n)=lambda(mn+2) cheaply remove
the extra sign on actual growing, rough-supported Vaughan coefficient boxes?
This is a finite diagnostic, not a test of the truth of Chowla.

Use exactly M=256,512,1024,2048,4096, X=M^2, and
M<m,n<=floor(sqrt(2X)); hence every product lies in (X,2X]. Fix zeta=1/4,
theta=0.24, R=1, C=6, z=exp((log X)^zeta), U=X^theta, W=X^0.01.
Define phi(t)=exp(-1/t) for t>0, otherwise zero; S(t)=phi(t)/(phi(t)+phi(1-t)).
Set chi(u)=1-S(2u-1), extended by 1 at u<=1/2 and 0 at u>=1.
Then w=-chi' is a fixed nonnegative C-infinity profile of integral one.
Use b=mu*1_rough*(1-chi(log n/log U)) (pointwise),
f=lambda*1_smooth*1_(n<=W), B=b convolved with 1_rough convolved with f,
and B_C=B*1_(|B|<=(log X)^C). No profile or scale fitting after outcomes.
These are Pouly's coefficient definitions, not an invocation of a cancellation
theorem: https://hexagonmath.org/pdf/2611.01200v1, pp.1-2.

On nonzero coefficient rows/columns put p=|b|, q=|B_C| and
A=diag(sqrt(p)) H diag(sqrt(q)), mass=(sum p)(sum q).
Record full singular spectrum, ranks capturing 50/90/99 percent of its squared
mass, stable rank mass/sigma_1^2, and SVD approximants at ranks 0,1,4,16,64
(capped to dimension, duplicates removed). Record actual weighted absolute
residual divided by mass AND X, reconstructed supremum norm, and the explicit
sum of sup-plus-variation first-atom norms times second-atom supremum norms.
Also record the actual signed residual against b(m)B_C(n)lambda(mn+1).
The latter is descriptive; no typicality/pattern gate is simulated.

For every rank-r F, weighted squared error >= tail_r=sum_(j>r)sigma_j^2.
If |F|<=K, weighted absolute error >= tail_r/(1+K).
For a bounded-factor tensor decomposition of total cost K_infinity,
weighted absolute error E implies
K_infinity >= (mass-E)_+/(sigma_1 sqrt(mass)).
These are exact finite inequalities, evaluated in floating point, not interval
certificates. Report the lower bound for E<=0.1 mass. For our actual SVD fit,
weighted absolute residual <=sqrt(mass*tail_r); compute both sides.
Unrestricted rank-r SVD is not the optimum for the weighted L1/BV problem.

Controls/checks: trial-factor all integers through 2048 against the Liouville
sieve; independent direct divisor convolution and prime-divisor formula for B;
trial-factor deterministic samples/corners of mn+1 and mn+2 at every scale;
Parseval and reconstruction/error inequalities; separable control
H0=lambda(m)lambda(n), which must have rank one to numerical tolerance.
No fitted exponent, p-value, extrapolated rank law or numerical proof.

Finite limitations fixed before running: W<2 at all scales, so f=delta_1 and
both factors are rough. U<M, so row b is simply mu*1_rough. U is smaller than
the product of the two smallest allowed primes, so on rough n>1,
B(n)=-1+sum_(p|n,p>z)chi(log p/log U). Prime 7 leaves the support at M=2048.
The rectangle is only a subset of the full product range; a small mass/X or
signed sum/X cannot establish the complete Type II estimate or triple mean.

Stop after the five scales and one preparation review; fix implementation
errors if found. Do not increase scales or retune parameters to improve a
story. Publish only a useful, reproducible and clearly scoped result.
Root designs/implements; binary_transfer_audit checks the weighted inequalities;
derivative_check checks coefficient/source fit. All are preparation contributors
in source session codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a.
