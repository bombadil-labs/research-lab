# Prompt cultivation and current inventory

Myk authorized this change on December 3, 2026: “Same for graph cultivation tbh,
it seems stalled too and that’s a thing where it could be zipping”. The explicit
`CONTROL.cultivation_dispatch` version 1, `backlog-first` opt-in binds the policy
to the installed CURATOR identity. Historical controls retain their recorded
behavior.

## Act on genuine work

The host reconstructs cultivation inventory from the verified current method
catalog and canonical accepted state. Exact inspection fingerprints determine
whether a definition or its linked evidence needs another pass. Unrelated
research and catalog metadata do not by themselves reopen completed inspections.

Any remaining eligible inventory after an accepted pass requests the existing
hourly cadence. The one CURATOR slot, batch size, one unit per actual scheduler
run, effort limits and contributor independence still apply. Empty, blocked or
waiting queues retain the existing adaptive cadence and acknowledged quiet-state
rules. A pending independent review is dispatched through REVIEW_DISPATCH.md;
it is not eligible maintenance work or a reason to repeat an inspection.

Resolve original tasks, recovery markers, commands and scheduler effects before
opening a pass. The enabled scheduler must match its accepted configuration.
When fresh eligible work exists, the gateway may bypass only a typed **normal**
completion gate whose task and effect generation still match the accepted latest
pass. An old untyped deadline, recovery backoff, failure, fence, decomposition
blocker, manual pause, unresolved effect or unfinished task is never bypassed.
The worker submits the usual `cultivation_open`; the host and reducer decide
admission from current evidence. Do not edit a deadline or claim from a display.

## Align the normal gate to the actual next tick

Completion initially records its normal deadline. After the exact restoration
effect is delivered, its accepted post-update or matching acknowledgement may
align that deadline to the scheduler's actual **future next occurrence**. This
prevents a completion-relative 12-hour deadline from falling just after every
12-hour tick and skipping another whole interval.

Include the actual `automations.peek` record as `adapter_readback` in every new
immutable scheduler observation. Preserve its exact id, is_enabled, schedule,
timing_mode, default_timezone, updated_at, next_run_time and run_details. The host
checks that its identity/configuration agrees with the observation, then derives
optional phase facts from `next_run_time` and `run_details.last_run.scheduled_for`.
The latter is usable only when that actual last run's id equals `own_run_id`.
Worker-supplied normalized phase fields do not grant timing authority.

Only the acknowledgement for the exact normal restoration generation can align
the gate. Its readback must be fresh and its next tick must still be in the
future when accepted. A preflight recovery-hourly tick cannot set normal timing.
Missing, inconsistent, malformed or already elapsed phase data preserves the
strict deadline; valid configuration acknowledgement can still reconcile.

Some scheduler invocations start slightly before their recorded scheduled time.
For the matching typed normal gate only, the gateway permits at most five minutes
of early start when fresh host-derived facts bind the **current actual run** to
a scheduled occurrence that reaches the deadline. A normal clock comparison
still applies otherwise. This allowance never extends a lease, repeats a run,
bypasses recovery or authorizes an extra maintenance unit.

## Display the current queue

`knowledge/CULTIVATION.json` is a replaceable projection. Under this policy its
inventory is recomputed at `inventory_source_revision`, with
`inventory_status: current` and the exact catalog digest. Dispositions and task
completion are applied immediately; `recent_passes` separately preserves what
earlier passes inspected. A completed pass's old inventory is not current debt.

The projector may reuse the catalog only after verifying its immutable input
fingerprint, source blobs, code hash, output checksums and cursor age. Otherwise
it rebuilds from source evidence. A projection retry rereads canonical state and
checks the catalog again; it never writes canonical state or restores stale work.

An empty inventory means the defined finite audit/prospect queue is caught up.
It does not assert that every possible connection has been discovered. Expanding
the scientific agenda still follows the standing research and proposal policy.
