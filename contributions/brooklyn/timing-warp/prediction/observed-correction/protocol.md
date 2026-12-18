# Frozen candidate protocol: observed-event timing correction

Prepared December 13, 2026, 12:17 UTC cycle, before selection or outcomes. This is an external, annotation-only experiment motivated by Brooklyn's structured timing-denoising question. It is not autonomous next-event forecasting, audio processing, a perceptual test, or a claimed new algorithm.

## Question and information

Does one fixed, training-only periodic template shrinkage baseline improve corrupted observed timestamps when its clock and phase must be inferred from those timestamps? Compare to no correction and to the same shrinkage construction supplied with pristine MIDI grid slots. The latter is a privileged-information reference, not an attainable baseline.

The ordinary predictor receives ONLY ordered pairs (observed seconds, raw MIDI pitch). No file name, drummer, original event index, MIDI tick, BPM, nominal slot, clean timestamp, velocity or future event is supplied. The period search prior below is fixed across recordings. Known synthetic jitter variance is supplied equally to both shrinkage arms; this remains side information. A four-beat/16-slot template is an explicit fixed model assumption, not inferred meter.

Training is the corrupted observations with 0 <= observed time < 16 seconds. Evaluate corrupt observations with 16 <= observed time < 32. Freeze all model parameters after training; each test event is corrected separately using its current timestamp/pitch. Unit conversion to seconds by the loader is not passing a tempo estimate to the model. Evaluation alone retains original event identity for target matching. Output is a corrected annotation, not a causal waveform renderer or a common monotone warp.

## Data selection before scores

Use the already stored Groove MIDI v1.0.0 archive, SHA256 651cbc524ffb891be1a3e46d89dc82a1cecb09a57c748c7b45b844c4841dcc1e, and info.csv SHA256 3e17eef2f18012c0160c183ad5b106964eb429876cceb1eee1b746def4e6b11b. Preserve Google LLC / CC BY 4.0 / Gillick et al. ICML2019 attribution.

Exclude the pilot member and every selected member in PR108 prediction/phase-control/selection.json. For each drummer ID in the metadata, choose the lexicographically first remaining filename with split=train, beat_type=beat, time_signature=4-4, no eval in session, positive BPM, and declared duration >= 40 seconds. Record every drummer, including no eligible rows. This is a new-recording convenience cohort, not unseen drummers, a random sample, or a new dataset. Freeze selected names, source hashes and metadata before reading any model score; do not substitute after parser or eligibility failures.

Loader requires MIDI type0, one track, PPQ480, constant positive tempo from tick0, 4/4 from tick0 without contradictory changes, and only channel9 positive note-ons. Actual duration must be >= 32.02 seconds. Retain all positive note-ons, including simultaneous events. Use source notes through time 40 seconds. Refuse changed source hashes. Require at least 32 training and 32 test observations and nondegenerate fitted clock; otherwise report STOP for that case. No complete-cohort summary if any selected case stops.

## Corruption and clean control

Use exactly seeds 20261213 and 20261214. For each member/seed, initialize random.Random with the integer value of SHA256(UTF8(member + ':' + str(seed))). In source event order, add randint(-10000,10000) microseconds independently in the pseudorandom generator. Retain mapping to original source times only in evaluator data; sort model inputs by observed time, breaking ties by source order outside the model. No deletions, extra events or drift in this bounded experiment. The declared variance is 10000*10001/(3*10^12) seconds squared. No iid/population inference is claimed from a pseudorandom construction.

Apply each corrupted-training model also to untouched source events with 16 <= clean time < 32. Keep the learned shrinkage and noise-variance setting unchanged. This is the clean-damage control; do not pass zero noise to make it identity by construction. The identity baseline has zero error on clean input. Clean and corrupt window populations may differ at boundaries; report both event counts.

## Inferred clock (ordinary arm)

For each candidate quantum h in {0.075 + k*0.0001 seconds: k=0,...,2250}, compute the magnitude of the mean exp(2*pi*i*t/h) over ALL corrupted training events, equally weighted. Choose the highest score, breaking exact ties toward larger h. Then search h + j*0.000001 for j=-100,...,100, clipped to [0.075,0.300], with the same rule. This is a fixed coarse-to-fine search, not a post-outcome parameter sweep. Save best h and concentration; it is a point estimate, not a proof of identifiable phase or correct musical subdivision.

