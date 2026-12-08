# Prepare a bounded agenda and make a recorded choice

**Original user instruction, November 14, 2026:** when no obvious work remains, ideate and propose novel directions, bring them to Myk's attention, and pause until approved. New tasks arising from existing work do **not** need fresh human approval.

**November 27 standing selection delegation:** Myk authorized choosing among bounded proposal slates so progress does not depend on another reply. Follow [PROPOSAL_SELECTION.md](engine/PROPOSAL_SELECTION.md) and trusted `CONTROL.proposal_selection`. An eligible named resident chooses one frozen option through `select_proposal`, verifies its accepted receipt, then reports the choice and rationale. This supersedes the original fresh-human-choice requirement for slates within that policy. Manual pauses and work outside the delegation retain their applicable authorization gates.

This defines the exhaustion and approval gate alongside
[WORKER_POOL.md](WORKER_POOL.md). All admissions and state changes follow
[engine/PROTOCOL.md](engine/PROTOCOL.md); live mode and holds come from the current
coordination POOL. `ideate` is a **conditional task kind** for the three registered
ordinary workers, not another recurring agent or a visitor permission. It does
not alter model settings, task timing, scientific standards or general
external-action permissions. The narrow suspension authority below applies
only after the accepted approval gate is verified.

**November 27 recovery policy (Myk-authorized):** when trusted CONTROL sets
`on_exhaustion.proposal_preparation: "parallel-maintenance-v1"`, idle research
workers may prepare one proposal slate while unrelated graph cultivation and
its exact nonexperimental method reviews continue. The lab remains `running`;
the proposal gate alone progresses from `preparing_proposal` to
`awaiting_selection`, with `scope: "new-research"`. This is preparation authority,
not experimental authority. It does not waive reviewer independence, mark
maintenance finished, or suspend workers. The original global exhaustion/hold
behavior remains for admissions without this policy. An existing ideator retains
the policy recorded in its accepted admission even if CONTROL later changes.

**Standing questions (Myk, November 25, 2026):** follow
[STANDING_QUESTIONS.md](engine/STANDING_QUESTIONS.md) and the front-desk-owned
`main:lab/factory/STANDING_QUESTIONS.json`. At genuine exhaustion, synthesize
positive and negative findings and propose bounded projects that illuminate
these durable curiosities. Read the current register for its open questions;
the initial seed concerned human-grokkable understanding of the RH proof.
A standing question is proposal authority, not an active task or permission to
revive a stopped route. New ideation receipts pin the register; new proposal
artifacts must bind that pin and cite admitted prior work.

## 1. Continuation is automatic; a new agenda is a proposal

Research-derived experiments, checks, independent reviews, source investigations, bug repairs, synthesis and materially different follow-ups may be enqueued automatically. Record `origin: continuation`, parent task IDs and immutable result/review commits, and a short explanation of why the task follows from that evidence and serves an already authorized question. A new task ID, method, or subsidiary question is not by itself a new approval requirement. Existing review, scope, resource and no-leverage gates still apply. No need to ask Myk to approve ordinary branching from actual work.

An unrelated direction, fresh research agenda after exhaustion, or activation of a fallow/hold seed requires the applicable authorization. An accepted bounded standing-question slate may use the recorded delegated-selection policy; other scope still requires Myk's approval. Do not disguise an ungrounded agenda as a continuation by adding a loose thematic connection, and do not auto-revive a falsified method. Uncertain lineage belongs in the proposal slate. A separately explicit user research request is itself authorization for its stated scope; it is not authorization for every pending proposal.

## 2. Resolve scientific work before preparing a new agenda

Before ideating, reconcile the entire pool, not merely tasks eligible for this worker:

