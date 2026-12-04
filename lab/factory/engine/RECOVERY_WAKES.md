# Bounded continuation wakes for graph cultivation

Myk authorized workflow mitigations on November 29, 2026: “Ok can you make the
necessary adjustments to our workflows to mitigate the problems please?”
`CONTROL.cultivation_recovery_wakes` enables this narrow maintenance policy.

The normal maintenance cadence remains adaptive: 1, 3, 6 or 12 hours, with the
existing acknowledged idle-disable rule. Before starting a newly protected
maintenance lease, the gateway requires an acknowledged temporary hourly
schedule for that exact task. This gives an interrupted pass an earlier
continuation opportunity while retaining the 90-minute lease. Scheduler delays
can still exceed the lease; an hourly recurrence is not a liveness guarantee.

## Opening and claiming one pass

1. Resolve original commands and unfinished tasks before opening anything.
   Respect `next_pass_not_before`. The later explicit cultivation-dispatch policy
   permits only the normal-gate backlog and actual-run phase cases documented in
   CULTIVATION_DISPATCH.md; recovery backoff and untyped legacy gates stay strict.
2. `cultivation_open` creates the ready task and a normal scheduling intent with
   `reason: unfinished-pass-recovery`, `recovery_action: arm`, and an exact
   `recovery_task_id`. No lease has started. Its task marker remembers the normal
   return cadence and the exact task and scheduling generations.
3. Deliver that intent through the existing prepare → actual scheduler update →
   fresh immutable readback → acknowledgement protocol. When the actual enabled
   schedule is already hourly, the existing matching acknowledgement can avoid
   the external update. Preserve prompt, timezone, model, environment and pauses.
4. Claim the same task only after the accepted acknowledgement. The reducer
   checks its task generation, scheduling generation, enabled hourly observation,
   absence of pending effects/reconciliation, and bounded recovery window. A
   front-desk registration of an hourly schedule is not this acknowledgement.
5. Continue substantive work in the same wake. Commit useful partial evidence
   in the original namespace as each bounded inspection finishes. A checkpoint
   is partial evidence, not an accepted result or permission to overwrite it.

If setup is interrupted, finish the same handshake on the next wake. Do not open
another task. If an accepted claim outlives its invocation, use WORKER_HANDOFF.md:
verify the exact original admission, terminal prior runtime, original namespace,
current ownership and still-valid lease. Heartbeat when needed; never revive an
expired lease. A recovery wake completes only that original pass.

## Completion, interruption and backoff

Completion calculates the normal adaptive cadence using prior completed passes;
temporary hourly observations do not become evidence of research urgency. The
completion creates a restoration intent and records when a new pass may next
open. An execution failure or empty-namespace fencing restores the remembered
normal cadence. The existing effort, retry and decomposition limits remain.

The marker remains `restoring` until the exact effect is acknowledged. Pending
or unreconciled recovery effects block new passes. Unrelated work or inventory
changes cannot cancel these effects through the ordinary quiet-state rule.

If partial evidence prevents immediate expired-admission recovery, submit
`cultivation_recovery_backoff` with the exact `task_id` and
`data: {source_generation: <current task generation>}` after the three-hour
recovery window measured from the accepted hourly acknowledgement and lease expiry. This requests restoration without changing
ownership, artifacts, admission status or scientific verdict. A ready task whose
setup expired may use the same backoff. Reconcile any already-pending handshake
first. Never back off a still-valid running admission. Terminal failed/cancelled
tasks may restore immediately. Recovery of the original evidence remains an
explicit outstanding obligation.

A failed task returned to `ready` by authorized retry, or a ready task affected
by front-desk scheduler reconciliation, must submit `cultivation_arm_recovery`
with its exact task ID and current `source_generation`, then acknowledge its new
recovery intent before claiming. This rearms the existing task; it creates no
replacement task or scientific work. Legacy admissions without a marker retain
their historical behavior and recovery rules.

## Manual changes and historical replay

Front-desk prompt/configuration registration preserves the global lab mode and
marks unfinished recovery handshakes `reconciliation-required`. A prompt-only
registration retains the remembered normal cadence. An explicitly reconciled
change to the actual recurrence becomes the new return cadence. A disabled job
remains manually paused and cannot be autonomously rearmed by these operations.

The task marker remains binding even if the CONTROL opt-in is later removed.
Historical controls without the opt-in retain old behavior in journal replay.
The new arming/backoff commands keep strict revision checking. No ordinary
worker schedule, model, lease length, research scope or admission capacity changes.

## Fencing and the gateway

For `cultivation_fence_empty`, include `source_generation` and `source_run_id`
from the exact original owner. The narrow revision rebase rechecks the original
task/owner, expired lease, 180-minute recovery threshold and host-proven empty
namespace. The proof and publication are bound to the same coordination commit;
an intervening artifact-only commit forces fresh evidence before fencing.
Never erase partial artifacts or hand-edit canonical state to make recovery pass.

See GATEWAY_RELIABILITY.md for durable command sweeps and sanitized diagnostics.
