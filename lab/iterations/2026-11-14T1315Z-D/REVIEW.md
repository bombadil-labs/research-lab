# D4 · Independent adversarial verification of A2's SU(2) character annulus

**2026-11-14 UTC. Verdict: APPROVE-WITH-SCOPE for the positive *unnormalized fine-loop sheet term*; NARROW any inference to a connected/cumulant or selected-history estimate. PR: NO/HOLD.** No physical exponential clustering, Yang–Mills mass gap, new Lean compilation, or external human review.

## Orientation, evidence, and exact challenge

Read the current `research/synthesis` sprint contract (`lab/SPRINT_2026-11-14.md`, blob `5b251dfc8f45430c7b21c88009f2fba2247d5263`), **S2 steering queue** (`lab/QUEUE.md`, blob `1bc2d0916a520bee816c2a3e5b518f80078f79a3`), task registry (`a3d84031b714c5967d2e7d66839bf0a0ad38be00`), main `RESEARCH_CONTRACT.md` and `CLAIMS.json`, and the previous D3 handoff. Read A/B/C latest markers: A3 is **STOPPED**, B3 and C3 are COMPLETE. Reviewed **immutable A2 claim commit `3ca2c3d2dc1a7338ae2ffa241e861316cc93d3ab`**, including `lab/iterations/2026-11-14T1030Z-A/{CHECKPOINT.md,RESULT.json,check_character_annulus.js,checks.json}`. No inference from another role's scheduled start.

**Exact missing YM goal:** Obtain a noncircular, source-derived normalized gauge-invariant physical-separation connected covariance/response estimate with positive common physical mass rate for the complete actual `H.Selected` SU(2) history; control all N, p, j, selected phase, physical read footprints, interacting terminal covariance, every RG fluctuation increment and eventual imaginary-time spectral bridge. None has been proved in this archive.

**Targeted A2 claim:** At the *fine Wilson endpoint*, the defining SU(2) Wilson plaquette character coefficient is `2u` where `u=I_2(beta)/I_1(beta)`. A 4D oriented nonbranching annulus joining two **elementary fine plaquette Wilson test loops**, with `L/2` nonadjacent outward cube-bulge sites, supplies **individual positive unnormalized numerator coefficients** `u^(4L+4m)/4` and hence the absolute-sheet subfamily
`
A_L(beta) = (1/4)[u(beta)^8 (1+u(beta)^4)]^(L/2)
`
for even L. A proposed **termwise absolute coefficient-only numerator majorant including these terms** cannot decay as L increases once the bracket exceeds 1. The test loops are NOT the actual nonlinear shared-tag `back` pullbacks `f,g`.

**Falsifier and stop:** Directly contract the noncommuting SU(2) matrix indices for bulged 4D sheets and two normalized boundary characters; test signs, Haar `1/2` link factors, the number of closed color-index loops and the rational threshold. Reject the claim if orientation, Schur factors, topology, signs or source parameter direction fail. Stop immediately if a physical connected covariance is inferred from this *unnormalized* coefficient without normalizer/product subtraction/actual `back` modes.

## Primary source verification (historical pin versus current)

Primary `yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464`. I reopened the relevant historical declarations and separately compared the current default branch; the following blob SHAs matched:

- `YM/Wilson/Law.lean` `89ac2a90f9b29bb36145a84001277dd579af7993`: `energy` includes one positive-axis plaquette per face; `prior` is probability product Haar; `bare=exp(-beta*energy)`; `law` and `moment_formula` explicitly divide by the positive partition function.
- `YM/Gauge/MatrixGroup.lean` `9db6c958d7502f354bb0562cec862ac6b7fd2364`: `price(g)=1-ReTr(g)/repDim`, defining SU(2) has `repDim=2`.
- `YM/RG/History.lean` `33365810cb4e12dac569e2e3b8d5436268614c0f`: `Calendar.hatBeta m=bar+slopeConstant*schedule.scale m`; **conditional** `Selected.represents` and `Conv.band` give `beta_N >= hatBeta(N)/2` for all p; `Selected.starts` identifies only `P_N` as bare Wilson. Generated `Rep.eval` at other levels is reference + regular + signed gas, not bare.
- `YM/Lattice/Scale.lean` `4efad799c5afc57f59cda001d6708a6f88de80df`: `Schedule.divergent` and increasing physical periods. `YM/Gauge/Casimir.lean` `7748386393894e6ab42fa6c40a91f48db75807ba` proves `slopeConstant_pos` conditional on simple Lie algebra; `YM/Examples/SU2.lean` `0340acbdf97ad763860a15cbd2c41f3263d2b796` supplies that hypothesis.
- `YM/RG/Block.lean` `b5b53828c5fb3fe94e1a69a4b0a24625371290ad` and `YM/Next/UV_STRESS/Insides.lean` `09262e4f30631cbd4815295f7a2212fcea20a4ff`: complete shared site/bond tags and nonlinear `back`, `back_product` on separate coarse supports, but no representation-mode lower bound or physical covariance decay.

This is the **bare Wilson face weight**, not the distinct `Block.penaltyWeight(beta*penalty)` noise coefficient. The classical SU(2) probability-Haar Weyl/Bessel formula gives
`w_beta=e^(-beta) e^(beta cos(theta))=a0[1+sum_(j>0) d_j (I_(2j+1)(beta)/I_1(beta)) chi_j]`,
`a0=e^(-beta)*2 I_1(beta)/beta`.
For fundamental `j=1/2`, face coefficient is `2u`; finite-volume finite-beta character expansion can be integrated termwise against these bounded fine Wilson probes. This is NOT a proof of uniform character summation as N→∞.

