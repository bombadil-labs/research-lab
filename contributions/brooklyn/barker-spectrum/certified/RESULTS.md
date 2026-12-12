# Validated Barker coefficients and second-moment bounds

December 10, 2026. Contributor calculation for the precise four-site R8
model at beta=1, J=5, kappa=7/10; awaiting independent lab assessment.

The calculation encloses the mean damping alpha, all 29 resonant Hermite
coefficients through degree three, and the omitted squared L2 norm. It
therefore bounds the full second spectral moment. In this model, **less
than 5.5484% of the observable's spectral mass lies below alpha/2**.
This is an upper bound; it does not establish positive mass in that interval.

The model and normalized observable are preserved in the
[R8 excerpt](../sources/R8-excerpt.md) and [source manifest](../SOURCE_MANIFEST.json).
The original source hash is
`187bf08f7c020218af219f2006a8042cd8c58ef4c8c6c6fcba725ed2988c2482`.
The [resonant projection](../RESONANT-PROJECTION.md),
[frame marginal](../FRAME-MARGINAL.md), and
[Hermite bounds](../HERMITE-BOUNDS.md) supply the preceding deductions.

## Reported bounds

Let C=-E_omega K E_omega, g=-Cf, and g_3 be its orthogonal resonant Hermite
projection through degree three. The observable has ||f||=1, so
alpha=<f,Cf> and m2=||Cf||^2 are moments of the probability measure nu_f.
Displayed interval endpoints below are rounded outward; the JSON receipts
retain the Arb balls and, for coefficients and energy, exact rational endpoints.

| Quantity | Validated bound |
| --- | --- |
| alpha | [4.14480919532517021380, 4.14480919532517021383] x 10^-9 |
| ||g_3||^2 | [1.72805349340703686976, 1.72805349340703686979] x 10^-17 |
| ||g-g_3||^2 | < 1.511981063 x 10^-19 |
| m2 | [1.72805349340703686976, 1.74317330403125309721] x 10^-17 |
| nu_f([0,alpha/2)) | < 0.055484 |

The retained norm is a lower bound for m2, not the full moment by itself.
Orthogonality gives m2=||g_3||^2+||g-g_3||^2. The local derivative-energy
calculation applies the posterior Hermite estimate

    ||g-g_3||^2 <= (4/5) sum_n [S_n-E1_n-3 E3_n].

Here S_n is the full local Gaussian gradient energy, and E1_n,E3_n are
the full local degree-one and degree-three chaos norms. They are not
restricted to resonant directions before subtracting them. See the
[retained-energy derivation](barker-local-retained-energy.md).

For the mass bound, put sigma^2=m2-alpha^2. Cantelli's one-sided variance
inequality gives

    nu_f([0,alpha/2)) <= sigma^2/(sigma^2+alpha^2/4).

With a certified m2 upper endpoint U and positive alpha lower endpoint a,
use V=U-a^2. The right side is bounded above by V/(V+a^2/4).
The interval calculation gives an upper endpoint below 0.055484. No
assumption about a discrete spectrum or an atom at alpha/2 enters this step.

## Fixed evaluation protocol

The [coefficient derivation](barker-cubic-coefficients.md) reduces all 29
coefficients, including the degenerate-mode cross terms and all four sites,
to 15 shared moments E[r(t) zeta^alpha]. The four independent Gaussian
coordinates are ordered (A+, A-, B+, B-), with the exact radical quadratic
coefficients specified there. Odd coordinate powers vanish by symmetry.

The actual nine-channel frame-averaged Barker rate is integrated, including
kappa. Negative shifts are reflected before combining the channels. The
paired-rate approximation discussed in the analytic note is not used.
The [integral derivation](barker-local-integral-certification.md) gives the
Mellin representation and explicit tail and quadrature bounds. The frozen
parameters are 160-bit Arb precision, c=1/2, S=20, 160 panels of width1/4,
and 24 Gauss-Legendre nodes per panel: 3,840 nodes in total.

