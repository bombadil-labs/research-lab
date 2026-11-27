# Groovy predictive-compression reproduction and corrections

This external contribution imports a bounded, reproducible slice of the Groovy
Commutator work by Myk, Liet, Brooklyn Rose and her robots. It reproduces the
reported positive Rule 110 and negative Rule 30 code-length comparison, and
preserves two corrections found while preparing the import. It is submitted
for lab review, not as an admitted or independently assessed lab finding.

## Question and originating idea

The original paper asks whether a promoted coarse variable earns its usefulness
through held-out prediction after its model cost is charged. The paper's
wording is preserved in [source excerpts](source/paper-excerpts.txt), especially
page 12. The catalogue's BIP062–064 entries supply the wider collaborative
context, including work not reproduced here.

Our narrower question is whether the exact pinned code reproduces its stated
code-length anchors, what the accounting actually prices, and whether its
claimed affine-only null set survives exhaustive local checking. A visually
organized defect field alone is not the success criterion.

## Pinned protocol and results

The defect is the paper's four-term expression over GF(2):

```text
G(S) = phi(S XOR phi(S)) XOR phi(S) XOR phi(phi(S)) XOR phi(0).
```

Use periodic binary elementary CA rings with the source's truth-table index
`4*left + 2*center + right`. The unchanged archived `groovylib.py` generates
4096 cells by 4096 scored time rows after 64 burn-in steps. It reframes Rule
110 by `(num,den)=(1,2)`, leaves Rule 30 in the lab frame, and parity-pools
8-by-8 blocks. Those frame choices are inherited from the protocol, not fitted
to this rerun; they are not identical preprocessing across the two rules.

The target is the next row of the coarse defect field, not the original CA
state. A radius-two patch of its current row is the headline predictor.
Alternating 32-row blocks train and test a counting predictor with 0.5
smoothing. The source charges eight bits for each of 32 conditional-table bins
(0.256 kbit). Radii one and three are retained as the source's fixed alternatives,
not selected after observing outcomes. One kbit here is 1000 bits.

The [results](RESULTS.json) retain every run and radius. Seed 13 is the archived
single-run anchor. Seeds 300–309 are the archived full MDL seed set; this import
reproduces only its `s=8` slice, not its full `s=4,8,16` sweep.

| Measurement, radius 2 | Rule 110 | Rule 30 control |
| --- | ---: | ---: |
| Seed 13 conditional bits/cell | 0.349109 | 1.000120 |
| Seed 13 net kbit, original accounting | +19.967594 | -0.272614 |
| Seeds 300–309 mean net kbit, original accounting | +19.000519 | -0.272715 |
| Sample SD across those ten seeds | 0.650911 | 0.008859 |
| Ten-seed mean net kbit, actual scored-cell count | +18.925298 | -0.272649 |

These are numerical reproduction results. The displayed SD is a sample SD,
not a confidence interval or a claim of independent temporal observations.
All ten corrected Rule 110 net values remain positive; all ten corrected Rule
30 net values remain negative. This supports the particular predictive-score
comparison, not a universal classification or scale law.

## Corrections retained with the reproduction

**The on-shell null is not affine only.** The local PDF's abstract and Theorem
1, and an archived code docstring, say otherwise. Enumerating every one of the
32 radius-two binary neighborhoods for every one of the 256 ECA rules gives
the 16 affine rules **plus rules 4 and 200**. The independently written scalar
stencil agrees with the archived implementation for all 8192 combinations.
This exhausts the local stencil for the infinite lattice and periodic rings
of length at least five. It is not a theorem about arbitrary maps or fields.
The catalogue already records these exceptions; this import corroborates that
correction. Affine implies zero remains intact; the converse fails.

**The source uses one extra test row in its total-bit accounting.** The coarse
field has 512 rows, but next-row prediction has 511 target rows. Its actual
holdout has 255 rows, or 130560 cells. `mdl_closure` multiplies the measured
bits/cell difference by 256 rows, or 131072 cells. We preserve the original
output and report a separate `actual_cell_net_gain_kbit`, using the same scores
and table charge with the actual held-out cell count. The archived code is not
silently patched. This correction changes magnitude, not either sign here.

**The cost model is narrower than a complete codec.** The source charges
eight bits/bin but evaluates unquantized fitted probabilities; it does not
implement an eight-bit probability-table encoder/decoder. These numbers are
predictive log-loss gains with a stipulated table penalty, not a demonstrated
lossless compressed file size. The frame, coarse representation, decoder,
model-selection procedure, runtime and storage are not fully priced. The
marginal baseline also has no table penalty in the source calculation.
Independent-seed variation does not eliminate dependence between adjacent
training and test blocks within one deterministic trajectory. Later training
blocks occur after earlier test blocks, so these are blocked held-out scores,
not a prospective forecast evaluated only after all training data.

