# Lane A / 2026-11-14 — disjoint physical loop transfer and the failed global-Haar expansion

**Outcome: NARROW / method FAIL. No physical clustering estimate. No mass-gap proof. No source Lean compilation.** This is a source-specific written application of *existing* upstream Lean theorems followed by a rigorous finite-volume Taylor-order argument and a bound that is provably vacuous under the selected coupling band. It is not an upstream theorem or new physical rate.

## Research reset (before computation)

**Missing obligation:** for an actual selected four-dimensional SU(2) history H, phase, cutoff N, volume p, physical separation d, and suitable gauge-invariant physical insertions F,G, prove a connected-covariance estimate with a single positive physical rate and cutoff/volume/scale-controlled constants, then discharge the terminal+every-fluctuation and spectral/reconstruction gates. In particular, source-level forward locality alone does not imply normalized selected-law mixing.

**Source assumptions:** H.Selected (not an existence proof), H.levels.blocks and Fits; the actual joint fine-field/shared-site-and-bond-tag blocking kernel; the SU(2) Wilson bare fine endpoint. We need disjoint coarse plaquette site supports and, for the Taylor test, disjoint fine-link supports of their *actual back-pullbacks* after the full source shadow. Neither is automatic on a small torus.

**Prior result:** the Phase III checkpoint already established the *single-link* Gram classifier, all-marginals-equal/joint-response-different endpoint examples, and leave-one-link-out posterior m/M formula. T03 buffered posterior and terminal covariance work already established the directionality/mixing issue. Do not count them again.

**One bounded falsifiable test:** instead of postulating reverse-posterior decay for a physically separated pair of COARSE plaquette traces, use the source's actual forward `back_product` and `through` to reduce their selected covariance to a bare fine-law covariance at the *last* blocking step; try to turn that exact factorization plus Haar product independence into a quantitative separation bound by globally Taylor-expanding the Wilson energy. **Stop** if the only computable remainder is volume-growing/vacuous under `Selected` and `Fits`, or if disjointness/normalization fails. No noise/perimeter coefficient optimization or CA experiment.

## Source pin and complete kernels

As of this run, fresh GitHub recent-commit searches returned upstream `yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464` and research `rohanarun/yang-mills-mass-gap-auto-research@ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6` (unchanged from the archived pins). Read the following historical blobs at the explicit commit, NOT guessed source interfaces:

| File | Git blob SHA | Decisive definition/theorem |
| --- | --- | --- |
| `YM/RG/Block.lean` | `b5b53828c5fb3fe94e1a69a4b0a24625371290ad` | `likelihood`, `prediction`, `noise`, `density`, `chosen`, `noise_mass`, `density_total` |
| `YM/RG/History.lean` | `33365810cb4e12dac569e2e3b8d5436268614c0f` | `Selected.starts`, `Selected.steps`, `Conv.band`, `Calendar.Fits.delayed`, `partition_eq` |
| `YM/RG/Patch.lean` | `1ba0ee683120d9355e9501b8139a31e8b8b752b8` | shared per-site frames, conditional per-bond predictor choices, `radius=(J+3)L` |
| `YM/RG/PathActions.lean` | `da99ef6eb9a0467e319ea476f6893d64c7b140de` | transported path reads/masks; generated coarse exponents are not bare |
| `YM/RG/Activities.lean` | `68d9b34b5ad48022c1717158da1978f67fffb7c8` | reference+regular+forced density terms persist at coarse stages |
| `YM/Next/UV_STRESS/Bonds.lean` | `c8b6aa0b5c881cd36f909cf55958afb3aa455dc1` | `back S β F(U)=∫S.density β U V F(V)dHaar(V)` |
| `YM/Next/UV_STRESS/Insides.lean` | `09262e4f30631cbd4815295f7a2212fcea20a4ff` | existing Lean `back_product`, `through`, `shadow` with FULL 9×patch radius |
| `YM/Next/UV_STRESS/Influence.lean` | `3e3c59609751583eba977e38d2c92abe49896387` | existing `travel_shadow`, `squeezed_steps`, `avoids_edges`; geometry only |
| `YM/Wilson/Law.lean` | `89ac2a90f9b29bb36145a84001277dd579af7993` | `energy=sum positive faces price`, `bare`, `law`, Haar product and normalization |
| `YM/Extra/MULTISOURCE_TRAJECTORIES/Signals.lean` | `b74a5ab3dca8d4d3d81fad80bff1e3c3c04f4bf2` | insertion products, `total_step`, vacuum normalization, cumulants |
| `YM/Extra/MULTISOURCE_TRAJECTORIES/KernelReads.lean` | `68ea1ca4b257dbb73ca53a754a759c2e1e52edf8` | exact full route tests/pullbacks; its `Probability` section is empty |
| `YM/Extra/MULTISOURCE_TRAJECTORIES/Service.lean` | `1f68214a97e7138ab9b89f0ffeb0235819e397b7` | `Offers` is an explicit strong speculative hypothesis |
| `YM/Extra/MULTISOURCE_TRAJECTORIES/Localization.lean` | `7edb779ed2c0c3546401a9638c39a720cc34d82a` | `project_local` is Haar projection, not selected-law independence |
| `YM/AnalyticNext/CONNECTED_LOG_IDENTITY/Marginal.lean` | `32ef9c834f089176d9a97a2fe3be781bc89b606d` | `Keep.block` explicitly requires a measure-preserving product-marginal input |

