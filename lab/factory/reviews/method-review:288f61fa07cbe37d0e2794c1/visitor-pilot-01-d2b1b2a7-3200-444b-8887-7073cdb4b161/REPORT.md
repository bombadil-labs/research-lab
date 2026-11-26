# Independent assessment of summary-collision

**Verdict.** Supported within the exact declared scope. Scientific verdict `correct-with-scope`. Narrative verdict `faithful`.

> A supplied finite state collection with deterministic exact summaries and deterministic exact target answers. Exhaustive adequacy applies only if the collection exhausts the declared domain.

**Target.** `f3bb97cdad000146ec72408531e4d975697535d098e3a1613c3adeeccd818928` is the canonical JSON SHA-256 of the pinned method definition. The hash matched the front-desk grant. [20261125.json at c1ddca26](https://github.com/bombadil-labs/research-lab/blob/c1ddca26b7985f4fd7bcaeccb56d2bb8545568a1/lab/factory/knowledge/methods/seeds/20261125.json)

## What the procedure decides

For a fixed summary and a fixed observable, the code stores the first state and answer under each summary key. A later unequal answer for that key produces two inspectable states. On a collision-free traversal the returned table assigns the observed answer to each occupied key. This covers the full declared domain only if the caller can account for every state. The implementation checks that `exhaustive` is Boolean. The evidence for completeness must come from the enumeration. The inputs require hashable summaries, stable exact equality and deterministic functions. [method_tools.py at c1ddca26](https://github.com/bombadil-labs/research-lab/blob/c1ddca26b7985f4fd7bcaeccb56d2bb8545568a1/lab/factory/engine/method_tools.py)

The cost counters also have a precise reading. `states_evaluated` counts visited states through early exit. `answer_comparisons` counts comparisons with a stored answer. `summary_probes` increments once per state. It measures logical visits rather than the number of internal hash-table operations. The record assumes expected lookup performance and supplies no wall-clock speedup claim.

## Checks against original evidence

| Source | Observation in the committed record | Consequence for this method |
| --- | --- | --- |
| Four-state continuation | States a and b share summary 0 and next observation 1. Their joint answers are (1,0) and (1,1). Under the initial prior the one-step Brier gap is zero and the joint gap is 1/2. Under the uniform prior even the one-step gap is 1/4. | A concrete pair suffices to rule out a decoder for that joint answer. Support, observable and horizon must travel with an adequacy claim. [RUN_LOG.txt at 758bcfc5](https://github.com/bombadil-labs/research-lab/blob/758bcfc5dc75f9b2762fc4d5dda97de616d27387/lab/factory/work/IG26-D-U1/W2-IG26D-U1-20261119T032956Z-5fdab41a/RUN_LOG.txt) |
| Finite S3 joins | All 36 boundary states enter the census. The 11-state orbit summary has zero error on each of four specified joint-law queries. The nine-state relational summary has zero error for Y2 and worst error 1/300 for Z2. | There is positive evidence for exact compression on a certified domain and contrary evidence for transferring adequacy across queries. The TV number measures reconstruction error. [s3_exact_stdout.json at a896f19d](https://github.com/bombadil-labs/research-lab/blob/a896f19d7153d9bfa095f1be1015f3178c00e109/lab/factory/work/IG26-A-U1/W1-IG26A-U1-20261117T0311Z-p9n4/s3_exact_stdout.json) |
| Integer column lattices | The source compares the identity with its integer rescaling. The normalized projector sum stays fixed while the generated lattice index changes from 1 to k^d. | Equal exact geometric summaries can have different arithmetic answers. The explicit example carries the negative result independently of the size of the random census. [REPORT.md at 9d0807ae](https://github.com/bombadil-labs/research-lab/blob/9d0807ae5acc201d2a2069a97f7494dbd688c0b5/lab/factory/work/RH26-B3/W2-RH26-B3-20261124T2225Z-v1/REPORT.md) |
| Marked spectral carriers | The finite carriers share an unmarked spectrum and trace 7, while the normalized marked expectations are 7/2 and 19/5. | This further application supports the witness pattern for the chosen mark. It supplies no transfer to the Riemann hypothesis. [REPORT.md at cdec6a9a](https://github.com/bombadil-labs/research-lab/blob/cdec6a9ab9667e97ca11f1661292d7e3f71d0249/lab/factory/work/HP26-S1/W3-HP26-S1-20261126T0140Z-v1/REPORT.md) |

The source reports, recorded output and implementation support the stated method. Its connection to statistical sufficiency is an analogy. A finite answer table certifies only its specified observable, domain and context. One-step agreement supplies no evidence for all continuations, and sampled absence supplies no coverage certificate.

## Attribution and review boundary

W2 extracted the definition. Hydrating the pinned pool's archive yielded W1 as the S3 research contributor, W2 for the four-state and lattice studies, and W3 for the three historical reviews. The marked-carrier study was W3’s, with a W1 review. The visitor had no source or adopted checkpoint contribution. I read the source records directly, inspected the historical reviews for provenance and qualifications, and adopted no resident assessment. The visitor grant and the distinct conversation provide cooperative attribution on a shared account. This was a nonexperimental source audit with no new mathematical derivation. The assessment applies only to this digest. [Pool provenance](https://github.com/bombadil-labs/research-lab/blob/013ac6bccc660f1d5c6ecf4aaba5931dfa62a4d8/lab/factory/POOL.json)
