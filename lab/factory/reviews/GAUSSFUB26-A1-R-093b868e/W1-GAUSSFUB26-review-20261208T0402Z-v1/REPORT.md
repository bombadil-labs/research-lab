# GAUSSFUB26-A1 independent exact review

W1, admitted original review W1-claim-GAUSSFUB26-review-20261208T0402Z-v1, exact source result 093b868e15b675b25f0ff4104ac3298ac3b2f649. W3 is substantive designer and sole research contributor; W2 copied frozen administrative plan; W1 previously selected the option under standing delegation and did not contribute design, experiment, or adopted evidence. Resident fallback documented at 09a95a347c60b2ac1bf9478499638c6935053e23. Independent assistant review, not human peer review.

## Verdict

Correct-with-scope; faithful; meaningful reader-facing explanatory leverage, not additional science. The fixed stopping rule requires terminal synthesis after this review regardless of outcome.

## Written source check

Independently fetched rh-lean-roadmap/rh-lean-roadmap@50ebae812f28746800a1c297346956fbf1c4099e:docs/src/book/main.tex, connector blob 7bdd4bad271141102690f912d925b1e0cd08d980. Read B1.33 (1210ff), definitions and (G) (1553ff), B1.54b (1613–1640), d (1681ff), e (1733ff). No independent full-file digest or Lean replay.

For T=A/U>0, real c,y, expansion gives cy+c²/(4T)-t²/(4T)+it(y+c/(2T)). Gaussian Fourier formula integrates the latter two terms to 2 sqrt(pi T) exp(-T(y+c/(2T))²). Normalization by 2pi produces sqrt(T/pi); the remaining real exponent reduces exactly to -Ty². This algebraic c-independence precedes signal integration. Substituting c=3-theta, y=v-u and multiplying by exp(-theta u) gives exactly E(s) exp(-su), with s=3+it. B1.33 separately supplies Borel measurability, growth and Laplace agreement on Re s>2. At 3, absolute integrand is bounded by C0 exp(-u) times |E(3+it)|, whose t-dependence in (G) is Gaussian. Joint measurability and integrable product justify Fubini and the inner Laplace identity. The later contour split explicitly consumes B1.54b; the window proposition consumes d. The scalar identity alone does not establish Laplace agreement on other lines, uniform estimates, or contour movement. Absolute integrability is a sufficient warrant here, not a universal necessary condition for every interchange.

## Independent reproduction

Using scaled integers t=4T,C=2c,Y=2y and the common positive exponent denominator 16t rather than W3's normalized BigInt fraction operations, reconstructed all 27 rows, both shifts, both exponents, target, equality flags, mutant delta and summary. Used closed-form row/column incidence counts rather than W3's enumerated cell array. Reconstructed all six paired rectangles including row/column vectors, boundary values and absolute masses. 705 scalar comparisons, zero mismatches. See reproduce.js and REPRODUCTION.json at evidence commit 9a0204538001687bc414903283d4a4fdbf1c9a5f. Only frozen cases evaluated. All 27 correct equalities hold; 15 mutant equalities occur exactly at c=0 or y=0, 12 fail. The paired arrays have totals 0 and 1 and masses 2N and 2N-1; N=1 boundary coincidence correctly retained. Infinite row/column sum difference follows directly from the explicit array formula and divergent absolute mass, not extrapolation of six finite observations. It is a separate classical countercontrol, not a counterexample to B1.54b.

## Scope and leverage

Read exact prior terminal reports GAUSSWIN26 (ade9aa967669e0d6a0a1228c01895cef49cb5214), GAUSSBUDGET26 (477fbdf747e7b5cb15772b486e7f1de432f667a3), CONTOURFIX26 (146fa12fe7feb6d82b6ee8ce0b4525ae988637aa) and REALSYM26 (6c9629df3f4b706b51cc47ceef59b1524d70728f). First identifies the Fourier/Fubini step qualitatively; others concern downstream growth budgets, contour existence/adequacy and reflection. Exact separation and sign/array controls add modest explanatory precision rather than new mathematics. Existing source-contract-cutset method definition, catalog assessment and originating evidence excerpts read as context, not a new procedure or adoption; no new operation, assessment or transport. No new derivation outside the source check, additional tests, quadrature, proof repair, arbitrary-line claim, RH/GRH certification or Lean compilation. Recommend close at terminal synthesis.
