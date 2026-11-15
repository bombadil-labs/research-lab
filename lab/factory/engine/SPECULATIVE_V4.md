# Admission v4 candidate — speculative attempts and durable checkpoints

Status: **staged, NOT deployed**. This branch contains a pure attempt reducer and
regression tests. The production v3 runner, pool and automation prompts are unchanged.

## Motivation and policy

A worker session can cease without a terminal ChatGPT scheduler observation.
A single leased owner then blocks its task. Treat absence of progress as a
capacity/liveness signal, not proof of worker death or scientific failure.

* Mark an attempt suspect after 90 minutes without **verified progress**.
* After 180 minutes of no progress, an available eligible worker may start
  **one** speculative duplicate. Three hourly worker schedules remain unchanged.
* Both attempts can continue. The first **valid gateway-accepted complete**
  command wins an atomic expected-SHA queue write.
* Winning is by admission commit order, **not** file timestamp or first upload.
* Later completions lose fencing and cannot mutate canonical result or spawn
  duplicate reviews/syntheses. Losing artifacts remain immutable provenance.
* Each attempt consumes a live execution slot; count concurrent attempts for
  all budgets, not merely task objects. Default two attempts/task maximum.
* An attempt must not use a worker currently busy on any other active attempt.
* Keep task scientific unit count once per canonically completed scientific
  task. Do not count duplicate executions as new research units.
* A negative scientific result is a successful execution and is never retried
  merely for being negative.
* Checkpoints can include sources, exact tests, code, uncertainty, negative
  results and a continuation packet; they are *not* scientific completion.
* Three interrupted/nonterminal attempts trigger a bounded diagnostic for
  decomposition rather than unlimited retries; preserve task question and
  research authorization. Do not decompose just to evade falsifiers/stops.

## State shape (backwards compatible projection)

Existing task fields are retained for older v3 records during migration.
New tasks have `attempts_v4` and `winning_attempt_id`. A v3 running
owner must be migrated to one v4 attempt **without invalidating its existing
token**. Its legacy owner becomes a derived compatibility projection until
all v3 commands are drained. Migration must be deterministic and idempotent,
preserving attempt_history, generation, and source result commit.

A v4 attempt has stable id, worker_id, run_id, token, generation, state,
started_at, heartbeat_at, progress_at, immutable checkpoints[] and optional
result/terminal evidence. Immutable checkpoints have a stage, attempt_id,
branch, path, commit and explicit evidence provenance.

## Commands and host trust boundaries

1. `claim` creates the first attempt. A `speculate` command creates an
   additional attempt after the stall predicate and concurrency checks.
2. `heartbeat` only updates heartbeat_at; it cannot reset the stall clock.
3. `checkpoint` requires the Actions host to fetch and validate an immutable
   file on the permitted artifact branch at the exact 40-character commit.
   Validate attempt ownership, stage advancement, content/schema and factual
   evidence before advancing progress_at. The checkpoint's path is unique and
   append-only. `gateway_verified` is a HOST-SUPPLIED fact, never accepted
   from user/worker command JSON.
4. `complete` requires the existing host readback of REPORT/RESULT and typed
   BUNDLE where applicable. The winning completion is a **single CAS reducer
   transition** that also applies existing review/synthesis side effects once.
5. `interruption` is recorded only with an audit reference. The absence of
   scheduler terminal facts never changes an experiment's scientific verdict.
6. `diagnose` should create only one deduplicated operational work item for
   a parent needing decomposition assessment. That item must obey existing
   scope/approval/resource rules; child tasks require explicit success/stop
   tests and immutable parent lineage.

In the pure candidate reducer, the `gateway_verified` flag models the
adapter's verification result. **Do not expose it as trusted command input.**
The production runner must construct it only from authenticated fetch/readback.

## Reviewer independence

The resulting scientific review is independent only if its *stable reviewer
worker identity* differs from every author whose evidence it assesses.
Checkpoint reuse preserves contributing author identities. No speculative
reuse silently converts a resumed analysis into independent verification.

## Failure semantics and safety

Speculation trades potentially duplicate computation for availability.
Fencing and serialized CAS prevent duplicate canonical completion but
**do not guarantee at-most-once execution**.

Speculation is disallowed while disabled, under approval hold (except
permitted health observation), when question authorization is withdrawn,
or when the task was cancelled. A running worker is never forcibly killed
because a duplicate won. Subsequent commands are rejected/superseded.

The gateway's existing idempotent command receipt/journal remains canonical.
If a command is committed but its receipt isn't materialized, replay the
*identical* command to recover the receipt; do not create another attempt.

## Deployment checklist — MUST complete before enabling v4

- [x] Pure reducer candidate committed to separate feature branch.
- [x] Regression tests authored (not yet executed/CI verified).
- [ ] Integrate with machine.py claim/heartbeat/complete and with runner.py
      host-supplied verified checkpoint facts. Reject forged verification.
- [ ] Test CAS races, stale expected_revision, receipts after host crash,
      migration with active v3 claims, hold/pause modes, capacity across tasks,
      and selected-source evidence adoption.
- [ ] Wire hourly worker prompts to check recovery before selecting new work;
      do not spin up new automations.
- [ ] Extend health reconciliation and outbox diagnostics.
- [ ] Run full existing suite and CI; review production fixture replay.
- [ ] Only then authorize a main deployment and migration. Never hand-edit POOL.

Current F001-U3 review remains a **v3** leased task. This draft does not
release, steal, or reassign it.
