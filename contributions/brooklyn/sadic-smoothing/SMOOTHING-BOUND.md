# S-adic smoothing: a smaller certified multiplier constant
Written analytic deduction, 16 December 2026. Unassessed external contribution.

## Result and scope
For the cutoff used in Section 6 and Appendix A of the pinned candidate below,
using Gaussian standard deviation r/5 instead of r gives a kernel L1 bound
K < 250 in place of the paper's K < 10^8. In the paper's block-selection
argument, the corresponding sufficient ratio Lambda/kappa for a per-block
factor 4^(-5) becomes 7,864,320,000,000 (strict inequality). The convenient
condition Lambda/kappa >= 8*10^12 suffices, with 0 < kappa < 1/10.

This sharpens one sufficient analytic constant. It does NOT certify the paper,
by itself produce replacement substitutions, validate its global spectral
claims, solve the equal-run case, or establish a Chowla cancellation bound.
The accompanying PARAMETER-CERTIFICATE.md supplies a separate scalar witness.
No priority claim: Gaussian scale selection and the inequalities below are
standard tools. All local checking was by the author, not an independent reviewer.

## Exact source and material actually read
Anonymous, "Two substitutions on three letters that refute two S-adic Pisot
conjectures," Evidence Press, 10 December 2026, v0.1.0-candidate.
Pinned repository commit: f60e8f7f019cd3ec32cb796f4e1bafafb8031040.
Source:
https://github.com/ipitchford/two-substitutions-refute-s-adic-pisot-conjectures/blob/f60e8f7f019cd3ec32cb796f4e1bafafb8031040/manuscript.tex
Release:
https://evidencepress.org/releases/two-substitutions-refute-s-adic-pisot-conjectures/

Read actual source: Addresses; fixed words and schedule; all of Smoothing a
random address; What the torus forgets; equal-run scope and uniformity; full
Appendix A smoothing proof. The remaining algebra, recognizability, coding,
eigenvalue and external dependency proofs were not audited. No downloaded
source code was executed and no formal proof was compiled. The release is
explicitly unrefereed and AI-assisted; it is not an OpenAI or Anthropic release.

The earlier same-day release
https://evidencepress.org/releases/when-letter-counts-decide-the-spectrum/
has a stale table saying the finite three-letter case is open, with a later
link to the candidate above. Read both release descriptions; do not repeat
that earlier open-case claim as current established fact. The earlier paper
itself was not read. Its tagged tree was resolved, not its proofs verified.

## Derivation
Use Fourier transform fhat(zeta) = integral exp(-ix*zeta) f(x) dx, with
inverse factor 1/(2*pi). The source cutoff theta is smooth, 0 <= theta <= 1,
supported where 1/2 <= |zeta| <= 5, and |theta'| <= 5. It equals one on
1 <= |zeta| <= 4. Retain exactly this cutoff, including psi*theta^n=psi.

For a = 1/5 define
  M_a(zeta) = theta(zeta)*exp(a^2*zeta^2/2)/(i*a*zeta).
The support avoids zero. For any probability measure nu and f = nu*N_(a*r),
  T_(theta(r .)) nu = T_(M_a(r .)) (a*r*f').
Consequently
  ||T_(theta(r .))nu||_1 <= K_a*a*r*sqrt(I(nu*N_(a*r))),
  K_a = max(1, ||inverse_Fourier(M_a)||_1).
This follows from Young and ||f'||_1 <= sqrt(I(f)); there is no change to
the target Fourier band. Only the Gaussian used to estimate it changes.

On the support, exp(zeta^2/50) <= sqrt(e). Direct differentiation gives
  |M_a| <= 10*sqrt(e),
  |M_a'| <= 5*sqrt(e)*(10 + 1/25 + 4)
           = (351/5)*sqrt(e).
The support has measure at most 9. Weighted Cauchy-Schwarz and Plancherel give
  ||inverse_Fourier(M_a)||_1^2
     <= (||M_a||_2^2 + ||M_a'||_2^2)/2
     <= (9/2)*e*(100 + (351/5)^2)
     < (9/2)*(11/4)*(100 + (351/5)^2)
      = 12,444,399/200 < 250^2.
Here e < 11/4 follows directly from its factorial series: the tail from
1/3! is strictly smaller than (1/6)*sum_(j>=0) 3^(-j) = 1/4.
This proves K_a < 250 without numerical Fourier integration.

## The shifted-scale obligation
The paper defines J(s)=exp(-2s)*I(mu_m*N_(exp(-s))) and proves
  integral_0^(Lambda*m) J(s) ds <= kappa*m + O(1).
For its admissible block positions s_i = s_* - kappa*i, the new bound
uses J(s_i + log(5)), NOT J(s_i). This shift cannot be discarded.

All s_i are in [Lambda*m/4, Lambda*m/2]. Once m is large enough that
log(5)+kappa <= Lambda*m/2, intervals
  [s_i+log(5), s_i+log(5)+kappa]
remain in the entropy integration range and have disjoint interiors.
Monotonicity of Fisher information still gives
  integral_(s_i+log5)^(s_i+log5+kappa) J(s) ds
      >= kappa*exp(-2*kappa)*J(s_i+log5).
There are at least Lambda*m/(5*kappa) admissible positions, as in the source.
Average over them and sum over the same nine endpoint laws. For sufficiently
large m and 0<kappa<1/10 this gives the same upper bound
  mean_i sum_(endpoint pairs) J(s_i+log5) <= 120*kappa/Lambda.
Choose one position attaining that mean. Each endpoint law then satisfies
  ||T_(theta(r_* .))nu||_1 < 250*sqrt(120*kappa/Lambda).
Only the fixed lower length m_0 is enlarged. The chosen physical block,
its dilation, disjointness across lengths 4^j, and number log_4(t)-O(1)
are unchanged; Lambda>8*kappa is implied by the new ratio condition.
Thus the same local convolution step would give O(t^(-5)), conditional on
the source's independent-block law and scheduling hypotheses.

Squaring the target 4^(-5) yields the exact sufficient threshold
  Lambda/kappa > 250^2 * 120 * 4^10 = 7,864,320,000,000.
For comparison the displayed source bound K<10^8 alone requires
  Lambda/kappa > 120*10^16*4^10 = 1,258,291,200,000,000,000,000,000.
The paper chooses ratios greater than 10^31 and enormous compositions.
Neither displayed sufficient threshold is an optimal or necessary condition.
Other requirements can dominate the full construction; no proportional
reduction in its integer parameters or total schedule size is established.
