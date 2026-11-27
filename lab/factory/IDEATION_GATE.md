# Final role: ideate, propose, then wait for Myk

**User instruction, November 14, 2026:** when no obvious work remains, ideate and propose novel directions, bring them to Myk's attention, and pause until approved. New tasks arising from existing work do **not** need fresh human approval.

This defines the exhaustion and approval gate alongside
[WORKER_POOL.md](WORKER_POOL.md). All admissions and state changes follow
[engine/PROTOCOL.md](engine/PROTOCOL.md); live mode and holds come from the current
coordination POOL. `ideate` is a **conditional task kind** for the three registered
ordinary workers, not another recurring agent or a visitor permission. It does
not alter model settings, task timing, scientific standards or general
external-action permissions. The narrow suspension authority below applies
only after the accepted approval gate is verified.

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

An unrelated direction, a fresh research agenda after exhaustion, or activation of a fallow/hold seed requires Myk's approval. Do not disguise an ungrounded agenda as a continuation by adding a loose thematic connection, and do not auto-revive a falsified method. Uncertain lineage belongs in the proposal slate. A separately explicit user research request is itself authorization for its stated scope; it is not authorization for every pending proposal.

## 2. True exhaustion, not an empty slot

Before ideating, reconcile the entire pool, not merely tasks eligible for this worker:

- No executable authorized task, including one only another worker can independently review.
- No running/leased work, in-progress experiment, unfinished review, or completion awaiting synthesis.
- No unprocessed user research intake or justified within-scope continuation waiting to be framed.
- No unresolved liveness, permission, failed handoff or dependency uncertainty that should be handled as an operational blocker. Waiting for another worker or a temporary outage is not intellectual exhaustion.
- The last meaningful synthesis has recorded why no worthwhile continuation currently follows from the accumulated work.
- Installed graph cultivation is `idle-exhausted`, with no unresolved scheduler effect or reconciliation. Maintenance and ordinary research both participate in the exhaustion check.
- No armed, genuine user-approved conditional follow-on remains pending under
  PROTOCOL. Its original completion/review/synthesis conditions govern activation.
- No bounded visitor review or visitor recovery blocker remains unresolved.

The separately authorized SCOUT literature feed is proposal-only. Its backlog
and scans do not create experimental authority or review debt and do not block
exhaustion; follow [DISCOVERY.md](engine/DISCOVERY.md) for its distinct pause rules.

If a single bounded planning pass can frame an existing-work continuation, do that first without approval. Do not repeat identical planning passes. If the remaining questions have genuinely reached stop conditions and there is no executable authorized path, the pool may enter ideation even though those archived blocked/stopped questions still exist.

Submit ONE immutable `ideate` command with current `expected_revision` and a fresh `run_id` through your existing command lane. The trusted gateway creates the singleton task and approval gate, reserves `[publication, ideation]`, and returns the owner and pinned standing-question context. Wait for its accepted receipt before ideating. Never write POOL or the gate yourself. Other workers do not start new scientific tasks while this gate is active. They can check health without stealing the claim. A stale ideation lease requires evidence-based recovery; it does not authorize another slate.

Use [WORKER_HANDOFF.md](engine/WORKER_HANDOFF.md) for paced receipt checks and
pending-command resolution. A missing receipt is an unknown outcome, not
permission to create a second ideator or run a new exhaustion epoch.

## 3. The ideation pass

Read the original questions, INTUITION_PUMPS.md, actual positive and negative results, prior-art corrections, and unactivated associations. Change protagonists/representations where fruitful. Keep original narrative, assistant interpretation, possible mathematical or empirical translation, and lost context distinct. Do a bounded primary-source novelty plausibility check where possible; do not promise originality or perform a new research program before approval.

For standing-question ideation, first read the register at the admitted pin.
Synthesize reviewed successes, negative results, scope reductions and remaining
gaps, explaining coverage of earlier work and previous proposals. Use exact
admitted result/review/synthesis commits, including archived records when needed.
Each option identifies its standing question, expected explanatory gain,
difference from previous work, and potential contribution to the method/domain
graph. No reusable graph contribution is a valid answer.

Return a small slate, normally **two to four genuinely different options**, fewer if only fewer deserve attention. Each option has a stable proposal ID and contains:

- The question in ordinary language and why it matters.
- Which finding, failed approach or intuition motivates it; what would be new relative to work already done.
- What is known, what is conjectural, and uncertainty about prior art.
- The first bounded discriminating test, expected learning, effort category, and stop condition.
- A recommended starting option with a reason; no pressure to choose one.

Preserve more speculative associations as fallow rather than inflating the slate. Never manufacture experiments, theorem claims or citations to make an idea look promising. Ideas are proposals, not research results.

