# Frozen candidate: next-event prediction from timestamp prefixes

December 16, 2026, 13:48 cycle. Protocol fixed before selecting new members,
reading their MIDI events or computing outcomes. External preparation by
/root, source session codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a. Brooklyn
supplied the all-compatible rhythm agenda. This is a proposed annotation
experiment, not lab admission, perceptual evidence or a population study.

## Question and fixed decision

Can the exact constant-clock forecast union in PR105 usefully predict the
next raw-pitch-42 performed MIDI onset, compared with extrapolating the last
observed gap, under a fixed penalty for no complete forecast? The main
uncertainty is model adequacy and resource feasibility on new performances,
not whether the already-checked synthetic examples pass again.

Freeze implementation source at PR105 commit
1a053d511885ac6aac4a24ed601dc5f2eb29f56e. Implement this evaluation protocol
and its source-independent controls BEFORE opening the selected MIDI events.
Do not tune model, score, cutoffs or recording selection from outcomes.

## Metadata-only selection and eligibility

Use the existing Google LLC Groove MIDI v1.0.0 archive, distributed under
CC BY4.0; credit Gillick, Roberts, Engel, Eck and Bamman, ICML2019.
Archive SHA256:651cbc524ffb891be1a3e46d89dc82a1cecb09a57c748c7b45b844c4841dcc1e.
info.csv SHA256:3e17eef2f18012c0160c183ad5b106964eb429876cceb1eee1b746def4e6b11b.
Source: https://magenta.tensorflow.org/datasets/groove

Exclude all28members in timing-inspected-members-20261213-1417.json, plus
any later inspected-member additions found before selection. No waveform
or MIDI-event contents from a newly selected member may be read at selection.
For EVERY drummer ID in info.csv, sort exact midi_filename strings and choose
the first remaining row satisfying split=train, beat_type=beat,
time_signature=4-4, no 'eval' in session, positive BPM and duration>=20seconds.
Record NO_ELIGIBLE if none; the estimand's cohort consists of the drummers
with an eligible metadata row, fixed before any event inspection. Freeze
source/metadata/protocol/exclusion hashes,
all selected names, their metadata and absent drummers. No substitution after
parser failure, silence, duplicate onsets, incompatible model or bad scores.
This is a new-recording convenience cohort relative to this task's exclusion
ledger; drummers and dataset are previously known. No random-sample claim.

The later loader requires format0, one track, PPQ480, one constant positive
tempo established at tick0, constant4/4 established at tick0, and only
channel9 positive note-ons. Reject contradictory tempo/time-signature events.
Require actual track duration through312/25=12.48seconds, slightly beyond
the latest evaluation horizon12.44seconds. Retain raw pitch42 positive note-ons
only. Do not reinterpret them as perceptually identical physical strokes.
Equal-time duplicate retained onsets cause a declared source/model STOP;
do not silently deduplicate. Empty streams remain valid model inputs.
Convert absolute ticks to exact Fraction seconds using the MIDI tempo; no
floating rounding, supplied BPM estimate or MIDI grid is passed to either arm.

## Model input and frozen parameters

Make three cases per selected recording, at absolute cutoffs T=2,6,10seconds.
Each predictor receives ONLY the ordered pitch42 timestamps in CLOSED
[T-2,T], translated by -(T-2), so its observed window is CLOSED[0,2].
Silence through the cutoff is available. No earlier history, filename,
drummer, velocities, source ticks, tempo/grid, note identity or future event
is supplied to either predictor. This is causal at those cutoffs, not a
continuous online implementation or a claim of independent cases.

For the exact arm call forecast_events with cutoff2 and:
- patterns: all nonzero binary words of lengths1,2,3,4, ordered first by
  length, then lexicographically (26 labeled words); retain aliases.
- period_min=3/40, period_max=3/10seconds; epsilon=1/50second.
- missed=1, extras=0, future_missed=1, max_nodes=100000.

