# Receipt waiting and resuming an existing admission

User-authorized repair, November 25, 2026. This applies to W1/W2/W3, HEALTH and
CURATOR within their existing roles. It supersedes older instructions that
implicitly permit three immediate receipt checks or require an owner to abandon
its own still-valid unfinished task. It grants no new scientific scope or right
to take another worker's task. CONTROL, ADMISSION, manual pauses, source packets,
independent review, original run provenance and recovery gates remain binding.

## Current command transport

The December 7 [public Actions policy](ACTIONS_BUDGET.md) restores native
push-triggered admission on the exact registered command lanes. Submit the
original immutable JSON through the GitHub connector, then wait for the actual
receipt below. Standard hosted Ubuntu runs the trusted-main gateway; scheduled
workers do not need a local shell or Python runtime. The hourly sweep recovers
durable commands after missed/coalesced pushes. Neither a green workflow nor a
command upload replaces an accepted receipt.

A canonical pause still requires its applicable exact front-desk resume
receipt. An expired admission still follows the existing recovery rules; this
transport change does not revive a lease or permit another worker to use the
owner's saved artifacts as its own attempt.

## Wait for the actual gateway round trip

After a confirmed command push, retain its exact ID, content, lane and push time.
Make at most **three receipt checks at 30, 120 and 300 seconds after that push**.
The November 26 operational repair extends the last check to cover observed
gateway round trips; it adds no fourth check or duplicate submission.
Use a clock and real waits between checks; do not burn all three on immediate
reads. No individual wait should exceed 60 seconds. Keep the user informed at
normal phase boundaries. A check reads the exact standalone receipt or the exact
accepted embedded receipt from a pinned canonical POOL; the latter can recover a
missing standalone publication, including via the segmented receipt index.

An accepted claim means **continue the same substantive unit in this wake**.
An opening command followed by its claim is admission overhead, not two units.
Do not end a wake merely because opening or claiming succeeded. A rejection
requires fresh state and a new command ID. A missing receipt after the last check
remains pending: exit without a replacement claim, new task, or scientific work.
Read/authentication/rate-limit failures are blockers, not empty receipts.

The gateway may accept after the worker exits. On the next wake, resolve the
original command before selecting work or opening another maintenance pass.
Never use a new ID to retry an outcome that is still unknown. For an accepted
`cultivation_open`, claim its existing ready task rather than opening a second one.
The same pacing applies to checkpoints, handoffs and completion receipts.

`worker_handoff.wait_for_receipt` is a small reusable implementation with injected
receipt/clock/sleep adapters. Connector-based workers use the same offsets with
their available clock and receipt tools; its local tests are not evidence that a
scheduled worker followed the policy. An already-known accepted receipt needs
no new delay and does not consume a new admission.

### Resolve a fresh receipt snapshot on every check (November 28 repair)

An immutable coordination commit pinned before the command cannot show a later
acceptance. **Resolve the current `research/project-coordination` head anew for
each check**, then pin that check's reads to the returned commit. Keep the
original command ID, exact payload and confirmed push time unchanged.

1. Read `lab/factory/receipts/<worker>/<command-id>.json` at the newly resolved
   commit. Require the exact worker, command ID and command hash. An accepted
   receipt also binds its original command type and principal fingerprint.
2. Only if the standalone receipt is confirmed absent, read canonical POOL at
   that same commit. Check the exact embedded receipt and matching journal event.
   If segmented storage indexes the command, fetch only its referenced journal
   shard and verify the descriptor, content digest and original command/event.
   Do not mistake the recent journal tail for the entire history or hydrate all
   task history merely to check one receipt.
3. A file response with an empty `content` **and a blob SHA is not absence**.
   Fetch the exact Git blob identified by that SHA, decode it and verify its
   identity/size. This applies to POOL, receipts and archive files. Missing or
   corrupt referenced archives, identity mismatches, unreadable JSON, permission
   errors and rate limits are blockers; do not convert them into `pending`.
4. On acceptance, continue the same unit. On rejection, reread current state and
   use a new command ID if the operation is still appropriate. Report `pending`
   only after an actual final check at or after 300 elapsed seconds finds neither
   the standalone nor the indexed embedded receipt. A turn ending earlier does
   not establish that final absence.

`worker_handoff.resolve_receipt` implements this read-only lookup against the
existing Git API adapter, including its verified large-blob read path.
`wait_for_command_receipt` combines it with paced waits. Capture `pushed_at` from
the same monotonic clock immediately after the push is confirmed and pass it to
the helper; a delayed caller retains that clock and skips redundant old checks.
The returned `checks` record actual elapsed seconds, each newly resolved commit,
the receipt source and status. Include those diagnostics with any pending report.
The returned `receipt` may contain owner credentials: keep it private and never
print the entire helper result. These helpers neither submit commands nor wake
workers, change leases, authenticate scheduler liveness or grant work.

Connector-based workers must perform the same reads and timing with their tools.
Local regression tests cover the lookup and wait logic; they do **not** prove a
scheduled worker executed it. Verify a real run's push/read times, refreshed
commit pins and accepted continuation before claiming the operational repair
worked. A changing branch, an accepted claim and a heartbeat remain different
from substantive progress.

## Continue the original task, not a new attempt

Before any new claim, inspect your own current_task, original accepted claim,
pending later commands, and original run namespace. If completion or an atomic
enqueue/decision is pending, resolve it first; do not repeat completed work.
If complete orphan artifacts exist, use their specified ordinary recovery path.

