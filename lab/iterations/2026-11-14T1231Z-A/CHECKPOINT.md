# Lane A — Unit 3: actual nonlinear back-Wilson first harmonic and terminal gate

**2026-11-14 12:31 UTC · STOPPED / NARROW / PR NO.** One bounded source-backed test. No physical selected-law correlation rate; no constructed H.Selected, new Lean compilation, mass-gap proof, independent review or spectral bridge.

## Reset, source assumptions, and falsifier

**Missing obligation:** for a hypothesized selected 4D SU(2) RG history H.Selected, cutoff N, period p, stage j and phase, establish an actual normalized connected bound for gauge-invariant, correctly dimensioned insertions separated by physical distance R between FULL nonlinear/shared-tag and reflected read supports:

|Cov_{P_{j,N,p}}(F_A,F_B)| <= C_{A,B} exp(-mu R_phys), with mu>0 and constants uniform in the required cutoff, volume and stage limits.

This alone does not settle the interacting terminal covariance P_0, every fluctuation increment, infinite-volume/continuum limits or imaginary-time/spectral transfer. H.Selected is a source Prop hypothesis, not constructed in our program.

**Previous results:** A1 derived the existing back_product/through covariance transfer but its global-Hamiltonian Taylor remainder is vacuous at selected beta. A2 showed a positive fundamental-sheet subfamily defeats a coefficient-only *unnormalized absolute* connected-sheet majorant at growing beta. Neither is a physical covariance lower bound. S2 explicitly gave A one final *different* source test.

**This test:** choose a single actual, real normalized, gauge-invariant coarse fundamental Wilson plaquette F. Expand the complete actual nonlinear fine-input pullback f(U)=(back S beta F)(U), with S=H.S.op j p and beta=H.beta N p (j+1), in the fundamental **coarse-output** Peter–Weyl mode. Inspect the resulting fine-input coefficients and exact primary-source producers for a NONCIRCULAR normalized connected cancellation bound for f and a distant similar g at selected large beta. Falsify the shortcut “smooth central output noise implies smooth/rapidly decaying fine-input Fourier coefficients” using the exact source Patch convolution and branch. **Stop A** if the only remaining step is an assumed mixing, a hypothetical smoothness norm, elementary fine-loop coefficients, or another strong-coupling estimate.

**Steering read:** research/synthesis lab/QUEUE.md SHA 1bc2d0916a520bee816c2a3e5b518f80078f79a3; charter SHA 5b251dfc8f45430c7b21c88009f2fba2247d5263; S2 completed at lab/iterations/2026-11-14T1137Z-S. Prior A2 immutable commit 3ca2c3d2dc1a7338ae2ffa241e861316cc93d3ab.

## 1. Exact source-specific first harmonic: the FULL site array stays outside the product

Fix any fine configuration U and one global site tag array a:S.SitesChoice. Define the **joint** site weight

W_a(U) = product over ALL coarse sites x of Patch.frameMass(C,expandAt(embed x) U,a_x).

For each coarse positive edge e define the actual connector Y_{a,e}=S.connector(U,a,e), including the nonlinear shared frames at both endpoints and all length-L paths. Let

b_{a,e}(r)=Patch.predictorMass(C,Y_{a,e},r),
Q_{a,e}(r)=Patch.predict(C,Y_{a,e},r),
M_{a,e}(U)=sum_r b_{a,e}(r) mat(Q_{a,e}(r)).

Each M is a 2x2 quaternionic matrix of norm at most one but need not be a group element. The *same* a occurs in all four coarse-link means.

For SUtwo in its fundamental representation, kappa=beta*C.penalty>0. By the standard SU(2) central Haar first moment, conditional on U,a and a bond predictor r,

E[mat(V_e) | U,a,r]=alpha(kappa) mat(Q_{a,e}(r)),
E[mat(V_e^-1)|U,a,r]=alpha(kappa) mat(Q_{a,e}(r))^*,

where alpha(kappa)=I_2(kappa)/I_1(kappa), and star is Hermitian adjoint. This scalar is the local noise Fourier factor, not a spatial rate. Its derivation uses the SU(2) class angle Haar weight sin(theta)^2 and normalized source noise exp(-kappa*(1-cos theta))/penaltyZ.

The four distinct coarse edge coordinates in the oriented face have bond choices independent **only conditional on U and the entire common site array a**. Multilinearity of the noncommutative product gives this written exact identity for the real normalized plaquette trace F:

f(U) = alpha(kappa)^4 * sum_{a:S.SitesChoice} W_a(U)
  * ReTr( M_{a,e1}(U) M_{a,e2}(U)
          M_{a,e3}(U)^* M_{a,e4}(U)^* ) / 2.

