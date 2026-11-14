# Yang–Mills-first Phase II research plan
**Started:** Friday 2026-11-13, evening Eastern. **Mode:** read-only default `mcp__GitHub__` connector; local files permitted; no remote mutation. **No overnight scheduled run requested or created.**

## Reset and scope
The desired missing estimate is **scale/volume/cutoff-controlled physical separation decay for connected gauge-invariant observables under the normalized actual `History.Selected` SU(2) hierarchy**, sufficient to bridge the spectral heat-pairing target. This is not a request to prove Groovy or to optimize ECA experiments. Spend 75–85% of research time on the Yang–Mills source, estimates and falsification; a Groovy analogy is admissible only when converted to a checkable YM hypothesis. First read the cumulative 08:00 ledger and final synthesis, then inspect current source. Distinguish a source-exact identity from an unproved source-application candidate, finite toy control and physical dynamical estimate.

### Current source pins/read receipts
- Construction source pinned: [`yang-mills-group/OpenAI-YM-20261028@3456e5e`](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464). Fetched `YM/RG/Block.lean`, `Activities.lean`, `PathActions.lean`, `History.lean`, `Patch.lean`, `Masks.lean`, `ActivityBounds.lean` using **default GitHub connector**, this session.
- Research default branch fetched: [`T03-terminal-covariance`](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/main/auto-research/general/2026-11-11-T03-terminal-covariance/README.md), [`T03-gauge-orbit-response`](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/main/auto-research/general/2026-11-11-T03-gauge-orbit-response/README.md), [`T03-buffered-posterior`](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/main/auto-research/general/2026-11-11-T03-buffered-posterior/README.md), [`T03-connected-source-bridge`](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/main/auto-research/general/2026-11-11-T03-connected-source-bridge/README.md), and [`T03 plan`](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/main/auto-research/tracks/T03-infrared-estimates.md). Current result search exposed commit `ff784a0` for repository files; this is not a verified full default-branch head pin.
- Overnight cumulative ledger and final synthesis read locally at `/mnt/data/ym_night_2026-11-13_0800/CUMULATIVE_LEDGER.md` and `/mnt/data/ym_night_final_2026-11-13/FINAL_SYNTHESIS.md`.
- `groovy-commutator` is a heuristic input only; no need to browse its CA results before a specific source-facing test exists.

## Stage A — source/dynamical target and falsification (underway)
**Source:** `StepData.density` integrates joint site/bond tags, conditional noise is product over coarse links; `History.Selected.steps` requires exact push equality; `Rep.eval = exp(exponent) × Activities.gas`; gas is a **signed exact-cover**, not optional polymer gas; reference `PathData.inChannels` includes transported atoms, kept mask and row terms. Gauge-invariant forest observations are independent of physical gauge-invariant observables, but joint cycle-orbit data remain potentially correlated.

**Exact normalized identity already in repository** (given `Selected` and integrability): set normalized reverse kernel `Q_j(V,dU)=k_j(U,V)v_{j+1}(U)dμ_{j+1}/v_j(V)` and properly rescaled insertions `f_j=Q_j f_{j+1}`. Then
`Cov_{P_N}(F,G)=Cov_{P_0}(f_0,g_0)+Σ_{j=0}^{N-1} E_{P_j}[Q_j(f_{j+1}g_{j+1})-Q_j f_{j+1} Q_j g_{j+1}]`.
Both terminal and increment terms need source-derived spatial control, with correct observable transport and physical units. Existing repository work already states this; no novelty claim.

**Rejected naive hypothesis:** `E_{V~P} |Cov_{π_V}(R_e,R_f)|` being small, by itself, implies physical correlation decay. This is false without control of retained conditional means. Exact toy falsifier below.

**Revised candidate target (research proposal, NOT proven):** Choose a source-defined class of finite Wilson/character insertions `F_A,G_B` and a gauge-invariant observation σ-algebra represented by *joint* exterior loop orbits (not independent loop traces). Show, with `R=d_phys(A,B)` and all cutoffs N and volumes p,
```
|Cov_{P_0}(f_{A,0},f_{B,0})| ≤ C_{A,B} exp(-m R),
Σ_j |E_{P_j} Δ_j(A,B)| ≤ C'_{A,B} exp(-m R),
```
for a **single positive** rate `m` in physical units on a relevant dense class after limit/reconstruction. Constants may depend on states according to the spectral criterion, but not have forbidden cutoff/volume divergence. This is deliberately a decomposed *proof obligation*, not a result or an independent estimate. If no derivation supplies it, identify the missing lemma rather than assume it.

