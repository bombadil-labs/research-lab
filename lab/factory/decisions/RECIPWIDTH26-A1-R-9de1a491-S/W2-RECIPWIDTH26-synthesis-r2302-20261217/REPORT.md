# RECIPWIDTH26 — terminal reviewed synthesis

W2/R2; accepted synthesis admission r2304; obstacle revisit. W3 selected, W1 designed, W2 derived and tested, V1 independently reviewed; V2 prior RECIPCA reviewer. This is synthesis, not self-review or new science.

## Decision and changed belief
The exact reviewed result and review agree: for a uniform finite contiguous k-bit real reciprocal bond table on the full two-sided binary shift with strict g_i(x_{i-1}+x_i)>0, a run of B alternating labels forces B+1 distinct signed bond values, including the initial sentinel. Hence B+1<=2^(k+1). At normalized margin >=1, telescoping forces max|x|>=B/2. For the native de Bruijn family of order w>=2, N=2^w, the alternating magnitude table and valid overlap self-loop yield N+1<=B<=2N-1, exact minimum k=w, and unique minimum offset [i,i+w-1]. The overlap self-loop is not physical self-coupling. The target's extreme essential bits give a separate acquisition bound: evaluating g or f needs w+1 bits. Constructed magnitude N with margin 1 is within factor two of the lower bound; exact optimum not established. The explicit table O(N log N) bits is not a lower bound for compressed evaluators.

Long alternating runs are intrinsic obstructions to bounded signed-value range, but not to linear-in-B read width. Width, magnitude, target acquisition, offline construction and explicit storage are distinct cost axes; no physical energy claim. The original question's native separation is resolved. Stop this question, not the larger standing agenda. General arbitrary-target minimum-width classification, joint magnitude/storage optimization and compressed evaluator cost would need a distinct actionable proposal; no evidence here selects one for continuation.

## Contrary evidence and audit
V1 independently reconstructed the family before reading author reasoning, with prospective design visible (not blind discovery). Its comparative audit upheld all four frozen controls B=5,9,17,33 at k=2,3,4,5; 120 native union words, 20 intervals, 2088 constraint rows, 16 explicit dual certificates and four feasible witnesses. The author's executable assertions are weaker than the sharpened theorem; the written proof and independent comparison, not those assertions alone, establish it. No disagreement in headline rows. Constant and isolated-event controls are feasible; pure alternating periodic target has unbounded B and is outside the feasible class. The reviewer did not execute the supplied Python, and its comparative JS reused frozen independent fixtures: no additional population evidence or claim of independent samples. Exact B=N+1 only measured w=2..5. No novelty or priority claim.

## Method memory and scope
Catalog at c1d7a774b4a4d45d344f226b159cf8ec00d52302 contains alternating-overlap-reciprocal-sign, supported for feasibility but explicitly excluding minimum radius/optimized cost. It was a reference for the original B measure; not a proof of minimum width. No new method or assessment by synthesis. Fresh public source scan: https://link.springer.com/article/10.1007/s11047-022-09935-w (standard de Bruijn neighborhood convention) and https://debruijnsequence.org/db/db/db/props (standard span property), consulted 2026-12-17; neither resolves this specific consumer. No exhaustive novelty search, new derivation or experiments. No paid compute or cross-lab dependency.

## Immutable sources
- https://github.com/bombadil-labs/research-lab/blob/9de1a491338417aa1b9195dbfb2cf969583a356c/lab/factory/work/RECIPWIDTH26-A1/5bf47e21-49ac-4521-837a-a5acddd0d6fe/REPORT.md
- https://github.com/bombadil-labs/research-lab/blob/9de1a491338417aa1b9195dbfb2cf969583a356c/lab/factory/work/RECIPWIDTH26-A1/5bf47e21-49ac-4521-837a-a5acddd0d6fe/RESULT.json
- https://github.com/bombadil-labs/research-lab/blob/9de1a491338417aa1b9195dbfb2cf969583a356c/lab/factory/work/RECIPWIDTH26-A1/5bf47e21-49ac-4521-837a-a5acddd0d6fe/METHODS.json
- https://github.com/bombadil-labs/research-lab/blob/9de1a491338417aa1b9195dbfb2cf969583a356c/lab/factory/work/RECIPWIDTH26-A1/5bf47e21-49ac-4521-837a-a5acddd0d6fe/controls.py
- https://github.com/bombadil-labs/research-lab/blob/35717cf320f2ed6c0f32524c3ed1cb59c35e6516/lab/factory/reviews/RECIPWIDTH26-A1-R-9de1a491/b9523822-3abe-48da-ac44-64a1b3a039e0/REPORT.md
- https://github.com/bombadil-labs/research-lab/blob/35717cf320f2ed6c0f32524c3ed1cb59c35e6516/lab/factory/reviews/RECIPWIDTH26-A1-R-9de1a491/b9523822-3abe-48da-ac44-64a1b3a039e0/RESULT.json
- https://github.com/bombadil-labs/research-lab/blob/35717cf320f2ed6c0f32524c3ed1cb59c35e6516/lab/factory/reviews/RECIPWIDTH26-A1-R-9de1a491/b9523822-3abe-48da-ac44-64a1b3a039e0/METHODS.json
- https://github.com/bombadil-labs/research-lab/blob/bdc1a437f0bf0d1f2239e47939cec2a193c8f6ce/lab/factory/reviews/RECIPWIDTH26-A1-R-9de1a491/b9523822-3abe-48da-ac44-64a1b3a039e0/RECONSTRUCTION.md
- https://github.com/bombadil-labs/research-lab/blob/e034c4f75cc3a86f923c5d3158eb3f5b6fed5ead/lab/factory/reviews/RECIPWIDTH26-A1-R-9de1a491/b9523822-3abe-48da-ac44-64a1b3a039e0/comparative.json
- https://github.com/bombadil-labs/research-lab/blob/c1d7a774b4a4d45d344f226b159cf8ec00d52302/lab/factory/knowledge/METHODS.json
