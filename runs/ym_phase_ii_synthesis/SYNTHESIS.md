# Yang–Mills Phase II: four-track synthesis and decision ledger

**Date:** 2026-11-13 (US Eastern; run checks overnight UTC 2026-11-14)  
**Scope:** one-time read-only synthesis. No repository write, pull request, issue, comment, or scheduled follow-up.  
**Evidence method:** all four completed run results retrieved through the Automations `peek` interface; upstream and research revision and pull-request status rechecked through the default GitHub connector; selected source declarations and existing T03/T04 research records inspected. **The workers' separate execution artifacts were not mounted here, so their reported tests and full derivations were not independently replayed.**

## 1. Source manifest and review state

| Item | Revision or state | Confidence and role |
| --- | --- | --- |
| `yang-mills-group/OpenAI-YM-20261028` | `3456e5e75cf8d4cd558955a5c7638fba2d68f464` | Connector's latest indexed commit and same pinned upstream source. |
| `rohanarun/yang-mills-mass-gap-auto-research` | `ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6` | Connector's latest indexed main commit. This does not incorporate unmerged open PR branches. |
| Research PRs #4–#9 | merged on Nov 13, 2026 | Prior merged base, not active proposals. #1–#3 also merged. |
| Research PR #10 | open; head `6d77c16f53659d842503ce44147d00dd3f159f4e` | Local plaquette-moment / curvature propagation. Contains four Lean-checked local source bounds; full probability/geometric application written only. |
| Research PR #11 | open; head `5f41029f18f89695cb0867f612ca5ecd33985054` | Posterior Hessian and negative noise-only curvature control. Written source-aligned derivation, finite checks. |
| Research PR #12 | open; head `ac461fb132186393e184fb99aaf57773e5ced88a` | Averaged posterior curvature identity and comparison-law obstruction; **stacked on #11**, not independent of its branch. |
| Research PR #13 | open; head `6294b3c3fcc153b69ad9474b92f30e8d300c3a2f` | Direct regular-sector spatial tails and conditional perturbation. Overlaps Phase II locality audit. |

Pinned upstream links: [History](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean), [Block](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Block.lean), [Activities](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Activities.lean), [UV support Influence](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Next/UV_STRESS/Influence.lean), [Decay](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/EveryPhase/Decay.lean), [Exterior forced gas](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Planned/ATOM_FORCED_ESTIMATE/Outside.lean), [unforced gas deletion](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/SectorNext/VACUUM_NORMALIZATION/Gas.lean).

Existing research [T03](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6/auto-research/tracks/T03-infrared-estimates.md) and [T04](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6/auto-research/tracks/T04-limits-and-scales.md); [connected-source bridge](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6/auto-research/general/2026-11-11-T03-connected-source-bridge/README.md), [buffered posterior](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6/auto-research/general/2026-11-11-T03-buffered-posterior/README.md), and [terminal covariance](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6/auto-research/general/2026-11-11-T03-terminal-covariance/README.md).

## 2. Evidence taxonomy used here

- **SOURCE-MATCHED PROOF:** a theorem or declaration already in pinned Lean upstream, within its actual source assumptions. We inspected the declaration or file; this run did not compile its transitive proof closure. Examples: `Influence.travel_shadow`, `squeezed_steps`, `avoids_edges`, `sufficient` and `Insides.through`; `Decay.inverse_square` is a polynomial spectral estimate, not exponential decay.
- **SOURCE-ALIGNED WRITTEN DERIVATION / ALGEBRAIC IDENTITY:** an exact probabilistic/combinatorial relation argued from source definitions, but the present application is not Lean-certified or independently reviewed. Exactness of identity is not an estimate for an actual selected history. Examples: joint-orbit leakage covariance bound, reverse-kernel covariance telescoping (already T03), marked deletion, and the annealed denominator cancellation.
- **TOY FALSIFIER:** finite-state, rational, continuous SU(2) comparison-law, or realizable SU(2) *flag geometry* test. It refutes a proposed implication from incomplete premises, **not** a statement about the actual selected Yang–Mills law. Test outcomes are from worker checkpoints, not newly rerun by this synthesis.
- **SPECULATION / MISSING DYNAMICAL ESTIMATE:** an inequality whose quantifiers and costs are proposed but not proved for the selected construction. These are research targets, never evidence of a physical gap.

## 3. Cross-track findings

### A. Gauge-invariant joint-loop response

**Algebraic, source-aligned:** For the joint actual hidden fine-field-plus-tag law and a distant observed output block B, define

