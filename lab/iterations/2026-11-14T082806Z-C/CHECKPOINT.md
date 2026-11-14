# C / source-to-reverse connected-score transport — 2026-11-14

**Outcome: NARROW, source-matched written bridge, no physical separation estimate, no Lean replay, no PR.** First bounded C unit. This is an exact identity for the finite selected-law representation *conditional on a supplied* `H.Selected` history, not a construction of that history. The actual next dynamical estimate remains missing.

## 0. Reset, quantifiers, falsifier

Target: for a gauge-invariant reflected/adjointed physical pair of insertions at physical separation d, establish uniform-in-cutoff N, volume p, stage j/selected phase normalized connected covariance with one positive *physical* rate, retaining terminal `P_0` and all scale increments, then a physical-time/reconstruction bridge. Neither the current source lemmas nor the research archive supplies this estimate.

Fix G=SU(2), one history H and hypothesis `H.Selected`, arbitrary N,p, stage 0<=j<N, its finite coarse side c=S.side(j,p) and fine side f=S.side(j+1,p), actual full positive `v_{j+1}=(H.rep N p (j+1)).eval` and `v_j`. Pick two source-defined smooth gauge-invariant **bounded Wilson word traces** at fine cutoff N, one for each distant closed loop i,k, with `Insertions.field` from trace of `Signals.along` and `load i=load k=0` (dimensionless Wilson words). The identities below also allow arbitrary nonnegative marker loads d_i,d_k with the EXACT source scaling, but a nontrivial renormalized field-strength limit is not established by choosing a load.

**One test:** Can the actual `Signals` two-marker *normalized* connected response be differentiated under one remote coarse-link perturbation and expressed exactly in terms of a source score that retains the full shared-tag posterior, including a pre-existing fine connected response? Failure if the engineering normalization, conditional density denominator, shared tags, branch discontinuities, two-source product, or composite source covariance cannot be reconciled. Success is only an exact bridge, **not** spatial smallness.

The preceding Phase III single-link local joint-law Gram and m/M formulas, T03 engineering-corrected reverse kernel, T03 covariance telescope, and UVStress forward support cones are existing prior work. No rederivation of their decay consequences is claimed.

## 1. Provenance, source reads and overlap

Upstream `yang-mills-group/OpenAI-YM-20261028` HEAD **identical** to historical commit `3456e5e75cf8d4cd558955a5c7638fba2d68f464` via compare of that SHA against main (0 ahead/0 behind). Source blobs read:

- `YM/RG/Block.lean`: `b5b53828c5fb3fe94e1a69a4b0a24625371290ad` — `StepData.likelihood`, `prediction`, `noise`, `density`, `chosen`, `density_total`.
- `YM/RG/History.lean`: `33365810cb4e12dac569e2e3b8d5436268614c0f` — `Transfer`, `Selected.steps`, `partition_eq`, `Conv.band`, `Rep.eval`.
- `YM/Extra/MULTISOURCE_TRAJECTORIES/Signals.lean`: `b74a5ab3dca8d4d3d81fad80bff1e3c3c04f4bf2` — `source`, `total_step`, `vac_pos`, `vac_eq`, `ratios`, `compound_eq`, `cumulant_gauge`.
- `YM/Extra/MULTISOURCE_TRAJECTORIES/Block.lean`: `7d84df86a4ee16bcd40762e36734fae64515b0a2` — smooth extended positive kernel and exact `extended_push`.
- `YM/Overlay/Engine.lean`: `775ee053f3f5f76adef991ba760f552c0cef1b26` — `Ride.bump`, marker load factors.
- `YM/Lattice/Scale.lean`: `4efad799c5afc57f59cda001d6708a6f88de80df` — `a_step`, physical spacing, growing coarsest volume.
- `YM/Extra/MULTISOURCE_TRAJECTORIES/KernelReads.lean`: `68ea1ca4b257dbb73ca53a754a759c2e1e52edf8` — `test`, `pullback`, full route and shared tag reads; `Probability` block has no proof producer.
- `YM/Next/UV_STRESS/Insides.lean`: `09262e4f30631cbd4815295f7a2212fcea20a4ff` — `through` and `back_product` are **fine-to-coarse law's forward observable pullback**, NOT reverse posterior support estimates.
- `YM/Next/UV_STRESS/Influence.lean`: `3e3c59609751583eba977e38d2c92abe49896387` — existing forward `squeezed_steps` and `avoids_edges`.
- `YM/EveryPhase/Decay.lean`: `777e82419b45d309700109dce01bc3cb790d29c8` — source heat pairing has inverse-square rate, **not exponential**.
- `YM/EveryPhase/Vacuum.lean`: `389ffb8306de90675b05ce0632d27e8917722779` — zero-energy projection/unique vacuum is not a positive spectral gap.
- `YM/RG/PathActions.lean`: `da99ef6eb9a0467e319ea476f6893d64c7b140de` — exact source long-path reads and masked terms.

