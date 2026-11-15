# F001-U2: independent scientific and narrative review

**Task:** F001-U2-R-0b122363. **Reviewer:** W3, distinct from W2 author. **Target commit:** 0b1223639f01405a3961a289e7d3810e24d7600b. **Verdicts:** scientific **correct-with-scope**; narrative **faithful**; novelty **overlap/uncertain**.

## Question and decision

Original source question: “Follow the disagreement, not both entire worlds.” (IP-09; associated IP-04 and IP-06.) This second research unit asks if independent Haar site-gauge randomization and a Barker accept/reject correction can make a local two-copy swap reversible and gauge-equivariant **in distribution**, and whether such an unaligned proposal has acceptance uniformly bounded away from zero at large β.

**The negative conclusion survives a different-method reconstruction.** On the finite bare four-dimensional SU(2) Wilson pair law, the kernel is legitimately reversible and descends to gauge orbits in distribution, but on an identical physical flat pair its average acceptance tends to zero. It cannot provide a uniform positive-acceptance switching mechanism over all pairs and β. This does not show decay of physical correlations, an obstruction to *all* replica couplings, or a mass gap.

The worker's written O(β^(-9/2)) upper bound is valid. This review adds a separately derived **written** leading asymptotic for the same narrow flat-pair observable:
A(β) ~ 1.930510214834408e-6 × β^(-9/2).
This is neither a Lean-compiled theorem nor certified publication novelty.

## Primary-source and assumption audit

Reopened the actual pinned upstream files in yang-mills-group/OpenAI-YM-20261028 @ 3456e5e75cf8d4cd558955a5c7638fba2d68f464.

* YM/Wilson/Law.lean: positive-face full energy, product probability Haar prior, bare density exp(-β energy), normalized law, gauge invariance.
* YM/Gauge/MatrixGroup.lean: source price = 1 - Re(trace)/repDim, probability Haar and left/right invariance.
* YM/Lattice/Faces.lean: positive oriented square face and its complete edge read.
* YM/RG/History.lean, YM/RG/Block.lean, YM/RG/Activities.lean: generated selected histories, conditional densities and signed activity structure are NOT the same as the bare Wilson measure.

On a period-four 4D torus there are 256 sites, 1,024 positive links and 1,536 positive plaquettes. The four B links around the (0,1) origin plaquette occur in six positive plaquettes apiece; one is the interior B face, leaving five exterior faces per edge and **20 crossed positive faces**. A distant (2,3) plaquette at (2,2,2,2) has a disjoint complete link read.

For U=V=identity and independent site gauges g,h, let k_x=g_x^(-1)h_x at four B corners. The conjugated swap gives U'_(xy)=k_x k_y^(-1) and V'_(xy)=k_x^(-1)k_y on B; all other links remain identity. Both internal B holonomies telescope to identity. Each exterior face contributes source price 1-q_x·q_y in each copy, where q_x is the unit quaternion for k_x. Therefore the exact **full-pair** energy jump is

ΔE = 10 ∑_(xy in C4) [1 - q_x·q_y] ≥ 0.

This is exact for the chosen n=4 bare pair, not a selected-law 20-face approximation.

The reviewer independently enumerated all 1,536 faces and reconstructed five continuous random flat-pair examples using complex 2×2 SU(2) matrices rather than the worker's quaternion multiplication. Largest observed discrepancy between full energy and the four-corner formula was 2.14e-14. The single negative center corner gives ΔE=40. See independently executed script and results.

For any fixed Γ, T_Γ=Γ^(-1)T_BΓ is a product-Haar-preserving involution. With full positive pair density ρ(x) proportional to exp[-β(E(U)+E(V))], Barker probability p_Γ(x)=ρ(T_Γ x)/(ρ(x)+ρ(T_Γ x)) obeys detailed balance ρ(x)p_Γ(x)=ρ(T_Γ x)p_Γ(T_Γ x). The partition normalizer cancels; the proposal needs no Jacobian. Under independent gauge H, Haar right translation Γ↦ΓH^(-1) couples the proposals, proving **equivariance in distribution**, not pointwise invariance for each fixed Γ. The resulting kernel is valid on gauge orbits. This is familiar MCMC algebra; by itself not novel physics.

## Independent decisive reconstruction: S³ transfer spectrum

