# C / physical transfer — variable physical-radius shadow audit

Date: 2026-11-14 08:23 UTC (03:23 Eastern). Outcome: **NARROW**. One new, source-specific **written geometric corollary** of existing Lean theorems, plus an exact rational arithmetic check. It corrects the quantifier needed to use the forward-cone theorem for a fixed-size physical Wilson-loop insertion. **No new selected-law normalized correlation estimate, no reverse-posterior locality result, no mass gap, no Lean replay.** Do not open a PR on this result alone.

## 0. Reset: exact missing physical obligation and falsifier

Fix a source-selected 4D SU(2) history H, UV cutoff N, physical-period parameter p, and two finite bounded gauge-invariant dimensionless loop observables F_(N,p), G_(N,p) at physical separation d>0. Let P_(j,N,p) be the positive normalized selected law with density v_j/Z on probability Haar and Q_j the actual reverse conditional fine-given-coarse kernel. Define f_N=F_N, g_N=G_N and f_j=Q_j f_(j+1), g_j=Q_j g_(j+1). A sufficient, unproved T03 physical objective, with one common m_phys>0 and regulator-independent constants, would control

  |Cov_(P0)(f_0,g_0)| + Σ_(j=0)^(N-1) | E_(Pj)[ Q_j(f_(j+1)g_(j+1)) − (Q_j f_(j+1))(Q_j g_(j+1)) ] |
    ≤ C_(F,G) exp(−m_phys d).

For a continuum mass gap this is not enough by itself: one must identify suitable reflected imaginary-time insertions and prove the T04 limit/reconstruction and spectral heat pairing, including full zero-energy projection. The actual T03 telescope is existing work, not derived here.

**This run's single falsifier:** Upstream UVStress.Influence.avoids_edges and sufficient prove shrinking physical supports for **fixed native-site radius r**. Is it valid to let that radius grow with cutoff as r_k=ceil(ell/a_k), which is necessary for a Wilson loop of fixed positive physical size ell? If so, quantify exactly which chamber-localization conclusion survives uniformly in later stage m and period p; if not, retire the blanket application of fixed-r cone shrinkage to fixed-physical-size observables.

## 1. Sources and provenance (reopened, not assumed)

Primary construction HEAD rechecked and unchanged at yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464 (dated 2026-11-05). Relevant source blob SHAs:

- YM/Next/UV_STRESS/Influence.lean: 3e3c59609751583eba977e38d2c92abe49896387 — advanceSize, available, first_radius, squeezed_steps, avoids_edges, in_cube, sufficient.
- YM/Next/UV_STRESS/Insides.lean: 09262e4f30631cbd4815295f7a2212fcea20a4ff — shadow with 9*Patch.radius, through and back_product; this is the **forward observable back**.
- YM/Lattice/Scale.lean: 4efad799c5afc57f59cda001d6708a6f88de80df — a_zero, a_step, a_pos, shrinks, block_large≥3 and physical period convention.
- YM/RG/Block.lean: b5b53828c5fb3fe94e1a69a4b0a24625371290ad — likelihood over **joint site/bond tags**, prediction, density, noise, IsKernel.
- YM/RG/History.lean: 33365810cb4e12dac569e2e3b8d5436268614c0f — Selected.steps, Rep.eval including generated activities/gas, partition_eq.
- YM/Extra/MULTISOURCE_TRAJECTORIES/Signals.lean: b74a5ab3dca8d4d3d81fad80bff1e3c3c04f4bf2 — smooth gauge-invariant insertion sources, positive vacuum, ratios and scale bumps.
- YM/Overlay/Engine.lean: 775ee053f3f5f76adef991ba760f552c0cef1b26 — Ride.bump(a,s,load)=product(a^load).
- YM/EveryPhase/Decay.lean: 777e82419b45d309700109dce01bc3cb790d29c8 — inverse_square gives polynomial s^-2 **after full zero-energy projection**, not exponential heat decay.
- YM/EveryPhase/Vacuum.lean: 389ffb8306de90675b05ce0632d27e8917722779 — vacuum projection and unique heat scope.

Base URL: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/

Research main rechecked unchanged at rohanarun/yang-mills-mass-gap-auto-research@ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6 (Nov 13). Reviewed its T03/T04 tracks and 2026-11-11-T03-terminal-covariance and connected-source/buffered-posterior records. Related PRs #10, #11, #12, #13 remain open (curvature propagation; posterior Hessian; averaged posterior curvature; regular-sector tails); none claims this physical-radius corollary, but its prerequisite fixed-r theorem is already upstream Lean and the probability transport is already T03. Prior our run ym_phase2_multiscale_2026-11-13_2022 already isolated forward-back versus reverse-Q and the lattice-to-physical-rate trap; this run does not rebrand those observations.