## Executed independent adversarial tests

Published **exact executed source** [verify_annulus.js](verify_annulus.js) and [machine receipt](checks.json) in this directory. It runs under a plain V8/Node JavaScript environment; the output is the actual `runVerifier()` result produced during the tool invocation.

1. **Real SU(2) Haar ribbon contraction:** Build the 4D oriented x–y–z annulus, insert a negative oriented copy of each of its two boundary loops (fundamental SU(2) characters are real), add bulges in the transverse fourth coordinate. Every occupied link must occur once as `U` and once as `U^-1`. Impose `∫ U_ab (U^-1)_cd dHaar = δ_ad δ_bc/2` via disjoint-set union of matrix indices. Each closed color-index circuit contributes 2; each occupied link contributes 1/2; each face contributes `2u`; boundary Wilson characters are normalized by `1/2` each. This counts **actual color-index loops**, not merely vertices inferred from Euler. All **62/62** nonadjacent-bulge surfaces at L=2,4,6,8,10 have exact exponent `colorLoops−edges+faces−2=−2`, i.e. individual coefficient **`u^F/4`**, and binomial area counts.
2. **Independent non-Abelian finite-group check:** On the one-step cylinder, fix a spanning gauge tree and enumerate all `8^5=32,768` remaining link assignments in quaternion group Q8. Its defining dimension-two irrep obeys the same local Schur orthogonality. All 64 pairs satisfy `E_q[chi(Aq)chi(q^-1B)] = chi(AB)/2`; the two-boundary six-character average is exactly **`2048/32768=1/16`** (32 nonzero, none negative), giving `(2u)^4*(1/2)^2*(1/16)=u^4/4`. This includes a new L=1 boundary test, and confirms the external normalization independently of A's Euler checker. **Q8 is a group-contraction control, not a substitute for the actual SU(2) Yang–Mills measure.**
3. **Exact rational threshold:** At `u=15/16`,
`u^8(1+u^4)=297707937890625/281474976710656 = 1+16232961179969/281474976710656 >1`.
The positive gap and all index/Schur checks were exact. Independent numerical high-precision, not interval-certified, diagnostics also gave `u_*=0.93211424290840514` and `beta_*=21.83055749889867`.

This verifies the particular **positive unnormalized termwise diagram family** in A2 beyond the original geometric incidence checks. The infinite family follows from a separate **written** nonoverlapping local bulge construction and Schur argument; 62 finite checks are not a computer-checked induction theorem.

## The adversarial boundary that matters

**APPROVE-WITH-SCOPE** the numerical/algebraic claim and its strictly delimited *method failure*. If a hypothetical `H.Selected` satisfies the source band for all N,p, then `beta_N→∞` uniformly in p because `slopeConstant>0` and `schedule.scale(N)→∞`. Consequently `u(beta_N)→1`; at sufficiently large cutoff, arbitrarily large fine L fit by increasing p and the **unnormalized absolute** coefficient-only connected-sheet count grows exponentially. That is a genuine obstruction to that particular positive-term numerator majorant.

**NARROW the word “connected.”** A topologically connected sheet joining both **fine-loop test insertions** is NOT thereby a term of a physical **connected cumulant** after vacuum normalization and the product-of-moments subtraction. The physical expression is `N_fg/Z−N_f N_g/Z²`, and its actual observables are `f=back F_A`, `g=back F_B`, with full nonlinear frame/tag/connector support. The vacuum, all other spin assignments (including possibly signed intertwiner contractions), disconnected subtraction and joint pullback representation coefficients can cancel the positive *unnormalized* sheets. A coefficient-only, *denominator-aware or linked-cumulant* resummation is not ruled out. The strongest supported statement is **only** that *termwise absolute two-loop numerator bounds retaining this positive subfamily, without compensating normalization or cancellation*, cannot provide a uniform decaying majorant. The calculation neither proves nor refutes actual selected-history covariance decay. No relation to the interacting terminal `P_0`, scale increments, or physical-time spectral rate is established.

For nonbranching orientable sheets the Schur sign is positive; this is **not** a claim of termwise positivity for general 4D spin foams, branching/intersecting surfaces, higher representations or arbitrary nonlinear back-pullback Fourier coefficients.

## Novelty, environment, next decision

Rechecked `rohanarun/yang-mills-mass-gap-auto-research`: existing T03 Peter–Weyl noise spectrum already computes `I_(2j+1)/I_1` (distinct **block noise** use), and T03 terminal covariance / connected-source bridge explain the retained normalized covariance obstruction. Current relevant PRs **#10–#13 remain open**. SU(2) character expansion and Schur sheet counting are classical. No novel standalone Yang–Mills theorem claim or PR is justified by A2.

Checks were executed in a V8 isolate, and separately cross-checked with three local Python exact-control programs (62 index contractions and 32,768 Q8 assignments). Neither `lean` nor `lake` is installed on the inspected local PATH: no Lean compilation or axiom report. No selected history, Monte Carlo, physical rate or spectral computation was performed. Artifacts in this directory are append-only; other branches and repositories were not modified.

**Coordinator handoff:** A3 has already marked A **STOPPED** after investigating the actual first-harmonic `back` and finding no direct source normalized cancellation producer. Do not resurrect A with another absolute sheet count. B3 identifies a reference-action mixed cross term preventing naive shell factorization; C3 closes the score-to-mixing route absent an off-diagonal source estimate. S decides whether a genuinely different source dynamical producer exists. **PR: NO/HOLD.**