`J_P(F_A;B) = E_P |E_P[F_A | V_B] - E_P[F_A]|^2`.

For square-integrable bounded observables measurable at B, `|Cov_P(F_A,G_B)| <= sqrt(J_P(F_A;B) Var_P(G_B))`. Integrating unobserved output noise retains normalized fine/tag coupling, not a pointwise posterior supremum. This does not imply an estimate on J.

**Toy falsifier:** For based SU(2) loops `a,b`, `psi = Re(ab)-Re(a)Re(b)` detects joint conjugacy-orbit information. Under positive gauge-invariant comparison density `1+epsilon*psi*Re(c)` for a separate loop c: `E[Re(c)|Re(a),Re(b)]=0` but `E[Re(c)|a,b]=epsilon*psi/4` and `Cov(psi,Re(c))=3epsilon/64`. Independent central noise multiplies the covariance for three edge-disjoint plaquette loops by `(I_2(kappa)/I_1(kappa))^12`: perimeter, **not distance**. The density has an inserted long-range term; not a selected YM history. Reported Q8 exact checks do not change that scope.

**Gap:** Show `J_{P_{j,N,p}}(F_A;B) <= C_F^2 exp(-2 mu d_phys(A,B))`, or a weaker observable-specific integrated covariance at a common physical mu>0 with uniform cutoff/volume/scale control. Track all joint word-trace/spin-network supports and their common site tags. Existing T03 joint-orbit and buffered-posterior records already identified the orbit and no-distance issue. New contribution: a precise averaged L2 criterion and diagnostic comparison model; not a new gauge representation theorem.

### B. Multiscale transported covariance

**Upstream source proof, directional:** `Influence.lean` establishes a shrinking *forward blocking observable-pullback* dependence cone under its schedule. It does not show that the reverse conditional kernel `Q_j(V,dU) = k_j(U,V)v_{j+1}(U) dmu(U)/v_j(V)` is spatially mixing. The reverse Q contains the entire interacting fine-field density.

**Already-known algebraic identity (T03, not new):** After engineering-factor correction `f_{s,j}=a_j^{-D_s}r_{s,j}`, one has `f_{s,j}=Q_j f_{s,j+1}`. For two insertions: `Cov_{P_N}(F,G)=Cov_{P_0}(f_0,g_0)+sum_{j=0}^{N-1} E_{P_j} Delta_j`. The first term is an interacting growing-volume coarse endpoint, not a scalar.

**Toy falsifiers:** A 64-level exact binary local-noise recurrence retains covariance >1/8 (reported numerical endpoint ~0.166797). A finite-range nearest-neighbor model has exponential decay in each lattice's units but physical rate collapses on refinement (reported 6th-step correlation at fixed physical distance 2 ~0.99726). A strictly local forward kernel does not guarantee a local reverse posterior (reported exact response `336/943`).

**Missing:** A common physical `mu>0`, time/scale-consistent observable halos, endpoint decay, and absolutely summable increments; then a sound T04 passage to the selected continuum, infinite-volume physical heat pairing. The upstream `Decay.inverse_square` is polynomial and does not give positive spectral threshold.

### C. Arbitrary-background direct action locality

**Source-aligned written theorem candidate, NOT upstream Lean proof:** For `T=R.path.inChannels + R.activities.additive`, the audit proposes

`|Delta_e Delta_f T(V)| <= A_p exp(-sigma_p D/4) + A_E exp(-sigma_E D/[2(4B+2)])`

conditional on fixed-stage `Rep.Lawful` path and activity budgets, with correct inspected-mask halo, signed-channel link reads, connected-cover footprint and periodic torus geometry. Reported 14,000 periodic-distance and 500 cylinder controls passed. The proof still needs checked link-read mapping, quadratic-row absolute rearrangement and complete regular-footprint witnesses. This is a *direct* mixed variation of part of the exponent, not the normalized log gas or correlation.

**Tension with T03/PR #13, not contradiction:** T03 connected-source bridge already Lean-checks an abstract cover-budget separation inequality. PR #13 already includes direct regular-sector spatial tails and a conditional perturbation estimate. The novelty available here, if any, is a **stronger all-background, source-specific complete reference-plus-regular statement** with a checked precise halo and absolute-series proof. The shrinking threshold inflates constants (reported from ~20 to ~24 million as threshold shrinks from 1 to 10^-6 at a chosen relaxation), so fixed-stage locality gives no regulator-uniform physical rate.