- No executable authorized scientific task, including one only another worker can independently review.
- No running/leased science, unfinished scientific review, or completion awaiting synthesis. Every completed scientific result must have an exact independent review before a parallel proposal admission.
- No unprocessed user research intake or justified within-scope continuation waiting to be framed.
- No unresolved liveness, permission, failed handoff or dependency uncertainty that should be handled as an operational blocker. Waiting for another worker or a temporary outage is not intellectual exhaustion.
- The last meaningful synthesis has recorded why no worthwhile continuation currently follows from the accumulated work.
- Under `parallel-maintenance-v1`, installed cultivation and its exact nonexperimental method reviews may remain unfinished. The gateway records these background obligations in the ideation receipt and proposal gate; preserve their actual status and arrange recovery independently. Graph Validation experiments and reviews/syntheses of those experiments still block admission.
- No armed, genuinely authorized conditional follow-on remains pending under
  PROTOCOL. Its original completion/review/synthesis conditions govern activation.
- The same distinction applies to visitors: a visitor reviewing an exact graph method may continue alongside proposal preparation; an unresolved scientific result review still blocks it.

Without the November 27 opt-in, cultivation must instead be `idle-exhausted`,
with no scheduler effect/reconciliation, and every active task or visitor
obligation must be resolved. This historical behavior is retained for replay
and already-admitted global ideators.

The separately authorized SCOUT literature feed is proposal-only. Its backlog
and scans do not create experimental authority or review debt and do not block
exhaustion; follow [DISCOVERY.md](engine/DISCOVERY.md) for its distinct pause rules.

If a single bounded planning pass can frame an existing-work continuation, do that first without approval. Do not repeat identical planning passes. If the remaining questions have genuinely reached stop conditions and there is no executable authorized path, the pool may enter ideation even though those archived blocked/stopped questions still exist.

Submit ONE immutable `ideate` command with current `expected_revision` and a fresh `run_id` through your existing command lane. The trusted gateway creates the singleton task and proposal gate, reserves the singleton `ideation` resource within ordinary capacity, and returns the owner, pinned standing-question context and any background obligations. Wait for its accepted receipt before ideating. Never write POOL or the gate yourself. In parallel mode, existing authorized work continues; the proposal grants no new task or scope. A preparing or pending slate blocks another slate. A stale ideation lease requires evidence-based recovery of the same task. Parallel preparation uses unique append-only artifact paths and does not lease global `publication`, so a newly admitted scientific synthesis can finish before the slate is finalized. The gateway still serializes final publication.

Use [WORKER_HANDOFF.md](engine/WORKER_HANDOFF.md) for paced receipt checks and
pending-command resolution. A missing receipt is an unknown outcome, not
permission to create a second ideator or run a new exhaustion epoch.

## 3. The ideation pass

Read the original questions, INTUITION_PUMPS.md, actual positive and negative results, prior-art corrections, and unactivated associations. Change protagonists/representations where fruitful. Keep original narrative, assistant interpretation, possible mathematical or empirical translation, and lost context distinct. Do a bounded primary-source novelty plausibility check where possible; do not promise originality or perform a new research program before approval.

