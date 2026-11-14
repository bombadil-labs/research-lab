# Yang–Mills Frontier Night Lab — 08:00 ET, 13 November 2026

## Status and orientation

**A new finite-stage, source-matched *written* quasilocality statement for the entire reference-plus-regular action, valid in arbitrary flagged backgrounds, is proposed below.** It is a finite-difference rather than Hessian estimate; no globally all-good assumption, small-noise hypothesis, `History.Selected` existence, or derivative of branch masks is needed. We also obtain an exact **two-link posterior likelihood-ratio covariance** identity for the true RG push, which identifies what is missing. Neither result is a physical correlation decay theorem. **Not Lean-formalized or independently reviewed.** Computational controls exercise geometry and abstract finite-difference algebra, not the full nonlinear RG.

Orientation reset: the actual mass-gap-facing obligation remains physical-separation decay of normalized gauge-invariant connected correlations with uniform cutoff/period/stage estimates. The 07:00 note gave a local threshold-jump gate on a selected representation. The 06:00 and earlier notes established absolute connected-support prices but not *relative* mixing of the signed exact-cover gas. Rather than optimizing the noise floor or running more ECA sweeps, this pass asks whether the *smooth regular sector* is already quasilocal **even away from all-good configurations**, and exactly what dependence is left in the gas/hidden posterior. This allocates all research effort to the actual Yang–Mills source; Groovy supplies only the heuristic “follow the retained dependency, not the eliminated context.”

## Verified GitHub state (default `mcp__GitHub__` connector; read-only)

