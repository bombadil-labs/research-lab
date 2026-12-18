# Contributor validation, December 11, 2026

This records external preparation, not an admitted lab task or independent
lab assessment. Source and theorem scope are in README.md.

## Build actually executed

From this contribution directory, the official portable Windows Lean
4.36.0 distribution's `bin/lake.exe build` exited 0 and reported
`Build completed successfully (12 jobs).` All five modules were compiled
from source in a newly created Lake build directory. No external packages
were downloaded by Lake; the generated manifest has an empty package list.

The compiler identifies itself as Lean 4.36.0, x86_64-w64-windows-gnu,
commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release. Before use, the
downloaded official archive matched its release-metadata SHA256:
5af5f955df6cfe37082d71c56c7d47fe620faa9f59e14b917b43976c08dc676b.

The build completed during the December 11, 12:21 UTC research cycle,
before the 12:29:43 UTC status read. There is no invented lab run identifier.

| Compiled source | SHA256 |
| --- | --- |
| Modulo.lean | 6d1eb7ca5342a98c52de8c90fc2b9b1bf5ac58f33a7866eec30baf90c1c40cf6 |
| Main.lean | c8c30528812dc4eac51f4f7a6a56cda2bd7a855233ccb205c11d1451cb1ff959 |
| Consumer.lean | d22653e16bcc993c9d3ebd2b481d751ea01c323ef3845cc08bae508e2c5cd60d |
| Parity.lean | d36a7d51578baa7c76c2773a83fd95aabe53300fc6bac745d38985e7db87528a |
| Examples.lean | 77bc0aed969998c834a605ce567f40067a426587b7ac8e3a38461c7189f7c54c |

## Reported axioms

- Trace agreement, modular-index laws, appended availability, report-range
  identities, and impossibility of parity-only halving: `propext`,
  `Quot.sound`.
- Validity, reachable retained availability, and ordered/unique report
  corollaries additionally use `Classical.choice` through library/proof
  dependencies.
- Addition and multiplication parity respectfulness: `propext`.
- The explicit 0/2 halving counterexample: no axioms.

These are the standard Lean axioms reported by the checked files, not
additional task assumptions. Source inspection found no placeholder proof,
custom axiom, native-decide proof, or external solver. The three finite
schedule examples use kernel-checked `decide`, separately from the general
inductive theorems. No separate independent-kernel replay was performed.

## Preparation review

Root read the recovered RFC and assembled the complete source package.
`codec_design_review`, qualified by the session in README, checked the
actual Main and Consumer files against the declared specification and
separately recompiled those exact files successfully. It also authored the
modular-index lemmas, so this is disclosed contributor QA, not independent
lab review. Root read the actual consumer/parity proofs and ran the full
Lake build after assembling the package.

The review specifically checked positive capacity, overwrite-before-count
increment, preserved old retained indices, exact logical/physical index
mapping, unreachable missing-value fallback, all read and poll outcomes,
all finite schedules, and exclusion of append acknowledgments from the
consumer report list. It found no blocking mismatch. README explicitly
limits the capacity lemma to its formal range-list statement and does not
claim a separate cursor-versus-count theorem.

This does not validate the broader architectural hypothesis, production
code, wrapping counters, concurrent execution, wall-clock latency, musical
behavior, or any open mathematical conjecture. It establishes the stated
replacement and consumer safety properties for this sequential model.
