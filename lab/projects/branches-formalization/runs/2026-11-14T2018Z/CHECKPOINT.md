# P2 final bounded novelty audit: fixed-tag posterior gauge transport

**Run:** 2026-11-14T20:18Z · **Verdict:** RETIRE generic Branches/formal-symmetry lane (NARROW, no PR). **Review/compilation:** assistant written audit UNREVIEWED; no newly compiled Lean; Lean/Lake not on PATH.

## Claim, domain and falsifiers fixed before derivation

For **every** compact source Gauge G (in particular actual 4D SUtwo), coarse and fine sides c,f, actual S : RG.StepData c f with h : S.patch.Branches S.kernel G, real β, fixed *joint* site-and-bond tag k : S.Choices, fine gauge g : Site f → G.El, coarse field V : Config G c, and nonnegative integrable gauge-invariant source density F : Config G f → ℝ, set

- T_g(U) = Lattice.gauge g U and g_c = g ∘ S.ratio.embed.
- L_k(U) = S.likelihood U k; Q_k(U) = S.prediction U k.
- K_k(U,V) = L_k(U) · S.noise β (Q_k(U)) V.
- Z_k(V) = ∫ F(U) · K_k(U,V) d(prior G f)(U).
- For bounded measurable φ, I_k(V,φ) = ∫ φ(U) · F(U) · K_k(U,V) d(prior G f)(U).

**Exact target:** for all those inputs, Z_k(T_{g_c} V)=Z_k(V), I_k(T_{g_c} V,φ)=I_k(V,φ ∘ T_g), and, **only if Z_k(V)>0**, the normalized fixed-k posterior at T_{g_c}V is the pushforward under T_g of the normalized posterior at V. The tag k is held unchanged; the fine and coarse fields both transform. No local observable support or distance condition is assumed.

**Exact positivity test:** since the source noise is strictly positive, for integrable F≥0,
Z_k(V)>0 if and only if prior G f assigns positive measure to {U | F(U)>0 and L_k(U)>0}. This criterion does **not** depend on V. For any supplied H.Selected, F=(H.rep N p (m+1)).eval is everywhere positive and gauge invariant for m<N; then the criterion reduces to positive Haar-prior measure of {U | L_k(U)>0}. Existence of a positive normalizer for **every** joint k is **not** supplied by the referenced Branches/likelihood normalization theorems.

**Falsifier for exact target:** an actual h-satisfying StepData, integrable nonnegative gauge-invariant F, k,g,V,φ with Z_k(V)>0 and a failed gauge transport equality. **Falsifier for positivity iff:** a strictly positive noise factor together with Z_k(V)>0 but zero prior measure of the indicated positive integrand set, or the reverse. **Falsifier for proposed universal positive tag conditioning:** one source-admissible k whose positive-likelihood support is prior-null; we do not claim to have exhibited that witness.

## Primary-source declaration audit (not inference from comments)

Pin yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464, confirmed equal to remote main at time of audit.

