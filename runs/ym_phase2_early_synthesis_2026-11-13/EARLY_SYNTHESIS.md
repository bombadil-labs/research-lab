# Yang–Mills Phase II — early cross-thread synthesis

**Date:** 2026-11-13 Eastern  
**Trigger:** One-time synthesis started manually before its 22:19 ET slot; the scheduler returned an *inline run in the current conversation*.  
**Source control:** No remote mutation.  
**Provenance:** This report combines three completed independent research threads, with the fourth Forced Gas Red Team status noted separately. It is not an independent verification of their mathematical proofs.  
**Model caveat:** The task was executed inline in this conversation after manual `run_now`. The scheduled job's manually selected model/effort is not verified as the runtime for this inline execution.

## 0. Sources, pins, and evidence

- Upstream construction: [`yang-mills-group/OpenAI-YM-20261028`, pinned revision `3456e5e75cf8d4cd558955a5c7638fba2d68f464`](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464).
- Research repository: [`rohanarun/yang-mills-mass-gap-auto-research`](https://github.com/rohanarun/yang-mills-mass-gap-auto-research), base revision reported by worker `ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6`.
- Source definitions inspected: `YM/RG/{Block,History,PathActions,Activities,Masks,ActivityBounds}.lean`, `YM/Next/UV_STRESS/{Influence,Insides}.lean` as reported by multiscale worker, and research records T03-B, T03-C, T04.
- At synthesis read time, GitHub open PR search returned **#10, #11, #12, #13**; earlier #4–#9 were reported merged by the locality worker.
- PR #13 already proves a **written** source-matched direct regular-activity mixed finite-difference tail, plus a conditional perturbation comparison which retains the reference action and signed forced gas. It is not Lean-formalized.
- PR #12 already records an exact averaged posterior covariance identity and shows why average matrix positivity is insufficient to infer a spectral gap.

Evidence taxonomy: *exact standard identity*, *source-matched written argument*, *Lean proof existing upstream or checked abstract lemma*, *finite toy diagnostic*, *unproved dynamical hypothesis*.

## 1. Cross-track findings

### A. Gauge-invariant loop response — completed

For normalized finite coarse law P, a local gauge-invariant F_A and remote observed block B, set

J_P(F_A; B) = E_P | E_P(F_A | V_B) - E_P F_A |².

By conditional expectation and Cauchy–Schwarz,
|Cov_P(F_A,G_B)| ≤ sqrt(J_P(F_A;B)) sqrt(Var_P(G_B)).
More strongly, for real centered observables with finite variance,
sqrt(J_P(F_A;B)) = sup_{G_B measurable, E G_B=0, Var(G_B)≤1} |Cov_P(F_A,G_B)|.
That is an **exact Hilbert-space equivalence**, not a newly proved dynamical estimate. Under gauge invariance the conditional response factors through *joint loop orbits*, rather than individual loop traces.

The worker’s continuous SU(2) comparator w(a,b,c)=1+epsilon ψ(a,b) Re(c), with ψ=Re(ab)-Re(a)Re(b), has vanishing conditional prediction from the two separate traces but nonvanishing remote covariance 3 epsilon/64 when the *joint orbit* is observed. Noise changes the prefactor (for three disjoint plaquettes) by [I_2(kappa)/I_1(kappa)]^12: a perimeter factor, not a separation rate. Exact Q8 diagnostics support the algebra. **Comparator has an explicit long-range interaction; it is not the selected Yang–Mills law.**

Missing source estimate: physical-distance decay of J for the actual selected law and an observable class capable of supplying the eventual spectral dense family. Neither forest gauge fixing nor bounded noise supplies it.

### B. Multiscale RG transport — completed

Upstream `YM/Next/UV_STRESS/Influence.lean` already has a forward geometric dependence-cone bound (`travel_shadow`, `squeezed_steps`, etc.). This controls a coarse observable pulled back through the *forward* blocking channel. In contrast, the actual normalized physical insertion recursion uses a **reverse posterior** Q_j conditioned on coarse fields and weighted by the full interacting density. Forward geometric locality is not an estimate on the reverse posterior.

The already-known exact decomposition must retain both terms:
Cov_{P_N}(F,G) = Cov_{P_0}(f_0,g_0) + Σ_{j=0}^{N-1} E_{P_j} Δ_j.
The level-zero endpoint P_0 has growing volume and full generated interactions; it is not a scalar and not assumed to be bare Wilson.

A 64-level exact rational toy model retained covariance bounded below despite each step using local positive noise. Another finite-range family had a lattice exponential rate at each refinement but physical rate tending to zero. These are falsifiers for generic proof shortcuts, not Yang–Mills counterexamples.

Potential *conditional* budget:
|E Δ_j| ≤ C_{F,G} a_j^alpha e^{-m(d-h_j)_+}
with alpha>0, one m>0 in physical units, and uniformly controlled effective halos h_j, plus an independent endpoint estimate with the same m. **The source does not currently supply these hypotheses.**

### C. Reference-plus-regular finite-difference locality — completed

The written candidate at fixed stage controls
T(V)=R.path.inChannels(V)+R.activities.additive(V)
in arbitrary flagged configurations:
|Δ_e Δ_f T(V)| ≤ A_p e^{-σ D/4} + A_E e^{-η D/[2(4B+2)]}.
The audit found no definite counterexample; 14,000 finite geometry inequalities and 500 discontinuous-cylinder checks passed. However, the candidate is **not source-instantiated in Lean**. Pending checks include signed-pull link mapping, winding reads, quadratic-row double-series rearrangement, and concrete `inspected(P)`/`Corona.extent` witnesses. Constants depend on stage, and shrinkage of the flag threshold can make prefactors enormous.

The abstract weighted-cylinder/connected-cover mechanism was already known. **PR #13 already records the regular additive-sector mixed-difference result.** Consequently the contribution should be a Lean formalization or carefully delimited *path-sector extension*, not a fresh broad PR claiming novelty for regular-sector locality. Proposed disposition: **NARROW/HOLD, no new PR**.

### D. Signed forced-gas normalization — status at early synthesis

The Forced Gas Red Team had not yet reported a completed run at the initial check. Its preliminary exact rational fixtures were available locally, but were not used as independently reviewed conclusions. Earlier overnight work established absolute support prices and countermodels where small bridge activities produce order-one logarithmic ratios when local exact-cover denominators are similarly tiny. The exact relative/normalized estimate remains missing.

Any later completed record should be incorporated on its own evidence terms; do not count preliminary script output as a Yang–Mills theorem.

## 2. Synthesis: the fundamental gap between the available lemmas and physics

The four directions illuminate different operators:

1. `Block.noise` factors over output links conditionally on the entire hidden fine field and shared site/bond tags.
2. `Rep.path.inChannels` + `Activities.additive` has a plausible source-matched quasilocal direct interaction structure.
3. `Activities.gas` is a signed exact-cover sum with normalization-sensitive relative responses.
4. The reverse posterior and the terminal interacting endpoint can retain nonlocal correlations after a geometrically local forward transition.

None of (1)–(3) alone implies (4) decays. Indeed, even proving quasilocality of the entire effective action would not, without a mixing/uniqueness assumption and proof, imply physical clustering.

A mathematically appropriate *interface* is the gauge-invariant joint-orbit leakage norm J. But a bound on J at all required physical distances is essentially a form of the desired spatial mixing statement: it must be **derived** from the actual selected measure, not installed as a hypothesis and marketed as progress.

The multiscale extension needs one positive physical decay rate that survives cutoff and volume limits and controls both endpoint covariance and every stage increment, as stated in T03/T04. Noise spectral eigenvalues and geometric forward support cones do not provide that rate.

## 3. Next discriminating experiments, ranked

1. **Actual joint-loop reverse-posterior test (research, priority 1):** choose one source-defined transported *joint word-trace* or spin-network observable; explicitly list all fine-field/tag/loop connector reads, conditional law, joint orbit, and physical block separation. Derive or falsify a local approximation for `Q_j f` with a quantitative error under the *selected* law. If only an arbitrary law proves an identity, report no rate. Check against existing T03 gauge-orbit record.
2. **Normalized reference-plus-forced cavity (research, priority 2):** can one prove a relative cavity/influence estimate on the selected measure (or a truly sufficient probability-weighted replacement) using actual source hypotheses? Force the proof to handle extensive flags, signs, small denominators, and physical-scale uniformity. Compare the red-team outcome before proceeding.
3. **Formalize already-written regular sector (PR track, priority 3):** avoid duplication of PR #13. Implement `inspected` footprint + connected-cover source witnesses in Lean and inspect whether a source-instantiated `additive` mixed-difference lemma follows without new assumptions. If so, attach as scoped evidence/update in a future authorized contribution. Then separately address `PathActions` quadratic row and signed channels.
4. **Spectral/dense-family bridge (priority 4):** trace the chosen observable family through the actual `Insertions.ratios` normalization and `EveryPhase.Decay` spectral criterion. State quantifiers for uniform positive rate, physical time, volume p, cutoff N, and selected phase. Stop whenever one link is a conjectural mixing bound.

## 4. PR decision

**No broad new PR now. NARROW/HOLD.**

- #13 already provides written regular-sector direct tails, so the candidate overlap must be resolved before claiming novelty.
- A worthwhile next contribution would be a real source-level Lean proof of that corollary, a correctly scoped *new* `PathActions` extension, or a rigorous source-backed counterexample exposing a genuinely absent assumption.
- A conditional covariance identity, finite comparator, or conjectural mixing norm is not a standalone physical progress PR.
- Nothing in these research records is a mass-gap proof or a physical connected-correlation decay theorem.

## 5. Reproduction and limits

See the already-generated, verified worker files:
- `/mnt/data/ym_phase2_loop_response_2026-11-13/CHECKPOINT.md`
- `/mnt/data/ym_phase2_multiscale_2026-11-13_2022/RESEARCH_CHECKPOINT.md`
- `/mnt/data/ym_phase2_locality_audit_2026-11-13/PR_READINESS_AUDIT.md`

Those worker records contain scripts, checksums and nuanced evidence statements. The synthesis was prepared from those records plus read-only GitHub connector retrieval, not by rerunning all source-specific experiments. No local Lean recompilation or independent proof review was performed in this synthesis.
