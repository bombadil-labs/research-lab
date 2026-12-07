# Fresh operational reports

Myk authorized this reporting repair on December 4, 2026. It applies to W1,
W2, W3, HEALTH, CURATOR, visitors and front-desk operational status reports.
It changes reporting and observation, not admission, scientific scope, recovery
authority, schedules, models or budgets.

## Start with this invocation

For new admissions, also follow [execution provenance](EXECUTION_PROVENANCE.md):
retain one fresh invocation UUID and the actual first clock, attach that
cooperative marker to new admission commands, and preserve it in the exact
scheduled result. The marker is distinct from a physical scheduler ID and from
the original admitted run. Pending commands remain byte-for-byte unchanged.

Read the actual clock at invocation start. Record `invocation_at`, the stable
actor and execution kind (`scheduled`, `manual` or `visitor`). Keep the actual
scheduler invocation ID separate from an admitted task's original `run_id`,
attempt and generation. A resumed admission keeps its original identity.

For the report's physical scheduler invocation identity, use a run ID only when
the runtime or independent execution evidence binds it to this invocation. Do
not adopt the newest `automations.peek` row just because it belongs to the same automation: another
invocation can overlap. When the binding is unavailable, report the scheduler
run ID as unavailable; a manual invocation reports it as not applicable. This
does not block read-only status or redefine cultivation's existing recorded-run
deduplication key.