1. [RG/Block.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Block.lean), lines 32–72, defines one joint k=(site tags,bond tags), likelihood as frameMass product times predictorMass product, a single prediction shared by all noise bonds, and noise with strictly positive exp(-β κ price) and Z. Lines 105–136 prove measurability, nonnegative likelihood and sum_k likelihood=1 under Branches; lines 58–66 prove penaltyZ_pos.
2. [Branch/Transport.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Branch/Transport.lean) proves fixed frame-tag mass and frame transport; [Branch/Predict.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Branch/Predict.lean) proves fixed bond-tag mass/prediction transport and StepData.updateGauged.
3. **Decisive prior art:** [Push/SECTOR_MEASURE/Gauges.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Push/SECTOR_MEASURE/Gauges.lean), lemma SectorMeasure.choice_gauge, *already states and proves for each fixed k* both L_k(T_g U)=L_k(U) and Q_k(T_g U)=T_{g_c}Q_k(U). No tag reindexing is needed for gauge transformations.
4. [Branch/Covariant.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Branch/Covariant.lean), StepData.covary, *already proves* gauge covariance of the full density by proving every individual tag summand invariant. Its proof writes the needed gauge-invariant noise equality explicitly, including both connector ends and the same k.
5. [Wilson/Symmetry.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Wilson/Symmetry.lean), theorem prior_gauge, already proves preservation of probability product Haar under T_g.
6. **For an actually supplied Selected**, [Next/MULTISOURCE/GradeHelp.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Next/MULTISOURCE/GradeHelp.lean), lemma Multi.Step.path_gauge, already proves GaugeInvariant of H.rep.eval for all j≤N. [Next/MULTISOURCE/Determined.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Next/MULTISOURCE/Determined.lean), lemma AxisShift.chosen_positive, proves that eval is everywhere positive *conditional on H.Selected*, and positive_kernel shows summed density positive. [RG/History.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean) declares Selected as an unconstructed Prop and provides the integrability contract.
7. [RG/Patch.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Patch.lean) defines the three separate Branches predicates. [Branch/Pick.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Branch/Pick.lean) already proves existence of parameters satisfying all three; our prior P2 cutoff ≤1 SUtwo specialization and cutoff>1 countermodel remain **written/finite**, not newly compiled Lean.
8. Related [rohanarun T03/T04 PRs #10–#13](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pulls) concern curvature propagation, posterior Hessian/covariance and regular tails, not a reason to assert novelty of a basic fixed-tag fraction identity.

## Derivation and exact missing positivity premise

The fixed-k upstream choice_gauge and the noise algebra inside StepData.covary give the **pointwise** equality K_k(T_g U,T_{g_c}V)=K_k(U,V). This is stronger than relying on the tag-summed BlockControl.gauge interface. Gauge invariance of F and prior_gauge permit a measure-preserving change of variables U=T_g U' in I_k; setting φ=1 gives Z_k covariance. If Z_k(V)>0, dividing by equal positive normalizers gives the pushforward posterior identity.

Because each source noise factor is a positive exponential divided by positive penaltyZ, K_k(U,V)>0 exactly when L_k(U)>0, for *every* V. With F≥0, a nonnegative integrable function has positive integral exactly when its positive set has positive measure. This proves the stated iff and independence of V. Integrability of tagged numerator follows from 0≤L_k≤1 (chosen and likelihood_pos), compact-source noise boundedness, and F integrable. A bounded measurable φ adds no issue.

The source's ∑_k L_k(U)=1 and positive summed kernel ensure ∑_k Z_k(V)>0 whenever F is genuinely positive (e.g. supplied Selected). That guarantees **at least one** positive tag normalizer, not logically **every** tag. Pointwise frame fallback assigns zero to ineligible tags (Patch.frameMass), so the individual positivity premise must not be erased by the total tag law. Whether every joint tag has a positive-prior-measure active region under a given source kernel would require a separate explicit support lemma; none is established here. No source-compatible null-support k counterexample was constructed; this is a precise missing premise, not a proven impossibility.

## Decision

**RETIRE P2's generic fixed-tag gauge formalization.** Its substantial algebra is existing upstream Lean (choice_gauge, covary, prior_gauge, path_gauge). The normalized posterior statement is an elementary written conditional corollary; turning it into another formal theorem without a new use or independent proof producer would duplicate source work. The positive-normalizer support predicate is the only distinct residual gate identified here, and it has no physical-separation or contraction leverage by itself. Thus no .lean draft, no PR, no extra job, no source mutation. This does not retire the separately archived sharp SUtwo predictor-cut witness.

**Evidence classification:** existing Lean source statements (not independently replayed); source-aligned written posterior/positivity deduction (UNREVIEWED, UNCOMPILED); no new compiler receipt, no exact finite diagnostic and no source-compatible countermodel generated in this cycle. No physical mixing, H.Selected construction, terminal/stage/reflection/spectral bridge, nor Yang–Mills mass gap.
