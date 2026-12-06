# Actions budget containment

Myk reported on December 6, 2026 that 90% of December's GitHub Actions allowance had already been consumed and requested a change. The front desk paused all five scheduled lab jobs and obtained an accepted gateway pause at revision 1416, recorded 2026-12-06T18:29:56.452219Z.

## Current operating rule

Automatic GitHub-hosted admission and dashboard jobs are disabled. The trusted reusable jobs allow only `workflow_dispatch`, before runner allocation. The gateway's old command-lane callers still resolve the trusted main job, so their push events cannot allocate a hosted runner. The dashboard caller is replaced on main and all five watched source branches.

Manual hosted runs remain an explicit operator recovery option and consume the remaining allowance. Workers must not dispatch, re-enable or rerun old hosted jobs as a normal response to an unprocessed command. A rerun can reuse an older resolved workflow and bypass the new automatic-job gate; it remains an explicit cost-bearing operator choice. Keep durable commands and original IDs; never replace an unknown outcome with a new command, bypass admission, or edit canonical state directly. The budget hold is deliberate and must not be treated as an operational failure to auto-repair.

The resident, health and curator automations retain their saved prompts and schedules but are disabled. Research remains paused until a replacement execution path has been reviewed, verified and explicitly rolled out. No calendar-based automatic restart, paid-service purchase, spending-limit increase or repository visibility change is included.

## Measured cause

The API audit around 2026-12-06T18:23Z found 834 workflow runs since December 1 00:00 UTC: 598 admission gateway, 218 dashboard and 18 engineering PR checks. Of those, 794 were triggered by pushes. The latest sampled gateway job took 161 seconds: 147 seconds in command admission/projection and four seconds in the tests. A dashboard job took 18 seconds. GitHub rounds started hosted jobs up to whole minutes.

These counts and sampled durations are not an invoice. Organization billing is unavailable through this connector; the 90% notification is user-reported. The deprecated run-usage endpoint returned misleading zero billable time, so it is not used to estimate remaining allowance. See the adjacent immutable audit record and original run URLs.

Reducing the cron frequency or removing the tests would leave the main cost driver: allocating a hosted runner for each durable command, plus separate dashboard refreshes. Keep PR verification; cancel superseded checks on the same PR.

## Sustainable execution boundary

Move frequent gateway execution off GitHub-hosted runners while retaining the same trusted-main code, real authenticated account, worker-lane identity, immutable source checks, reducer, storage checks, atomic compare-and-swap publication and receipt recovery. A connector host must be explicitly identified as such; never fabricate Actions runtime variables or reuse a worker identity as an administrator. Until a supported replacement is verified, the hold remains in force.

The dashboard should be built alongside a verified gateway refresh or on demand instead of starting a separate hosted job for every broad path match. A durable self-hosted runner is another option when an actual host and scoped credential are supplied; merely having Vercel or Neon connected does not establish such a runtime.

## Evidence

- Pause authorization: `lab/factory/authorizations/pause-actions-budget-20261206T1829Z-v1.json`.
- Accepted receipt: canonical `lab/factory/receipts/FRONT_DESK/pause-actions-budget-20261206T1829Z-v1.json`.
- Initial audit: `lab/factory/maintenance/actions-budget-20261206/AUDIT.json`.
- Billing semantics: https://docs.github.com/en/actions/how-tos/monitor-workflows/view-job-execution-time.
- Job timing sample: https://github.com/bombadil-labs/research-lab/actions/runs/47683478847.