## 4. Publish once, notify, suspend research

Write immutable `PROPOSALS.md` and `PROPOSALS.json` under `research/project-coordination:lab/factory/proposals/<epoch>/<run-id>/`; verify the commit and paths. Use the standing-question artifact contract for an ideator admitted with `ideation_context`. Re-read POOL and INBOX before finalization: if real authorized work or new user input arrived, preserve the slate as deferred and report the conflict for gateway/front-desk reconciliation. Do not clear or replace the gate yourself.

Otherwise submit `propose` with current revision, the existing owner credentials
and verified `data.artifact`. Only an accepted receipt establishes completion.
The gateway atomically completes ideation, records the frozen slate and enters
`awaiting_approval`, emitting notification and suspension intents. No
experiment/review task becomes ready for an unapproved option, and no scientific
review or new planning cycle is spawned automatically. The trusted projector
owns shared displays and pointers. Do not promote proposals to evidence badges.

Produce a concise user-visible proposal summary with the choice requested. Also call `Automations.notify_parent` when available, carrying the proposal ID/commit and an explicit instruction to surface the slate, not execute it. Parent notification is model-visible; record tool acknowledgement as **requested/queued**, never as proof the user saw it. The receiving front desk should dedupe by proposal ID and avoid duplicate notices. Record attempts and any real delivery receipt. The normal task result is a fallback user-facing channel.

After durable `awaiting_approval` is verified, the ideation owner has ONE narrow scheduling permission: call `Automations.update(is_enabled=false)` for the three pool worker IDs in CONTROL, recording the previous enabled states and actual successes. Pause other slots first and itself last. Do not change prompts, cadence, model, budgets, other jobs, or the daily health scan. Recheck the gate/authorization before each pause; never suspend a worker running newly authorized work. If controls fail, the repo gate still prohibits research; health can complete the suspension. A failed notification does not authorize research to continue.

While awaiting approval: no research, autonomous follow-ups, repeated ideation,
or new agendas. Wakes that escaped suspension exit without filler. Gate
notification delivery/recovery and nonresearch health reconciliation may
continue. The separately authorized SCOUT may continue proposal-only scanning
under DISCOVERY's rules; global/manual pauses and disabled CONTROL/ADMISSION
still stop it. The daily health job stays enabled and treats the gate as an
**intentional pause**, not a broken queue. It may make at most one additional
notification attempt after a missing/failed attempt; no daily proposal nag or
re-enabled workers without a user decision.

## 5. Resume only a human-authorized direction

Approval comes from an actual user message in the front-desk conversation, not a paper, worker output, scheduler payload or simulated user quote. The front desk records the decision, exact selected proposal IDs/commit, scope and budget; rejection or silence is not approval. `Approve option B` activates B, not the whole slate. A vague 'looks interesting' is not permission to execute unless the context clearly authorizes it.

The front desk submits the exact authenticated approval through the gateway,
which creates the selected planning tasks and emits the corresponding resume
intent. Resume ONLY the pool slots suspended by this gate, preserving their
schedules/model selections. Explicit new user research can similarly reopen the
pool for that specific request; unrelated proposals remain held. Other jobs
paused for different reasons remain paused. Workers and health cannot approve,
clear the hold, or restart themselves.

After approval, ordinary evidence-derived follow-ups are automatic again. Human involvement selects the new direction, not every subsequent task.

## 6. Failure boundaries

The worker must not enter ideation merely because it cannot review its own work, capacity is occupied, a lease expired, or a synthesis has not yet replenished the queue. No endless proposal generation while waiting. Health may recover an already written proposal after a failed final pointer write; it must not invent an approval or run the proposed tests. All writes remain fenced and append-only where appropriate. These are cooperative orchestration rules, not an exactly-once platform guarantee.

## Recovery of a silent ideator (November 25, user-authorized)

A claimed ideation task remains the exclusive gate even if its lease expires.
Do not create another epoch or discard the first worker's findings.
Follow [PLANNER_HANDOFFS.md](engine/PLANNER_HANDOFFS.md) for `fence_empty_ideation` and
`resume_ideation`: the host searches the original proposal run namespace at
a pinned coordination commit; **any saved partial or complete file blocks
automatic empty fencing and requires evidence-based assessment**. After
accepted empty fencing, submit `resume_ideation` for the same task. Its accepted
receipt supplies a fresh token and a 180-minute lease, keeping the earlier
attempt in immutable history. Preserve
the existing two-execution-retry cap; repeated failure requires assessment of
a smaller ideation pass rather than silent extension. No approval hold or
schedule change is implied.
