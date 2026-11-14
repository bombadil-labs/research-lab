# B2 — Selected two-boundary orbit response: exact signed-shape ratio and missing logarithmic producer

**2026-11-14 10:26 UTC | NARROW, PR NO | no selected-law physical covariance rate or mass gap.** This is a new **written source application** of existing source definitions plus a precise obstruction to a proposed logarithmic shape-interpolation argument. The accompanying exact rational check tests only shape-polynomial algebra. No Lean compiler or actual Selected history sampler ran.

## 0. Mandatory reset, one test and stopping gate

For a hypothetical History A satisfying h:A.Selected, cutoff N, torus/period p, stage j<N, and bounded gauge-invariant physical probes with charged footprints at distance R_phys, the unresolved physical target is a regulator/volume/stage-uniform positive-rate estimate of the form

    |Cov_{ν_{j,N,p}}(F_A,G_B)| <= C(F_A,G_B,physical footprints) exp(-μ R_phys), μ>0,

with the actual full joint-tag selected history, its interacting retained terminal covariance, all RG fluctuation increments, continuum/volume limits, and the separate physical-time spectral bridge. Neither the source files inspected nor this unit proves this physical goal. Selected itself is a hypothesis here, not a history construction.

**Queue authority** research/synthesis:lab/QUEUE.md blob 0823a4ee62d3b061d267c166d703094308043fc6, B CONTINUE priority 1. S1 at 09:36 UTC consumed the concurrent B 08:25 synthetic exact-cover negative control and B 08:31 non-Abelian strip/finite-energy floor, reviewed only with narrow scope. The former was not a Selected history (D2 additionally found fixed-positive fallback restores its toy mixing); the latter has no separation factor. No further strip, dimer, global all-good, labelwise cavity, or noise-price sweep.

**ONE bounded falsifier:** choose the SAME small gauge-invariant interior plaquette loop F for two genuinely distinct remote exterior holonomy orbits. Write the complete positive Selected conditional comparison with WardBin shape compression inserted before any absolute sums. Attempt to justify an R-small relative gas term by interpolating signed buckets in log(fest). **Stop** if this requires zero-free interpolation, a missing normalized cofactor producer, or the desired mixing assumption itself.

## 1. Source definition, remote orbit pair and normalized conditional laws

At stage j on a sufficiently large nonwrapping four-dimensional torus, choose elementary plaquette p0, J its four links, and remote plaquette pB at lattice separation d beyond the local inspected and one-stage kernel read halo of J. Let h_j denote the stage physical lattice spacing, so R_phys=h_j d (not a source-proved common exponential rate). Fix

    F(W) = (1/2) ReTr(Hol_{p0}(W)), |F|<=1,

which does NOT change with the exterior. Let η set exterior links to identity and ζ change one distant positive-oriented link touching pB to the central SU(2) element -I. They agree near J but have different gauge-invariant remote plaquette trace (+1 versus -1), hence are not gauge-related. At source 0<t_j<=1 the distant changed plaquettes go from chord 0 to chord 2, so these two actual output fields have DIFFERENT global flag sets for any fixed W on J. They are legitimate pointwise specifications of the positive output density, not positive-Haar-mass singleton conditioning events; see orbit-band version below.

