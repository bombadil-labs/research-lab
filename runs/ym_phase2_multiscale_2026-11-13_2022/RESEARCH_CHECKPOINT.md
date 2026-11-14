# Phase II: Multiscale physical-correlation transport — independent one-time research checkpoint

**Date:** Friday 2026-11-13, ~20:22–20:27 Eastern (2026-11-14 UTC). **Track:** T03-C, T04, T06. **Outcome:** An important *already-proved upstream* geometric shrinking-cone theorem was identified and distinguished from the reverse normalized observable transfer. Two exact rational multiscale controls rule out unsupported contraction/rate inferences. An explicit **conditional** summability criterion is recorded. **No actual Yang–Mills physical-correlation bound, reconstructed exponential heat bound, or mass-gap theorem was proved.**

## Research reset and scope

1. **Exact missing Yang–Mills proof obligation:** For the actual selected SU(2) RG histories and actual physical gauge-invariant insertions, bound (a) the level-zero retained connected covariance and (b) the whole sum of one-step conditional covariance increments, at one **positive physical rate** common over cutoffs, volumes, relevant states/phase, and subsequent reconstruction.
2. **Not progress:** CA/Groovy analogy, the existing covariance telescoping identity by itself, absolute `KBound` support decay, independent output noise, or an abstract per-level locality estimate are not the missing dynamical estimate. No Groovy work was undertaken.
3. **Read before research:** `/mnt/data/ym_phase2_2026_11_13/PHASE_II_PLAN.md`, `/mnt/data/ym_phase2_2026_11_13/PHASE_1_CHECKPOINT.md`, `/mnt/data/ym_night_final_2026-11-13/FINAL_SYNTHESIS.md`; research repo's 2026-11-11 T03 terminal-covariance, connected-source-bridge, T04 and T02 records. Read-only GitHub source requests used **default `mcp__GitHub__`**, not Bombadil-specific.
4. **Bounded falsifiers:** (i) independent local BSC noise through 64 levels retaining a long-range covariance, (ii) a source-directionality check separating `back` from `Q_j`, (iii) finite-range lattice rate `mu_j>0` with `mu_j/a_j→0`, and (iv) sample arithmetic of the source's already-proved forward geometric-cone shrinkage. All actual calculations are in the attached Python script.
5. **Effort allocation:** Essentially all reading and computations concerned YM source, research records, or YM-facing probability/scale controls; no ECA experiment.

## Exact source pins and relevant declarations

The default GitHub connector's recent-commit search returned upstream head/pin `3456e5e75cf8d4cd558955a5c7638fba2d68f464`, and research head `ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6`. These are the revisions returned by the connector at this run; see `SOURCE_MANIFEST.json` for fetched file hashes. Upstream links:

- [`YM/RG/History.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean): `Calendar.Fits.stepSlow`, `Schedule.block_large`, `Transfer`, `History.Selected`, `Rep.eval`; `Selected.starts` makes the *fine* N endpoint bare. The level-zero representation includes the full reference plus regular/forced activity terms. `Selected` is a specification; this run has **not** supplied an instance/witness.
- [`YM/RG/Block.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Block.lean): `StepData.likelihood` includes shared site/bond tags; output `noise` is a conditional product, not an unconditional product law; `push` integrates fine fields. `density_total` is normalized in the fine→coarse direction.
- [`YM/RG/Patch.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Patch.lean): `Patch.radius=(J+3)L`. Nonlinear minimizing frames, whole-patch selectors and connectors are bounded-footprint but not independent on overlapping patches.
- [`YM/Extra/MULTISOURCE_TRAJECTORIES/Signals.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Extra/MULTISOURCE_TRAJECTORIES/Signals.lean) and [`YM/Overlay/Engine.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Overlay/Engine.lean): `Insertions.source`, `total_step`, `ratios`, `Ride.bump`. Correct engineering normalization `f_{s,j}=a_j^{-D_s}r_{s,j}` is already derived in the research repository; plain ratios are **not** a reverse-kernel martingale.
- [`YM/Lattice/Scale.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Lattice/Scale.lean): `a_0=1`, `a_{j+1}=a_j/L_j`, `L_j≥3`, `side(j,p)=period(p)*denominator(j)`. `period(p)` grows, so level zero remains an expanding physical-volume field system rather than a terminal scalar.
- [`YM/EveryPhase/Decay.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/EveryPhase/Decay.lean): `inverse_square` gives vacuum-projection-subtracted heat pairing `0≤r(s)≤M s^{-2}` for s≥1, not exponential decay; `uniform_heat` concerns character-space continuity. [`YM/EveryPhase/Vacuum.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/EveryPhase/Vacuum.lean): `all_plant`/`every` identify the zero-energy projection/vacuum in the stated source conditions; uniqueness does not imply a positive spectral gap.