## 2. Chosen physical insertion and normalization

Take a finite based square Wilson loop of n_N=ceil(ell/a_N) links per side, contained within a centred coarse-native box of radius n_N (for ell below torus half-period). Its normalized real fundamental character F_N(U)=(1/2) Re Tr(Hol_loop U) is gauge invariant, bounded and dimensionless. Finite holonomy products are smooth as matrix functions; this is a **written proposed instance**, NOT a new source-Lean instance of Signals.Insertions.smooth/Symmetric. Set singleton marker load D=0; the source's Ride.bump factor is then 1 and the finest ratio T_single/v_N is just F_N, because v_N is the bare density. More general dimensionful insertions require f_(s,j)=a_j^(-D_s)*r_(s,j) before identifying the exact reverse Q transport.

This physically fixed-size loop is the test of geometric footprint uniformity. Its native support radius varies with N. It is NOT valid to replace f_j=Q_j f_(j+1) by the source's back S beta B merely because both are associated with a single RG step. All statements below are about the **forward back-kernel's support certificate**, not posterior Q_j mixing.

## 3. Derived source-specific geometric corollary (written proof; NOT Lean compiled)

Let C : Family G be any instance satisfying the cited Influence hypotheses. Let a_k=C.S.a k>0, J_k=C.path.levels.clock.J k, h a fixed chamber level, and ell≥0 a physical length. Define integer R_k=ceil(ell/a_k), and

  M_k(ell) := available(C,k,k,R_k)
            = a_k * (R_k + 24*(J_k+4)).

The last equality is source Influence.first_radius (advanceSize k R_k k=R_k). Let B_k=available(C,k,k,0)=24*a_k*(J_k+4). By source Influence.avoids_edges proof, 0≤B_k≤2^(-k)*B_0, where B_0=24*(J_0+4); the block schedule a_(k+1)=a_k/L_k with L_k≥3 gives 0<a_k≤3^(-k). Exact ceiling arithmetic gives

  ell ≤ a_k R_k < ell+a_k,
  ell ≤ M_k(ell) < ell + a_k + 2^(-k)*24*(J_0+4)
                   ≤ ell + 3^(-k) + 2^(-k)*24*(J_0+4).

Thus **lim_(k→∞) M_k(ell)=ell**, not zero when ell>0. Constants are independent of volume p, later stage m and arbitrary cutoff N for a fixed source family C. This is a simple but physically material change of quantifier: Influence.avoids_edges fixes r before k→∞.

For all m≥k, source Influence.squeezed_steps applied with r=R_k yields available(C,k,m,R_k)≤M_k(ell), uniformly in p. The source Influence.in_cube proof uses the physical chamber width identity a_m*Cells.span(C.S,h≤m,p)=a_h. Consequently, when k≥h and **2ell<a_h**, choose k large enough that

  2*(a_k + 2^(-k)*24*(J_0+4)) < a_h−2ell.

Then 2*available(C,k,m,R_k)<a_h for EVERY m≥k and every p. Source in_cube certifies the propagated region of native radius advanceSize(C,k,R_k,m) lies in the level-h centred chamber for all those m,p. This is a **physical-width-aware extension of the existing sufficient-condition proof**; not a new mixing or decay theorem. No bound on N occurs because C is an infinite schedule; a chosen finite cutoff merely restricts m≤N.

Conversely, when 2ell≥a_h, already 2*M_k(ell)≥a_h for every k. Therefore the **specific available/in_cube certificate at m=k** cannot pass, irrespective of how fine the cutoff becomes. This does NOT rule out a sharper actual support bound or a different chamber geometry; it rules out the careless substitution r=ceil(ell/a_k) into the fixed-r shrink-to-zero conclusion.

The same argument works for two separately centred loop supports each satisfying the margin, but disjointness of their final chambers is a separate geometric hypothesis. Source Insides.back_product factorizes the forward conditional expectation for disjoint **coarse Interior** observables. It is NOT a reverse posterior factorization and does not turn the two physical Wilson insertions' selected-law covariance into a product.

## 4. Reproducible bounded falsifier

Files in this directory:
- check_physical_footprint.py — exact fractions, the source geometric recurrence for L_m=3, J_m=4+m, patch radius (J_m+3)L_m, 9x shadow, a_m=3^-m, and 24(J_m+4) slack.
- CHECKS.json — locally observed output.

