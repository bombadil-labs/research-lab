# B / 2026-11-14 08:25 UTC — Local compressed exact covers can retain remote normalized response

**Verdict: NARROW (new source-shaped obstruction, NOT selected-law clustering).** The bounded hypothesis **"shape compression + per-site KBound + complete-gas positivity + no long individual shapes suffice for a normalized two-boundary spatial estimate" fails** already in a positive short-shape exact-cover comparison family. This is not a construction of `History.Selected`, not a full `Rep.Lawful` certificate, and not a counterexample to Yang–Mills decay. No physical exponential clustering estimate, positive mass rate, or spectral theorem was obtained.

## 0. Proof obligation and falsifier fixed before testing

For every actual selected cutoff `N`, volume `p`, stage `j≤N`, and separated bounded gauge-invariant transported observables `F_A,G_B`, the desired ingredient is a connected covariance/response bound under the fully normalized **positive selected law**,
`|Cov_{P_{j,N,p}}(F_A,G_B)|≤C_{F,G} e^{-μ d_phys(A,B)}`, or a source-specific sufficient integrated insertion bound, with one positive physical `μ` and suitable cutoff/volume/scale uniformity. Any eventual mass-gap application must additionally control terminal `Cov_{P_0}(f_0,g_0)`, every RG fluctuation increment, selected continuum/volume limits, and the physical-time spectral bridge.

The exact stage density is `R.eval(U)=exp(c - T(U))*G(U)` with `T=R.path.inChannels+R.activities.additive`, `G=A.gas p U`. Under `History.Selected`, this is a push-generated interacting density; `Stripped.strictly` provides positivity. The full law, not just gas, determines actual physical covariance.

**One falsifier selected:** Does the *strongest plausible purely combinatorial shortcut*—WardBin support/inventory shape compression, tiny positive local coefficient caps, a strictly positive gas, and zero long-support shapes—force a positive uniform response decay across a separating annulus? Try a local-dimer exact-cover model on **actual realizable SU(2) flag geometry**. It is a test of whether those cited premises alone are enough, not a simulation or falsification of the chosen YM history.

## 1. Sources inspected, pinned and current

Historical upstream: [yang-mills-group/OpenAI-YM-20261028 @ `3456e5e75cf8d4cd558955a5c7638fba2d68f464`](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464). The pinned and currently fetched default-branch **file blobs match** for the following (this does not certify identical whole-repository HEAD):

- [`YM/Next/WARD_BIN/Gas.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Next/WARD_BIN/Gas.lean), SHA `5664b687f1743ed11fd2ed51a21011aa4fa550b2`: existing Lean `Holds`, `fold`, `series`, `bucket`, `value`. `Shape=(support,inventory)`; compatibility uses **complete support**, not enlarged inspected footprint. Nonempty inventory prevents two identical shapes in one cover. `value` requires `Activities.Valid` and is **upstream work, not ours**.
- [`YM/RG/Activities.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Activities.lean), SHA `68d9b34b5ad48022c1717158da1978f67fffb7c8`: `ForcedAddress.eligible`, `ForcedFamily.permit`, `KBound`, `admissible`, `gas`. `KBound` is an **upper** per-site exponentially charged mass certificate, not a lower bound on an alternative-cover channel or any normalized conditional probability.
- [`YM/RG/Masks.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Masks.lean), SHA `67be3989459e1cba1f9840ab4187c817b6738a4a`: `flags` from incident plaquette `chord>threshold`, `touched`, `UsesFinal`, and `inspected`. Varying a link changes flags within its plaquette hull; a valid local coefficient reads its whole inspected halo.
- [`YM/RG/History.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean), SHA `33365810cb4e12dac569e2e3b8d5436268614c0f`: `Rep.eval`, `History.Selected`, `Selected.steps`, coupling band, `partition_eq`. Stage `forcedAllowance` is positive but supplies no per-channel lower activity bound.
- [`YM/Planned/ATOM_FORCED_ESTIMATE/Outside.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Planned/ATOM_FORCED_ESTIMATE/Outside.lean), SHA `aa355a76fb6e2ad1022858fc6a8e9d641b216c3e`: `outsideGas` is exact exterior cover combinatorics **without a normalized mixing theorem**.
- [`YM/RG/ActivityBounds.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/ActivityBounds.lean), SHA `5ae8ed3e4305e728a92c7868354af82e6ef37ce5`: `K_total`, `gasSeries` establish absolute summability, not conditional spatial mixing.
- [`YM/Gauge/MatrixGroup.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Gauge/MatrixGroup.lean), SHA `9db6c958d7502f354bb0562cec862ac6b7fd2364`: normalized `price=1-ReTr/2` and `chord²=2 price` for SU(2).
- [`YM/SectorNext/VACUUM_NORMALIZATION/Stripped.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/SectorNext/VACUUM_NORMALIZATION/Stripped.lean), SHA `beae3b9673e67e647e96c88afa584b459a911f82`: `strictly` is positivity under `Selected`, not a volume-independent lower bound on all conditional tiling sectors.

