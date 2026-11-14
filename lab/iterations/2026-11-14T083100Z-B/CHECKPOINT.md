# YM B — non-Abelian strip surgery and selected-law block conditional floor

**Research execution:** 2026-11-14 08:22–08:31 UTC (first B unit), source pin checked 2026-11-14. **Verdict: NARROW** — a new *written, source-specific* 1×L strip minimax/repair construction and a direct normalized conditional-probability lower bound from the actual selected push. **No distance-dependent connected covariance, no full flag healing, no mass-gap result, no Lean compilation.** Numerical quaternion verification: 350 deterministic strip fixtures plus four centre-flux examples; they validate only finite algebraic cases.

## 0. Exact obligation, frozen test and stopping rule (before computation)

The missing physical estimate is: for every selected history, cutoff N, period/volume p, stage 0≤m<N, selected phase, and gauge-invariant bounded physical read observables F_A,G_B with fully charged footprints at physical separation R_phys, prove a normalized covariance bound of the form

    |Cov_{nu_{m,N,p}}(F_A,G_B)| ≤ C_m(norms, footprints) exp(-mu_phys R_phys)

with *independent of N and p* constants in the required regime, and scale composition/terminal covariance/spectral time transfer additionally justified. The target is not known to hold from current source hypotheses.

Relevant source assumptions: History.Selected includes Represents/Conv and StepData.push transfer; Activities.Valid includes signed forced exact-cover (not a positive polymer probability), KBound, and UsesFinal; WardBin.Gas.value compresses identical support/inventory shapes before absolute estimates; Block.noise is a product of strictly positive central noise factors after integrating over the *joint* fine field, site tags and bond tags. Actual conditional law also includes the reference action, all regular terms and signed exact-cover gas through the positive selected fine prior.

**Frozen test:** choose a geometrically nonwrapping 1×L SU(2) plaquette strip embedded in the 4D coarse torus; fix all external/boundary links and vary exactly the L−1 internal vertical links. Test (a) optimal achievable maximum strip plaquette chord given the fixed boundary Wilson holonomy, (b) positive *normalized actual selected-law* probability of such a strip repair, (c) whether its resulting bound decays in physical separation or controls the full connected gas. Stop and archive if only a volume-independent but nondecaying noise floor or a restatement of desired mixing survives. Prior C05–C08 and the exact two-plaquette hostile-flux case were reopened, not counted as new.

## 1. Source receipt and provenance

Primary source HEAD equals historical 3456e5e75cf8d4cd558955a5c7638fba2d68f464 at inspection. Exact pinned blobs:
- YM/RG/History.lean 33365810cb4e12dac569e2e3b8d5436268614c0f: Rep.exponent/eval, History.Conv, Selected.steps, partition_eq and stage coupling band.
- YM/RG/Block.lean b5b53828c5fb3fe94e1a69a4b0a24625371290ad: likelihood, chosen, noise, density, push, noise_mass, isKernel.
- YM/RG/Patch.lean 1ba0ee683120d9355e9501b8139a31e8b8b752b8: KernelChoices.penalty_pos.
- YM/RG/Activities.lean 68d9b34b5ad48022c1717158da1978f67fffb7c8: forced eligible, reads, permit, KBound, admissible, gas.
- YM/RG/Masks.lean 67be3989459e1cba1f9840ab4187c817b6738a4a: flags/touched, inspected, UsesFinal.allReads.
- YM/Next/WARD_BIN/Gas.lean 5664b687f1743ed11fd2ed51a21011aa4fa550b2: shape wall/inventory, fold, series, bucket/vacuum, value (ALREADY upstream Lean theorem).
- YM/RG/PathActions.lean da99ef6eb9a0467e319ea476f6893d64c7b140de: kept is a global-face test; clipped principal and inChannels.
- YM/Planned/ATOM_FORCED_ESTIMATE/Outside.lean aa355a76fb6e2ad1022858fc6a8e9d641b216c3e: ExteriorOK/outsideGas; not a complete full-density factorization.
- YM/Planned/ATOM_FORCED_ESTIMATE/Vacuum.lean 07eb50113576f85d33319a177b01171d08e8f7e8: Book.Cavity requires EXTRA compatibility and does not follow from Selected.
- YM/RG/Push.lean abdd726af67d3be9f556bb6219a3e20442182ae4: push_integral normalization.
- YM/SectorNext/VACUUM_NORMALIZATION/Stripped.lean beae3b9673e67e647e96c88afa584b459a911f82: strictly positive represented density under Selected.
- YM/Gauge/MatrixGroup.lean: source price_range 0≤G.price≤2.

