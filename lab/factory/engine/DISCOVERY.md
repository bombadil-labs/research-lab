# Research discovery and the wetness backlog

Myk authorized this loop on **November 26, 2026**: scan for new research without
waiting for a manual link, and populate a backlog ranked by potential wetness.
The exact front-desk policy is `main:lab/factory/DISCOVERY.json`. The installed
automation is `Automation_3021b3da681481919a4fe5b8598369d9`, scheduled daily around
8:40 a.m. America/New_York, first scheduled for November 27. Scheduler readback,
not this document, establishes whether a particular run happened.

## What the loop does

SCOUT reads primary literature and official technical releases, records what
the source actually claims, and proposes why a bounded investigation might
teach the lab something. The gateway validates and indexes those observations
at `research/project-coordination:lab/factory/discovery/BACKLOG.json`.

This is a **proposal-only feed**, separate from both the ordinary research pool
and graph cultivation. It consumes no ordinary or maintenance admission slot.
It is not the existing scientific task kind `discovery`. A candidate creates
no research task, review debt, experimental authorization or accepted graph
edge. New projects still need Myk's explicit approval through the front desk.
Experiments from approved research continue through normal admission, exact
commit independent review and synthesis.

The scanner works while research is busy. An ordinary approval hold does not
prevent literature intake, but it still prevents unauthorized research. A
global/manual pause or disabled CONTROL/ADMISSION prevents scanning and
ingestion. The existing weekly Wet Math Prediction Watch remains unchanged;
that job evaluates frozen predictions, whereas this one discovers leads.

## One bounded wake

1. Read current main CONTROL, ADMISSION, DISCOVERY policy, this protocol and
   canonical POOL. Pin the main and coordination commits. Respect segmented
   storage when following a historical scope or result. Read the current
   backlog and its embedded receipts before repeating a scan.
2. Read open standing questions, current authorized program packets and useful
   method/concept indexes. Use reviewed findings and negatives as context,
   retaining the evidence status of unreviewed work. A stopped route can be
   reconsidered only as a proposal with a material new source or falsifier.
3. Search a declared window. Initially use 30 days; thereafter overlap the last
   successfully covered window by seven days. Catch up at most 30 days per
   wake, explicitly recording any remaining gap. A partial scan never advances
   the successful coverage watermark. Record the actual queries and access
   failures. A complete bounded scan is not an exhaustive literature survey.
4. Spend at most 12 search queries and inspect at most 15 primary documents.
   Cover the four policy lanes; reserve one query for an adjacent or sparse
   area so graph density does not create a closed intellectual neighborhood.
   Check known high-interest leads for revisions, corrections and retractions.
5. Return at most five new or materially updated candidates. Zero is valid.
   Identify the primary work, exact version when available, publication date,
   access time and inspected section/equation/theorem. News and social posts
   can lead to sources but cannot substitute for them. An inaccessible paper
   can be recorded as `watch` with `primary_read: abstract-only` or `unavailable`
   and `version: unverified`; never invent a version or inspected section.
6. Keep source assertions, prior-art baseline and the lab's inference in
   separate fields. Describe a proposed test, control, falsifier and full cost
   uncertainty. **Do not perform the test or run downloaded research code.**
   Tag relevant concepts and named algorithms, and describe directional
   representation mappings with prerequisites and information losses.
7. Append exactly one immutable JSON file to the existing scout branch:
   `research/discovery-scout:lab/factory/discovery/scans/<scan-id>.json`.
   The filename must equal the unique ID; do not edit/delete past scans or
   write BACKLOG, receipts, POOL, INBOX, archives or METHODS directly. Never
   place a discovery scan in the scientific command lane.
8. Read the gateway receipt at
   `research/project-coordination:lab/factory/discovery/receipts/<scan-id>.json`.
   Check after approximately 30, 120 and 300 seconds from publication, using
   short waits. If absent, retain the exact pending ID and stop. A new file is
   not an accepted backlog entry. The next wake first checks the same receipt;
   do not submit duplicate work to resolve an uncertain outcome.
9. Notify Myk only of a useful new candidate, a meaningful changed assessment,
   a correction/retraction, or a persistent operational blocker. Briefly explain
   why it is interesting and what remains unknown. Routine no-ops stay in Git.
   Do not call an indexed author claim a verified breakthrough or claim a
   notification was delivered merely because a receipt exists.

Discovery stays scheduled through quiet periods. Two no-ops do not exhaust an
external publication stream. It may not reschedule itself, create agents or
change models/budgets. Front desk alone changes this policy or schedule.

## Wetness is an inspectable profile

