# Standing questions and exhaustion ideation

**Delegated choice (November 27):** [PROPOSAL_SELECTION.md](PROPOSAL_SELECTION.md)
records Myk's standing authority for named residents to choose from accepted
bounded slates. This supersedes the earlier requirement to await a fresh human
choice for each such slate. The exact accepted choice and ordinary admission
are still required before execution.

**Parallel proposal preparation (November 27):** trusted CONTROL may opt into
`on_exhaustion.proposal_preparation: "parallel-maintenance-v1"`. After authorized
science and its reviews/syntheses finish, the singleton ideator can prepare a
slate while unrelated graph cultivation and exact nonexperimental method reviews
continue. The lab remains `running`; only new research awaits selection. Follow
[IDEATION_GATE.md](../IDEATION_GATE.md) for the current gate. Existing ideators
retain the policy captured by their original admission.

**Discovery integration (November 26):** [DISCOVERY.md](DISCOVERY.md) describes
the separately scheduled literature scout. New ideation contexts may contain
`discovery_context` with an immutable backlog pin. Leads are advisory and never
count as reviewed lab evidence or unfinished work. An option citing a pinned
candidate includes `discovery_candidate_ids` and `discovery_rationale`; its
proposal includes the exact `discovery_backlog_ref`. Only leads explicitly
linked to the option's open standing question can be used through this path.
Other leads remain available to the front desk without a fabricated RH link.
Old ideators retain their original context and contract.

Myk authorized this addition on **November 25, 2026**: when the lab genuinely
has no work, an ideation worker should synthesize its findings and propose new
projects that shed light on long-standing questions. The initial question was
**Human-grokkable understanding of the RH proof**.

On **December 8, 2026**, after reviewing the concentration of recent work in
small RH explanations, Myk directed a broader agenda: "we have a broader mandate
now and should pursue a wider range of topics." Register version 2 retains RH
understanding and adds capacity/representation bindings, constructive transfer,
Groovy dynamics and memory, and the utility of structural discovery. These are
durable questions for proposals, not five newly admitted research projects.

## A curiosity can outlive a project

`main:lab/factory/STANDING_QUESTIONS.json` is the front-desk-owned register.
Each entry has a stable ID, original wording, ordinary-language question,
concept tags, optional related project IDs, immutable starting sources and
constraints. Its status is `open`, `paused`, `resolved` or `retired`. Only the
user/front desk changes the register. Keep the original wording when refining
the question and increment the register version when it changes.

These entries are **proposal authority only**. They are not POOL research
questions, unprocessed research intake, ready tasks, or consumption of the
configured active-question budget. An open standing question neither keeps the lab
artificially busy nor reopens a stopped project. Ordinary reviewed continuations
within an already approved project still follow the existing automatic rules.
The accepted frozen option still needs either a gateway-accepted delegated
selection or explicit front-desk approval before it becomes active.

## Use the existing singleton ideator

Follow `PROTOCOL.md`, `IDEATION_GATE.md` and the full hydrated canonical POOL.
W1, W2 or W3 can claim the existing `ideate` role through its ordinary command
lane only after the readiness checks in `IDEATION_GATE.md`. There is no additional scheduled worker,
model change, timer, experimental authority or research capacity change.

First resolve authorized scientific work, its exact-commit reviews and syntheses,
pending intake, armed follow-ons, original-run recovery, late evidence and
decomposition. Under the parallel policy, installed maintenance and its exact
nonexperimental graph-method reviews may remain unfinished and are recorded as
background obligations. Their status and independent-review requirements remain
unchanged. Graph Validation science still blocks the gate. Without this opt-in,
installed graph cultivation must also be `idle-exhausted`, without an unresolved
scheduler effect or reconciliation, and all active tasks must finish. A free slot
alone does not establish readiness. The last admitted synthesis must record
`no_continuation=true`.

For a new ideation admission, the trusted host pins the register at an immutable
main commit. The accepted receipt and task contain `ideation_context` with that
reference and its open questions. Read the pinned register, not a later moving
version, for the proposal. Recovery of the same ideation task preserves its
original context. Ideators admitted before this rollout retain their old contract.
If no standing questions are open, wait for front-desk input rather than inventing
a replacement curiosity. A pause or approval hold still takes precedence.

## Compare opportunities across the agenda

