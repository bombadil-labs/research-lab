# ET26 — Received source claims and conversation-derived illustrations

## Pinned evidence

- Repository: `openai/math`; `main` resolved on 2026-12-01 to `3344da59991ed94f9ba711217b29c1d760badfa6`.
- Edition: *Euclidean geometry in the asymptotic spectrum of tensors*, November 24, 2026.
- `SOURCE_PINS.json` records exact raw-byte SHA256 digests, byte counts, commit-pinned URLs, for nine selected sources. Original source bytes remain retrievable at immutable URLs; they are not copied into this lab packet.
- This is attributed, initially unassessed intake material. It contains no admitted lab experiment or scientific approval. Contributor attribution and the bounded validation plan are in the parent program packet.

## Mathematical claims in the paper

Theorem 1.1 claims a compatible spectral-price system over every tensor coefficient field, with indices placed in any real Hilbert space. On a finite site set S, one spectral point F_S simultaneously prices every tensor via H(T;x) = W(S) log2 F_S(T). A binary wire costs its endpoint distance; a common q-valued label costs W(S) log2 q. W is normalized mean width, giving a segment its length and a triangle half its perimeter.

The compositional laws matter: F is monotone under site-local linear restrictions, multiplicative under tensor products, and additive under direct sums. H is therefore additive under tensor products, but its direct-sum rule is logarithmic. Averaged cut-rank summaries can fit individual wires yet fail direct-sum additivity: geometric means of (2,1) and (1,2) are each sqrt(2), whereas their direct sum gives (3,3), hence 3 rather than 2 sqrt(2). This is the paper's example, not a new lab result. [Introduction](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex)

The strongest mechanism read is coupled interpolation: any joint endpoint law with prescribed one-index marginals bounds the price at intermediate placements. Exterior-algebra creation/contraction identities, tuned dimension ratios, tensor powers, and catalyst cancellation drive the proof. Separate indexwise convexity would be weaker. Shifted crossing identities then constrain the geometry to CAT(0); the existence of arbitrarily large Euclidean flats is a separate compression-and-diagonal theorem. [Price calculus and interpolation](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex) · [Paper](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)

## Formalization scope: retain all three distinctions

1. The paper README links a conditional mean-width theorem on a finite-dimensional convex Euclidean chart with jointly convex diagonal prices. The inspected declaration is `OAI.LinearAlgebra.SpectralBooks.SpectralPlacementPrices.flatDiagonalLaw_chart`; its hypotheses include genuine spectral prices, a CAT(0) ambient metric space, joint convexity, and an isometric convex chart. [Statement](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/LinearAlgebra/SpectralBooks/SpectralFlatLaw.lean)
2. Family 379's catalogue separately states that Lean constructs prices over every field in Euclidean space of any finite dimension. The separate `joint_convexity` file also displays a proof of the arbitrary-coupling law for genuine spectral prices. Intermediate conditional statements do not by themselves establish missing upstream proofs. [Catalogue](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/379.md) · [Joint convexity](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/LinearAlgebra/SpectralBooks/JointConvexity.lean)
3. The catalogue explicitly leaves the infinite-dimensional Hilbert-space extension unformalized. We did not rebuild Lean or perform an end-to-end proof audit. The Hilbert argument is a manuscript claim in this intake. [Hilbert source](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/hilbert.tex)

## Conversation-local CNOT illustration

This example is ours, not the paper's. Let A, B, C form an equilateral triangle of side 1. The tensor T = sum_b e_b(A) tensor e_b(B) tensor e_0(C) has price 1. The joint reversible permutation on B and C, (b,c) -> (b,c XOR b), turns it into U = sum_b e_b(A) tensor e_b(B) tensor e_b(C), with price 3/2.

The joint operation cannot be a product of site-local maps. C|AB flattening rank already increases from 1 to 2, so the elementary baseline sees the obstruction. Geometry adds a valuation: any additional resource R enabling the conversion through the admissible local restrictions must have price at least 1/2. That bound is not asserted tight and does not count literal physical bits. This is a mathematical illustration, not a verified lab experiment.

## Proposed CA application: hypothesis only

A local research question is whether representation-sensitive tensor prices refine the lab's observer or D/G equivalence. The bridge must specify the encoding, sites, admissible maps, products, and sums before importing Euclidean conclusions. Compare each candidate witness with cut-rank and locality baselines. The paper does not itself establish a CA theorem, and this intake does not register execution or promote a method.

## Interpretation and audit boundary

A spectral price is an algebraic monotone; runtime, energy, information, and physical copying costs require additional reductions. Coefficient fields are distinct from the real placement geometry. CAT(0) does not say every spectral space is Hilbert. Spectral-price approximation bounds the price of a difference tensor, not a numerical norm or probability of error. Existence supplies no general efficient evaluator for arbitrary tensor prices.

Substantial sections and selected Lean statements were read; no concrete mathematical error was identified in the inspected portions. The difficult remaining audit seams include compatibility through limits, coupled interpolation, uniform compression/trace constants, controller dependency order, and exposed-input preservation. The repository describes varying verification stages and defers precedence questions; no firstness, prestige, reception, or consensus claim is imported here. [Repository README](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/README.md)

## Native observer bridge and proposed check

The parent ET26 packet freezes the native Boolean definitions, the involution C(d,z)=(d,z XOR E(d)), and the fixed-reference relation tensor. The global information equivalence belongs to the AR26 baseline. The fixed-reference local-function criterion and its proof sketch are supplied by this intake for independent checking; neither is claimed as a theorem of the OpenAI paper. Whole-observer closure existence is preserved under the global relabeling. Proposed local conversion distinctions do not establish different closure outcomes, better compression, lower total implementation cost, or a new spectral invariant.