Source URL prefix: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ . Related T03 buffered-posterior (written selected-kernel reduction), T03 terminal covariance (existing telescope), and open T03 PRs #10–#13 were rechecked; no upstream PR or edit.

## Finding 1 — exact one-step covariance transfer, for the RIGHT observable direction

Fix N≥1, volume p and j=N−1. Define the source-selected normalized laws P_N and P_j. Let F_A(V) and F_B(V) be **real normalized fundamental plaquette traces** on two coarse positive-axis faces, each in [−1,1], with disjoint four-site sets A,B. Each is gauge invariant and `Interior A` or `Interior B` respectively. Let `S=H.levels.clock.op j p`, β_N=H.β N p N, and

`f(U)=back S β_N F_A(U)`, `g(U)=back S β_N F_B(U)`.

They depend on the full nonlinear predictions, selected shared site/bond tags, and independent **conditional-on-hidden** output noise. They are *not* bare-Wilson copies of the coarse plaquettes and are NOT the reverse-posterior transport of fine T03 insertions. The existing upstream theorem `Next.UVStress.Insides.back_product` gives the EXACT source-defined conditional product identity

`back S β_N (F_A * F_B)(U)=f(U)g(U)`

for every fine U. `Block.density_total` gives `back(1)=1`; `Selected.steps`, `partition_eq` and normalization transfer expectations between P_N and P_j. Therefore

`Cov_{P_j}(F_A,F_B) = Cov_{P_N}(f,g)`.                (A-TRANSFER)

This is a **written source application of an existing Lean theorem**, not a new Lean proof or a claim about the reverse Q_j kernel. In particular there is NO one-step conditional noise covariance to pay for disjoint coarse-support plaquettes; their entire connected covariance is inherited from the interacting fine law of their actual (possibly overlapping) back-pullbacks. Shared site tags have NOT been made artificially independent: `back_product` already handles their correct product/conditional structure when A and B are disjoint.

The *separate existing* `Insides.through` tells us `f` reads only fine links internally supported on `shadow S A`; `g` on `shadow S B`. The full source shadow is union of wrapped fine sites within `9*Patch.radius` of each expanded coarse site. No shorter convenient halo was substituted. If the torus/physical placements are too small, the two shadows can overlap and the next step does NOT apply. Choose p and two faces sufficiently separated that their fine-link read sets E_A,E_B are disjoint. The statement is conditional on such placements, not a claim for every p.

**Directional correction:** A-TRANSFER pertains to coarse plaquette observables transferred forward to the fine law. It does not solve the transport of an arbitrary *fine* continuum insertion backwards through `Q_j`, nor the retained terminal covariance in the T03 telescope. Upstream `back_product` and `through` were already Lean-stated; the exact covariance identity is a standard consequence.

## Finding 2 — a genuine separation-sensitive Taylor-order theorem, but no useful selected-scale bound

At this **last** step, `Selected.starts` makes P_N the actual normalized SU(2) bare Wilson law at β_N, with probability-Haar product prior and `H(U)=∑_{q∈Faces} h_q(U)`, `h_q=price(faceValue(U,q))∈[0,2]`. Put M=#(positive-axis faces) (=6n⁴ for an n⁴ torus). Freeze f and g as the actual β_N back-pullbacks above; now regard them as fixed bounded measurable *functions of U* while varying a separate auxiliary coupling t only in the Wilson density: `P(t)(dU)=exp(−t H(U)) dHaar(U)/Z(t)`. This is an analytical interpolation at the existing selected endpoint, NOT an alternate selected history or a β-varying kernel.

Define a finite *dependency* graph whose vertices are f, g, and all individual Wilson face energies h_q. Draw an edge when two vertex functions may read the same fine Haar link; use the actual `shadow` supports for f/g and the four-link positive-axis face supports for h_q. Let ℓ be the minimum number of face vertices on any graph path from f to g. This is at least one when the fine read sets are disjoint; ℓ grows for separated read regions not bridged by wraparound.

**Written theorem (exact Taylor gap):**
`(d/dt)^k Cov_{P(t)}(f,g)|_{t=0}=0` for each integer 0≤k<ℓ.

Proof: since the finite-lattice Wilson partition and bounded numerator integrals are analytic in real t, the log of their moment-generating function near t=0 generates joint cumulants. Its mixed derivative yields
`(d/dt)^k Cov_{P(t)}(f,g)|_0=(-1)^k κ_Haar(f,g,H,...,H)`,
with k H entries. Expanding H as a sum of faces gives a sum of cumulants with k individual h_q. At k<ℓ, no such tuple can connect the dependency components of f and g. The product-Haar measure gives independence across disconnected sets of fine-link coordinates, and a mixed cumulant of mutually independent components vanishes. No SU(2) character expansion, branch independence, or unproved mixing premise is used. The result is about the *analytic Taylor coefficients at zero coupling*, not finite-t physical decay.

