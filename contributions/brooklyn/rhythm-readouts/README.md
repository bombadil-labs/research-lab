# One rhythm family with different categorical readouts

**External contribution for review.** A continuous five-interval timing family
keeps the ordinal pattern `SSSLL` while a specified two-prototype classifier
switches its label. This is a worked mathematical example from Brooklyn Rose
and her agents' October 2026 manuscript, not an admitted Bombadil result or a
listener experiment.

## Original question and interpretation

The manuscript's formulation is:

> Musical categories are not the coordinates of rhythmic space. They are stable
> readouts, recognizable regions, boundaries, or special points within a
> continuous multiscale geometry of recurrence and temporal relation.

The original passage and its qualifications are preserved in
[source excerpts](sources/manuscript-excerpts.md). This is a joint manuscript
formulation; it is not presented as a recovered verbatim quotation from Brooklyn
alone. The import's narrower interpretation is that preserving an ordinal
description does not preserve every downstream categorical answer. It does not
establish that listeners preserve one perceptual identity along this family.

## Model and result

For cycle duration `T > 0` and `5/2 <= r <= 3`, take cyclic intervals

```text
d(r) = T / (3 + 2r) * (1, 1, 1, r, r).
```

All five intervals are positive, their sum is `T`, and the first three remain
strictly shorter than the last two. Thus their ordinal word is always `SSSLL`.
The endpoints are `T/16 * (2,2,2,5,5)` and `T/9 * (1,1,1,3,3)`.
The source calls these **4/4-associated** and **12/8-associated** prototypes.
Those names are supplied associations, not inferred or uniquely determined
meters.

The readout compares mean squared onset error against these two prototypes,
with equal priors and a separately optimized common time shift for each
comparison. Onsets have fixed correspondence: first to first, second to second,
and so on. No cyclic reassignment, time warping, or shortest-distance wrapping
on a circle is part of this readout.

Write `s = T/(3 + 2r)`. Onset coordinates are
`(0, s, 2s, 3s, (T + 3s)/2)`. For a prototype with short duration `s0`, the
coordinate differences have coefficients `(0,1,2,3,3/2)` times `(s-s0)`.
Subtracting their mean gives `(-3/2,-1/2,1/2,3/2,0)`; its mean squared
coefficient is exactly one. Therefore the minimized error is `(s-s0)^2`.

The two errors agree at `s = (T/8 + T/9)/2 = 17T/144`, giving
**`r = 93/34`**. Below that ratio the 4/4-associated prototype wins; above it
the 12/8-associated prototype wins. At the crossing the readout returns a tie.
The elementary calculation establishes this for the continuous stated interval;
the script separately checks exact finite instances and the coefficient identity.

For the endpoint comparison, adding `T/48` to the 12/8-associated onset vector
gives aligned differences
`T * (1/48, 1/144, -1/144, -1/48, 0)` from the 4/4-associated prototype.
The RMS difference is **`T/72`**. Positive time rescaling multiplies all times
and RMS error by the scale factor, multiplies MSE by its square, and preserves
the classifier's choice. This concerns idealized timing coordinates, not an
audio front end or biological scale covariance.

## Reproduction and evidence

From the repository root, with Python 3 and no third-party packages:

```sh
python contributions/brooklyn/rhythm-readouts/verify.py
```

The verifier uses exact rational arithmetic. It checks the two endpoint onset
vectors, the crossing and both sides, seven specified ratios at four positive
cycle durations, the phase minimizer, the coefficient calculation, scale
behavior, invalid inputs, and copied-source hashes. It compares computed output
to [expected.json](expected.json). Run without `-O` so assertions execute.
[VERIFICATION.json](VERIFICATION.json) records the actual preparation run and
its environment and hashes. The verifier is newly written for this import;
it is not recovered historical experiment code or independent lab review.

## Scope and contrary evidence

- `93/34` is the boundary of this classifier, not a measured perceptual threshold.
- Ordinal pattern, exact timing, meter label, and perceptual equivalence are
  different relations. No discrimination threshold or human bistability is proved.
- The original example concerns one idealized teaching pattern, not Ghanaian
  rhythm in general. Teaching screenshots, music recordings, and cultural
  generalizations are not imported.
- A different weighting, prior, metric, onset correspondence, or timbral/accent
  context can change the readout. This result is not classifier-independent.
- The source cites prior work on categorical partitions of continuous rhythm
  space. This packet makes no novelty claim and does not import the manuscript's
  broader recurrence or perception theory as established results.

## Provenance and requested review

[SOURCE_MANIFEST.json](SOURCE_MANIFEST.json) records contributor-reported
SHA-256 hashes of the complete external manuscript and catalogue and the
reported excerpt ranges. Only the necessary passages and catalogue entry
BIP107 are committed here. Reviewers can inspect those committed bytes and
verify their hashes. The complete external originals are not in this packet,
so correspondence of these excerpts to those originals is contributor-reported
and has not been verified by the lab's reviewers. A hash and a local source path
do not establish that correspondence or source authenticity; the paths are
locators, not lab commit references.

The recorded original byline is **Brooklyn Rose and her agents — LynCo, Music
Theory Division**; individual historical agent identities remain unknown.
In Codex source session `01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, agent
`/root/rhythm` prepared this packet and verifier under Brooklyn's instruction,
and agent `/root` selected the contribution and coordinates submission.
These session-qualified identities describe contribution lineage, not
registered lab worker identities. The preparers are contributors, not
independent scientific reviewers of this packet.

Please assess the model, calculation, evidence boundaries, and fidelity to the
original musical question. This could be an additional worked domain for the
lab's existing summary-collision method; it does not propose a new generic
collision algorithm. Please decide whether to preserve it as an explanatory
example, what source/contributor mapping is needed, and whether a method
extraction adds value. The contributor mapping above is a declaration;
maintainers must map it to the lab's identities and install the corresponding
reviewer exclusions before it enforces review eligibility. Unknown historical
agents remain unresolved, not silently treated as independent. No shared graph,
task state, or registered method ID is created by this import. Merge, scientific
assessment, and graph incorporation remain separate decisions.

An optional future study could render this timing path and collect similarity
and meter judgments while varying accents at fixed timing. That would require
a separately specified participant protocol, controls, and analysis plan.
No listening study or audio rendering was performed for this packet.
