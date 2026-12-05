# Lattice contract check: report

**Status: unassessed observations on finite batteries. Not a lab finding.** Plan item C from PR #79. Optional, local to this folder. It changes no contract, registers nothing and infers nothing beyond the batteries. The author's recommendation is to shelve it; the decision belongs to a maintainer.

**Maintainer disposition: shelved.** Astra's engineering review on PR #79 reproduced the numerical results, witnesses, contract references and all 15 predictions. The prototype found no in-scope contract error and established no concrete demand for the extra rank route or an ongoing checker. Retain this evidence and revisit only if an actual task needs it. This is a pinned case study: the declaration-comparison labels encode the author's reading of these three contracts, so reuse against changed contracts requires reinspection. One reproduction difference is only whitespace in `maximal_minors_definition`; the original observation file is retained unchanged.

Run: `python3 -I lattice_contract_check.py ENGINE_DIR METHODS_JSON out.json` (about 7 seconds). The output committed here is `observations.json`.

## What was fixed before the first run

Posted in the PR #79 discussion (review `6199558951`) before the script existed: the five candidate sidecars, the exact meaning of "maximal minors", the three batteries, the value format, and a prediction for each of the 15 battery-candidate pairs.

## Question

Given the column Gram matrix and a target saturation index, which listed sidecar suffices on a stated battery, and what pair separates each one that fails?

## Contracts referenced, unchanged

`integer-matrix-gram-transport / gram-only`, `integer-matrix-gram-transport / gram-with-matrix` and `retained-lattice-index / index-from-retained-matrix`, by the revision IDs and definition refs recorded in `observations.json`. The target, rank and Smith factors come from the lab's `lattice_signature`; determination is checked with the lab's `summary_collision`; what the declarations allow comes from the lab's `find_routes`.

## Result

"Suffices" means the Gram matrix together with the sidecar determines the saturation index on that battery.

| Sidecar | 2x2, entries -5..5 (14,641) | 3x2, entries -2..2 (15,625) | 3x2, entries -3..3 (117,649) |
| --- | --- | --- | --- |
| gcd of entries | suffices | fails | fails |
| rank | fails | fails | fails |
| Smith invariant factors | suffices | suffices | suffices |
| absolute maximal minors | fails | suffices | fails |
| full matrix | suffices | suffices | suffices |

All 15 predictions were correct. Every failure has a separating pair in `observations.json`.

## Reading it against the agreed rule

- **Controls reproduce.** The 2x2 positive for the gcd and the 3x2 separating pair (index 6 against 2) come out as before. These are regression controls, not findings.
- **No error found in the three contracts.** On every battery the Gram matrix does not determine the matrix or the index, and the Gram matrix with the matrix does. That matches what `gram-only` forgets, what `gram-with-matrix` keeps, and the blocked route the catalog already records.
- **Two battery artifacts were caught.** Maximal minors suffice on the small 3x2 battery and fail once entries reach 3 (index 3 against 1). Separately, on the small 3x2 battery the Gram matrix already determines the gcd of the entries, which stops being true at the larger bound. So the gcd fails there for a different reason than on the larger battery. Neither is a finding; both show why a pass on one battery should not be read as a rule.
- **Smith invariant factors suffice everywhere, and that is not useful.** The index is their product, so carrying them is carrying the answer. The retained matrix exists so that the computation can be done later.
- **One candidate absent from the declarations: rank after `gram-only`.** The only declared way to reach `rank_computed` goes through the retained matrix, and `find_routes` reports the Gram-only path as blocked. On all three batteries the Gram matrix alone determines the rank. This holds in general for a standard reason: over the rationals a matrix and its Gram matrix have the same kernel. Whether any route needs the rank after `gram-only` is a maintainer's question. By itself it is small.
- **Effort.** The script rechecks the testable part of three contracts in about 7 seconds. Whether that saves a reviewer anything depends on how often those contracts are revisited.

## Recommendation

Shelve. The check restated the declarations, found no in-scope error, and its one candidate is a textbook fact that may not be needed. Keep the script and `observations.json` as evidence. If a maintainer wants the rank route, it should go through the lab's ordinary evidence and review path, not through this file.

## Limits

- Three batteries, two shapes, entries no larger than 5 in absolute value.
- A pass is a pass on that battery only. A separating pair is exact.
- The candidate list was the author's. A different list could give a different picture.
- One author wrote the script, chose the batteries and made the predictions.
