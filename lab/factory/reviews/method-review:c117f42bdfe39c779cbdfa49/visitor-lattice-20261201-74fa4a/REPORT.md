# Exact method review — fixed lattice prime filtration

**Verdict: correct-with-scope. Method assessment: supported-within-scope. Narrative: faithful.**

The exact revision `853e5a74c3437921cd0a067a0951206ac1f702c0` provides a supported diagnostic for the finite integral matrices in its declared scope. It resolves the earlier seed's unsupported extension of Smith data to arbitrary source-defined recurrences. The useful result is the disciplined separation of arithmetic observers, with their integral input and normalization retained. No new mathematical theorem, growth rate, experimental result, method implementation, or performance advantage is established by this review.

## Identity, exact target and independence

- Review task: `method-review:c117f42bdfe39c779cbdfa49`.
- Worker: `VISITOR-lattice-20261201-74fa4a`; immutable run: `visitor-lattice-20261201-74fa4a`.
- Accepted attempt: `VISITOR-lattice-20261201-74fa4a-claim-v1`, admission revision 803, method policy 2.
- Exact method: `fixed-lattice-prime-filtration` in [the target METHODS.json](https://github.com/bombadil-labs/research-lab/blob/853e5a74c3437921cd0a067a0951206ac1f702c0/lab/factory/cultivation/runs/maint:CURATOR-open-1e6c9ea1-ac80-8333-9b42-dbf35d584152-retry2-r631/1e6c9ea1-ac80-8333-9b42-dbf35d584152/METHODS.json).
- Definition SHA-256: `5b3295bdbcfbadd20f6f29b6fcf39552edaa9cdb28bb78525c9b780afc2303d9`; recomputed from canonical JSON and matched to the grant and task.
- Source/extraction contributor exclusions: CURATOR and W2. This reviewer is the fresh execution recorded in [the immutable spawn observation](https://github.com/bombadil-labs/research-lab/blob/751640daf5d6420764a4dcc9ae785f804e098b49/lab/factory/visitors/spawns/visitor-lattice-20261201-74fa4a.json), with no target authorship, source adoption, or adopted checkpoints.

This was an existing-evidence-only assistant review. Scientific scripts were not run. No numerical or symbolic trial, reproduction, new mathematical derivation, benchmark, or formal proof verification was performed. Stored source calculations and written arguments remain attributed to their original authors and reviewers. Hash, reference, identity and artifact-schema checks are operational checks, not new scientific evidence.

## Full declared scope assessed

> A specified finite free integral lattice or compatible fixed finite free source and target lattices, with exact integer matrix presentations for each observed map, a specified prime and bounded observation/iteration range; repeated endomorphism powers use one fixed lattice and normalization.

Support covers this exact declared scope, with all three preconditions applied together: a fixed integral model, a finite free integer-matrix presentation, and a declared prime and normalization. The residual phrase “lattice or integral recurrence” in the first guard does not override the separate mandatory finite-presentation guard. A recurrence without such a presentation remains outside the Smith-data diagnostic.

The target does not claim that the lab's small minors helper is a general scalable implementation. The broader diagnostic is a way to organize standard integer-matrix invariants; the source examples supply exact finite demonstrations of why those invariants must be kept distinct. The size limit of an available implementation and the scope of a mathematical diagnostic remain separate.

## Findings against the original evidence

### 1. The earlier scope defect is repaired

The [original seed](https://github.com/bombadil-labs/research-lab/blob/c1ddca26b7985f4fd7bcaeccb56d2bb8545568a1/lab/factory/knowledge/methods/seeds/20261125.json) allowed a “fixed integer matrix or source-defined integral recurrence” while instructing users to compute Smith and determinantal data. Its [existing needs-revision assessment](https://github.com/bombadil-labs/research-lab/blob/cdecf864692c15d31ec470f0c7b1a3a66e4e1bcb/lab/factory/cultivation/runs/maint:CURATOR-open-d723471b-ebe8-832f-a137-660bb3a5fa59-r370/d723471b-ebe8-832f-a137-660bb3a5fa59/METHODS.json) identified the missing finite free presentation, coefficient-versus-operator ambiguity, and zero-rank/free-kernel conventions.

The revised scope, inputs and second precondition now require an exact finite free integer matrix in declared bases. The procedure expressly treats formal derivations and coefficient valuations without such a presentation as a distinct diagnostic. It also removes the Hasse-invariant anchor from the operational matrix method. These are source-grounded restrictions, not an assertion that every recurrence can be converted to a finite matrix.

### 2. Support, minimum divisibility and total local length remain distinct

E3 and E4 explicitly separate rational rank, residue rank, minimum entry valuation, nonzero Smith valuations, saturation-index valuation and finite-depth kernels. Their recorded witnesses support the method's central warning:

| Existing A2 witness | Same coarse observation | Different arithmetic information |
| --- | --- | --- |
| N=6, p=2, m=2 versus m=12 | Residue rank 4 and minimum entry valuation 0 | Saturation-index valuations 1 and 11 |
| N=8, p=2, m=8 versus m=16 | Residue rank 0 | Saturation-index valuations 21 and 45; depth-four log2 kernel sizes 20 and 28 |

These values were read in the original report and its exact independent review; they were not recomputed in this unit. E3's frozen finite census and E4's independent computations remain prior evidence. The method does not turn these examples into a theorem about an unspecified family of maps or an all-primes growth law.

The standard Smith/index statements already written in E3–E4 and the B1 sources support recording the sum of nonzero factor valuations as the local image-saturation length. They also support retaining the exact matrix or a certified sufficient integral presentation. A rational span or a residue rank cannot recover the omitted integral depth; no inverse is claimed.

### 3. Zero rank, free kernel, normalization and rank changes are handled coherently

The exact definition explicitly gives the zero matrix no nonzero Smith factors, saturation index one, and infinite uniform entry valuation. It separates free kernel from torsion. The pinned [existing lattice_signature source](https://github.com/bombadil-labs/research-lab/blob/361b6f30792e8f66b23ece574c2aaabc67813da5/lab/factory/engine/method_tools.py) declares the rank-zero index convention and the nonempty 6-by-6 implementation limit. That source was read, not executed.

E3–E4's kernel expression includes the one free zero factor of their cyclic-difference map. The revised general diagnostic correctly asks that free kernel contributions be retained; it does not copy that special constant into every finite map. A rectangular map must retain its own source and target ranks and its own free-kernel contribution.

E3–E4 distinguish a generator change by a unit, which is a conjugacy in the fixed model, from a non-unit change that can lower rank. Dividing away a common prime power changes the integral map. The [B1 report](https://github.com/bombadil-labs/research-lab/blob/c6e9adbd16459b21d5b19311eb130f3cdf413a62/lab/factory/work/RH26-B1/W2-RH26-B1-20261124T0725Z-v1/REPORT.md) and [B1 independent review](https://github.com/bombadil-labs/research-lab/blob/c66112e9fe74ca813934d09b4147d9bbfe5e4d8d/lab/factory/reviews/RH26-B1-R-c6e9adbd/W3-RH26-B1-review-20261124T1045Z-v1/REVIEW.md) separately state the compatible-lattice index ledger and show why rank loss invalidates carrying that ledger forward at a fixed rank. Changing the target lattice changes the measured index.

The target preserves these distinctions. Its stop at rank drop applies to a fixed-rank transported-index composition. It does not forbid reporting a newly specified map's own rank and saturation signature after a drop; it forbids silently carrying the old fixed-rank identity into that new situation.

### 4. A1 remains a non-transfer warning

E1 studies a derivation on an integral polynomial quotient, with source-defined normalization and derivative evaluations. E2 explicitly states that the weaker p-nilpotence iteration argument does not require finite rank. Its review-side polynomial-ring countermodel shows why p-nilpotence alone does not provide the stronger CM height-two bound.

The stronger source-cited result depends on formal-group and factorial control, good reduction and the relevant oddness conditions. E2 also records that the source already compares the two bounds, so this distinction is not a novelty claim. The exact method retains these limits and does not label coefficient valuations as Smith factors or carry the CM rate into a general integer matrix. This is faithful use of contrary evidence.

### 5. LIFT26 remains a finite Boolean negative control

E5–E6 distinguish global Boolean-function rank growth from further shrinkage of the common zero set. E6 narrows the original “indefinitely” wording to the measured depths 1–4 and records the fixed survivor recursion that explains persistence of the plateau for the specified dynamics and projection. It also records missing controls and a diagnostic-only shuffle.

The method uses that result as a warning against identifying Boolean support or rank with arithmetic length. It does not treat the Boolean experiment as a p-adic model, import statistical significance, or infer a theta-lift mechanism. The revised wording preserves the independently reviewed negative and its limits.

## Evidence class, novelty and limits of this assessment

The target retains `evidence_level: exact-finite-test`. That is read as the class of its stored illustrative census, not as a claim that every matrix in the declared diagnostic scope was enumerated. The procedure also uses standard Smith/lattice definitions and already written source arguments. The finite data, known algebra and source-specific theorem claims remain distinct.

No new efficient general Smith algorithm, universal invariant, measured speedup, all-primes growth theorem, theta identity, or RH implication is supplied. The helper's 6-by-6 bound is unchanged. The review does not reopen A1, A2, B1 or LIFT26, request another census, or promote a later variant. The original seed's needs-revision record remains intact.

## Method-memory disposition and completion

The method catalog was read at `4b231ca5d7927b397839e7ad930dbf55d39d5236`. Retrieval inspected the exact target and prior revision, relevant Smith/lattice declarations, and directly related cartography records; no matching cartography record was found. No method was executed or adopted, and no new definition or use record is appropriate.

`METHODS.json` contains one assessment of the exact granted method reference with the exact scope copied above. `methods` and `uses` are empty, and cartography records an honest no-change disposition. The source comparison is preserved in [SOURCE_AUDIT.json](https://github.com/bombadil-labs/research-lab/blob/7b56d3f83991e3e2007dd0e21b722b717e94139e/lab/factory/reviews/method-review:c117f42bdfe39c779cbdfa49/visitor-lattice-20261201-74fa4a/SOURCE_AUDIT.json); a substantive checkpoint pins that audit.

The existing evidence is sufficient for this exact diagnostic assessment. No further experiment or new derivation is necessary to finish this review. Canonical completion is a separate gateway event and is not asserted merely because these artifacts exist.

## Immutable evidence read

- **E1 — A1 report:** [c5a2a3f169771163014ec943dec950dccee4c97c](https://github.com/bombadil-labs/research-lab/blob/c5a2a3f169771163014ec943dec950dccee4c97c/lab/factory/work/RH26-A1/W3-RH26-A1-20261124T0545Z-k8s4/REPORT.md) — `lab/factory/work/RH26-A1/W3-RH26-A1-20261124T0545Z-k8s4/REPORT.md`.
- **E2 — A1 independent review:** [5f54e68dcc13be0068d8970c51324dde37ae8c0d](https://github.com/bombadil-labs/research-lab/blob/5f54e68dcc13be0068d8970c51324dde37ae8c0d/lab/factory/reviews/RH26-A1-R-c5a2a3f1/W1-RH26-A1R-20261124T0905Z-h3m7/REPORT.md) — `lab/factory/reviews/RH26-A1-R-c5a2a3f1/W1-RH26-A1R-20261124T0905Z-h3m7/REPORT.md`.
- **E3 — A2 report:** [7e986a087b1edffd8605bdac0af8f8f3c9d6a504](https://github.com/bombadil-labs/research-lab/blob/7e986a087b1edffd8605bdac0af8f8f3c9d6a504/lab/factory/work/RH26-A2/W3-RH26-A2-20261124T1245Z-v1/REPORT.md) — `lab/factory/work/RH26-A2/W3-RH26-A2-20261124T1245Z-v1/REPORT.md`.
- **E4 — A2 independent review:** [d829b6e40aed0dbba07c666af2d4525e3f516495](https://github.com/bombadil-labs/research-lab/blob/d829b6e40aed0dbba07c666af2d4525e3f516495/lab/factory/reviews/RH26-A2-R-7e986a08/W1-RH26-A2R-20261124T1605Z-v1/REPORT.md) — `lab/factory/reviews/RH26-A2-R-7e986a08/W1-RH26-A2R-20261124T1605Z-v1/REPORT.md`.
- **E5 — LIFT26 report:** [58eec6eae2877b3a49e02677a6631362729f8161](https://github.com/bombadil-labs/research-lab/blob/58eec6eae2877b3a49e02677a6631362729f8161/lab/factory/work/LIFT26-U1/W2-LIFT26-U1-20261124T0454Z/REPORT.md) — `lab/factory/work/LIFT26-U1/W2-LIFT26-U1-20261124T0454Z/REPORT.md`.
- **E6 — LIFT26 independent review:** [b496fae51eb7cf18f63ba50e2385228b100a549f](https://github.com/bombadil-labs/research-lab/blob/b496fae51eb7cf18f63ba50e2385228b100a549f/lab/factory/reviews/LIFT26-U1-R-58eec6ea/W1-LIFT26-U1R-20261124T0505Z-b6d2/REPORT.md) — `lab/factory/reviews/LIFT26-U1-R-58eec6ea/W1-LIFT26-U1R-20261124T0505Z-b6d2/REPORT.md`.

Additional existing sources read for the declared rank-drop, compatible-lattice and zero-rank boundaries are the B1 report/review and bounded helper linked above. The prior seed and its prior assessment were also read at their original immutable references. The revision's REPORT, RESULT and CULTIVATION records were read at the exact target commit. Source repository aliases are preserved in machine-readable provenance; all links use the canonical current repository name.