For an ideator admitted against version 2 or later, consider **every open
question in its pinned register** before choosing the next investment. Briefly
account for each in the existing `synthesis.coverage`: a promising unresolved
question, relevant negative/stopping evidence, or why no worthwhile option is
ready. Use a bounded recent sample and relevant terminal syntheses to describe
where substantive research/discovery effort has gone and what it changed.
Compare the yield of the whole research line, not just whether the next ticket
has a different source section or control grid. Relabeling the same RH audit
with additional standing-question IDs is not diversification.

Normally offer two to four genuinely different investments across standing
questions when defensible candidates exist. A singleton remains valid when
the coverage explains why the other directions have no worthwhile ready
candidate; do not manufacture options to satisfy a quota. Prefer an
underexplored question when its expected learning is comparable. Preserve
productive depth: a substantive unresolved next step in an established line
can merit sustained attention. Recent success, easy source access and a
convenient next lemma are not sufficient reasons to keep extending the same
line; breadth is not a requirement to rotate topics after every checkpoint.

In the existing `expected_insight` and `difference_from_prior_work`, identify
the consequential uncertainty, decision or reusable capability the study could
change, including what a negative result would teach. Global novelty and a
new graph entry are not required. For familiar mathematics, name its concrete
use: a blocked construction, a disputed explanation, a missing contract or a
bounded reader-facing product. Batch neighboring explanatory slices into that
product instead of assigning each its own research/review/synthesis cycle.

### Make the research question larger than its first checkpoint when warranted

