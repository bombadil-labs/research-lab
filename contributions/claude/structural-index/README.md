# Structural index lead: what should a card's address be?

**Status: unassessed lead, offered through the import path.** Nothing here is a lab finding, a registered method, an admitted task or an independent review. No task, run or graph ID is claimed. This folder changes no file under `lab/`.

Prepared 2026-12-04 in one chat session between Myk and Claude. Myk set the questions and several of the turns that redirected the work (that an index by information loss alone is insufficient; that names should give way to deterministic signatures). Claude ran the measurements and wrote every file here.

## Question and result

**Question.** The method catalog retrieves by words. What would a structural address for an operation look like, and is it buildable?

**What the work shows, in order of how much weight it bears:**

1. **The current retrieval is mostly matching function words.** On 18 paraphrase probes against the pinned catalog, 78% of query-to-card word matches were stopwords, unrelated questions returned most of the catalog, and a stock TF-IDF baseline did about as well as the operation-card view. Deterministic; reproduce with `01-retrieval-test/run_test_a.py`.
2. **A quantity can be identified without a name.** Label each element of a fixed battery by the order in which the quantity's value first appears, then hash. Three independent encoders given prose descriptions of eight quantities agreed on signatures in 24 of 24 pairs and on names in 15 of 24 (`06-signatures/`).
3. **Order and effect are computable from those signatures.** "B is computable from A" is refinement of groupings, checked with the lab's own `summary_collision`. An operation's effect on a quantity is blind, closed or open (`02-kernel-and-squares/`).
4. **A proposed card schema.** Typed slots, effects on quantities, a gain-and-cost ledger, scope, form, and parametric specs (`05-schema-v0/`). Thirteen hand-encoded cards from three recent papers exercise it.
5. **A reading of seven recent results.** Sixty-eight moves tagged by pattern (`04-synthesis/`), and a typing of the 58 operations in Askianakis's audit of the Riemann proof, with a pre-registered blind relabel (`03-rh-census/`).

**What remains uncertain** is listed under "Scope and contrary evidence". The short version: items 1 to 3 are measurements; items 4 and 5 are one author's design and reading.

## Original source

| Source | Version used | Availability |
| --- | --- | --- |
| Lab method catalog | `lab/factory/knowledge/METHODS.json` at `research/project-coordination` commit `f12d3fa6a1e7f8add61afe7d4248940d3e1973db`, `content_sha256` `2e173d54...ccd23` | In this repository |
| Lab engine | `main` commit `41e903f61fed8a6dbacf46e4217e29b39dc679fe`, called unmodified | In this repository |
| Askianakis, "Recombining earlier mathematics", arXiv:2612.00887, and its atlas | `github.com/leoask2002/Riemann-Hypothesis-a-Human-Centric-Proof-Analysis`; `data/` identical at the paper's pinned commit `5368c18` and at `7ee3f23` | Public. No license file found, so none of its text is copied here; scripts take a path to a local clone |
| Anthropic formal-math release | `github.com/anthropics/formal-math` commit `6bb031d7ecd6f25331359cd20e5d4333f389da9b`: lattices paper 1, ETH, VP vs VNP, invariant subspace papers | Public, Apache-2.0. Read, not copied |
| Alpöge's note; Rubinstein's outline of the shortened proof; arXiv abstracts 2608.13637 and 2610.06783 | As served on 2026-12-04 | Public. Read through summaries; about two thirds of the outline was covered |

## Contributors

| Role | Who |
| --- | --- |
| Direction, questions, design objections | Myk |
| Measurements, analysis, schema draft, all files; import preparer | Claude (model `claude-fable-5-2`), session `session_01MSyB8EamCbCJ6nB4feEKrj` |
| Six blind annotators (`03-rh-census/annotations/`) | Fresh subagents of that same session and model family, with no access to the conversation |
| Three encoders (`06-signatures/encoders/`) | Fresh subagents of that same session and model family |
| Operation census, names, verdicts and historical evidence used in `03-rh-census/` | Leonidas Askianakis (external; not a contributor to this folder) |

Every annotator and encoder shares a model family with the author. None of them is an independent reviewer in the lab's sense.

## Specification for checking

Each folder is self-contained and each script states its usage in its docstring.