The edge matrices are ordered as the four traversals of the oriented square, with the final two traversed backwards. All site tags outside the face remain represented in W_a, even if normalized locality subsequently sums them out. **Taking the product of separately site-tag-averaged edge means is incorrect.** We have not replaced f by a bare fine Wilson plaquette or made tags independent.

Derivation uses source Block.density/likelihood/prediction/noise and probability normalization; Bonds.gathered and scanned_back explicitly expose channels and conditionally independent bond fees. Block.chosen and Patch predictorMass_sum normalize tag weights. Insides.through gives the full fine shadow radius 9*Patch.radius, including path and frame reads. This is a source-aligned WRITTEN deduction of existing definitions, not a newly checked Lean theorem.

For any Peter–Weyl basis coefficient Phi_rho of the fine-link variables in the **full** shadow E_A, the actual fine-input coefficient is only the following unestimated Haar integral:

<f,Phi_rho>_Haar = alpha^4 * sum_a integral_Haar(dU)
  W_a(U) chi(M_{a,e1} M_{a,e2} M_{a,e3}^* M_{a,e4}^*)
  conjugate(Phi_rho(U restricted E_A)).

The exact low fundamental Fourier response of *output noise* does NOT imply quantitative decay of these fine-U coefficients or of the covariance under the actual P_N. At j=N-1 the selected fine P_N is the **interacting bare Wilson measure**, not Haar product; at earlier j it is the complete generated reference+regular+signed forced gas law.

**Flat-fine-field anchor:** for U=I, Patch.usesMin holds (frame_cut>0) and the unique centered minimizer under Branches is I. Every connector is I; the best predictor is I (predictor_cut>0). Therefore f(I)=alpha(kappa)^4. Since the history's fixed penalty is positive and conditional selected beta_N grows, alpha(beta_N*penalty) ->1. This defeats a uniform strict pointwise amplitude-contraction shortcut based only on output noise, but says nothing about physical covariance.

## 2. Exact connector-space countercontrol to the fine-input smoothness shortcut

For an arbitrary source Patch.Connector Y:Points->SU(2), define A(Y)=sum_r Patch.weight(r)*mat(Y_r). Identifying SU(2) matrices with unit quaternions, the actual source Patch.bondCost(Y,u)=1-<A(Y),u>. When A is nonzero its unique minimum is at u=A/|A| with minimum 1-|A|. With positive predictor cutoff 0<c<1, the source strictly uses best iff |A|>1-c. Therefore its **bond-tag averaged first moment** is exactly

M(Y)=A/|A| if |A|>1-c; M(Y)=A otherwise.

This is not an invented norm: it is Patch.predictorMass and Patch.predict evaluated exactly. The normalized and fallback branches do NOT agree at a nonzero threshold, making the raw connector->moment map potentially discontinuous. A smooth output noise factor cannot by itself remove that problem.

For the smallest admissible symbolic patch L=3,J=4, Patch.weight is fourfold convolution of 4D uniform {-1,0,1} draws. The first coordinate sign masses are EXACTLY (31/81,19/81,31/81) for negative/zero/positive. Define a legitimate connector Y_r=q(theta) for r_0>0, I for r_0=0, and q(theta)^-1 for r_0<0, with q(theta)=diag(e^{i theta},e^{-i theta}). Then

A(theta)=[19/81+(62/81)cos(theta)]I.

Choose source-allowed positive cutoff c=124/405. At exact rational SU(2) quaternion q=(3/5,0,0,4/5), cos(theta)=3/5 and A=281/405 I, so the minimum cost equals c; because usesBest tests STRICT <, it falls back and M=281/405 I. For cos(theta)>3/5 nearby, the unique best I is selected and M=I. The exact one-sided jump is 124/405 I. Two additional rational controls give A=343/405 I inside best for cos=4/5, and A=19/81 I in fallback for cos=0.

**Scope:** these are exact source-weight *connector-domain* statements. We did NOT prove that this family equals S.connector(U,a,e) for some fine U and the actual shared site frames; did NOT prove the full global site-summed f(U) jumps; did NOT certify other global Patch.Branches obligations or construct H.Selected; did NOT infer nondecay. The precise obstruction is to an UNQUALIFIED inference of fine-input smoothness from Patch.predictorMass and smooth output noise. A separate actual connector-range theorem or cancellation of branch jumps would be required before Fourier-regularity arguments could start.

## 3. Bounded source audit: no actual normalized cancellation producer found

