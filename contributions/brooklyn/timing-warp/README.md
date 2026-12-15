# Can one shared time warp represent the correction labels?

External contributor preparation, not an admitted lab experiment or independent lab assessment.

Numerical follow-up: [certified recurrence convolutions](prediction/recurrence-convolution/README.md)
passes all ten frozen synthetic cases at total score error 0.01, with exact
constant-window and conservative tie handling. The integer-packing batch
takes about 1.47--1.94 times as long as direct evaluation on the fully nonconstant cases;
certification succeeded, practical acceleration remains unestablished.

Construction follow-up: [batching recurrence moments](prediction/RECURRENCE-BATCHING.md)
uses positive separable weight approximations and ordinary convolutions.
A multiplicative-weight bound controls centered correlation error even for
spiky inputs and small nonzero variances in exact arithmetic. The recent
convolution result gives a conditional circuit-count consequence. The numerical
follow-up above realizes the error accounting; practical speed remains open.

Implementation check: [scalar recurrence search](prediction/recurrence-search/README.md)
passes ten fixed enclosure comparisons, skipping 63 of 128 lags only on the
loose-tolerance ramp. A written obstruction shows why the current certificate
cannot skip non-singleton integer cells for binary inputs. General acceleration
remains open; code, negative cases and the precision correction are included.

Analytic construction: [certified recurrence-lag evaluation](prediction/RECURRENCE-LAG-CERTIFICATE.md)
bounds a finite causal recurrence field between evaluated lags, including its
lag-dependent weights and centered normalization. The resulting adaptive
search preserves narrow returns within a declared error and can fall back to
exhaustive evaluation. This is author-checked mathematics for an explicit
operator, not a reproduction of the historical hierarchy or a measured speedup;
independent review is requested.

Analytic construction: [certified retuning of harmonic memory](prediction/HARMONIC-MEMORY.md)
uses event-age moments to reevaluate past harmonic evidence at changed candidate
frequencies, with exact causal updates and deterministic approximation bounds.
A finite comparison rule retains every exact score maximizer. This is a
computational component for the adaptive-rhythm question, not a proven clock
tracker, denoiser, speedup or new empirical result; independent review is requested.

Analytic follow-up: [rational rhythm resolution and confidence sets](prediction/RATIONAL-RESOLUTION.md)
states when a fourth-root denominator law is valid and gives a sequential rule
that retains unresolved alternatives. Its known-clock, independent-noise and
bounded-denominator assumptions are explicit; it is not a new data experiment.

Latest experiment: [causal recent-history adaptation](prediction/recent-adaptation/README.md)
improves over its matched STATIC model on five of nine further recordings and
worsens four. The prespecified complete-cohort aggregate is withheld because
one drummer has no remaining eligible recording. Both fitted arms change clean
inputs; a large repair can still lose to identity. This is a mixed annotation
result, not an established timing denoiser or perceptual benefit.

Earlier [observed-event correction without supplied phase](prediction/observed-correction/README.md) increased the prespecified mean relative timing MSE by 48.41816% on ten newly selected recordings: three recording means improved and seven worsened. The specified privileged-correspondence reference also worsened its aggregate. Both changed untouched performed timestamps. This is a negative result for the frozen annotation estimator, not a general failure of timing denoising or a perceptual result.

Earlier control: [phase refinement versus pitch-only timing on eight other recordings](prediction/phase-control/README.md) gives five improvements and three deteriorations, with a descriptive 5.08294% mean relative MSE gain. Supplied clock/correspondence and within-record fitting remain explicit; no universal or perceptual benefit is claimed. Its task, comparator and cohort differ from the new correction experiment.

Follow-up: [observed-timestamp prediction with supplied clock and phase](prediction/README.md) tests a training-only raw-pitch/phase template against a frozen affine-tempo baseline. It is separate from the exact shared-warp feasibility claim below.

Brooklyn's original aim was a "structured timing denoiser": learned timing correction that preserves structured groove, layer offsets and rubato, using synthetic timing corruption for training. That aim is contributor-reported historical provenance; the original chat is not supplied here. **One shared scalar input-to-output time map** is our narrower modeling choice, not a requirement attributed to Brooklyn.

The representative claim is exact: finite timestamp target intervals admit a continuous piecewise-linear shared warp with slopes in `[ell, u]`, `0 < ell <= u`, precisely when the interval recurrence in [MODEL.md](MODEL.md) remains nonempty. The supplied rational checker returns either a warp witness or an original-constraint contradiction. Independent event jitter can create labels outside this output class; training a stronger model within the same class cannot remove that representability failure. This is elementary interval feasibility, not a novelty claim.

