# F001-U3 — Rooted SU(2) holonomy exchange: verified finite feasibility, no new dynamical leverage

**W3 discovery, third and final authorized F001 unit · complete, not independently reviewed.** Original words: “Follow the disagreement, not both entire worlds.” The frozen question was whether a single relative-root SU(2) frame can swap a genuine local loop contrast, preserve a distant disjoint loop contrast, and obey the full positive bare Wilson pair law without the U2 independent-frame collapse. **Scientific assessment: exact finite feasibility passes, decision_leverage=none for a novel YM mechanism.** Novelty: tree/loop/Barker overlap with established work; any residual novelty unverified.

## Narrative and evidence boundary

The original story asks whether a *difference* between two physical situations can be isolated and interrupted without exchanging both worlds. The translation is a rooted local plaquette holonomy with an external untouched plaquette trace. It preserves the local-vs-distant contrast but substitutes a chosen root, a three-edge tree and a reconstructed closing link. The ensuing five neighboring face interactions per copy are real, not removed by changing representation. We tested the **bare n=4 four-dimensional Wilson endpoint**, *not* the original source selected-history problem with shared tags, conditional normalizers, PathActions and Activities full reads, reference/regular terms and signed exact-cover gas. A finite exchange identity is not a long-distance covariance estimate.

Pinned primary code read directly: yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464, YM/Wilson/Law.lean (energy, bare, prior, law), YM/Gauge/MatrixGroup.lean (price, probability Haar, two-sided invariance), YM/Lattice/Faces.lean (faceValue, face_gauge); YM/RG/History.lean and YM/RG/Activities.lean establish why selected law cannot be silently substituted. Exact upstream blob hashes are in SOURCE_MANIFEST.json. This work is a **written** source-aligned calculation and executed numerical controls, not a Lean compilation.

## Setup, signs and base measure

Finite torus: 256 sites, 1024 stored positive links, 1536 positive-axis faces. For SU(2) unit quaternion q, the defining-representation price is 1−q₀ = 1−ReTr(q)/2. The independent-copy reference is product **probability Haar**, with pair density proportional to exp[−β(E(U)+E(V))], β≥0. Full E sums all 1536 positive face prices.

B is the (0,1) face at (0,0,0,0); G is the (2,3) face at (2,2,2,2). **Complete B reads**: ((0,0,0,0),0), ((1,0,0,0),1), ((0,1,0,0),0), ((0,0,0,0),1). **Complete G reads**: ((2,2,2,2),2), ((2,2,3,2),3), ((2,2,2,3),2), ((2,2,2,2),3). These sets are disjoint.

For the oriented B square +0,+1,−0,−1, let W = U(x,0) U(x+e0,1) U(x+e1,0)⁻¹ and let L=U(x,1) be the **stored positive closing link**. H = W L⁻¹. Draw a single Haar r and propose H′_U=r H_V r⁻¹, H′_V=r⁻¹ H_U r. All tree/exterior links stay fixed; reconstruct stored links as L′_U=(H′_U)⁻¹ W_U, L′_V=(H′_V)⁻¹ W_V. **Orientation matters:** W⁻¹H′ is the oriented negative closing edge, not the stored positive link.

For fixed r, this map is an involution on (H_U,H_V), preserving product Haar by conjugation and swapping two Haar coordinates. Under independent gauges g and h at all sites the root variable transforms r↦g(x) r h(x)⁻¹, so Haar averaging makes the proposal gauge-equivariant **in distribution**. The local F=ReTr(H_B)/2 differences negate, while external G is unchanged; Q=(F_U−F_V)(G_U−G_V) negates *if accepted*. This is the standard change-of-variables structure, not a new switching theorem.

Exactly **six positive faces per copy** include the changed stored closing link. The B face contribution cancels in the **two-copy sum**, by trace invariance under conjugation. Therefore the full ΔE is the sum of five neighboring face-price differences **in each copy**, with orientations and original/changed links fully included. The exact pair-weight ratio is exp(−βΔE) and fixed-r Barker p=1/[1+exp(βΔE)] obeys detailed balance. No 20-face U2 formula is reused.

