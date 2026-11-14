# A / 2026-11-14 first unit: all-scale separated joint-response cone

**Decision: NARROW (new explicit source-derived support corollary; no physical covariance estimate).** This report is a written specialization/combination of **existing** upstream Lean declarations, plus exact rational schedule arithmetic checked locally. No new Lean theorem was compiled or proved in this run. No Yang–Mills mass gap or positive spatial clustering rate is claimed.

## 1. Exact missing obligation and falsifier, before calculation

For the actual selected 4D fundamental SU(2) history H, cutoff N, period index p and current stage 0≤j≤N, control connected gauge-invariant products at physical separation D with a positive common physical rate independent of N, p and required stages, retaining the interacting terminal law and all fluctuation/source increments, then establish physical-time spectral transfer. A sufficient bound on a single local kernel, a coefficient in the reference action, or independent output-link noise is *not* this estimate.

**This unit's one bounded question:** Do the actual source's *already proved* conditional product/footprint lemmas permit exact transport of two spatially separated Wilson-plaquette insertions through EVERY RG level, with an explicit finite physical read halo independent of fine cutoff and period? Then, does that identity supply ANY new spatial smallness, or simply move the connected-correlation problem to the retained field?

**Potential falsifiers:** (i) sharing a site tag at any intermediate level, (ii) an uncharged nonlinear frame/connector/branch read, (iii) a radius accumulating with N despite stage slow growth, (iv) silently changing the normalized selected law, or (v) substituting bare Wilson for generated intermediate densities. Stop if the result leaves an unbounded fine-law connected covariance.

## 2. Pinned actual source and prior art

Historical upstream commit: [yang-mills-group/OpenAI-YM-20261028@3456e5e](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464). During this run the DEFAULT GitHub connector fetched historical files and confirmed that current default-branch *blobs* of the five core files below match the historical hashes.