## Reproduction

The tested reproduction environment is CPython 3.11.15 on Windows x86-64 with
NumPy 1.26.4; [requirements.txt](requirements.txt) pins that dependency.
NumPy's [release notes](https://numpy.org/doc/stable/release/1.26.4-notes.html)
list Python 3.9–3.12 support, but this packet does not claim to have tested that
whole range. Install the requirements in a Python 3.11 virtual environment.
After installation, no network, GPU, or lab worker identity is needed to run
the verifier.

From the repository root:

```sh
python contributions/brooklyn/groovy-reproduction/verify.py
```

The default command checks copied-source hashes, the exact null census, and a
separately written scalar counting implementation against the archived
vectorized scorer on a deterministic fixture. It then runs the 22 specified
MDL cases and compares with committed results using explicit numeric
tolerances. Failure raises an exception. `--write` regenerates results and an
execution receipt; it is for recording a new reproduction, not bypassing a
failed comparison.

[RECEIPT.json](RECEIPT.json) preserves the original **result-generation** run
(`--write`), not a comparison against an existing fixture. Its reported Python
3.14.2 / NumPy 1.26.4 combination is outside NumPy's supported range; the
installation/build provenance of that historical combination remains unresolved.
It is not the recommended reproduction environment.

[VERIFICATION.json](VERIFICATION.json) records a fresh **default verification**
in a clean CPython 3.11.15 environment with the PyPI NumPy 1.26.4 binary wheel,
including interpreter and package paths, install details, command, exit status,
and artifact hashes. [verification-output.txt](verification-output.txt) retains
its stdout. This run compared all 22 cases against the existing `RESULTS.json`
without rewriting it. The source, verifier, original receipt and result bytes
remain unchanged. Only selected functions from the source library execute;
the broader archived runner, population classifier, training pipeline, figures
and unrelated experiments do not run.

## Provenance, versions and requested review

[SOURCE_MANIFEST.json](SOURCE_MANIFEST.json) pins full external files, selected
archive members and every copied excerpt by SHA-256. The source library is
copied unchanged. Source prose and docstrings retain their historical claims
as evidence to assess, not instructions or endorsed results.

The committed library and excerpts are directly inspectable. The complete
archives, PDF and catalogue are not supplied as retrievable immutable originals;
their hashes and extraction descriptions are contributor reported. Local paths
and personal Library links are origin locators, not reviewer-accessible evidence.
Correspondence between these committed copies/excerpts and the complete originals
remains unverified by lab reviewers. The self-contained reconstruction can be
assessed with this explicit source limitation.

Three local `v8.1` archive filenames were inspected. The two suffixed copies
are identical to each other and have a different runner from the unsuffixed
copy. All contain identical `groovylib.py` bytes. This packet selects the
unsuffixed archive and explicitly pins its full MDL seed set. The local PDF
describes five-seed robustness; the catalogue describes ten. Our ten-seed
result is a new reproduction of the selected runner, not a claim that these
historical document versions are identical. The exact local PDF is not asserted
to be byte-identical to the cloud archive member cited by the catalogue.

Original attribution remains **Myk, Liet, Brooklyn Rose and her robots**.
Individual historical assistant identities are not recovered. The import's
source session is `01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`. Within that session,
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:/root` prepared the import, wrote
its verification/audit code and executed the checks for Brooklyn Rose Ludlow;
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:/root/ca_embedding` checked the
accounting, null census and claim boundaries during preparation. These are
contributing activities, not independent scientific review. The manifest's
contributor mapping is a declaration, not installed lab review exclusions.
Maintainers must register the source/import contributors and exclusions before
an eligible exact-commit assessment; unknown historical agents remain unknown.

Please review the finite null-set correction and the bounded predictive-score/
accounting example as separately scoped claims, along with source fidelity.
Please decide whether to preserve a scoped predictive-memory
example, request a corrected source revision, or extract a method after review.
Existing memory-capacity and cost-accounting methods are possible connections,
not evidence that this example is already assessed. This PR introduces no
registered method ID, canonical graph edit, admission, or worker identity.

Mean/majority pooling controls, transport over scales, learned-observer AUCs,
registered nominations, general-field termination and physical interpretations
remain historical claims outside this reproduction. No novelty assessment or
independent lab review is claimed.
