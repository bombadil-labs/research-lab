# Planner handoff recovery and atomic finalization

This is the user-authorized repair for the IG26-A planner stranded after its
accepted enqueue on November 17, 2026 UTC (November 16 in Myk's timezone).
It supplements the live protocol; it does **not** widen scientific speculation,
approve an agenda, change a schedule/model/budget, or authorize direct POOL writes.

## The missing state

An `enqueue` or `decision` may have been accepted while the original `plan` or
`synthesis` still owns the publication resource. If that session ends before
`complete`, its lease can expire although its immutable report and frozen packet
already exist. Its ready children remain correctly blocked on the unfinished
parent. Expiry alone is not proof of scheduler death and must not restart planning.

## Recovery first, including your own expired planner

In v4 running mode, W1/W2/W3 or HEALTH may submit **`recover_handoff`** without
claiming a new task, after reading the original artifacts and accepted handoff.
This is a metadata-only finalization, **not** a speculative attempt or science unit.
It supersedes the older instruction to exit merely because your stable worker
owns this particular expired planner. Other unfinished ownership still blocks work.

The gateway requires all of the following:

* CONTROL and ADMISSION enabled; lab running and no approval/ideation hold.
* A still-running `plan` or `synthesis` with an expired lease and an exact original
  run ID/generation. No winner, competing attempt, or replacement result.
* One unambiguous accepted `enqueue` or `decision` in the original owner's
  generation, backed by its canonical journal and embedded acceptance receipt.
* REPORT/RESULT at a reachable immutable coordination-branch commit, under the
  original `lab/factory/decisions/<task>/<run>/` namespace. RESULT identifies
  `task_id`, `question_id`, `worker_id`, `run_id`, `evidence_class`, and
  `scientific_verdict`. The trusted host reads these files, not a worker's attestation.
* For enqueue: every previously admitted child is unchanged, unstarted, still
  dependent on the planner, and bound to a host-read frozen packet at that same
  commit. The question is still authorized. The exact original IG26-A
  `branch@commit:path` in task text remains supported; new packets should use
  `packet_ref: {branch, commit, path}`.
* For decision: the exact admitted decision artifact and its already-recorded
  question effect agree. Recovery does not repeat pause/stop/renew.

Use a new immutable command in your existing lane, with a fresh POOL revision:

```json
{
  "schema": "lab-command-v1",
  "id": "W2-recover-planner-UNIQUE",
  "type": "recover_handoff",
  "expected_revision": 123,
  "task_id": "EXACT_ORIGINAL_PLANNER",
  "data": {
    "source_run_id": "EXACT_ORIGINAL_RUN",
    "source_generation": 1,
    "source_handoff_id": "EXACT_ACCEPTED_ENQUEUE_OR_DECISION_ID",
    "artifact": {
      "branch": "research/project-coordination",
      "commit": "EXACT_40_CHARACTER_ARTIFACT_COMMIT",
      "report_path": "lab/factory/decisions/TASK/RUN/REPORT.md",
      "result_path": "lab/factory/decisions/TASK/RUN/RESULT.json"
    }
  }
}
```

Wait for an **accepted receipt**. Recovery atomically completes the original
planner, preserves its original author's credit and evidence, releases only its
worker slot/publication lock, and leaves existing children and research budgets
unchanged. Stale owner commands then fail. The rescuer is recorded separately;
no scheduler-death claim or scientific verification is inferred.

Missing/ambiguous evidence, multiple admitted handoffs, a live lease, changed
children, an unadmitted side effect, publish/reconcile/ideate tasks, or approval
holds still require assessment. Do not fake completion, re-enqueue children,
activate B, or hand-edit POOL to get around a rejection.

## Prevent the crash window: one admitted transaction

For a finished plan/synthesis, prefer one `enqueue` command containing both
`data.tasks` and **`data.finalize: true`**, plus `data.artifact` pointing to its
already-committed REPORT/RESULT and frozen packets. RESULT must include the exact
original worker/run identity and `frozen_packet_path` or `frozen_packet_paths`.
Each child must pin one of those actual packets through `packet_ref` (or the
legacy exact address). All original question, lineage, independent-review,
budget, dedupe, and resource checks still apply.

The single POOL compare-and-swap creates the children, adds the exact planning
commit to their lineage, completes the planner, and releases its lock. Invalid
artifacts or descendants reject the **whole** transition; nothing is partially
published. No subsequent `complete` command is needed.

Likewise `decision` accepts `data.finalize: true` with its exact decision artifact.
The question decision and planner completion happen together. Existing two-step
commands remain supported for backward compatibility, with recovery as above.

If a gateway crashes after committing POOL but before writing the standalone
receipt, replay the **identical command ID/content**. The host recovers its embedded
accepted receipt before trying to re-open a now-completed owner. It does not execute
its effect twice. Atomic `enqueue`/`decision` can cross narrowly verified
unrelated activity under the [guarded resident rule](PROTOCOL.md#guarded-operation-specific-revision-rebasing).
The host rebuilds facts and preserves the exact original command and artifacts.
If the command is rejected, reread state and submit any revised request with a
new ID; resolve an unknown receipt before resubmitting. A missing receipt is
not authorization to start work. Non-atomic handoffs and recovery remain strict.

## Scope and verification

Research/review `recover_complete`, checkpoint adoption and three-hour speculation
remain unchanged. IG26-B remains armed until the original conditional gate passes;
C remains unapproved. Publication/ideation external effects are not replayable here.

`python3 -m unittest discover -s lab/factory/tests -v` includes pure reducer and
fake-API crash tests. These are operational tests, not a formal proof, live scheduler
canary, independent scientific review, or new research finding.


## Empty expired planner (November 25, user-authorized)

When recovery is impossible because no original handoff or artifact was
committed, HEALTH alone may issue `fence_empty_planner` in v4 running mode.
Use the current revision, actual task ID, unique command ID and
`data: {source_run_id, source_generation}`. Require an expired lease,
three hours without heartbeat, active authorization, no accepted handoff,
no existing descendants or result, and remaining execution retry capacity.
The trusted host checks absence of the entire original run namespace at a
pinned coordination commit; any present artifact blocks automatic fencing.
This is a point-in-time observation, not proof the old process has stopped.
Late immutable orphan files do not confer publication rights; flag them
for assessment. The reducer retains the original owner and observation in
attempt history, increments generation, releases that owner's slot and
returns the same task to ready. The ordinary claim path applies the current
method policy to the next execution. No scientific or external effect is
replayed. An accepted receipt is required; no direct POOL changes.

## Expired empty ideation — same-epoch recovery (November 25, user-authorized)

Ideation is singleton proposal preparation, with no scientific authority.
Ideators admitted under `parallel-maintenance-v1` hold only the `ideation`
resource and a `preparing_proposal` new-research gate while the lab stays
`running`. Legacy ideators retain the global `ideating` mode and publication
resource. Recovery preserves the policy captured by the original admission.
After a silent ideator has an expired lease and **at least 180 minutes without
heartbeat**, an existing W1/W2/W3 or HEALTH may submit `fence_empty_ideation`
with `task_id`, `expected_revision`, and
`data:{source_run_id,source_generation}`. The trusted host scans **every**
proposal epoch under `lab/factory/proposals/` at a pinned coordination commit
for the original run directory. A partial note, a complete proposal slate,
a missing/unreadable root, an already accepted `propose`, or unresolved proposal
effects blocks automatic fencing. **Never discard late work; inspect it and
escalate before another attempt.** Fencing revokes publication authority, not
proof of scheduler death.

On accepted fencing, the same `ideate:<epoch>` task becomes ready, remains
the one ideation gate, and preserves original owner/run in `attempt_history`.
An eligible worker may submit `resume_ideation` with that exact task ID,
fresh `run_id` and current revision. Its accepted receipt carries new owner
token/generation. No new task, new epoch, research authorization, or duplicate
proposal is created. An expired prior token cannot publish. The initial
ideation lease and resumed leases are 180 minutes; two execution retries
are allowed under the existing retry cap. If attempts repeatedly fail,
escalate to a *smaller ideation pass* rather than retrying indefinitely.

To reduce the scope of a single wake, ideators should first pin the source
inventory and negative/positive result summaries, then draft 2–4 options,
and only then submit the final immutable slate. They should heartbeat at
phase boundaries; partial files survive and must be evaluated if the lease
expires. Neither a partial draft nor a fence constitutes a published proposal,
and only an accepted `propose` can enter `awaiting_selection` (parallel policy)
or `awaiting_approval` (legacy policy). Parallel recovery can proceed alongside
recorded background maintenance and nonexperimental method reviews; unfinished
scientific work still requires assessment before recovery. It creates no second
slate, releases no review obligation and cannot bypass a user pause.