Research `rohanarun/yang-mills-mass-gap-auto-research` main was **identical** to historical `ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6`. Read T03 terminal covariance, connected-source bridge, buffered-posterior and gauge-orbit response, plus T04 limits-and-scales. Open related PRs remain #10–#13. T03 already states `f_s,j=a_j^{-D_s}r_s,j=Q_j f_s,j+1` and the *averaged* covariance telescope; the connected-source bridge already states the static two-marker connected coefficient. The new scoped point here is an **explicit source-specialized pointwise two-mode score-derivative decomposition**, not a claimed novel probabilistic calculus theorem.

Canonical upstream URL prefix: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/
Research comparison: https://github.com/rohanarun/yang-mills-mass-gap-auto-research/tree/ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6/auto-research/general/

## 2. Complete actual reverse step and score (written source application)

For the output of stage j, let `S=H.levels.clock.op j p`, `beta=H.beta N p (j+1)`, `lambda=S.kernel.penalty` and `kappa=beta*lambda`. For SU(2), with the real scalar quaternion dot product, one link's noise is
`k(v|q)=exp(kappa*(v·q))/Z_SU2(kappa)` (the constant `exp(-kappa)` is absorbed by the source `penaltyZ`). For the **entire** tag state `t=(siteTags,bondTags)`, `L(U,t)=S.likelihood U t`, and `Q_e(U,t)=S.prediction U t e`.

For every fixed coarse configuration V, the joint fine-field/tag reverse posterior is

`Pi_V(dU,t)=v_(j+1)(U)*L(U,t)*prod_e k(V_e|Q_e(U,t))*prior_f(dU) / v_j(V)`.

`H.Selected.steps`, `Signals.vac_eq` and `StepData.chosen` make `Pi_V` a normalized positive finite-volume law. It contains the **complete** generated density, the single shared site-tag draw at a vertex, conditional bond choices, and all branch decisions; no independent flags or standalone tag marginals. Its U-marginal is the earlier T03 reverse kernel `Q_j(V,dU)`.

Let V(t) vary **only** coarse link b by a differentiable SU(2) path, with all other links fixed; hold N,p,j,beta and both fine observables fixed. The real *augmented* score is

`S_b(U,tags) = d/dt log k(V_b(t)|Q_b(U,tags)) = kappa * (dot V_b(t) · Q_b(U,tags))`.

Here `dot V_b` is the path tangent; the notation `t` for path time is distinct from the tag variable. Differentiating the positive normalized numerator and denominator yields, for each bounded fine observable `F(U)`,

`d/dt Q_j(F)(V(t)) = Cov_(Pi_V(t))(F(U),S_b(U,tags))`.          (1)

The score already includes conditional normalization; there is no derivative of the source's discontinuous minimizer or flag selector with respect to the **coarse output** V. Compact finite product Haar, finite tag family, bounded F and smooth output noise justify dominated differentiation for fixed N,p,j. Equation (1) is a written source-matched conditional-score identity, not a new Lean theorem.

## 3. The physically normalized two-marker bridge

Set `r_s,j = Signals.total(s,j)/Signals.vacuum(j)`, `D_s=sum_(i in s) load(i)`, and `f_s,j=a_j^(-D_s)*r_s,j`. `Signals.total_step`, `Ride.bump` and `Scale.a_step` give `f_s,j=Q_j f_s,j+1`, with `f_s,N=prod_(i in s) F_i`. This holds for a **product mode**, not merely separate singleton modes.