## Actual executed tests, full energy and falsifier

Executed Python3+NumPy: python3 diagnostic.py > diagnostics.json, fixed seed 20261115. Source and actual numerical output are committed here. All 1536 faces are enumerated. A full-lattice E computation independently checks the restricted six-face defect; U and V receive **independent nontrivial site gauge transformations**, with the coupled r changed accordingly. Eight independent categories (involution, unit quaternion, full energy, F sign, G preservation, gauge covariance, energy gauge invariance, Barker log balance) passed 24/24 each. Maximum |ΔE_local−ΔE_full| was 2.29e−14; gauge covariance max coordinate error 9.99e−16; Barker log balance error 1.14e−13.

A pure-gauge flat pair in different frames has |ΔE|≤7.8e−15 with p≈0.5 at β=40: U2’s artificial four-independent-frame obstruction is gone. A constructed **nonzero local and distant contrast** with identical isolated-defect neighborhoods has F_U=0.91308894, F_V=0.98384369, G_U=0.89156829, G_V=0.98006658 and Q=0.00626167, yet ΔE≈0 for every tested r. This is a trivial relabelling of independent isolated defects; it does not supply a connected physical signal.

For the *noncommuting* prescribed nearflat family, all link rotations are O(β⁻¹/²), with different root/tree/staple rotations and a genuinely nonzero exterior G. β values 1,2,4,8,16,64,256 each used 1200 independently sampled Haar frames. Empirical acceptance was respectively 0.5281, 0.5345, 0.5321, 0.5346, 0.5245, 0.5293, 0.5320, frame-Monte-Carlo SE about 0.0031–0.0034; Q sign flipped for every proposed map. But the exact family has

- F_U−F_V = cos(0.70/√β)−cos(0.31/√β) ∼ −0.19695/β;
- G_U−G_V = cos(0.57/√β)−cos(0.16/√β) ∼ −0.14965/β;
- Q ∼ 0.0294735675/β².

Thus Q=1.1457e−4 at β=16 and 4.50e−7 at β=256; acceptance-weighted Q values were −6.01e−5 and −2.39e−7. O(1) proposal acceptance for these *hand-constructed* states gives no O(1) contrast, no law-typical probability, and no distance-dependent suppression. A single fixed generic nonflat pair gave Haar-frame mean acceptance 0.3882 (β=1) to 0.3074 (β=16); it is not a Wilson equilibrium sample and is exponentially atypical at large β. See exact individual sample statistics/uncertainties in diagnostics.json.

## Prior art, falsifier outcome, and decision

Targeted primary literature: Mathur–Sreeraj, Phys. Rev. D 92, 125018 (2015), on non-Abelian loop/string coordinates; Mathur–Rathor, arXiv:2109.00992 (published Phys. Rev. D 107, 074504, 2023), on plaquette loops and gauge fields; Leme–Oliveira–Krein, Eur. Phys. J. C 78, 656 (2018), on truncated maximal-tree SU(2) Monte Carlo; Peskun, Biometrika 60 (1973), on acceptance choices. These establish substantial **overlap** for the elementary tree/Haar/Barker pieces. This is a limited primary abstract and source check, not a complete publication novelty audit or human peer review.

**Falsifier result:** no defect in the advertised measure, sign, gauge covariance or six-face accounting was found. But no new source-specific control of **nonzero connected response** beyond standard tree/Barker and designed configurations survived. The exact nonzero, p=1/2 example is a symmetric-background relabelling; the interesting nearflat witness has Q shrinking as β⁻². There is no source-selected conditional mixing bound, full signed-gas conditional normalized exchange law, or physical-distance rate. Therefore record **decision_leverage=none**, no F001-U4, and send this exact artifact to independent different-worker scientific and narrative review before the stop/synthesis decision. Do not call this a YM mass-gap proof or a new Lean theorem.

**Limits:** Finite source endpoint and written algebra, floating-point exact-finite controls, Monte Carlo over r *conditioned on deterministic configurations* (not Wilson law sampling), incomplete literature survey, no formal compilation, no selected-history physical model, no physical unit/OS/spectral claim. Model independence has not been established; the assessment here is not human peer review.