### Gate A1 — actual observable
Trace `Insertions.ratios`, `Signals.total_step`, `Ride.bump`, `EveryPhase.Decay.inverse_square`, `Vacuum` and the selected phase to the chosen gauge-invariant observable. Record `a_j^{-D_s}` engineering normalization and source-defined support under transport. **Failure**: a link-level likelihood ratio called a physical correlator, or nonlocal gauge-fixed loop support ignored.

### Gate A2 — gauge-invariant projection
Test representation/projected Wilson loops and *joint* SU(2) conjugacy orbits, including noncommuting loops. `Q8` is an allowed finite **falsifier** only. **Failure**: projection is merely gauge redundancy elimination, with surviving long-range loop covariance and no dynamical contraction. Do not confuse this with the original Yang–Mills law.

### Gate A3 — scale composition
Extract `a_m`, `L_m`, transported supports, row/atom budgets, and summability of the full terminal+increment decomposition. **Failure**: a stagewise constant `C_m` or rate `μ_m` has no uniform physical meaning, or a proposed contraction merely assumes the gap.

### Gate A4 — normalized cavity branch
Optional, bounded trial: split bad-background cavity denominators at an explicit threshold and use actual law for a tail estimate. Verify the source's signed exact-cover normalization and avoid circularity. Stop if only noise minorization is available (prior pass already showed it insufficient).

## Stage B — local theorem / possible PR, independent from physical program
Target the source-specific written candidate:
`|Δ_eΔ_f T(U)| ≤ A_p e^{-σ_p R/4} + A_E e^{-σ_E R/[2(4B+2)]}` where `T=path.inChannels+activities.additive`, for all coarse configurations, including extensive flags, at fixed selected stage.

Audit in order: (1) effective `kept` read radius using chord≤2 and actual `c.relaxation`, `threshold`; (2) signed whole-action pull; (3) transported row double-summation and absolute convergence; (4) actual atomic `Slot.stencil`, repeated/winding visits and torus distance; (5) `UsesFinal.allReads` with `inspected` extra halo; (6) `EBound` anchor/shell multiplicity; (7) volume/cutoff/stage quantifiers. Attempt an actual Lean source instantiation, or narrow the claim. Existing checked abstract cover decay is not novelty by itself.

**PR decision** after adversarial audit: submit only if correct, source-instantiated, nonduplicative and useful. Otherwise narrow or archive. **No PR opened or remote writes authorized by this phase kickoff.**

## Finite counterexample executed in this first session
File `check_posterior_vs_physical.py`; `python check_posterior_vs_physical.py > verification.json` (executed successfully). Toy: uniform latent H∈{−1,+1}, independent outputs X_i with P(X_i=H|H)=9/10. Then `Cov(X_1,X_2)=16/25`, **independent of** `n≥2`, but `E[Var(H|X_1,...,X_n)]` decreases to zero (1.10274855×10^-6 at n=24). All expectations calculated using exact Python `Fraction` and binomial multiplicity, with assertions. This is NOT gauge-invariant SU(2), not a selected YM history, and does not show that the proper source likelihood-ratio covariance alone has this value. It falsifies the generic inference from small averaged hidden-state uncertainty to decay of observed correlations; retained term cannot be omitted.

## Next discriminating task
Read the actual `Signals` and `EveryPhase` insertions/reconstruction definitions, choose one **exact** source observable family, and write a two-column dependency proof: source-established input versus missing physical estimate. Run one non-Abelian joint-loop test only if it targets a gap not already addressed by the research repo's 2026-11-11 gauge-orbit calculation. Reevaluate PR candidate source footprint alongside, rather than expanding the toy zoo.

## Evidence grade
- **Lean-checked already elsewhere:** abstract connected-cover decay, upstream branch producer proof (read repository receipts; not rerun here).
- **Source exact, not novel:** kernel factorization and terminal covariance identity, gauge-orbit forest reduction as reported in research repository.
- **New in this session:** plan and an exact rational toy falsifier of a naive sufficient condition.
- **Written proof candidate:** arbitrary-background `T` mixed finite-difference locality (overnight); not reverified or Lean formalized in this session.
- **Still missing:** any **physical Yang–Mills** spatial decay or mass-gap estimate; selected history existence.
