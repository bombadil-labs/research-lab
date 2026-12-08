# Dual-mode wake policy for hourly W1/W2/W3

**Depth of investigation (December 8):** follow the
[research contract](../../../RESEARCH_CONTRACT.md#pursue-a-substantial-question-through-checkpoints).
Choose consequential unresolved questions and pursue them through bounded
commitments and reviewed continuations. One task per wake governs execution;
it does not require the scientific question to end after one task. Keep the
larger target, what this checkpoint changes and the next decision visible.
Use meaningful partial and negative results honestly. Preserve existing frozen
scope and terminal stops; new proposals should not preordain terminal closure
merely to fit a convenient small test.

**Broader research agenda (December 8):** for new ideation admitted against
standing-question register version 2 or later, follow
[the agenda comparison](STANDING_QUESTIONS.md#compare-opportunities-across-the-agenda)
and [selection guidance](PROPOSAL_SELECTION.md). Consider all open questions,
compare accumulated learning across research lines, and propose genuinely
different investments where worthwhile. RH comprehension is one available
direction. Existing admissions and accepted slates retain their original pins;
do not rewrite or interrupt their frozen work to adopt the new agenda.

**Visitor-first reviews (December 3):** follow
[REVIEW_DISPATCH.md](REVIEW_DISPATCH.md) when its trusted opt-in is enabled.
After resolving pending receipts/ownership, and immediately after an accepted
review-producing completion or atomic handoff, arrange fresh visitors for ready
exact reviews within the existing three slots. Eligible residents concentrate on
research, planning and synthesis; only actual visitor unavailability justifies
a documented ordinary-review fallback. Preserve existing review admissions,
exact contributors, recovery evidence and all unfinished review obligations.

**Delegated selection (November 27):** after receipt recovery and existing
obligations, inspect a parallel `awaiting_selection` gate. Follow
[PROPOSAL_SELECTION.md](PROPOSAL_SELECTION.md): if named by enabled trusted
policy, submit `select_proposal` through your own lane for one exact frozen
option with a rationale, verify acceptance and continue through ordinary
planning admission. Report the choice without waiting for Myk. Check armed
`bounded-slate-v1` follow-ons before any new ideation; their reviewed terminal
prerequisite remains mandatory. This is delegated authority, not a claim that
the user personally named the option.

**Standing questions and parallel preparation (November 27):** when trusted
CONTROL opts into `parallel-maintenance-v1`, prepare one next-portfolio slate
after scientific work and its reviews/syntheses finish, even while unrelated
graph maintenance and exact nonexperimental graph-method reviews remain.
Follow [IDEATION_GATE.md](../IDEATION_GATE.md); `preparing_proposal` and
`awaiting_selection` are new-research proposal states while the lab stays
`running`. Do not suspend workers or start unapproved science. Preserve and
resolve the recorded background obligations separately. Existing admissions
without this policy retain the earlier pool-wide exhaustion gate.

Use the existing `ideate` role and follow
[STANDING_QUESTIONS.md](STANDING_QUESTIONS.md). Read the accepted receipt's
immutable register pin. Synthesize reviewed successes, negatives and remaining
gaps, then propose bounded projects linked to open standing questions with
expected insight, difference from prior work and graph contribution (none is
valid). Use the enabled delegated-selection policy or await applicable explicit
approval. Open curiosities are not ready tasks or permission
to restart stopped work; no extra worker, cadence or experimental authority.

**November 25 handoff repair:** first follow [WORKER_HANDOFF.md](WORKER_HANDOFF.md)
for pending receipts and your own still-valid admission before selecting new work.
Three checks mean 30/120/300 seconds after push, not three immediate reads. Continue
the same unit after acceptance. Resume the original task/run/attempt only under
the current ownership, valid lease, enabled-state and prior-runtime checks.
An unfinished task blocks a different task, not this verified continuation.
Expired/fenced/unknown ownership still uses the existing recovery gates.
The explicit separate maintenance pool permits one CURATOR admission alongside
three ordinary admissions, at most two scientific; no new workers or cadence.

**Repository identity (November 25, 2026):** the canonical private repository is
`bombadil-labs/research-lab`, GitHub repository ID `1457475334`. During the rename,
`bombadil-labs/ym-frontier-lab` is accepted only as the previous name of that same
repository. The gateway checks both the Actions repository name and numeric ID.
Historical commit pins, source records, receipts and method digests are retained;
new references may use the current name. See
[REPOSITORY_RENAME.md](REPOSITORY_RENAME.md) for locator/identity compatibility.

**Method memory:** after reading the frozen scientific packet and receiving
admission, follow [METHOD_MEMORY.md](METHOD_MEMORY.md). Retrieve by concepts,
named algorithms or directional representation mappings; check preconditions,
record selected/declined use and full cost phases, and extract only useful
scoped procedures. New claims/speculative attempts with
`method_policy_version: 1` or `2` require `METHODS.json` beside RESULT and
`data.artifact.methods_path`; existing attempts/recovery stay compatible. A
search hit is advisory. Original reviews do not assess a new generalization.
Version 2 also follows [METHOD_CARTOGRAPHY.md](METHOD_CARTOGRAPHY.md): include
`cartography` with bounded reported changes or `no-change`. Preserve lost inputs,
breakdown constraints, unvisited possibilities and partial/negative encounters.
Only explicit transport contracts compose; retain their full immutable expansion
and contributors. A new method or unvisited record never creates authorization.

Read the live canonical mode before using v4 behavior. This policy is active only
when `POOL._engine.attempt_mode == "v4"`; absent that flag, retain the v3 workflow.
The November 16, 2026 user-authorized planner-handoff repair is specified in
[PLANNER_HANDOFFS.md](PLANNER_HANDOFFS.md). It does not authorize planner speculation
or change schedules, models, approvals, research scope or budgets.

1. FIRST read main CONTROL, ADMISSION, engine/PROTOCOL, current POOL and the
   current command lane's accepted receipts. If CONTROL disabled, read-only.
   If the pool's attempt_mode is absent/not v4, use the existing v3 workflow.
2. Never edit POOL directly. Every transition is a fresh unique
   `lab-command-v1` on the stable command lane, current expected_revision,
   accepted gateway receipt checked before work. A pending command is not
   a claim. Recover a lost receipt by re-reading/replaying the identical ID.
3. For v4, inspect all attempts and available immutable checkpoints/results.
   Before exiting for your own unfinished planner or considering science/ideation,
   inspect expired `plan`/`synthesis` handoffs. If the exact original report/result
   and its single accepted enqueue/decision satisfy `PLANNER_HANDOFFS.md`, submit
   `recover_handoff` and verify its receipt. This only finalizes existing work;
   it does not claim a fresh task, replay a side effect or assert scheduler death.
   **Prefer adopting a host-verifiable completed scientific orphan** before
   duplicating computation. For source checkpoint orphan, use `adopt_checkpoint`
   only after your replacement attempt is admitted; preserve original authors.
4. If a worker's previous scientific/review attempt is still running but has no
   gateway-accepted progress for 180 minutes, submit `fence_stalled` as an operational
   observation (no assertion that its scheduler run died). Wait for accepted
   receipt. This may reclaim even your own stale worker slot.
5. If a task has no verified progress for >=180 minutes and an eligible slot
   and budget remain, submit `speculate` on the **same task**. The first
   valid admitted completion wins. Do not speculate publisher, planner,
   ideator, reconciler or mutable side-effect tasks.
6. After claim/speculate, keep the exact assigned task_id, attempt_id,
   worker_id, run_id, token and generation. Commit unique append-only
   checkpoint JSON under the assigned run's checkpoints/ namespace at
   substantive milestones. Follow `SPECULATIVE_V4.md` schema; verify each
   gateway checkpoint receipt. Heartbeats never substitute for milestones.
7. Before completion, verify original question, stop/falsifier, and claim
   scope. The result must include task_id, question_id, attempt_id,
   evidence_class, scientific_verdict, and review target_commit where needed.
   Commit REPORT/RESULT and typed BUNDLE if science, read back exact commit,
   submit `complete`, and only claim success after accepted receipt.
   For finished plan/synthesis, prefer atomic `enqueue` or `decision` with
   `data.finalize=true` and an already-committed `data.artifact`. Planning RESULT
   also identifies worker_id/run_id and frozen packet path(s); descendants pin
   that same commit and packet. The gateway completes the planner in the same
   transaction, so do not submit another `complete` after accepted finalization.
8. If fenced or superseded, do not submit `complete` or create new tasks.
   A late fully verifiable finding may use `late_evidence` (noncanonical).
   Report conflicting scientific conclusions for independent audit.
9. Preserve stable reviewer separation including all checkpoint contributors.
   Review is not independent if its worker authored the source result or any
   adopted component of the evidence under review.
10. If `decomposition_requested` is set, don't keep reissuing speculation.
    Emit an operational blocker for a bounded decomposition assessment.
    Do not repackage the same scientifically failed hypothesis as new work.
11. Before ideation check **pool-wide** pending reviews, running/silent
    attempts, orphan artifacts, late evidence and outstanding recovery.
    Under the parallel policy only installed maintenance and its exact
    nonexperimental graph-method reviews are background obligations; all
    scientific review/recovery still blocks next-agenda preparation.
    Check armed conditional follow-ons as required by PROTOCOL; B cannot be
    activated until the original A completion/review/synthesis gate passes.
12. Do not change schedules, enable workers, fabricate human approval,
    publish externally, execute costly Actions, or write any other repo.

Daily HEALTH reads all attempts, expired planner handoffs, emitted
`ReviewLateEvidence` and `DecompositionNeeded` intents, and accepted receipts;
it can issue admitted `fence_stalled`, `recover_complete` and `recover_handoff`
while in running mode. Health does not fabricate scheduler terminal facts and
does not resume an approval hold. Routine steady-state reports remain compact.

## Installed graph cultivation

When `_engine.cultivation` exists, read `CULTIVATION.md`. W1–W3 can claim ordinary
Graph Validation research and exact method-review tasks. `target_methods` binds
immutable method definitions rather than a `target_task`; enforce every target
contributor exclusion. These standalone reviews are existing-evidence-only:
do not run experimental reproductions inside them. RESULT must explicitly set
experiments_performed=false and new_derivations_performed=false, and METHODS
assesses each exact target. New scope versions remain unassessed independently.
Graph Validation research does execute the frozen experiment request, followed
by normal independent review and synthesis. A candidate edge cannot revive a
stopped scientific agenda. Neither type authorizes HP26 before its own admission.

With the parallel policy, cultivation need not reach idle dormancy before
proposal preparation. It keeps its own capacity and outstanding obligations;
Graph Validation experiments and their scientific reviews still take precedence.
Without that opt-in, the earlier full-cultivation exhaustion requirement applies.
HEALTH additionally inspects pending cultivation scheduler effects and abandoned
maintenance namespaces. It may recover complete or fence genuinely empty expired
maintenance admissions using the specific CULTIVATION.md commands. Its only new
scheduling permission is re-arming the exact CURATOR job after an acknowledged
maintenance-owned idle disable and new accepted semantic evidence. Manual,
unknown and global pauses remain binding. Existing worker cadence/models and
the HEALTH schedule do not change.
## Empty ideation recovery (November 25, user-authorized)

Before an idle wake submits a new ideation request, inspect an existing
`ideating` or `preparing_proposal` gate and its owner. An expired ideator must
not be duplicated; an `awaiting_selection` slate also forbids another slate.
After 180 minutes without heartbeat, a worker or HEALTH may submit the
host-verified `fence_empty_ideation` command. If **any** original proposal
file exists, do not fence it as empty: preserve and assess the late evidence.
On accepted empty fencing, `resume_ideation` admits one worker to the
**same** exhaustion task with a new token and a 180-minute lease. Do not
use `claim`, `speculate`, or a new `ideate` ID to bypass the hold.
Use phased source inventory, bounded options and regular heartbeat, while
the final proposal still requires an accepted `propose` receipt.

For saved drafts, follow [IDEATION_RECOVERY.md](IDEATION_RECOVERY.md). HEALTH or
FRONT_DESK may use `fence_partial_ideation` after the same expiry and silence
window, with a complete host-pinned inventory. After its accepted receipt,
`resume_ideation` returns `partial_ideation_recoveries` and `source_contributors`.
Read those immutable originals before continuing in a fresh run namespace;
retain their contribution and the original exhaustion epoch. Both final files
together require complete-proposal assessment, not partial or empty fencing.