### D. Signed forced exact-cover gas

**Source-aligned written marked deletion identity:** When each nonzero forced address is eligible, complete covers have mutually disjoint supports and exactly cover `F(U)`, then for flagged `x` the sum of signed marked terms `K_i(U) O_i(U)` over inventory-owning `i` reconstructs `G(U)`; for unflagged x the sum vanishes. With suitable absolute summability:

`sum_{i: x in I_i} K_i O_i = 1_{x in F(U)} G(U)`.

The upstream `Outside.lean` presently defines `outsideGas`; it does **not** contain a Lean proof of this marked identity. Nor can `Gas.omitted` for an optional-empty **unforced** gas be directly applied to a forced exact-cover gas. The forced gas permits signed coefficients; individual marked terms need not be positive.

**Exact algebraic cancellation:** With the positive *complete selected* law `dnu = Z^-1 exp(c-T)G dmu` and `W_i=K_i O_i/G` wherever `G>0`, `E_nu |W_i| = Z^-1 int exp(c-T)|K_i O_i| dmu`. A tiny pointwise `G` cancels upon annealed averaging. This is the most promising sharpening of the failed worst-case ratio strategy, but cancellation is only an identity.

**Unproved dynamical hypothesis:** Let `R_i = Z^-1 int exp(c-T)|O_i| 1_{eligible_i} dmu`. Derive an **integrated cavity estimate with enough weighted address-counting reserve**, e.g. `R_i <= C_m exp(tau_m q_i)` against the actual `KBound` mass weight and `tau_m < sigma_m`, with constants uniform in the required cutoffs, volumes, and stages. The precise inference to an exponential tail requires `p.mass(supp_i)` to dominate the chosen `exp(sigma_m q_i)`, and the per-site weighted `KBound` sum; a per-address pointwise bound alone, without counting, is insufficient.

**Toy falsifier:** Rational signed covers on flags from actual 4D SU(2) center-link configurations have a long bridge whose tiny absolute coefficient preserves order-one *relative* cross-ratio (1+theta). With theta=-99/100, reported normalized signed cavity total variation is 199 even while the coefficient mass certificate is <6.7e-5. The flag geometry is realizable but the assigned coefficients are **not** the constructed selected YM law. Conversely a rare worst-case background can be suppressed under the actual normalization; this motivates, but does not prove, the annealed route.

## 4. Apparent contradictions and their resolutions

| Apparent contradiction | Resolution |
| --- | --- |
| Proved shrinking forward cone vs observed long-range posterior response | Forward pullback locality is a statement about *which inputs a fixed output reads*, not conditional independence of those inputs after weighting by a correlated fine-field prior. Reverse Q is a different operator. |
| Local direct `T` vs order-one long forced-gas cross-ratios | `log v = c - T + log G`. Bounding mixed differences of `T` does not bound `log G`, and bounding either fixed-field log curvature does not bound integrated physical covariance. |
| Tiny `G` causes huge pointwise cavity ratios vs annealed cancellation | Pointwise supremum and integrated absolute influence are different. In the latter `G` cancels exactly; `O_i` still needs a weighted bound, and signed cancellation prevents probabilistic interpretation of marked coefficients. |
| Exponential decay per lattice scale vs no uniform physical rate | `mu_phys,j=mu_lattice,j/a_j` must have a positive common lower bound (with normalized physical distances and scaled operators). Merely showing `mu_lattice,j>0` for each j says nothing uniform. |
| Noise kills separate traces yet joint invariant remains correlated | Separate characters omit relational orientation information; joint based-loop words/spin networks carry it. Perimeter damping does not create separation damping. |
| Source abstract connected-coefficient decay vs no physical mass gap | Local coefficient decay leaves covariance of normalized one-marker ratios under `P_j`, and the terminal covariance, uncontrolled. Phase/limit/spectral bridges still open. |

## 5. Integrated conditional theorem target (speculation, NOT a proved Yang–Mills estimate)

Fix the SU(2) selected history and physical insertion class. A sufficient (not necessary) design is: there exist `mu>0`, `alpha>0` such that for each fixed pair of physical local insertions `F,G` there is `C_{F,G}<infinity` independent of UV cutoff `N`, volume index `p`, and stage `j`, and for every admissible `N,p`,