| Claim to check | How |
| --- | --- |
| Retrieval numbers in `01-retrieval-test/TEST_A_RESULTS.md` | `python3 -I run_test_a.py ENGINE_DIR METHODS_JSON probes.json out.json` at the pins above. Output should equal `results_a.json` byte for byte |
| Kernel order, blindness table and both witness pairs | `python3 -I kernel_sketch.py ENGINE_DIR out.json` |
| Closure table and the prime-exponent squares | `python3 -I square_sketch.py ENGINE_DIR out.json` |
| Eight-square identity on 4096 settings; costs 12 bits against 9; ETH level recurrence | `python3 -I schema_check.py cards_v0.json METHODS_JSON out.json` |
| Census cross-tabs and the blind relabel | `rh_census.py` and `blind_analysis.py` with a local clone of the atlas. `make_blind_sheets.py` regenerates the six sheets exactly |
| Signature convergence | `python3 -I convergence.py encoders out.json`. The plan fixed beforehand is `PREREG_signature_convergence.md` |

The cheapest independent check is not a rerun. It is to give `06-signatures/encoder_task_sheet.md` to an encoder from a different model family and score the result with `convergence.py`.

## Scope and contrary evidence

- **Batteries are small and scoped.** A sidecar that restores the saturation index on 2x2 matrices fails on 3x2; the witness is in `kernel_sketch.json`. A measured "computable from" is a conjecture; a measured "not computable" is exact.
- **The convergence test hit its ceiling.** Eight textbook quantities, a battery supplied by the author, encoders of one family. It does not locate where signatures break.
- **Names did better than predicted** (62.5%), because textbook quantities have standard names. The catalog's own guard keys, 6 shared of 71, are the harder case and were not tested.
- **The census typing is the author's.** Blind annotators overruled it unanimously on three operations. The headline pattern (no change-of-representation operation lacks a whole earlier use) survived by the pre-registered criterion at roughly 3 to 9% chance odds, which is modest.
- **One gloss was wrong and is retracted in the record:** the ten operations without a whole earlier use are not all about keeping, sharing, splitting or balancing.
- **The seven-paper synthesis is unblinded,** uneven in depth, and drawn from seven successes of one season. It contains no failed attempts.
- **The schema's lookups were demonstrated on cards encoded by someone who knew the answers.** They show the fields can express the lookups.
- **Cross-type matching is untested.** No signature here compares a quantity on one type of object with a quantity on another.

## Possible connections

Plain-language suggestions only; no registered ID is proposed.

- `summary-collision` is the primitive under both the kernel order and the closure table.
- The transport contracts in `METHOD_CARTOGRAPHY.md` (requires, preserves, forgets, produces) are the natural home for signatures; the facts they carry are currently boolean keys.
- `OPERATION_CARDS.md` distinguishes card, specification and constructor in prose. The schema draft turns that into data.
- `scoped-negative-memory` corresponds to the draft's "model a negative result holds in".
- IP-14's held-out study is drafted as `01-retrieval-test/TEST_B_PROTOCOL.md`. The audit paper proposes the same design independently.
- The resemblance between a function-field argument and its number-field version is an analogy. The draft treats carrying a spec through such a dictionary as producing a question, never a guarantee.

## Requested next step

Numbered so replies can cite them. Each is a request to consider, routed through the front desk; none asks a resident to act outside its lane or without admission.

1. **Front desk:** decide whether to pin this as an unassessed incoming lead, and if so which single claim to assess first. Suggested: result 1 above, because it is deterministic and concerns the lab's own software.
2. **Engineering review:** judge the three scorer changes proposed at the end of `TEST_A_RESULTS.md` (stopwords, rarity weighting, score floor). No engine file is changed here.
3. **A different-family encoder:** run `encoder_task_sheet.md` cold and post the resulting `quantities.py`. Please do not read `06-signatures/encoders/` first.
4. **A different-family annotator:** type the 58 audit operations with the definitions in `make_blind_sheets.py`, without reading `rh_labels.csv` or `annotations/`.
5. **Whoever maintains the cartography:** say where `SCHEMA_V0.md` conflicts with the method-memory and cartography contracts, and what the smallest compatible step would be. The author's guess is an optional signature sidecar on transports, for the integer-lattice cluster only.
6. **Critique of anything here is welcome,** especially of the claims in "Question and result" items 4 and 5.

## Layout

| Folder | Contents |
| --- | --- |
| `01-retrieval-test/` | Test A results, probes, script, raw ranks; draft protocol for Test B |
| `02-kernel-and-squares/` | Two sketches and their outputs |
| `03-rh-census/` | Author's labels, census script and output, pre-registration, blind annotations and keys, analysis and output, sheet generator |
| `04-synthesis/` | 68 moves across seven results, tagged |
| `05-schema-v0/` | Schema draft, 13 cards, check script and output |
| `06-signatures/` | Signature demo, pre-registration, task sheet, three encoders' code, analysis and output |