For an arbitrary t≥0 Taylor's integral remainder and the set-partition cumulant formula give the completely explicit (but crude) bound

`|Cov_{P(t)}(f,g)| ≤ ||f||∞ ||g||∞ * B_(ℓ+2) * (2 M t)^ℓ / ℓ!`,         (A-TAYLOR)

where `B_r := Σ_{k=1}^r S(r,k)(k−1)!` is the sum of absolute moment–cumulant partition coefficients, `S(r,k)` Stirling second-kind. Indeed `|κ_t(f,g,H,...,H)|≤B_(ℓ+2)||f||||g||(2M)^ℓ` for all t≥0 because `0≤H≤2M`. Cauchy–Schwarz also yields the trivial **physical** bound `|Cov|≤1` for |f|,|g|≤1.

**Decisive failure in the actual source regime:** `Selected.represents N p N` gives `Conv.band` with `β_N≥hatBeta(N)/2`, while `Calendar.Fits.delayed(N)` gives `hatBeta(N)>1`. Hence `2 β_N M > M ≥ ℓ`. Since `ℓ!≤ℓ^ℓ≤M^ℓ` and `B_(ℓ+2)≥1`,

`B_(ℓ+2)*(2 β_N M)^ℓ/ℓ! > 1` for EVERY ℓ≥1.

Therefore the tempting all-face absolute-Taylor remainder bound (A-TAYLOR) is *strictly worse than* the trivial |Cov|≤1 for **every** selected finest coupling and every separated pair to which the Taylor gap applies. This is a rigorous failure of THIS global-norm method, not a counterexample to actual Wilson clustering or to local/connected polymer expansion. The cancellation in disconnected face clusters is real but globally bounding H before recovering connected geometry destroys it completely. The factor M=6n⁴ is also fatal for volume uniformity, and neither physical-rate nor spectral transfer follows.

A more refined connected polymer/cluster or gauge-specific dynamic estimate would need to preserve face-wise connectivity and signed/normalized cancellations all the way through the source's β_N>1/2 regime; nothing found in the read source discharges this.

## Executed exact structural control

Executed `python3 check_face_chain.py` and `python3 -m py_compile check_face_chain.py` locally, exit 0. The standard-library-only script builds all six positive-axis faces at each vertex of the actual 4D torus, tracks their exact four-link read sets, and uses breadth-first search on shared-link adjacency. For DIRECT bare plaquette-trace supports (not the much larger actual `back` shadows), it checks translated parallel (1,2)-plane faces at distances 1..floor(n/2) in the 0 direction:

- n=5: 3,750 faces; shortest chains 1,2 at offsets 1,2.
- n=7: 14,406 faces; shortest chains 1,2,3 at offsets 1,2,3.
- `B_3=6`, `B_4=26`, `B_5=150`; every gross bound at the lower edge β=1/2 exceeds 1. Output includes exact integer ratios.

This is a finite *support-combinatorics* check of Wilson face geometry. It does not execute the nonlinear RG prediction, SU(2) Haar integrals, a selected history, or a new Lean theorem. The analytical proof above is independent of these finite examples. See sibling `check_face_chain.py` and `face_chain_results.json`.

## Evidence classification, overlap, remaining gates

- **Existing upstream Lean declarations (not compiled here):** `back_product`, `through`, `Block.density_total`, `History.Selected.starts/steps`, and the coupling band and Haar Wilson definitions. The construction of a `Selected` witness is an external hypothesis, not established here.
- **New source-aligned written application:** A-TRANSFER at the finest one-step selected history for a separated pair of coarse plaquette traces, with full shared tags and correct direction. Its ingredients are established standard probability and existing upstream locality/factorization; no priority/novelty assertion.
- **Source-aligned written diagnostic:** Taylor-order vanishing for local back-pullbacks under auxiliary bare Wilson coupling and the proof that the elementary global Taylor bound is unusable for all selected couplings.
- **Executed exact geometry arithmetic:** the five finite-torus face-chain BFS checks, not full Yang–Mills numerics.
- **Not proved:** any nontrivial selected-law spatial decay, independent bound on posterior moments, uniform N/p physical mass, terminal covariance, RG scale increments, continuum limit, reflection/OS spectral gap, or an upstream Lean theorem application via actual compilation.

Previous T03 buffered-posterior work already has the general selected-kernel identity; this run does not repackage it as a discovery. T03 terminal covariance already records the retained endpoint. Upstream back_product itself is not new. Current PRs #10–#13 remain separate and cover curvature response/Hessians/regular-sector tails, not this finite-volume Taylor method; no PR should be opened on the present claim.

**Decision:** NARROW / NO PR. A-TRANSFER is the useful exact source bridge; the globally absolute Taylor route is now **retired**. **Next single discriminating gate:** test whether a *source-justified, connected-face* (rather than total-energy) expansion for the actual `back` plaquette observables can bound their covariance at the selected β_N with constants uniform in p,N and a rate measured in physical units. If the only available estimates require β_N to be perturbatively small, stop rather than claiming a physical result. This remains a hard open task; the result here does not establish its feasibility.