1. `|Cov_{P_{0,N,p}}(f_0,g_0)| <= C_{F,G} exp(-mu d_phys(F,G))` (transported supports and adjoint/reflection costs controlled).
2. `|E_{P_{j,N,p}} Delta_j| <= C_{F,G} a_j^alpha exp(-mu(d_phys(F,G)-h_{j,N,p})_+)` for every `0<=j<N`.
3. A uniform **halo-weighted summability**, e.g. `sup_{N,p} sum_{j<N} a_j^alpha exp(mu h_{j,N,p}) < infinity`; this is more flexible than asserting that all posterior halos are uniformly bounded.
4. The exact represented insertions are identified with the required continuum vacuum heat pairings; convergence, phase selection, reflection/adjoint and vacuum subtraction preserve a *common* positive time rate on a dense centered state family. This fourth step is indispensable for a mass-gap conclusion.

Then the finite correlation bound follows from telescoping and `exp[-mu(d-h)_+] <= exp(mu h) exp(-mu d)`. This **conditional implication** does not prove any of (1)–(4). An alternative fully integrated log-partition method could bypass the same decomposition only if it supplies equivalent normalized dynamical and physical bridges.

For spectral completion the T03 target is: on the selected reconstructed Hilbert space, there exists one `m>0` and a dense subset `D⊂Omega^perp` such that for every `psi∈D` some finite `D_psi` controls `0<=<psi,(exp(-tH)-P0)psi><=D_psi exp(-mt)` for all physical times `t>=t0`. The identification and limit transfer are not a consequence of spatial decay alone.

## 6. Ranked next tasks and acceptance gates

**1 — Joint-orbit posterior response on the actual law (highest direct physical leverage; high risk).** Fix one scale, two based neighboring plaquette loops and one remote loop. Track the actual shared tags/footprints and write the exact `J`/two-replica integrals for the selected positive input law. Decide whether any existing source theorem controls their large-distance integral. **Pass:** one distance-dependent, genuinely source-derived normalized covariance inequality uniform in volume/cutoff at that stage. **Fail/archive:** only perimeter noise, separate-trace screening, or an assumed prior-mixing hypothesis.

**2 — Weighted forced-gas cavity (targeted dynamical bottleneck).** First Lean-check the marked exact-cover identity with countable absolute rearrangements; then test whether source `KBound` and selected `History` give a normalized `R_i` bound, including address counting, signs and actual flags. **Pass:** derived `R_i` growth rate with positive reserve against support mass, not merely denominator cancellation. **Fail/archive:** a synthetic ratio bound or a small absolute coefficient without a normalized comparison.

**3 — Small formal locality lemma (highest near-term engineering feasibility).** Diff PR #13 before coding. Target a reusable generic weighted-cylinder estimate or exactly the missing regular masked-additive footprint proof. Then link-read/quadratic rows. **Pass:** Lean `--trust=0`, source imports and correct constants, a truly incremental theorem over #13; source proof or complete reviewed derivation. **Fail/narrow:** repeats `CoverDecay.lean` or #13 without distinct stronger statement.

**4 — Multiscale transport/T04 (dependency-gated).** Specify `h_j`, `a_j`, and the common physical rate in a bounded conditional theorem, audit finite cutoff-to-continuum transfer, then test a genuine selected-law one-stage estimate if #1 or #2 succeeds. **Pass:** endpoint plus increments at one rate with no vanishing uniformity and an identified spectral bridge. **Fail:** forward support locality relabeled as Q mixing, positive lattice-unit rate, or another scalar-noise recurrence.

## 7. PR recommendation

**Overall: NARROW, BUT HOLD OPENING ANY NEW PR TODAY.** NO to a PR asserting physical exponential decay, a mass-gap criterion application, full posterior mixing, or a new upstream theorem on this evidence. YES eventually only to a small verified, source-specific incremental artifact (most plausibly a marked forced-gas exact-cover lemma, or nonduplicative regular/reference sector locality) after it compiles and is compared against PR #13. A research note that accurately documents the negative controls is also defensible, but duplicating the T03/T04 ledger is not.

## 8. Evidence limitations and provenance

All four completed workers were accessible and their result IDs matched their latest recorded runs. The four reports described independent local test scripts, results and checksum bundles. The paths they linked belong to their automation containers and were **not present in this synthesis container**. Consequently neither their exact test counts nor any claim of Lean checking by these workers is independently certified here. The GitHub recheck and specific source-declaration inspections were executed afresh in this synthesis. The effort/model selector was not exposed; no model change was made or implied.

The external Yang–Mills group's November 10 assessment says the October construction is not a mass-gap proof, consistent with the repository's own scope statement. This ledger claims no mass gap and no uniqueness of all infinite-volume phases.
