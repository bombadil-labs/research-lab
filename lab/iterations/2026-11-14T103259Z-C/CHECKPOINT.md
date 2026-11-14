# C2 — Gauge-equivariant SU(2) cycle-score transport and the missing physical response producer
2026-11-14 10:32 UTC. Queue: research/synthesis lab/QUEUE.md blob 0823a4ee62d3b061d267c166d703094308043fc6 (S1). Verdict: NARROW. No mass gap, no source-proved physical separation rate, no Lean compilation, PR NO/HOLD.

## Reset: exact obligation, assumptions, falsifier and stop rule
The missing selected-law target, for any supplied H.Selected, finite cutoff N, torus period p, 0<=j<N, and suitably reflected/adjointed gauge-invariant probes separated by physical distance R, is an ACTUAL-source normalized connected response/covariance bound with rate m_phys>0 surviving N,p,j and selected phase, retaining full hidden U plus shared site/bond tags, all reference/regular/signed exact-cover interactions, nonlinear branches, read/connector supports and engineering factors. The interacting terminal Cov_{P0}(f0,g0) and all scale increments must be controlled separately before a physical-time spectral gap argument. Existence of H.Selected, a dynamical bound, and the spectral identification are NOT proved here.

The C 08:28 unit established a pointwise one-output score/cumulant identity, but only for an open-link coordinate variation; the C 08:23 unit isolated fixed-physical-size footprint costs. S1 changes our task to a PHYSICAL cycle-orbit variation. One discriminating test: can the exact score identity be realized along a smooth GAUGE-EQUIVARIANT, non-pure-gauge plaquette-holonomy variation with signed link orientations, a finite and regulator-honest path-length price, and actual source product-mode normalization? Then source-audit whether a proved theorem supplies a nontrivial separation factor for its TWO posterior connected terms. Fail the bridge if the only available "bound" is postulated mixing, a speculative Expenses/Offers hypothesis or a product marginal not available for the selected law. A no-mixing result means NARROW, not a mass-gap advance.

## Source and prior-art receipts
Primary source: yang-mills-group/OpenAI-YM-20261028, historical 3456e5e75cf8d4cd558955a5c7638fba2d68f464; main has same blobs for the specific files rechecked here.
- YM/RG/Block.lean blob b5b53828c5fb3fe94e1a69a4b0a24625371290ad: StepData.Choices (one shared site tag per vertex, conditional bond tags), prediction, likelihood, penaltyWeight, noise, density, chosen, push, density_total.
- YM/RG/History.lean blob 33365810cb4e12dac569e2e3b8d5436268614c0f: Rep.eval = exp(reference+regular exponent)*signed gas; History.Selected.steps and partition_eq; Conv.band. Chosen history is a hypothesis, not a theorem that it exists.
- YM/Extra/MULTISOURCE_TRAJECTORIES/Signals.lean blob b74a5ab3dca8d4d3d81fad80bff1e3c3c04f4bf2: Insertions.source/total_step/vac_pos/vac_eq/ratios/cumulant/cumulant_smooth/cumulant_gauge, source-defined closed Wilson words.
- YM/Overlay/Engine.lean blob 775ee053f3f5f76adef991ba760f552c0cef1b26: Ride.bump and a_step transport.
- YM/Gauge/MatrixGroup.lean blob 9db6c958d7502f354bb0562cec862ac6b7fd2364: G.price(u)=1-ReTr(u)/repDim; price_conj; Haar normalized.
- YM/Extra/MULTISOURCE_TRAJECTORIES/KernelReads.lean blob 68ea1ca4b257dbb73ca53a754a759c2e1e52edf8: test(P), pullback(D) charge patch frames, routes and full read halo, but the Probability section is EMPTY.
- YM/Extra/MULTISOURCE_TRAJECTORIES/Service.lean blob 1f68214a97e7138ab9b89f0ffeb0235819e397b7: Offers is explicitly labelled "Proposed (strong, speculative) criterion"; Layers.holds requires Expenses (Sales, budgets, Hit). There is NO instantiation of it for the score cumulants below in these declarations.
- YM/AnalyticNext/CONNECTED_LOG_IDENTITY/Marginal.lean blob 32ef9c834f089176d9a97a2fe3be781bc89b606d: Keep.block REQUIRES MeasurePreserving to an actual product marginal; this has not been proved for generated H.Selected.
- YM/Next/UV_STRESS/{Influence,Insides}.lean blobs 3e3c59609751583eba977e38d2c92abe49896387 and 09262e4f30631cbd4815295f7a2212fcea20a4ff: forward squeezed_steps/avoids_edges and back_product/through, NOT reverse posterior spatial mixing.
- YM/EveryPhase/{Decay,Vacuum}.lean blobs 777e82419b45d309700109dce01bc3cb790d29c8 and 389ffb8306de90675b05ce0632d27e8917722779: inverse_square heat bound and unique vacuum, not exponential time rate.
Upstream file prefix: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/
Independent existing research: rohanarun/yang-mills-mass-gap-auto-research@ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6, T03-infrared-estimates and T04-limits-and-scales (reopened); PRs #10–#13 still appear open. T03 owns the general telescope, normalized reverse kernel and source connected-mode bridge. This C2 result is a specific non-Abelian physical orbit path and its score pricing, NOT a newly discovered cumulant identity or literature novelty.

