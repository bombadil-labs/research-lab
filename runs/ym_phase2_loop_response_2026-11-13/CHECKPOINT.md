# Phase II T03-B — Gauge-invariant joint-orbit leakage and its blind spot

**Date:** 2026-11-13 (one-time research run). **Scope:** physically relevant normalized SU(2) loop response at one actual RG step; no remote writes. **Evidence classes:** exact source-instantiated algebra / standard probability identity / continuous SU(2) comparison law / rational `Q8` finite check / open physical estimate.

## Orientation reset and prior state

1. **Missing YM obligation:** For the *actual selected* nonlinear-frame, shared-tag RG push, derive an estimate on normalized connected correlations of physically separated, gauge-invariant insertion observables with a positive physical separation rate that survives cutoff, volume, branch-mask, footprint and scale changes. In the reverse-kernel covariance decomposition the terminal retained-field term and every fluctuation increment must both be controlled. This run addresses the **one-step, gauge-invariant observable-specific** response, not terminal composition.
2. **Not relevant as evidence:** Groovy identities, CA lifts, noise-only perimeter damping, absolute local activity coefficients, a generic conditional expectation identity, or a finite comparison model. No Groovy exploration was undertaken.
3. **Checkpoints read:** local Phase II kickoff (`/mnt/data/ym_phase2_2026_11_13/PHASE_1_CHECKPOINT.md`, `PHASE_II_PLAN.md`) and 08:00 cumulative overnight ledger; connector-read T03 buffered-posterior, gauge-orbit, terminal covariance, connected-source-bridge, loop-noise records. Prior work already establishes the forest-observation reduction, the reverse-kernel covariance telescope, and source-specific one-step loop-noise moment transfer. Do **not** claim them as new.
4. **Bounded tests chosen:** (i) source-normalized conditional response to observing only a distant *joint cycle block*, with all intervening outputs integrated; (ii) exact continuous SU(2) triple-loop model defeating separate character observables but not joint orbit; (iii) finite rational subgroup/noise tests; (iv) check source footprint and gauge invariance assumptions. No physical numerical extrapolation.
5. **Allocation:** effectively all research on YM source and the resulting gauge-invariant hypothesis; no ECA experiments.

## Source manifest (read only, DEFAULT GitHub connector)