The values L_m=3 (odd and ≥3), J_m=4+m (starts at 4 and rises by 1) obey the geometric assumptions **used in this calculation**. We do NOT assert they construct an entire source Selected history or an SU(2) probability law; the check tests only the arithmetic corollary. It uses Python stdlib fractions, no floating-point assertions.

Executed local equivalent of the published script: python3 /mnt/data/ym_c_tmp/check_physical_footprint.py. Exact assertions passed for stages k=1,…,17, with m=k,…,k+5 at each k and both physical radii. The archived script uses the same recurrence and checks; there was **no Lean compilation or generated-law numerical run**.

With h=1 and a_h=1/3:
- ell=1/8: first actual checked k satisfying 2*M_k<a_h is k=9. At k=8, M_k=1205/6561≈0.183661, FAIL; at k=9, M_k=2869/19683≈0.145760, PASS. The conservative analytic upper bound certifies by k=13.
- ell=1/4: 2ell=1/2>1/3. Every k fails this sufficient test; at k=17, M_k=32285641/129140163≈0.25000465, confirming plateau, not zero.
- Control fixed native radius r=1: M_k(1) decays from 217/3 at k=1 to 601/129140163 at k=17. This is the source's fixed-r regime, not the physical loop regime.

This finite replay corroborates the general algebra, not the opposite direction Q, the full Family-to-Selected-history adapter, or any Yang–Mills covariance.

## 5. Relationship to the actual selected physical estimate

For the selected law, v_(j,N,p)(V)=(Rep.eval)(V)>0 is the **complete** generated expression exp(reference + regular terms)*gas, with signed exact-cover terms after summation. Selected.steps gives v_j(V)=∫k_j(U,V)v_(j+1)(U)dμ_f(U). Thus

  Q_j(V,dU)=[k_j(U,V)*v_(j+1)(U)/v_j(V)] dμ_f(U).

The kernel k_j integrates the **joint** source site/bond tag likelihood and independent output link noise only *conditional on their joint hidden U,t*. Insides.through and Influence.squeezed_steps control the opposite operator back_j:B(V)↦E[B(V)|U]. The source's back_product for disjoint coarse supports cancels cross-output-noise conditionally; it cannot kill covariance generated by v_(j+1) or prove Q_j-locality. In particular, no bound here controls the growing-volume terminal Cov_(P0)(f0,g0) or a single E_(Pj)Δ_j at physical separation d.

EveryPhase.Decay.inverse_square only gives a source polynomial s^-2 heat estimate after the entire zero-energy projection. A common positive spectral threshold would need either a heat bound C e^(-m_phys s) under the selected physical reflection/time identification or a source-justified spectral-support transfer; the geometric chamber result supplies neither.

## 6. Verdict, prior-art and next discriminating gate

**NARROW**, not PASS for the physical covariance goal. A valid source-specific **written** variable-radius geometry corollary survives and exact rational controls agree. The blanket claim "shrinking forward dependence cones imply that any fixed-physical-size Wilson loop becomes pointlike, hence its transported correlations decay" is falsified at the premise. Fixed physical size gives a nonzero footprint plateau; and reverse transport is the wrong operator. The obstruction is logical, not a claimed selected-YM counterexample.

Novelty claim limited to explicitly keeping r_k=ceil(ell/a_k) in the source's geometric certificate and deriving the sharp condition 2ell<a_h. Fixed-r in_cube/squeezed_steps/avoids_edges are **existing Lean proofs**, not our inventions. T03 already has the reverse Q telescope; T04 already identified the physical/spectral transfer problem. No PR recommended without a new selected-law dynamical consequence and independent review.

**Next ONE physical gate:** choose TWO dimensionless gauge-invariant Wilson loops with genuinely disjoint physical annuli and separated time-axis supports; carry their complete source-defined load-zero f_(s,j)=Q_j f_(s,j+1) through ONE actual selected step with full hidden tag likelihood and full v_(j+1). Can one derive an off-diagonal normalized conditional covariance/response estimate in the physically admissible margin regime ell<a_h/2 **without assuming posterior mixing**? If only the forward-back chamber lemma or a hypothesis equivalent to desired mixing is available, record FAIL and retire forward-cone-only transport as a path to T03. Include both terminal and increment obligations in the handoff; do not substitute coarse P0 with a bare Wilson measure.

STOP for this bounded unit. No source Lean build, no cross-branch writes, no PR, no external mutation, no mass-gap proof.