For two distinct markers i,k, define the **corrected two-marker connected coefficient**
`c_j(V) = f_ik,j(V) - f_i,j(V)*f_k,j(V) = a_j^(-(d_i+d_k))*Signals.cumulant(j,{i,k})(V)`.
By the pointwise tower property, writing `F=f_i,j+1(U)`, `G=f_k,j+1(U)`, `H=c_(j+1)(U)`, we obtain

`c_j(V) = Q_j H(V) + Cov_(Q_j(V))(F,G)`.                   (2)

This is the exact **pointwise** transport of the two-marker connected response; the `Q_j H` term is pre-existing connected structure at the finer level, not removable by independent output noise. At the bare finest endpoint `c_N=0`, but at intermediate levels `c_(j+1)` need not vanish.

Combining (1) and (2) gives the central identity:

`d/dt c_j(V(t)) = Cov_(Pi_V(t))(H,S_b) + Cum3_(Pi_V(t))(F,G,S_b)`,   (3)

where `Cum3(F,G,S) = E[(F-EF)*(G-EG)*(S-ES)]` is the bilinear complex third mixed cumulant (no automatic adjoint). Equivalently,

`d/dt c_j = Cov_Pi(f_ik,j+1,S_b) - Q_jG*Cov_Pi(F,S_b) - Q_jF*Cov_Pi(G,S_b)`.

**Proof:** expand (2) with `f_ik,j+1=H+FG`, apply (1) three times to `Q_j(H+FG)-Q_jF Q_jG`, and group the terms. All `F,G,H` depend only on fine U, not on current coarse V; thus no omitted explicit derivative. For a reflected physical pair, specify an adjoint marker `G=conj(F_reflected)` *before* applying this bilinear formula; no OS positivity or time transfer is assumed.

This exposes a specific next producer rather than a generic `Q_j`-mixing axiom: **a distance-sensitive bound on TWO posterior objects, the score covariance of already-transported connected data and the three-way connected score cumulant of the individual transported modes**. The first vanishes at j=N-1 but reappears at lower levels.

### A limited sourced bound and its exact nonconclusion

If final fine insertions satisfy `|F_i|<=B_i`, `|F_k|<=B_k`, all stagewise conditional expectations obey `|f_i|<=B_i`, `|f_k|<=B_k`, `|f_ik|<=B_i B_k`. For a unit-speed quaternion path, `|S_b|<=kappa`. Applying complex Cauchy–Schwarz to the equivalent expression above yields **for each fixed stage**
`|d c_j/dt| <= 3*kappa*B_i*B_k` (and multiply by path speed otherwise).

`H.Selected.represents` and `Conv.band` bound `beta_(j+1)<=2*hatBeta_(j+1)` independent of N,p at a *fixed j*. For normalized Wilson word traces B_i=B_k=1, this is a finite-volume, regulator-uniform **one-output-coordinate Lipschitz ceiling at fixed stage**. It has **no distance factor** and kappa can grow with j; renormalized unbounded-in-N probe families lose the B_i uniformity. This ceiling is NOT an estimate of physical mixing and is not presented as optimizing a noise coefficient.

Gauge-invariant paths give a consistency test: for a smooth infinitesimal gauge transformation affecting a *star* of links, the summed score response from (3) vanishes by `Signals.cumulant_gauge`. A single arbitrary link variation need not be a physical, gauge-invariant perturbation. A future annular comparison must be along full joint cycle-orbit variables and charge gauge-fixing connectors; do not use a tree coordinate change to erase its path costs.

## 4. Support, scale and physical consequences