## 1. Concrete product modes and actual normalized posterior
Fix two finite, smooth, gauge-invariant bounded Wilson trace probes at the *fine* level N:
F_i(U)=(1/2) ReTr Hol_{gamma_i}(U), F_k(U)=(1/2) ReTr Hol_{gamma_k}(U).
The loops gamma_i and gamma_k are closed, physically separated and may be reflected/adjointed when appropriate; real SU(2) traces obey |F_i|,|F_k|<=1. Give their markers i,k load 0 (dimensionless) for this exact bounded test. Field i(x) is (1/2) ReTr Signals.along(x) for its closed loop, complex-embedded; smooth and gauge invariant. Source uses the MODE {i,k} as well as singleton {i}, {k}; separate singleton transport is NOT enough. For general load d_s, set f_{s,j}=a_j^{-sum_i d_i}*total_{s,j}/vacuum_j; the factors from Ride.bump and a_step cancel in the normalized Q_j step. This unit uses load 0, so f_{s,j}=ratios_s(j), bounded by product of finest |F_i|. Positive-power loads can destroy regulator-uniform B bounds; do not import the present estimate unchanged.

Let S=H.levels.clock.op(j,p), beta=H.beta(N,p,j+1), kappa=beta*S.kernel.penalty, Q_e(U,t)=S.prediction(U,t)(e) with joint t=(siteTags,bondTags). For coarse V, the exact positive posterior is:
 Pi_V(dU,t) = [ (H.rep N p (j+1)).eval(U) * S.likelihood(U,t) * PRODUCT_{all coarse e} S.penaltyZ(beta,G)^{-1} exp(-kappa G.price(V_e Q_e(U,t)^{-1})) * prior_f(dU)] / (H.rep N p j).eval(V).
Here StepData.chosen, Selected.steps and positive vacuum ensure normalization. Nothing factorizes the selected U density or the site/bond-tag posterior. The signed gas remains INSIDE positive full Rep.eval, not positive as isolated activities.

Let f_i=f_{i,j+1}, f_k=f_{k,j+1}, and C_{j+1}=f_{ik,j+1}-f_i*f_k. The corrected pair coefficient C_j=f_{ik,j}-f_{i,j}f_{k,j} is complex bilinear; with a reflected adjoint explicitly set f_k as the conjugate of that reflected insertion. Existing C1 written identity:
 C_j(V)=E_{Pi_V}[C_{j+1}]+Cov_{Pi_V}(f_i,f_k).
For ANY smooth output path V(t), with F on fine U fixed, the actual score is S_V(U,tags)=d/dt log S.noise(beta,Q(U,tags),V(t)), and
 d/dt C_j(V(t)) = Cov_{Pi_V}(C_{j+1},S_V) + Cum3_{Pi_V}(f_i,f_k,S_V).
This is conditional-probability calculus at fixed finite N,p,j and not a spatial estimate. IMPORTANT: C_{j+1} is prior connected fine data; the Cum3 term is the new joint response. Neither is removable by independent-output-noise arguments.

## 2. A non-pure-gauge physical cycle variation with exact score
Choose a SIMPLE four-edge closed plaquette cycle gamma on the coarse torus with four distinct stored links e0,...,e3; two traversed forward and two backward. Its ordered word is w=(V_e0,V_e1^{-1},V_e2,V_e3^{-1}), based at vertex v0, and H_gamma(V)=w0*w1*w2*w3 in SU(2). Set chi(V)=ReTr H_gamma/2=cos(theta), 0<=theta<=pi, and X(H)=(H-H^{-1})/2 in su(2). Under local gauge g at vertices, H transforms by Ad_{g(v0)}, X transforms by the SAME adjoint action. For each r let R_r=w_{r+1}...w3, A_r=R_r X(H) R_r^{-1} and lambda_r=1/4. Define the simultaneous smooth link tangent:
  dot V_e_r = lambda_r V_e_r A_r           when w_r=V_e_r (+ orientation)
  dot V_e_r = -lambda_r A_r V_e_r          when w_r=V_e_r^{-1} (- orientation).
