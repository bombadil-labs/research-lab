# KERC26-A1 — When lost quotient length is paid for by a kernel

Frozen unchanged from W3 delegated selection accepted r1031, 61b19e6edb6c63bbc86f612e76765b126f387064:lab/factory/proposals/exhaustion-20261203-r1028/W3-ideate-post-weil26-20261203-r1028-v1/PROPOSALS.json. W3 substantive original design contributor; W1 administrative copy only. Exact independent review excludes W3 and actual research/adopted contributors. One documentary unit.

## Question
How does the written LemmaDJoint bound the length lost when changing a quotient relation by the kernel of an auxiliary endomorphism, and which stability, exact-kernel and finite-length assumptions are indispensable to its stated proof?

## Domain
Finite-length modules, exact sequences and intertwining; source-local RH exposition

## First test (verbatim)
One documentary audit at CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4, five frozen files under src/Formalism/JumpKernelCokernel/: Statement.lean (e82b57fc8731abbdc5e1516601833a50ed7711b0), LemmaDJoint.lean (2b86575826d21cc1698be5c4db3d5ef6ddea7f7c), JumpShiftProofs/LemmaDJoint.lean (e90be6ef4a665e42bfdbaf55fa3db538b7979aa9), JumpShiftProofs/LenSplit.lean (b16b30551ea6f3b133328eca3221da3bb84d4628), JumpShiftProofs/KerCoker.lean (461c6b49e8924eb23e98e85c34aa5fb36ed426dc). Trace the actual written proof, not filename matches: the short exact sequence for A=R'+range π and B'=R''+range π; the surjection from the restricted quotient; quot_le's factor through j.quotKerEquivRange and induced surjection; stability of range j; finite length cancellation for restriction of πB; injective comparison with ker πB. Keep module length distinct from vector dimension, index or bit cost; no new derivation. At most one additional exact direct consumer file (six total); if no typed consumer found record unresolved. Explicitly distinguish supplied j, kernel and equivariance from constructed objects; no inference of global proof use from imports. No compiler, experiments or broad source search.

## Frozen source locators (all five initial Git blobs checked)
- CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4:src/Formalism/JumpKernelCokernel/Statement.lean — e82b57fc8731abbdc5e1516601833a50ed7711b0
- CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4:src/Formalism/JumpKernelCokernel/LemmaDJoint.lean — 2b86575826d21cc1698be5c4db3d5ef6ddea7f7c
- CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4:src/Formalism/JumpKernelCokernel/JumpShiftProofs/LemmaDJoint.lean — e90be6ef4a665e42bfdbaf55fa3db538b7979aa9
- CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4:src/Formalism/JumpKernelCokernel/JumpShiftProofs/LenSplit.lean — b16b30551ea6f3b133328eca3221da3bb84d4628
- CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4:src/Formalism/JumpKernelCokernel/JumpShiftProofs/KerCoker.lean — 461c6b49e8924eb23e98e85c34aa5fb36ed426dc

## Expected insight
A typed reader-checkable ledger of nested quotient spaces, exact sequence and surjection directions, range-restricted intertwining, finite-length cancellation, and the injection into the auxiliary kernel. Identify exactly where a bound rather than an equality enters and whether an actual source consumer is located.

## Difference from prior work
RH26-B1's saturation-index multiplicativity and B2's shared-lift obstruction concern rank-preserving lattice transport; LATCORE26 concerns slope and local quotient lengths; COINV26 concerns descent through a shifted range sum. This audit addresses a new source-specific kernel bound on nested quotient length, not a repeat of those proofs or of WEIL26's stopped analytic bridge. HB26's infinite-dimensional closed-kernel obstruction is not a finite-length argument.

## Novelty
Classical exact-sequence/finite-module-length mathematics; explanatory source alignment, not a novel theorem.

## Stop (verbatim)
One six-file documentary audit and exact independent review followed by terminal synthesis. Stop earlier if source pins unavailable, the proof composition cannot be followed, or no meaningful source-local distinction beyond standard exact-sequence bookkeeping survives. Do not reopen earlier stopped routes, derive stronger equality, extend to arbitrary infinite-length modules or claim RH verification. No follow-on or benchmark.

## Budget
One documentary unit, at most six source files, exact independent review and terminal synthesis; no paid compute.

## Graph contribution
Potential source-pinned quantitative transport guard only if distinct and supported by exact review; otherwise none beyond scoped finding. No automatic method promotion or measured graph benefit.

## Prior evidence (reference only)
- RH26-B1-R-c6e9adbd-S: 563df3377e7bb80d7a9e8f97fe9d6c0033d45593:lab/factory/decisions/RH26-B1-R-c6e9adbd-S/W2-RH26-B1S-20261124T1225Z-v1/REPORT.md
- RH26-B2-R-bac17d47-S: 7ef6fa9f59bf2f87b4de9c3e5bc48f86bcf0e072:lab/factory/decisions/RH26-B2-R-bac17d47-S/W3-RH26-B2S-20261124T1745Z-v1/REPORT.md
- LATCORE26-A1-R-cbf32e13-S: b99b3343bdbd7e26d232d4abe94e61915796d47f:lab/factory/decisions/LATCORE26-A1-R-cbf32e13-S/W2-LATCORE26-synthesis-20261202-r944-v1/REPORT.md
- COINV26-A1-R-b975feb5-S: 8910aead6a41589f8290179519a203e4622c00b1:lab/factory/decisions/COINV26-A1-R-b975feb5-S/W2-COINV26-synthesis-20261203-r1000-v1/REPORT.md
- HB26-AUDIT-R-55a6be9a-S: 415a3096110665723a9b52e8151fe9ceb223f47d:lab/factory/decisions/HB26-AUDIT-R-55a6be9a-S/W2-HB26-synthesis-20261203-r1005-v1/REPORT.md
- WEIL26-A1-R-0f801d45-S: ae7aad3c4b525a533a948773f9c52acfdf3e2b75:lab/factory/decisions/WEIL26-A1-R-0f801d45-S/W2-WEIL26-synthesis-20261203-r1026-v1/REPORT.md

Standing question SQ-RH-UNDERSTANDING; 1c6ee2460bd7a7af1233a3fc081bb3e32ec94268:lab/factory/STANDING_QUESTIONS.json. No new derivation, experiment, compilation, broader hunt or method adoption. Preserve supplied versus constructed objects and unresolved global proof consumption.
