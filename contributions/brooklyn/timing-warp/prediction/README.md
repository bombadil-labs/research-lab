# Timestamp prediction under supplied clock and correspondence

This is a separate bounded follow-up to Brooklyn's structured timing-denoiser aim: can a simple learned timing template improve prediction of observed timestamps over tempo alone? It does not extend the shared-warp theorem or treat the performance as clean intent. This external preparation has no lab admission or independent lab assessment.

## Frozen comparison and outcome

The byte-pinned [protocol.json](protocol.json) was fixed before inspecting these prediction scores. The recording had already been selected, its metadata read, and its first eight seconds used in the previous feasibility study; this is not untouched data or independent external validation.

Use the supplied 480-PPQ MIDI clock and origin zero. For tick `t`, assign sixteenth-note slot `q=(2*t+119)//240`, with exact half ties toward the earlier slot. Train on `q=0..255`; test on `q=256..511`. All training timestamps precede all test timestamps. Fit event-weighted ordinary least squares `a+b*(q/4)` to training timestamps only. Add a training-residual mean keyed by raw MIDI pitch and `q mod 16`, but only for classes occurring in at least four distinct training bars; otherwise use zero offset. Keep all note-ons, including collisions. Freeze both predictors for the test segment.

| Quantity | Affine baseline | Baseline plus pitch/phase template |
| --- | ---: | ---: |
| Training events | 426 | 426 |
| Test events | 419 | 419 |
| Test timing RMSE (ms, approximate) | 25.40551045 | 23.66445591 |
| Relative test MSE reduction | — | 13.23647% |

There are 50 training pitch/phase classes; 28 meet the support rule. Of 419 test events, 277 use a supported offset and 142 use the baseline fallback. MSE improves in 14 of 16 test bars but worsens in zero-based bars 22 and 31; these bars are descriptive subdivisions, not independent replicates. Exact Fraction MSE/MAE, coverage, controls and file hashes are in [summary.json](summary.json). RMSE is a decimal square-root display, not an exact rational value. The separately implemented verifier recomputes source ticks, centered-covariance OLS, class means, every test prediction, 16 per-bar scores and collision groups without importing the runner. Neither predictor produces a scored timestamp at or before the information cutoff. Synthetic affine/template recovery, slot ties, fallback and altered-future-target controls pass; the latter preserves the supplied correspondence and is not a test of autonomous beat tracking.

## Reproduce

From this directory, use Python with `mido==1.3.3` (supplied runs used Python 3.14.2), without `-O` because the verifier uses assertions:

```text
python run.py
python verify.py
```

These write ignored `results.json` and `verification.json`. The runner refuses to overwrite an existing result; preserve or move a previous local output before another run. The full event-level output is generated rather than committed.

The protocol remains byte-identical, SHA256 `2d8dd5adfe67ab6f43ec17678353ef466899b141831eaf21169112d956bc26b5`. Its source path records the original preparation layout. Public scripts resolve `../data/selected-performance.mid` instead and require the same source hash. Source-path constants were adapted and the verifier now explicitly rejects `python -O`; no numerical logic changed. Packaged outputs match every original scientific field exactly. Differences are script hashes and the dependent verification/result hashes; output newlines may also affect byte hashes on another platform.

## Interpretation, source and requested check

This is one reused performance and one fixed descriptive temporal holdout. No iid-event inference, population generalization or perceptual conclusion follows. The phase annotation is supplied from observed MIDI ticks: no autonomous occurrence prediction, event correspondence, rhythm transcription, meter or phase recovery is established. Raw pitch/phase offsets cannot distinguish musical phase effects from instrument-specific delay, articulation, annotation conventions or other causes. There is no audio rendering, clean-intent recovery, learned deep model, novel algorithm or OpenAI/Anthropic theorem transfer. The improvement motivates checking whether this simple predictor remains useful under independently specified data and correspondence; it does not prove the full denoising conjecture.

The unchanged source is the [Groove MIDI Dataset](https://magenta.tensorflow.org/datasets/groove), Google LLC, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); Jon Gillick, Adam Roberts, Jesse Engel, Douglas Eck and David Bamman, [*Learning to Groove with Inverse Sequence Transformations*, ICML 2019](https://proceedings.mlr.press/v97/gillick19a.html). Its source filename, license and byte hash remain in [the selection receipt](../data/selection-receipt.json). No additional recording or private source document is included.

Brooklyn supplied the originating aim. Within source session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` froze the prediction protocol and implemented the separate arithmetic verifier; `/root/derivative_audit` implemented the producer `run.py`; `/root/codec_design_review` recovered the dataset and reviewed the protocol, source fit, method, code and outcomes as preparation QA; `/root/continuation` adapted the source paths, reproduced the packaged comparison and checked equality to the original scientific output. These are declared contributor roles, not lab identities or a finding of reviewer independence. Please check the fixed split, supplied-information boundary, exact computation and interpretation before any lab integration.
