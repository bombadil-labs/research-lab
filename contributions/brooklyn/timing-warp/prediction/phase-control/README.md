# Phase refinement against a pitch-only timing control

Brooklyn's originating aim is a structured timing denoiser. This follow-up asks a narrower predictive question: does a training-only raw-pitch/nominal-phase correction beat a raw-pitch-only correction on other deterministically selected drummer recordings? **The result is mixed:** five improve and three worsen. The unweighted mean of the eight relative MSE gains is approximately **5.0829397102%**; this is not universal benefit or a population estimate.

This is external contributor preparation, not admitted lab research or independent lab assessment. It preserves the earlier [single-record comparison](../README.md) and [shared-warp feasibility claim](../../MODEL.md) as separate results.

## Frozen inputs and comparison

The byte-preserved [protocol](protocol.json) predates these scores. Exclude drummer1, whose recording was used in the pilot. For each other drummer, filter metadata to train, beat, 4/4, non-eval session, positive BPM and sufficient declared duration; select the first eligible filename lexicographically. The exact rational duration rule and all nine drummer IDs remain in [selection.json](selection.json). Drummer4 has no eligible metadata row; eight files were selected and all eight passed actual MIDI eligibility. No failed selection was replaced or omitted. The archive and metadata had already been available; this is a deterministic convenience cohort from the same dataset.

Each recording is fit independently. Given the supplied MIDI clock and tick-zero origin, assign the nearest sixteenth slot `q=(2*tick+119)//240`, with half ties lower. Train on `q=0..255` and test on `q=256..511`. Keep every positive-velocity note-on, including collisions. Freeze these models after training:

- **A:** event-weighted affine OLS timestamp `a+b*(q/4)`.
- **P:** A plus the mean training residual for the raw pitch, if present in at least four distinct training bars; otherwise zero.
- **J:** A plus the mean residual for `(raw pitch, q mod 16)`, if supported by at least four training bars; otherwise fall back to P.

The primary per-record gain is `(MSE_P-MSE_J)/MSE_P`, using event-weighted error within each record. The cohort summary gives each selected record equal weight, not each event. All calculations except displayed square roots/decimal summaries use exact fractions. Protocol, selection, code and output pins, exact per-record A/P/J scores and coverage are in [summary.json](summary.json).

| Drummer | Train events | Test events | J versus P relative MSE gain (approx.) |
| --- | ---: | ---: | ---: |
| drummer10 | 248 | 324 | 5.23470727% |
| drummer2 | 266 | 214 | -7.29364579% |
| drummer3 | 218 | 212 | -3.24130712% |
| drummer4 | — | — | No eligible metadata row |
| drummer5 | 313 | 353 | 1.83514896% |
| drummer6 | 343 | 357 | 7.70995139% |
| drummer7 | 191 | 190 | 8.08166669% |
| drummer8 | 438 | 437 | 28.73312071% |
| drummer9 | 292 | 317 | -0.39612442% |

The separate source calculation and comparison pass for all 2,309 training events, 2,404 test events, fitted means/support, predictions, losses, coverage, collisions, cutoff flags and 128 per-bar scores. Synthetic recovery, fallback, exact slot boundaries and altered-future-target controls also pass. These are same-team preparation checks, not a determination of lab reviewer independence.

## Reproduce without committing the archive or eight MIDI files

Obtain the official [Groove MIDI v1.0.0 MIDI-only archive](https://storage.googleapis.com/magentadata/datasets/groove/groove-v1.0.0-midionly.zip), SHA256 `651cbc524ffb891be1a3e46d89dc82a1cecb09a57c748c7b45b844c4841dcc1e`. The scripts require an explicitly supplied local archive and verify its hash. With Python and `mido==1.3.3`, run from this directory, replacing the example archive path:

```text
python extract_selected.py --archive /path/to/groove-v1.0.0-midionly.zip
python run.py --archive /path/to/groove-v1.0.0-midionly.zip
python independent.py --archive /path/to/groove-v1.0.0-midionly.zip
python compare.py
```

Use normal Python mode: the independent calculation and comparison explicitly reject `-O`. Extraction verifies the frozen selection and each member hash, writing only the eight selected MIDI files. `independent.py` separately recomputes metadata selection from the archive, and does not import the producer. `compare.py` checks its output against the producer. Extracted files and generated `results.json`, `independent.json`, `verification.json` are ignored. The producer refuses to overwrite an existing result; preserve or move it before rerunning. The reproduced scientific fields match the original exactly; script hashes and dependent output hashes change with portable packaging. Byte hashes may also vary with generated-output newline conventions.

The original selector is retained byte-identically as `select_cohort.py` for provenance. It was originally executed under the name `select.py`; its embedded workspace path is historical, and it is **not** the portable entry point. Public extraction uses the frozen selection, and the independent calculation rechecks its ranking. Protocol and selection bytes are unchanged, including historical archive-path provenance. A scoped Git attribute preserves the frozen selection's original CRLF bytes across checkout; other text uses LF. The producer's only changes are explicit archive-path plumbing, referring to the renamed selector and removing the obsolete `select.py` import-shadow workaround; the independent calculation changes only archive-path plumbing. Original executed-producer hash is retained in the summary; no model logic changed.

## Limits and next deciding check

The result isolates predictive value of this fitted phase-conditioned refinement relative to this pitch-only comparator. It does not identify causal groove, true instrument delay or clean intent. Three negative records remain part of the result; a fixed 16-bar template can fail under nonstationary phrasing. Models were trained separately within each performance: this is not transfer of a drummer1 model to others. No iid-event or independent-bar inference, confidence interval, representative sampling, audio quality or perceptual claim follows. There is no new algorithm or frontier-mathematics theorem transfer.

Clock, origin and event correspondence are supplied from observed MIDI ticks. The task predicts timestamps of observed events; it does not predict occurrence/pitch or autonomously infer meter, phase or correspondence. The next consequential gate is an independently specified correspondence/observation control or genuinely new data under a frozen contract, not a larger unchanged parameter sweep. Please review the exact frozen comparison and its information boundary before integration.

## Attribution

Data: [Groove MIDI Dataset](https://magenta.tensorflow.org/datasets/groove), Google LLC, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); Jon Gillick, Adam Roberts, Jesse Engel, Douglas Eck and David Bamman, [*Learning to Groove with Inverse Sequence Transformations*, ICML 2019](https://proceedings.mlr.press/v97/gillick19a.html). Selected source member names and byte hashes are in `selection.json`; extraction renames copies without changing bytes. No audio or private source document is included.

Brooklyn supplied the original research aim. In source session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` froze the protocol, selected the cohort and implemented the independent source calculation and comparison; `/root/derivative_audit` implemented the producer using the earlier prediction helpers; `/root/codec_design_review` reviewed protocol/source fit and actual code/outcomes and previously recovered the dataset; `/root/continuation` packaged the portable paths, extraction and documentation and reproduced the outputs. These are contributor-declared roles. Maintainers retain admission, registration and reviewer-eligibility decisions.