## Frozen recorded-MIDI example

One deterministically selected Groove MIDI Dataset performance supplies 79 positive-velocity note-on timestamps in the inclusive first eight seconds. These performed times are targets, not claims of optimal groove. We apply synthetic corruptions, with 16 fixed seeds per arm, fixed endpoints `0 -> 0`, `8 -> 8`, output slopes `[1/2, 2]`, and the exact protocol in [protocol.json](protocol.json). Selection was frozen separately in [the selection protocol](timing-gmd-selection-protocol-20261213.md).

| Target interval halfwidth | Common-map corruption: feasible / 16 | Independent-event corruption: feasible / 16 |
| --- | ---: | ---: |
| 0 ms | 16 | 0 |
| 2 ms | 16 | 0 |
| 5 ms | 16 | 2 |
| 10 ms | 16 | 16 |

All 82 accepted cases have checked rational witnesses; all 46 rejected cases have directly checked pairs of original constraints. The common-map arm has a representable inverse by construction. At 10 ms the identity map is a predetermined control for both arms. Counts are a finite annotation audit, not population failure rates, a trained-model benchmark, an audio experiment, or perceptual evidence. No source stems or rendered audio are supplied; MIDI pitches denote articulations, not independent stems. This does not settle the original timing-correction research question.

## Observed-timestamp prediction follow-up

On the same reused recording, a frozen protocol fits the first 16 annotated bars (426 events) and evaluates the next 16 (419 events). Adding training-only mean residuals by raw pitch and supplied sixteenth-note phase reduces event-weighted held-out timing MSE by approximately 13.23647% against the same frozen affine baseline. This predicts timestamps conditional on observed events and supplied correspondence; it neither predicts which events occur nor infers their phase. It does not attribute offsets to phase rather than instrument delay, establish generalization or perceptual benefit, or introduce a new algorithm. The [prediction packet](prediction/README.md) preserves exact scores, controls and limitations.

## Reproduce

From this directory, use Python with `mido==1.3.3` installed (the supplied run used Python 3.14.2). Run without `-O`, because the unchanged checker and runner use assertions for verification:

```text
python timing_warp_audit.py --self-test
python run_timing_gmd_audit.py
```

The first command needs only the standard library and checks eight examples, 125 cases against an exact vertex-enumeration oracle, three corrupted certificates and seven invalid inputs. The second parses the supplied MIDI, verifies its hash, and writes ignored `data/augmentation-results.json` with all inputs, witnesses and contradiction pairs. [results-summary.json](results-summary.json) retains compact counts and source/code pins, not the million-byte generated report. Its generated-report hash records this supplied run; differing newline conventions can change output bytes without changing the parsed scientific content. No archive download is required.

Please check the recurrence and certificates, reproduce the frozen counts, and assess whether a shared warp is the appropriate output restriction for the originating question. A per-layer correction model is a different question. Maintainers retain registration and reviewer-eligibility decisions.

## Data, source and contributors

The byte-identical 8,484-byte MIDI is redistributed from the [Groove MIDI Dataset](https://magenta.tensorflow.org/datasets/groove), Google LLC, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite Jon Gillick, Adam Roberts, Jesse Engel, Douglas Eck and David Bamman, [*Learning to Groove with Inverse Sequence Transformations*, ICML 2019](https://proceedings.mlr.press/v97/gillick19a.html). Original filename: `drummer1/session1/100_neworleans-secondline_94_beat_4-4.mid`. We renamed the copy `selected-performance.mid` without changing its bytes; corruptions are generated separately. The distributed dataset already normalizes MIDI tracks/channels. The archive URL/hash, source filename, license and selection metadata remain in [data/selection-receipt.json](data/selection-receipt.json). Local executable/module paths were removed; the original metadata CSV and archive are not included, so independently checking the selection ranking requires those upstream inputs.

Brooklyn supplied the original aim. Within source session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` set the protocol, implemented the runner and coordinated import; `/root/derivative_audit` derived the recurrence, implemented the checker and checked saved result arithmetic; `/root/codec_design_review` recovered primary sources, selected the public MIDI and provided preparation QA; `/root/continuation` packaged the files and reproduced the portable layout. These are contributor declarations, not lab identities or a determination of reviewer independence. The core checker is unchanged; the runner differs only in input-path layout. The frozen protocols retain their original bytes.
