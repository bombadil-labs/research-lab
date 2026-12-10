# Matched tree-mixture extension

Frozen during the December10 2026 03:50 UTC session, before new baseline
outcomes. This is authorized external preparation, not admitted lab research.
The original eight outcomes in RESULTS.json are already known; this comparison
is exploratory, not a new held-out confirmation. No new seeds or target tuning.

## Consequential question

Does mixing short and full previous-row contexts preserve the observed Rule110
coding benefit while avoiding the fixed full-context cost on Rule30? A standard
tree mixture is the missing baseline before designing a new predictor. Raw-state
reconstruction is a separate unanswered question; it is not solved by this test.

## Fixed additional mode

Mode4 uses the existing container, literal first row, arithmetic coder and
checksum. It shares the same five available previous-row bits as mode1, ordered
center, left1, right1, left2, right2, with periodic spatial indexing. Prefixes
of that order define a complete binary decision tree of maximum depth5.
Repeated bits on narrow rows remain valid supplied context; no future row is
consulted. There is no training on the literal first row.

Each visited node has an unrescaled KT half-count estimator. Leaves use its
sequence probability. Every internal node assigns half its probability to
stopping at that node and half to the product of its children's weighted
probabilities. This sums over all prunings of the fixed feature tree.
It adapts to decoder-known causal features, rather than the usual contiguous
past-bit suffix context. The model recurrence is the standard CTW mixture;
this spatial context specification is our declared application.

Store probabilities as natural logarithms. For each candidate next symbol,
temporarily update the path and compute the root log-probability increment;
normalize the two candidate probabilities. Quantize the zero probability to
floor(32768*p0+0.5), clamped to [1,32767], with total32768. Use those integer
counts for the existing arithmetic coder, then update the model with the
actual symbol. Encode and decode use identical procedures. There is no count
rescaling, tuned depth, learned feature order or post-outcome arm selection.

Floating-point calculations make this a numerical CTW implementation. The
actual stream uses quantized probabilities; exact-mixture redundancy theorems
are not automatically bounds for these files. Reproducibility is checked in
the recorded Python environment, not asserted across arbitrary libm builds.

## Comparison and checks

Regenerate only the original eight targets with unchanged generator/parameters.
Require every target hash to equal RESULTS.json. Preserve the original result
ledger; add CTW-RESULTS.json with mode4 bytes, field/file/source hashes,
round-trip and repeat-encoding checks, diagnostic timings, ideal mixture bits,
quantized predictor bits, and actual payload bits. Report all eight outcomes.

Check the model against an independently enumerated exact rational mixture
of the five prunings at depth2. Check encoder prefix causality, narrow/constant/
random grids, probability boundaries, and legacy mode compatibility. Stop and
correct any probability or reconstruction failure before claiming a comparison.
The theoretical diagnostic is that exact mixture length is at most marginal
KT length+1 bit and full depth5 KT length+31 bits: these components have prior
weights 1/2 and 2^-31. Verify those bounds numerically, without treating them
as a new theorem or a quantized-bitstream guarantee. Existing calibration
counts do not reach their rescaling threshold, so these reference KT lengths
match the previous models' probability assignments on this dataset.

Report complete-file comparisons, not just ideal log loss. This test does not
claim superiority over every context tree, general compressor or generator-plus-
seed description. It does not price decoder source or reconstruct the raw CA.
No seed sweep, trained predictor or performance optimization is in scope.

## Sources and contributors

Willems, Shtarkov and Tjalkens, *The Context-Tree Weighting Method: Basic
Properties*, IEEE Transactions on Information Theory41(3),653-664, May1995,
https://pure.tue.nl/ws/portalfiles/portal/1383848/Metis122608.pdf . The recursive
mixture is prior art. The choice of causal spatial features and numerical
implementation is specified here; no new coding algorithm is claimed.

Original Groovy source and authors remain as in PROTOCOL.md. Preparation session
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a: root protocol/integration/runner;
codec_engine model and model tests; codec_design_review source/design and
actual-artifact QA. These are preparation contributors, not lab reviewers.
