# Cumulative overnight Yang–Mills research ledger (through 07:00 ET, 2026-11-13)

**Mission:** find rigorous source-matched support for cutoff/volume/scale-uniform decay of physically separated, normalized gauge-invariant connected correlations in the actual selected SU(2) RG hierarchy, ultimately a mass gap. **Status: missing physical dynamical estimate, no selected-history construction, no gap proof.** This ledger distinguishes algebraic/conditional tools from physical estimates and points to reproducible dated local records. All upstream research was read-only using the DEFAULT `mcp__GitHub__` connector.

**Source pins (verified 2026-11-13):** [upstream `3456e5e`](https://github.com/yang-mills-group/OpenAI-YM-20261028/commit/3456e5e75cf8d4cd558955a5c7638fba2d68f464), [research `3e43466`](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/commit/3e4346626680f8ef782d0e2daca99056428d9c7d), [Groovy `b7dae73`](https://github.com/bombadil-labs/groovy-commutator/commit/b7dae73753ae4910f5373422d4dd76635c24e6bc). The original Yang–Mills construction has not been shown to instantiate `History.Selected`. No upstream/research open PRs; Groovy has research PRs but this run made no CA claims.

## Sequence, outcomes, and falsifiers

| Pass | Actual source-matched result | Negative limitation | Local record |
|---|---|---|---|
| Initial / midnight | Hidden tag/prediction collar separation conditional on the complete fine field; conditional score-Hessian identity for the actual pushed density; regular good-sector derivative decay; tentative reference path Hessian bound | Fine-field posterior still interacting; strict all-good not physical; high-noise tag-Dobrushin sufficient criterion necessarily fails at fine stages | `/mnt/data/ym_night_2026-11-13_0000/MERGED_HANDOFF.md`; `/mnt/data/ym_night_lab_2026_11_13/RESEARCH.md` |
| 03:33 | Actual positive one-link noise lower density forces *extensive* flags at any fixed level, large volume; central plaquette witness | Globally no-flags sector exponentially unlikely in thermodynamic volume, even though good-sector Hessian bounds can be true | `/mnt/data/ym_night_2026-11-13_0333/RESEARCH.md` |
| 03:57 | Exact-cover anchored bound `|gas(V)|≤w(1+w)^(|flags|-1)` for nonempty flags; exponential absolute crossing support price via `Corona.extent`; central-link source parameter gate | Positive/signed exact-cover models with tiny long bridge have arbitrarily large relative log cross interaction in extensive flag background; abstract control not complete `Selected` | `/mnt/data/ym_night_2026-11-13_0357/RESEARCH.md` |
| 05:07 | Two isolated central-defect pointwise density factorization conditional on Selected; annealed fixed-inventory flag-cost under actual normalized noise | Relative sparse defect result does not extend to extensive flags. Fully normalized abstract toy can have exponential *unconditional* covariance even with O(1) worst-case conditional log interaction | `/mnt/data/ym_night_2026-11-13_0507/RESEARCH.md` |
| 06:00 | 24-chord star / read-14 concentration `P(Y⊆flags)≤(1−ρ24)^(|Y|/14)` for any fixed Y under actual normalized push; double-priced expectation of individual forced coefficients | Rate `γ24` astronomically weak, under `t≤1` cannot beat contour entropy, and tends to 0 at fine stages because threshold→0. No physical covariance | `/mnt/data/ym_night_2026-11-13_0600/RESEARCH.md` |
| **07:00 (current)** | One-link all-output log-chord Lipschitz + geodesic log-semiconvex; exact 14-site threshold interface. Conditional Selected exact-cover interface identity `G(t+)=exp[T(t+)−T(t)]`, sharpened gate `J≥log(1/w)+σ−13log(1+w e^(−σ))`; mandatory discontinuity of some forced K at boundary; candidate lower budget certificate for J from clip, kept, atoms and regular covers | All are necessary representation feasibility constraints, **not** an annealed spatial mixing estimate. No Lean proof; no Selected existence. Source `PathData.Bounds` permits C to vary and clip.direct to shrink, so no global stage feasibility proof | `/mnt/data/ym_night_2026-11-13_0700/RESEARCH.md`, `verify_interface.py`, `verification.json` |

## Shared mathematical vocabulary

- `S_m(V)=Rep.path.inChannels + Rep.activities.additive` is the selected reference-plus-regular action; `G_m(V)=Rep.activities.gas` is a **signed exact-cover** sum, not an optional-subfamily polymer gas with a unit term on bad flags.
- The *actual output density* is `v_m(V)=exp(v·#sites−S_m(V)) G_m(V)` and, if Selected, also the push through `StepData` from a positive finer measure. It is strictly positive and smooth. The hidden tags are shared between predicted edges but **conditional output link noises** are independent given the complete fine field and tags.
- `κ_m=β_f·kernel.penalty` is the output-noise concentration. It is not a spatial mixing rate and grows with the running coupling.
- `B_m=ceil[(log hatBeta_m)^2]`, `threshold_m=hatBeta_m^(−1/2) monitor_m`, `monitor_m=exp[(log log hatBeta_m)^2]`; `w_m=exp[−monitor_m^(1/5)]`, `δ_m=hatBeta_m^(−11/10)`; selected scalar β lies in `[hatBeta/2,2hatBeta]`.
- `σ_m=stage.supportExponent>0` prices connected cover supports, with monotonicity required by source `Fits`.

## Explicit non-claims

No mass gap, no physical spectral support theorem, no cutoff/volume/stage-uniform gauge-invariant connected-correlation decay, no verified selected history, no remote writes, no claim that a source-matched finite algebraic identity is new mathematics. Finite exact/Monte Carlo-style quaternion controls are falsifiers for written statements, not proof certification. Need independent review and a Lean formalization before any public theorem claim.

## Next priorities

1. Independently audit 07:00 candidate source-budget lower bound for the one-link action jump (especially first-leg terminal-face placement count, signs of kept changes, and `E` loss via `Corona.extent`). Decide whether specific feasible stage parameters can satisfy the strengthened interface gate; do not infer existence from a necessary gate alone.
2. Most important: return to **mixed normalized responses** across distant physical Wilson regions under typical extensive flags. Find an estimate that survives retained fine-posterior correlations and exact-cover normalization with the actual `Selected` law, or explicitly isolate the missing hypothesis. Avoid optimizing weak universal output noise minorization.
3. If a clean result is worth formalization, start from global log-chord Lipschitz + 14-flag interface and absolute `K_total` series; this is a sharply scoped Lean task.
4. Last scheduled wake should stop experimenting and synthesize soberly, keeping algebraic, conditional, toy, and physical results separate.


## 08:00 additional audit (2026-11-13)

Source-derived **written candidate**: arbitrary-background two-link mixed finite-difference locality of `T=Rep.path.inChannels+Rep.activities.additive` from `PathData.Bounds`, `Masks.inspected`, `EBound` and `Corona.extent`; rate `min(σ_path/4,σ_support/[2(4B+2)])` in lattice separation. No global Healthy assumption. Source-level finite cylinder proof; not Lean checked. Independently, exact two-link posterior likelihood-ratio covariance cross ratio identifies surviving nonlocal `Δlog G` after subtracting T. The compensating interface jump in log G is quasilocal, but **not** its continuous within-sector log interaction. Toy positive mixture has rational cross ratio 289/64 independent of geometric distance. Verified finite test script and notebook in `/mnt/data/ym_night_2026-11-13_0800`. No physical correlation decay or mass gap; two gaps remain: relative forced-gas/posterior mixing and normalized physical correlations. Fresh default connector PR query returned research PRs #4–#9; preceding broad 'no PRs' statement should not be repeated. No remote writes.