### Critical source find: an existing shrinking **forward** locality cone

Upstream already has [`YM/Next/UV_STRESS/Insides.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Next/UV_STRESS/Insides.lean): `through` proves `Interior A B → Interior (shadow S A) (back S β B)` for the forward observable pullback `back` with the proper branch hypotheses. Its `shadow` uses **9 times** the actual patch radius, including frame/predictor alternatives, walks and both endpoints; this is safer and stronger than guessing a `(J+5)` halo. It is written as a Lean theorem in source, **not independently recompiled during this run**.

[`YM/Next/UV_STRESS/Influence.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Next/UV_STRESS/Influence.lean) further proves:

```
travel_shadow: shadow(region_c(r)) ⊆ region_f(L*r + 9*Patch.radius)
available(C,k,m,r) := a_m*(advanceSize(C,k,r,m) + 24*(J_m+4))
squeezed_steps: k≤m → available(C,k,m,r) ≤ available(C,k,k,r)
avoids_edges: available(C,k,k,r) → 0 as k→∞
sufficient: eventually k, for all m≥k and all volumes p,
            region of forward propagated support lies in a source chamber.
```

The proof uses `J_(m+1)≤J_m+1` and `L_m≥3`; its `avoids_edges` derives the **specific geometric bound** `available(C,k,k,r) ≤ 2^{-k} available(C,0,0,r)`. The script's `forward_cone_scalar_replay` checks the worst case `J_k=4+k`, `L=3`, r=4 at 16 stages; it is **only arithmetic**, not a Lean replay.

**Do not claim this as a new theorem.** A major portion of the forward geometric localization problem is already solved by the actual source. This narrows the missing task substantially.

**Directionality trap:** `back S β` is the *adjoint of the forward probabilistic channel*: it sends a coarse observable `B(V)` to `E[B(V)|fine U]`. By contrast, for selected normalized fine law `P_{j+1}` and coarse law `P_j`, the physical transported fine insertion in T03 is

```
Q_j(V,dU) = k_j(U,V)*v_(j+1)(U)/v_j(V) dμ_(j+1)(U),
f_{s,j}(V) = Q_j f_{s,j+1}(V).
```

`Q_j` sends a **fine** observable to its expectation given the **coarse** field. Its posterior depends on the full interacting `v_(j+1)` and all exterior output likelihoods, so `through`, `squeezed_steps`, and `sufficient` do **not** bound the support of `Q_j f`. Applying a forward cone theorem backward would be a type/direction error. This precise distinction is the main useful source finding of this run.

## Existing, not newly claimed: terminal covariance identity

As established in [`2026-11-11-T03-terminal-covariance`](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6/auto-research/general/2026-11-11-T03-terminal-covariance/README.md), the correctly normalized reverse kernel yields

\[
\mathrm{Cov}_{P_N}(F,G)
=\mathrm{Cov}_{P_0}(f_0,g_0)+\sum_{j=0}^{N-1}\mathbb E_{P_j}\Delta_j,
\quad \Delta_j=Q_j(f_{j+1}g_{j+1})-Q_jf_{j+1}\,Q_jg_{j+1}.
\]

This identity and `Signals` engineering normalization are **not new**. The level-zero term cannot be discarded, and the `Δ_j` are not generally nonnegative for different F,G. Physical connected-correlation decay requires control of **both** terms with a regulator-uniform physical rate. The research repository's [T04 limit and scale audit](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6/auto-research/tracks/T04-limits-and-scales.md) correctly distinguishes heat-bound transfer from spectral-support-first transfer.

## New bounded calculation A: all stage kernels local and noisy, but retained correlation persists

Take two spatially separated binary spins (separation R arbitrary) with positive normalized prior `P_N(a,b)=(1+c ab)/4`, c=1/2. At each fine→coarse step j, use **independent sitewise** binary symmetric channels `k_j(x|a)=(1+q_j xa)/2`, with `q_j=1-2^{-(j+2)}` in (0,1). Conditional output law at each step has *zero* cross-site dependence radius and strictly positive noise on every transition.

