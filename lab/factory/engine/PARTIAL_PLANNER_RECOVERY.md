# Partial planner admission recovery (December 1, 2026)

A running `plan` or `synthesis` can retain its recorded resource after an
interrupted invocation. When immutable drafts exist,
`fence_empty_planner` correctly refuses to discard them, while
`recover_handoff` requires an accepted completed handoff. This is a distinct
interrupted-partial state, not new scientific work or an approval request.

The `fence_partial_planner` gateway command safely returns the *same*
original task to `ready` after the lease expires and the last accepted
heartbeat is at least 180 minutes old. HEALTH may use it within standing
operational recovery; a FRONT_DESK command requires an exact user decision
on trusted `main`. Normal global/manual holds, retry budgets, existing
accepted handoffs, task dependencies and ownership checks still apply.

The host enumerates all regular files in the exact original planning namespace
on the **same immutable coordination head** used to hydrate POOL. A missing,
truncated, malformed, or empty inventory fails closed. A `RESULT.json` anywhere
in that namespace still requires completed-result/handoff assessment, even if
the report is missing. An accepted handoff also blocks partial recovery.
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

## Report without a result (December 9)

Writing `REPORT.md` before the other final artifacts does not complete a
planner. If the complete pinned original namespace contains a report but no
`RESULT.json`, the trusted host may stamp its inventory with
`policy: "report-without-result-v1"` for `fence_partial_planner`. All ordinary
recovery guards above still apply. A complete REPORT/RESULT pair, a lone RESULT,
an accepted handoff or a RESULT arriving before publication blocks this route.
The host re-reads the inventory after a head race before attempting publication.

The accepted transition preserves every original blob reference, retains the
report's original owner in `authored_by` alongside existing contributors, fences
that admission and returns only the existing task to `ready`. This is attribution
for an unfinished draft, not scientific completion or an accepted continuation.
The recovery actor receives no research credit. The next eligible worker must
obtain a fresh accepted claim, read the saved report and sources, preserve their
contributor disclosures, then finish the original planning obligation. The
gateway rejects reuse of saved source run namespaces on tasks recovered under
this policy. New output belongs in the new run's namespace; original files
remain immutable.

The command shape is unchanged: exact task/current revision plus
`data: {source_run_id, source_generation}`. Do not supply the old lease token or
invent a policy attestation; the trusted host derives the policy from its actual
inventory. Unversioned historical recoveries keep their original replay effects.
`wait_for_evidence` keeps its separate source-manifest and nonfinal blocker-report
contract; this repair does not turn a report-only interruption into evidence wait.

To diagnose recurring stalls, record: task, owner, command receipt, original
lease/heartbeat, exact snapshot, partial inventory, blocking resource, evidence
for prior scheduler termination (if accessible), recovery authority and accepted
receipt. An admitted task is not a liveness probe. The explicit conditions and
stop boundary for each task kind belong in the recurring liveness audit.
