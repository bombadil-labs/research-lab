# Partial planner admission recovery (December 1, 2026)

A running `plan` or `synthesis` can hold the exclusive `publication`
resource after its original invocation has stopped. When immutable drafts exist,
`fence_empty_planner` correctly refuses to discard them, while
`recover_handoff` requires an accepted completed handoff. This is a distinct
interrupted-partial state, not new scientific work or an approval request.

The versioned `fence_partial_planner` gateway command safely returns the *same*
original task to `ready` after the lease expires and the last accepted
heartbeat is at least 180 minutes old. HEALTH may use it within standing
operational recovery; a FRONT_DESK command requires an exact user decision
on trusted `main`. Normal global/manual holds, retry budgets, existing
accepted handoffs, task dependencies and ownership checks still apply.

The host enumerates all regular files in the exact original planning namespace
on the **same immutable coordination head** used to hydrate POOL. A missing,
truncated, malformed, changing, or empty inventory fails closed. Files named
`REPORT.md` or `RESULT.json` need completed-handoff assessment instead.
The gateway publishes by expected-head CAS, so a concurrent draft write
requires fresh readback. Never assume the old process died because the lease
expired; this operation only fences the old admission token.

The new ready task contains `partial_planner_recoveries` with every preserved
path, Git blob hash and immutable coordination snapshot. A newly admitted
planner MUST read these originals before resuming or deciding to stop; it
must not claim them as completed, overwrite them, or silently re-execute.
Original run/generation and actual contributors remain recorded in history.
A new claim needs a new run namespace and normal generation. No scientific
packet is enqueued, no completed result is invented, and no schedule,
budget, model, source pin or approval gate changes.

To diagnose recurring stalls, record: task, owner, command receipt, original
lease/heartbeat, exact snapshot, partial inventory, blocking resource, evidence
for prior scheduler termination (if accessible), recovery authority and accepted
receipt. An admitted task is not a liveness probe. The explicit conditions and
stop boundary for each task kind belong in the recurring liveness audit.