Cultivation may separately record an **adapter-correlated scheduler occurrence**
under [CULTIVATION.md](CULTIVATION.md#correlate-a-recorded-scheduler-occurrence).
Its actual recorded ID is the existing one-pass key, not proof of a unique
physical caller. Keep it separate from the report's unavailable invocation ID.
Freeze the first corroborated occurrence for the whole invocation; never adopt
a newer row to open another pass. Original admission, ownership, pending-command,
pause, cadence, recovery and capacity checks still apply. An observation,
registration or authorized schedule-delivery handshake does not require a new
physical invocation ID; preserve actual readback and its existing safeguards.

Resolve current trusted `main` and read its operational instructions, CONTROL
and ADMISSION at that immutable commit. Resolve the current
`research/project-coordination` head and read `lab/factory/POOL.json` at the
returned immutable commit. Preserve the original admitted scientific packet,
source pins, contributor restrictions and stopping conditions.

Conversation summaries, older prompt amendments, prior reports, dashboard
snapshots and archived recovery records are historical leads. They do not
establish today's queue. In particular, a hardcoded old starting task or a
past statement that a proposal is dormant cannot override accepted current
state. Historical authorization boundaries still apply to the admissions
that carry them.

## Refresh before reporting current status

After the invocation's final write or receipt check, resolve a **new** canonical
branch head and read POOL at that commit immediately before composing the
current-status part of the report. The head can legitimately be unchanged.
Keep the branch-read start and successful observation timestamps; pin any
additional evidence needed for that observation to the same commit. Follow
SEGMENTED_STORAGE.md when full historical records are needed. Current task
statuses remain in the manifest, so a simple current queue summary does not
need to hydrate the entire archive.

Every current-status report includes a compact freshness envelope:

| Field | Meaning |
| --- | --- |
| Actor, execution kind, `invocation_at` | This actual reporting invocation |
| Scheduler run ID or explicit unavailable/not applicable | Runtime-bound scheduler identity; never an invented admission ID |
| Cultivation occurrence ID and correlation source, when used | Actual recorded one-pass key; separate from physical invocation identity |
| `observed_at` | When the final canonical read succeeded |
| Canonical commit and POOL revision | Exact source of the current-status claims |
| POOL `updated_at` | When that state last changed, distinct from when it was read |
| Trusted main commit | Operational policy version read for this invocation |

Use ISO timestamps with an explicit offset in machine records; user-facing
times may be shown in America/New_York with their date and zone. Link the
immutable canonical source. A quiet state's old `updated_at` does not make a
successful fresh branch read stale. Conversely, a recent report timestamp
does not make an old pinned snapshot current. A report is an as-of observation,
not a promise that no writer changed state afterward.

For a current blocker, name the exact task/attempt or pending command and the
condition observed in the final snapshot. A completed task's old
`needs_recovery` event, rejected request or recovered owner is history, not a
current blocker. If work was completed during this invocation but another
worker has since advanced its descendants, keep both facts with their source
revisions. Do not turn a receipt confirming your action into a claim that the
entire pool has stayed unchanged.

If a fresh head or POOL read fails, say **current state unverified** and identify
the read failure. Any last verified observation must retain its original
timestamp and commit and be explicitly historical. Do not replay its blockers
as current, declare the pool empty, or initiate recovery from that fallback.
For a large file, Contents can return empty content with `encoding: none` and
an exact blob SHA. Retrieve that immutable Git blob and verify its size/hash
under the existing reader rules. Content still unavailable or incomplete after
that fallback is a read failure, never an empty queue.

## Current gateway transport and quiet status

The December 7 [public Actions restoration](ACTIONS_BUDGET.md) supersedes the
December 6 requirement to run a local connector gateway. Normal workers publish
an immutable JSON command through their assigned GitHub lane; a standard hosted
Ubuntu job runs the trusted-main gateway. The reusable job checks the canonical
repository, public visibility, event, branch and actor before runner allocation.
No local shell, Python process or connector-host adapter is required in a
scheduled worker environment.

A routine status check reads the fresh canonical snapshot directly. Do not
create an `inspect` command solely to learn whether work is available. For an
actual command, preserve its original ID and payload, confirm its lane push,
then follow [the 30/120/300-second receipt checks](WORKER_HANDOFF.md). Only the
exact accepted receipt authorizes the next step. A successful workflow or push
is not an admission receipt. Resolve the original pending command on the next
wake before choosing another task.

The hourly durable sweep can recover a missed or coalesced push. Preserve an
unknown outcome as pending; do not submit a replacement command or rerun an old
Actions job merely to provoke processing. Old reruns can retain an earlier
resolved workflow. If the public gate is closed, or a push/read fails, report
the observed blocker with the original command intact. The separately verified
[connector host](CONNECTOR_HOST.md) remains an optional operator recovery path
for an execution-capable environment, not a scheduled-worker prerequisite.

A genuine canonical pause remains a hold in either runtime. Restoring workflow
triggers does not itself resume research or change a schedule; require the new
applicable front-desk authorization's accepted receipt and fresh running-state
readback. Original ownership, expired-lease recovery, first-clock and
scheduler-occurrence rules remain unchanged.

## Scheduler output is a separate observation

`run_details.last_run` and `run_details.latest_result` may describe different
executions. Associate a result with the recorded latest attempt only when:

1. `latest_result.run_id == last_run.id`; and
2. the result's `created_at` is at or after that attempt's `started_at`.

The second check also handles retries that reuse a run ID. A mismatch is a
previous result, not output from the new attempt. Missing or malformed evidence
means the association is unverified. Preserve both timestamps when explaining
the difference. Neither association nor a recorded `in_progress` status proves
process liveness, successful delivery to the user, or that the reporting
invocation itself is that scheduler run.

For HEALTH, compare prior reports with canonical state and the correctly
associated scheduler result. Report an observed discrepancy without inventing
its cause. A prior report can be correct as of its own snapshot. Investigate
stale-context reuse, delayed output and interface resurfacing separately.

The combined `report_snapshot.assess_schedulers` helper joins a fresh canonical
snapshot with timestamped actual readbacks for the exact registered automation
IDs. Use it, or the same checks through connector reads, to expose unavailable
scheduler evidence, prior-result mismatches and disabled schedules separately
from canonical admissions. It does not bind a physical run to an admission or
infer liveness. See [external-effect reconciliation](EFFECT_RECONCILIATION.md)
for prepared scheduler effects and the independent post-admission audit.

## Implementation and rollout

`report_snapshot.py` provides read-only snapshot, scheduler-result and cultivation
occurrence correlation helpers. Use them when their inputs are available, or
produce the same envelope from fresh connector reads. It exposes sanitized metadata,
not lease tokens, raw prompts or command payloads. Its output is observational;
only accepted gateway receipts authorize actions.

The scheduled bootstrap in WORKER_REPORTING_PROMPT.md takes precedence over
older current-status prose while preserving existing operational instructions.
Install it with a prompt-only update and verify exact readback. Do not infer
model/effort values when the scheduler omits them. CURATOR's exact prompt is
fingerprinted: after an authorized prompt edit, follow CULTIVATION.md's
front-desk `cultivation_register_scheduler` path with a fresh immutable actual
readback and verify the accepted receipt. A prompt update alone does not finish
that rollout.

Prompt composition is `WORKER_REPORTING_PROMPT.md` plus a blank line plus the
existing role prompt. Reinstallations from CULTIVATION_PROMPT.md or the saved
dispatch prompt sources must also retain this reporting prefix. This rollout
preserves every byte of the existing live role prompts beneath the prefix;
their older current-state prose is historical, while original admission and
scientific restrictions remain binding.

This contract cannot change the ChatGPT interface's handling of historical
messages or retroactively label earlier reports. It makes future reports
auditable and prevents a missing fresh read from being disguised as current
state by the supported reporting path.

