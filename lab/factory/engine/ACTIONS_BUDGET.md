# Actions operating policy and budget history

## Current policy: public standard runners, December 7

Myk made `bombadil-labs/research-lab` public on December 7, 2026 and explicitly
asked to resume. The repository's numeric identity remains `1457475334`.
GitHub's [Actions billing policy](https://docs.github.com/en/billing/concepts/product-billing/github-actions)
makes standard GitHub-hosted execution free for public repositories. This
rollout uses `ubuntu-latest`; it does not select a larger runner or increase a
paid spending limit. Existing private-repository usage is historical usage,
and artifact/storage billing is separate.

The trusted reusable admission and dashboard jobs require the canonical
repository name and ID, explicit `visibility == 'public'`, and an allowed
event/ref/actor before runner allocation. PR verification has the same public
repository boundary and retains its read-only token. A private, missing or
unexpected visibility value skips the job. These are guards on new invocation
contexts, not a cancellation of work already running under an earlier context.
Do not rerun an old workflow to bypass a closed gate. If visibility changes,
preserve original commands and report the blocked transport.

### Admission and worker transport

The normal transport is again native GitHub Actions. Workers publish immutable
command JSON through their existing GitHub tools; hosted Ubuntu executes the
trusted-main gateway. Scheduled workers do not need a local shell, Python
runtime or connector-host process. The existing trusted-main source,
registered-principal validation, admission/recovery rules, canonical
compare-and-swap and exact receipt checks remain unchanged.

The lane caller watches command JSON and scout scan JSON only. Resident,
HEALTH, CURATOR and scout branches are explicit. The existing bounded
`research/commands-visitor-*` namespace remains available for newly provisioned
visitors; the gateway still requires each exact trusted registration, grant and
principal. The thirteen existing lanes are caller-rollout targets, not a closed
future visitor registry. No wildcard outside that visitor namespace is added.

A separate main-only caller watches front-desk authorization JSON and the
gateway workflow files. Deploying the stable caller to command lanes therefore
does not allocate one runner per workflow-file update. The hourly sweep at
minute 17 recovers original durable inputs after a failed, missed or coalesced
push. All admission entries share the existing non-cancelling
`lab-admission-gateway-v3` concurrency group and fifteen-minute bound. Neither
a workflow success nor a push grants admission: follow the exact
[30/120/300-second receipt checks](WORKER_HANDOFF.md), retain pending IDs, and
never create an `inspect` command merely to learn current status.

The reviewed [connector host](CONNECTOR_HOST.md) remains an optional operator
recovery path when a real local execution environment is available. It retains
its own authenticated identity and canonical CAS checks; it is not a prerequisite
for scheduled workers and does not impersonate Actions or a worker.

### Dashboard and PR checks

The dashboard push filters cover its actual main policy/projector files and
coordination POOL, method catalog, graph and discovery backlog. Commands,
receipts, diagnostics, raw work files and generated `dashboard/data.json` do
not trigger refreshes. The existing non-cancelling dashboard concurrency group
coalesces bursts, and publication commits only changed projected data.

Gateway writes made with `GITHUB_TOKEN`
[do not start another push workflow](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).
The original bounded dashboard schedule at minutes 17 and 47 therefore remains
necessary. An accepted transition can wait for the next scheduled refresh,
normally up to the next half-hour opportunity plus execution time; GitHub may
delay scheduled jobs, so this is not a guaranteed maximum. The dashboard stays
a source-pinned projection, not the authority for live admission. Its current
source pin can still advance after a diagnostic commit on a scheduled refresh;
this change narrows triggers rather than changing projector semantics.

PR verification keeps the existing full gateway and connector tests. Only
superseded runs for the same PR are cancelled; admitted gateway execution is
not cancelled to save time.

### Resume sequence and current authority

The December 6 scheduled-runtime pause at canonical revision 1419 remains the
starting state for this rollout. Restoring workflow triggers does not release
that pause. First verify a new public-hosted canary using the trusted main
definition while canonical state remains paused. Then publish a new immutable
front-desk resume authorization backed by Myk's December 7 instruction, verify
its exact accepted canonical receipt and fresh running state, and restore the
original five saved automation enabled flags. Preserve their existing prompts,
models, cadence and other settings. The earlier r1417 connector resume does
not release the later hold.

