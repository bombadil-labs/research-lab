# What the saved failures imply for the next candidate

This is a **post-hoc diagnosis** of the completed experiment, not another fitted arm or confirmation test. The ten recordings are now development data. All original cases and their aggregate remain unchanged. The analysis uses the original report SHA256 `45c41a804b7d852a2b191d7335154cbce0a64ae9afc996ef396ea44956251f73`; its portable scientific equivalent is `569ac28f189eb65156fea176e3e35d4edb43f592b7592446e81130921bbd7606`.

## Correction energy exceeded its alignment with injected noise

For retained performed time x, noisy observation y and saved correction z, set e=y-x and c=y-z. The exact realized excess loss is

```text
mean((z-x)^2) - mean((y-x)^2) = mean(c^2) - 2 mean(e*c).
```

Compute this within each case, divide both terms by that case's identity MSE, average seeds within recording, then average recordings. This reproduces the prespecified relative aggregate, not a pooled-event MSE:

| Arm | Relative correction energy | Relative twice-noise alignment | Relative excess MSE | Corrections outside y ± 10 ms |
|---|---:|---:|---:|---:|
| Inferred clock | 0.554814 | 0.070632 | +0.484182 | 299 / 3,131 |
| Privileged slots | 0.545343 | 0.155306 | +0.390037 | 270 / 3,131 |

Every corrupt-test event has an existing clean-control counterpart by source identity. Under jitter, the inferred arm changes slot for 64 and group for 23 of these 3,131 event appearances; the privileged arm changes neither. These counts do not prove that the unchanged slots are musically correct or that the changes caused all excess loss. Leaving the known interval also does **not** imply being worse than identity.

## Template mismatch remains with supplied correspondence

For an eligible saved group, let mu=A+H*n+m be its predicted clean-time center and alpha its fitted shrinkage. Then

```text
z-x = (1-alpha)e + alpha(mu-x)
(z-x)^2 = ((1-alpha)e)^2 + (alpha(mu-x))^2
          + 2(1-alpha)e*alpha(mu-x).
```

Identity fallback uses alpha=0. This is an algebraic decomposition, not independent causal attribution: assignment, center and gain can depend on the observation.

The largest-loss recording in the published cohort, drummer2, has the following seed-averaged terms in **ms²**:

| Arm | Residual-noise energy | Weighted template-error energy | Cross term | Corrected MSE | Identity MSE |
|---|---:|---:|---:|---:|---:|
| Inferred clock | 21.555 | 127.494 | +4.536 | 153.584 | 34.047 |
| Privileged slots | 21.684 | 120.599 | -3.529 | 138.754 | 34.047 |

In the privileged arm, the mean weighted template gap alpha(mu-x) increases from 4.561 to 10.766 ms between the first and last four-second test windows for seed20261213, and from 4.673 to 11.846 ms for seed20261214. This motivates examining extrapolation and template stationarity. It does not isolate tempo drift from phrasing, group behavior or model misspecification. No recording is excluded because of this diagnosis.

## Two different safeguards

The declared synthetic model guarantees x in J=[y-delta,y+delta], delta=10 ms. For p=projection_J(z), interval geometry gives

```text
(z-x)^2 >= (p-x)^2 + (z-p)^2,   for every x in J.
```

Thus clipping cannot worsen this candidate's squared loss under the declared bound; it is strictly better when z lies outside J. **This compares against the candidate, not identity.** No clipped predictions or clipped scores were computed in this experiment. Real performance errors need not satisfy the synthetic bound.

A stronger optional contract would accept a correction only when it cannot worsen identity for any target in a justified nonempty interval I=[l,u]. This is a proposed engineering criterion, not a requirement attributed to Brooklyn or a prerequisite for average-risk denoising. Since the excess loss is affine in x, its exact worst case is

```text
W = max((z-l)^2-(y-l)^2, (z-u)^2-(y-u)^2).
accept iff W <= 0.
```

The complete safe-output set is [y,2l-y] when y<l, [2u-y,y] when y>u, and {y} when y belongs to I. In the last case, the feasible target x=y makes every nonzero change worse. The worst-excess minimizer is projection_I(y), with value -distance(y,I)^2. These are elementary squared-loss facts, not new mathematical results.

The centered measurement interval J always contains y, so it alone permits only abstention under this strong contract. A fitted residual variance, group count or high period concentration does not justify a tighter clean-target interval. A usable nonzero guarantee needs additional justified information placing every feasible clean target on one side of y, including uncertainty in clock, correspondence and genuine performed timing. An empty intersection signals inconsistent assumptions and must not be treated as a vacuous acceptance. Finite-precision acceptance also needs an outward error bound or a strict justified margin.

For example, relative to y=0, I=[2,4] ms permits z=3 ms with worst excess -3 ms². In contrast, z=7 ms already belongs to I=[2,9] but has worst excess +21 ms²: even projecting into a plausible target interval does not automatically dominate identity.

These safeguards suggest different future tests: bounded corrections can constrain this synthetic experiment immediately at the model level, while useful pointwise abstention requires a new uncertainty contract. Neither establishes an average-risk improvement on new recordings. Do not retrofit thresholds and present the current development recordings as fresh confirmation.

## Checking and provenance

After reproducing the pinned portable report with the existing instructions, run:

```text
python diagnose_saved.py --report results.json --output failure-diagnostic.json
```

The diagnostic accepts only the two pinned report receipts above; it is not a general estimator API. It imports no producer functions, fits nothing, preserves all forty case/arm combinations, and checks both loss identities against every saved prediction and score. The generated diagnostic includes all groups and four fixed time windows; it is not committed. A different environment's changed report bytes require a separately recorded source audit, not silently accepting a new receipt.

The preparation team separately recomputed the displayed counts, decompositions and interval inequalities. These are same-team checks, not independent lab validation. Brooklyn supplied the broader question; in source session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` specified and computed the post-hoc diagnostic, `/root/derivative_audit` derived the interval contract, and `/root/codec_design_review` checked the arithmetic and scope. Existing Google/Gillick et al. data attribution and the original experiment contributors remain as recorded in the parent packet.
