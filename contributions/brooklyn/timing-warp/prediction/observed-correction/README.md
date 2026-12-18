# Observed timestamp correction: a negative baseline result

The frozen inferred-clock correction produced a **48.418% mean relative increase in squared timestamp error** on this convenience cohort: **3 recordings improved and 7 worsened**. The privileged pristine-slot reference also worsened error, by **39.004%**. On untouched input, the inferred arm moved an event by as much as **59.061 ms** (privileged: **62.101 ms**). These are descriptive results of the supplied external run; separate saved-output arithmetic checking passed on both the original and portable executions.

Brooklyn's larger question is structured timing denoising while preserving intended timing. This experiment asks whether one fixed periodic shrinkage estimator corrects observed, synthetically jittered MIDI timestamps when it estimates its clock from those timestamps. It supplies a negative result for this candidate, not a refutation of timing inference.

The [saved-output failure analysis](FAILURE-ANALYSIS.md) decomposes the excess error and specifies what clipping and a stronger interval-based abstention rule would actually guarantee. It fits no new model and leaves all original outcomes unchanged.

A separate [causal recent-history comparison](../recent-adaptation/README.md)
now tests one scalar-offset adaptation on nine further recordings. Five
recording means improve over its matched STATIC arm and four worsen; the
prespecified complete-cohort aggregate is withheld because one drummer has no
remaining eligible recording. That cohort and comparison do not revise the
negative result reported here.

Ten Groove MIDI recordings were selected by metadata before scores, excluding previously selected recordings. Each received two fixed pseudorandom jitter sequences, uniformly drawn in integer microseconds from -10,000 through +10,000. Training uses corrupted timestamps in `[0,16)` seconds; scoring uses those in `[16,32)`. The ordinary model receives only timestamp/pitch pairs. Its fixed period search, one slot reassignment and training-only residual groups are specified in [protocol.md](protocol.md). A separate reference receives pristine MIDI slots; its advantage includes correspondence as well as clock information. Known corruption variance and a 16-slot template remain explicit side information.

The primary statistic averages two relative MSE improvements within each recording, then weights recordings equally. Negative values mean worse than leaving timestamps unchanged. All 20 recording/seed cases completed; `PASS` means protocol/eligibility completion, not improvement.

| Recording | Mean inferred improvement |
|---|---:|
| drummer1 | +7.307% |
| drummer10 | -2.612% |
| drummer2 | -351.328% |
| drummer3 | +7.258% |
| drummer4 | +2.737% |
| drummer5 | -7.203% |
| drummer6 | -8.433% |
| drummer7 | -62.669% |
| drummer8 | -10.698% |
| drummer9 | -58.541% |

[summary.json](summary.json) preserves per-recording/seed raw MSE/MAE, clock estimates, relative improvements, clean-control losses and counts. Clean damage is separate, without an invented utility tradeoff. Some clean-control source events can also occur in corrupted training because membership uses different timestamps; their IDs/counts are retained. No parameters were retuned after this result.

## Reproduce the supplied experiment

Use Python and `mido` (original run: Python 3.14.2, mido 1.3.3). Obtain the [official Groove MIDI v1.0.0 MIDI archive](https://storage.googleapis.com/magentadata/datasets/groove/groove-v1.0.0-midionly.zip). Required SHA256: `651cbc524ffb891be1a3e46d89dc82a1cecb09a57c748c7b45b844c4841dcc1e`. The producer reads and verifies `groove/info.csv` inside it. No archive or full event report is included here.

From this directory:

```text
python run.py --self-test
python run.py --select --archive /path/to/groove-v1.0.0-midionly.zip
python run.py --run --archive /path/to/groove-v1.0.0-midionly.zip
python independent.py --archive /path/to/groove-v1.0.0-midionly.zip
```

Selection precedes scoring. Generated `selection.json`, `results.json` and `verification.json` are ignored and refuse overwrites. Compare selected records, member hashes, exclusions and metadata with [frozen-selection.json](frozen-selection.json), which preserves original execution provenance byte for byte. Portable code and pilot-receipt hashes intentionally differ. The generated full report retains source-index/tick/clean-time identities only in evaluator records, observed inputs, training slot labels, group tables, predictions and scores, enabling separate arithmetic checking. See [PROVENANCE.md](PROVENANCE.md).

The standard-library verifier independently parses the MIDI bytes and recomputes source selection, exact tick times and jitter, all window memberships, both clock fits from the saved search candidate, group statistics, every prediction and metric, and clean-training overlap. It checked 3,047 training, 3,131 corrupt-test and 3,132 clean-control event appearances across 20 cases; exactly one clean-control event also occurred in corrupted training. [verification-summary.json](verification-summary.json) records hashes, counts, tolerances and the reproduced macro. It does not exhaustively re-enumerate every real-data period-search winner; the saved candidate's concentration and both subsequent OLS fits are checked. Checks use explicit exceptions and remain enabled under Python optimization.

## Scope and attribution

This is annotation correction after observing an event, not autonomous next-event prediction, a common monotone time warp, waveform rendering, recovered intent or a perceptual test. These are new files, not necessarily unseen drummers. Synthetic jitter is not a validated model of performance error. The convenience cohort and two pseudorandom seeds support no population or generalization claim. Ordinary floating-point calculations are not interval certificates.

Data: Google LLC, [Groove MIDI Dataset](https://magenta.tensorflow.org/datasets/groove), CC BY 4.0; Gillick et al., ICML 2019. Brooklyn supplied the question. All assistant names here are qualified by source session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`: `/root` fixed the protocol, reviewed the producer and executed the original and portable runs; `/root/derivative_audit` implemented and ported the producer; `/root/codec_design_review` reviewed the protocol and information boundary; `/root/continuation` implemented, ported and executed the separate saved-output arithmetic checker. These collaborating assistant roles are not independent human scientific review or admitted lab validation. This packet proposes preservation and checking of the negative result.
