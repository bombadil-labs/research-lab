# Yang–Mills Frontier Night Lab — Final synthesis

**Friday, November 13, 2026, 9 a.m. Eastern.** Read-only research. Scope: the actual four-dimensional SU(2) renormalization-group construction in [`yang-mills-group/OpenAI-YM-20261028`](https://github.com/yang-mills-group/OpenAI-YM-20261028), source pin [`3456e5e75cf8d4cd558955a5c7638fba2d68f464`](https://github.com/yang-mills-group/OpenAI-YM-20261028/commit/3456e5e75cf8d4cd558955a5c7638fba2d68f464). Research ledger pin [`rohanarun/yang-mills-mass-gap-auto-research@3e43466`](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/commit/3e4346626680f8ef782d0e2daca99056428d9c7d). Groovy pin [`bombadil-labs/groovy-commutator@b7dae73`](https://github.com/bombadil-labs/groovy-commutator/commit/b7dae73753ae4910f5373422d4dd76635c24e6bc). These were the latest commits returned by the default GitHub connector in this final pass; no remote writes were made.

## Executive conclusion

**No Yang–Mills mass gap, no cutoff-/volume-/stage-uniform spatial clustering estimate, no constructed `History.Selected` instance, and no spectral-gap theorem were obtained.** This is not a near-proof whose last constants need cleaning up.

The useful accomplishment is a sharper anatomy of the obstruction, built from actual source definitions rather than cellular-automaton analogies:

1. The one-step SU(2) output channel supplies *exact finite-change posterior covariance identities* and strong local smoothness/positivity. Neither creates distance decay on its own.
2. The **reference action plus regular correction** appears quasilocal in *mixed finite differences even in arbitrarily flagged backgrounds*, with finite-stage exponentially decaying bounds derived from the source's weighted path and support budgets. This is a **written proof candidate, not a Lean theorem**.
3. The **forced sector** is not an ordinary optional-polymer gas. It is a signed **exact-cover sum**, and dividing an exponentially small crossing contribution by tiny cavity weights may restore an order-one distant influence. This is not just theoretical handwaving: exact rational finite countermodels exhibit the failure.
4. The actual normalized output law makes globally all-good fields exponentially rare at fixed level in growing volume, yet it supplies explicit, albeit extremely weak, probability costs for prescribed flagged site sets. Those costs deteriorate toward fine scales and cannot by themselves beat contour entropy.
5. The final physical problem remains **normalized retained dependence**: control a gauge-invariant connected covariance under the genuinely interacting selected law, uniformly in physical separation, cutoff, period, and relevant scales, and then establish the spectral bridge.

The load-bearing tension: *locality of individual effective-action coefficients or finite differences does not imply clustering of the normalized physical measure*. A different tension survives too: worst-case conditional log interactions can fail to decay, while annealed connected correlations of the same abstract model still decay exponentially. Neither point should be flattened away.

## Evidence discipline

- **Exact algebraic identity:** follows from finite product measures and positivity; can be checked directly, but may be standard mathematics rather than novel Yang–Mills structure.
- **Source-matched written deduction:** hypotheses and constants mapped to upstream Lean declarations; computational controls passed, but a full Lean formalization and independent mathematical review are absent.
- **Conditional-on-Selected statement:** uses a `History.Selected` representation as a hypothesis. We have not constructed such a history or audited every global dependency.
- **Finite/toy countermodel:** an exact rational or enumerated example that falsifies a tempting inference under stated weaker premises, *not* a counterexample to the selected Yang–Mills history.
- **Physical theorem:** **none**. This category requires actual normalized gauge-invariant decay and scale/continuum/spectral control, not just a local kernel inequality.

## Result 1 — exact posterior-response dictionary (high reusable value, not itself decay)

For distinct observed coarse links e and f, let `Z` be the entire hidden fine field and all site/bond tags under its posterior `π_V` given the complete observed coarse field V. Change the observed e and f links separately, and define the positive likelihood ratios

`R_e(Z)=k_κ(V'_e Q_e(Z)^(-1))/k_κ(V_e Q_e(Z)^(-1))`, and similarly `R_f`.

The actual product output channel gives the finite-change identity

\[
\frac{v(V^{ef})v(V)}{v(V^e)v(V^f)}
=\frac{\mathbb E_{\pi_V}[R_eR_f]}{\mathbb E_{\pi_V}[R_e] \mathbb E_{\pi_V}[R_f]}
=1+\frac{\operatorname{Cov}_{\pi_V}(R_e,R_f)}{\mathbb E_{\pi_V}[R_e]\mathbb E_{\pi_V}[R_f]}.
\]

An infinitesimal form gives the off-diagonal score–Hessian covariance identity. This avoids differentiating potentially discontinuous minimizing frames or configuration-dependent masks: differentiation/change affects only the *observed output links*, not the hidden variables. **But** the predictors `Q_e(Z)` may have extended fine-field read footprints. The covariance of those hidden predictions, not the independent output noise, is exactly the missing spatial estimate.

Supporting first-pass result: for vertex-disjoint observed-loop neighborhoods, tag/prediction independence holds **conditional on the complete fine field** after eliminating unused tags; unconditional dependence of that fine field remains. The fundamental loop-noise eigenvalue `I_2(κ)/I_1(κ)` supplies perimeter attenuation, not spatial clustering.

References: [`Block.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Block.lean), [`History.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean), local `00:00` and `08:00` records.

## Result 2 — arbitrary-background quasilocal finite differences of T (strongest new candidate)

Write the selected *reference-plus-regular* component as

`T(V)=Rep.path.inChannels(V)+Rep.activities.additive(V)`.

The `08:00` written source audit proposes, when the underlying stage satisfies the stipulated `PathData.Bounds`, `EBound`, support and mask axioms, for changes to two links e and f at lattice separation `R`:

\[
|\Delta_e\Delta_f T(V)|\le A_p e^{-\sigma_p R/4}
 +A_Ee^{-\sigma_E R/[2(4B+2)]}.
\]

It applies at **arbitrary flagged backgrounds**, not only the globally all-good region. The derivation uses: effective finite range of `kept` (because SU(2) chord ≤2); exponentially weighted transported slots and homogeneous path atoms; one-step flag-read enlargement `Masks.inspected`; and `Corona.extent` to convert connected-cover price into a distance bound. The constants are independent of the lattice period and cutoff at a **fixed stage**, but depend on stage parameters and can be terrible. A two-block telescoping extension costs `|A|·|B|` and should not be mistaken for a macroscopic Wilson-loop bound.

**Evidence:** detailed written cylinder/weighted-sum argument, source pins, local geometry/rational checks (rerun successfully). **Not verified:** full Lean proof of read footprints, shifted signed channels, absolute infinite-series exchange, shell bounds, and all edge cases. In particular this is **not** a bound on `Δ_eΔ_f log v`, because

\[
\Delta_e\Delta_f\log v =-\Delta_e\Delta_f T+\Delta_e\Delta_f\log G.
\]

The uncontrolled `log G` is the remaining pointwise effective-action term. Even if controlled, quasilocality of an action does not by itself give decay of normalized correlations.

References: [`PathActions.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/PathActions.lean), [`Masks.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Masks.lean), [`Activities.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Activities.lean), [`Corona/Fit.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Corona/Fit.lean).

## Result 3 — the all-good strategy fails for a source-based reason

The complete hidden posterior may be dependent, but each coarse output link is conditionally an independent translated central SU(2) noise factor given the hidden fields and tags. Its conditional density, *even after observing every other output link*, retains a positive Haar lower bound `q_κ=e^{-2κ}/Z_κ`.

Choose a positive density of vertex-disjoint plaquettes with private links. A fixed threshold `t≤1` gives a strictly positive lower probability `c_κ=q_κ h_bad(t)` that a selected plaquette is bad, regardless of the hidden input. This yields the source-matched upper bound (for period side n divisible by four)

\[
\Pr(\text{no flagged sites})\le (1-c_\kappa)^{n^4/4}.
\]

There is also an exponential lower-tail control on the number of flags. **Thus the global all-good sector is exponentially rare in large volume at each fixed stage.** A proof built solely on the smooth all-good stratum cannot simply claim that bad configurations are negligible; they are extensive, albeit possibly sparse. This does **not** forbid a dilute-defect contour expansion, but requires one to count localized defects in the *normalized* law.

The generic tag-only high-noise Dobrushin criterion examined at kickoff also cannot hold uniformly toward fine stages because the source's running inverse coupling grows. This rules out that particular shortcut, not physical mixing itself.

Record: `03:33`, with source [`Block.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Block.lean).

## Result 4 — signed exact-cover normalization is the central structural obstacle

Source `Activities.admissible` selects disjoint nonempty forced addresses whose inventories cover *exactly* the flagged set. There is **no optional empty-family unit term on a nonempty flag set**. The coefficients can be signed, while a Selected representation would require only the *total gas* to be positive.

The source `KBound` implies a written anchored **absolute upper** bound, for nonempty flag set `F`:

\[
|G(V)|\le w(1+w)^{|F|-1}.
\]

`Corona.extent` also supplies exponential suppression of individual long crossing supports. These are legitimate size estimates, but neither bounds a *relative* log ratio because local exact-cover partition weights can be much smaller still. The source-shaped rational countermodel places an exponentially tiny long bridge over still tinier local covers; the relative log interaction can grow with distance. A stronger corridor countermodel has a fixed `log 2` remote endpoint interaction, with bounded individual flag-toggle ratios, even though its bridge activity falls exponentially in length. Realizable four-dimensional SU(2) **flag geometries** were enumerated for the latter; the forced coefficients remain **abstract source-shaped controls**, not a full `Valid` or `Selected` history.

A crucial counterweight: after normalizing the *full abstract binary-flag law* in that corridor model, the **unconditional endpoint covariance decays exponentially**. Hence failure of uniform worst-case cavity mixing is **not** a theorem that annealed physical correlations must fail to decay. This is the strongest reason to investigate probability-weighted cavity or direct hidden-posterior estimates rather than insisting every possible background has a nice relative ratio.

The separate source's `VACUUM_NORMALIZATION/Gas.lean` uses a different optional-family partition mechanism; its deletion/omission bounds must **not** be imported into the exact-cover gas without proving their hypotheses transfer.

Records: `03:57`, `05:07`; sources [`Activities.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Activities.lean), [`ActivityBounds.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/ActivityBounds.lean).

## Result 5 — a real but weak annealed inventory price

The 24 plaquettes touching a coarse lattice site use 56 positive links and 33 vertices. The finite geometry audit found a 32-edge tree plus **24 independent chord links**, one per plaquette. Conditional on hidden fields/tags and the tree links, one can force all 24 plaquettes good by choosing each chord in an appropriate Haar ball. The local-good probability is bounded below by

`ρ24(κ,t)=(e^{-2κ} h(t))^24`, where `h(t)=Haar{g∈SU(2): chord(g)<t}`.

Each independent coarse link is read by exactly **14 site-flag indicators** in the periodic 4D geometry. Applying the established read-k/Finner inequality gives, for every fixed (nonadaptively chosen) site set Y,

\[
\Pr_\nu(Y\subseteq\mathrm{flags}) \le (1-\rho_{24})^{|Y|/14}.
\]

Therefore a forced activity with inventory `I_i`, nominal bound `b_i`, and the source's connected-support price has an additional annealed inventory exponent `γ24=-log(1−ρ24)/14`:

`E_ν|K_i|≤b_i exp(-γ24 |I_i|)`.

The step combines source geometry, conditional output-link independence, and an **established** external concentration theorem (Gavinsky–Lovett–Saks–Srinivasan, *A Tail Bound for Read-k Families of Functions*, 2015, https://doi.org/10.1002/rsa.20532); the concentration theorem itself is not new. The result is about *individual coefficients and joint flag occurrences*, not connected physical correlations.

**Fatal for this route as a scale-uniform proof:** even its best universal `t≤1` rate is extraordinarily small (`γ24≤~7×10^{-19}`), cannot beat elementary connected-path entropy, and deteriorates toward fine stages because the source threshold tends to zero (as κ also grows). Algebraic improvement from 56-link/625-site packing was impressive numerically but not physically decisive. Further optimization of the universal noise floor is not a high-value research task.

Record: `06:00`; reference [`History.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean).

## Result 6 — conditional sparse-defect relative decoupling and a new feasibility gate

For two isolated, finite, widely separated central-link defects, localizing eligible forced addresses yields exact multiplication of short-cover subseries. `KBound` bounds the long-address error exponentially in separation. Conditional on an *actual Selected* history, the one-link noise ratio supplies a positive denominator at each isolated defect, yielding a **pointwise relative density-factorization candidate** with stage-dependent constants independent of period/cutoff. This does not extend to an extensive flagged background; the corridor countermodel specifically blocks that inference.

A different one-link center-field probe gives a **necessary construction inequality** under `History.Selected`. One `-I` link has six bad plaquettes, fourteen flagged sites, vanishing regular and transported-curvature contributions, and reference action `12 β_c ℓ t`. Combining output-noise oscillation and the absolute exact-cover ceiling yields

\[
2\lambda\beta_f \ge 12\beta_c\ell t +\log(1/w)-13\log(1+w).
\]

A sharper boundary probe crosses a strict flag threshold. The *full pushed density* is positive and continuous, while the clipped/masked reference action and exact-cover gas can jump. Their jumps must cancel. Writing `J=T_t−T_{t+}`, a necessary source-matched interface bound is

\[
J\ge \log(1/w)+\sigma-13\log(1+w e^{-\sigma}),
\]

conditional on the proposed one-sided limits and a Selected representation. Countable absolute summability also implies that **not every forced coefficient can extend continuously through this boundary**: some discontinuity is needed to reconcile the zero permitted forced activity exactly at the unflagged threshold with a positive gas immediately beyond it. That is *allowed* by the source (measurability, not continuity), not an upstream contradiction or physical phase transition. A candidate lower certificate for J in terms of clipping/kept/atom/regular parameters was written but its placement counts, signs and constants need an independent Lean audit. These gates are necessary, **not sufficient**, for a chosen history, and neither yields physical clustering.

Records: `03:57`, `05:07`, `07:00`; sources [`History.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean) and [`PathActions.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/PathActions.lean).

## What was tried and did not work

| Tempting shortcut | Why it fails / what was actually established |
| --- | --- |
| Treat output SU(2) noise as spatial mixing | It is independent only conditional on complete hidden fields/tags. Hidden predictions retain correlations; `I_2/I_1` controls perimeter, not separation. |
| Prove everything on globally all-good fields | That event has exponentially vanishing probability at fixed stage as volume grows. |
| Apply tag-only high-noise Dobrushin criterion uniformly | Its sufficient condition necessarily fails at sufficiently fine running-coupling levels. |
| Use `KBound` to control `log gas` | Only absolute coefficients are small. Relative normalization can amplify tiny bridges; exact-cover corridor falsifiers. |
| Import unrestricted vacuum gas deletion theorem | Its optional unit-term gas is not the selected signed exact-cover object. |
| Convert read-14 local-good probability into Peierls bound | The universal exponent cannot beat path entropy and vanishes at fine scales. |
| Generalize isolated-defect factorization to dense flag backgrounds | Extensive-background cavity denominators can be tiny; rational finite counterexample. |
| Infer physical clustering from finite-difference quasilocality of T | The normalized forced sector and possible collective ordering remain; stages/physical distances uncontrolled. |
| Treat abstract numerical controls as YM simulation/proof | Scripts check finite geometry, source-shaped algebra or hidden-variable toys, not a fully selected history or continuum observable. |

## Which findings may be worth formalizing?

**Narrow formalization target (best bounded next action):** Formalize the `08:00` arbitrary-background mixed finite-difference bound for `T` in Lean, beginning with the generic weighted-cylinder lemma and verified read-footprint inclusions. Independently formalize the simple posterior finite-change cross-ratio identity in the actual kernel; keep that an isolated lemma rather than calling it physical decay. The finite-difference source proof has four named audit points: `Masks.inspected` halo, winding/signed path pulls, infinite-series exchange, and torus-shell price. If any fails, correct the claim rather than adjusting rhetoric.

**Physical-facing next obligation (do not confuse with formalization):** Work with *actual gauge-invariant observables* and a normalized Selected law, not abstract flags. Establish either a probability-weighted posterior response / cavity mixing estimate that handles typical extensive flags, or a direct selected-law bound of the form

\[
\operatorname{Cov}_{\nu_{m,N,p}}(W_A,W_B)
\quad\text{small as physical dist}(A,B)\to\infty,
\]

with constants consistent through `N`, `p`, and `m` and through the continuum/spectral reconstruction. One possible *intermediate* target is a suitable selected-law **annealed** bound on normalized hidden likelihood-ratio covariance, conditional on a fixed physical annular setup. Such a bound still requires a separate implication to Wilson-loop/gauge-invariant connected correlations and the gap. Clearly state the needed bridge before computing it. The selected history's existence is itself a separate unclosed assumption.

**Two falsification gates to run before a new major program:** (i) identify precisely where a candidate relative cavity inequality uses positivity of individual K coefficients or a unit term absent from `Activities.gas`; (ii) build an explicit volume/stage-parameter ledger showing whether any claimed positive physical rate survives `t_m→0`, `κ_m↑`, enlarging loop footprints and the coarse-to-continuum scaling.

**On Groovy:** no new YM theorem came from the cellular-automaton commutator. Its practical value this night was methodological: distinguish an operation that eliminates context from the *retained relationships* that still transmit dependence. That led us to ask about posterior and normalization, but it is not a mathematical transfer theorem. No CA sweep was performed. The previously mentioned `(D,E,I)` and asymptotic closure analogies remain heuristics only.

## Final source and review status

- Default GitHub connector final query: upstream pin `3456e5e`; research `3e43466`; Groovy `b7dae73`; upstream open PR search returned none, research returned **open #4–#9**, including [#6 branch proof correction](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/6) and [#9 strong-coupling curvature limit](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/9). The earlier overnight statement “no research PRs” was inaccurate and is superseded. #6 explains that upstream already supplies `Branches` proofs; the remaining issue is physical estimates, not nonexistent branch producers. #9 does not provide a weak-coupling physical gap.
- Six independently replayed local verification scripts (`03:33`, `03:57`, `05:07`, `06:00`, `07:00`, `08:00`) exited successfully at final synthesis. They validate **their own stated finite checks**, not the full source-matched mathematical claims.
- No newly proved `History.Selected`, no Lean-formalized overnight theorem, no peer review, no source modifications, no pushed branches, PRs, issues, comments or other remote writes.
- All research material, including original checkpoints, scripts, JSON controls and this report, is bundled in `RESEARCH_PACKET.zip` with a SHA-256 manifest and replay log.

**Final assessment:** An unusually productive *obstruction audit* with some reusable rigorous algebra and worthwhile candidate source lemmas, not a substantive reduction of the Millennium Prize gap to a solved estimate. The most valuable shift is away from treating local coefficient suppression as proof of physical independence, toward the exact retained-posterior and signed normalization problem where the difficulty actually resides.
