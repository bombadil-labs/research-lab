# P1: normalized two-plaquette covariance transport and uniform physical shadow

**2026-11-14 17:25 UTC. Decision: NARROW; unreviewed source-aligned written corollary plus exact finite controls, NO PR.** This is not newly compiled Lean, a constructed selected SU(2) history, a spatial decay rate or a mass gap.

## Predeclared claim, scope, quantifiers and falsifier

For a *supplied* four-dimensional SU(2) History H and h : H.Selected, arbitrary cutoff N, volume/period p and stage 0 <= j < N, and two bounded gauge-invariant elementary Wilson plaquette half-trace observables F_A,F_B whose *complete coarse-site read sets* A,B are disjoint (including all four corners of each plaquette), the exact normalized covariance transfers through the ACTUAL source kernel:

    Cov_{nu(j,N,p)}(F_A,F_B)
       = Cov_{nu(j+1,N,p)}(back_j F_A, back_j F_B).

Here nu_m has density H.rep(N,p,m).eval / Z with respect to probability Haar, and Z is the positive bare UV partition, common across stages by History.partition_eq. The source back_j is integration with StepData.density(beta_{j+1},U,V); it sums all site/bond choices conditioned on the same fine U, uses a shared physical site-tag array, two nonlinear Patch branches and normalized output noise. The full fine input density is exp(v*#sites - PathData.inChannels - Activities.additive) * Activities.gas, with the actual signed exact-cover gas shape-compressed by the EXISTING upstream WardBin.Gas.value theorem; no scalar positive-bucket substitution and no independent cloned tags.

For physical lattice spacing a_m=Schedule.a(m), J_m=Calendar.J(m), and physical periodic sup-distance R_j between full read sets, the iterated forward supports satisfy

    R_N >= R_j - Delta(j,N),
    Delta(j,N) = 18 * sum(m=j..N-1) [(J_(m+1)+3)*a_m]
    Delta(j,N) <= 18 * 3^(-j) *
                  ((3/2)*(J_0+j+4) + 3/4).

This is conditional on source Calendar.Fits.stepSlow and Schedule.block_large, independent of cutoff N and period p. If R_j exceeds this budget, the two transported supports remain disjoint at every intermediate stage, and the exact identity can be iterated to the bare but INTERACTING stage N with highly nonlinear transported observables. There is no claimed bound on the terminal connected expectation.

**Falsifier fixed before computation:** If the upstream back_product fails on full Interior read supports, or through requires a greater physical expansion than Delta, the exact transfer/reduction fails. If these pass but there is no independent upper bound for the terminal transported joint covariance, the locality mechanism has failed as a dynamical spatial-decay producer. Do not replace that missing estimate with a premise saying mixing already holds.

## Source-level derivation and evidence classes

1. YM/Wilson/Law.lean and YM/Lattice/Faces.lean specify probability Haar and gauge covariance of plaquette holonomy. Set F_A(V) and F_B(V) to one half the real fundamental trace of the ordered four-link plaquette products. These are [-1,1] gauge-invariant cylinder functions. Their full supports are four site vertices each (including reverse-link endpoints). Concrete application of source Interior to these cylinders is argued, NOT newly compiled.
2. YM/RG/History.lean gives Selected.steps as the exact full-density transfer Rep_j.eval = StepData.push beta_(j+1) Rep_(j+1).eval; partition_eq makes the same Z valid at all stages. YM/RG/Push.lean gives integrable Fubini push. H.Selected is a Prop with existence obligations, not a constructed Yang–Mills measure.
3. YM/RG/Block.lean defines StepData.likelihood with frameMass at physical sites and predictorMass at bonds, all conditional on the same site choices; StepData.noise is a product over output bonds only CONDITIONALLY on the entire joint latent (U,t). There is no posterior independence assumption. YM/RG/Patch.lean defines chosen minimizing and fallback frame/predictor branches, with Branches.frame_unique, predictor_unique and axial_exists still unproved for selected SU2 parameters.
4. EXISTING upstream Lean in YM/Next/UV_STRESS/Bonds.lean defines back with that full density. EXISTING upstream Lean in YM/Next/UV_STRESS/Insides.lean proves back_product for disjoint Interior observables by conditioning on site tags and bond fees; it also proves through for the complete shadow. These source lemmas are NOT new P1 proofs.
5. The normalized mean satisfies E_nu_j F = E_nu_(j+1) (back_j F) by steps + Fubini + common Z. Apply to the two observables and their product. Invoke source back_product BEFORE integrating U and subtract the means. This yields the exact stated COVARIANCE identity. Source through preserves the necessary gauge-invariant bounded Interior structure and enlarges each read set to shadow S A, retaining both patch endpoint frames, travel routes, wrap and source tags. Iterate only if all enlarged supports are disjoint.
6. Source Insides.shadow embeds each coarse x then adds a fine box of sup-radius 9*Patch.radius. Source Patch.radius = (J_(m+1)+3)*L_m; Schedule.a_step gives a_(m+1)*L_m=a_m. Thus each transported support grows by at most 9*(J_(m+1)+3)*a_m in physical sup-distance, giving two-sided Delta with coefficient 18. Fits.stepSlow ensures J_(m+1) <= J_0+m+1; every block side is at least 3, so a_m<=3^(-m). Sum the geometric series and the m-weighted geometric series to obtain the stated uniform Delta.
7. YM/RG/Activities.lean defines admissible disjoint exact-cover inventories and signed K; YM/Next/WARD_BIN/Gas.lean already proves shape compression WardBin.Gas.value. This full gas is included as a WHOLE inside Rep_(j+1).eval; the identity neither bounds bucket magnitudes nor differentiates fictitious signed bucket paths. The source reference PathActions.kept and regular masked terms remain in this fine density.

**Evidence type:** pre-existing source Lean theorems + uncompiled source-aligned written composition and physical distance arithmetic; finite Q8/integer diagnostic below. NOT new Lean theorem or selected-law dynamical estimate. Source upstream HEAD was verified on November 14 to equal historical pin 3456e5e75cf8d4cd558955a5c7638fba2d68f464. No independent referee, Lean compilation or construction of H.Selected / admissible Calendar.Fits is claimed.

## One reproducible finite control

Committed verify_transfer.py and checks.json were executed locally before upload:

    python3 verify_transfer.py > checks.json
    python3 -m py_compile verify_transfer.py

Both commands exited 0 and exact assertions passed. Script SHA256 d20876e8ca58b7a32fdb1254a575cee1524fe4f2c1fb4bff273e7b8d11d4b72d; receipt SHA256 8e7ede5408bf362f157601547b0c1150e1a3a732b059447e672e5085aa222560. GitHub blob SHA of script 8854e38783d5d323a18da8d43f6c10f5bc53dff9; receipt eaeb2148a7ccac38d4125a7a28c9131ae9b1aede.

**Four-dimensional shadow geometry:** stage j=0, hypothetical source-compatible parameters L=3 and J_1=4, coarse torus side 2048 and fine side 6144. Patch.radius=21, full shadow box radius 189 fine sites. Distinct 0–1 plaquette anchors at x0=0 and x0=400 have *full coarse-site* distance 399 in physical units. The exact disjoint fine-shadow distance is 819 fine sites, or 273 physical units = 399-2*63. With J_0=4, the worst-case two-sided all-stage halo budget is 459/2=229.5 physical units, leaving 339/2=169.5 at any cutoff if the required global source Fits is supplied. Arithmetic only: no source Selected or Fits witness constructed.

**Q8 surrogate conditional covariance:** A finite noncommutative quaternion group with a positive central normalized noise mass gives P(1)=1/2, P(-1)=1/4, and P(each other six)=1/24. The central fundamental coefficient is exactly 1/4, so a four-link Wilson half trace has conditional mean multiplied by 1/256. A two-state shared synthetic latent law of weights 3/5,2/5, with independent output noises conditional on the *shared* latent, gives latent covariance 24/25 and exact normalized output covariance 3/204800 = (1/4)^8*(24/25). This tests noncommutative loop and normalization bookkeeping, NOT continuous SU2 Haar or any actual selected history, and supplies NO spatial-decay estimate.

## Decision and next gate

**NARROW, not PASS.** Exact normalized connected transport survives the source interface and there is a regulator- and volume-uniform physical SUPPORT inflation bound conditional on stage assumptions. This identifies precisely where the desired physical response must be controlled but does NOT generate the required positive physical rate. Neither the source back_product/through theorem, the noise, shape-compressed signed gas nor the fixed-stage regular tail bounds provides a bound for the transported *terminal joint covariance*, or for both posterior score terms Cov_Pi(Cnext,S_gamma) and Cum3_Pi(f_i,f_k,S_gamma). Also open: existence of Selected, interacting terminal control, every fluctuation increment, scale summability, reflection/OS/heat/spectral and continuum bridge. No selected H, mass gap, new Lean or human-reviewed result.

**Next decision:** Independent scientific review of this narrowly scoped corollary and of its novelty; only pursue a genuinely SOURCE-PRODUCED normalized dynamical off-diagonal estimate for the transported joint Wilson modes, including full reference+regular+signed exact-cover gas and all shared site/bond tags. If the only closing input is the desired spatial mixing itself, STOP/retire that route. No PR, no other branch edit, no paid model or Actions.

## Original source and overlap

Pinned source: https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464 .
Actual inspected blobs: RG/History.lean 33365810cb4e12dac569e2e3b8d5436268614c0f; RG/Block.lean b5b53828c5fb3fe94e1a69a4b0a24625371290ad; RG/Patch.lean 1ba0ee683120d9355e9501b8139a31e8b8b752b8; RG/Activities.lean 68d9b34b5ad48022c1717158da1978f67fffb7c8; RG/PathActions.lean da99ef6eb9a0467e319ea476f6893d64c7b140de; Next/WARD_BIN/Gas.lean 5664b687f1743ed11fd2ed51a21011aa4fa550b2. Also read RG/Masks.lean, RG/Push.lean, Lattice/Scale.lean, Gauge/MatrixGroup.lean, Wilson/Law.lean, Next/UV_STRESS/Bonds.lean and Insides.lean. Reviewed prior S4 synthesis and the original P1 research contract; coordinator QUEUE marked P1 active.

Related prior art checked: https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/10 (one-plaquette kernel noise); /pull/11 and /pull/12 (posterior geometry, no noise-only mixing); /pull/13 (regular-sector tails, not full selected-law connected decay). Upstream already has back_product and through. No novelty certification and no automatic PR.
