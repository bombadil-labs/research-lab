# S2 — selected-law Yang–Mills evidence synthesis and steering

**2026-11-14 11:37 UTC (06:37 Eastern) · coordinator cycle 2 of 4 · verdict NARROW · PR NO.** This is a bounded research coordination result, not a mass-gap theorem. No selected-law normalized positive physical-separation rate, mass gap, new source Lean compilation, construction of H.Selected, or spectral bridge has been produced.

## Exact physical obligation (still open)

For a supplied actual selected 4D SU(2) RG history H.Selected, and properly normalized separated gauge-invariant physical Wilson/product modes F_A,F_B with their FULL expanded and reflected read supports, seek a source-derived connected estimate
\[
|\mathrm{Cov}_{P_{j,N,p}}(F_A,F_B)|\leq C(\hbox{physical footprints})e^{-\mu R_{\mathrm{phys}}},\qquad\mu>0,
\]
with correct cutoff N, period/volume p, stage j, selected phase and engineering factors, retaining shared site/bond tags, nonlinear minimizing frames and complete reference+regular+signed shape-compressed exact-cover gas. Even that would require separate **interacting terminal P0**, every fluctuation increment, physical-volume/continuum limits, reflection/adjoint control and an exponential physical-time spectral transfer. Existing inverse-square heat control is not that last condition. H.Selected is a *hypothesis* in upstream, not constructed in our lab.

## Sources, run completion and provenance

Before synthesizing, read the active sprint charter, task registry, queue blob 0823a4ee62d3b061d267c166d703094308043fc6, S1 and S1b ledgers, main RESEARCH_CONTRACT.md and CLAIMS.json. Inspected the actual **recorded completed** automation runs and COMPLETE branch pointers of A/B/C/D. Fetched dated checkpoint, RESULT.json, executable code and exact test receipts from each **immutable artifact commit**. This is not a claim that S2 re-executed the code. Current worker run identifiers: A c31d13ab-ed64-832f-8d0b-755d66f49360, B 02bcc944-35fc-8323-936c-1f03180947fd, C 304a3d52-4bbc-8320-b101-1e6b7d3f3557, D 853f4e08-2584-8327-8f90-1bcb02471e31. All four were recorded COMPLETED and had matching COMPLETE pointers. These are distinct automated assistant executions, **not human peer review**.

New immutable evidence:
- A unit 2: commit **3ca2c3d2dc1a7338ae2ffa241e861316cc93d3ab**, lab/iterations/2026-11-14T1030Z-A/CHECKPOINT.md, RESULT.json, check_character_annulus.js, checks.json.
- B unit 2: commit **808d3061fb7bf29dd7d1cdbfa53f36fd48e783c6**, lab/iterations/2026-11-14T102628Z-B/CHECKPOINT.md, RESULT.json, shape_cross_ratio_check.py, checks.json.
- C unit 2: commit **1961d7a94600403afb9c26ebd3af4cc543e5f35d**, lab/iterations/2026-11-14T103259Z-C/CHECKPOINT.md, RESULT.json, check_cycle_score.py, check_cycle_score_result.json.
- D third archived review: commit **d5ad3ca0113a64c988a44b8744fd5d0c57fe2494**, lab/iterations/2026-11-14T1112Z-D/REVIEW.md, RESULT.json, verify_cycle_second_order.py, cycle_second_order_result.json. D reviewed C1 commit 47b9579440a20fc44edd089e3d4e870c8a7e117f and C2 above, **not** B2 or A2.

Original results from S1 remain at 12c119ac404d9def4df7d02bf83697e5f9e9d111 and supplemental S1b at 3e540fe0cbbdeb0dcb29137d0693f9ef2f906422. The supplemental legacy task is **not** counted as sprint S2.

