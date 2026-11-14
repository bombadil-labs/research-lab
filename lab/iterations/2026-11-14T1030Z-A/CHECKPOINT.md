# Lane A · Unit 2 — connected SU(2) character-annulus entropy obstruction

**2026-11-14 (UTC); outcome NARROW / FAIL for a *coefficient-only absolute connected-sheet majorant*.** No source-derived selected covariance rate, no selected-history construction, no mass gap, no Lean compilation. The classical character expansion and annulus Haar contraction are a **written** source-specialized argument, not a new Lean theorem. The finite 4D geometry was **executed** with exact integer incidence checks. Numerical modified-Bessel evaluations are illustrative floating-point diagnostics.

## Reset before the bounded test

**Physical unsolved obligation:** For every assumed `H.Selected` SU(2) history, cutoff N, period p, stage j, selected phase and properly normalized gauge-invariant separated insertions F_A,F_B, obtain a *noncircular*, cutoff/volume/stage-uniform bound `|Cov_{P_j}(F_A,F_B)| <= C_{A,B} exp(-m_phys d(A,B))` with m_phys>0 in physical units and adequately controlled support charges, complete nonlinearly generated reference+regular+signed gas law, terminal P_0, every scale increment, and eventually reflected imaginary-time spectral transfer. No such estimate is available.

**Source hypotheses:** `YM/RG/History.lean` `Selected.starts/represents` and `Conv.band`; `YM/Wilson/Law.lean` `prior/bare/law`; `YM/Gauge/MatrixGroup.lean` `price`; SU(2) simple positive slope and `YM/Lattice/Scale.lean` `Schedule.divergent`; `YM/Next/UV_STRESS/Insides.lean` `back_product/through`. The required existence of `H.Selected` is **assumed**, not proved here. The complete block density in `YM/RG/Block.lean` includes shared site/bond tag likelihood and conditional noise; the observable pullbacks below retain that law.

**Previous exact result:** For two disjoint coarse-site supports, `f(U)=back S beta F_A(U)`, `g(U)=back S beta F_B(U)`, we have the *existing-source* one-step identity `Cov_{P_{N-1}}(F_A,F_B)=Cov_{P_N}(f,g)`; `P_N` is actual fine Wilson at selected beta_N. Full fine read regions are the source nine-patch `shadow S A/B`, not bare one-face sets. The previous global-energy Taylor remainder was vacuous; **do not repeat it**. A's earlier universal physical read-halo result also carries no decay.

**ONE falsifier:** Form a literal finite-volume SU(2) **character/spin-sheet expansion of the Wilson measure in this exact covariance**, retaining `f,g` as the actual nonlinear pullbacks. Test the proposed *uniform absolute coefficient-only connected-surface bound*: can the normalized fundamental face coefficient alone beat the entropy of gauge-invariant sheets connecting two disjoint local boundary loops at the selected `beta_N`? Reject this proposed majorization if an explicit **positive subset** of connected two-boundary surface terms already grows with fine separation for arbitrarily large allowed beta_N. This is a method diagnostic, not a test of actual normalized covariance decay.

## 1. The exact source-compatible expansion (without replacing the actual pullbacks)

At j=N-1, `P_N` is `Wilson.law G n beta_N` on product **probability Haar** links with `H(U)=sum_{faces} price(Hol_f)`; for defining SU(2), `price(U)=1-(ReTr U)/2=1-cos theta`. Let M be all six positive-axis faces per fine site. With `w_beta(U)=exp[-beta(1-cos theta)]`, SU(2) Weyl Haar measure on conjugacy classes is `(2/pi) sin^2(theta)dtheta`. Expanding in `chi_j(theta)=sin((2j+1)theta)/sin theta` yields

`w_beta(U)=a_0(beta) * [1 + sum_{j in {1/2,1,3/2,...}} (2j+1) u_j(beta) chi_j(U)]`
`a_0(beta)=e^{-beta}*2 I_1(beta)/beta; u_j(beta)=I_{2j+1}(beta)/I_1(beta).`

This follows from `∫w chi_j=e^{-beta}[I_{2j}(beta)-I_{2j+2}(beta)]=e^{-beta}2(2j+1)I_{2j+1}(beta)/beta` (classical SU(2) Weyl integration/Bessel recurrence). In particular the **fundamental** coefficient is `2u chi_{1/2}` with `u(beta)=I_2(beta)/I_1(beta)`. This convention matches `G.price`, not the distinct `Block.penaltyWeight` noise coefficient. At fixed finite beta and finite torus the analytic character expansion permits termwise integration of bounded measurable f,g.