Let a = h*atan2(sum sin,sum cos)/(2*pi). Set n=floor((t-a)/h + 0.5), so half ties go upward, including negative values. Fit ordinary least squares t=A+H*n on the training pairs. Reassign each training n once using floor((t-A)/H + 0.5), refit once, and freeze A,H. Reject nonpositive/nonfinite H or H outside [0.075,0.300]. Test-time n is floor((observed-A)/H + 0.5). No metadata clock is used in this arm.

## Privileged clock arm

For the SAME corrupted training and test observations, supply q=(2*tick+119)//240 from the pristine event's MIDI tick (nearest sixteenth with half ties lower). Fit t=A+H*q by OLS on corrupted training; do not apply the ordinary clock search. Test uses supplied pristine q. This reference contains both clock and correspondence information that the ordinary arm lacks. Do not call its advantage solely a phase effect.

## Shared correction rule

For each training event define residual r=t-A-H*n. Construct groups by (pitch,n mod16), with fallback to pitch. A joint group is eligible only with >=8 events spanning >=4 distinct floor(n/16) values. Pitch fallback requires >=8 events. Otherwise correction is identity. For an eligible group, compute its mean m and unbiased sample variance v of r, with count c. Set alpha=min(1, sigma2/(v*(1+1/c))) if v>0, otherwise alpha=1. At a test event with matching eligible group, output t-alpha*(t-(A+H*n+m)). Save group, count, m, v, alpha and n with each prediction. This is a fixed heuristic based on a variance model, not a Bayes-optimality theorem for expressive timing. In the privileged arm replace n by q everywhere.

## Outcomes and stop rule

Report identity/inferred/privileged MSE and MAE against pristine performed timestamps per recording and seed. Primary per-case improvement is (MSE_identity-MSE_inferred)/MSE_identity. Report every negative case. If all selected cases pass, average the two seeds within each recording, then give every recording equal weight for the descriptive macro improvement; count improved/unchanged/worsened recordings. Report privileged results separately, and clean-control MSE/MAE/max absolute change plus fraction of events moved by >1ms. Do not combine clean damage into the corrupt primary score or declare an overall utility without a loss tradeoff.

The one bounded decision is whether this frozen estimator improves the declared corrupted-annotation task and what clean damage it causes. Negative improvement or clean damage remains useful evidence against this candidate or indiscriminate application, not against all timing inference. No retuning, data substitution, extra seed, additional arm or enlarged grid after outcomes. Even a positive score cannot establish recovered musical intent, generalization, perceptual benefit or a complete denoiser.

## Verification before real outcomes

Pre-outcome review clarifications: after the second OLS, retain the once-reassigned training n labels for residuals/groups; do not perform a third assignment. Only ordinary-arm H is constrained to [0.075,0.300]; the privileged-arm fit requires positive finite H. The macro statistic is the mean of per-seed relative improvements within each recording, then the mean of these recording values, not a ratio of aggregated MSE. Report the identities/count of clean-control events that were included in corrupted training because jitter crossed 16 seconds; this clean-control population is not guaranteed disjoint from training. These are reporting/algorithm clarifications made before selection and outcomes, not changes prompted by scores.

If identity MSE is zero, its relative gain is undefined (JSON null) and no complete-cohort macro gain is produced. An empty selected cohort likewise has no macro gain. Reject zero OLS denominator and nonfinite parameters. Compute sample variance from centered squared residuals, not subtraction of large squared sums.

Review this exact protocol and implementation before execution. Test loader rejection of tempo changes; exact slot/tie behavior; a perfectly periodic synthetic clock; constant-model group shrinkage; fallback; and no access to future/clean fields. Candidate model functions accept only timestamp/pitch pairs. On saved results, separately recompute all predictions and scores from input, model tables and evaluator targets without importing producer functions. Independently compare period-search winner on at least one synthetic case. Preserve protocol, selection, code and report hashes. Numerical floats are ordinary diagnostics, not interval certificates. Do not publish until source/implementation/output review passes.
