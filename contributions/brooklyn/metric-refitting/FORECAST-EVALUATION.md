# A frozen next-event test exposes model and scoring limits

The exact constant-clock model completed all 30 planned cases from ten new
Groove MIDI recordings, but its sets covered only **2 of the 12 observed next
events**. Eighteen cases had no retained event within the horizon; every one
received a nonempty forecast. A lower aggregate point loss therefore does not
establish useful musical prediction. This is a descriptive annotation study,
not a population estimate, audio experiment or independent review.

## Frozen question and evidence

The [unchanged protocol](FORECAST-PROTOCOL.md) was written before the
[metadata-only selection](forecast-selection.json), which was frozen at
2026-12-16 13:54:19 UTC. The evaluation implementation was frozen at 14:28:03
UTC, before any selected MIDI payload was opened. The single run finished in
12.20 seconds. No member, parameter, cutoff, budget or scoring change followed
inspection of outcomes. The [complete saved output](forecast-evaluation.json)
includes every source hash, exact retained timestamp, input, forecast interval,
endpoint flag, target, loss, status and per-record aggregate, including failures.

The source model is commit `1a053d511885ac6aac4a24ed601dc5f2eb29f56e`:
`future_events.py` with SHA256
`3671149b8db44328a86536fe510079bcd318494bfd4a7420eb1e95e58ff32633`
and `latent_clock.py` with SHA256
`95129a760321d83bc36a8780b115a2ffb06ee477c0cf3d2bbc2383046a2e569e`.
The protocol SHA256 is
`417730155f5a320722ac4c71b6ee3c3b4f78d5f515a20de50c463911fbef8016`;
selection SHA256 is
`c3e51e6c6bb0aebdba30c0eb582dbe321f1da61879c9f1eda21b89c60462871b`;
output SHA256 is
`ef46560c29614a5847b8a5d4c03c19603562eda82d134eb2befbcf39b8de582e`.
The full frozen harness and controls are retained in the preparer's workspace;
the public protocol and exact inputs/outputs specify the check without needing
that harness. Historical workspace filenames in the unchanged protocol map to
the three linked public artifacts above.

Only positive raw-pitch-42 onsets are retained. Pitches 22 and 44 are not merged
into 42; absence of pitch 42 does not mean the drummer or hi-hat was silent.
Both arms receive only timestamps from the preceding two seconds at cutoffs
2, 6 and 10 seconds. The model uses all 26 nonzero binary words of lengths
1 through 4, period in [3/40,3/10], jitter 1/50 second, one prefix omission,
zero extras and one future omission. It has a 100000-node and 30-second cap.
The simple baseline extrapolates the last gap, or abstains with fewer than
two observations. No other baseline was tested.

Horizon H=61/25 seconds is fixed. The target is the next retained event lag,
or H if no event occurs through H, with a separate censor flag. Loss is
absolute lag error divided by H; no prediction costs 1. Each recording has
equal weight after averaging its three cases. This explicitly chosen utility
can reward guessing over abstention. A horizon-coded target is not an event.

## Outcomes, including negative cases

| Quantity | Result |
| --- | --- |
| Selected / successfully loaded recordings | 10 / 10 |
| Complete nonempty / complete empty forecasts | 25 / 5 |
| Incomplete / timeout / algorithm error | 0 / 0 / 0 |
| Observed / right-censored targets | 12 / 18 |
| Coverage among observed targets | 2 / 12 |
| Coverage among nonempty forecasts with observed targets | 2 / 7 |
| Coverage among all nonempty forecasts / all cases | 2 / 25; 2 / 30 |
| Baseline abstentions | 23 / 30 |
| Exact-model macro loss | 0.629073 |
| Last-gap macro loss | 0.840468 |
| Baseline minus exact-model macro loss | 0.211395 |

All eighteen censored cases have empty prefixes. Their baseline loss is 1;
the model predicts lag 0.82 and incurs loss 81/122, despite no event occurring.
These cases account for over 95% of the aggregate improvement. The model's
coverage fails on all of them. Among the twelve observed targets the losses
are 0.576780 versus 0.601170. These latter figures are diagnostics on the
realized subset, not a replacement for the frozen primary comparison.
Only two cases allow both arms to predict; their average losses are 0.119346
versus 0.059396. That small conditional subset supports no general comparison.

The five infeasible prefixes occur for drummer1 at cutoffs 6 and 10, drummer6
at 6 and 10, and drummer7 at 6. They remain scored at loss 1. The two covered
targets are drummer6 at cutoff 2 and drummer7 at 10. Every other case misses
the actual event or has no event through H. Exact case detail is in the JSON.

For the 25 nonempty forecasts, union length ranges from 0.177207 to 2.137545
seconds (median 1.14), and span from 0.383726 to 2.137545 seconds (median 1.64).
There are one or two connected components. Per-case time including process
overhead ranges from 0.338 to 0.483 seconds (median 0.383); nodes range from
728 to 2241. No real-time implementation or hardware-independent speed claim
follows. Computation was not the binding limit in this cohort.

## Verification and consequence

Before source inspection, twelve synthetic controls passed, a separately
written evaluator rejected seven deliberately corrupted cases, and a synthetic
worker control completed with nonempty forecasts. After the run, that separate
evaluator reloaded the raw MIDI members and recomputed all 30 prefixes,
targets, baseline predictions, status penalties, interval membership/geometry
and aggregates without importing producer scoring. It passed. Producer and
evaluator have the same author: this is a distinct implementation, not an
independent scientific review. The model was not rerun or retuned after outcomes.

The present data reject treating nonempty exact sets as reliable forecasts of
this raw articulation stream. Exactness within a supplied model is compatible
with poor correspondence to observations. The next question should explicitly
represent inactivity/no event, distinguish articulation from musical event
identity, and decide how omission and activity assumptions constrain the future.
Any new model or abstention-aware score needs a new frozen protocol and fresh
evaluation sources. These ten recordings join the 28 previously inspected
members and cannot be reused as untouched confirmation. Merely increasing
word length or jitter on these outcomes would not answer the question.

Data: Google LLC's [Groove MIDI Dataset](https://magenta.tensorflow.org/datasets/groove),
v1.0.0 MIDI-only archive; Gillick, Roberts, Engel, Eck and Bamman, ICML 2019.
The selection and adapted timestamp excerpts retain its
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) attribution. Archive
and metadata hashes, source eligibility and selection order are in the protocol
and selection file. This convenience cohort uses known drummers and dataset,
not new musicians or a random sample.

Brooklyn Rose Ludlow supplied the research agenda. In external preparation
session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, /root designed and froze
the protocol, implemented the harness and separate evaluator, ran the test,
and prepared this interpretation. Earlier algorithm contributors retain their
credits in the other notes. Requested lab review: source selection, exact
timestamp conversion, no-lookahead, endpoint/censor semantics, all-case scoring
and the distinction between utility improvement and predictive adequacy.