Thus, exactly and without changing f or g,
`Z_beta/a_0(beta)^M = sum_{rho:faces->irreps} (prod_f d_{rho_f} u_{rho_f}(beta)) * ∫ [prod_f chi_{rho_f}(Hol_f(U))] dHaar(U)`,
`N_fg/a_0(beta)^M = sum_rho (prod_f d_{rho_f} u_{rho_f}) * ∫ f(U)g(U) [prod_f chi_{rho_f}(Hol_f(U))] dHaar(U)`,
and `Cov_{P_N}(f,g)=N_fg/Z_beta-(N_f N_g/Z_beta^2)`, with each numerator analogously defined. `f,g` here remain nonlinear shared-tag back-pullbacks and only their *full* read shadows are known. Character coefficients/intertwiner contractions of these f,g, plus vacuum normalizer cancellation, are **not** supplied by forward locality. No product-marginal or branch independence is inferred.

## 2. Exact connected two-boundary geometry, specifically in 4D

Choose two *fine* unit plaquette loops in the yz plane at x=0 and x=L, both at w=0, with disjoint supports. Their Wilson observables `W_A=chi_1/2(Hol_A)/2`, `W_B=chi_1/2(Hol_B)/2` are each gauge invariant and in [-1,1]. They are **test boundary modes, not claims that f=W_A or g=W_B**. Work in a 4D box large enough to avoid torus wrap.

The four lateral walls along the unit square yz cross-section give an embedded orientable annulus of `4L` fundamental representation plaquettes connecting the loops. On one wall, at each even x in `{0,2,...,L-2}` for even L, independently replace that wall face by the other five faces of an outward unit cube in the fourth coordinate w. Each replacement increases total plaquette area by **4** and keeps both oriented boundary loops unchanged. The k=L/2 cubes are nonadjacent; every selection of m cubes is a distinct connected oriented annulus with `F=4L+4m` faces. On a large period torus there is no winding conflict.

For this **single nonbranching fundamental-sheet subfamily**, integrate each internal link with Schur orthogonality `∫U_ab overline(U_cd)dHaar(U)=delta_ac delta_bd/2`, and put external `chi/2` on each boundary loop. The oriented surface has Euler characteristic `chi=V-E+F=0`. Face coefficient `(2u)^F`, 1/2 per touched Haar link, 2 per closed color-index vertex, and 1/2 for each external trace give **a positive term `2^{V-E+F-2}u^F=u^F/4`** after the common `a_0(beta)^M` is factored. This is a *written standard nonbranching SU(2) graphical contraction*, not an independent source Lean proof or an equality for the full physical correlator. Every such sheet is connected to **both** boundary probes and contributes to the **un-normalized two-loop numerator**; cancellation through other spin-foam assignments and the full vacuum/product subtraction is not controlled.

Therefore a proposed coefficient-only **absolute connected-sheet majorant** that retains these terms must pay at least

`A_L(beta) >= (1/4) sum_{m=0}^{L/2} binom(L/2,m) u(beta)^{4L+4m}`
`             = (1/4) [ u(beta)^8 (1+u(beta)^4) ]^{L/2}.`          **(A-ANNULUS)**

If the bracket exceeds 1, this *particular absolute majorant* grows exponentially in lattice separation L; it cannot be bounded uniformly in p by `C exp(-m L)` with m>0 and C fixed. In particular the **exact rational sufficient test** `u >= 15/16` implies `u^8(1+u^4)>1`; the integer numerator minus denominator for the test is **16,232,961,179,969 >0**. Floating-point root `u_*=0.932114242908405...`, equivalently beta_*=21.8305574989... in the present price convention, is *illustrative only*; the rational threshold and `u(beta)->1` are sufficient for the analytical obstruction.

Because `H.Selected.represents` imposes `beta_N >= hatBeta(N)/2`, `hatBeta(N)=bar+G.slopeConstant*Schedule.scale(N)`, `Schedule.divergent` and SU(2) simplicity imply `G.slopeConstant>0`, **beta_N goes to infinity with N, uniformly in p for a fixed selected calendar**. The single-face SU(2) Gibbs law concentrates at the identity, so `u(beta)=I2/I1 ->1`. Thus the sufficient rational threshold is inevitably passed for all sufficiently large N *conditional on such an H.Selected*, while arbitrarily large L is available by increasing period p. The method failure is source-compatible with the actual weak-coupling/UV trajectory; it is **not** limited to the previous M=6n^4 global-energy blunder.

### Scope and critical limitations

- The linked annulus is a **positive subfamily of character assignments in an unnormalized numerator** for two elementary *fine* test loops. It is not a proven lower bound for `Cov_{P_N}(W_A,W_B)`, much less `Cov_{P_N}(f,g)`. The latter have unknown, possibly signed *joint* Peter–Weyl/connector coefficients induced by the nonlinear fine→coarse kernel and shared tags.
- Character factors are individually positive for beta>0 but **general 4D spin-foam/intertwiner contractions are not componentwise positive**, and connected cumulants subtract products and vacuum bubbles. Therefore (A-ANNULUS) does **not** refute all nonperturbative contour methods, Wilson clustering, or weak-coupling resummations.
- This is an obstruction to **bounding absolute connected sheet counts using just one universal fundamental-face weight u(beta), without compensating normalization or linked-intertwiner/resummation structure**. Existing strong-coupling/character expansions are established prior art; no new general or published-literature novelty claim.
- For the actual f,g, one must analyze all full fine read supports and their nontrivial representation modes; a single fine boundary plaquette need not have a nonzero lower-bounded Fourier projection of f or g. Nor does this address the interacting generated P_0, reverse Q_j increments, phase, cutoff-uniform engineering constants, or the T04 spectral heat rate.