Exact rational convolution gives

\[
\mathrm{Cov}_{P_0}(X,Y)=c\prod_{j=0}^{N-1}q_j^2.
\]

Since `∏(1-ε_j) ≥ 1-Σ ε_j` and `Σ_{j≥0} 2^{-(j+2)}=1/2`, for **every N** the covariance is at least `c/4=1/8`, at **arbitrarily large spatial separation** R. Direct convolution was checked with exact `Fraction` on each step up to N=64, with covariance 0.166797127727 at N=64. This is a finite-state logical countermodel **not** an SU(2) gauge system or selected history, and the q_j sequence is **not** the source's running noise spectrum. It rejects the universal inference “independent local noise on every RG level enforces distance decay.”

A one-step *reverse* posterior in this same positive two-site model satisfies

\[
Q[U_A\mid V_A=x,V_B=y]= \frac{q(x+cy)}{1+cq^2xy}.
\]

For c=1/2, q=3/4, x=1, changing the remote observed spin y from −1 to +1 changes the local posterior mean by the **exact rational** `336/943 ≈ 0.35631`, with no dependence on label separation R. Both numerator and denominator were independently enumerated. This deliberately reproduces the existing T03 buffered-posterior lesson, rather than presenting a new YM result: the forward kernel is strictly local but its reverse posterior need not be.

## New bounded calculation B: positive per-level lattice rate need not yield positive physical rate

