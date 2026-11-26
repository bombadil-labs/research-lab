# CURATOR — existing-evidence audit

Admitted task `maint:CURATOR-open-e763a70b-5e44-8333-bbbf-c5469f9a4468`, audit epoch `d32df0b56ab0ac99dbab1751f549567639c62aadf633970b8edc94976f955880`. Both items inspected. No experiments, new derivations, method execution, or measured cost. The original W2 definitions and W2 research / W3 exact independent reviews are source-pinned. The archived original tasks RH26-A3/B3 and reviews were checked at 4864a9e604d3170db76d74f134a22430462b0a8c; no CURATOR contributions or adopted checkpoints appear. Historical evidence is not an assessment of the extraction until this audit is admitted.

## Retained lattice index — supported within scope

The pinned lattice_signature implementation matches the bounded exact integer-input contract: it enforces a nonempty rectangular matrix of at most 6x6 and integer entries, enumerates exact minors with Fraction elimination and gcd, stops at the first vanishing determinantal divisor, and returns rank, divisors, Smith invariant factors and the index in rational-span saturation (zero rank convention one). The prior engineering evaluation records rectangular and zero-rank cases and the equal-column-Gram witness (25, indices 5 and 1). RH26-B3 and its independent W3 review explicitly separate geometric coverage from integral generation and the deficient-rank saturation index from ambient index. The route's empty edge-level requires is not a missing guard: combined_requirements in method_routes.py merges all six declared method preconditions, including integer_matrix_retained, ambient_lattice_fixed and gram_computed. It preserves those carried facts, not reconstructing B from Gram-only data. This supports the declared bounded algorithm and contract, not an execution receipt, general efficient SNF solver, Smith basis, actual height estimate or mathematical novelty. No new execution.

## Lift-class quotient — needs revision

The exact original definition is too broad for the evidence. RH26-A3 and its independent W3 review establish a pointwise first-coefficient quotient at modulus four for an even commutator, with a linear finite-difference D and a specified additive coefficient-even local perturbation group 2H; the image is a linear subspace over F2. Merely fixing an arbitrary bounded class of perturbations invisible under base reduction does not establish these conditions, nor the quotient construction or equivalence of vanishing with an allowed perturbation for a class not closed under addition. The original has only lift_class_declared as a guard and does not identify the even-defect restriction, first coefficient, pointwise scope, or coefficient-even versus merely even-valued perturbations. The reviewed alternating rule 110 obstruction is erased by subtracting c(c-1), preserving the exact binary values while leaving the allowed coefficient-even family. The review separately verifies unit conjugacy; this is not arbitrary extension invariance. Retain the original with needs-revision; a prospective narrower definition should state the specific affine class, linear defect action, even g, mod-4/first-coefficient and pointwise scope, plus the negative control. No new derivation or experiment.

The boundary is substantive: a quotient obstruction is meaningful only relative to a declared algebra of allowed changes. A future prospect pass can qualify the definition from existing reviewed evidence, without reopening RH26-A3. An assessment of the present broad definition is not approval of a replacement. No new scientific request is needed to record the documented distinction.

## Evidence pins

- 361b6f30792e8f66b23ece574c2aaabc67813da5:lab/factory/engine/method_tools.py
- 361b6f30792e8f66b23ece574c2aaabc67813da5:lab/factory/knowledge/methods/EVAL_RESULTS.json
- 9d0807ae5acc201d2a2069a97f7494dbd688c0b5:lab/factory/work/RH26-B3/W2-RH26-B3-20261124T2225Z-v1/REPORT.md
- c9a0cf4e3a96cb9a972f5a8455ebeeb6db3f4f7d:lab/factory/reviews/RH26-B3-R-9d0807ae/W3-RH26-B3R-20261124T2345Z-v1/REVIEW.md
- 280e49a9a22d1d9bc0ff12744cdc770dab66cda1:lab/factory/engine/method_routes.py
- aa06d2d65c0957958e3419a1d5621706ba72b18c:lab/factory/work/RH26-A3/W2-RH26-A3-20261124T1825Z-v1/REPORT.md
- c5e9ead4fd367a80e8d560bbb3309a0e8e4136fc:lab/factory/reviews/RH26-A3-R-aa06d2d6/W3-RH26-A3R-20261124T1945Z-v1/REVIEW.md

Both dispositions complete the admitted inventory. No no-op or quiescence claim. No graph/index pointer edits.
