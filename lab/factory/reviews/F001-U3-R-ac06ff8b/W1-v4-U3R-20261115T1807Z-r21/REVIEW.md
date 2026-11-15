# Independent W1 scientific and narrative review — F001-U3

**Corrected canonical report:** Numerical envelope corrected before gateway completion; the earlier REPORT.md is superseded, retained immutably.

**Exact target:** F001-U3 discovery, W3, immutable commit [ac06ff8ba06d75344dc288dc4aae7d6b65374ac6](https://github.com/bombadil-labs/ym-frontier-lab/commit/ac06ff8ba06d75344dc288dc4aae7d6b65374ac6).  
**Review task:** F001-U3-R-ac06ff8b; admitted v4 attempt W1-v4-spec-U3R-20261115T1807Z-r21.  
**Verdicts:** scientific **correct-with-scope**; narrative **faithful**; decision leverage **none**; novelty **overlap/uncertain**. Independent assistant review, not human peer review. No new Lean compilation or physical-rate proof.

## Frozen question and what would falsify it

The approved source question was whether an exchange of *one rooted SU(2) plaquette holonomy between two independent copies* under **one** relative Haar frame, paid for by the **full positive bare Wilson pair density**, can (i) avoid U2's unrelated-frame flat-orbit acceptance collapse, (ii) reverse a nonzero local-loop contrast, (iii) preserve a disjoint outer-loop contrast, and (iv) yield something more informative than familiar tree-variable and Barker identities. Source task: F001-S2 frozen U3 packet @ c7a5b1caae959ebcb1acca22f22ac0a12cf12dcf.

Decisive falsifiers: failure of the map's oriented closing-link inverse, Haar Jacobian/involution, independent gauge coupling, full-positive-face energy accounting, or the absence of **nonvacuous source-specific connected-response leverage** beyond ordinary feasibility. The latter scientific stop is met even though the algebraic map passes.

## Independent audit, not a paraphrase

I fetched the pinned upstream primary Lean files at yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464. Wilson/Law.lean defines energy as the sum of prices over positive faces, probability product-Haar prior, bare exp(-β energy), and normalized law; MatrixGroup.lean supplies 1-ReTr/2 for SU2 and two-sided Haar invariance; Faces.lean supplies the oriented face and its gauge conjugation rule. History.lean separately defines the represented history eval as exp(exponent) * activities.gas; Activities.lean makes clear why a signed exact-cover gas is not a positive Wilson transition law. Blob SHAs, declaration locations, original narrative and literature are in SOURCE_MANIFEST.json.

I separately implemented the proposed exchange using **complex 2×2 SU(2) matrices**, not W3's Hamilton quaternion implementation. Actual command executed in a Python3/NumPy container:

\`python3 /mnt/data/review_w1/independent_matrix_audit.py > /mnt/data/review_w1/independent_matrix_checks.json\`

The executed script and JSON have been persisted here as independent_matrix_audit.py and independent_matrix_checks.json. Five nontrivial independent random two-copy controls on the 4D side-four torus (256 sites, 1024 positive links, 1536 positive faces) tested the exact *full* energy on both copies, the six-face halo, the double involution at the same r, transformed-r covariance under **two different arbitrary site gauge fields**, F sign reversal, disjoint G invariance, unitarity and Barker detailed balance at β=2.7. All seven checked error classes were below 6×10⁻¹⁴ (full-vs-halo ≤8.72×10⁻¹⁵, covariance ≤1.50×10⁻¹⁵, balance ≤5.69×10⁻¹⁴). The positive-face halo enumerates six faces, of which B is one, leaving five charged neighboring faces per copy. Results are numerical tests, **not** formal proofs.

The matrix construction also independently verifies the exact nearflat *observable* formula

Q(β) = [cos(0.70/√β) − cos(0.31/√β)] [cos(0.57/√β) − cos(0.16/√β)]
= 0.0294735675 β⁻² + O(β⁻³).

At β=16 it is 0.000114570652638, and at β=256 it is 0.000000449593852, matching W3's saved output. This asymptotic follows elementary Taylor expansion, not root-frame Monte Carlo.

## Algebraic verdict and precise quantifiers

At **every finite U,V** and each r∈SU2, write H=WL⁻¹ where L is the **stored positive** closing link, and T_r(H_U,H_V)=(r H_V r⁻¹,r⁻¹ H_U r). Direct multiplication gives T_r²=identity. The conditional mapping of each closing link is Haar-preserving by left/right translation and conjugation, and the two coordinates are swapped. Under independent gauges g and h, r must transform to g(root) r h(root)⁻¹; integrating Haar r yields equivariance **in distribution**, not covariance for a numerically fixed unchanged r. Since trace is conjugacy-invariant, the B contribution cancels in the *pair* Wilson energy. No other face can change except those incident to L; the complete defect includes five other faces **in each copy**.

For β≥0, the fixed-r weighted kernel with Barker acceptance p(T_r x|x)=1/(1+exp(βΔE)) satisfies

exp(-β E_pair(x)) p(T_r x|x) = exp(-β E_pair(T_r x)) p(x|T_r x),

relative to product Haar. That is a **written, standard change-of-variables argument** here, reinforced by finite execution—not a compiled Lean theorem. It would remain valid even though the *free raw-coordinate swap* of U1 failed; neither result cancels the other.

The pure-gauge, separately framed flat orbit leaves H_B=I for both copies. It has ΔE=0 and p=1/2: this removes U2's specifically independent-frame flat degeneracy, but Q=0, so it cannot carry the original physical signal. W3's second isolated-defect witness has Q≈0.00626167 and ΔE=0 because the surrounding halos are identical: it is an elementary exchange of two labels, not a connected covariance estimate. The distinct noncommuting nearflat witness has measured acceptance ≈0.53 over β=1,...,256, but the **raw Q tends to zero as β⁻²**. The only stochastic sampling was of Haar relative frames at hand-constructed fields. It does not show a lower bound on acceptance, a covariance bound, or a typical-event statement under Wilson equilibrium, still less under a selected RG history. W3 states these limitations correctly.

## Primary-source novelty boundary

The 2015 Mathur–Sreeraj *Physical Review D* paper describes SU(N) loop/string canonical variables and gauge-consistent transformations. The 2023 Mathur–Rathor *Physical Review D* paper constructs plaquette-loop dual variables, emphasizing 2+1 dimensions. These are **overlapping ingredients**, not demonstrated identical theorems for this 4D Euclidean pair kernel; their publisher abstracts cannot justify an absolute priority claim. Haar-based change of coordinates and Barker/Peskun-style balance are established tools. It is justified to mark the result *overlap/uncertain* and **not** claim a new YM switching mechanism. No exhaustive publication prior-art survey was performed.

Primary links:
- https://journals.aps.org/prd/abstract/10.1103/PhysRevD.92.125018 (17 Dec 2015)
- https://journals.aps.org/prd/abstract/10.1103/PhysRevD.107.074504 (12 Apr 2023)
- https://doi.org/10.1093/biomet/60.3.607 (Peskun, 1973)

## Narrative fidelity and missing physical obligations

Original words, identified as an **assistant translation rather than a theorem asserted by Myk**: “Follow the disagreement, not both entire worlds.” W3 did indeed turn the protagonist from whole configurations to **the local plaquette contrast**, preserving an external disjoint G, and documented that a rooted tree/basepoint is a representation choice. This earns **faithful** as a bounded translation. An accepted move flips Q *algebraically*, but the normalized two-copy covariance and nontrivial law-selected connected response are not controlled by such a flip alone. The original question's dynamical and distance-dependent content therefore remains unresolved.

There is no bound under History.Selected, including joint tags, complete PathActions/Activities reads, reference and regular terms, signed exact-cover gas, possible density zeros and normalized conditional ratios. There is no uniform finite-volume/physical-distance rate, terminal/increment control, OS positivity or spectral mass gap. This work does **not** turn a bare Wilson link proposal into a selected-history proof. Nor does side-four torus separation provide an asymptotic physical distance parameter. No numerical data were drawn from the Wilson or selected Gibbs law. The executed Python checks are distinct from Lean compilation and from peer review.

## Decision and handoff

**Accept F001-U3 as correct-with-scope/faithful with decision_leverage=none**, subject to the above boundaries. It is a meaningful *negative decision*: the finite construction is viable and avoids U2's specific artificial obstacle, but yields no new mechanism for nonzero connected-response suppression beyond already familiar loop/Haar/Barker algebra. Its stop condition applies. Do **not** recycle F001-U1/U2, the retired P1/P2 routes, or create F001-U4 by relabeling this idea. Gateway completion should queue one different-worker-or-authorized synthesis to decide pause within the original scope; this review is not approval to activate the fallow boundary-continuation seed.

### Audit provenance and limits

- W3 exact result and its raw diagnostic files were read from immutable commit ac06ff8ba06d75344dc288dc4aae7d6b65374ac6.
- Original question, frozen U3 packet, and source declarations re-opened directly.
- Independent W1 matrix script and JSON are append-only at this review's own unique run path, not W3's run.
- Five independent matrix trials and analytical Q expansion; no independently generated Wilson equilibrium Markov chain, no Lean compilation, no human/external review.
- A first v3 W1 review attempt was fenced as silent by HEALTH during migration. Its original exact run namespace was checked and showed **no** REPORT/RESULT/checkpoint files; this v4 attempt received its own admitted claim and checkpoint rather than stealing the old claim.