Write R=A.rep N p j, T(V)=R.path.inChannels R.clip R.p R.beta V+R.activities.additive R.p V. R.eval(V)=exp(R.v*#Site-T(V))G(V). Source WardBin.Gas.value (already upstream Lean) supplies

    M(V)=RG.flags(R.p.threshold,V),
    b(V,q)=WardBin.Gas.vacuum(R.activities,V,q)
          = Σ_{i:shape(i)=q} R.activities.K i V,
    G(V)=WardBin.Gas.fest(M(V), b(V,·)).

Each shape q=(wall,inv), nonempty inventory within wall; covers use pairwise disjoint ORIGINAL walls and exact union of inventories M. Coefficient values and their extraTest/flag reads require the enlarged inspected(wall) halo, NOT just original wall. Regular reference, path kept/masks, entire signed exact-cover gas, eligibility, and nonlinear selected-push tags are not discarded.

For V=(W,η) let D_η(W)=exp(-T(W,η))*G(W,η), Z_J(η)=∫D_η(W)dH_J(W)>0 and γ_η(F)=∫F(W)D_η(W)dH_J/Z_J(η). Source Selected.steps with full joint fine field + site/bond tags and Block.noise makes R.eval strictly positive pointwise (Stripped.strictly), so conditional denominators are positive. The constant exp(R.v*#Site) cancels, not any interaction.

Define r(W)=D_η(W)/D_ζ(W)>0. Direct Bayes algebra gives the **exact normalized response**:

    γ_η(F)-γ_ζ(F) = Cov_{γ_ζ}(F,r) / E_{γ_ζ}[r].          (RATIO)

For W,W' the full mixed cross-ratio, which cancels any exterior-only scalar factor, is:

    Xi(W,W';η,ζ)=D_η(W)D_ζ(W')/[D_η(W')D_ζ(W)]
     = exp(-[T_η(W)-T_ζ(W)-T_η(W')+T_ζ(W')])
       × [G_η(W)G_ζ(W')]/[G_η(W')G_ζ(W)].                (CROSS)

Each of the FOUR G factors is exactly a **finite, generally signed shape exact-cover polynomial** with its own actual flag mask and bucket functions. Do not replace by a product of positive polymers. Let δ_T be sup absolute value of the displayed action mixed difference, and δ_G sup absolute value of log of its displayed gas cross-ratio, both over W,W'. Then a *source-proved* inequality δ_T+δ_G<=ε(R_phys) would imply

    TV(γ_η,γ_ζ) <= tanh(ε/4),
    |γ_η(F)-γ_ζ(F)| <= 2 tanh(ε/4).                      (SUFFICIENT)

The 1/4 is the sharp likelihood-oscillation TV inequality (two-point maximizer); this is a **standard elementary sufficient comparison**, not a dynamical theorem. It may be stronger than needed for just F. At fixed k=|J| source Block.noise supplies only a positive non-decaying O(κ k) fallback, κ=kernel.penalty * β_{N,p,j+1}, not ε(R_phys)->0.

### Positive-probability, gauge-invariant orbit-band response

The pointwise raw exterior representatives above are not the same as conditioning on a positive-probability gauge-invariant event. To avoid that ambiguity define H_B(η)=(1/2)ReTr Hol_{pB}(η) and two disjoint gauge-invariant exterior orbit **bands** E_+={H_B>c}, E_-={H_B< -c}, 0<c<1. Each has nonempty open Haar interior, hence positive Selected probability by strict density positivity. Set

    Dbar_±(W) = ∫_{η∈E_±} exp(-T(W,η))
                        * fest(M(W,η),b(W,η,·)) dH_{J^c}(η),
    Zbar_± = ∫Dbar_±(W)dH_J(W)>0,
    gammabar_±(F)=∫F(W)Dbar_±(W)dH_J(W)/Zbar_±
                = E_{ν_{j,N,p}}[F | E_±].

With rbar(W)=Dbar_+(W)/Dbar_-(W)>0 the exact **physical gauge-invariant orbit-band** comparison is

    gammabar_+(F)-gammabar_-(F)
        = Cov_{gammabar_-}(F,rbar) / E_{gammabar_-}[rbar].    (ORBIT-RATIO)

Crucial: shape compression applies **pointwise inside the exterior integral**; no theorem permits replacing integral-of-fest by fest-of-averaged signed buckets, moving exact-cover flags outside, or breaking shared tags into independent priors. These two bands are physically distinguished, unlike a gauge-star path. A positive rate for this normalized pair would be valuable but alone would not establish the full physical clustering/spectral goal. No such rate was established here.

## 2. Compression-first exact cofactor and disconnected-shape factorization

Source Gas.Holds.owns: if shape q occurs in a valid cover of flag mask M, then wall(q) ∩ M = inv(q). Because Activities.ForcedFamily.permit makes each nonzero K_i eligible, every nonzero **compressed bucket** b(V,q) at an actual field has this same property (at least one nonzero summand, and all labels in the bucket share the same shape). This lets one discard formally ineligible bucket shapes *before* estimating.

At fixed M and all other buckets, the finite squarefree fest polynomial is **affine** in one b_q, with cofactor

    C_q(M,b) = 1_{wall(q)∩M=inv(q)}
       × Σ_{D: walls pairwise disjoint and disjoint wall(q),
                union inv(D)=M\inv(q)} Π_{r∈D} b_r,
    fest(M,b+Δe_q)=fest(M,b)+Δ C_q(M,b).                   (COFACTOR)

This is a **written combinatorial unpacking of the existing upstream Holds/fest/value and previously known marking/deletion identities**, not new Lean code. Its local log susceptibility is C_q/G, NOT O(b_q). A KBound envelope gives only the absolute **single-large-shape** sum

    Σ_{q: x∈wall(q), coverNumber_B(wall(q))>=Q} |b(V,q)|
       <= w_j exp(-σ_j Q),                                (ABS-TAIL)

where B=R.p.B, σ_j=R.p.supportExponent>0, w_j=A.levels.clock.forcedAllowance j. It does NOT control C_q/G, short competing-shape chains or any normalized physical covariance. Do not infer a physical rate from Q before charging torus geometry, physical units and scale.

**The bounded falsifier.** For a legitimate *formal shape alphabet*, mask M={x,y}, shapes q_x=({x},{x}), q_y=({y},{y}), q_xy=({x,y},{x,y}), the exact polynomial is G=b_x b_y+b_xy. For arbitrary ε>0:

    b^0=(+ε,+ε,-ε²/2),  b^1=(-ε,-ε,-ε²/2).
    G(b^0)=G(b^1)=+ε²/2, but G((b^0+b^1)/2)=-ε²/2.

At ε=1/1000 exact Fraction computation yields 1/2000000, 1/2000000 and -1/2000000 respectively, with nine checked one-bucket cofactor affine identities. Endpoint positive fest and arbitrarily small signed buckets therefore DO NOT make an **artificial linear bucket interpolation** zero-free. This does **NOT** produce an actual Selected history, violate Selected positivity along genuine physical field paths, nor show nondecay. It falsifies specifically the inference needed to differentiate log(fest) along arbitrary bucket-coordinate chords. Actual η/ζ above also change global M, so fixed-M coefficient differentiation is doubly inapplicable.

For a fixed field V, take the graph of NONZERO compressed bucket shapes, adjacent when their **original walls overlap**. Its connected components have disjoint wall unions. A compatible exact cover uniquely decomposes by components, and conversely their covers combine; hence fest(M,b) factors as a **product of signed component cover polynomials** (all actual flagged sites are covered when G>0). This is a straightforward **written finite source-combinatorial factorization**, tested in one exact-rational disjoint-component example, not Lean checked. Positivity of the entire Selected G does NOT by itself make every algebraic component factor positive, and a graph of tiny but nonzero overlapping shapes may form arbitrarily long connected chains. Nor does this algebra prove that the real action T, flag masks and bucket read halos separate.

If one can prove for a given comparison that D_η(W)=H(W)a(η) and D_ζ(W)=H(W)a(ζ) after factoring the entire source action and signed gas, CROSS=1 and influence on the SAME F vanishes exactly. This is only an exact decoupling **certificate**, not a source theorem asserting such a cutset is likely or holds for growing separation.

## 3. Exact missing producer and stop decision

To turn the above into even a bounded spatial result, a new **actual-selected-law relative connected shell/shape response producer** must control the mixed four-density ratio or the weaker F-specific normalized covariance, including crossed sign cancellations, actual changed masks, all read halos, reference+regular action, short-shape chains, normalized denominators and physical R. KBound bounds only absolute buckets; pointwise strict positivity from the complete push does not imply positivity along artificially interpolated coefficient vectors. Book.Cavity in Planned/ATOM_FORCED_ESTIMATE/Vacuum.lean requires EXTRA identity for the chosen Rep; it is not supplied by Selected. Outside.outsideGas is pointwise exact-cover combinatorics, not conditional physical mixing. Source PathActions.kept tests remote faces (with a distance-dependent threshold); it cannot be silently dropped from T.

**Decision: NARROW / NO PR.** The exact selected-law RATIO/CROSS and genuine gauge-invariant ORBIT-RATIO identify a source-specific missing denominator/connected producer and retire the invalid log-bucket interpolation. The problem has **not** been solved, and the identity is not a new physical estimate or independent Lean proof. Do not optimize the earlier finite-energy floor, rederive generic high-temperature transfer, or start more synthetic matching exercises. A distinct next B test, only if synthesis retains the lane: attempt field-space (NOT bucket-space) positive Rep.eval comparison along a specified physical remote-orbit perturbation, source-auditing a genuine **coupling/connected-score producer**; stop/retire if the only assumption that closes it is the requested mixing bound.

## 4. Pin, prior art, command receipt

Historical source pin yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464. The re-fetched current-default blobs **match pinned blobs** for WardBin/Gas, RG/Activities, History, Block, Planned Vacuum; this is NOT a whole-repository HEAD claim.

- WardBin.Gas.lean blob 5664b687f1743ed11fd2ed51a21011aa4fa550b2 (Holds/series/shape/vacuum/value, existing upstream Lean)
- RG/Activities.lean blob 68d9b34b5ad48022c1717158da1978f67fffb7c8 (KBound, permit, admissible and signed gas)
- RG/Masks.lean blob 67be3989459e1cba1f9840ab4187c817b6738a4a (flags and inspected halo)
- RG/ActivityBounds.lean blob 5ae8ed3e4305e728a92c7868354af82e6ef37ce5
- RG/History.lean blob 33365810cb4e12dac569e2e3b8d5436268614c0f (Rep.eval, Selected.steps/partition)
- RG/Block.lean blob b5b53828c5fb3fe94e1a69a4b0a24625371290ad (joint tags, noise and push)
- RG/PathActions.lean blob da99ef6eb9a0467e319ea476f6893d64c7b140de (principal, global kept)
- Planned/ATOM_FORCED_ESTIMATE/Outside.lean aa355a76fb6e2ad1022858fc6a8e9d641b216c3e
- Planned/ATOM_FORCED_ESTIMATE/Vacuum.lean 07eb50113576f85d33319a177b01171d08e8f7e8 (extra Book.Cavity)
- SectorNext/VACUUM_NORMALIZATION/Stripped.lean beae3b9673e67e647e96c88afa584b459a911f82 (strict positivity conditional on Selected).

Read original cavity and flux repair checkpoints under main runs/, B 08:25 immutable 589121d9d8e1072c765a06ac739b42178045e782, B 08:31 immutable 2bd80c78210bfb20b94b9c9372cb9e44d2d9ee79; S1 and supplementary S1b; current queue. Rechecked rohanarun/yang-mills-mass-gap-auto-research open T03 PRs #10–#13; PR #13's regular tails overlap with known action work but DO NOT produce this normalized gas ratio. No full general literature novelty claim.

**Actually executed (local only):** python3 shape_cross_ratio_check.py; python3 -m py_compile shape_cross_ratio_check.py. Archived script and its printed JSON receipt are alongside this checkpoint. They only verify exact rational finite shape algebra, not a selected SU2 law. No Lean compilation, Monte Carlo, upstream writes, paid model calls or expensive Actions. No CA work.