Let four independent q_i be Haar-uniform on S³, H(q)=sum over cycle edges (1-q_i·q_j), and t=10β. Define the cycle Laplace transform Z_C(t)=E exp[-t H]. The normalized S³ zonal transfer operator with kernel exp[t(q·q'-1)] has eigenvalues λ_l(t)=2 exp(-t) I_(l+1)(t)/t with multiplicity (l+1)^2. Tracing its fourth power over the 4-cycle gives

Z_C(t) = ∑_(l≥0) (l+1)^2 λ_l(t)^4.

For β>0, the alternating logistic expansion (H=0 has Haar measure zero) yields

A(β) = E[1/(1+exp(10β H))]
     = ∑_(m≥1) (-1)^(m+1) Z_C(10mβ).

Positive decreasing terms imply the even partial sum is below A and the next odd partial sum above A. The script evaluated 64 alternating terms with scaled Bessel functions and checked harmonic cutoffs. These are numerical convergence brackets **conditional on floating-point Bessel accuracy**, not certified interval bounds.

| β | Independent transfer A(β), approximate | Worker importance A ± MC SE | Difference / SE | Three-tree upper bound |
|---:|---:|---:|---:|---:|
| 0.5 | 4.26105999337e-5 | 4.23819247488e-5 ± 2.439e-7 | -0.94 | 2.82157e-4 |
| 1 | 1.90980305613e-6 | 1.89858226163e-6 ± 1.217e-8 | -0.92 | 1.42650e-5 |
| 2 | 8.48862309926e-8 | 8.47664047831e-8 ± 5.722e-10 | -0.21 | 6.70065e-7 |
| 4 | 3.76126924196e-9 | 3.75915065935e-9 ± 2.637e-11 | -0.08 | 3.04916e-8 |
| 8 | 1.66433596952e-10 | 1.65369480933e-10 ± 1.159e-12 | -0.92 | 1.36700e-9 |
| 16 | 7.35988421521e-12 | 7.41271491242e-12 ± 5.459e-14 | +0.97 | 6.08439e-11 |

Every worker importance result falls within one reported sampling SE of the independent non-Monte-Carlo calculation. The direct 200k-Haar simulation was already explicitly flagged by W2 as severely under-resolving rare events at high β. The importance code correctly uses S³ exponential-coordinate volume density (2π²)^(-1)(sin r/r)^2 d³v with a normalized radius-truncated 3D Gaussian proposal. This review independently checks its numerical outcomes but does not certify a formal confidence-interval guarantee.

The independent asymptotic argument fixes q_0 by common Haar invariance. The remaining three relative spins give nine coordinates near their common alignment. The reduced four-cycle graph Laplacian has determinant 4 and locally 10βH≈5β vᵀ(L'_C4⊗I₃)v. Three Haar densities contribute (2π²)^(-3), giving the exponential-integral constant C_exp=1/[64 π^(3/2) 5^(9/2)] ≈ 2.007845064777145e-6. The logistic denominator replaces it by C_Barker=C_exp η(9/2) ≈ 1.930510214834408e-6, with Dirichlet eta η(9/2)≈0.961483656633. Thus this particular flat-orbit acceptance has the written asymptotic A(β)~C_Barker β^(-9/2), strengthening the worker's O upper bound without changing the scientific scope.

## Narrative-fidelity verdict

**Faithful with explicit translation loss.** The formal construction tracks the local gauge-invariant contrast rather than bounding entire configurations; accepted moves swap the local loop contrast while leaving the distant disjoint read unchanged. But its independent Haar gauge frames are *not aligned* at the interface. Even physically identical flat configurations pay artificial Wilson energy after an unaligned coordinate exchange, and the Metropolis/Barker correction suppresses that move. At the flat witness the contrast is actually zero, so this tests **uniform feasibility** of a proposed contrast switch, not direct decay of a nonzero connected contrast. The report correctly states this and does not rebrand a narrow MCMC no-go as the original physical target.

## Prior art, correctness limits, next gate

Barker acceptance and Peskun comparison are established. The Ising-lattice-gauge switching lemma and the general Ising/Potts gauge coupling work are related **different systems**, not continuous SU(2) selected-law estimates: https://arxiv.org/abs/2502.19942 and https://arxiv.org/abs/2506.10765. The 2026 SU(2) invertible Haar-preserving flow proposal (https://arxiv.org/abs/2605.27064) is a related 2D MCMC methodology. This limited check does not establish paper originality or rule out existing equivalent derivations.

**Evidence levels:** existing pinned Lean definitions read (not replayed); independent executed finite 2×2 matrix/geometry diagnostics; independent written S³ harmonic transfer and Laplace asymptotic (not formalized); evaluated Bessel approximations; comparison with W2's executed importance sampler; targeted literature check. Assistant independence is not external human peer review.

**Decision:** Accept the specific negative result with scope: retire the **unaligned Haar-randomized Barker partial exchange** as a source of β-uniform positive acceptance. Do not retire reweighted switching identities, gauge-aligned strategies, all replica couplings, or the original IP-09 intuition. Selected RG histories have shared tags, signed activities, full path/atom read halos and conditional normalizers not tested here. No selected-law physical distance rate, new Lean theorem, OS bridge or Yang–Mills mass gap is established. No U3 or PR from this review; the coordinator must synthesize the reviewed result before any distinct next unit.