Leave all other output links fixed. Distinct edges matter; repeated-edge words require a different accounting. This is *not* a pure gauge variation when 0<theta<pi: its Wilson-cycle character changes.

An exact noncommutative product-rule calculation gives dot H_gamma = H_gamma X(H_gamma) * SUM_r lambda_r = H_gamma X(H_gamma), hence
  dot chi = -(1-chi^2) = -sin(theta)^2;   dot theta = sin(theta)    (interior 0<theta<pi).
These are source-specific SU(2) quaternion/matrix identities using G.price and normalized trace, not lattice dynamical estimates. The vector field is gauge equivariant: the r-th link tangent transforms as g(src(e_r)) dot V_e_r g(dst(e_r))^{-1}; therefore V(t) is a gauge-equivariant family and chi(t) changes gauge-invariant PHYSICAL orbit data. One can choose a different simple loop, but changing a loop generally also changes other joint Wilson observables; no claim that this path holds all other physical boundary data fixed.

Because the source link penalty has G.price(z)=1-ReTr z/2 for SU(2), differentiating the COMPLETE Block.noise, not the likelihood or the selected density itself, gives the AUGMENTED CYCLE SCORE
  S_gamma(U,tags;V) = (kappa/2) * SUM_{r=0}^3 ReTr[ dot V_e_r * Q_e_r(U,tags)^{-1} ].
The finite Haar normalization penaltyZ is independent of V, and S.likelihood(U,tags) is fixed as V varies; none of its discontinuous fine-field branch choices is differentiated with respect to V. The posterior denominator derivative is cancelled by the covariance. This score retains all shared tags because ALL four Q_e_r are evaluated at the SAME latent (U,tags), not independent draws. It changes under the physical cycle variation as a sum of the FOUR oriented link scores, not a single open-link diagnostic.

Thus the precise source-facing necessary response reads
  D_gamma C_j(V) = Cov_{Pi_V}(C_{j+1},S_gamma) + Cum3_{Pi_V}(f_i,f_k,S_gamma).
If a cycle is remote from i,k, charge the union of ALL four S.prediction link footprints, both endpoint frames, routes/axial reads and shared tag-choice halo. KernelReads.pullback/test is a geometric covering tool, not a mixing estimate. Additional full generated density correlations, reflected/adjoint supports and the finer transported mode footprints are NOT erased. Define R physically from these entire expanded support sets, using the level-j physical spacing a_j, not simply the distance between nominal plaquette centers. If their expanded supports overlap, no off-diagonal hypothesis applies.

## 3. Exact finite SU(2) geometric price, and a useful endpoint subtlety
In unit-quaternion normalization, ||X(H)||=sin(theta), and for every edge ||dot V_e_r||=lambda_r sin(theta). Consequently
  SUM_{r=0}^3 ||dot V_e_r|| = sin(theta) = dot theta;
and the total l1 link path length from theta0 to theta1 along a forward integral curve is EXACTLY |theta1-theta0| <= pi, independent of p,N and number of links for general distinct-edge weighted simple cycles with sum lambda=1. The path direction changes with V but is smooth; compact finite SU(2) config space gives global ODE solutions. Limits theta->0 or theta->pi are reached only at infinite parameter time and have finite link-path length. A path that chooses X depending ONLY on the cycle holonomy vanishes at central H=+/-1; this is forced by adjoint isotropy at center. It is NOT an obstruction to all gauge-equivariant deformations using extra environmental data.

Pointwise |S_gamma|<=|kappa| sin(theta). For bounded dimensionless finest trace modes with Bi=Bk=1, Cauchy-Schwarz in the DIRECT equivalent derivative of f_ik-Qf_i Qf_k gives:
  |D_gamma C_j(V)|<=3|kappa| sin(theta).
This bound is source-specialized but NOT small with physical separation; kappa can grow with j, and even its path integral is just <=3pi|kappa|. It is no mass-gap progress by itself.

The stronger *conditional* comparison that could be useful is not a global chart in chi with a denominator 1/(1-chi^2). If a genuine actual-selected-law OFF-DIAGONAL producer proves, for every point of the orbit path and complete physical support separation R,
  |Cov_Pi(C_{j+1}, S_gamma)|+|Cum3_Pi(f_i,f_k,S_gamma)| <= epsilon_{N,p,j}(R) * SUM_e ||dot V_e||,
then integration yields |C_j(V(theta1))-C_j(V(theta0))| <= epsilon_{N,p,j}(R)*|theta1-theta0| <= pi epsilon_{N,p,j}(R), PROVIDED the path stays in the stated separated-support regime. This finite pi factor is a valid SU(2) gauge-invariant orbit-family *transport cost*, not a proof that epsilon decays. Other boundary orbit variables change along the path; it does not compare arbitrary two exteriors at fixed remaining orbit data. A bound merely uniform in the flow parameter without speed normalization would require a singular chi-chart near center and does NOT immediately give this pi estimate.

