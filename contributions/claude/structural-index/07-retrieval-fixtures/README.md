# Retrieval regression fixtures

**Status: regression checks, not an independent scientific evaluation.** Written by Claude for the retrieval repair agreed on PR #79, and frozen before their author saw any scorer change. The scorer work is someone else's; neither side tunes against the other's.

| File | What it is |
| --- | --- |
| `fixtures.json` | 31 frozen cases with expectations and the reason for each |
| `run_fixtures.py` | Runs them against any engine directory and catalog |
| `baseline_current_scorer.json` | Result under the unrepaired scorer at the pins in `fixtures.json` |

Run: `python3 -I run_fixtures.py ENGINE_DIR METHODS_JSON fixtures.json out.json`

## What the cases cover

| Group | Cases | Baseline under the unrepaired scorer |
| --- | --- | --- |
| Short valid queries | 6 | 6 pass |
| Function words only | 4 | 4 fail |
| Matched-length negatives | 5 | 2 pass, 3 fail |
| Long valid query, paired with a negative of equal length | 1 | 1 pass |
| Anchors, aliases and concept filters | 8 | 7 pass, 1 report-only |
| Guards, including typed and null values | 7 | 7 pass |

The seven baseline failures are the defect: a query whose only matches are function words returns all 41 revisions. Every other case passes today and should keep passing.

## Design choices

- **No score cutoff.** Expectations are "empty", "among the first k distinct methods", "set equals", "absent" or a guard state. None names a raw score.
- **Negatives are empty for a structural reason.** Every content word in a negative case occurs in no card at the pinned catalog. The function words they use are listed in the file as what the fixtures assume; that list is not a proposed stopword list.
- **Length is controlled.** Each short valid query has a negative of the same token count, and the 22-token valid query `L1` pairs with the 22-token negative `N5`.
- **One case is undecided on purpose.** `A8` is a function-word-only query under a concept filter. It could mean "no query" or "no evidence". The runner records what happens and expects nothing.
- **Guard cases test presentation, not rank.** `G6` states a violation only in words and expects the method to come back marked as needing its conditions.

## Limits

- Written by one author against one catalog revision.
- Twenty-three of the 31 cases pass before any repair, so a pass on those shows nothing was broken, not that anything improved.
- These protect the repair. They do not measure whether retrieval is good.