Relevant prior local records: runs/ym_phase2_cavity_selected_2026-11-13/RESEARCH_CHECKPOINT.md, runs/ym_phase2_flux_repair_2026-11-13/RESEARCH_CHECKPOINT.md (especially §§3–7), and runs/ym_phase_ii_forced_gas_2026-11-13/RESEARCH_CHECKPOINT.md. No dormant per-address R_i, uncompressed cancellation tail, or universal single-link repair was resumed. Independent research main still ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6; related PRs #10–#13 still open, so exact novelty beyond these limited reads remains provisional. Source repository and research repository are read-only for this run.

## 2. Constructive non-Abelian 1×L strip minimax (source-matched WRITTEN derivation)

Let b_0,…,b_{L−1} be fixed oriented bottom links, a_0,…,a_{L−1} fixed oriented top links, and v_0,v_L fixed left/right vertical boundary links. Only v_1,…,v_{L−1} are free. Assume L≥1 and an embedded strip with distinct links/faces (not a wrapping torus identification). The plaquette holonomies based at lower left of each face are

    P_i = b_i v_{i+1} a_i^{-1} v_i^{-1}.

Set B_i=b_0⋯b_{i−1}, A_i=a_0⋯a_{i−1} and B_0=A_0=1. Define the fixed *boundary Wilson loop*

    H = B_L v_L A_L^{-1} v_0^{-1} ∈ SU(2).

Define W_i=B_i v_i A_i^{-1} v_0^{-1}; then W_0=1, W_L=H and direct noncommutative cancellation yields

    W_{i+1} W_i^{-1} = B_i P_i B_i^{-1}.

SU(2)'s bi-invariant geodesic class angle θ(g)=arccos(Re g)∈[0,π] is subadditive and conjugacy invariant. Hence

    θ(H)≤ Σ_{i=0}^{L−1} θ(P_i)≤L max_i θ(P_i).

For sufficiency, take any principal Lth root h of H whose class angle is θ(H)/L (at H=−1 select any imaginary unit axis). Put, for *all* 0≤i≤L,

    v_i^* = B_i^{-1} h^i v_0 A_i.

This exactly recovers BOTH fixed boundary links, since h^L=H. Substituting gives P_i(v^*)=B_i^{-1}h B_i for EVERY strip plaquette. Therefore, for source SU(2) chord(g)=sqrt(2(1−Re g)),

    inf_{v_1,…,v_{L−1}} max_i chord(P_i)
      = 2 sin(θ(H)/(2L)).                         (STRIP-MINIMAX)

For source threshold 0<t≤1, all L *strip* plaquettes can be healthy simultaneously iff θ(H)≤L θ_t where θ_t=2 asin(t/2), with a strict positive-margin construction whenever θ(H)<L θ_t. No assertion about any of the OTHER four-dimensional plaquettes incident to these links. In particular for arbitrary boundary H, a uniform strictly-good strip geometry is possible if L θ_t>π, provided the torus is wide enough for this nonwrapping strip. The prior two-plaquette case is L=2; L=4,t=1 repairs even boundary H=−1 with strictly positive margin, whereas L=2,t=1 cannot. This is a constructive sufficiency within a **one-plaquette-wide strip**, NOT a general rectangular-surface repair theorem.

The statement of exact minimax and explicit internal-link optimizer is a newly written, source-specific elementary SU(2) result; no source Lean proof or complete novelty literature review has been done.

## 3. Fully normalized selected-law conditional comparison (source-matched WRITTEN derivation)

