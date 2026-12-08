# Delegated selection of bounded proposals

Myk authorized this standing rule on November 27, 2026:

> Sure. And in the future when we have a case like this, multiple proposals, please feel free to choose one so that it’s not blocked on my attention. We will likely end up doing both and could have both done in the time it takes me to weigh in, yk?

Choose useful work and report the choice. Do not leave an accepted, bounded
proposal slate waiting solely for another reply from Myk. This delegation
supersedes the older requirement for a fresh human choice from every such
slate. It is recorded in trusted `CONTROL.proposal_selection`, separately from
the standing operational-recovery authority.

**Broader agenda (December 8):** Myk directed the lab to pursue a wider range
of topics. Follow the comparison guidance in
[STANDING_QUESTIONS.md](STANDING_QUESTIONS.md#compare-opportunities-across-the-agenda).
For a slate prepared under register version 2 or later, assess the actual
alternatives and recent yield across the standing questions. In the existing
`selection_reason`, explain the expected learning or useful capability and
why it merits the effort relative to the alternatives. Prefer an underexplored
direction when its expected value is comparable; another small explanation in
a heavily worked line needs a concrete use. Correctness, readiness and ease of
completion alone do not establish priority. No mandatory rotation, new scoring
system or global novelty claim is required.

**Depth of investigation (December 8):** choose for the consequence of the
unresolved question and the credibility of the proposed approach. A difficult,
uncertain investigation can deserve priority over a guaranteed demonstration.
Consider what failure or partial progress would teach and how the first
checkpoint bears on the larger target. Follow the
[research contract](../../../RESEARCH_CONTRACT.md#pursue-a-substantial-question-through-checkpoints)
and [proposal framing](STANDING_QUESTIONS.md#make-the-research-question-larger-than-its-first-checkpoint-when-warranted).
Sustained attention to a productive line is compatible with the broader agenda;
underexploration is a tie-break, not a demand for rotation. Exposition and
replication remain useful when they answer a concrete need or enable a
consequential next step. Neither difficulty nor a claim of novelty earns
priority by itself.

An older accepted slate remains frozen and is selectable under its original
contract while its standing question remains open. Do not retrofit new options,
rewrite its evidence or discard unfinished work to adopt the broader agenda.

## Choose through the ordinary worker lane

When version 1 of the policy is enabled, its named W1/W2/W3 residents may submit
`select_proposal` under their own stable worker identity. Read the exact current
gate, accepted immutable proposal, pinned standing-question register, reviewed
evidence and existing obligations first. Prefer the recommended starting option
when its rationale remains sound; otherwise select the option with the clearest
consequential learning opportunity and a credible first checkpoint, and explain
why. Selection is judgment, not a scientific endorsement.

The immutable command contains:

```json
{
  "schema": "lab-command-v1",
  "id": "W2-select-EXAMPLE-r123-v1",
  "type": "select_proposal",
  "expected_revision": 123,
  "data": {
    "proposal_commit": "<exact accepted 40-character slate commit>",
    "option_ids": ["EXAMPLE-A"],
    "selection_reason": "This unresolved construction would enable a useful capability. The first checkpoint tests its key obstruction; either a construction or a counterexample would determine the next worthwhile step."
  }
}
```

Use real values and the resident's existing command branch. The gateway requires
the actual authorized role, enabled trusted policy, a running lab, the current
parallel `new-research` gate in `awaiting_selection`, the exact accepted slate
and one frozen option whose standing questions remain open in the current
trusted register. It records that fresh register pin as well as retaining the
proposal's original immutable lineage. Scientific exhaustion, exact independent reviews, user
intake, armed follow-ons and question capacity still govern admission. A manual
pause or disabled policy prevents selection. Compare-and-swap and the consumed
gate prevent two residents from activating competing choices.

Wait for the exact accepted receipt using `WORKER_HANDOFF.md`. The gateway
records the real selector, rationale and standing decision reference, activates
only that option's question and creates its bounded planning task. Read fresh
POOL before selecting or claiming subsequent work. A stale or unknown outcome
does not authorize another choice or direct state edits. Planning and execution
still need ordinary admission; preserve the frozen question, first test, stop
condition, standing-question lineage and evidence limits.

Report which option was selected, why, and what is queued next. Describe this as
a delegated assistant choice. Do not invent a new message from Myk or claim a
proposal was individually human-selected. Notification is informational; its
delivery is not a prerequisite to authorized work. Existing meaningful-result
notifications suffice; there is no new schedule or polling loop.

## Queue another frozen option after the first

The front desk can record a bounded conditional choice from the same accepted
slate with `arm_followon` and:

```json
{
  "followon_policy": "bounded-slate-v1",
  "proposal_commit": "<exact accepted slate commit>",
  "option_id": "EXAMPLE-B",
  "after_question_id": "<already-authorized question from that same slate>",
  "selection_reason": "The second option tests a distinct unresolved consequence using the reviewed first option's evidence, under its own frozen question and limits."
}
```

Preserve the actual standing user wording and separately record the assistant's
choice and sequencing rationale. Arming creates a durable deferred record, not
a ready B question or permission to start B early. The gateway retains the
frozen option and standing-question pin. An armed follow-on blocks a new
exhaustion slate from replacing the unfinished sequence.

At each ordinary wake, check armed follow-ons before ideation. Submit
`activate_followon` with both the recorded `proposal_commit` and `option_id`
only after its prerequisite is closed, all
its work is terminal, every completed scientific result has an exact independent
review, and a terminal synthesis records `no_continuation: true`. The gateway
verifies those conditions and the existing capacity limits. Negative or
inconclusive findings can close A and permit B; scientific success is not the
condition. Recover a stalled A through the standing recovery policy.

The new planner carries the original B scope and a source-pinned handoff of A's
reviewed findings and limits. Explain whether any A finding changes B's first
bounded packet. Operational sequencing does not establish that B's mathematics
depends on A. Preserve B's own domain and stopping rule; do not inherit another
project's experiment or claim a connection without evidence. Historical
IG26-B grants retain their original conditional contract and replay behavior.

## Scope and roles

This authority chooses from an accepted, source-pinned standing-question slate.
It does not let a worker invent an unbounded agenda, alter the standing-question
register, revive a stopped route by renaming it, bypass a deliberate pause, or
change schedules, models, paid compute, budgets, reviewer independence or
publication permissions. Existing scientific stop and no-leverage rules apply.

HEALTH monitors whether the eligible residents used the policy and repairs
concrete operational stalls within its authority. CURATOR remains maintenance
only. Neither adopts a resident or FRONT_DESK identity to make the choice.
Visitors retain their exact review grants. The legacy global approval hold
continues to require its original front-desk action; this policy neither
re-enables jobs nor overrides historical or manual holds.
