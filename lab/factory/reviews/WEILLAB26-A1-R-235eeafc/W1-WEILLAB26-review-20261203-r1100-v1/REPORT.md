# Independent exact review — WEILLAB26-A1
Target 235eeafc9450b9ca5965bf8ae18c74f1bef47323; original result W2, original substantive design W3, W1 administrative copying only. No adoption, no inherited checkpoint. Exact accepted review attempt W1-claim-WEILLAB26-review-20261203-r1100-v1.

Both primary blobs match the frozen packet: CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4, src/Formalism/HermitianLattices/StatementTheta.lean (2684a18b3882d4df1845161ce9ce8f74862ae3ec), src/Formalism/AlphaUniqueness/Statement.lean (28ec29f6c8bb4b4951204ae7bc7fd41e3052dcff). Read the actual definitions and exact source result, bundle, method sidecar and enumeration.

## Independent reconstruction
Use counts of residues modulo three in sums of powers, not W2's pair-multiplication routine. Reduce each sum of roots at the end by subtracting the count of residue two from each of the counts of residues zero and one. Directly enumerate intermediate indices in each matrix entry; compute the conjugated polar exponent from q(x+y)-q(x)-q(y), with the sign reversed in M. All 23 stored fields per phase (69 comparisons) agree, including every guard check and basis column. See 3222ea30ea119b05bc45eb922fd3839d36f196ba:lab/factory/reviews/WEILLAB26-A1-R-235eeafc/W1-WEILLAB26-review-20261203-r1100-v1/INDEPENDENT.json and reconstruct.mjs. No execution of W2 code; no other groups or phases.

| a | IsUQuad | radical | gsum | abs² | M²=3R | M* M=3I | (MT)^3=3 gsum R |
|---|---|---|---|---|---|---|---|
|1|yes|0|1+2z|3|true|true|true|
|2|yes|0|-1-2z|3|true|true|true|
|0|yes|0,1,2|3|9|false|false|false|

The composition order in the actual source is STSTST, T first on input. Clearing S=M/sqrt(3) in the third statement indeed gives 3 gsum R. The normalized Gauss phases are +i and -i, not signs of real Gauss sums; their squared absolute values coincide. On e_1, S²=e_2 for both nondegenerate phases. The normalization and conjugation conventions matter. In the degenerate case M=J, T=I, M²=M* M=3J and (MT)^3=9J. All basis vectors have unit output norm, yet e_1-e_2 maps to zero. Thus individual column norms do not imply norm preservation for arbitrary inputs; the failed guard is concrete, not a counterexample to the conditional proposition. GaussAbs equivalence checks true in all three cases, including false iff false for a=0.

## Disposition
Correct-with-scope, faithful, meaningful explanatory leverage: label reversal, internal norm preservation and composition phase are visibly different contracts on the same representation. This is classical finite mathematics, not new general proof, qDiscr realization, analytic theta bridge, RH inference or empirical human comprehension. W2's missing associated review fetch is explicitly disclosed. I screened the 41-title catalog, inspected scoped summary-collision and retarded operator contracts, and later read exact summary-collision assessment and normalization-ledger material before the independent reconstruction; detailed retrieval was partly retrospective relative to source reading. No method code or prior derivation adopted, no measured efficacy. Summary-collision is an applicable conceptual lens for the degenerate basis collision, but the frozen direct enumeration is already sufficient; normalization-ledger concerns normalized probability laws, not this transform. No new extraction. Recommend terminal synthesis, no further cases.