Fix selected N,p,m<N, selected output level m, coarse link block J of k finite links. Let λ=calendar.kernel.penalty>0, β=β(N,p,m+1)>0, κ=λβ, Z_κ=∫_SU2 exp(−κ price(g))dH(g). Source price∈[0,2] and 0<Z_κ≤1 give, for every g,

    q_κ := e^(−2κ)/Z_κ ≤ φ_κ(g):=exp(−κ price(g))/Z_κ ≤ Q_κ:=1/Z_κ,
    Q_κ/q_κ=e^(2κ).

Do NOT replace the hidden law by bare Wilson or independently sample tags: source Block.density is the sum over complete t=(site tags,bond tags) of likelihood(U,t) times the product of φ_κ(V_e prediction_e(U,t)^−1). Block.chosen sums likelihood to one for each fine U. History.Selected.steps pushes the complete positive normalized fine law ν_{m+1}, including signed gas cancellation, reference action, regular terms, and branch masks. For fixed exterior η=V|_{Jᶜ}, the conditional hidden posterior π_η is the **joint** fine-field/tag law weighted by the outside-link likelihood product. The conditional block density is therefore

    γ_J^η(W) = E_{π_η}[ ∏_{e∈J} φ_κ(W_e prediction_e(U,t)^−1) ].

For arbitrary η,W (continuous strictly positive densities), this supplies the actual selected-law *pointwise* estimate

    q_κ^k ≤ γ_J^η(W) ≤ Q_κ^k.                   (BLOCK-FINITE-ENERGY)

For any TWO exterior configurations η,ζ and any fixed interior event E⊂SU2^J,

    γ_J^η(E) ≤ exp(2κk) γ_J^ζ(E),
    TV(γ_J^η,γ_J^ζ) ≤ min(1−q_κ^k, tanh(κk)).    (TWO-BOUNDARY)

The first TV bound uses common Haar density q_κ^k; the second follows from two-sided RN ratio ≤e^(2κk). These inequalities are normalized, volume- and cutoff-independent at FIXED STAGE m for fixed k after the coupling band κ≤2λ hatBeta(m+1), hence q_κ≥exp(−4λhatBeta(m+1)). They do NOT decay with separation. Increasing k makes both bounds nearly vacuous. The TV comparison is for the SAME fixed interior event E; a 'good-strip' event depends on the exterior and can be empty for hostile boundary holonomy.

**Source shape-compressed dual expression:** R=rep(N,p,m) satisfies, pointwise,

    ν_m(dV)/dH(V) = Z_m^−1 exp(R.exponent V)
       * WardBin.Gas.fest(flags(R.p.threshold,V), WardBin.Gas.vacuum R.activities V).

Conditioning this complete positive density on Jᶜ gives exactly the same γ_J^η. The individual WardBin.vacuum buckets may be signed; the complete fest is strictly positive for a Selected history and MUST NOT be split into independent positive polymer factors. This bridge follows from the existing upstream source identities and ordinary Bayes/Fubini; classify as *new written source application*, not as a novel general abstract theorem or Lean result. It is a way to get rigorous baseline comparisons without taking absolute values of arbitrary signed labels.

## 4. Explicit boundary-compatible multi-link success probability

For any fixed exterior whose strip boundary H satisfies θ(H)≤L θ_s for some 0<s<t, the construction in §2 has all L strip plaquettes with chord≤s. Every strip face contains at most TWO free internal vertical links. If each free link lies within group chord distance ε=(t−s)/3 of its optimizer, the triangle inequality keeps every strip plaquette chord<t. Such a product of L−1 SU(2) Haar balls has mass b(ε)^(L−1), where

    α_ε=2 asin(ε/2),
    b(ε) = [α_ε − (sin(2 α_ε))/2] / π >0.

Applying BLOCK-FINITE-ENERGY with J={v_1,…,v_{L−1}} gives an actual, **normalized** selected-law estimate for every fixed outside field η:

    γ_J^η(all L strip plaquettes chord<t)
      ≥ [q_κ b((t−s)/3)]^(L−1).                 (STRIP-REPAIR)