Prior internal results inspected: [Phase II cavity](https://github.com/bombadil-labs/ym-frontier-lab/blob/main/runs/ym_phase2_cavity_selected_2026-11-13/RESEARCH_CHECKPOINT.md), [flux repair/shape compression](https://github.com/bombadil-labs/ym-frontier-lab/blob/main/runs/ym_phase2_flux_repair_2026-11-13/RESEARCH_CHECKPOINT.md), [forced-gas red team](https://github.com/bombadil-labs/ym-frontier-lab/blob/main/runs/ym_phase_ii_forced_gas_2026-11-13/RESEARCH_CHECKPOINT.md), and Phase II synthesis. They already retire raw per-label tails, universal one-link repair, and per-address cavity multiplier estimates. This run does **not** repeat their signed-label cancellation or single long-bridge example.

Related research: `rohanarun/yang-mills-mass-gap-auto-research` T03 blob `1e66a323615094b0a307cb4d5af511ad4978788c`, T04 blob `84f4d052631f1064c32df99a51f63eb27c2f4711`. Open PRs #10, #11, #12, #13 were rechecked as open; #13 overlaps regular coefficient tails, not a selected-law gas comparison. T03 negative results already warn that *locality alone* does not imply physical mixing. The distinct contribution here is the precise **short-shape forced-exact-cover matching mechanism**. Novelty beyond the inspected records is not established by a full literature search.

## 2. Source-shaped SU(2) flag geometry with no long forced address

Fix an integer `k≥4` and a periodic 4D lattice of side `L=12k`. Put nonidentity positive-direction-0 links at sites `(6i,0,0,0)`, `i=0,...,2k-1` (all other links identity). Take the marked SU(2) link to be either `-I` or `-exp(i π σ_3/2)`; each affected plaquette contains **exactly one** marked link (separation six). Its holonomy is that link or its inverse, so the source-normalized chord is respectively `2` or `√2`, exceeding every source threshold `0<t≤1`. All other plaquettes are flat. Each marked link affects six plaquettes, whose `touched` vertices form a **14-site cluster** `C_i`. These clusters are disjoint; switching either of two marked links between the two values changes local gauge-invariant plaquette price but **does not change any flag**. Thus `F(U)=∪_i C_i` for all four backgrounds. The script exhaustively checks 14 vertices per cluster, 28-/32-site domino geometries, eligibility, and overlap on these sparse marked configurations; the chord statement is the SU(2) matrix identity above, not a generated-law statement.

For every edge `i` of the cycle on `2k` clusters, define a *local* forced address with inventory `I_i=C_i∪C_{i+1}` and support `S_i=I_i` plus the short straight-line connecting corridor. The checked support has **32 sites** independent of k; it contains no other flags. Two such supports intersect precisely when their cycle edges are adjacent. Every compatible exact cover using these domino labels is a perfect matching on an even cycle, hence one of **two** tilings.

Use `K_i(U)=ε f_i(U) 1_{eligible_i(U)}`, with `1≤f_i≤2` a local gauge-invariant function of a plaquette at the first cluster (bounded Borel clipping of `3-price` suffices). The two distant plaquette changes produce factors `x,y ∈ {1,2}` on two EVEN domino labels; all others give `f_i=1`. Each reads only support plaquette values and support flags (with inspected halo charged). Add a singleton forced label at *every lattice site* with weight `δ 1_{site flagged}`, inventory=support=`{site}`. Consequently the full finite gas is **strictly positive for every field** (all flags can be singleton-covered) and all coefficients are nonnegative, with no signed cancellations whatsoever.

These are local, bounded, gauge-invariant, eligibility-compatible source-shaped labels, but **we have not constructed the full `Activities.Valid` symmetry/move receipt, the prescribed `PathData.Bounds` application, or the nonlinear `History.Selected.steps`**. In particular, using an arbitrary four-state reference law below is **not** the actual Haar/selected law. This is an exact test of the proposed *abstract implication from shape compression + local KBound + positivity*, not a Yang–Mills counterexample.

A site belongs to at most two domino supports, so the per-site forced mass is bounded schematically by `4 ε exp(σ_m c_m) + δ exp(σ_m c_{1,m})`, where `c_m` bounds the charged cover number of one 32-site local support at the fixed stage. Since shapes and overlap degree are independent of k, choose positive ε,δ small enough to fit **any positive upper allowance** `w_m` uniformly in k. No lower bound on δ is part of that upper budget. For the numerical examples ε=1/1000 is a control value, not certified against a particular selected-stage allowance.

## 3. Exact finite polynomial and normalized remote response

Let `u=δ^14` be the weight of singleton-covering all flags in one uncovered cluster, and `M` range over matchings of the local cycle `C_{2k}`. Its **exact** compressed gas on the four realized flag backgrounds is

```text
G_k(x,y) = ∑_{M matching on C_{2k}} (∏_{i in M} ε f_i(x,y)) * u^(2k - 2|M|).
```

The two perfect matchings contribute `ε^k(1+xy)`. Put `ρ=δ^28/ε`; the nonperfect remainder `R_k(x,y)≥0` satisfies, for `ρ≤1`,

```text
0 ≤ R_k(x,y)/ε^k ≤ 4 · 2^(2k) · ρ =: η_k
```

because at most `2^(2k)` edge subsets can be matchings, each nonperfect matching has at least two unmatched clusters, and at most two marked weight multipliers can contribute a factor ≤4. Take `δ_k=10^(-(k+3))`, `ε=10^-3`: then `η_k≤1/256` for every k≥4, while positivity and upper coefficient budgets remain valid. Equivalently δ can be made sufficiently small as ε is rescaled to any fixed stage allowance.

On the **synthetic four-point gauge-invariant comparison law** with independent uniform reference weight on the four local configurations `(x,y)∈{1,2}²`, followed by reweighting by positive `G_k(x,y)`, denote `Z_xy=G_k(x,y)` and `S=∑ Z_xy`. For the separated local plaquette indicators `X=1_{x=2}`, `Y=1_{y=2}`,

```text
Cov(X,Y) = (Z_22 Z_11 - Z_21 Z_12) / S².
```

At δ=0, the normalized weights are exactly `(2,3,3,5)/13`, yielding `Cov=1/169` and the two-boundary odds ratio `(Z_22 Z_11)/(Z_21 Z_12)=10/9`. For the strictly positive singleton-fallback gas with `η≤1/256`, positivity of the remainders gives

```text
Cov(X,Y) ≥ [1 - 6η - η²]/(13 + 4η)²
         ≥ 63999/11102224 > 0.00576,
```

independently of k, while the local plaquette centers are at graph distance at least `6(k-1)`. Thus **no positive distance decay follows from just these compressed local-shape/upper-budget/positive-gas premises**, even with no long individual forced shape and no signed cancellation. This obstruction is a *near-degenerate collective perfect-matching channel*, not a long-label interaction. It is also **not** an obstruction proven for the actual selected history.

The synthetic four-point reference is NOT Haar on SU(2) lattice links (the four configurations are Haar-null), not `StepData.push`, and omits the actual `T`. The genuine selected density would reweight all field configurations and can suppress the all-bad tiling backgrounds overwhelmingly. No statement about its actual covariance follows.

## 4. Reproducibility and outcomes

Script: [`local_domino.py`](local_domino.py), Python 3 standard library `fractions.Fraction`, `decimal`, `functools.lru_cache`. Actual local command run:

```sh
python3 /mnt/data/ym_b_local_domino_falsifier.py
```

The archived script is the same calculation with a portable `python3 local_domino.py` command. Each check verifies exact-coverage geometry on sparse 4D sites (no entire `L^4` array), the rational monomer-dimer recursion, positivity, the analytical `η` bound, the `Cov` floor, and the normalized odds ratio. Results:

| k | side L | flagged sites | physical lattice separation | decimal Cov(X,Y) | relative nonperfect mass |
|---:|---:|---:|---:|---:|---:|
| 4 | 48 | 112 | 24 | 0.00591715976331 | 3.0e-192 |
| 6 | 72 | 168 | 36 | 0.00591715976331 | 7.2e-248 |
| 8 | 96 | 224 | 48 | 0.00591715976331 | 1.32e-303 |
| 12 | 144 | 336 | 72 | 0.00591715976331 | 3.06e-415 |

`Cov` is displayed rounded; **all underlying weights, recursions, inequalities and comparison checks use exact rational arithmetic**. The normalized odds ratios printed are 1.11111111111. No Lean compilation or selected-history sampler run was performed, and no test here purports to simulate the fully selected law.

## 5. Decision and most discriminating next gate

**FAIL** for the inference: "all shape-compressed long-address activity tails are tiny and `G>0`, therefore the normalized complete-density two-boundary response decays." Even fully local positive exact-cover activities can form a long collective near-reducible matching channel when a competing singleton channel is exponentially weak. Signed cancellations are **not required** for the obstruction. Compression is indispensable to avoid artificial cancellation costs but not a physical mixing engine.

**NARROW** as a source-aware research artifact: the precise missing *dynamical* input can be phrased as a **uniform quantitative nondegeneracy/contraction of the actual selected normalized annular transfer**, including the full `exp(c-T) fest(flags, vacuum)`, complete histories, gauge-invariant boundary information, tags/read halos, and probability of rare bad annuli. A lower bound for an arbitrary singleton activity is not a viable substitute: the chosen history may use different mechanisms. To falsify a proposed route, isolate a **single source-defined separating shell** and attempt a two-boundary conditional comparison using actual `History.Selected.steps` and `StepData.push`: can one derive a contraction constant without assuming normalized mixing? Test its dependence on N,p,j, shell thickness, bad flags and physical distance. If nothing beyond `KBound` is supplied, stop rather than reproduce this toy.

**PR: NO.** No source-instantiated Lean theorem or new physical selected-law estimate. Archive this as a distinct negative control, not as a mass-gap step. Do not spend further cycles inventing more artificial tiling examples. The next B cycle should attack the specified actual selected-shell producer or report absent source hypotheses.

## Provenance and restrictions

Evidence levels: existing upstream Lean (`WardBin.Gas.fold/value`, `K_total`, `History.Selected` signatures), self-contained written combinatorial proof and exact rational toy script (this run), SU(2) local flag geometry matched to the pinned source (calculation/check), **unproved source dynamical transfer/contraction**. No Git changes outside `research/forced-normalization`, no PR, merge, other-repo mutation, paid model calls, or CI jobs. Historical `runs/` remains intact.
