# Prospective coarse-defect codec calibration

Frozen before running the eight CA cases, December10 2026 02:50 UTC session.
External preparation authorized by Brooklyn, not an admitted lab experiment.
Root uses the ponytail skill's minimal implementation/checking approach.

## Question

Does the previously observed coarse-field prediction advantage survive actual
lossless bitstream coding with causal model updates? Does separately transmitting
hard-prediction error locations help compared with directly coding the same bits?

This is a comparison within a declared fixed decoder family for the already
chosen coarse defect field. It does NOT establish that promoting this field pays
for reconstructing the original CA trajectory, universal optimal compression,
a Rule30 theorem, or a speedup from the OpenAI Fourier construction.

## Frozen cases and transform

Eight cases: rules110,30,27,74 crossed with seeds23001,23002.
N=T=1024, burn64, parity pooling s=8. Use existing unchanged groovylib.g_field,
then reframe Rule110 by (1,2); other rules use (0,1); then coarse_xor.
Result dimensions128x128. These fixed rule-dependent frames reproduce the
historical choices for110 and30; comparisons between rules are not a
controlled classifier test. Rules27/74 are additional frozen observations.
No tuning of frame, scale, radius or model based on these outputs.

The target consists of coarse defect bits, not CA states. A row of this target
requires a block of8 fine-time rows and the defect's future fine-state inputs;
this is a block-observed representation, not zero-latency fine-time prediction.

## Four fixed arms

0: binary marginal adaptive arithmetic code.
1: radius2 periodic previous-row context adaptive arithmetic code, 32 contexts.
2: hard predictions from that same causal context model; send each row's
error-support count and combinatorial rank, with every support bit paid.
3: raw packed bits using the same container metadata and checksum.

Both adaptive models start from fixed half-count priors, update after each
encoded/decoded bit, and deterministically rescale counts if required. Call
them KT-style when rescaling is used, not an exact infinite-precision KT code.
The first row is explicitly transmitted. No fitted table is free side
information. Mode2 can buffer a row; row buffering is part of its latency.

All modes must decode from their bytes alone, without target arrays, generator
seed, CA rule, model state, or future rows. Check exact reconstruction, stable
encoding and malformed/truncated input handling. An independent predictor-prefix
test must establish that future changes do not change earlier model decisions;
completed file prefixes need not agree because lengths/checksums/termination differ.

## Accounting and falsifiers

Report entire file bytes, dimensions, mode/header bytes, input packed bits,
actual decode equality, content/file hashes, generation and encode/decode wall
times separately. Byte padding, flush and first row are included.

The common fixed decoder format is shared side information. Report its source
bytes/hash, but do not claim that source-file size is an optimal program cost.
Frame and pooling are upstream target selection, not reversibly encoded
representations of the raw CA; their description and raw-state reconstruction
costs are outside this narrow coding comparison. A known generator plus seed
is an alternative description outside this model class and can be far shorter.
No claim against that baseline is permitted.

Context-tree weighting, a stronger matched context baseline, is required before
claiming a new predictive coding method; it is not implemented in this first
calibration. No prior regret theorem or half-log bound is transferred to the
rescaled implementation without proof. Standard CTW reference:
https://pure.tue.nl/ws/portalfiles/portal/1383848/Metis122608.pdf
(Willems, Shtarkov and Tjalkens,1995; publication date, not crawler date).

Success for this calibration means all four arms round-trip and produce
auditable actual-byte comparisons. Whether any arm wins is an outcome, not a
success requirement. Stop at eight cases; no post-outcome seed/radius selection.
Any leakage, undeclared decoder input or reconstruction mismatch invalidates
the affected comparison. Persist negative results. Larger runs, exact CTW,
source-reconstruction accounting and finite latency qualifications are later work.

## Provenance

CA implementation: existing groovy-reproduction/source/groovylib.py, source
SHA25606f9a72a10c3d12ce6a153520d2c1047bdfa91edd6bd2c9ab23f556c0190e1ab.
Original attribution: Myk, Liet, Brooklyn Rose and her robots; see that
contribution's SOURCE_MANIFEST.json. Existing source remains unchanged.
New codec: preparation agent /root/codec_engine. Protocol/runner: /root.
Design QA: /root/codec_design_review. Session:
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a.
New code is an implementation of established arithmetic/enumerative coding
ideas, not claimed as a new Fourier algorithm or new mathematical theorem.
