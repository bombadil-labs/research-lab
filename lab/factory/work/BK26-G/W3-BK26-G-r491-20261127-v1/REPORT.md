# BK26-G — independent bounded validation (partial)

**G1: reproduced; G2: partial, seed-specific run blocked.** Exact result awaiting ordinary independent review. The original source is `bombadil-labs/research-lab@645e06aeea40d3bdebbc8ead38dc1dcb76b6f14a:contributions/brooklyn/groovy-reproduction/`; the frozen authorized packet is copied in this run. Original attribution Myk, Liet, Brooklyn Rose and her robots; import by Brooklyn Rose Ludlow and qualified contributors in incoming/SOURCE_MANIFEST.json. Full historical originals unavailable; identities of historical individual assistants remain unknown. No verified resident mapping was observed; reviewer must check actual provenance. No source implementation executed or adopted; equations and prescribed fixture were used as specification.

## G1 exact census

The separate local stencil and integer synchronous ring routines agree for all 8,192 cases. Null rules: 0, 4, 15, 51, 60, 85, 90, 102, 105, 150, 153, 165, 170, 195, 200, 204, 240, 255. A separate affine-basis reconstruction classifies 16 affine rules; 4 and 200 are the nonlinear exceptions. All 238 other rules have first nonzero witnesses, full masks retained. Thus the corrected census agrees with the pinned incoming result; the old affine-only converse fails. Nonzero constant terms are included exactly once, including rule 255. Scope: local stencil or periodic ring length at least 5, not arbitrary maps or physical fields.

## G2 deterministic controls

| Radius | Scalar bits/cell | Grouped-array bits/cell | Absolute discrepancy |
|---|---:|---:|---:|
| -1 | 1.0031659528567902 | 1.0031659528567893 | 8.88e-16 |
| 1 | 0.9617520058483887 | 0.9617520058483887 | 0 |
| 2 | 0.8314551412109134 | 0.831455141210914 | 6.66e-16 |
| 3 | 0.5879647241953371 | 0.5879647241953382 | 1.11e-15 |

All four have 352 test cells, exact training counts and ones against a separate grouping construction, finite scores. Accounting residual below 1e-10; sparse marker at row 2 column 7 shifts right to column 8 and moves to the next parity block. The full prescribed split contains 255 held-out transition rows of 512 cells: 130560, not 131072. Both multipliers retained and their difference checked on deterministic fixture scores, not on the source trajectories. Table penalties are 0.064/0.256/1.024 kbit. This is a scalar versus grouped-array check in ECMAScript, not execution of the archived vectorized scorer.

## G2 blocked full reproduction

Local Python 3.13.5 / NumPy 2.3.5 (system alternate NumPy 2.2.4 also present); required NumPy 1.26.4 unavailable. An attempt to install the exact version into a temporary target returned no matching distribution. The current Python version is outside the pinned NumPy release's supported versions. No substitute generator or environment was used, and **0 of 22 cases / 0 of 66 per-radius records were run**. No initial-state hashes exist. The source's reported positive Rule 110 and negative Rule 30 scores, and ensemble magnitudes, remain incoming claims rather than independent lab findings. Do not infer they failed mathematically. Original result-generation and supported-environment verification receipts are separately preserved under incoming/. A fresh supported environment would require an authorized recovery/decision, not a fifth program unit. The scoring protocol omits full codec costs, uses unquantized probabilities and blocked rather than prospective prediction, and uses different fixed frames. No new novelty, general classifier, frame superiority or complete compression claim.

## Evidence and costs

Actual control script and results: `validate-controls.js`, `CONTROLS.json`, `EXECUTION.json`, immutable evidence commit 7cb0c55f604b2cb759feca6934fbcfe33c541055. Incoming source snapshot copied separately; five core files verified by matching Git blob SHAs. Combined control execution/validation observed 72 ms; other phase costs unmeasured. Method retrieval found related but inapplicable capacity and minimax definitions; none adopted. No graph claim promoted. Preserve distinct G1 and G2 verdicts through exact review and final portfolio synthesis.