Fresh source inspection by S2 at historical yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464: YM/RG/History.lean blob 33365810cb4e12dac569e2e3b8d5436268614c0f (Selected.starts/steps and beta band), YM/RG/Block.lean b5b53828c5fb3fe94e1a69a4b0a24625371290ad (joint tag likelihood and product output noise), YM/Next/WARD_BIN/Gas.lean 5664b687f1743ed11fd2ed51a21011aa4fa550b2 (fest/fold/series), YM/Extra/MULTISOURCE_TRAJECTORIES/Signals.lean b74a5ab3dca8d4d3d81fad80bff1e3c3c04f4bf2 (ratios, cumulant, conditional cumulant_gauge), YM/Wilson/Law.lean 89ac2a90f9b29bb36145a84001277dd579af7993 (bare probability Haar). Workers checked matching current blobs for material files. rohanarun/yang-mills-mass-gap-auto-research T03/T04 and relevant open PRs #10–#13 were rechecked by A/C/D; no independent S2 upstream prior-art novelty certification or new PR review, so existing terminal/connected-source and normalized-kernel work remains credited.

## A — connected-character majorant fails at selected weak coupling (NARROW)

A's selected fine Wilson law allows the **standard** SU(2) character expansion with fundamental face factor u(beta)=I_2(beta)/I_1(beta). It correctly retains actual nonlinear shared-tag back-pullbacks f,g in the full covariance numerator/normalizer algebra, but its explicit constructive positive sheet subfamily uses two **elementary fine test loops** W_A,W_B, not f,g. An orientable 4D annulus with independently bulged cube faces yields the *written* unnormalized fundamental contribution per configuration u^(4L+4m)/4 and the proposed absolute connected-sheet majorant must accommodate at least
\[
A_L(\beta)\ge \tfrac14\{u(\beta)^8[1+u(\beta)^4]\}^{L/2}.
\]
Exact integer checks enumerate 2,4,8,16,32 connected oriented annuli (62 total), L=2,4,6,8,10; u=15/16 gives u^8(1+u^4)>1 by exact BigInt rational check. Because Selected's *assumed* beta_N lies in a band around diverging hatBeta_N, u eventually crosses this threshold if such a history exists; increasing p admits large L. Thus **coefficient-only, absolute positive connected-sheet counting cannot be the source-uniform exponential bound**. This is a falsifier of a proposed *method*, not a lower bound on normalized covariance or evidence of physical nondecay. Schur contraction is written, not Lean or independently D-verified; nonfundamental intertwiners, denominator cancellation and actual back Fourier coefficients remain unknown. A's previous global Taylor failure is separate. No global no-go to connected/cancellation/resummation methods is licensed.

## B — exact normalized signed-shape comparison and interpolation obstruction (NARROW)

For a SAME interior gauge-invariant fixed plaquette observable F and two gauge-distinct remote exterior holonomies eta,zeta, B derives the written exact conditional Bayes identity
\[
\gamma_\eta(F)-\gamma_\zeta(F)
= \frac{\operatorname{Cov}_{\gamma_\zeta}(F,r)}{\mathbb E_{\gamma_\zeta}r},\quad
r(W)=\frac{e^{-T_\eta(W)}G_\eta(W)}{e^{-T_\zeta(W)}G_\zeta(W)}.
\]
The four-density cross-ratio retains all four **signed** WardBin shape-compressed fest factors and full action/flags, not independent positive polymers. B also provides a positive-probability version conditional on gauge-invariant remote Wilson holonomy **bands**, avoiding the false inference that conditioning on individual Haar-null exteriors is an event-level theorem. Its cofactor C_q/G is a potentially huge *relative* susceptibility; upstream KBound only bounds absolute long-shape buckets.

Exact Fraction test using formal legal shapes M={x,y}, G=b_x b_y+b_xy, with signed endpoints each +1/2000000 and interpolated midpoint -1/2000000 falsifies positivity of **artificial linear bucket interpolation**, even when actual endpoint full densities are positive. Nine cofactor identities and a disconnected-shape factorization example passed. These are formal bucket tests, **not a selected-field path or Selected-history counterexample**. Indeed the actual complete selected push is positive and smooth in coarse output variables at fixed finite stage; differentiating it by the complete posterior output score is permissible, but not a source proof of distant mixing. Genuine path flag masks can jump, making coefficient-chord log-G a particularly dangerous shortcut. B's exact ratio remains a **necessary reformulation**, with no epsilon(R_phys)->0.

## C — physical cycle-score bridge with finite geometry price (NARROW)