- Actual construction: [`yang-mills-group/OpenAI-YM-20261028`, `3456e5e75cf8d4cd558955a5c7638fba2d68f464`](https://github.com/yang-mills-group/OpenAI-YM-20261028/commit/3456e5e75cf8d4cd558955a5c7638fba2d68f464), unchanged and no open PRs.
- Research: [`rohanarun/yang-mills-mass-gap-auto-research`, `3e4346626680f8ef782d0e2daca99056428d9c7d`](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/commit/3e4346626680f8ef782d0e2daca99056428d9c7d), unchanged; `search_prs` surfaced PRs #4–#9; explicit `get_pr_info` checks confirm #4, #6, and #9 are **open** as of this audit. The previous 07:00 ledger was imprecise when it said there were no research PRs. PR #6 corrects old upstream-producer claims; #9's curvature route is restricted to strong coupling.
- Groovy: [`bombadil-labs/groovy-commutator`, `b7dae73753ae4910f5373422d4dd76635c24e6bc`](https://github.com/bombadil-labs/groovy-commutator/commit/b7dae73753ae4910f5373422d4dd76635c24e6bc), unchanged; several research PRs. No Groovy result was used as evidence.

Actual upstream definitions inspected: [`YM/RG/PathActions.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/PathActions.lean) (`Slot.length/stencil`, `Atom.budget/placed`, `Clip`, `Bounds`, `kept`, `clipped`, `principal`, `inChannels`); [`YM/RG/Activities.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Activities.lean) (`RegularFamily`, `ForcedFamily`, `EBound`, `KBound`, `admissible`, `gas`); [`YM/RG/Masks.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Masks.lean) (`flags`, `masked`, `inspected`, `UsesFinal.allReads`, `BudgetPoint.mass`); [`YM/Corona/Fit.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Corona/Fit.lean) (`extent`); [`YM/RG/History.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean) (`Rep.exponent/eval`, `Lawful`, `Conv`, `Selected`); [`YM/RG/Block.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Block.lean) (actual `noise`, `density`, `push`, tags). The existing [connected-source bridge audit](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/3e4346626680f8ef782d0e2daca99056428d9c7d/auto-research/general/2026-11-11-T03-connected-source-bridge/README.md) already proved an abstract marked-coefficient decay lemma in Lean; our candidate is a distinct *unmarked full reference+regular finite-difference statement* and should not be advertised as a new general method in mathematical physics.

## 1. New written candidate: arbitrary-background mixed finite-difference locality of the entire `Rep` action

Let `R : Rep G n` be any fundamental SU(2) stage, with `R.Lawful σ_p C Λ δ w` and `R.p.supportExponent=σ_E>0`, `R.p.B=B>0`, `R.p.threshold=t∈(0,1]`, clip relaxation `r_c>0`, and arbitrary real beta `β`. Put

`T(V) := R.path.inChannels R.clip R.p R.beta V + R.activities.additive R.p V`.

For two different positively oriented lattice links `e,f`, define their separation `d(e,f)` as the minimum lattice max-distance between their endpoint vertices. Let `Δ_eΔ_f T(V)` denote the four-corner alternating sum obtained by replacing the two links independently with arbitrary other SU(2) elements (with every remaining link unchanged). No smoothness or compatible gauge choice for these replacements is assumed.

Define `D_B=4B+2`, `h=ceil(r_c log(2/t))+2`, and a finite, **volume-independent** shell majorant

`S4(a)=2*sum_{r=0}^infinity (2r+1)^4 exp(-a*r)` for a>0.

**Written bound, for d(e,f)>=2:**

```
|Δ_eΔ_f T(V)| <= A_path * exp(-σ_p d(e,f)/4)
                   + A_E * exp(-σ_E d(e,f)/(2 D_B)),

A_path = S4(σ_p/2) * exp(σ_p h) *
         (8 * 6 * |β| * C^2 + 16 * Λ + 96 * |β| * C),
A_E = 4 * δ * exp(σ_E*(2B+2)/D_B) * S4(σ_E/(2D_B)).
```

The displayed path constant uses the expected nonnegative budgets `C,Λ` (the source's `SumBudget` ensures they are nonnegative); replace by absolute values if transcribing to a more permissive abstract statement. Accordingly, at any *fixed* stage the rate `μ=min(σ_p/4, σ_E/(2(4B+2)))` is positive. In a `History.Selected`, the stage's `Conv.band` yields a uniform bound on |β| across cutoff and period, so constants can be selected independent of these quantities **at fixed stage m**. The constants and physical rate are **not controlled uniformly across m**. The 4-dimensional shell majorant is deliberately loose.

### Derivation: finite cylinders, no derivative across masks

**General cylinder lemma (elementary).** Suppose `f_{x,i}(V)` has read footprint within lattice radius `L_i+h` of site `x`, `|f_{x,i}|≤M b_i`, and `sum_i b_i exp(σ L_i)≤Q` uniformly in x, with b_i≥0, σ>0. If the two changed links are not both in the read footprint, the mixed difference vanishes *exactly*. Otherwise `L_i+h>=max(d(x,e),d(x,f))`. By the triangle inequality, `d(x,e)+d(x,f)>=d(e,f)`, so

`L_i>= d(e,f)/4 + d(x,e)/2 - h`.

Using the four-value bound `|Δ_eΔ_f f|≤4M b_i`, weighted summability, and `sum_x exp(-σ*d(x,e)/2)≤S4(σ/2)`,

```
|Δ_eΔ_f sum_{x,i} f_{x,i}|
 <= 4 M Q exp(σ h) S4(σ/2) exp(-σ*d(e,f)/4).
```

This argument tolerates **arbitrary discontinuities** within the finite read footprint and applies uniformly to the finite torus. It is not a Dobrushin/mixing theorem.

**`kept` masks are actually finite-range.** In the source, `kept c t x V` checks every plaquette p against `t exp(separation(x,p.1)/c.relaxation)`. But every SU(2) plaquette has `chord≤2`. If its anchor is farther than `r_c log(2/t)` from x, that inequality is automatically satisfied. Thus this apparently global predicate reads only plaquettes with anchors within `H=ceil(r_c log(2/t))` from x, i.e. link variables in radius `H+1`. No uniform-in-stage H is asserted; it can grow as t shrinks.

**Quadratic rows.** Expanding `||ell(V,p)||²/2` as an absolutely convergent double sum over weighted transported slots, each pair term is bounded by `2 |r_i r_j|`, because each `Slot.eval` has norm ≤2. It reads within radius `L_i+L_j+h` of the plaquette base point, even after multiplication by `1_kept`. The row budget per one of six plaquette orientations is `sum_i |r_i| exp(σ_p L_i)≤C`, so the double budget is `≤C²`. The cylinder lemma gives the `8*6*|β|C²` term. `clipped` faces have exactly local support and make **zero** two-link mixed difference for `d(e,f)>=2`.

**Masked atoms.** `Atom.placed` is the unmasked k-linear transported curvature product times an indicator of `Healthy` on its footprint. `Slot.stencil` and `Atom.footprint`, together with `Masks.inspected`, show an atom of total length L reads within radius `L+2` of its placement site, including all flag tests. Its absolute value is bounded by `2^k magnitude` globally. The weighted budgets give contributions `16Λ` for the two-leg terms and `32|β|C+64|β|C` for cubic and quartic terms. With `h>=2`, the same cylinder lemma applies. The signed-channel average is by lattice isometries and does not enlarge the bound.

**Regular masked activities.** For an address with support P, anchor o∈P, and coefficient `b_i`, `E_i` is `LocalOn P`, the mask reads only `inspected(P)⊂halo_1(P)`, and `|masked E_i|≤b_i` on all configurations (zero off the good region). A nonzero two-link mixed difference requires P to come within one lattice step of *both* changed links. Choose `y_e,y_f∈P` witnessing this. With `N_i=coverNumber_B(P)`, the actual source theorem `Corona.extent` gives

`D_B N_i + 2B + 2 >= d(e,f)` and `D_B N_i + 2B + 2 >= d(o,e)`.

Hence

`exp(-σ_E N_i) <= exp(σ_E(2B+2)/D_B) exp[-σ_E(d(e,f)+d(o,e))/(2D_B)]`.

The `EBound` per-anchor sum `sum_{i:anchor_i=o} b_i exp(σ_E N_i)≤δ` and the torus shell sum give `A_E`, including the four-value bound. This is a **new extension relative to the earlier all-good Hessian audit**: nothing requires the ambient configuration or any of its four corners to be all-good.

**Audit caveats.** This is a complete written reduction through the inspected source definitions, but not a compiled Lean theorem. A trusted proof should formalize (i) every cylinder's read footprint including flag halo, (ii) torus shell count, (iii) double-series expansion and signed pull invariance, and (iv) `Corona.extent` application. We have not independently verified those four steps with Lean in this environment. The constants may be very inefficient; a sharp rate is *not* the point. The statement concerns a denotational representation *satisfying* `Lawful`, not the existence of a `Selected` history.

## 2. Exact identity: the remaining nonlocality is the normalized gas/hidden posterior

If a selected history exists, write its positive coarse density as `v(V)=exp(c-T(V))*G(V)` with `G(V)=activities.gas(V)>0`. For each two-link four-corner contrast,

`Δ_eΔ_f log v = -Δ_eΔ_f T + Δ_eΔ_f log G`.

The above gives a uniform finite-stage exponential bound on the **difference** between the mixed log responses of `G` and `v`. Thus they share or fail source-scale pointwise mixed-response locality together, up to a controlled exponential remainder. This does **not** bound either one individually; it isolates the exact-cover logarithm as the remaining potential source of long-range pointwise effective interaction.

**Two-block extension.** Because the estimate holds for arbitrary backgrounds, telescope over changes in disjoint link sets A and B: if their minimum endpoint separation is R≥2, then `|Δ_AΔ_B T|≤|A| |B| (A_path exp(-σ_p R/4)+A_E exp(-σ_E R/(2D_B)))`. The product of sizes is explicit and may diverge for macroscopic physical loops as the mesh shrinks. This is useful for finite local link regions; it is **not** a Wilson-loop covariance estimate and does not automatically preserve gauge covariance of individual link replacements.

Crucially, the true output push supplies a second exact identity. Let `Z=(U, all site tags, all bond tags)` be the complete hidden state under the unnormalized fine input and branch likelihood, and let `π_V` be its posterior given every output link V. For distinct links e,f, change only those outputs. Define bounded **positive** output-link likelihood ratios

`R_e(Z)=kκ(V'_e Q_e(Z)^(-1))/kκ(V_e Q_e(Z)^(-1))`, similarly `R_f`.

Then (no branch derivatives, no independence of hidden sites or tags):

```
v(V^{ef}) v(V) / [v(V^e) v(V^f)]
  = E_{π_V}(R_e R_f) / [E_{π_V}R_e * E_{π_V}R_f]
  = 1 + Cov_{π_V}(R_e,R_f) / [E_{π_V}R_e * E_{π_V}R_f].
```

Therefore

`Δ_eΔ_f log G = Δ_eΔ_f T + log(1 + Covπ(R_e,R_f)/(Eπ R_e Eπ R_f))`.

Although each ratio comes from a single observed output-link factor, its predictor Q_e can read an extended region of the hidden fine field; “output-link factor” must not be mistaken for a local hidden-state observable. This finite-contrast exact equation links the **actual interacting hidden-posterior covariance** directly to the only unresolved effective-action component, with no smoothness across masks. It is an algebraic observation compatible with earlier posterior score-response work, not an achieved spatial bound. Bounds on R_e from the central output noise yield magnitude control but **no dependence on d(e,f)**. The posterior covariance is exactly what we still lack.

### Interface jump corollary (conditional, not a spatial mixing theorem)

Along a one-link path crossing a regular isolated plaquette-threshold interface (other flags held fixed, and a one-sided limit of each represented term), the pushed `log v` is continuous. Hence the one-sided jump of `log G` equals the jump of T (the 07:00 boundary matching identity). Since the mixed finite-difference estimate holds for **every** background, changing a remote link f changes the size of this jump by at most `A_path e^{-σ_p d/4}+A_E e^{-σ_E d/(2D_B)}`. The necessary compensating **discontinuity** in the forced gas is quasilocal, even when an extensive flagged background exists. It does **not** follow that the continuous *within-stratum* variation of `log G` is quasilocal. The previous long-corridor normalization counterexample remains an obstruction.

One-sided limits need a monotone one-link threshold path with other flag tests not simultaneously changing and the source's dominated series plus `Regular.smooth` near the good side. We have not formalized all of these side conditions. In particular, no globally smooth forced coefficient is inferred—the 07:00 continuity no-go survives.

## 3. Why this does not settle the physical problem

1. The estimate is for mixed **single-link contrasts of a represented unnormalized action**, not for gauge-invariant Wilson-loop connected correlations under the normalized measure. Even short-range local potentials can support long-range correlations at low temperature through phase coexistence. This is standard statistical-mechanics context, not a new Yang–Mills insight.
2. The forced exact-cover gas is signed and contains ratios that can amplify exponentially small long bridges; there is no verified uniform bound for the **relative logarithm** in extensive backgrounds. The finite-difference decomposition does not bypass this.
3. The rate `min(σ_p/4, σ_E/(2D_B))` and prefactors depend on the RG stage. They are not a cutoff-independent **physical** mass rate as stage spacing varies.
4. There is no verified `History.Selected` instance, no actual normalized retained-posterior mixing estimate, no proved spectral support and no mass-gap proof.
5. The result is an elementary weighted-cylinder application to new source-specific terms; no claim of mathematical novelty or formal certification. Earlier source papers and the connected-source audit already contain related coefficient localization ideas.

**Next (09:00 final synthesis, not more searching):** rank all overnight claims by evidence and actual utility, mark exactly which are conditional/abstract/finite control, and recommend one narrow formalization target and one physical-facing proof obligation. Ensure the two distinct gaps (quasilocality of log G and mixing of normalized retained law) stay separate. Nothing was pushed, edited or posted remotely.

## 4. Finite reproducibility controls

`verify_finite_difference_locality.py` is a standalone Python3 program with exact rational Boolean-cylinder controls, four-dimensional torus face/edge geometry, inspected-support halo tests, center-link flag masks and local `kept` tests, volume-independent shell estimates, and an exact posterior cross-ratio identity for a simple two-observation common-hidden-spin channel. The `verification.json` records all checks. The toy channel has ratio exactly `289/64` and covariance `225/289` at r=3/5, giving a nonzero mixed log response for arbitrarily separated output labels (not a gauge-invariant selected Yang–Mills input). The code passed. **It does not test arbitrary SU(2) path atoms or the full `History.Selected` construction; source application remains a written proof candidate.**