Consider a finite-range, positive 1D binary Markov chain on a lattice with spacing `a_j=3^{-j}` (this scale schedule satisfies the source's *lower block length* `L≥3`, but the chain is NOT a YM measure). Set nearest-neighbor correlation `u_j=1-a_j^2∈(0,1)`. At lattice distance ℓ, the correlation is `u_j^ℓ = exp[-µ_j ℓ]` with strictly positive lattice exponent `µ_j=−log(1−a_j²)`.

For physical distance d=2, take ℓ=2/a_j. Bernoulli's inequality gives

\[
(1-a_j^2)^{2/a_j}\geq 1-2a_j \longrightarrow 1,
\quad \frac{\mu_j}{a_j}\sim a_j\longrightarrow0.
\]

The exact rational script checks stages j=1,...,6; at j=6 the physical-distance-2 correlation is 0.997260273115 despite exponential decay at each *individual* lattice scale. This is a **finite-range** model; it is a sharper scale-version of the existing general “locality does not imply a gap” obstruction, not a challenge to SU(2) YM. A stagewise native-link exponent `µ_j>0` is therefore insufficient; the physical target needs a common lower bound `inf_j µ_j/a_j >0` (or another mechanism that yields the required physical heat/spectral estimate).

## Explicit conditional budget — what would be sufficient to sum stages

This is a straightforward **conditional mathematical estimate**, not a derived Yang–Mills result and not a novelty claim.

Fix a selected history and a relevant normalized, gauge-invariant centered pair of physical insertions F,G, separated by physical Euclidean time/space distance d in a specified reflection-positive setup. Choose **one** m>0 for the desired dense family, and for each F,G choose C0, C<∞, α>0 and H<∞, all independent of N,p. Suppose **for every** volume p, cutoff N, step 0≤j<N and applicable d, with the actual T03 definitions,

\[
\left|\mathrm{Cov}_{P_0}(f_0,g_0)\right|\le C_0 e^{-md},
\quad
\left|\mathbb E_{P_j}\Delta_j\right|\le C a_j^\alpha e^{-m(d-h_{j,N,p})_+},
\quad 0\le h_{j,N,p}\le H.
\]

Then `a_j≤3^{-j}` and `exp[-m(d-h)_+] ≤ exp(mh-md)` give, by the **already-known** covariance identity,

\[
\boxed{|\mathrm{Cov}_{P_N}(F,G)|
\le\left(C_0+\frac{C e^{mH}}{1-3^{-\alpha}}\right)e^{-md}}
\quad\text{uniformly in N,p.}
\]

 An alternative operational hypothesis is `|E Δ_j|≤b_j exp[-η_j(d-h_j)_+]`, `η_j=µ_j/a_j≥m` and `Σ b_j exp(η_j h_j)<∞`. The stronger `a_j^α` proposal is one easy sufficient summability design, not something supplied by `History.Fits`.

**Critical caveat:** We have **not** shown that the *reverse posterior transported fine insertions* have `h_{j,N,p}≤H`. The proven forward-cone `avoids_edges` cannot be substituted for that hypothesis. We have also not shown the incremental factor `a_j^α` or any positive physical `m`, and we have not proved the terminal bound. If the underlying d is spatial rather than Euclidean time, an additional justified reflection/reconstruction bridge is required to infer a heat-pairing rate. A density/phase/limit argument with correct adjoints, one common m and regulator-convergent pairings is still separately required. Diverging prefactors would obstruct naïve dominated heat transfer but a proved common spectral support gap might use a different limit argument; see T04.

Thus the criterion is *useful as an audit contract*: it separates **geometry** (already partly solved upstream), **dynamics** (still entirely missing), **scale summability** and **reconstruction**. No claim has been made that the needed estimates are feasible under current source hypotheses.

## Current PR state / overlap audit

GitHub read-only `search_prs` returned open T03 PRs [`#10`](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/10), [`#11`](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/11), [`#12`](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/12), [`#13`](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/13). Read exact changed file manifests and the main README patches for #11–13. Their existing work already addresses (respectively) geometric posterior Hessian and noise-only curvature failure, averaged posterior covariance without a spatial gap, and **regular-activity** direct spatial tails plus a failure of buffered inference. None controls the full retained terminal covariance or physical scale transport. Do not duplicate those in a PR. The existing checkable forward cone is upstream, not a new contribution.

## Evidence levels and independent review

- **Already Lean-declared upstream (not replayed here):** `Next.UVStress.Insides.through`, `Next.UVStress.Influence.{travel_shadow,squeezed_steps,avoids_edges,sufficient}`, the source schedule/normalization/heat theorems. All statements are conditional on their actual source hypotheses; this run did not inspect or replay the full dependency chain.
- **Exact algebra already recorded in research repo:** normalized reverse kernel and covariance telescoping; engineering factor cancellation.
- **New *run-local* exact controls:** 64-stage rational BSC convolution with retained remote covariance, exact posterior dependence on remote observation, six-stage positive-native-rate/zero-physical-rate Markov chain, scalar forward-cone squeeze arithmetic. These are falsifiers, not YM estimates, and not asserted novel mechanisms.
- **Written conditional sufficient inequality:** physical stage budget above; standard triangle/geometric-series calculation, not source-proved hypotheses.
- **Missing:** a concrete `History.Selected` SU(2) witness in this run, normalized reverse posterior mixing/localization, physical terminal clustering, bounds on the conditional covariance increments, uniform physical rate in the selected phase and convergence into the intended reconstructed heat pairing. No Lean proof, mass-gap theorem, or remote repository mutation.

## Next bounded tests (ranked)

1. **Most important:** Starting from the actual `Signals.total` and the reverse `Q_j`, choose one explicit finite pair of gauge-invariant physical loop/character insertions and establish a *noncircular* quantitative local approximation `||f_{s,j}-f_{s,j}^{(R)}||_{L²(P_j)}` with cutoff/volume-controlled tails. Test the obstruction created by generated interactions and by conditioning on exterior cycles. This must use the actual posterior, not `Insides.through`.
2. Derive an actual **amplitude bound** for `E_{P_j}Δ_j` (possibly observable-specific and annealed), with an effective `a_j^α` or other summable schedule and a *common physical rate*, while retaining the terminal term. The only known source `Calendar.Fits.logCost` bounds stage engineering data, not these covariances.
3. If a common physical rate is independently proved, identify a one-parameter time-separated reflected pair and check the full OS/spectral pairing, zero-energy subtraction (`Vacuum.all_plant`), dense-state criterion and limit quantifier order. Do not call auxiliary configuration-space mixing a Hamiltonian gap.
4. Treat the upstream forward-cone theorem as **existing infrastructure**. The separate locality PR worker should not reprove it, and the gauge-orbit worker should not claim reverse posterior locality from it.

**Overall result:** The geometric side is better accounted for than expected, but the dynamical multiscale rate is as open as before. This run **narrows the target**, supplies reproducible falsifiers and an explicit scale-summability gate, and recommends **no new PR from this multiscale track** yet.
