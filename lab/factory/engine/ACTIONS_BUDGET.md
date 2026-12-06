# Actions budget containment

Myk reported on December 6, 2026 that 90% of December's GitHub Actions allowance had already been consumed and requested a change. The front desk paused all five scheduled lab jobs and obtained an accepted gateway pause at revision 1416, recorded 2026-12-06T18:29:56.452219Z.

## Current operating rule

Automatic GitHub-hosted admission and dashboard jobs are disabled. The trusted reusable jobs allow only `workflow_dispatch`, before runner allocation. The dashboard caller is replaced on main and all five watched source branches; all thirteen command/scout lanes also have manual-only gateway callers. The trusted job gate protects any older automatic caller before runner allocation.

Manual hosted runs remain an explicit operator recovery option and consume the remaining allowance. Workers must not dispatch, re-enable or rerun old hosted jobs as a normal response to an unprocessed command. A rerun can reuse an older resolved workflow and bypass the new automatic-job gate; it remains an explicit cost-bearing operator choice. Keep durable commands and original IDs; never replace an unknown outcome with a new command, bypass admission, or edit canonical state directly. The budget hold is deliberate and must not be treated as an operational failure to auto-repair.

The resident, health and curator automations retain their saved prompts and schedules and are held again after the scheduled-runtime check below. Their enabled states may be restored only after a supported scheduled execution path is verified and a new exact canonical resume authorization is accepted. The earlier r1417 resume is historical and cannot release this later hold. Read fresh canonical state and scheduler records for current status. No calendar-based automatic restart, paid-service purchase, spending-limit increase or repository visibility change is included.

## Scheduled-runtime hold after the rollout check

The actual W2 occurrence scheduled for 2026-12-06T21:25Z completed with a capability blocker: its environment reports no `exec_command`, `write_stdin` or `apply_patch`. It preserved its original admission and both proposal files, and submitted no command. The successful manual front-desk connector trial does not establish scheduled-worker compatibility.

All five existing automations were disabled again at 2026-12-06T21:40Z, with their exact prompts, schedules, models and settings preserved. The new immutable pause authorization is `lab/factory/authorizations/pause-scheduled-runtime-20261206T2141Z-v1.json`; verify its accepted canonical receipt for the actual pause revision. This hold supersedes the earlier resume rollout. Do not restart workers merely because the earlier r1417 resume receipt exists.

A bounded Vercel Sandbox probe successfully ran Python and verified private-file bytes, then stopped after 49.147 seconds. Each remote tool call took about 5–7 seconds. The current serial gateway/file protocol would multiply that latency, so no remote facade or recurring sandbox allocation was deployed. The existing manual connector remains available to the front desk with its normal authority and receipt checks.

Before any further resume, verify a real execution-capable scheduled environment or a dedicated self-hosted runner and its command-to-receipt handoff. Preserve W2's original saved work and recovery rules; do not replace its proposal or act as W2. See [the observed blocker](../maintenance/actions-budget-20261206/SCHEDULED_RUNTIME_BLOCKER.json) and [the concrete runner plan](../maintenance/actions-budget-20261206/RUNNER_PLAN.md).

## Measured cause

The API audit around 2026-12-06T18:23Z found 834 workflow runs since December 1 00:00 UTC: 598 admission gateway, 218 dashboard and 18 engineering PR checks. Of those, 794 were triggered by pushes. The latest sampled gateway job took 161 seconds: 147 seconds in command admission/projection and four seconds in the tests. A dashboard job took 18 seconds. GitHub rounds started hosted jobs up to whole minutes.

These counts and sampled durations are not an invoice. Organization billing is unavailable through this connector; the 90% notification is user-reported. The deprecated run-usage endpoint returned misleading zero billable time, so it is not used to estimate remaining allowance. See the adjacent immutable audit record and original run URLs.

Reducing the cron frequency or removing the tests would leave the main cost driver: allocating a hosted runner for each durable command, plus separate dashboard refreshes. Keep PR verification; cancel superseded checks on the same PR.

## Sustainable execution boundary

Move frequent gateway execution off GitHub-hosted runners while retaining the same trusted-main code, real authenticated account, worker-lane identity, immutable source checks, reducer, storage checks, atomic compare-and-swap publication and receipt recovery. A connector host must be explicitly identified as such; never fabricate Actions runtime variables or reuse a worker identity as an administrator. The reviewed connector replacement and its successful paused live invocation are recorded below; any actual canonical pause still requires its exact front-desk resume receipt.

The dashboard should be built alongside a verified gateway refresh or on demand instead of starting a separate hosted job for every broad path match. A durable self-hosted runner is another option when an actual host and scoped credential are supplied; merely having Vercel or Neon connected does not establish such a runtime.

## Evidence

- Pause authorization: `lab/factory/authorizations/pause-actions-budget-20261206T1829Z-v1.json`.
- Accepted receipt: canonical `lab/factory/receipts/FRONT_DESK/pause-actions-budget-20261206T1829Z-v1.json`.
- Initial audit: `lab/factory/maintenance/actions-budget-20261206/AUDIT.json`.
- Billing semantics: https://docs.github.com/en/actions/how-tos/monitor-workflows/view-job-execution-time.
- Job timing sample: https://github.com/bombadil-labs/research-lab/actions/runs/47683478847.

## Earlier connector rollout — historical and superseded

The full paused live invocation `connector-d884c4f52cfe44f0a1efa1e6280d1e90` completed successfully at `2026-12-06T20:10:26.361895Z`: 948 bridge operations, no failures, canonical revision 1416 still paused. Its actual authenticated account, trusted source manifest and published diagnostic are recorded in [ROLLOUT.json](../maintenance/actions-budget-20261206/ROLLOUT.json). The first cold pass took about 33 minutes including full projection rebuilding and controller pauses; this is observed runtime, not Actions billing.

The reviewed archive prefetch uses the existing hash-checked cache and unchanged full state hydration. It downloads only referenced immutable objects in parallel and can reuse verified objects within a workspace. It does not change admission, scientific state, reducer, canonical CAS or receipt rules.

The earlier resume authorization `lab/factory/authorizations/resume-connector-budget-20261206T2012Z-v1.json` was accepted at r1417, and the five original enabled flags were restored after verified canonical readback. The subsequent receipt-metadata repair completed successfully at 2026-12-06T21:23:57.016233Z with canonical revision 1418 unchanged. Those events remain valid history; they do not authorize release of the later scheduled-runtime hold.

The first substantive scheduled W2 wake exposed the missing execution tools described above and submitted no command. W2's original proposal files remain durable, and its original task/run identity and recovery checks must be preserved. No worker may submit a replacement on W2's behalf. Any future rollout requires a proven scheduled execution path, a new explicit resume authorization and its accepted receipt, and fresh running-state readback before the original enabled flags are restored.