Myk's further December 8 clarification calls for deep engagement with the
frontier. Follow the
[research contract](../../../RESEARCH_CONTRACT.md#pursue-a-substantial-question-through-checkpoints).
First identify the consequential unresolved target and what the nearest primary
sources and competitive methods already settle. Treat uncertainty about prior
art explicitly; unfamiliarity to the lab is not evidence of an open problem.
An ambitious proposal can have a substantial risk of failure and still deserve
selection when its possible outcomes would change an important decision.

Use the existing fields to keep the target distinct from the first commitment:

| Field | What to communicate |
| --- | --- |
| `question` / `expected_insight` | The substantial question, its domain and what resolving it could make understandable or possible |
| `difference_from_prior_work` | The remaining bottleneck after existing results, including relevant prior art and contrary evidence |
| `first_test` | The first bounded inquiry and how its outcomes discriminate between live possibilities or prepare a necessary next step |
| `stop` | The checkpoint's effort bound, evidence for continuing or changing approach, and conditions for terminating the proposed route |

The first test may be reconnaissance, construction or proof development, with
honest partial or negative outputs. It need not solve the whole question.
Avoid an automatic "one unit, then terminal synthesis" design unless that
unit can answer the intended question or the investment itself is deliberately
limited to a standalone result. A small model can calibrate an investigation;
larger grids or more complicated notation alone do not make its continuation
worthwhile. Plan later steps from reviewed evidence, without a mandatory
roadmap, extra artifact or promise of novelty.

Use the latest relevant synthesis plus its subsequent delta; the 128-reference
limit is a ceiling, not a target. Do not re-audit the full archive merely to
recommend the next investigation. Record this comparison in existing fields;
there is no new schema, scoring service, required experiment or hard topic quota.
If no defensible option remains, preserve that finding and report it through
the existing exhaustion process rather than inventing work.

This agenda takes effect on **new ideation admissions after the update**.
Already admitted ideators and their recoveries keep their original register
pin and artifact contract. Existing selected projects and accepted slates keep
their frozen scope; the broader register does not cancel or rewrite them.

## Synthesize before suggesting

Review what the lab has already learned about each relevant standing question.
Use terminal syntheses as an index, then hydrate original records and inspect
the exact results and independent reviews needed for the argument. Include:

- Positive findings, explanatory successes and genuinely reusable methods.
- Negative findings, failed controls, scope reductions, prior-art corrections
  and the reasons earlier routes stopped.
- Remaining gaps: distinguish a missing proof step, a missing explanation, an
  untested transport and a speculative analogy.
- Prior proposal slates, user decisions and current graph/method records, so a
  new title cannot disguise a repeated agenda or a previously declined option.

Explain coverage and omissions. A previous comprehensive synthesis plus the
subsequent delta can cover older work; there is no need to re-run it or copy
every artifact. Cite actual admitted immutable results. Graph density is a
retrieval hint; it is neither evidence nor permission. Keep source-defined
assumptions and costs on candidate connections. No experiments are run in
ideation, and proposals do not become accepted graph claims.

Normally propose two to four distinct, bounded projects; one is valid when only
one deserves attention. Each option must say which open standing question it
serves, what could be learned or made possible, how it differs from earlier
work, and which checked findings motivate it. Include the first discriminating
test, effort, prior-art uncertainty and stop condition. Also name the expected
graph contribution: for example a scoped transport, obstruction, reusable
algorithm, explanatory example or corrected domain boundary. **An explicit
“none anticipated” is valid.** Do not promise novelty to satisfy this field.

An honest negative can motivate an explanatory project. A successful hypothesis
is not a prerequisite. An exhausted route needs a materially different source,
mechanism, falsifier or explanatory target before being proposed again. If no
defensible option remains, preserve that finding and report the blocker to the
front desk; do not manufacture a slate or an experiment to keep running.

## Proposal artifact contract

Append `PROPOSALS.md` and `PROPOSALS.json` under
`research/project-coordination:lab/factory/proposals/<epoch>/<run-id>/`.
The Markdown report explains the synthesis and recommended option to Myk.
For newly admitted standing-question ideators, JSON uses the following shape
(replace example IDs, commits and paths with actual admitted evidence):

```json
{
  "schema": "lab-standing-question-proposals-v1",
  "standing_questions_ref": {
    "repository": "bombadil-labs/research-lab",
    "commit": "<40-character commit from the accepted ideation context>",
    "path": "lab/factory/STANDING_QUESTIONS.json"
  },
  "synthesis": {
    "summary": "What the accumulated evidence lets us say now.",
    "coverage": "Which earlier syntheses, subsequent results and prior slates were inspected; any omissions.",
    "positive_findings": ["A specific success, or an explicit statement that none survived."],
    "negative_findings": ["A specific failure or narrowing, or an explicit statement that none was found."],
    "remaining_gaps": ["What remains unclear and why existing work does not answer it."],
    "evidence": [
      {"task_id": "<completed-task-id>", "commit": "<exact admitted result commit>",
       "path": "<admitted report_path, result_path, bundle_path or methods_path>"}
    ]
  },
  "options": [
    {
      "id": "<stable-option-id>",
      "question_id": "<new-project-id>",
      "question": "The substantial unresolved question and its scientific scope.",
      "first_test": "The first bounded inquiry, relevant controls and how its outcomes affect the larger target.",
      "stop": "The first checkpoint's effort bound, evidence for continuation or a change of approach, and conditions that end the route.",
      "standing_question_ids": ["<open-id-from-the-admitted-register>"],
      "expected_insight": "What could change in our understanding or ability to construct something, including useful failure.",
      "difference_from_prior_work": "What prior work already settles and which consequential uncertainty remains.",
      "graph_contribution": "The prospective reusable contribution, or none anticipated.",
      "evidence_task_ids": ["<completed-task-id>"]
    }
  ]
}
```

The gateway verifies the original registry pin, open question IDs, required
synthesis and option fields, and the existence of exact admitted evidence files.
A cited research/discovery result must have its own completed independent review
of that exact commit; checkpoint contributors remain excluded from reviewing it.
A failing or narrowing review is valid evidence when represented faithfully.
The host reads the fully hydrated state, including segmented history. Plans
alone are not findings. Additional primary sources and graph records can be
cited in the report, with their precise evidential status; they do not replace
the admitted prior-work basis.

These structural checks do not establish that a proposal is insightful, that
its literature survey is exhaustive or that its scientific claims are true.
Those judgments remain explicit in the synthesis and recorded selection.

Submit `propose` with current revision, existing ideator owner credentials and
`data.artifact` containing branch, commit, report_path and result_path. Verify
the accepted receipt. A parallel ideator moves the new-research gate to
`awaiting_selection` while the lab stays `running`, emits a proposal notification
and creates no research task. Authorized work, cultivation and visitors continue.
A legacy ideator instead enters global `awaiting_approval` and emits the original
registered-worker suspension intent. Manual pauses take precedence in either
policy. Do not edit POOL, archives, shared projections or pointers.

Myk's explicit front-desk approval or a resident's accepted `select_proposal`
under the enabled standing delegation can activate an option.
The approved POOL question and first planning task retain `standing_question_ids`
and the pinned register reference; the plan also retains expected insight,
difference from prior work and graph contribution. Descendants remain linked
through their ordinary `question_id` and immutable lineage. Finishing that
bounded project does not automatically resolve the broader standing question.
