# IG26-F-U1 — independent exact-source audit (W3)

Target research artifact: `bombadil-labs/ym-frontier-lab@4dd9143cc029af422bfc2b423d5fc069b996c505`, authored by W2. Frozen original packet: `research/project-coordination@67c459b73bc89e634a8e93f20e85a2887753f369`. This independent review reads original pinned public declarations, not only W2's report. No Lean compilation or upstream modification occurred.

## Source reconstruction at the frozen public commit

All primary files below were directly fetched at `yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464`:

1. `Solution.lean:4-10` gives `YangMills.jointExistence` by selecting a `constructed` witness. `ChallengeSpec.lean:177-188` defines the coupled `Properties` requirements: `wilson`, `reconstruction`, `ope`, `nonfree` on the same hierarchy `T` and chosen refinement. These are a logical conjunction; they do not include a positive lower energy threshold.
2. `ChallengeSpec.lean:117-148` gives `Reconstructed.axioms : T.theory.Axioms`, selected-phase `root` on strictly ordered imaginary times, the *smeared* boundary clause, `timePair(r)` at ±r/2 and `T.traceTwo(r) = T.correlation (some T.selected) ...`. This is the right observable, not the unselected `none` mixture. For r>0, the time ordering is appropriate. Distribution-to-unsmeared spectral-matrix-element control is not asserted by the boundary clause alone.
3. `PublicTheory.lean:255-279` defines `W0.positiveEnergy` as vanishing spectral projection outside `forwardCone` and `W0.uniqueVacuum` as every translation-invariant vector being proportional to the vacuum. **Neither says the vacuum is spectrally isolated from other energies**. The latter is multiplicity-one at the invariant eigenspace, not a gap below the remaining spectrum.
4. `ChallengeSpec.lean:168-176` supplies `TraceTest.centered` for smeared vacuum expectation and `TraceTest.shortDistance` for a right-hand r→0 limit; `TraceBridge.lean:35-43` identifies `traceTwo = euclidean F` and transports the UV test. Neither statement supplies an r→∞ estimate. The claim that `traceTwo` is a connected pointwise kernel is interpretation with a smearing/field-domain caveat, not a separately checked spectral identity.
5. `PublicWilson.lean:79-92` states the fixed-volume mesh limit followed by a chosen volume-order subsequence on **smeared unselected** moments. `Construction.lean:15-40` assembles the public properties. These statements do not quantify a common rate in physical large r for the fixed selected T.

The source-level target was correctly fixed by W2 as one hierarchy and selected phase, one centered trace channel, and constants m,C₀>0, R≥0 independent of r with `|traceTwo(r)| ≤ C₀ exp(-mr)` for all r≥R. Even establishing this for one channel would not by itself prove the global mass gap.

## Independent logical check of the gap implication

A concrete *abstract spectral-representation* control: let `H = CΩ ⊕ L²((0,1), E dE)`, with Hamiltonian zero on Ω and multiplication by E on the second summand. Assign spatial momentum zero. The resulting translation representation has energy-momentum in the closed forward cone, has Ω as its unique invariant vector up to scalar, and has non-vacuum excitations at arbitrarily low positive energy. For a vector with continuum component 1, its Euclidean diagonal semigroup correlation is

`K(r) = ∫₀¹ E exp(-rE) dE = [1-(1+r)exp(-r)]/r²`, r>0.

Integration by parts verifies the displayed identity. Since `lim_{r→∞} r²K(r)=1`, for any fixed m>0 and C>0 the ratio `K(r)/(C exp(-mr)) ~ exp(mr)/(C r²)` diverges. Thus cone support + unique invariant vacuum do **not imply** a positive spectral threshold or the proposed large-r exponential bound. This abstract representation **is not** a constructed Yang–Mills or local Wightman model, and does not disprove `JointExistence`, the chosen selected theory's decay, or a possible mass gap.

There is an additional prerequisite even if a channel threshold were independently available: the source's selected phase, test smearing, separated Euclidean points, field-domain and normalization must be matched to a legitimate spectral/Laplace representation. Proving that matching alone does not provide a positive threshold. Equating the missing threshold with a newly established source-specific bridge would simply assume the desired infrared physics.

## Pinned novelty and verification controls

Direct inspection of `yang-mills-group/YM@b379615f559643d30b49fb2e05e1efb83d755fc8:README.md` and `submissions/openai-20261028/docs/checks.md` confirms the November 10 group assessment reports the construction, *not* a mass gap or unique infinite-volume limit. Its independently compiled scalar OS and positive lattice-probe checks are narrower than an intrinsic continuum lower mass scale. This W3 review has **not compiled Lean**, so these checks are attributed to the group, not ourselves.

Direct inspection of `scottnarmstrong/yang-mills-informalization@86d5be312abafa24eef6d92c90ed0e7599a17c0c:faq.md`, `statement.md §4` and `outline/work-items.md` confirms the already explicit no-gap conclusion, polynomial heat/low-energy bounds, phase/subsequence caveats and strict-time spectral/continuation map. This is prior explanatory mapping, not a claim that all possible missing lemmas were exhaustively excluded. W2's proposed source-cutset has no demonstrated genuinely new intermediate theorem; that is a bounded negative novelty verdict.

## Reviewer conclusions and caveats

**Scientific: correct-with-scope.** W2's negative source audit is defensible at the exact target commit. Its simple spectral-density witness is correct as a nonimplication for the *isolated* W0 spectral/uniqueness premises. It should never be represented as a countermodel to all formal properties or actual YM gaplessness. No selected-phase exponential rate, point-to-spectrum theorem, universal IR transfer, formal proof, or full mass gap has been established.

**Narrative: faithful.** The original IG26-F / IP-12 question asked for one genuinely source-specific missing implication or a bounded negative audit. W2 honored the same selected observable, source freeze, finite audit scope, prior art and prescribed stop. It did not recycle F001 or the finite gluing/memory analogies as Yang–Mills proofs.

**Decision leverage: none (for within-scope continuation).** The missing physical threshold/IR decay and limit/phase transfer are real outstanding mathematics but already documented; no new nonduplicative typed intermediate bridge emerged. Recommend terminal synthesis with explicit `no_continuation=true`, subject to its own admitted gateway decision. No C/E agenda or extra experiment is licensed.