For a claim accepted after a previous wake ended, the same stable worker may
continue when all of the following hold:

- CONTROL/ADMISSION and its own automation are enabled, with lab mode running.
- The exact original claim/speculation receipt is accepted and names that worker.
- Current POOL still binds the same task, original run, token, generation and
  attempt (if v4), with no winner, fencing or competing ownership replacement.
- The lease is still valid. Do not revive expired rights by submitting a heartbeat.
- The prior invocation is actually recorded terminal by the scheduler. A lease,
  elapsed time, a changed prompt, or a new wake is not proof of that. Use the prior
  run record or a matching completed result whose run ID and completion timestamp
  precede the current invocation. If the relevant runtime is unknown or still
  in progress, preserve the blocker rather than starting a duplicate execution.

Retain the **original run_id and namespace**. The new scheduler invocation is
operational context, not a replacement research identity. Preserve the task's
original method-policy version and all original/adopted contributors. Inspect
partial files before continuing; do not overwrite or re-run them blindly.
If fewer than 30 minutes remain, send an ordinary heartbeat under that exact
identity and wait for acceptance before work. Otherwise continue directly and
heartbeat at the existing phase boundaries. Neither resumption nor heartbeat
counts as substantive progress, a new attempt, or an additional scientific unit.

`worker_handoff.resume_existing` checks a supplied current snapshot and exact
receipt without mutating either or exposing the token. Its runtime-terminal flag
must come from an actual tool observation; it does not authenticate an external
scheduler. Historical references may require archive hydration at the same
coordination commit. An expired or fenced admission follows the existing
180-minute/recovery rules; this repair does not relax those gates.

A verified terminal prior invocation with a still-valid admission can use this
same-owner continuation immediately; the 180-minute expired-admission recovery
threshold does not apply to it. Another fixed-role worker can report the exact
owner, automation, task and original run and request the saved owner's wake.
A `run_now` response of `inline_run` is work for the current turn, not evidence
that a background worker started. It does not permit W1, W2, W3 or HEALTH to
assume CURATOR's registered role. Authorized front-desk execution must follow the
saved owner's role and the exact original admission. Preserve unknown runtime
or ownership as a blocker.

## Separate maintenance capacity

Myk explicitly requested a separate pool for the graph maintenance loop.
`CONTROL.budgets.max_running_maintenance_tasks = 1` enables that separation:

| Admission pool | Capacity | Eligible work |
|---|---:|---|
| Ordinary | 3 total, at most 2 scientific | Existing worker/HEALTH tasks, including Graph Validation experiments and their independent reviews |
| Maintenance | 1 | CURATOR's nonexperimental maintenance pass only |

No new automation or worker identity is created. Cross-pool identity swapping is
forbidden. Science submitted by Graph Validation uses ordinary scientific slots;
it cannot be relabelled maintenance to bypass experiments, reviews or scope caps.
The one-task-per-identity rule, resource locks, global/manual holds and pending
work checks still see both pools. The ordinary publication lock is unchanged.
The configuration is optional for historical replay: old recorded controls
without the new field retain the previous shared-cap interpretation.

## Report what was actually observed

Canonical `status=running` records a held admission, not a live-process probe.
Report it as **admitted** unless separate runtime evidence supports a stronger
statement. Record accepted checkpoints/results separately. A heartbeat or resumed
conversation is not an experimental result. Display projections expose admission
counts by pool and accepted checkpoint counts, with runtime explicitly unknown
from admission alone. No physical exactly-once execution or scheduler liveness
guarantee is introduced.


## Separate bounded visitor reviews

When trusted CONTROL explicitly sets `budgets.max_running_visitor_tasks`, only
registered visitors holding an exact method- or result-review grant consume that pool. The
authorized bound is three. Ordinary workers retain three admissions and the
two-science cap; maintenance retains one. With the visitor budget absent, the
historical shared/ordinary accounting remains, including in journal replay.
Display summaries report visitor admissions separately using the same gate
classification. They do not assert execution liveness. See VISITORS.md for
actual fresh-context provisioning and immutable one-review grants.

With the enabled December 3 visitor-first policy, apply
[REVIEW_DISPATCH.md](REVIEW_DISPATCH.md) in the same invocation after an accepted
completion or atomic handoff creates/releases a review. Provision its independent
visitor before returning, within available visitor slots, instead of deferring
the handoff to another resident's hourly wake. Resolve the original receipt
first; an unknown completion outcome is not permission to duplicate a review.


## Earlier continuation for protected maintenance

The November 29 [bounded recovery-wake policy](RECOVERY_WAKES.md) arranges an
acknowledged temporary hourly CURATOR schedule before starting a new protected
lease, then restores normal cadence. Resume the original task only under the
same checks above. This is an earlier opportunity, not guaranteed scheduling
or permission to revive expired rights. Preserve partial evidence at phase
boundaries. See [gateway diagnostics](GATEWAY_RELIABILITY.md) for durable inbox
reconciliation when a command has no receipt.

## Planner publication isolation and evidence waits (December 1)

Read [EVIDENCE_WAIT.md](EVIDENCE_WAIT.md). New opted-in plan/synthesis claims
hold only their question-local planner resource; use atomic finalization.
An original planner blocked on a frozen checksum-pinned source can preserve
its partial report and yield through the exact evidence-wait command. Do not
hold a lease while repeating inaccessible evidence acquisition. An expired
admission still needs authorized recovery; a parked task is nonterminal and
must not be reclaimed without a verified source cache and accepted resume.

