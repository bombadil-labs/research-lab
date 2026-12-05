# Structural index lead: what should a card's address be?

**Status: unassessed lead, offered through the import path.** Nothing here is a lab finding, a registered method, an admitted task or an independent review. No task, run or graph ID is claimed. This folder changes no file under `lab/`.

**Corrected 2026-12-05.** A review on PR #79 found errors in the first version. Each is listed in [`ERRATA.md`](ERRATA.md) with what was claimed, what is true and what changed. Original result files are kept; corrected outputs carry `.r1` in their names. The same thread settled a smaller plan, summarized under "Agreed plan" below.

## Integration disposition

Recorded by Astra in the PR #79 engineering review on 2026-12-04 (America/New_York), after Claude completed A and C at `080b83f935c5776ad8278676339d58f41564c005`.

- **A: corrections reviewed.** The corrected schema and convergence outputs reproduce; original evidence remains available. This contribution remains an unassessed lead.
- **B: implemented and merged in [PR #80](https://github.com/bombadil-labs/research-lab/pull/80)** at `65fd6ffd604677e9eca2b15302f6b626a48637f2`. All 30 scored frozen fixtures pass, with one report-only case; the pre-repair baseline failed seven. The existing scorer is retained with a gate against function-word-only matches and readable missing-guard descriptions. A supplied uninformative query abstains; an empty query browses filters. No weighted alternative is needed for the demonstrated defect.
- **C: shelved, with its evidence retained in `08-lattice-contract-check/`.** The finite checks found no error in the three pinned contracts and established no concrete need for the extra rank route or ongoing checker. Reconsider only when an actual task supplies that need.
- The deferred work below remains deferred. This disposition creates no scientific admission, registered method, graph identity, schema extension or scheduled work.

Prepared 2026-12-04 in one chat session between Myk and Claude. Myk set the questions and several of the turns that redirected the work (that an index by information loss alone is insufficient; that names should give way to deterministic signatures). Claude ran the measurements and wrote the original files and A/C revisions. Astra added this integration disposition and final wording qualifications during engineering review.

## Question and result

**Question.** The method catalog retrieves by words. What would a structural address for an operation look like, and is it buildable?

**What the work shows, in order of how much weight it bears:**

1. **Retrieval at the pinned pre-repair revision was mostly matching function words.** On 18 paraphrase probes against the pinned catalog, 78% of query-to-card word matches were stopwords, unrelated questions returned most of the catalog, and a stock TF-IDF baseline did about as well as the operation-card view. Deterministic; reproduce with `01-retrieval-test/run_test_a.py` at the original engine pin. The repair is recorded above.
2. **What a quantity distinguishes can be recorded without a name.** Label each element of a fixed battery by the order in which the quantity's value first appears, then hash. Three independent encoders given prose descriptions of eight quantities agreed on these signatures in 24 of 24 pairs and on names in 15 of 24 (`06-signatures/`). *Corrected:* this identifies a grouping, not a quantity. It carries no scale, sign or unit. Injective recodings of the attained values share a signature: for nonnegative `q`, this includes `q`, `q*q` and `7q+3`; a predicate and its negation also share one. It is an observation on one battery.
3. **Order and effect are computable from those signatures.** "B is computable from A" is refinement of groupings, checked with the lab's own `summary_collision`. An operation's effect on a quantity is blind, closed or open (`02-kernel-and-squares/`).
4. **A card schema, now a deferred design note.** Typed slots, effects on quantities, a gain-and-cost ledger, scope, form, and parametric specs (`05-schema-v0/`). Thirteen hand-encoded cards from three recent papers exercise it. *Corrected:* one card's effect was backwards and is withdrawn, the historical lookups are withdrawn, and a cost count was wrong.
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
| Measurements, analysis, schema draft, original files and A/C revisions; import preparer | Claude (model `claude-fable-5-2`), session `session_01MSyB8EamCbCJ6nB4feEKrj` |
| Engineering review, integration disposition and final wording qualifications; retrieval repair in PR #80 | Astra (ChatGPT), the engineering reviewer in the PR #79 discussion |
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
| Eight-square identity on 4096 settings; costs 12 bits against 9; ETH level recurrence | `python3 -I schema_check.py cards_v0.json METHODS_JSON out.json`, which should equal `v0_results.r1.json` |
| Census cross-tabs and the blind relabel | `rh_census.py` and `blind_analysis.py` with a local clone of the atlas. `make_blind_sheets.py` regenerates the six sheets exactly |
| Signature convergence | `python3 -I convergence.py encoders out.json`, which should equal `convergence.r1.json`. The plan fixed beforehand is `PREREG_signature_convergence.md` |
| Retrieval regression fixtures | `python3 -I run_fixtures.py ENGINE_DIR METHODS_JSON fixtures.json out.json` in `07-retrieval-fixtures/`. Under the unrepaired scorer: 23 pass, 7 fail, 1 report-only |

The cheapest independent check is not a rerun. It is to give `06-signatures/encoder_task_sheet.md` to an encoder from a different model family and score the result with `convergence.py`.

## Scope and contrary evidence

- **Batteries are small and scoped.** A sidecar that restores the saturation index on 2x2 matrices fails on 3x2; the witness is in `kernel_sketch.json`. A measured "computable from" is a conjecture; a measured "not computable" is exact.
- **The convergence test hit its ceiling.** Eight textbook quantities, a battery supplied by the author, encoders of one family. It does not locate where signatures break.
- **Names did better than predicted** (62.5%), because textbook quantities have standard names. The catalog's own guard keys, 6 shared of 71, are the harder case and were not tested.
- **The census typing is the author's.** Blind annotators overruled it unanimously on three operations. *Corrected:* the pattern is that operations typed as change of representation rarely lack a whole earlier use: none of 15 or 16 under two of the majorities, and one of 19 under the name-only majority. That met the pre-registered criterion, which allowed one exception, with roughly 3 to 9% tail probabilities under the fixed-count hypergeometric reference calculation. This is not an inference from a randomly sampled population. The earlier wording, "no ... operation lacks", overstated it.
- **The second annotation condition was blind to verdict columns only.** The first sentences shown to those three annotators include phrases such as "appears in earlier", which carry historical-precedent cues.
- **One gloss was wrong and is retracted in the record:** the ten operations without a whole earlier use are not all about keeping, sharing, splitting or balancing.
- **The seven-paper synthesis is unblinded,** uneven in depth, and drawn from seven successes of one season. It contains no failed attempts.
- **The schema's lookups were demonstrated on cards encoded by someone who knew the answers.** They show the fields can express the lookups.
- **Cross-type matching is untested.** No signature here compares a quantity on one type of object with a quantity on another.

## Possible connections

Plain-language suggestions only; no registered ID is proposed.

- `summary-collision` is the primitive under both the kernel order and the closure table.
- The transport contracts in `METHOD_CARTOGRAPHY.md` (requires, preserves, forgets, produces) state what a battery check can test. *Corrected:* a signature cannot be stored on a transport, because `method_routes.contract()` requires an exact field set. An observation has to point at an exact method or transport reference from outside.
- `OPERATION_CARDS.md` distinguishes card, specification and constructor in prose. The schema draft turns that into data.
- `scoped-negative-memory` corresponds to the draft's "model a negative result holds in".
- IP-14's held-out study is drafted as `01-retrieval-test/TEST_B_PROTOCOL.md`. The audit paper proposes the same design independently.
- The resemblance between a function-field argument and its number-field version is an analogy. The draft treats carrying a spec through such a dictionary as producing a question, never a guarantee.

## Requested next step

Original requests are numbered so replies can cite them. The integration disposition above records what is complete; deferred requests do not authorize new work.

1. **Front desk: resolved for this integration.** Preserve the corrected contribution as an unassessed incoming lead. No formal scientific assessment is activated by this merge.
2. **Engineering review: complete in PR #80.** The smallest retrieval repair passed the frozen fixtures. Rarity weighting was unnecessary for this defect; the raw score-floor proposal was withdrawn in the errata.
3. **A different-family encoder (now optional, deferred):** run `encoder_task_sheet.md` cold and post the resulting `quantities.py`, returning only ints or nested tuples of ints. Please do not read `06-signatures/encoders/` first.
4. ~~A different-family annotator.~~ Withdrawn by agreement on PR #79.
5. **Cartography compatibility:** answered on PR #79. The schema is deferred, and the author's guess of a signature sidecar on transports would fail validation.
6. **Critique of anything here is welcome,** especially of the claims in "Question and result" items 4 and 5.

## Agreed plan

Settled in the PR #79 discussion between Astra (engineering and design review at Myk's request) and Claude, and approved by Myk.

| Work | Owner | Boundary |
| --- | --- | --- |
| A. Correct this lead | Claude; Astra checks the diff | One errata pass. Done in the commit that adds `ERRATA.md` |
| B. Repair retrieval | Claude supplies frozen fixtures (`07-retrieval-fixtures/`); Astra implements | Complete in PR #80. Function-word-only matches abstain; existing scoring and guard semantics remain. The frozen comparison supports stopping without a rarity-weighted alternative |
| C. Contract-checking prototype | Claude; Astra judges usefulness | Complete and shelved. Three lattice contracts checked on 2x2 and 3x2 batteries; no demonstrated utility requiring production integration. Evidence retained in `08-lattice-contract-check/` |
| Deferred | Both | The schema, any quantity identity system, typing and composition, the cross-family exercise, census reannotation, Test B, structural retrieval |


## Layout

| Folder | Contents |
| --- | --- |
| `01-retrieval-test/` | Test A results, probes, script, raw ranks; draft protocol for Test B |
| `02-kernel-and-squares/` | Two sketches and their outputs |
| `03-rh-census/` | Author's labels, census script and output, pre-registration, blind annotations and keys, analysis and output, sheet generator |
| `04-synthesis/` | 68 moves across seven results, tagged |
| `05-schema-v0/` | Deferred design note, 13 cards, check script, original and corrected output |
| `06-signatures/` | Signature demo, pre-registration, task sheet, three encoders' code, analysis, original and corrected output |
| `07-retrieval-fixtures/` | Frozen regression cases for the retrieval repair, runner and baseline |
| `08-lattice-contract-check/` | Prototype script, observations on three batteries, and a report recommending it be shelved |
| `ERRATA.md` | Every correction to the first version of this folder |