If L θ_t>π, choose s=2sin(π/(2L))<t; then θ(H)≤π=Lθ_s holds for **all** boundary Wilson holonomies and the right side is strictly positive uniformly over all outside fields. For L=4,t=1,κ=1, the explicit conservative floor q≥e^(−2) gives ε≈0.078211, b(ε)≈1.01476e−4 and a resulting lower probability ≈2.59e−15. The latter is merely an illustrative numeric evaluation of a true analytic floor, not a numerical prediction for a selected history with κ=1.

The absolute floor is exceptionally poor: it decays exponentially in L, and κ grows with the source stage coupling. A nonwrapping strip of the required L may not fit in every finite period p. Neither the uniform geometry nor the probability is a cutoff/scale-uniform **physical connected correlation** estimate.

**Exterior gas and inspected halo:** for this J, let X(J) contain all endpoints of J and every site of every 4D plaquette containing a link in J. For fields differing only on J, flags outside X(J) agree. Any forced address with support disjoint X(J) has the same K_i by source UsesFinal (one may charge inspected(support)); thus its WardBin shape bucket is unchanged, and the previously derived protected outsideGas(A,R.p,X(J),−) identity applies. Crucially *other* 4D plaquettes in X(J) can become bad under the surgery, and crossing addresses can change eligibility, inventorial coverage and signed cancellation. The full gas, path.inChannels (including globally tested kept), additive reference terms and its local conditional normalizer need not factor or stay fixed. No independence of defects has been inferred.

## 5. What is and is not gained

**Gained:** source-defined and explicitly non-Abelian sharp minimax for a restricted long strip; a boundary-compatible multi-link repair with positive Haar margin; source-derived normalized selected-law block conditional bounds for arbitrary exterior, without a per-address cavity hypothesis, and an exact reason WardBin compression and the full positive law must be retained.

**Not gained:** an influence that shrinks with physical separation, a connected long-range flag/loop response bound, an estimate on cross-shell signed activities relative to the full conditional normalizer, a uniform repair of actual 4D site flags, selected-scale contraction, or a spectral gap. A positive finite-energy floor alone does not imply mixing of the retained hidden fields or endpoint. This makes the **next precise missing dynamical estimate** a *relative two-boundary response across a protected shell*, after integrating the complete exp(reference+regular)×compressed signed gas, with constants uniform in N,p and a physical-distance rate. No supplied declaration proved such a relative shell response.

**Next bounded falsifier (for coordinator):** on one nonwrapping 1×L strip with its complete inspected X(J), compare full conditional density/normalizer under two gauge-invariant boundary Wilson data sets. Separate the unchanged shape buckets outside X from all crossing-shape, reference and regular costs. Can the actual KBound+path budgets bound the *relative difference* by a quantity that decreases with shell width, after respecting exact-cover signs? Stop immediately if the only possible step requires adding the desired normalized mixing/relative cavity hypothesis. Do not optimize q_κ or repeat geometry merely to improve a tiny success probability.

**PR recommendation:** HOLD/NARROW: a self-contained exact strip minimax may merit formalization in a separate small source-specific scope, but no physical estimate or upstream novel Lean lemma has been established. Check the full existing theorem overlap before proposing any PR.

## 6. Reproduction and evidence classes

Locally executed in this run:
- python3 /mnt/data/ym_b_strip_20261114/verify_strip_minimal.py
- python3 -m py_compile /mnt/data/ym_b_strip_20261114/verify_strip_minimal.py
- prior exploratory full script verify_strip.py (350 noncommuting fixtures; independently reached same thresholds).

Reproducer saved as verify_strip.py in THIS artifact directory is the exact executed minimal script above (named verify_strip_minimal.py in local scratch); verification.json is the captured output. Seed 20261114; 350 numerical noncommuting random configurations across L=1,2,3,4,5,7,8; separate H=−I tests for L=2,3,4,8. Maximum finite word identity error ~6.99e−8, fixed-boundary error ~4.94e−8, minimax residual ~1.90e−14 (floating arccos near 1). The analytic formulas and conditional law inequalities are **written arguments**, NOT established by those floats or Lean. No selected history sampled; no continuum inference. No tests or paid external requests were run on the upstream project.

Final status: NARROW / source-specific written geometry + selected-law normalized finite-energy comparison. The physical bottleneck is unchanged.