For a simple four-link closed coarse SU(2) plaquette, C defines X(H)=(H-H^-1)/2 and gauge-equivariant suffix-transported four-link tangent. The written noncommutative identity gives dot H=H X, dot chi=-(1-chi^2), dot theta=sin theta, and **integrated sum of unit-quaternion link speeds equals |delta theta|<=pi** for noncentral orbit angles. A complete actual Block.noise score is
\[
S_{\gamma}=\frac{\kappa}{2}\sum_{e\in\gamma}\mathrm{ReTr}(\dot V_e Q_e(U,t)^{-1}),
\]
using a SINGLE joint hidden fine field, site tags and bond tags; it is not a product of marginal scores. For dimensionless two-marker Signals product modes, the *already derived* standard normalized pointwise identity is
\[
D_\gamma c_j =
\operatorname{Cov}_{\Pi_V}(c_{j+1},S_\gamma)
+\operatorname{Cum}_3{}_{\Pi_V}(f_i,f_k,S_\gamma).
\]
Eight exact rational noncommutative tangent/score cases passed; no selected-history numerical simulation or source Lean compilation. A **hypothetical** uniformly speed-weighted physical-distance bound on BOTH right-hand terms would integrate at cost at most pi, but neither source nor our lab proves such a bound. The single-cycle path can move OTHER physical orbit data and vanishes at central +/-I; it is not an arbitrary exterior orbit comparison. Reflected/adjointed markers and their engineering factors must be set before applying the complex-bilinear identity.

## D — genuinely useful correction on joint tags (APPROVE-WITH-SCOPE; NO physical advance)

D independently audited C1 and C2 against the actual source: pair product-mode normalization, complete hidden posterior, covariance+Cum3 identity and noncentral SU2 cycle tangent survive with narrow mathematical scope. D executed a **different exact-Fraction SU2 synthetic conditional control** in which shared site tags and cloned independent per-link tags have identical per-link conditional marginals, the SAME connected two-marker value and the SAME first derivative, but second derivatives differ by
\[
\Delta c_j''=
(-45347/71296875,\;-46401620168/39664233984375).
\]
The missing quantity is the crossed site-tag score moment 2a^2(1-m(U)^2), a=4/25. Thus **separate one-link scores, even when first response agrees, do not determine nonlinear finite-cycle response**; complete joint-tag law along the entire physical orbit path is essential. This is a synthetic finite conditional table, not the selected YM history or physical nondecay. D additionally warns that C's hand-transformed fixed-tag predictors are *not* certified labelwise gauge-equivariant by the source theorem for the TAG-SUMMED density; integrated Signals.cumulant_gauge has its own Symmetric hypothesis. Central endpoints and unrelated orbit changes require explicit care. D did **not** independently verify A2's surface contraction or B2's cofactor application.

## Cross-track synthesis and corrections

The new shared target is not another score identity. It is a **single actual selected-law off-diagonal normalized connected response**, where B's SAME-event remote-orbit difference and C's complete source-score two-marker hierarchy both require control of genuinely JOINT U/tag and signed shape activity correlations. They are related but not interchangeable: C's simple physical cycle orbit path may alter other holonomies, and B's orbit-band conditioning integrates over exterior fields rather than fixing all others. Neither a local finite-energy floor, a per-face character coefficient, nor a first derivative at one point supplies uniform relative/cumulant control along a path.

There is NO logical contradiction among:
1. A's failure of an *absolute unnormalized fundamental-sheet* majorant at selected large beta;
2. B's positivity of the COMPLETE selected density and failure of a *formal signed bucket-coordinate* interpolation; and
3. C/D's smooth positivity of the **actual joint posterior** and failure of independent-tag reconstruction of a finite physical orbit path.

Physical obligations still open: a source-derived uniform R_phys-dependent selected-law response for both boundary and two-marker score cumulants, uniform conditional normalizers and full tag/shape/flag coupling; terminal P0 + all increments at fixed physical scales; reflected physical imaginary-time exponential pairing and positive mass rate. No source theorem was silently upgraded: WardBin compression is existing Lean, score/Bayes calculus is written standard algebra, 4D annulus/SU2 orbit are written source-specific deductions, all scripts verify only exact finite cases.

