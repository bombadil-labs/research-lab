# Research Workshop — hourly worker pool v2
**Current v3 admission override:** The authoritative code path is [engine/PROTOCOL.md](engine/PROTOCOL.md) and [ADMISSION.json](ADMISSION.json). Workers do **not** edit `POOL.json` directly: they submit immutable commands and wait for accepted GitHub Actions receipts. This document describes the underlying v2 pool policies and historical rollout; where admission and queue mutation instructions conflict, the v3 gateway protocol wins. The three hourly jobs are enabled after the cutover. Check admission status for remaining unverified end-to-end gates.


Myk's chat is the front desk, private Git is canonical, and the dashboard is an evidence projection. Yang–Mills is the first program, not the mandatory subject of every new question.

**Current operating authority: [WORKER_POOL.md](WORKER_POOL.md) and [CONTROL.json](CONTROL.json).** These supersede the original six-hour fixed curator/investigator/reviewer design preserved in Git history. Do not follow its old four-units/day cap or single investigator pointer.

## Start here

- [Authoritative task queue and active leases](https://github.com/bombadil-labs/research-lab/blob/research/project-coordination/lab/factory/POOL.json)
- [Three hourly workers plus daily scan](POOL_TASKS.json)
- [Question inbox](INBOX.json), preserving research/fallow/hold intent and original words
- [Automatic research discovery](engine/DISCOVERY.md) and the [ranked proposal-only backlog](https://github.com/bombadil-labs/research-lab/blob/research/project-coordination/lab/factory/discovery/BACKLOG.json)
- [Narrative intuition atlas](../../INTUITION_PUMPS.md)
- [Pool transition helper](pool_rules.py) and [twelve local checks](test_pool_rules.py)

Every worker wakes hourly, reads the repo, chooses one ready task, **claims it in Git before working**, then leaves immutable evidence and a fenced completion. Roles are task kinds rather than permanent bottlenecks: any worker can research, review someone else's result, synthesize, or perform a bounded repair. The three existing jobs were updated, not duplicated.

Capacity: three running tasks, at most two investigations and one shared publication/planning operation, up to four active questions. The four-investigations/day cap is removed. Each question has a six-unit checkpoint round, renewable through independent review and an explicit within-scope decision; two no-leverage units still pause a route. Empty queue means idle, not invented work.

## Coordination that survives failure

POOL.json is the sole shared assignment/ownership record. Use its current Git blob SHA for optimistic updates, increment revision and claim generation, verify the returned token, and never overwrite another worker's state. A 90-minute lease plus heartbeat makes progress observable; expiry is not proof of worker death. The daily reconciler checks actual automation run records and committed artifacts before repairing/requeueing. It preserves failed attempts and cannot turn scientific failure into an automatic retry.

A worker cannot review its own artifact. Review binds to the exact commit and records both scientific correctness and narrative fidelity. New result versions require new review. Append-only artifacts survive even if a status update fails. At most two operational retries; persistent contradictions/access failures become blocked and visible.

Existing STATE.json and old singular CLAIM/HANDOFF files remain historical or compatibility records. They must not drive v2 assignments. Only a claimed publication/synthesis/reconcile task updates shared project/review/dashboard pointers. The existing narrow GitHub workflow may project data to main; workers never edit main.

## Maintenance and human control

Daily around 8 a.m. Eastern: failed/stale jobs, dependencies, orphan artifacts, duplicate assignments, stale reviews, queue/display drift, dashboard pipeline and enabled schedules. Compact health/research digest, with weekly portfolio review folded into that pass. Hourly workers surface urgent blockers sooner. Unknown liveness is reported, not resolved by guessing.

Myk can pause the lab or a question in chat. User/front desk owns CONTROL/INBOX and schedule changes. No automatic external publication, PRs/merges, purchases, paid API calls, expensive CI, deployments, secret access or growing agent swarm. Existing task model/effort selections are preserved; no promise of fresh isolated chat contexts or simultaneous execution.

## Current scientific handoff

F001-U1 (replica local-swap feasibility) completed and was independently assistant-reviewed scientific **narrow**, narrative **faithful**. The raw free swap failed; a general weighted change-of-variables possibility is not thereby excluded. Migration consumed that result and queued synthesis F001-S1, not a duplicate investigation. Current state is always in POOL, not this static summary.

Prior P1 worst-case single-link contraction remains paused; P2 generic fixed-tag symmetry is an upstream duplicate and remains retired. No physical selected-law exponential correlation bound or mass gap has been established. The intuition atlas generates questions; source evidence settles mathematical claims.

## Run the local protocol checks

```sh
cd lab/factory
python3 -m unittest -v test_pool_rules.py
```

These are local state-transition checks, not a live concurrency stress test or an exactly-once execution guarantee. The actual Git expected-SHA operation, ownership readback, cooperative protocol, and human control remain essential.