Read fresh canonical and scheduler state for the actual rollout outcome. Keep
W2's original saved proposal and task/run identity intact; an expired admission
must follow its existing recovery route. Restoring Actions does not renew a
lease, authorize another worker to act as W2, or acknowledge CURATOR's pending
cadence generation. Those checks remain separate.

## December 6 containment history

Myk reported on December 6, 2026 that 90% of December's GitHub Actions allowance
had already been consumed and requested a change. The front desk paused all
five scheduled lab jobs and obtained an accepted gateway pause at revision
1416, recorded 2026-12-06T18:29:56.452219Z.

The initial containment made admission and dashboard callers manual-only,
including all thirteen command/scout lanes and all five dashboard source
branches. Trusted reusable jobs also required `workflow_dispatch` before
runner allocation. The purpose was to stop automatic private-repository
runner consumption. The December 7 public standard-runner policy above
supersedes that transport restriction; it does not erase the canonical pause
or its receipt requirements.

### Measured cause

The API audit around 2026-12-06T18:23Z found 834 workflow runs since December 1
00:00 UTC: 598 admission gateway, 218 dashboard and 18 engineering PR checks.
Of those, 794 were triggered by pushes. The latest sampled gateway job took
161 seconds: 147 seconds in command admission/projection and four seconds in
the tests. A dashboard job took 18 seconds. GitHub rounds started hosted jobs
up to whole minutes.

These counts and sampled durations are not an invoice. Organization billing
was unavailable through the connector; the 90% notification is user-reported.
The deprecated run-usage endpoint returned misleading zero billable time and
was not used to estimate remaining allowance. Reducing only cron frequency or
removing tests would not have addressed the principal cost driver: allocating
private-repository hosted runners for each command and broad dashboard match.

### Connector rollout and scheduled-runtime blocker

The full paused live invocation
`connector-d884c4f52cfe44f0a1efa1e6280d1e90` completed successfully at
`2026-12-06T20:10:26.361895Z`: 948 bridge operations, no failures, canonical
revision 1416 still paused. Its actual authenticated account, trusted source
manifest and published diagnostic are recorded in
[ROLLOUT.json](../maintenance/actions-budget-20261206/ROLLOUT.json). The first
cold pass took about 33 minutes including full projection rebuilding and
controller pauses; this is observed runtime, not Actions billing.

The reviewed archive prefetch uses the existing hash-checked cache and full
state hydration. It downloads referenced immutable objects in parallel and
reuses verified local objects without changing admission, scientific state,
the reducer, canonical CAS or receipts.

The earlier authorization
`lab/factory/authorizations/resume-connector-budget-20261206T2012Z-v1.json`
was accepted at r1417, and the original five enabled flags were restored after
canonical readback. The later receipt-metadata repair completed successfully
at 2026-12-06T21:23:57.016233Z with revision 1418 unchanged. These remain valid
historical observations.

The actual W2 occurrence scheduled for 2026-12-06T21:25Z then reported no
`exec_command`, `write_stdin` or `apply_patch`. It preserved its original
admission and both proposal files and submitted no command. A manual
front-desk connector trial had not established scheduled-worker compatibility.
All five existing automations were disabled again at 2026-12-06T21:40Z,
preserving their saved settings. The immutable authorization
`lab/factory/authorizations/pause-scheduled-runtime-20261206T2141Z-v1.json`
produced the later accepted pause at r1419.

A bounded Vercel Sandbox probe ran Python and verified private-file bytes,
then stopped after 49.147 seconds. Each remote tool call took about 5–7
seconds; no remote facade or recurring sandbox allocation was deployed.
The December 7 native Actions transport resolves the missing worker-shell
requirement without requiring that abandoned adapter path. See
[the observed blocker](../maintenance/actions-budget-20261206/SCHEDULED_RUNTIME_BLOCKER.json)
and [the historical runner plan](../maintenance/actions-budget-20261206/RUNNER_PLAN.md).

## Historical evidence

- Initial pause authorization: `lab/factory/authorizations/pause-actions-budget-20261206T1829Z-v1.json`.
- Accepted receipt: canonical `lab/factory/receipts/FRONT_DESK/pause-actions-budget-20261206T1829Z-v1.json`.
- Initial audit: `lab/factory/maintenance/actions-budget-20261206/AUDIT.json`.
- Billing semantics: https://docs.github.com/en/actions/how-tos/monitor-workflows/view-job-execution-time.
- Job timing sample: https://github.com/bombadil-labs/research-lab/actions/runs/47683478847.