| Actual source file | Blob SHA | Proof/source role |
| --- | --- | --- |
| [YM/Next/UV_STRESS/Insides.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Next/UV_STRESS/Insides.lean) | 09262e4f30631cbd4815295f7a2212fcea20a4ff | Existing Lean \`through\`, \`back_product\`, \`back_packs\`; source-defined \`shadow\`, nine-patch-radius halo, complete site/bond/frame/tag/route support |
| [YM/Next/UV_STRESS/Influence.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Next/UV_STRESS/Influence.lean) | 3e3c59609751583eba977e38d2c92abe49896387 | Existing Lean \`travel_shadow\`, \`squeezed_steps\`, \`avoids_edges\`; bounds a one-step enlarged region and physical support over steps |
| [YM/Lattice/Scale.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Lattice/Scale.lean) | 4efad799c5afc57f59cda001d6708a6f88de80df | \`a_step\`, \`a_zero\`, \`embeds_place\`, L≥3 by \`Schedule\` |
| [YM/RG/History.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean) | 33365810cb4e12dac569e2e3b8d5436268614c0f | \`Calendar.Fits.stepSlow\`, \`mono\`; \`Selected.steps\`, \`starts\`, \`partition_eq\`; complete \`Rep.eval\` density |
| [YM/Extra/MULTISOURCE_TRAJECTORIES/Signals.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Extra/MULTISOURCE_TRAJECTORIES/Signals.lean) | b74a5ab3dca8d4d3d81fad80bff1e3c3c04f4bf2 | \`Insertions.source\` is product of marker fields; \`total\`, \`ratios\` by common vacuum, \`cumulant\`, \`vac_pos\`, \`vac_eq\` |
| [YM/Next/UV_STRESS/Bonds.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Next/UV_STRESS/Bonds.lean) | c8b6aa0b5c881cd36f909cf55958afb3aa455dc1 | \`back\` is actual kernel conditional expectation, \`scanned_back\`, \`keeps_bound\`, \`transfer_gauge\` |
| [YM/RG/Block.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Block.lean) | b5b53828c5fb3fe94e1a69a4b0a24625371290ad | Complete shared site/bond tag likelihood, nonlinear prediction, product output noise, exact \`chosen\` |
| [YM/RG/Patch.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Patch.lean) | 1ba0ee683120d9355e9501b8139a31e8b8b752b8 | \`radius=(J+3)L\`; minimizer/fallback frame, eligible set, per-bond predictor |
| [YM/Wilson/Law.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Wilson/Law.lean) | 89ac2a90f9b29bb36145a84001277dd579af7993 | Actual normalized bare endpoint measure |

Prior art checked: [rohanarun/yang-mills-mass-gap-auto-research](https://github.com/rohanarun/yang-mills-mass-gap-auto-research), existing one-step loop-noise transfer, Peter–Weyl spectrum, bond-tag predictor average, spin-j prediction mean, and gauge-orbit reduction. These already establish **one-step** vertex-disjoint tag factorization and rate-neutral output noise. Open PRs [#10](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/10), [#11](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/11), [#12](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/12), [#13](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/13) do not supply a selected-law spatial covariance bound. The Phase III six-staple Gram classification is local only; it is NOT used as a spatial estimate. Hence do not claim novelty of one-step factorization, noise moments, response identity, or upstream locality theorems.

## 3. Exact one-step joint kernel, complete choice law

Fix a selected H and its step m→m+1, where m<N. Write L_m=(H.S.block m).val, a_m=H.S.a m and β_{m+1}=H.β N p (m+1), κ_m=β_{m+1}*(H.levels.clock.kernel.penalty). The finite-volume **normalized** law at stage m is

\[
\mu_m^{N,p}(dU)=
\frac{(H.rep\ N\ p\ m).eval(U)}{Z_{N,p}}\,prior_{m,p}(dU),\qquad
Z_{N,p} = partition(G,side(N,p),β_N)>0.
\]

Use \`Selected.steps\`, \`partition_eq\` and \`Signals.vac_eq/vac_pos\`. At m=N this is the **bare** Wilson law; for m<N its density is the *complete generated* \`Rep.eval\`, including reference, regular and signed exact-cover gas, not a Wilson replacement.

For a fine U and the actual choices t=(s,b), the law of choices is

\[
L_U(s,b) = \prod_{x\in Sites_m} frameMass(U_x,s_x)
\prod_{e\in Edges_m} predictorMass(connector_e(U,s),b_e),
\qquad \sum_{s,b}L_U(s,b)=1.
\]

The output V then has conditional density

\[
K_m(dV\mid U,s,b)=\prod_{e\in Edges_m}
k_{\kappa_m}\big(V_e\,prediction_e(U,s,b)^{-1}\big)\,dH(V_e).
\]

The complete joint law is \(\mu_{m+1}(dU)L_U(s,b)K_m(dV\mid U,s,b)\). **No global independence of fine fields or site and bond choices is assumed.** In particular, each coarse site tag is shared by its incident predicted links, and its frame and mass examine a whole fine patch.

The existing \`UVStress.back\` is \(\mathcal B_mF(U)=\mathbb E[F(V)\mid U]\), including sum over ALL shared tags. In \`Insides.lean\`, for bounded measurable gauge-invariant \`Interior A F\` and \`Interior B G\` with **site-disjoint A and B**, the Lean declaration \`back_product\` states

\[
\mathcal B_m(FG)(U)=(\mathcal B_mF)(U)(\mathcal B_mG)(U).
\]

This is true *conditional on U* because each region uses disjoint site tags and separate bond/output noises; it is NOT independence after U is integrated. For two loops merely link-disjoint but sharing a vertex, the hypothesis FAILS because shared site tags can correlate predictions. \`through\` supplies \`Interior(shadow_m A)(\mathcal B_mF)\`; its explicit \`shadow\` charges the **full nine-patch-radius** frame, route, predictor and branch-read footprint. This theorem covers configurations in all branches and wrapped routes; no global all-good assumption.

## 4. Source-aligned written all-cutoff corollary

**Quantifiers.** For every selected H of fundamental SU(2), N,p,j with 0≤j≤N, any two elementary oriented positive plaquette traces \(F_{j,x},G_{j,y}\) of absolute value ≤1, based at coarse vertices x,y (directions may differ), define each initial site footprint as the \(\ell^\infty\) site box of native radius r_j=1 around its anchor. Each is continuous, gauge invariant and \`Interior\` in the corresponding bounded site region. For m=j,...,N-1, let

\[
F^{(m+1)}=\mathcal B_mF^{(m)},\quad
G^{(m+1)}=\mathcal B_mG^{(m)}.
\]

The actual source gives \(\mathrm{supp}_{sites}(F^{(m)})\) inside the translation of \`region(side(m,p),r_m)\`, with the same for G, where

\[
r_{m+1}=L_m r_m +9(J(m+1)+3)L_m,
\quad r_j=1.
\]

Here \`Influence.travel_shadow\` is stated for origin boxes; applying the translated \`shadow\` definition to boxes about x,y gives the corresponding translated inclusion, and \`Scale.embeds_place\` keeps physical anchor locations constant. This translation/adaptor step is a written application, NOT claimed separately Lean-compiled in this run.

Set \(R_m=a_mr_m\). By \`Scale.a_step\`,

\[
R_{m+1}=R_m+9a_m(J(m+1)+3).
\]

\`Fits.mono\` and \`Fits.stepSlow\` imply \(J(m+1)\le J(j)+(m-j)+1\), and \(L_m\ge3\) gives \(a_m\le a_j 3^{-(m-j)}\). Therefore, **for all m≥j, N and p**,

\[
\begin{aligned}
R_m
&\le a_j\left(1+9\sum_{t=0}^{m-j-1}3^{-t}(J(j)+t+4)\right)\\
&\le B_j:=a_j\frac{54J(j)+247}{4}.
\end{aligned}
\tag{CONE}
\]

This is an explicit *physical support radius*, independent of fine cutoff N, period p, and how many remaining blocking steps are taken; it depends on j and J(j). Using J(j)≤J(0)+j and a_j≤3^{-j} yields the looser uniform-over-all-j bound \(B_j\le (54J(0)+247)/4\). This support result does **not** depend on branch event probabilities or hidden signed cancellations; those stay inside the transported observables and the complete law.

Let \(D=a_jd_{\infty,period(p)}(x,y)\), the minimum-image periodic \(\ell^\infty\) physical distance of the two anchors. If

\[
D>2B_j,
\tag{SEP}
\]

then at every m≥j the whole translated site-support regions remain disjoint. The condition may be vacuous on small physical tori; one must check period p (it cannot be replaced by a nonperiodic Euclidean distance). Since \`back_product\` applies at every step, induction gives the **exact multi-source transport identity**

\[
\mathcal B_{N-1}\cdots\mathcal B_j(FG)
=\left(\mathcal B_{N-1}\cdots\mathcal B_jF\right)
 \left(\mathcal B_{N-1}\cdots\mathcal B_jG\right)
=F^{(N)}G^{(N)}.
\tag{JOINT}
\]

The notation means apply \(\mathcal B_j\) first (fine→coarse observables are pulled back). Single-field pullback and \`Selected.steps\` yield the **normalized full-law covariance equality**

\[
\boxed{\ \operatorname{Cov}_{\mu_j^{N,p}}(F_{j,x},G_{j,y})
=\operatorname{Cov}_{\mu_N^{N,p}}(F^{(N)},G^{(N)})\ }.
\tag{RETAIN}
\]

This is a source-aligned **written corollary**, not a newly formalized Lean theorem. It follows from existing source declarations but its displayed cross-level adapter, \`Interior\` plaquette instantiation, stage induction, and explicit bound were not mechanically checked today.

**Crucial interpretation:** Conditional covariance from output noise + tags vanishes for site-separated observables at every step, but **the entire connected covariance remains in the shared fine field U**. The equality does NOT make either side small, and the pullback observables are not the same simple Wilson plaquettes: they become nonlinear, generated, branch-sensitive gauge-invariant functions whose physical footprints are bounded by (CONE) but whose algebraic complexity can grow with N. This is not reverse-posterior mixing and cannot replace it for conditional-response or boundary perturbation questions.

The formula is compatible with \`Signals.Insertions.source\` and \`total\`: products must be transported as joint sources before extracting normalized connected quantities. It is an identity of **integrated scalar expectations under \(\mu_m\)**, not a claim that the field-valued \`Signals.cumulant\` pointwise equals a covariance before integration. The term \(\operatorname{Cov}_{\mu_N}\) retains all original fine Wilson interactions; one cannot call it an independent or Gaussian terminal law.

## 5. Executed tests and falsification result

Executed locally, Python 3 standard library only (Fraction exact arithmetic):

\`python3 verify_joint_cones.py\`  
\`python3 -m py_compile verify_joint_cones.py\`

Output:

\`\`\`
PASS: 3072 exact rational schedules, 5 steps, base J in {4,5,12}
J0=4 bound B0 = 463/4 physical units
extremal 12 steps: 2278297/19683 ; strictly remaining 41/78732
countercontrol: J(t)=4+3^t violates slow-step; 16-step radius 841005379/1594323 > 463/4
This certifies recurrence arithmetic only; no normalized spatial covariance is tested.
\`\`\`

The 3,072 schedules exhaust J increment choices 0/1 and odd block values 3/5 for five transitions, for three admissible starting J. The second trace approaches the proposed exact rational sum bound. The countercontrol deliberately violates the \`stepSlow\` hypothesis: with exponentially accelerating J, there is **no reason for the same uniform physical halo**. This is an arithmetic falsifier of an attempted hypothesis-free cone bound, not a source-compatible counterexample to \`Selected\`.

The actual analytic derivation is the geometric series \(\sum 3^{-t}=3/2\), \(\sum t3^{-t}=3/4\), yielding the expression in (CONE). Tests verify arithmetic only; we did NOT run Lean, enumerate SU(2) selected configurations, simulate a Yang–Mills law, or test a physical covariance decay rate.

## 6. Decision, novelty and the remaining physical gate

- **Source-verified existence (historical upstream Lean declarations, not freshly compiled):** \`back_product\`, \`through\`, \`travel_shadow\`, normalization/push, selected history and scale laws.
- **Written source-specific corollary (this run):** Explicit \(B_j\) and the derived (JOINT)/(RETAIN) for genuinely site-disjoint Wilson plaquette pairs across all remaining selected levels. The quantitative combination is mathematically elementary; external novelty is NOT established and relevant upstream geometry exists already.
- **Exact finite control:** 3,072 rational schedule checks plus one inadmissible-speed falsifier. No physical source-model verification.
- **FAIL as a spatial clustering method:** (RETAIN) contains the full unknown \(\operatorname{Cov}_{\mu_N}(F^{(N)},G^{(N)})\). It is NOT bounded by \`back_product\`, \`through\`, \`Influence.squeezed_steps\`, the one-step noise spectrum or PR #13's regular-sector direct tails. An upper bound from boundedness alone is distance-independent.
- **Spectral bridge unproved:** This identity has no positive time rate, no uniform control of the terminal retained covariance or RG fluctuation increments, no observable-family completeness, and no limiting Hilbert-space spectral statement.

**Outcome: NARROW; advisory PR: NO.** Useful as an exact source-oriented response/footprint reduction and as a guard against mistaking conditional output independence for physical clustering. It does NOT move the missing dynamical estimate. The next productive test must be a genuinely source-derived **normalized connected bound** for the *joint pulled-back observables* under the complete interacting law, including physical off-diagonal dependence, or a direct source-specific counterexample to a concrete proposed comparison. Do not spend a follow-up run merely rederiving the cone, defining another mixing coefficient, optimizing noise, or assuming the sought bound. Relay the opportunity for a normalized annular relative-cavity estimate to lane B and the transported-product/physical spectral costs to lane C.

No external repository, main branch, PR, issue, comment, or scheduler was mutated; only this A research branch will receive the archived checkpoint.
