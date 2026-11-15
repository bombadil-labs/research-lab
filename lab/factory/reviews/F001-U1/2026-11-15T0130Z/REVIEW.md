# F001-U1 — independent dual review

**Executed:** 2026-11-15 around 01:23 UTC (Nov 14 evening Eastern). **Assignment:** F001-U1, \`ym-replica-exchange\`. **Target immutable worker commit:** \`6dc8f358a967c38c72f9152e07b3a0ae94a35d09\`. **Reviewer:** a distinct assistant execution, NOT human peer review and not guaranteed model diversity.

**Scientific verdict: NARROW / accept obstruction at the bare Wilson endpoint, with an important logical qualification.**
**Narrative-fidelity verdict: FAITHFUL, with a substantive translation loss.**
**Novelty: OVERLAP for the general replica/switching architecture; particular source diagnostic not certified novel. NO PR.**

## What was reviewed

Reopened the authorized question and \`INTUITION_PUMPS.md\`, the frozen F001 packet at \`b2a57d5064f1130ffc9c134f67af20cb0979a695\`, original question seed in main \`INBOX.json\`, and **all five** worker files under \`research/factory-work\` at immutable commit \`6dc8f358a967c38c72f9152e07b3a0ae94a35d09\`: \`REPORT.md\`, \`RESULT.json\`, \`SOURCE_MANIFEST.json\`, \`check_replica_swap.py\`, and \`checks.json\`.

Reopened primary upstream source at \`yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464\`, including \`YM/Wilson/Law.lean\`, \`YM/Gauge/MatrixGroup.lean\`, \`YM/RG/History.lean\`, \`YM/RG/Activities.lean\`, \`YM/RG/Block.lean\`, \`YM/RG/Masks.lean\`, \`YM/RG/PathActions.lean\`, and \`YM/Next/WARD_BIN/Gas.lean\`. Source blob SHA values matched the worker's manifest in these files. Wilson \`energy\` is the sum of price over **positive faces**, \`prior\` is product probability Haar, \`bare\` is \`exp(-β energy)\`, \`law\` is its positive normalized density. Fundamental SU(2) center values ±I give price 0 and 2. \`energy_cont\` and gauge invariance are explicit in source.

## One decisive independent computation

I did **not** import or execute the worker's script. I independently represented an SU(2) center-valued edge configuration as a 1024-bit \(\mathbb Z_2\) 1-cochain. Each positive plaquette is a four-edge incidence bitmask; energy is twice the number of odd-parity plaquettes. Partial exchange is bitmask substitution. The independent implementation is archived as \`independent_bitset.py\`, and the actual executed output is \`independent_checks.json\`. Command: \`python3 replica_parity_independent.py\` in the local verification workspace; the checked source was archived under the more descriptive name \`independent_bitset.py\`. Exact finite integer assertions pass. Script local SHA-256: \`94e2038573f37338e92b8593211353ac7f500c7336d5f23dba675a5afdad185a\`; executed JSON local SHA-256: \`aee2624a63b51e8feb3008d6cd041123c202ef137d23165d7f08e4335bfb4121\`.

Results independently match the worker:
- Four-dimensional side-4 torus: **1,024 positive links and 1,536 positive faces**; the local plaquette uses four links, and **20 other positive faces** cross that edge set.
- Two disjoint fundamental-trace plaquette probes give the contrast product **4 before**, **−4 after the partial swap**, and **4 after swapping both entire copies**.
- For the explicit center-valued Wilson pair, pair energies **32 → 36**, so \(\delta E=+4\), \(\mathrm{weight}(T_B(U,V))/\mathrm{weight}(U,V)=e^{-4\beta}\). Exactly the face \(((0,0,0,0),0,2)\) has a changed pair-energy sum.
- Independent pure-gauge representatives give pair energy **0 before → 40 after** the coordinate partial swap. Eight center-valued star edges were checked. This independently confirms the raw map does **not** descend equivariantly to the product of independently gauged replica orbit spaces.
- **101 additional deterministic pseudorandom center-valued pairs** satisfy the crossing-face support formula; this is supplementary finite control, not a probabilistic test of the full SU(2) law.

The worker's negative result does not rest solely on an isolated Haar-null point when the claim being refuted is pair-law preservation. Wilson \`energy_cont\` makes \(\delta E_B\) continuous, so the nonzero-defect witness has an open neighborhood of configurations with nonzero defect. On a finite compact SU(2) link product, probability Haar assigns positive mass to nonempty open neighborhoods, and the Wilson density is strictly positive. Thus for **every fixed real \(\beta\ne0\)**, the raw map is not an exact measure-preserving transformation of the full two-copy Wilson law even *almost everywhere*. This is a source-aligned written inference from established facts, not an executed continuum SU(2) integral or a Lean compilation.

## Exact identity: correct, but distinguish what fails

For bounded real gauge-invariant F read exclusively on the exchanged link set B, and G read exclusively off B, define \(Q(U,V)=[F(U)-F(V)][G(U)-G(V)]\). Under the coordinate partial swap \(T_B\), \(Q\circ T_B=-Q\); under global replica exchange, \(Q\) is unchanged.

The map \(T_B\) is involutive and preserves **product Haar**, though not the weighted law. With \(r_B=e^{-\beta\delta E_B}\), change of variables gives
\[
\operatorname{Cov}_{\mu_\beta}(F,G)=\tfrac14\mathbb E_{\mu_\beta\otimes\mu_\beta}[Q(1-r_B)].
\]
This is correct standard algebra. The pair-action defect consists only of crossed positive faces at the **bare Wilson endpoint**. An estimate on its support is *not* an estimate on its normalized expectation, and the proof says nothing about a uniform physical separation exponent.

**Qualification of the worker's gauge language:** Lack of independent gauge equivariance is an obstruction to treating *this map* as a well-defined operation directly on two independent gauge-orbit classes. It is **not necessary for the validity of the change-of-variables identity itself**. A noncovariant auxiliary coordinate map can still be used inside a gauge-invariant integral. In fact, because \(Q\) and the two-copy Wilson measure are invariant under independent gauge transformations, the factor \(r_B\) in the integral can be replaced by its average over those two gauge groups without changing the answer. That gauge-averaged defect is invariant but may be highly nonlocal and has no known smallness bound. This does not rescue a free switch. Retire only the proposition that raw coordinate swapping is **weight-preserving or intrinsically gauge-quotient compatible**, not all possible weighted or averaged two-copy couplings.

At \(\beta=0\), \(r_B=1\) and the bare law is product Haar, so there is no contradiction: disjoint local observables are independent under that law. The source-selected terminal target instead has nontrivial β, and the weighted comparison is the relevant concern.

## Generated law and physical limits

\`YM/RG/History.lean\` defines \(\operatorname{Rep.eval}=\exp(\operatorname{exponent})\cdot\operatorname{gas}\) with exponent containing path channels and regular additive activities. \`Activities.gas\` is a **signed exact-cover sum**, not a probability of independent polymers. \`WARD_BIN/Gas.value\` is an exact shape compression, not positivity of each activity. \`Masks.inspected\` and \`PathActions.kept\` require more extensive reads than a four-link Wilson shell, and \`Block.likelihood\` carries shared site/bond tags. The worker correctly calls the product-of-gas ratio formal under a supplied positive selected density and does **not** extend its 20-face shell or gauge diagnosis to the entire generated law.

No construction of \`H.Selected\`, quantitative normalized full-selected exchange, cutoff/volume/stage/phase-uniform connected rate, interacting terminal covariance, scale increments, OS/time reconstruction, spectral gap, new Lean compilation or Yang–Mills mass gap follows.

## Novelty audit

The broad two-copy disagreement/switching motif is established prior art. I independently reopened:
- [Forsström and Viklund, arXiv:2502.19942](https://arxiv.org/abs/2502.19942), submitted Feb. 27, 2025; later article text displayed as *Current expansion and couplings for Ising lattice gauge theory*, including a source-current switching lemma for **Ising/\(\mathbb Z_2\)** lattice gauge theory. It is not a continuous SU(2) theorem.
- [Hansen, Jiang and Klausen, arXiv:2506.10765](https://arxiv.org/abs/2506.10765), submitted June 12, 2025, especially §4.1, gives a Loop–Cluster construction for **Potts lattice gauge** systems. It is not a switching theorem for this actual SU(2) selected law.
- [van den Berg and Maes, disagreement percolation](https://ir.cwi.nl/pub/1472), prior coupling/disagreement architecture.

The worker's source-local 20-face computation is a valid diagnostic, but neither originality nor usefulness as a new physical estimate has been certified. The literature spot-check is not exhaustive; no PR is justified.

## Narrative review: faithful, with a load-bearing tension

Origin: **“Follow the disagreement, not both entire worlds.”** The worker genuinely followed the *difference* as the protagonist, checked how the exchange affects two physical probes, and preserved the consequences of the failed translation. It did not attribute the mathematical proposal to Myk, pretend the image guaranteed a switching theorem, or rebrand the existing failed one-link Dobrushin route.

But the raw exchange also introduces a contrast **between coordinate representatives that can be independently gauge-equivalent**. The pure-gauge 0→40 check shows that such a contrast is not itself the physical relational distinction in the original story. This is exactly the point at which a mathematical translation can silently change its subject. The worker noticed and explicitly called it a lost relation, so **FAITHFUL** is appropriate, with the tension left visible rather than smoothed over.

**Decision for the curator:** Mark U1 **NARROW**, retire *free raw-coordinate partial exchange* specifically. Do not expend U2 on another equivalent swap, generic gauge-covariance theorem, or a postulated small boundary defect. A different next packet would need to specify an independently gauge-compatible *observable coupling* or an exact controlled defect with a new source mechanism before any physical-decay inference. If none exists, pause the question without discarding IP-09. Existing P1 and P2 retired routes remain retired.

**Evidence levels:** existing pinned Lean declarations read (not replayed); source-aligned written algebra; independently executed exact finite SU(2)-center diagnostic; limited primary-literature overlap audit. **NOT** continuous Haar quadrature, noncenter SU(2) sampling, new source Lean, external human review, selected-law mixing, or proof of a mass gap.