- Construction `yang-mills-group/OpenAI-YM-20261028` at **`3456e5e75cf8d4cd558955a5c7638fba2d68f464`**; `search_commits` returned this as most recent accessible. Exact file blobs: [`YM/RG/Block.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Block.lean) `b5b53828c5fb3fe94e1a69a4b0a24625371290ad`; [`Patch.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Patch.lean) `1ba0ee683120d9355e9501b8139a31e8b8b752b8`; [`History.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean) `33365810cb4e12dac569e2e3b8d5436268614c0f`; [`Activities.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Activities.lean) `68d9b34b5ad48022c1717158da1978f67fffb7c8`; [`PathActions.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/PathActions.lean) `da99ef6eb9a0467e319ea476f6893d64c7b140de`.
- [`Signals.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Extra/MULTISOURCE_TRAJECTORIES/Signals.lean) `b74a5ab3dca8d4d3d81fad80bff1e3c3c04f4bf2`, [`KernelReads.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Extra/MULTISOURCE_TRAJECTORIES/KernelReads.lean) `68ea1ca4b257dbb73ca53a754a759c2e1e52edf8` and `Service.lean` `1f68214a97e7138ab9b89f0ffeb0235819e397b`.
- Research default head returned **`ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6`**, older source records in the repo are individually pinned. Four apparently open research PRs **#10–#13** were returned by a T03-filtered PR search; the task read changes in #11/#12/#13 to avoid rediscovering their posterior curvature, averaged Hessian and direct-vs-buffered controls. A T03-filtered query is not an exhaustive open-PR listing. No write actions.
- Research records: [gauge-orbit response](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/main/auto-research/general/2026-11-11-T03-gauge-orbit-response/README.md), [buffered posterior](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/main/auto-research/general/2026-11-11-T03-buffered-posterior/README.md), [terminal covariance](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/main/auto-research/general/2026-11-11-T03-terminal-covariance/README.md), [connected source](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/main/auto-research/general/2026-11-11-T03-connected-source-bridge/README.md) and [loop-noise transfer](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/main/auto-research/general/2026-11-11-T03-loop-noise-transfer/README.md).

## I. Exact source-normalized **one-step** joint-orbit leakage functional

**Setup and exact source match.** Assume a selected history `H.Selected`, a finite cutoff N, volume p, and a level `0 <= j < N`. Normalize the fine law by `v_{j+1} dμ_{j+1}/Z`, **including all interacting generated terms** from `Rep.eval`. Let `Z_h=(U,t)` be the hidden fine configuration and the *joint* site/bond tags with distribution

`ρ(dU,t)= v_{j+1}(U) StepData.likelihood(U,t) dμ_{j+1}(U)/Z`.

This is normalized because `StepData.chosen = 1` and `History.partition_eq`. Define `Q_e(Z_h)=StepData.prediction(U,t)_e`, and (fundamental SU(2), `κ = β_{j+1}*kernel.penalty >0`)

`kκ(v|q)=zκ^-1 exp[κ Re(v q^-1)]`.

This density is normalized relative to **probability Haar** and strictly positive. Source `StepData.noise` is exactly `∏_e kκ(V_e|Q_e(Z_h))`; the outputs are independent only **conditional on the complete Z_h**, NOT conditional on U without tags and NOT under the posterior. All denominators below exist at finite volume.

Choose disjoint coarse edge sets `A` (local) and `B` (remote, possibly connected and containing multiple based cycles). **Integrate every output outside A∪B**, including any intervening buffer; do not condition on an extensive exterior. For bounded real gauge-invariant `F_A(V_A)` define

`u_A(Z_h) := K_A F_A(Q_A(Z_h)) - Eρ[K_A F_A]`, where
`K_A F_A(Q_A) := ∫ F_A(v_A) ∏_{e∈A} kκ(v_e|Q_e) dH_A(v_A)`.

Let `L_B(η|Z_h) := ∏_{e∈B} kκ(η_e|Q_e(Z_h))` and `p_B(η):=Eρ[L_B(η|Z_h)] >0`.

Then Bayes and conditional output independence give the **exact pointwise conditional projection**

`h_F(η)-E_P F_A = Eρ[u_A L_B(η|Z_h)]/p_B(η)`, where `h_F(η)=E_P[F_A | V_B=η]`.

Define the *annealed joint-orbit leakage* 

`J_P(F_A;B) := ∫ |Eρ[u_A L_B(η|Z_h)]|²/p_B(η) dH_B(η)`.

Exactly (no inequality, finite-dimensional probability):

`J_P(F_A;B)= ||E_P[F_A-E_PF_A | V_B]||²_{L²(P_B)}`.

Hence for any square-integrable **gauge-invariant** remote observable `G_B` supported in B,

`|Cov_P(F_A,G_B)| ≤ sqrt(J_P(F_A;B)) sqrt(Var_P G_B)`.

In fact, `sqrt(J)` is the operator norm of the covariance functional against centered, unit-variance functions in the FULL `σ(V_B)`; for gauge-invariant F and P, the optimizer can be chosen gauge invariant. This is a standard conditional-expectation Hilbert space identity, not a new theorem. Its advantage is avoiding a *supremum over extremely atypical exterior configurations*, without omitting the normalized denominator. Its disadvantage is that bounding `J` at a spatial rate is essentially a physical mixing problem and has not been accomplished.

### Two-replica kernel

For two independent hidden states `z,z'~ρ` define

`Γ_B(z,z')=∫ L_B(η|z) L_B(η|z')/p_B(η) dH_B(η)`.

Then, for real centered `u_A`, **exactly**

`J_P(F_A;B) = E_{ρ⊗ρ}[u_A(z) u_A(z') Γ_B(z,z')]`.

`Γ_B≥0` pointwise, is symmetric, and satisfies `∫ Γ_B(z,z')ρ(dz')=1` for each z. Its integral operator is positive-semidefinite on L²(ρ), since the displayed quadratic form is an integral of squares. It is the Gram/operator product `K_B* K_B` of a Bayes conditional-expectation channel, not a new positive polymer gas and not automatically a spatially local hidden-field interaction. The inverse marginal `1/p_B` is **exactly** where relative normalization reappears; the annealed integral keeps the associated weight instead of replacing it with a worst-case minorization bound.

Markov chain `Z_h → Q_B → V_B` implies, by Jensen/data processing,

`J_P(F_A;B) ≤ Var_ρ(Eρ[u_A | Q_B]) ≤ Var_ρ(u_A)`.

This is a source-matched *reduction* to a prediction-algebra spatial covariance/conditional expectation, not a derived decay rate. The full predictions can read significant fine patches and share site tags, so separated coarse addresses do not imply independence of those predictions. The source's `KernelReads.test` and `pullback` explicitly include every site frame, endpoint and route. The `KernelReads.lean` `Probability` section was empty at this source pin. No mixing estimate is supplied there. The optional `Service.Offers` is a hypothesis, not a closed posterior theorem.

### Gauge-orbit reduction, no hidden-tag gauge assumption

The source's `Signals.total_gauge` and `cumulant_gauge` apply to `Insertions.Symmetric` (smooth gauge-invariant fields); `History.Selected` and the gauge-covariant integrated kernel provide gauge invariance of the coarse marginal P. Thus the conditional expectation `h_F(η)` for **gauge-invariant F_A** is invariant under gauge transformations on B (at least as an L² conditional; finite smooth density gives a canonical version for continuous F). Gauge-fix a forest of the observed graph B. The remaining variables are **joint based-cycle holonomies modulo simultaneous root conjugation**, not independent conjugacy classes of each cycle. No independent transformation law for individual hidden tag choices is assumed. `J` is therefore the L² norm of the projection onto the complete **joint** orbit sigma algebra, not just single Wilson characters.

An important scope restriction: a gauge-fixed based loop may travel a long tree path, even if its original support was sparse. A proposed spatial criterion must charge full graph routes and all predicted fine-read supports. The earlier [gauge-orbit response](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/main/auto-research/general/2026-11-11-T03-gauge-orbit-response/README.md) already established the forest reduction; this run does not claim novelty for it.

## II. A continuous SU(2) **countermodel** to separate-character screening

Take three *edge-disjoint*, based square plaquette loops, two A,B with a **common base vertex** using disjoint coordinate-plane axes in 4D, and a third loop C at arbitrarily large graph separation R. Under product Haar on all links their holonomies `a,b,c∈SU(2)` are independent Haar. The transformations at the A,B base conjugate a,b **simultaneously**; c has its own base conjugation.

Write a=(x_a, **u**), b=(x_b, **v**) as unit quaternions and `x_c=Re c`. Define

`ψ(a,b)=Re(ab)−(Re a)(Re b)=−u·v`.

`ψ` is invariant under simultaneous conjugation of (a,b), but *not* determined by their separate traces. It is bounded by 1. For `0<ε<1`, let

`w(a,b,c)=1+ε ψ(a,b) x_c`.

This is a strictly positive, normalized **gauge-invariant** density (all remaining unused link variables integrate to 1). It contains an **explicit long-range interaction** between B={A,B} and C; it is **not** the selected Yang–Mills `Rep.eval`, does not satisfy its declared local budgets by construction, and is NOT a mass-gap counterexample.

For Haar SU(2) (uniform S³), independent quaternion components have `E u_i=0`, `E u_i²=1/4`. Therefore

`Eψ=0`, `Eψ²=3/16`, `E x_c²=1/4`.

The B marginal remains Haar. Conditional on the *entire joint orbit* (a,b),

`E_w[x_c | a,b]= (ε/4) ψ(a,b)`.

Consequently

`Cov_w(ψ,x_c)=3ε/64` and `J_w(x_c;B)=3ε²/256`, independent of R.

**Stronger screening failure:** Conditional on both *separate conjugacy classes* `(Re a, Re b)`, the directions u and v remain independently rotationally symmetric, so `E[ψ | Re a, Re b]=0`. In fact, the **entire law of c** remains Haar given `(Re a,Re b)`, whereas the joint-orbit conditional mean above is nonzero. Every individual-spin SU(2) character χ_j(a) is a function of `Re a`, and likewise χ_j(b). Thus even the entire algebra of **products of individual-loop characters** misses the retained joint information; one must include mixed words such as `Re(ab)` / spin-network contractions. This is consistent with standard non-Abelian gauge-invariant harmonic analysis, and is a strengthened *continuous-group* illustration of the existing Q8 example, not a novel Yang–Mills theorem.

### The source's exact independent output-noise channel does not add a distance factor

Give the *hidden prediction link configuration* the above gauge-invariant density `w(Q)` and apply the **same normalized independent SU(2) central link-noise kernel** as `StepData.noise`, at any fixed `κ>0`. Write `aκ=I₂(κ)/I₁(κ)∈(0,1)`. Because the three square loops use 12 distinct links and each term of `ψ x_c` is multilinear in each of these links, the output density is exactly

`w_out(V) = 1 + ε aκ^12 ψ(V_A,V_B) x_c(V_C)`.

The 12-power is the TOTAL **perimeter**, not physical separation. For all R (when the loops fit),

`Cov_out(ψ,x_c)=3ε aκ^12/64`,
`J_out(x_c;B)=3ε² aκ^24/256 >0`.

An observation restricted to the two separate loop traces remains completely uninformative about c, but conditioning on the joint conjugacy orbit does not. The model uses the *same final noise channel* as the source but **does not prove that its hidden prediction law can arise from the nonlinear frame/tag RG, nor from a lawful selected history**. Therefore it falsifies gauge-symmetry/character-only/noise-only inference; it does not refute a future estimate exploiting the actual fine action and generated interactions.

### Exact rational checks

Run `python3 check_joint_orbit_leakage.py > checks.json` in this directory. The script exhausts Q8 triples (512) and 72 populated separate-trace / remote-group conditionals, verifies the raw and projected covariances, and checks a positive, normalized *finite-group* central noise channel `kτ(g)=1+τ Re(g)` at `τ=1/2`. Its first-moment eigenvalue is `τ/4=1/8`, and the three-holonomy model has the predicted third power. Four sampled two-replica Markov-normalization identities pass exactly. The continuous SU(2) facts above are separate analytic arguments based on S³ Haar moments and central first-moment convolution; Q8 does NOT establish continuous SU(2) integration or any selected-history law.

With ε=1/2 the checked discrete quantities are `Cov(ψ,x_c)=3/128`, `J=3/1024`, while after finite 3-holonomy channel `J=3/268435456`. These are **not** the numerical values for the physical SU(2) noise at an arbitrary κ; the continuous formulas use `aκ` and 12 link factors.

## III. Source-facing **conditional criterion**, not an estimate

At a fixed finite normalized selected level `j`, choose a real smooth gauge-invariant insertion `F_A` (a supported function/controlled local approximation to one of `Signals.Insertions.field` or its correctly normalized transported ratio), and an observed remote cycle block B. Let `r_j(A,B)=a_j d_j(A,B)` use the source's physical lattice spacing `a_j` and true support distance. A useful **sufficient** condition for all centered remote gauge-invariant `G_B∈L²(P_{j,B})` with unit variance is

`for some μ>0, C_{F_A}<∞ (independent of p,N), every admissible N>=j, p, B disjoint from A:`

`J_{P_{j,N,p}}(F_A;B) ≤ C_{F_A}² exp[-2μ r_j(A,B)]`.

Then the Cauchy–Schwarz identity gives `|Cov(F_A,G_B)|≤C_{F_A}e^{-μr_j(A,B)}||G_B-EG_B||₂`. For the one-step formula using Z_h, let `j<N`. If `F_A` depends on more links after transport, replace A by its ACTUAL charged read support and explicitly account for noncompact/tail approximants; no lemma in the source automatically grants this localization. If B may grow, constants must not hide uncontrolled B footprint/volume dependence. The same µ must survive the required physical scales, phases and limits for a spectral application; this run does not derive that.

**This is equivalent to an L² covariance operator norm over a whole remote gauge-invariant observable algebra**, hence stronger than controlling a few selected Wilson loops; it is not a gratuitously weaker goal. It is, however, *less demanding* than uniform worst-case posterior TV over every exterior background, because intermediate outputs are integrated and the conditional is averaged in the actual B marginal. Avoid saying that it is already proved or genuinely new probability theory.

**Direct candidate proof obligation:** Find a source-derived bound on the prediction-channel leakage `Var_ρ(Eρ[u_A | Q_B])` (or its gauge-invariant joint-orbit projection) with the above physical-rate and support quantifiers. The data-processing inequality then bounds J. The difficulty is entirely in the *interacting joint fine-field/tag law* ρ and complete prediction footprints; `History.Conv` only supplies component budgets and exact push representation, not this normalized dynamical estimate. Neither the independent noise factor nor `Patch.Branches` supplies the required spatial dependence. Need separately control the `P_0` terminal covariance and all multiscale increments, as the existing terminal-covariance record emphasizes. No mass gap or physical decay is established.

## IV. Deliberate falsifications / scope checks

| Candidate inference | Outcome | Reason |
|---|---|---|
| Forest observations screen remote gauge-invariant F | TRUE (prior record) | Root-fixed tree gauge freedom; only when the observed edges form a forest, with remaining edges integrated |
| Separate single-loop SU(2) characters give the complete gauge-invariant exterior information | **FALSE** (this run, continuous proof/Q8 control) | Mixed trace Re(ab) retains relative orientation; all products of characters depend only on individual traces |
| Noise preserves a spatial rate in this countermodel | **FALSE** (this run) | Perimeter eigenfactor aκ^12 leaves an O(1) dependence on separation R |
| L² leakage is small whenever average hidden posterior variance is small | **FALSE** (Phase II kickoff) | A global latent state may become inferable from many outputs while physical correlations remain O(1) |
| `KernelReads.pullback` gives posterior spatial mixing | **NOT SUPPLIED** by source | Read locality and probability independence are distinct; `Probability` section empty at pin |
| This comparison law disproves decay of actual selected YM measure | **NO** | Its long-range coupling is inserted by hand, and it may not satisfy `Lawful`/`Selected` |

## V. Next gate (strictly bounded)

**Primary:** Fix a *source-defined* small spin-network/word-trace observable family with full edge read footprints and transported-load normalization; derive `u_A(Z_h)=K_A F_A` exactly, with edge repetitions and shared frame tags checked. Then determine whether the **actual fine law** plus source budgets yields even a polynomial/off-diagonal bound on `Var_ρ(E[u_A|Q_B])`, or state a precise missing estimate/obstruction. If an only-if criterion merely restates physical mixing, archive it as a reformulation rather than claiming a new theorem.

**Adversarial condition:** Check any proposed *annealed* estimate against the continuous three-loop comparator and against the Phase II global-hidden-sign test. Do not conflate an auxiliary finite-volume Poincaré estimate (PRs #11/#12) with a physical time/spectral gap. Take the separate multiscale worker's terminal-covariance outcome as an independent obligation.

**Review/PR:** This record is a research checkpoint with an exact algebraic criterion and a non-novel but sharpened continuous SU(2) negative control. **No PR recommended from this single run.** Source application and continuous analytic proof have not been Lean formalized or independently reviewed. No selected-history existence or physical mass gap proof.
