# Causal recent-level adaptation: mixed results

The recent-history correction improved the two-seed recording mean over the unchanged STATIC model on **five of nine available recordings**, and worsened it on four. It also beat leaving timestamps unchanged on five recordings and lost on four. **The prespecified complete-cohort aggregate is withheld:** drummer4 had no remaining eligible recording after prior studies were excluded. No replacement or aggregate over survivors was substituted.

The largest improvement over STATIC illustrates the limitation: on drummer2, RECENT reduced relative MSE by **51.491%**, yet still increased relative MSE by **52.501% versus identity**. This is a partial repair of a poor prediction, not successful denoising on that recording. The results do not establish general efficacy or identify tempo drift as the cause of the previous failure.

Brooklyn's larger question is structured timing correction that preserves intended groove. This experiment asks the narrower question whether recent observed timing can repair a stale model's common timing offset. It follows the [negative stationary result](../observed-correction/README.md) and its saved-output failure analysis. It is observed-event annotation correction, not next-event forecasting or audio processing.

## Frozen comparison and data separation

The [machine-readable protocol](protocol.json) was fixed and reviewed before selection or timing outcomes. A [hashed exclusion ledger](exclusions.json) contains all19 members identified in the prior local pilot, phase-control, prediction/development and observed-correction studies. It is a bounded workspace record, not a claim about every external historical data access. Metadata-only lexicographic selection then chose nine further recordings, one per available drummer; [frozen-selection.json](frozen-selection.json) retains the missing drummer and exact source hashes. These are new recordings within a known archive and known drummers.

Two fixed jitter seeds add uniform integer noise from -10,000 through +10,000 microseconds. The unchanged prior model fits observed timestamp/pitch pairs in `[0,16)` seconds. Both arms score observed events in `[16,32)` and share its fitted clock, slot rule, residual groups, means, variances and gains. Known injected variance and a16-slot template remain explicit side information. Tempo maps, source identities and clean targets are evaluator-only.

STATIC keeps its prediction unchanged. At seconds16,20,24,28, RECENT computes the mean eligible residual in the preceding eight seconds of raw observations, subtracts the corresponding fixed training calibration mean, and adds gain times that offset to STATIC. Fewer than16 eligible recent observations causes zero offset. The current event, future events and corrected outputs never enter an update; this adds no deliberate lookahead. This is a causal rule, not a measured live latency claim.

The clean control starts from the same noisy training history and then feeds pristine timestamps from16 seconds onward. It is a stitched diagnostic stream, not a separate untouched take. Evaluator identity accounting preserves duplicates, omissions and extras rather than secretly correcting them using source IDs. Clean-input MSE and movement remain separate outcomes, without an invented utility tradeoff or pointwise safety guarantee.

## Per-recording results

Each entry averages the two seed-specific relative MSE improvements. Positive values mean lower error than the named comparator; they are not pooled-event ratios.

| Drummer | RECENT vs STATIC | RECENT vs identity |
|---|---:|---:|
|1|−3.528%|+12.689%|
|10|+1.151%|−22.431%|
|2|+51.491%|−52.501%|
|3|+1.913%|+7.005%|
|4|No eligible recording|No eligible recording|
|5|−0.324%|−5.587%|
|6|−0.593%|−4.391%|
|7|+6.208%|+0.734%|
|8|+0.065%|+7.275%|
|9|−0.414%|+5.762%|

All18 selected recording/seed cases completed. Completion means the protocol ran, not that the model succeeded. [summary.json](summary.json) retains every case's raw MSE/MAE, gains, update logs, clean damage, coverage and diagnostic statuses. No parameters were retuned and no case was excluded after outcomes. All nine recordings are now development data for any later model change.

Both fitted arms have positive clean-control error in every case, while
identity has zero. Maximum clean-input movement is47.411 ms for STATIC and
24.850 ms for RECENT. These timestamp movements do not establish audible harm
or acceptable musical distortion. Across the two seeds, the receipts contain
2,067 training,2,279 noisy-test and2,278 clean-control event appearances; they
are not independent samples. The stitched stream has no duplicated source
identity, one omitted pristine identity and no extra identity.

A finite diagnostic bank also tries half/double the primary fitted period when within the original period range, using training-only initialization. Successful branches retain their predictions and disagreement; invalid branches remain reported. The primary model is never replaced using these outcomes. Equal final period and equal complete model are distinct flags. This bank does not enumerate all compatible rhythms, and its prediction ranges are not calibrated uncertainty intervals.

The36 alternate attempts contain17 successes,18 out-of-range initial periods
and one final-period STOP. Maximum RECENT disagreement across retained branches
is68.562 ms on noisy inputs. This is a sensitivity observation, not a reason to
select a favorable branch after inspecting target timestamps.

## Reproduction and evidence limits

Use Python and `mido` (supplied run: Python3.14.2, mido1.3.3), and the [official Groove MIDI v1.0.0 archive](https://storage.googleapis.com/magentadata/datasets/groove/groove-v1.0.0-midionly.zip), SHA256 `651cbc524ffb891be1a3e46d89dc82a1cecb09a57c748c7b45b844c4841dcc1e`.

```text
python run.py --self-test
python run.py --select --archive /path/to/groove-v1.0.0-midionly.zip
python run.py --run --archive /path/to/groove-v1.0.0-midionly.zip
python verify.py --archive /path/to/groove-v1.0.0-midionly.zip
```

The producer imports the exact pinned sibling `observed-correction/run.py`; it does not modify or refit that algorithm beyond the declared initial training fit. Selection, results and verification outputs are generated locally and excluded from version control. Selection precedes parsing/scoring and generated receipts refuse overwrite. The committed frozen selection and summary identify the supplied run. Archive bytes and full event reports are not included.

The new verifier reuses the separately written prior MIDI/static verifier and checks the causal update and alias additions without importing the new producer. Its scope and actual execution receipt are recorded in [verification-summary.json](verification-summary.json). It checks fits from the saved primary search candidate; it does not independently enumerate every real-data period-search winner. No new iid significance, population, perceptual or formal proof-assistant claim follows.

Data: Google LLC, Groove MIDI Dataset, CC BY4.0, Gillick et al., ICML2019. Brooklyn Rose Ludlow supplied the agenda. In preparation session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root/codec_design_review` proposed the recent-level comparison and supplied the separate verifier; `/root/continuation` reconstructed exclusions and checked repository state; `/root/derivative_audit` reviewed the pre-outcome contract and outcome interpretation; `/root` froze and implemented the comparison, executed it, and prepared publication. Earlier producer/verifier and data credits remain in the sibling packet. This is same-team external preparation awaiting the lab's independent assessment.
