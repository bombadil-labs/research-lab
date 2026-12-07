# Recurring state-machine and progress audit — December 1, 2026

Every already-scheduled trusted gateway invocation now executes a **read-only**
`liveness_audit.inspect` over the exact hydrated canonical state and saves its
small sanitized observations in the existing durable gateway diagnostics.
This adds no automation, model, schedule, compute purchase, science unit,
receipt, admission, or canonical POOL write. It is event-triggered monitoring,
not a guaranteed real-time wall-clock watchdog; the existing DAILY HEALTH
automation should read these diagnostics and compare them with fresh scheduler
readback when it runs.

Use [WORKER_REPORTING.md](WORKER_REPORTING.md) for that comparison and the final
report. A diagnostic retains its original observation time and revision. Read
new canonical state before describing its issue as current; correlate scheduler
results by both run identity and attempt start time. The report must distinguish
previous output from a newer invocation and keep unavailable evidence explicit.

## What to check and how to resolve

- **Safety:** duplicate exclusive resources, slots without matching running
  owners, missing clocks and mismatched admissions require investigation.
- **Liveness:** expired admissions, ready work blocked behind exclusive
  resources, and a proposal gate without an ideator receive precise identifiers.
  A running admission never proves a running process; scheduler termination
  needs independently verified evidence when relevant.

- **Recoverability:** classify the task as empty original namespace,
  immutable partial namespace, complete original handoff/result, or missing/
  ambiguous evidence. Use only the *existing* corresponding gateway command.
  Every recovery must preserve source identity, immutable artifacts, accepted
  history, reviewer exclusions, control and user-intent boundaries.
- **Verification:** re-read a NEW coordination head after each recovery,
  authenticate the exact accepted receipt, then inspect the changed canonical
  task, released slot and previously blocked task. A triggered workflow or
  successful test suite is not proof that work resumed.
- **Recurrence:** compare weekly clusters of identical issue codes. When an
  issue repeats, add a deterministic reducer/host regression and a reviewed
  engineering PR; do not silently repeat a manual workaround.

For v4 research, discovery and review, audit the active `attempts_v4` records.
The compatibility `task.owner` lease and heartbeat may remain at initial claim;
they do not determine attempt expiry. Report heartbeat contact separately from
durable `progress_at`: the existing 90-minute suspicion and three-hour
speculation checks use progress. Multiple admitted attempts each occupy their
worker slot, while the task holds each exclusive resource only once. Scheduler
comparison uses the exact current worker's active-attempt provenance.

The operational auditor cannot perform scientific choices, infer a missing
result, clear manual holds, or create scheduler evidence. Questions requiring
different authority are reported as explicit blockers, not marked healthy.
For interrupted partial planners, see PARTIAL_PLANNER_RECOVERY.md.

For interrupted proposal preparation, see [IDEATION_RECOVERY.md](IDEATION_RECOVERY.md).
The read-only `ideation_recovery` matrix now names a route or a concrete evidence
dependency for each unfinished ideator. Namespace shapes remain conditional
until a complete pinned tree is read. Accepted empty/partial fencing deliberately
leaves the original gate ready for `resume_ideation`; that intermediate state is
not reported as a missing ideator. Unsupported complete retry/legacy slates and
exhausted retry budgets are explicit assessment boundaries, not automatic resets.

The next engineering phase is a **source-pinned event replay and recovery-route
coverage audit** performed independently of the gateway path, with property
tests that each reachable nonterminal state has a bounded resolution or a
named evidence dependency. This is a planned improvement, not yet a deployed
guarantee.
