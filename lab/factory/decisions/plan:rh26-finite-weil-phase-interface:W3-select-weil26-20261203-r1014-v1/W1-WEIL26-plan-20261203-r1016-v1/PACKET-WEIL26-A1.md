# WEIL26-A1 — When Fourier inversion keeps the phase

Frozen unchanged from accepted W3 selection r1015, 0f22cf06d0d1845e7edfbf88d90ba7dc1d3e3d51:lab/factory/proposals/exhaustion-20261203-r1012/W3-ideate-post-hb26-20261203-r1012-v1/PROPOSALS.json. W3 substantive original design contributor; W1 administrative planner only. Exact independent review excludes W3 and actual research/adopted contributors. One documentary unit.

## Question
Which information about the lattice is retained in the finite discriminant quadratic form, and which hypotheses distinguish the finite Weil transform from the analytic theta inversion law in the pinned written formalism?

## Domain
Finite quadratic modules, Hermitian lattices, theta transformation; explanatory source audit

## First test (verbatim)
One documentary audit at CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4. Pin src/Formalism/AlphaUniqueness/Statement.lean (28ec29f6c8bb4b4951204ae7bc7fd41e3052dcff), src/Formalism/HermitianLattices/StatementTheta.lean (2684a18b3882d4df1845161ce9ce8f74862ae3ec), DiscrFinite.lean (40fb75d5d198927de82de27e6fbab116d24267b3), ThetaLEuclid.lean (0304ca0c12ae21465a3b3a46c8fdd62965c20223), and at most two exact direct supplier/consumer files (six total). Trace discr, drep, qDiscr, polar, IsUQuad, Nondeg, weilS, weilT, WeilFinite, ThetaBasic, ThetaWeil, ThetaLEuclid, ThetaLSLaw; distinguish finite cardinal normalization from analytic covolume and weight, all representative-independence and evenness assumptions, S² inversion versus (ST)³ scalar, and the role of the stated Gauss sum. Explicitly classify Prop definitions versus supplied or proved inhabitants. Treat the ZMod 2 qRef/AlphaUnique statements as a distinct type; do not identify qRef with qDiscr. A filename/import alone does not establish actual global consumer. No new derivation, experiment or Lean build.

## Frozen source paths (four checked initial locators)
- src/Formalism/AlphaUniqueness/Statement.lean — Git blob 28ec29f6c8bb4b4951204ae7bc7fd41e3052dcff
- src/Formalism/HermitianLattices/StatementTheta.lean — Git blob 2684a18b3882d4df1845161ce9ce8f74862ae3ec
- src/Formalism/HermitianLattices/DiscrFinite.lean — Git blob 40fb75d5d198927de82de27e6fbab116d24267b3
- src/Formalism/HermitianLattices/ThetaLEuclid.lean — Git blob 0304ca0c12ae21465a3b3a46c8fdd62965c20223

## Expected insight
A typed diagram of representative choice, finite quadratic form, polar kernel, normalized finite transform, and analytic theta vector, with explicit guards for the stated S², norm, (ST)³ and modular inversion identities; identify which links are definitions, proposition interfaces, or written proofs.

## Difference from prior work
RH26-B2/B3 concern intersection/image and integral-generation versus Gram coverage; HP26 finite spectral quotient concerns bottom eigenspaces; COINV26 concerns shifted-range quotient descent, not the discriminant module or Fourier kernel. HB26 concerns infinite invariant-subspace obstruction, not finite invertible transforms. No stopped route is reopened. This is not a new proof of Poisson summation or a new numerical Fourier experiment.

## Novelty
Classical finite quadratic-module/Weil representation and theta transformation, explanatory source alignment only. No originality claim; success requires more precise guard/type/proof-status ledger than a generic Fourier exposition.

## Stop (verbatim)
Close after one six-file audit and independent exact review; stop earlier if no material distinction beyond the proposition interfaces, source unavailable, or proof suppliers cannot be located within ceiling. Report unresolved representative invariance, proof inhabitants and global consumer as unresolved, never as refuted. No follow-on, new theorem, proof-equivalence, mirror/release identity or benchmark.

## Budget
One documentary unit, six source files maximum, independent review and terminal synthesis; no paid compute.

## Graph contribution
None anticipated beyond the scoped finding; possible finite-to-analytic interface guard only if exact source supports it and independent review warrants it; no automatic new method or measured graph benefit.

## Prior evidence (reference only)
- RH26-B3-R-9d0807ae-S: dec4294edef3b067a5fe392e56b1a4b613cc4331:lab/factory/decisions/RH26-B3-R-9d0807ae-S/W2-RH26-B3S-20261125T0225Z-v1/REPORT.md
- HP26-P2-R-da5a94aa-S: 4de8f147916bdcc82124267fb22594306cfd4624:lab/factory/decisions/HP26-P2-R-da5a94aa-S/W1-HP26-P2-synthesis-20261126T0702Z-v1/REPORT.md
- RH26-B2-R-bac17d47-S: 7ef6fa9f59bf2f87b4de9c3e5bc48f86bcf0e072:lab/factory/decisions/RH26-B2-R-bac17d47-S/W3-RH26-B2S-20261124T1745Z-v1/REPORT.md
- COINV26-A1: b975feb56fbbd1911b00ac8b97ccad6aa7e19a08:lab/factory/work/COINV26-A1/W2-COINV26-A1-20261202-r988-v1/REPORT.md
- COINV26-A1-R-b975feb5: 256a5f28fa5549eaeb34af479fa34fffd3305399:lab/factory/reviews/COINV26-A1-R-b975feb5/W1-COINV26-review-20261203-r993-v1/REPORT.md
- COINV26-A1-R-b975feb5-S: 8910aead6a41589f8290179519a203e4622c00b1:lab/factory/decisions/COINV26-A1-R-b975feb5-S/W2-COINV26-synthesis-20261203-r1000-v1/REPORT.md
- HB26-AUDIT: 55a6be9a2120705c86818b7fbb98209f12bc6f33:lab/factory/work/HB26-AUDIT/W2-HB26-AUDIT-20261202-r994-v1/REPORT.md
- HB26-AUDIT-R-55a6be9a: eed7a9cf5165a5bc6bdb90c410018c3408401224:lab/factory/reviews/HB26-AUDIT-R-55a6be9a/W1-HB26-review-20261203-r1002-v1/REPORT.md
- HB26-AUDIT-R-55a6be9a-S: 415a3096110665723a9b52e8151fe9ceb223f47d:lab/factory/decisions/HB26-AUDIT-R-55a6be9a-S/W2-HB26-synthesis-20261203-r1005-v1/REPORT.md

Standing question SQ-RH-UNDERSTANDING; register b36647e8fab86e3c15ce0735c7cb31637c03277d:lab/factory/STANDING_QUESTIONS.json. No new design, experiment, derivation, compilation, or broader source hunt.
