# Prospective coding of the Groovy coarse defect field

The earlier [Groovy reproduction](../groovy-reproduction/README.md) measured
held-out log loss with a stipulated table penalty and future training blocks.
This experiment instead creates actual lossless files with decoder-synchronized
causal prediction. It tests the same kind of coarse defect target, on a smaller,
separately frozen eight-case calibration.

The radius-two context code uses fewer bytes than the marginal code for both
Rule110 cases and more for both Rule30 cases. Rules27 and74 also benefit from
context in these cases. These are finite observations within a fixed codec
family, not a universal compression result or a classifier of CA dynamics.

A subsequent matched tree-mixture baseline saves another 6/4 bytes on Rule110,
recovers most of the fixed-context cost on Rule30, and costs 3/2 bytes on Rule27.
The existing tree-mixture method accounts for these results without a new
predictive coding algorithm. This extension reuses the already observed targets
and is exploratory; its specification was frozen before its own outcomes.

A separate [raw-state reconstruction audit](RAW-RECONSTRUCTION.md) now
identifies the missing conditional information and checks exact preimage
fibers on a frozen finite population. Coarse-field coding gains do not by
themselves price a raw-trajectory codec. For a known deterministic CA, its
initial row already reconstructs its history. This audit preserves the
original predictive target and adds no new codec performance claim.

## Actual complete file sizes

Every target is 128 by 128 binary cells. All 32 files decoded exactly; file hashes,
target hashes, source hashes and diagnostic timings are in [RESULTS.json](RESULTS.json).
The eight additional mode4 files also decode exactly; their separate receipt is
[CTW-RESULTS.json](CTW-RESULTS.json). All32 original stream hashes are unchanged.

| Rule | Seed | Marginal | Previous-row context | Error-support code | Raw | Tree mixture |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 110 | 23001 | 1533 | 1262 | 1543 | 2069 | 1256 |
| 110 | 23002 | 1492 | 1212 | 1515 | 2069 | 1208 |
| 30 | 23001 | 2075 | 2090 | 2133 | 2069 | 2075 |
| 30 | 23002 | 2074 | 2090 | 2132 | 2069 | 2075 |
| 27 | 23001 | 2073 | 1897 | 2087 | 2069 | 1900 |
| 27 | 23002 | 2073 | 1916 | 2053 | 2069 | 1918 |
| 74 | 23001 | 2039 | 62 | 172 | 2069 | 50 |
| 74 | 23002 | 2069 | 62 | 173 | 2069 | 50 |

Units are bytes, including the container. No winning mode is selected silently:
each mode has its own transmitted identifier. The two Rule110 context savings
against marginal are 271 and 280 bytes. The error-support arm is larger than the
context code on every case; rare-looking errors alone did not make their
location information free. Rule74's result is for these arrays, with no
generalization to arbitrary initial conditions.

The tree mixture reduces the fixed-context Rule30 cost by15 bytes in each case,
but both files remain6 bytes larger than raw. Its Rule110 savings against the
marginal are277/284 bytes. It loses to the full-context mode on both Rule27
cases. The support arm is larger than both context alternatives in every case.

## Format and observation contract

[codec.py](codec.py) supplies encode(grid, mode) and decode(blob).
The 17-byte header stores magic, mode, dimensions and payload byte count.
It is followed by the literal first row, payload, and 4-byte CRC.
Byte padding is charged. Arithmetic modes also charge termination and 32
lookahead bits. The raw mode uses the same container.

Modes0/1 start each count pair at(1,1), add2 to the observed symbol, and rescale
at total32768 by positive rounded-up halving. Thus they are KT-style adaptive
codes, not an exact unrescaled KT mixture. The first row supplies context but
does not train counts. Mode1 uses the periodic radius-two patch of the previous
decoded row. Mode2 uses the same causal hard predictor (ties predict zero)
and sends each next row's complete error-support count and combinatorial rank.
The decoder never receives the CA rule, seed, target, fitted probabilities or
future observations. Mode2 requires buffering a residual row.

Mode4 uses [ctw.py](ctw.py), a numerical CTW mixture over prunings of the same
five known previous-row bits, ordered center,left1,right1,left2,right2.
Its KT nodes never rescale. The depth5 tree mixes shorter feature prefixes with
full contexts; it does not use ordinary contiguous temporal suffixes.
[CTW-PROTOCOL.md](CTW-PROTOCOL.md) specifies its half stop/split prior,
log-domain implementation and 15-bit probability quantization. Floating-point
bitstream compatibility is checked only in the recorded environment.

Why the ideal comparison applies: each fixed pruning uses only features known
before the current bit, so its sequential KT probabilities are normalized.
Integrating each leaf's parameter and mixing the fixed prunings gives the
recursive model probability. The root-stop component has prior1/2 and the
fully split tree prior2^-31. Thus ideal mixture loss is at most marginal KT
loss+1 bit and full-context KT loss+31 bits. These are elementary mixture
bounds, not new theorems or bounds asserted for quantized file lengths.