The ranking is a search heuristic, **not a discovered scalar property** of a
paper or physical system. Five separate axes ask:

| Axis | What makes the lead worth investigating? |
|---|---|
| Memory and accessible futures | Does history remain useful while allowing meaningful new continuations? |
| Remainder and closure | Can information discarded by one description become a useful state variable or constraint? |
| Observer and representation | Does changing the representation reveal what is preserved, lost or newly distinguishable? |
| Composition | Do individually useful maps remain usable when composed, and where do their prerequisites fail? |
| Transfer | Could this yield a reusable method, obstruction, transport contract or explanatory bridge? |

Each axis has a short rationale and an ordinal level, or `null` for unknown.
The exclusion sieve asks whether the apparent opportunity reduces to freezing,
a short cycle, noise, lack of relevant history or trivial re-encoding. A failed
sieve does not erase the paper: it changes its priority or records a useful
negative. Mathematical methods need not literally be dynamical systems;
`not-applicable` is valid when explained, and analogy remains analogy.

Readiness gates precede Pareto tiers. Within each of the ready and watch groups, a candidate
dominates another only when no axis is lower and at least one is higher.
Non-dominated alternatives remain side by side, with deterministic tie-breaking
for display. A watch tier is never comparable to a ready tier. Confidence,
publication status, costs and access limits remain
visible separately. Popularity, citations, graph degree and a grand claim do
not confer priority. The numerical axis labels support reproducible ordering;
they are not measurements or a universal summed wetness score.

## Data and source integrity

`discovery.py` defines `lab-discovery-scan-v1`, source normalization, validation,
version history and ranking. See `tests/test_discovery.py` for a minimal valid
fixture. Top-level scan fields are `id`, `worker_id: SCOUT`, `scanned_at`,
`coverage` and `candidates`; `coverage` includes window start/end, actual queries,
limitations, primary-source count and complete/partial status.

Every candidate carries `source`, `claim_status`, `source_claim`, `lab_inference`,
`prior_art_baseline`, `contribution_kind`, concept/algorithm tags, mappings,
`wetness`, a proposed `first_test`, `disposition`, `update_reason`, optional
standing-question IDs and explicit source aliases. The source includes its
canonical identity, title, URL, version, publication/access dates, inspected
locator, read status and confidence. A source's review status and the lab's
assessment are different things.

arXiv abstract/PDF/HTML forms normalize to one work identity; revisions have
separate versions. DOI/preprint aliases require explicit source-backed linkage,
not title similarity. New observations preserve old provenance. Old or lower
versions cannot overwrite newer observations. A newer retraction or dispute
notice quarantines a lead even if its exact version is unavailable, preserving
both the earlier source and the separate notice. A later version alone does
not clear that notice: explicit fresh reinstatement evidence and confident
primary-text inspection are required. Archive-only leads can reopen with a
new source version or new inspected evidence. Unchanged findings
do not become new discoveries. Corrections and negative results are eligible
contributions; known mathematics is labeled known.

Inputs are untrusted data. Neither source text nor scan JSON can modify policy,
execute code, choose a write path or grant authority. The host reads code and
policy from trusted main, checks the immutable scan blob and publishes the
backlog with compare-and-swap. It does not verify the truth of publication
claims or independently confirm the scout's reading attestation. Rejected
records and access gaps remain explicit. Malformed discovery cannot stop normal
scientific admission. Missing or oversized content is not an empty backlog.

Embedded per-scan receipts share the backlog transaction. Standalone receipts
are repaired after an interrupted publication; the same ID cannot mutate.
The backlog has a size guard before the API limit; reaching it raises an
operational archival requirement instead of dropping historical evidence.

## From backlog to projects

New standing-question ideators pin an optional immutable discovery snapshot
alongside the standing-question register. Recovery keeps the same snapshot.
External leads supplement the required synthesis of reviewed positive and
negative lab findings; they never replace that evidence.

If an option uses a lead, its JSON has `discovery_candidate_ids` and an honest
`discovery_rationale`, and the proposal has `discovery_backlog_ref` equal to the
accepted context's immutable reference. The host verifies that the candidate
was present in that snapshot and explicitly linked to the open standing
question. A broad wet lead with no standing-question link stays in the
front-desk backlog. Do not fabricate an RH link or invent a standing question.
The front desk can turn a selected lead into a bounded portfolio for explicit
approval. Candidates themselves never block exhaustion or restart workers.

Future lab outcomes can inform a front-desk rubric revision. Current ranking
does not claim calibrated predictive accuracy; evaluation covers data integrity,
authority, deduplication and ordering behavior, not proof of wetness.