## 3. Executed reproducible control (not Lean or YM probability simulation)

`check_character_annulus.js` contains the **same functions executed in the Javascript tool runtime**: exact oriented integer 4D cubical chains, 4D faces as pairs of axes and coordinate bases, oriented face boundaries, connected-face graph, manifold edge incidence, Euler count, disjoint outward cubical bulges and a positive-term binomial histogram. Every one of the 2,4,8,16,32 surfaces at L=2,4,6,8,10 respectively passed **equal oriented two-loop boundary**, connected single component, Euler 0, boundary has exactly 8 edges, incident-face count 1 or 2 per edge, area `4L+4m`, and uniqueness. In particular for L=10, histogram for faces 40,44,48,52,56,60 is `1,5,10,10,5,1`. Exact BigInt check verifies the rational threshold by strict positive difference. Numerical I_2/I_1 from convergent positive Bessel power series: beta 20 gives u≈.925988 and bracket≈.937989; beta 24 gives u≈.938180 and bracket≈1.065168. Numerical Bessel values are not interval-enclosed certifications. **No Node replay, Monte Carlo, selected-history computation, source Lean/Lake compilation, or spectral proof was performed.** Inspect `checks.json` for all receipts; the source script is runnable with `node check_character_annulus.js`. Tool execution was the `runChecks()` function in a fresh V8 isolate, whose source was preserved in the script.

## Source pins and novelty audit

Read historical and default-branch blobs; all current blobs listed here still match pinned hashes:
- `YM/Wilson/Law.lean` `89ac2a90f9b29bb36145a84001277dd579af7993` — actual bare normalized Haar law, faces, price energy.
- `YM/Gauge/MatrixGroup.lean` `9db6c958d7502f354bb0562cec862ac6b7fd2364` — normalized trace price.
- `YM/RG/History.lean` `33365810cb4e12dac569e2e3b8d5436268614c0f` — selected endpoint, beta band and hatBeta definition.
- `YM/Lattice/Scale.lean` `4efad799c5afc57f59cda001d6708a6f88de80df` — scale diverges; periods grow.
- `YM/Examples/SU2.lean` `0340acbdf97ad763860a15cbd2c41f3263d2b796` — nonabelian simple SU(2).
- `YM/RG/Block.lean` `b5b53828c5fb3fe94e1a69a4b0a24625371290ad`; `YM/Next/UV_STRESS/Insides.lean` `09262e4f30631cbd4815295f7a2212fcea20a4ff` — actual hidden shared-tag back and full shadow.
- `YM/RG/Activities.lean` `68d9b34b5ad48022c1717158da1978f67fffb7c8`; `YM/Extra/MULTISOURCE_TRAJECTORIES/Signals.lean` `b74a5ab3dca8d4d3d81fad80bff1e3c3c04f4bf2` — generated law and joint modes; not replaced by bare Wilson after RG.
Source prefix: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/

Related rohanarun/yang-mills-mass-gap-auto-research currently retains PRs #10–#13 and T03/T04 posterior/regular/terminal bridge. Code-search there found no 'character expansion' or 'spin foam' results; this is **not** a proof of global novelty. Classical strong-coupling/character sheet methods predate the lab (e.g. Kogut, Rev. Mod. Phys. 51 (1979); Drouffe–Itzykson Phys. Rep. 38 (1978); and https://qft.org/lattice-hamiltonian/lattice-gauge-theory/strong-coupling-character-expansions/). Our contribution is a transparent **source-specific admissibility test** of one proposed bound, not a new general Yang–Mills result.

## Decision and next discriminating gate

**NARROW / no PR.** Retire only **coefficient-only absolute connected-sheet counting with `u=I2/I1`** at the unbounded selected beta_N. The necessary nonperturbative control must either (i) retain denominator/connected cumulant cancellations with a gauge-compatible resummation, or (ii) exploit actual nonlinear back-pullback representation coefficients plus a nonperturbative source dynamical estimate. Both are currently missing. **Next A decision for S:** either assign ONE source-level check of the *actual* f,g gauge-invariant representation coefficients / a specific normalized connected cancellation producer, with a falsifiable gate, or pause this branch rather than repeating textbook strong-coupling failures. Complete physical response and spectral bridge still OPEN.