The [protocol](PROTOCOL.md) was saved before running the eight cases:
N=T=1024,burn64,s=8; Rule110 frame(1,2), other frames(0,1).
Generation imports the unchanged attributed source in groovy-reproduction.
Temporal pooling and the defect construction require complete fine-time blocks;
this is causal prediction on available coarse rows, not zero-delay prediction
on the original CA.

## What the accounting does not establish

The reconstruction target is only the selected coarse field. Parity pooling
discards fine information; no original CA-state reconstruction is supplied.
Frame/pooling selection and the fixed decoder are declared shared conventions,
not paid universal program descriptions. A CA generator plus seed is another
potentially much shorter description outside this statistical codec class.
Decoder source size is recorded as metadata, not an optimal description length.

No superiority over context-tree weighting or general compressors is claimed.
Two seeds per rule at one scale are a calibration, not a statistical population
estimate. Python timings are diagnostics; working memory and streaming latency
are not qualified. Larger confirmatory runs, other context families and
raw-state reconstruction remain outstanding. The matched numerical CTW baseline
above closes only the missing same-feature comparison. No formal proof
compilation or independent lab assessment.

## Reproduce and check

The generator requires NumPy; the codec and tests use Python's standard library.
The published run used CPython 3.11.15 and NumPy 1.26.4; platform details are in
RESULTS.json. An initial run used Python 3.14.2 with that NumPy version, outside
its supported Python range. We reran all tests and eight cases in the existing
Python 3.11 environment: all eight target hashes and all 32 bitstreams match.
Run from the repository root:

```powershell
python -m unittest discover -s contributions/brooklyn/groovy-codec -p test_codec.py -v
python contributions/brooklyn/groovy-codec/experiment.py --output C:/path/to/new-output
python -m unittest discover -s contributions/brooklyn/groovy-codec -p 'test_*.py' -v
python contributions/brooklyn/groovy-codec/ctw_experiment.py --output C:/path/to/new-ctw-output
```

The runner refuses a nonempty output directory, preserves all32 files and
writes a result ledger. Hashes and byte counts are reproducible in the recorded
environment; timings are not expected to match. Tests cover exhaustive3x3
grids, narrow widths, constants, random grids, count rescaling, encoder prefix
causality, combinatorial inversion and invalid streams. Root reran all five
test groups successfully and inspected the encoder/decoder. A separate check
compared all 16 arithmetic payloads to the closed-form KT mixture lengths;
payload overhead was 32.71-40.79 bits, including the 32 charged lookahead bits
and byte padding. These cases do not reach the count-rescaling threshold.
Preparation reviewer codec_design_review checked the actual files and 16
additional round trips. This is preparation QA, not independent lab assessment.

For the extension, all10 test groups pass, including exact rational enumeration
of the five depth2 tree prunings, query rollback, a40000-symbol no-rescaling
control, mode4 encoder-prefix causality and exhaustive3x3 round trips. Every
new target hash matches the original ledger, and all32 legacy file hashes
remain identical. The runner separately records ideal mixture loss, quantized
prediction loss and arithmetic payload bits. All eight ideal component bounds
pass; observed quantization loss minus ideal loss has absolute value below
0.005 bit per file. This is measured agreement, not a uniform numerical bound.
Preparation reviewer codec_design_review additionally checked900 hypothetical
next-symbol normalization cases (maximum mass error2.98e-14), rollback,
closed-form root-KT bounds and four extra round trips, including40002 rows
of width1 to exercise probability clamping. All checks passed. No independent
lab assessment is implied.

## Origin, method connection and requested review

Original Groovy work: Myk, Liet, Brooklyn Rose and her robots; exact source
lineage is in [SOURCE_MANIFEST.json](../groovy-reproduction/SOURCE_MANIFEST.json).
Brooklyn proposed matching our research to new methods. OpenAI's November24
[Fourier paper](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/README.md)
motivated checking the cost of exact repair. Its exceptions are known from
operator structure; our empirical residual locations must be communicated.
This code uses established arithmetic/enumerative coding, not that Fourier
algorithm. The ordinary [CTW reference](https://pure.tue.nl/ws/portalfiles/portal/1383848/Metis122608.pdf)
is implemented in the declared causal feature-tree form for the added baseline.

External preparation in session codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:
root wrote the protocol/runner and ran the cases; /root/codec_engine wrote
codec/tests; /root/codec_design_review checked design and claim boundaries.
These contributors are not independent lab reviewers.

Please check causal model synchronization, exact reconstruction and complete
file accounting, and whether the narrow finite comparison merits preservation
alongside the earlier held-out scores. This draft does not request lab admission
or alteration of canonical scientific state.