- Score `S_b` depends on the complete nonlinear predictor at b, with local **geometry upper bounds** in `KernelReads.test/pullback` and the full endpoint/9*patch.radius halos of `UVStress.Insides.shadow`. These are read footprints, not posterior independence. `Insides.back_product` factors the *forward* pullback of separated coarse local insertions under conditional kernel noise; it does not factor (3) under the interacting reverse `Pi_V`.
- To get physical decay, one must control the **actual normalized** two terms of (3) when a **remote gauge-invariant cycle region** is perturbed: `|Cov_Pi(H,S_cycle)|+|Cum3_Pi(F,G,S_cycle)|`, with all reads and paths charged, at physical distance `d_phys=a_j*d_lattice`. The score for a whole cycle perturbation is the sum over changed links; constants and support costs must be charged, not hidden.
- To reach terminal covariance and the whole fluctuation telescope, one must show a *summable* amplitude at a **common positive physical rate** across stages N,p,j, not just stagewise derivative or geometric locality. Level zero remains a growing-volume interacting `Rep.eval` law, not a bare or scalar endpoint.
- `EveryPhase.Decay.inverse_square` currently yields a polynomial large-time heat-pairing bound `O(s^-2)`, not the required `e^(-m s)`. An adjointed/OS-reflected family, reconstruction, limit order, and spectral-density support still need proof. No claim is made that the shown score formula yields any physical-time rate.

## 5. Falsification / executable control

Executed locally in this unit:
`python3 -m py_compile check_score_bridge.py`
`python3 check_score_bridge.py > check_score_bridge_result.json`
Both exited 0. `lean` and `lake` were **not installed / not found**, so no Lean check was run. Python script SHA256: `3772d9298c06de8579ed1cee3aa16bea06978c277f33b9a1e4b1e53e8feae0ad`. Result SHA256: `49e3e193506067ed7b31b5cc1496da13e57eecbffbab54e926e5ff0312a8e920`. The uploaded script's verified Git blob SHA is `bc9a6848166e08d3236eb7933027a3635639aba0`.

The standard-library Python control uses 3 latent U states, 2 U-dependent tags, one forbidden tag, and **one shared tag simultaneously affecting 3 SU(2) quaternion-valued output predictions**. Synthetic fine-future conditional covariance is nonzero so both terms of (3) are exercised. It checks (a) normalized posterior and source `L^D`/spacing-factor cancellation with d_i=1,d_k=2, (b) the direct score derivative equals `Cov(H,S)+Cum3(F,G,S)`, and (c) a central finite difference of the **normalized** connected mode.

At kappa=0.7, score covariance of future c is -0.010369824360449326, third cumulant -0.017385126009970008, derivative -0.027754950370419335, finite-difference absolute error 6.84e-11. At kappa=2, the two components are -0.03470352899297767 and -0.04532382895719161, derivative -0.08002735795016927, finite-difference error 4.31e-10. The code includes asserts on factor cancellation and derivative agreement.

**Scope:** This is an algebraic finite-table test, NOT an actual selected SU(2) lattice history, non-Abelian geometry realization, gauge-invariance verification, source Lean compilation, phase/limit result or remote spatial-decay experiment. The mathematical proof of (3) is written above; the test checks arithmetic only.

## 6. Result / novelty / next gate

- **NARROW (source application):** exact finite-stage pointwise two-source connected transport and its normalized remote score derivative, correctly retaining prior fine connected data and all shared tags. Standard measure-theoretic identity, not claimed new theorem in literature. It gives the **specific required posterior objects** for a joint-response transport attempt.
- **FAIL (physical bound):** no off-diagonal rate, no uniform-in-j or continuum estimate, no tested spatial approximation. Source `Signals.cumulant_smooth`, `KernelReads.pullback`, `UVStress.through`, `Service.Offers` do not by themselves control the two terms under actual `Pi_V`; the latter is a hypothesis, not the missing proof producer.
- **PR: NO/HOLD.** A written identity and synthetic check are not enough. Existing T03 connected-source and terminal-covariance results are substantial overlap.

**Next ONE discriminating test (coordinator may override):** Choose two explicit separated gauge-invariant joint loop words, and inspect whether the actual `Extra.MULTISOURCE_TRAJECTORIES.Service.Layers.holds` hypotheses plus source `WardBin.Gas.value`/relative normalization can be instantiated to bound **the particular** `Cov_Pi(c_(j+1),S_cycle)` and `Cum3_Pi(f_i,f_k,S_cycle)` at one stage, with precise loop and predictor read footprints. Either instantiate an actual source theorem with a nonzero physical-distance exponent or pin the exact absent premise and STOP this route. Do not introduce another abstract norm or conditional mixing assertion as if it were proved.