These are fixed model assumptions, not inferred human precision, an exhaustive
rhythm grammar or a favorable parameter selection. Do not add corruption,
drift, deletions, seeds or other arms to this first real-annotation check.
For COMPLETE/nonempty output use the union and its minimax point. For
COMPLETE/empty, INCOMPLETE, resource timeout or algorithm error report that
status explicitly; partial inner unions must not become coverage guarantees.

Baseline: if the prefix contains at least two distinct timestamps, let
b=t_last+(t_last-t_previous)-2 be the extrapolated lag relative to cutoff.
Clamp b to [0,H] below. Otherwise baseline status is NO_PREDICTION.
This is a fixed simple comparator, not the best established rhythm predictor.

## Horizon, score and nonselective reporting

Set H=61/25=2.44seconds. Under the exact arm's assumptions, the first future
observed event must occur by H after cutoff: occupied-slot gaps are at most
Lp, at most D_f future events are omitted, and jitter contributes at most
2epsilon, giving (D_f+1)*L*p_max+2epsilon<=2.44. The evaluator, never the
predictor, reads the first retained event in (T,T+H]. Define Y as its lag
if one exists, otherwise H. Preserve an explicit right_censored flag when
no event is present through T+H; Y=H is then a scoring code, not an observed
event time. This score concerns the truncated next-event horizon only.

For each arm/case, primary loss is abs(predicted_lag-Y)/H when it produces
its declared point prediction, and1 when it produces no prediction. For the
exact arm, convert its minimax point from local time by subtracting2; the
proved horizon places it in[0,H]. Stop/review a forecast outside that bound.
The baseline uses the clamp above. Both arms' no-prediction penalty is1.
Algorithm failures, timeouts, empty/incomplete results are NOT dropped.
The penalty is an explicitly chosen utility contract, not a mathematical
theorem about the cost of abstaining.

Report three planned cases per selected recording and every metadata-only
NO_ELIGIBLE entry. Average the three losses within each recording,
then weight every selected recording equally. Primary descriptive comparison
is baseline mean loss minus exact-arm mean loss; positive favors the exact
arm under this particular penalty/horizon. This cohort is conditional on
metadata eligibility, not all ten drummers. Do not report a complete-cohort
macro if the selected cohort is empty or any selected source loading fails. Missing source
scores remain null, never silently treated as model failures or removed.
Keep any available-case diagnostics labeled and out of the headline comparison.

Also report each exact-arm status; fraction of all evaluable planned cases
with COMPLETE/nonempty output; true union membership for observed targets;
failure for a complete forecast when no event occurs throughH; interval-union
Lebesgue length, span and number of components; point loss and node/time cost.
Deduplicate overlaps for set geometry, not by counting alias regions as votes.
Open endpoints affect membership even though not Lebesgue length. Report
coverage/width conditional counts beside the all-case coverage and primary
loss. Do not claim tighter or more accurate prediction from coverage alone.

## Execution and verification limits

No new downloads, package installations, audio decoding or product changes.
Use installed mido and standard-library Fraction. One solver subprocess at a
time, a30second deadline per case, and a20minute overall experiment ceiling.
Stop only owned processes. Record timeout/resource stops and preserve partial
evidence; do not increase bounds or retry failed cases after viewing outcomes.
The exact node count is separate from actual runtime and process overhead.

Before reading selected events, test loader rejection of invalid tempo/format
and duplicate raw-pitch onsets; cutoff equalities; no future fields in predictor
arguments; both no-prediction penalties; right-censor coding; interval unions
with holes/open endpoints/duplicates; and complete/incomplete status handling.
Use the already-published model controls without calling their rerun a new
research result. A separate evaluator must recompute baseline, target Y,
status penalties, set membership/geometry and aggregate scores from saved
inputs/outputs without importing the producer's scoring functions.

After one frozen run, preserve every negative/inconclusive case. No new member,
period bound, epsilon, word length, budget, seed or cutoff sweep. Decide whether
the limiting factor is model infeasibility, computation or useful forecasts,
then formulate a genuinely new premise before any next evaluation. No human
peer review, generalization, musical intent, listening or efficacy claim.
