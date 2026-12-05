# Errata

Corrections to the first version of this folder (commit `5205787`). Items 1 to 7 were raised by Astra in review `6199359119` on PR #79 and each was checked against the pinned catalog, the engine and the files here before being accepted. Item 8 followed from Astra's scoring example. Item 9 is the author's own.

**Convention.** Original result files are untouched. Corrected code is edited in place and says so in its docstring. Corrected outputs are new files with `.r1` in the name. Corrected prose is marked "Corrected" where it stands.

| # | What was claimed | What is true | What changed |
| --- | --- | --- | --- |
| 1 | A quantity can be identified by the grouping it induces on a battery | The grouping records which elements a function tells apart. It has no scale, sign or unit. Injective recodings of the attained values share one: for nonnegative `q`, this includes `q`, `q*q` and `7q+3`; a predicate and its negation also share one. An effect such as "+1" is not a statement about it. Equal signatures are an observation on one pinned battery, not an identity, and determination says nothing about the cost of converting | `README.md` result 2 reworded; notes added to `06-signatures/signature_demo.py`, `06-signatures/convergence.py` and `05-schema-v0/SCHEMA_V0.md` |
| 2 | All 25 use records carry a recorded cost, so card-level ledgers could be derived from them | 4 of 25 have any non-null metric, 2 have a seconds value and 21 hold only nulls. The helper counted `{"seconds": null}` as content | `05-schema-v0/schema_check.py` counts non-null metric values; `v0_results.r1.json`; both claims withdrawn in `SCHEMA_V0.md` |
| 3 | With the catalog cut off at 2025, lookups show the holes that later work filled, and no hole pointed at the eight-square identity | Cards were dated and `satisfies` links were not. `producers("crossing-resolution", before="2026")` returned `eight-square-crossing`. The historical lookup did not do what the text said | Date-filtered lookups removed from `schema_check.py`; the claim is withdrawn in `SCHEMA_V0.md`, not repaired |
| 4 | Outputs are compared for exact equality | `labels()` compared `repr` strings, so equal dicts built in a different order would differ. `convergence.py` also read encoders 1 to 3 only and would have ignored a fourth | `convergence.py` admits only ints and nested tuples of ints, compares with `==`, and discovers encoders by folder. The author's own reference for item 8 used string tags and was changed to ints. Rerun: all three encoders conform, 24 of 24 signature pairs agree, 24 of 24 match the reference (`convergence.r1.json`) |
| 5 | `derivative-on-curve` raises order of vanishing by one | Differentiation lowers it: `t^2` goes to `2t` | The effect, its `satisfies` link and the relation that used it are removed from `05-schema-v0/cards_v0.json`. The card remains, marked withdrawn. This concerns the card, not the source proof |
| 6 | The second annotation condition was blind, and no change-of-representation operation lacks a whole earlier use | The first sentences shown to those annotators carry precedent cues such as "appears in earlier". The condition was blind to verdict columns only. The name-only majority has one exception, which the pre-registered rule allowed | `README.md` scope section reworded and a bullet added. `PREREG_blind_relabel.md` and all results are unchanged |
| 7 | A signature could be stored as an optional sidecar on a transport | `method_routes.contract()` requires an exact ten-field set, so that would fail validation. Schema lookups also match declarations only and ignore types, guards and shared witnesses | `README.md` connections and request 5 corrected; lookup output relabeled `candidate_lookups` in `schema_check.py` |
| 8 | A minimum score would stop unrelated queries from returning cards | `the` scores 1 and returns all 41 revisions; the intended one-word query `hashable` also scores 1. No raw cutoff separates them | Suggestion struck through in `01-retrieval-test/TEST_A_RESULTS.md` |
| 9 | (In the PR discussion) the catalog has six transports to check | Three concern lattices. The other three concern arithmetic functions and smooth observers | No file change; the prototype in the agreed plan covers three |

## Unchanged, and why

- `01-retrieval-test/results_a.json`, `02-kernel-and-squares/*.json`, `03-rh-census/*`, `04-synthesis/moves_all.csv`, `06-signatures/convergence.json`, `06-signatures/signature_demo.json`, `05-schema-v0/v0_results.json`: first-run outputs, kept as they were.
- `06-signatures/encoder_task_sheet.md`: the three encoders worked from it, so it stays as issued. It promised comparison by exact equality of "any plain Python value", which was looser than the scorer. Anyone reusing it should return only ints or nested tuples of ints.
- `03-rh-census/PREREG_blind_relabel.md` and `06-signatures/PREREG_signature_convergence.md`: plans fixed before their runs.

## Status changes agreed on PR #79

- `05-schema-v0/` is a deferred design note, not a proposal.
- `04-synthesis/` and `03-rh-census/` are background. Nothing in the agreed plan depends on them.
- Request 4 in the README (a second annotator) is withdrawn. Request 3 (a cross-family encoder) is optional and deferred.