## 4. Source-producer audit: exact stopping point
What is actually supplied:
(A) Block.noise/density, Selected.steps, Signals.total_step, normalized vacuum and gauge-invariant modes supply the exact *finite-stage* posterior and differentiability of C_j in output variables.
(B) KernelReads.test/pullback and Influence/Insides supply forward/read geometry. They do NOT produce decay of either posterior covariance in the displayed score formula.
(C) Service.Layers.holds is conditional on an Expenses budget; Service.Offers is explicitly SPECULATIVE and assumes eventual Expenses for all eligible periods/levels. No read declaration derives the required C_{j+1}-score covariance or Cum3-score decay for the actual selected full posterior.
(D) Marginal.Keep.block demands a MeasurePreserving product marginal. The full generated selected density/conditional tags are not shown to satisfy it; using that theorem as a ready-made connected cancellation would assume away the obstruction.
(E) Even if a stagewise score estimate arose, one needs stage-summable constants at common positive m_phys, the interacting P0 terminal term, all RG fluctuation increments, and the T04 continuum/reflection/physical-time heat/spectral bridge. EveryPhase.Decay.inverse_square is polynomial; Vacuum.UniqueHeat is not a positive gap.

**Exact missing producer:** a proven, normalized, selected-H law estimate for the two *specific* score-connected expressions along a physically separated, gauge-equivariant joint plaquette-cycle flow, with correctly priced full read halos, and epsilon_{N,p,j}(R)<=A_j e^{-m_phys R}, m_phys>0 independent of cutoffs and chosen phases where claimed. Need a stage/scale budget and terminal control before exponential physical-time inference. No such producer was found in the actual inspected source interfaces. Absence in inspected declarations is NOT a repository-wide impossibility theorem. No additional strong assumption may be labeled a source theorem.

## 5. Executed falsifier / exact arithmetic
Executed locally:
  python3 -m py_compile check_cycle_score.py [exit 0]
  python3 check_cycle_score.py > check_cycle_score_result.json [exit 0]
  command -v lean; command -v lake [neither found; no Lean compilation]
The Python standard-library Fraction rational verifier tested eight noncommutative 4-edge SU(2) words with traversal signs +,-,+,-, independent rational gauge rotations at four vertices, and separate rational SU(2) predictors on each link. Tests: chain rule dot H=H X, dot chi=-(1-chi^2), exact tangent gauge equivariance, normalized Block.noise score gauge invariance under simultaneous endpoint gauge action on V and Q, exact link-speed envelope and central +/-I generator vanishing. All eight PASS, without floating tolerance.
SHA256 local script e30aa329c99aba60665d35f881b6b69e2049b6c0023ed580d6dc95daec955654; receipt d74c132590d81c3b35dc31a7ee5e7629ad535bfc8c6072774debf7f67c9d924c.

This test uses genuine noncommuting SU(2) quaternion *geometry* and the exact Block.noise normalization, but the selected predictors are hand-picked and **do not** arise from an actual patch prediction or H.Selected prior. It verifies algebra and orientation/gauge bookkeeping ONLY. There was one implementation error during the initial check: built-in Python sum concatenated quaternion tuples rather than vector-adding them; corrected to componentwise addition before the recorded PASS. Both failing debug and final outcome are disclosed. No claim of a selected Yang–Mills probability simulation, Lean proof, all-cutoff uniform dynamical estimate or external peer review.

## 6. Outcome and one next gate
**NARROW/PASS geometric sublemma:** An explicit gauge-equivariant, non-pure-gauge simple-cycle path gives exact multi-link posterior score and regulator-free <=pi link-path length for one SU(2) cycle angle. Source-matched written application, exact rational geometric control. This removes a false obstruction that an open-link coordinate derivative can NEVER be integrated along physical orbit data, while exhibiting the conditions and path scope precisely.

**FAIL physical response:** Source supplies NO separation-decaying estimate for Cov_Pi(C_{j+1},S_gamma) or Cum3_Pi(f_i,f_k,S_gamma), no A_j summability or interacting P0 control. No physical mass, exponential heat rate or actual continuum theorem. PR: NO/HOLD.

**Next ONE discriminatory question for S/B/C:** For this explicit four-link gamma, can B's *actual normalized selected* boundary comparison bound the two summed score terms per unit l1 link speed without importing the desired mixing as a premise? In particular identify a source-supplied signed-shape *relative normalizer* estimate for the same gauge-invariant event/probe, or document that no such producer exists and retire the score-transport-to-mixing route. Do not rederive this cycle geometry, the C1 one-link score identity, or forward cones.