The tail and analytic-disc Gauss-Legendre errors are charged separately
from interval node, weight, radical, and evaluation errors. Each of the
15 rate moments has certified radius below 2.5 x 10^-29, within the
declared 10^-24 absolute budget. The code checks that budget before rate
integration. The energy calculation uses exact partial fractions of r^2
and (r')^2 into logistic powers up to four and charges the absolute
reflected coefficients in the same analytic bounds. Its larger error
intervals remain in the posterior result; no cancellation of errors or
quadrature-order convergence is assumed.

The scripts use python-flint 0.9.0, pinned in [requirements.txt](requirements.txt).
The recorded runs used CPython 3.14.2. These are validated numerical
evaluations using Arb, not a formal proof-assistant compilation.

## Reproduction and controls

In a Python environment with the pinned dependency installed, run from
this directory, in order:

```text
python -m pip install -r requirements.txt
python barker_certified_moments.py
python barker_certified_coefficients.py
python barker_certified_coefficients.py --certified
python barker_certified_energy.py
```

The outputs are:

- [Rate moments](barker-certified-moments-results.json): all 15 enclosures,
  tail/quadrature/roundoff components, the analytic C=0 logistic-reflection
  control, frame normalization, Gaussian moments, and Legendre checks.
- [Constant-rate control](barker-certified-coefficients-control.json):
  degree-one coefficient -2/3, all 28 cubic coefficients zero, and
  retained norm 4/9, together with the normal-basis and conditioning checks.
- [Actual coefficients](barker-certified-coefficients-barker.json): all
  29 enclosures, alpha, retained m2, and the imported moment-engine hash.
- [Derivative energy and posterior](barker-certified-energy.json): exact
  partial-fraction controls, all integrated error components, local chaos
  energies, full m2 and Cantelli bounds, and dependency hashes.

Zero-containing interval residuals check the implemented algebra against
the written identities; they are not a substitute for those derivations.
No floating eigensolver or fitted covariance is used. The final energy
receipt consumes the saved coefficient receipt and records its exact hash.

## Fourth-moment continuation

The [local fourth-moment derivation](barker-local-fourth-moment.md) and
[new receipt](barker-certified-l4-residual.json) certify the actual full local
degree-three residual's fourth moment, approximately1.348935251774134e-36
at each site. Holder interpolation with the existing L2 tail bound gives

    -<g-g_3,Kbar(g-g_3)> <9.908e-26,
    -<g-g_3,Kbar(g-g_3)> <1.391428 alpha^3.

This reduces the certified ceiling on the same squared Dirichlet tail by
more than eight millionfold compared with8 kappa eta2. It does not evaluate
the actual tail energy. The additive error is still of order alpha^3, so
this does not yet yield a precise third moment or positive low-rate mass.
The second-moment and Cantelli bounds above remain unchanged.

Run `python barker_certified_l4_moments.py` and
`python barker_certified_l4_residual.py` after the existing receipts are present.
The new evaluation uses256-bit Arb, cutoff44,352 panels and52 nodes per panel;
all456 requested Gaussian-rate moments carry explicit analytic and rounding
errors. Its written derivation includes the local Hermite polynomial,
partial-fraction identity, Gaussian/Mellin budgets and the energy inequality.

## Attribution and remaining question

Brooklyn supplied the original research agenda and source archive. The
October R8 manuscript supplies the model; its individual sentence authors
remain unspecified in the preserved source. In preparation session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root/continuation` derived
the cubic conditioning formulas and implemented coefficient contraction;
`/root/derivative_audit` derived and checked the analytic integral bounds;
`/root/codec_design_review` implemented the rate integrals and prepared this
bundle; `/root` derived the frame marginal and local retained-energy
formulas, implemented energy evaluation, and added the Cantelli consequence.
Contributor-side cross-checks do not establish independent lab review.

The next target remains a positive lower bound for observable mass below
a specified threshold, initially alpha/2. This bundle gives an upper bound
there. It does not compute m3, establish a positive lower bound, locate
spectral atoms, prove that observable support reaches zero, or supply a
decay rate or physical qualification. Requested lab review is of the
source correspondence, analytic error ledger, coefficient contraction,
posterior inequality, and the outward-rounded mass bound.