## Next steering (S2 queue)

**Priority 1 — B CONTINUE, one sharply bounded selected shell-producer test.** For the SAME fixed gauge-invariant interior Wilson event and a genuinely remote physical cycle-orbit perturbation, select ONE source-defined annular shield/cutset or connected shape-component decomposition that could make the complete normalized conditional cross response small. Show, using actual Rep.eval=exp(-T)fest, conditional positive normalizers and shared-tag source law, either (i) a noncircular quantitative **relative** bound on the crossed shell weight (with full flag and read halo, N,p,j,R_phys), or (ii) precisely why no actual source probability estimate controls the weighted complement. No more coefficient interpolation, standalone Bayes identity, formal bucket toy, or finite-energy floor. If only postulated mixing remains, STOP this route.

**Priority 2 — C CONTINUE, one real gauge-covariance/connected-score producer.** Use fixed source Signals product Wilson modes and the C2 flow. First source-audit the tag-relabeling/equivariance required to turn a fixed-label score into a genuinely integrated gauge-orbit response; distinguish tag-summed theorem from labelwise conjecture. Then attempt ONE **actual-source off-diagonal estimate or exact source dependency** for both Cov_Pi(c_next,S_cycle) and Cum3_Pi(f_i,f_k,S_cycle), weighted by link speed and uniform along the entire noncentral path at separated expanded supports. The only acceptable positive gate is an independently supplied source estimate, not a restatement of desired mixing. If none, STOP score-to-mixing as a proof route (retain the exact identity as a diagnostic).

**Priority 3 — A CONTINUE CONDITIONALLY, last distinct Fourier-source test.** Pick ONE explicit closed coarse Wilson mode F whose nonlinear shared-tag back-pullback f is source-defined. Audit its actual *joint* Peter–Weyl/character coefficients on the complete shadow and test whether there is a concrete nonperturbative **normalized connected cancellation** producer for f and a distant g at selected beta_N. Falsifier: if only bare elementary fine-loop coefficients or new strong-coupling/absolute-sheet counts are available, **STOP/PAUSE A**, with no more character-entropy sweeps. Do not assume its Fourier overlap is bounded below. One source application/absence decision, not broad exploratory literature survey.

**D NEXT — independently attack A2's central unnormalized SU2 spin-sheet amplitude** (correct Schur factors, boundary insertions, surface overcount/positivity, relation of unnormalized N_fg to normalized cumulant, selected-beta quantifiers). D already reviewed C1/C2 and should not repeat C derivative checks. If A2's amplitude fails, correct the claimed obstruction without inferring physical clustering. If it survives, APPROVE ONLY the coefficient-only method exclusion; no human peer-review claim.

**Circuit breaker:** no lane disabled at S2. A's two scoped negative method tests are *different source-specific obstructions*, not two repeated tautological no-leverage cycles; A gets ONE explicitly terminal diagnostic. B now has a selected-law ratio and a new exact invalid-interpolation counterexample rather than another dimer. C has a new physically meaningful cycle path plus D review rather than one-link noise. But further identical identities or missing-premise audits with no specific falsifier should trigger PAUSE at S3. Four scheduled opportunities per lane remain unchanged. Do not create, reschedule, expand, merge or PR.

**PR advisory: NO.** No regulator-uniform selected physical exponential estimate, no new actual-source Lean proof ready for review, no completed continuum heat/spectral bridge. A narrow formalization can be considered separately only after independent source instantiation and positive novelty check; these artifacts alone do not justify an upstream PR.

## Review receipts / exact files

The cumulative detailed artifact/provenance registry is LEDGER.json in this same S2 directory; S1 and supplemental S1b retained by immutable commits above. S2 source files at historical pin were inspected directly; finite controls were inspected as committed scripts and receipts, **not re-executed** by S2. Worker task completion verified from independent run records plus branch COMPLETE pointer, not scheduled clock. S2 had NO independent Lean compiler receipt, Selected law sampler, new PR or external remote mutation. Next coordinator turn is cycle 3, and cycle 4 is final—no extension.