Inspected historical upstream yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464 and confirmed current core blob SHAs match it:

- YM/RG/Block.lean b5b53828c5fb3fe94e1a69a4b0a24625371290ad: exact complete joint tag kernel, only kernel normalization/positivity and measurability.
- YM/RG/Patch.lean 1ba0ee683120d9355e9501b8139a31e8b8b752b8: discontinuous strict frame/predictor branches, selected minimizing frames, convolution weights.
- YM/Next/UV_STRESS/Bonds.lean c8b6aa0b5c881cd36f909cf55958afb3aa455dc1: back, scanned_back, fees/channels, gauge and bounded pullback; NO established fine-input smoothness or selected covariance mixing.
- YM/Next/UV_STRESS/Insides.lean 09262e4f30631cbd4815295f7a2212fcea20a4ff: existing back_product, through and 9*radius full shadow: locality, NOT selected statistical decorrelation.
- YM/Extra/MULTISOURCE_TRAJECTORIES/Signals.lean b74a5ab3dca8d4d3d81fad80bff1e3c3c04f4bf2: smoothness of **coarse-field pushed** totals/cumulants, source products and Ride.bump engineering. This is NOT fine-input smoothness of back F(U).
- YM/Extra/MULTISOURCE_TRAJECTORIES/KernelReads.lean 68ea1ca4b257dbb73ca53a754a759c2e1e52edf8: read footprints; Probability section contains no proved reverse mixing.
- YM/Extra/MULTISOURCE_TRAJECTORIES/Localization.lean 7edb779ed2c0c3546401a9638c39a720cc34d82a: local projection is under **Haar** and project_smooth requires smooth input; no selected-law independence.
- YM/Extra/MULTISOURCE_TRAJECTORIES/Service.lean 1f68214a97e7138ab9b89f0ffeb0235819e397b7: Offers is explicitly a strong speculative assumption.
- YM/AnalyticNext/CONNECTED_LOG_IDENTITY/Marginal.lean 32ef9c834f089176d9a97a2fe3be781bc89b606d: Keep.block requires a product-marginal preservation input, not supplied for the full selected joint law.
- YM/RG/History.lean 33365810cb4e12dac569e2e3b8d5436268614c0: H.Selected is a hypothesis and supplies the conditional bare endpoint/transfer.
- YM/Gauge/MatrixGroup.lean 9db6c958d7502f354bb0562cec862ac6b7fd2364 and YM/Next/FOUNDATIONS/SU2.lean 6126d2b2b823680c5268980a8a481ac85f863c23: defining SU(2) price=1-ReTr/2 and Haar representation.

We checked related rohanarun/yang-mills-mass-gap-auto-research open T03 PRs #10–#13. Fourier/Haar/Bessel first moments and quaternion weighted projection are standard mathematics; no novelty claim. Classical lattice-gauge character expansions (Drouffe–Itzykson 1978; Kogut 1979) establish prior art, not this source's missing physical estimate.

**What is precisely absent from the INSPECTED source declarations:** (i) an input-U Fourier/Sobolev/high-representation bound for the actual branch-sensitive weighted f, and more importantly (ii) any genuinely physical-distance-sensitive, **normalized** selected-law bound on Cov_{P_N}(f,g) uniformly in cutoff/volume/phase, including cancellations from the full real selected density. The exact f formula and abstract Fourier coefficient restatement do not provide either. This is a limited producer audit, not a theorem that no method could ever succeed.

## 4. Verification and disposition

Executed with exit 0:

- python3 check_back_fourier.py > checks.json
- python3 -m py_compile check_back_fourier.py

The standard-library Fraction script verifies exact source Patch.weight signs 31/81,19/81,31/81, at-cut A=281/405, cutoff and jump 124/405, two nearby branches, and a 16-term NONCOMMUTING quaternion four-link independent-bond-tag trace identity. Exact enumeration and product of means both yield 361/867. This confirms **finite connector and conditional bond-tag algebra only**, not the actual global frame map, selected-History simulation, Haar functional integration or a Lean proof. Source first-moment and flat-U deductions are WRITTEN.

**Outcome STOP A / no PR.** The terminal distinct-source test yields a correct shared-tag low output-mode representation and a source branch obstruction to naïve Fourier smoothing; it does not discharge any physical covariance estimate. Another coefficient-only, Taylor, contour, noise, or conditional-mixing exercise would repeat a retired route. The fourth A opportunity should be left unused. **One coordinator decision:** leave A stopped and prioritize B's selected normalized crossed-shell source producer and C's physical shared-tag score/cumulant gate, pausing either if its own final test yields only an assumed mixing axiom.
