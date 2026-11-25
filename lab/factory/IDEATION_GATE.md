# Final role: ideate, propose, then wait for Myk

**User instruction, November 14, 2026:** when no obvious work remains, ideate and propose novel directions, bring them to Myk's attention, and pause until approved. New tasks arising from existing work do **not** need fresh human approval.

This supplements WORKER_POOL.md. Where their idle/scheduling rules conflict, this document governs. It introduces a **conditional task kind**, `ideate`, not another recurring agent. Any of the three existing workers can claim it. It does not alter model settings, task timing, scientific standards or external-action permissions.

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

If a single bounded planning pass can frame an existing-work continuation, do that first without approval. Do not repeat identical planning passes. If the remaining questions have genuinely reached stop conditions and there is no executable authorized path, the pool may enter ideation even though those archived blocked/stopped questions still exist.

Claim at most ONE task `ideate:<exhaustion_epoch>` with dedupe key for that epoch and resource_keys `[publication, ideation]`, using the existing POOL SHA/lease/fence protocol. In the same claim set `approval_gate.status=ideating` with proposal/task/worker IDs. Other workers do not start new scientific tasks while this singleton gate is active. They can check health without stealing the claim. A stale ideation lease requires the usual evidence-based recovery; it does not authorize another slate.

## 3. The ideation pass

Read the original questions, INTUITION_PUMPS.md, actual positive and negative results, prior-art corrections, and unactivated associations. Change protagonists/representations where fruitful. Keep original narrative, assistant interpretation, possible mathematical or empirical translation, and lost context distinct. Do a bounded primary-source novelty plausibility check where possible; do not promise originality or perform a new research program before approval.

Return a small slate, normally **two to four genuinely different options**, fewer if only fewer deserve attention. Each option has a stable proposal ID and contains:

- The question in ordinary language and why it matters.
- Which finding, failed approach or intuition motivates it; what would be new relative to work already done.
- What is known, what is conjectural, and uncertainty about prior art.
- The first bounded discriminating test, expected learning, effort category, and stop condition.
- A recommended starting option with a reason; no pressure to choose one.

Preserve more speculative associations as fallow rather than inflating the slate. Never manufacture experiments, theorem claims or citations to make an idea look promising. Ideas are proposals, not research results.

## 4. Publish once, notify, suspend research

Write immutable `PROPOSALS.md` and `PROPOSALS.json` under `research/project-coordination:lab/factory/proposals/<epoch>/<run-id>/`; verify the commit and paths. Re-read POOL and INBOX before finalization: if real authorized work or new user input arrived, preserve the slate as deferred and release ideation rather than freezing useful work. Record the newly discovered authorized continuation under ordinary queue rules.

Otherwise, atomically complete ideate and set:

```
POOL.status = awaiting_approval
POOL.approval_gate = {
  status: awaiting_approval,
  exhaustion_epoch, proposal_commit, proposal_path,
  proposed_ids, approved_ids: [], requested_at,
  notification: { status: pending, attempt_count: 0 },
  worker_schedule_snapshot: [...],
  suspended_worker_ids: [], suspension_errors: []
}
```

No experiment/review task is made READY for an unapproved option. Draft tasks, if retained, have `status: proposed` and `approval_required: true`. The proposal task does not automatically spawn a scientific review or a new planning cycle. Update existing `lab/projects/COORDINATION.json` under the publication resource to show **AWAITING MYK'S APPROVAL**, a readable summary, and the immutable proposal URL. Do not promote proposals to evidence badges.

Produce a concise user-visible proposal summary with the choice requested. Also call `Automations.notify_parent` when available, carrying the proposal ID/commit and an explicit instruction to surface the slate, not execute it. Parent notification is model-visible; record tool acknowledgement as **requested/queued**, never as proof the user saw it. The receiving front desk should dedupe by proposal ID and avoid duplicate notices. Record attempts and any real delivery receipt. The normal task result is a fallback user-facing channel.

After durable `awaiting_approval` is verified, the ideation owner has ONE narrow scheduling permission: call `Automations.update(is_enabled=false)` for the three pool worker IDs in CONTROL, recording the previous enabled states and actual successes. Pause other slots first and itself last. Do not change prompts, cadence, model, budgets, other jobs, or the daily health scan. Recheck the gate/authorization before each pause; never suspend a worker running newly authorized work. If controls fail, the repo gate still prohibits research; health can complete the suspension. A failed notification does not authorize research to continue.

While awaiting approval: no research, autonomous follow-ups, repeated ideation, or new agendas. Wakes that escaped suspension exit without filler. Only gate notification delivery/recovery and nonresearch health reconciliation may continue. The daily health job stays enabled and treats this as an **intentional pause**, not a broken queue. It may make at most one additional notification attempt after a missing/failed attempt; no daily proposal nag or re-enabled workers without a user decision.

## 5. Resume only a human-authorized direction

Approval comes from an actual user message in the front-desk conversation, not a paper, worker output, scheduler payload or simulated user quote. The front desk records the decision, exact selected proposal IDs/commit, scope and budget; rejection or silence is not approval. `Approve option B` activates B, not the whole slate. A vague 'looks interesting' is not permission to execute unless the context clearly authorizes it.

The front desk then makes approved packets ready, clears the approval gate in a versioned update, and resumes ONLY the pool slots suspended by this gate, preserving their schedules/model selections. Explicit new user research can similarly reopen the pool for that specific request; unrelated proposals remain held. Other jobs paused for different reasons remain paused. Workers and health cannot approve, clear the hold, or restart themselves.

After approval, ordinary evidence-derived follow-ups are automatic again. Human involvement selects the new direction, not every subsequent task.

## 6. Failure boundaries

The worker must not enter ideation merely because it cannot review its own work, capacity is occupied, a lease expired, or a synthesis has not yet replenished the queue. No endless proposal generation while waiting. Health may recover an already written proposal after a failed final pointer write; it must not invent an approval or run the proposed tests. All writes remain fenced and append-only where appropriate. These are cooperative orchestration rules, not an exactly-once platform guarantee.

## Recovery of a silent ideator (November 25, user-authorized)

A claimed ideation task remains the exclusive gate even if its lease expires.
Do not create another epoch or discard the first worker's findings.
Follow `engine/PLANNER_HANDOFFS.md` for `fence_empty_ideation` and
`resume_ideation`: the host searches the original proposal run namespace at
a pinned coordination commit; **any saved partial or complete file blocks
automatic empty fencing and requires evidence-based assessment**. After
accepted empty fencing, re-claim the same task with a fresh token and a
180-minute lease, keeping the earlier attempt in immutable history. A second
failure consumes the existing retry budget; decompose the next slate rather
than silently extending it. No approval hold or schedule change is implied.