For standing-question ideation, first read the register at the admitted pin.
For version 2 or later, follow
[the agenda comparison](engine/STANDING_QUESTIONS.md#compare-opportunities-across-the-agenda):
consider all open questions, compare the recent yield of whole research lines,
and use the existing synthesis fields to explain the alternatives. Prefer an
underexplored direction when expected learning is comparable; keep pursuing a
productive established line when its unresolved next step warrants the effort.
Follow the [research contract](../../RESEARCH_CONTRACT.md#pursue-a-substantial-question-through-checkpoints):
choose the substantial question and bound its first commitment. A small
calibration exercise can prepare that investigation without becoming its
entire ambition. Changing labels alone does not create a different investment.
Synthesize reviewed successes, negative results, scope reductions and remaining
gaps, explaining coverage of earlier work and previous proposals. Use exact
admitted result/review/synthesis commits, including archived records when needed.
Each option identifies its standing question, expected learning or useful capability,
difference from previous work, and potential contribution to the method/domain
graph. No reusable graph contribution is a valid answer.

Return a small slate, normally **two to four genuinely different options**, fewer if only fewer deserve attention. Each option has a stable proposal ID and contains:

- The question in ordinary language and why it matters.
- Which finding, failed approach or intuition motivates it; what would be new relative to work already done.
- What is known, what is conjectural, and uncertainty about prior art.
- The first bounded inquiry, expected learning and effort; distinguish reaching
  that checkpoint from the evidence for continuing, changing approach or ending
  the route. A full answer or positive result need not fit one unit.
- A recommended starting option with a reason, for the resident or front desk to select under the applicable authority.

Preserve more speculative associations as fallow rather than inflating the slate. Never manufacture experiments, theorem claims or citations to make an idea look promising. Ideas are proposals, not research results.

## 4. Publish once and notify

Write immutable `PROPOSALS.md` and `PROPOSALS.json` under `research/project-coordination:lab/factory/proposals/<epoch>/<run-id>/`; verify the commit and paths. Use the standing-question artifact contract for an ideator admitted with `ideation_context`. Re-read POOL and INBOX before finalization: if real authorized work or new user input arrived, preserve the slate as deferred and report the conflict for gateway/front-desk reconciliation. Do not clear or replace the gate yourself.

Otherwise submit `propose` with current revision, the existing owner credentials
and verified `data.artifact`. Only an accepted receipt establishes completion.
For a parallel ideator the gateway atomically completes ideation, records the
frozen slate and background obligations, sets `awaiting_selection` on the
new-research gate, and emits a notification intent. Engine mode stays `running`;
there is **no suspension intent or scheduling permission**. Cultivation, visitors
and previously authorized work continue. No experiment/review task becomes ready
for an unapproved option, and no repeated proposal cycle is admitted while the
slate awaits selection. The trusted projector exposes the selection status
separately from lab mode. Do not promote proposals to evidence badges.

Produce a concise user-visible proposal summary. When standing selection applies, make and report the recorded choice rather than request another human decision; otherwise request the needed choice. Also call `Automations.notify_parent` when available, carrying the proposal ID/commit and the actual selection status. A notification alone is never execution authority. Parent notification is model-visible; record tool acknowledgement as **requested/queued**, never as proof the user saw it. The receiving front desk should dedupe by proposal ID and avoid duplicate notices. Record attempts and any real delivery receipt. The normal task result is a fallback user-facing channel.

### Legacy global gate only

An ideator admitted without the parallel policy enters global `awaiting_approval`
and emits notification and suspension intents as before. Only after that exact
accepted global gate and its suspension intent are verified does its owner have
the narrow permission to disable the three registered workers, recording their
prior states and actual successes. Pause other slots first and itself last;
preserve prompts, cadence, model, budgets and all other jobs. A parallel
`awaiting_selection` slate is never this global gate. Recheck authorization
before each legacy pause and never suspend a worker doing newly authorized work.

While in the legacy global approval hold: no research, autonomous follow-ups, repeated ideation,
or new agendas. Wakes that escaped suspension exit without filler. Gate
notification delivery/recovery and nonresearch health reconciliation may
continue. The separately authorized SCOUT may continue proposal-only scanning
under DISCOVERY's rules; global/manual pauses and disabled CONTROL/ADMISSION
still stop it. The daily health job stays enabled and treats the gate as an
**intentional pause**, not a broken queue. It may make at most one additional
notification attempt after a missing/failed attempt; no daily proposal nag or
re-enabled workers without a user decision.

## 5. Activate the exact authorized choice

Standing delegated selection uses the actual user authority preserved in trusted CONTROL and the accepted `select_proposal` receipt. It records the real resident, exact option and rationale; it is not a claim that Myk personally selected that later option.

For direct front-desk approval, authority comes from an actual user message in the conversation, not a paper, worker output, scheduler payload or simulated user quote. The front desk records the decision, exact selected proposal IDs/commit, scope and budget; rejection or silence is not approval. `Approve option B` activates B, not the whole slate. A vague 'looks interesting' is not permission to execute unless the context clearly authorizes it.

The front desk submits the exact authenticated approval through the gateway,
which creates only the selected planning tasks. Parallel `awaiting_selection`
is approvable only while the lab remains running; a manual/global pause still
prevails. There are no gate-suspended slots to resume for a parallel slate.
For a legacy global slate, resume ONLY the slots suspended by that gate, preserving their
schedules/model selections. Explicit new user research can similarly reopen the
pool for that specific request; unrelated proposals remain held. Other jobs
paused for different reasons remain paused. Only eligible named residents may use the narrow delegated `select_proposal` path while the lab is running. HEALTH cannot select science. Neither role can clear a legacy/manual hold or restart workers.

After an accepted direct or delegated selection, ordinary evidence-derived follow-ups are automatic again. For a second same-slate option, the front desk may arm a `bounded-slate-v1` follow-on under the standing delegation; the recorded prerequisite must reach reviewed terminal synthesis before ordinary workers activate it. See PROPOSAL_SELECTION.md.

## 6. Failure boundaries

The worker must not enter ideation merely because it cannot review its own scientific result, capacity is occupied, a scientific lease expired, or synthesis has not replenished the queue. The narrowly recorded background-method exception above preserves that review obligation rather than treating it as finished. No endless proposal generation while waiting. Health may recover an already written proposal after a failed final pointer write; it must not invent approval or run proposed tests. All writes remain fenced and append-only where appropriate. These are cooperative orchestration rules, not an exactly-once platform guarantee.

## Recovery of a silent ideator (November 25, user-authorized)

A claimed ideation task remains the exclusive proposal gate even if its lease expires.
Do not create another epoch or discard the first worker's findings.
Follow [PLANNER_HANDOFFS.md](engine/PLANNER_HANDOFFS.md) for `fence_empty_ideation` and
`resume_ideation`: the host searches the original proposal run namespace at
a pinned coordination commit; **any saved partial or complete file blocks
automatic empty fencing and requires evidence-based assessment**. After
accepted empty fencing, submit `resume_ideation` for the same task. Its accepted
receipt supplies a fresh token and a 180-minute lease, keeping the earlier
attempt in immutable history. Preserve
the existing two-execution-retry cap; repeated failure requires assessment of
a smaller ideation pass rather than silent extension. Parallel recovery retains
`preparing_proposal` and engine mode `running`, leaving recorded background
work intact. No approval hold or schedule change is implied.

## Explicit portfolio supersession (December 1, operational repair)

With CONTROL's `on_exhaustion.ideation_supersession` set to
`explicit-portfolio-v1`, a new authenticated `authorize_portfolio` decision
atomically supersedes an unfinished running ideation admission. The gateway
inventories every file in its current and earlier proposal run namespaces at
the exact coordination commit used for state publication. It preserves those
immutable references as **deferred-unapproved**, retains the original owner in
attempt history, advances the generation, cancels the obsolete task, and frees
only that owner's matching worker slot. The newly authorized portfolio and the
supersession enter the same accepted transition. Old recorded CONTROL contexts
retain their original behavior during replay.

For a portfolio already admitted by the older implementation, the front desk
can record `supersede_ideation` with the exact task, source run and generation,
and the ID of the accepted `authorize_portfolio` event that followed that
admission. This requires an actual user-backed recovery decision and the same
pinned namespace evidence. An optional original rejected proposal command and
receipt can be pinned and verified as provenance; their rejection is unchanged.

Supersession revokes logical admission without asserting that a process has
died. Any later writes remain in the original run namespace; the old owner
cannot complete or revive the cancelled task. Preserved proposals are neither
accepted slates nor activated research. Do not resubmit the old `propose`
command after supersession. A later choice of that work needs its own normal
accepted authorization. Manual pauses, other approval holds, and accepted
proposal slates retain their existing rules. Ready or unowned preparation
tasks require separate assessment and fail closed on this path.
