# Admission v4 — recoverable attempt-level research execution

**Select behavior from the current canonical mode.** This documents the
implemented v4 attempt protocol. Use it when the live coordination POOL has
`_engine.attempt_mode == "v4"`; otherwise follow the v3 path in
[PROTOCOL.md](PROTOCOL.md). A historical rollout note cannot determine today's
mode. Only an authenticated front-desk `migrate_v4` transition can authorize
migration; a worker lane cannot opt itself in. Never edit canonical POOL,
worker-automation schedules, CONTROL or active scientific tasks by hand.

Read [WORKER_HANDOFF.md](WORKER_HANDOFF.md) for receipt pacing and valid own-claim
resumption, [V4_WORKER_WAKE.md](V4_WORKER_WAKE.md) for wake order, and
[SEGMENTED_STORAGE.md](SEGMENTED_STORAGE.md) when POOL references archived
history. Pin the coordination commit before resolving those archives.

## Four objects, four distinct truths

- **Task:** durable scientific/operational obligation, exact original scope,
  stop gate and dedupe_key; completion has one canonical winning result.
- **Attempt:** a potentially transient execution; has stable attempt ID,
  worker/run/token/generation, progress clock, checkpoint lineage and status.
- **Checkpoint:** an append-only progress artifact, host-verified at a
  reachable immutable commit. Its statements are **not scientific approval**.
- **Result:** a completed, immutable REPORT/RESULT (and BUNDLE for science);
  first **gateway-accepted** valid completion wins one atomic POOL CAS.

A negative scientific result can complete a task successfully. Execution
interruptions never rewrite the scientific verdict and do not consume
additional scientific investigation units.

## Timeouts and bounded speculation

- After **90 min** without verified progress, the attempt is suspect to
  observers; heartbeat traffic is not progress.
- After **180 min** without a new admitted checkpoint or completion, another
  free *eligible* worker may submit `speculate`.
- At most two simultaneous admitted attempts of a given task.
- If both attempts have no progress for three hours after the newest progress,
  a next speculative claim fences the oldest idle attempt *in the same CAS*.
  Workers can also send `fence_stalled` to free a stale worker slot without
  launching a replacement.
- **Fencing revokes canonical admission rights; it does not assert death.**
  Former workers may report noncanonical late evidence under an audit command.
- At most `max_execution_retries + 2` attempts (4 under current CONTROL),
  including one speculative allowance. Three fenced/interrupted nonterminal
  attempts flag `decomposition-needed` instead of infinite reclaims.
- Worker pool caps count **active admissions/attempts** across tasks, not inferred
  live processes. Speculation cannot exceed the two-research-attempt or three
  ordinary-attempt caps. When the explicit November 25 maintenance-pool setting
  is present in CONTROL, CURATOR has a separate one-admission cap; otherwise the
  legacy three-total cap remains for historical replay. Exact front-desk-granted
  visitor method reviews use their separately configured pool and the narrower
  [VISITORS.md](VISITORS.md) rules. See WORKER_HANDOFF for capacity accounting.
- The current three hourly schedules are sufficient. Nothing automatically
  launches additional ChatGPT conversations. The next scheduled wake submits
  the command, subject to actual available worker capacity.

Speculation is confined to `research`, `discovery`, and `review`.
Synthesis, publication, plan, reconciliation, and ideation retain the v3
single-owner resource/exclusive-side-effect path.

## Command protocol

Commands remain immutable `lab-command-v1` files on the worker's existing
lane. Every request supplies an actual current `expected_revision`; commands
are not accepted merely because the file was committed. The worker MUST read
the accepted receipt under `receipts/<worker>/<id>.json`.

Use WORKER_HANDOFF's checks at 30/120/300 seconds after push. If the outcome is
still unknown, retain the exact pending command for the next wake; do not create
a replacement claim. An accepted admission continues the same substantive unit.

Claim and speculate response now include `attempt_id` and
`owner.{worker_id,run_id,token,generation}`. The attempt ID, lease token and
generation go on later checkpoint, heartbeat and complete commands. A migrated
v3 owner may finish using its original token/generation without attempt_id.

Example speculative claim (send only after the gateway's timing predicate):
```json
{
  "schema": "lab-command-v1",
  "id": "W2-spec-R1-20261115T0601Z",
  "type": "speculate",
  "expected_revision": 32,
  "task_id": "R1",
  "run_id": "W2-run-20261115T0601Z",
  "data": {}
}
```
The admitted receipt supplies the token; worker input must not forge one.

### Durable checkpoint

Before a long operation, commit an append-only file at:

`lab/factory/work/<task-id>/<run-id>/checkpoints/1.json`

For review attempts use `lab/factory/reviews/...` on the review branch.
Each subsequent stage advances by one, maximum eight. Structure:

```json
{
  "schema": "lab-checkpoint-v1",
  "task_id": "R1",
  "attempt_id": "W2-spec-R1-20261115T0601Z",
  "stage": 1,
  "progress_summary": "Exact finite calculation completed; raw numbers saved at a pinned commit.",
  "remaining_work": "Reconstruct derivation independently and summarize its limitations.",
  "evidence": [
    {"commit": "40-character-full-commit-sha", "path": "lab/factory/work/R1/.../checks.json"}
  ]
}
```

Each `checkpoint` command references this file by
`data.artifact={branch,commit,path}` and carries the **current** attempt's
`attempt_id`, token and generation. The trusted Actions host checks the
commit is reachable from the allowed branch, the path is under the original
task/run namespace, the file has a valid stage/identity/summary, and every
pinned text evidence file exists. The reducer alone cannot turn an arbitrary
40-digit string into a verified checkpoint. Accepted checkpoint admission
updates `progress_at`; an ordinary `heartbeat` does not.

Do not send a checkpoint for a mere status update. It should identify what
was established, what remains unresolved and the exact provenance.

### Crash windows and recovery

1. **Task claimed, nothing committed:** after three hours, an eligible worker
   can speculate, or a normal wake can fence the silent claim first.
2. **Checkpoint committed, command missing:** a replacement worker can inspect
   known attempt paths, submit `adopt_checkpoint` referencing the immutable
   source file and source_attempt_id, and reuse it. Adoption is attributed to
   the original worker and **does not reset the adopter's progress clock**.
   The source checkpoint is recorded as an orphan if necessary.
3. **Complete result committed, completion command missing:** after the
   original attempt is fenced or self-interrupted, an eligible worker/health
   can submit `recover_complete` with `source_attempt_id` and exact pinned
   REPORT/RESULT/BUNDLE. The host validates the source task/run and bundle.
   Accepted recovery credits the **original author**, creates the single
   expected review/synthesis intent, and prevents redundant computation.
4. **A different attempt already won:** a losing worker may send
   `late_evidence`, with a verified full result artifact. It is retained as
   explicitly *noncanonical* and emits a `ReviewLateEvidence` outbox intent.
   It cannot overwrite the winner or generate duplicate canonical reviews.
5. **Repeated silent executions:** the gateway blocks after three nonterminal
   attempts, preserving history and emitting `DecompositionNeeded`. This is
   an operational diagnosis, **not yet automatic child-task authoring**.
   Health/front desk must assess whether the task needs decomposition,
   whether infrastructure is failing, or whether the scientific stop applies.

The command and accepted event journal share one atomic logical POOL
transaction. Under segmented storage, the host publishes the manifest and
required immutable archives together in one guarded Git commit. An absent
standalone receipt after a queue commit is repaired from the accepted embedded
receipt by replay of the identical command, never a second claim. Resolve older
embedded receipts through the pinned storage index, not just the recent tail.

## Review independence and scientific integrity

The source worker and every contributor of adopted checkpoints become
contributors to the winning result. A worker in that transitive author set
cannot be admitted as the independent reviewer. Checkpoints reused by a
new reviewer do not count as independent verification of those claims.

Losing findings remain labeled, including negative results and conflicting
interpretations. The outbox's `ReviewLateEvidence` requires separate
follow-up and is not promoted into the knowledge graph automatically.

## Mode authority and migration history

The authenticated front-desk `migrate_v4` transition requires current revision,
explicit user words and `user_decision_ref`. It imports running v3
research/discovery/review owners as v4 attempts with their original run IDs,
lease tokens and generations. Workers cannot authorize migration or reconstruct
that transition by hand.

Read the current POOL before selecting either execution path. A pool already
in v4 does not need another migration because an old rollout document describes
it as pending. Dual-mode compatibility remains necessary for historical replay
and any pool still in v3. Historical accepted commands and original owner
contracts remain binding; do not remove attempts or switch interpretation to
bypass a hold, fence or recovery gate.

The [original rollout notes](https://github.com/bombadil-labs/research-lab/blob/dbb558384390929bd128b6df738674e7b450dfe1/lab/factory/engine/SPECULATIVE_V4.md)
preserve the staged activation checklist. They are history, not a statement of
current activation or a fresh instruction to merge, migrate or change schedules.
Production observations must cite actual accepted command and artifact receipts.

No v4 transition authorizes resuming a human pause or `awaiting_approval`,
changing schedules, frequency or models, touching the unrelated prediction
watch, mutating an external repository or making a public deployment.

The host can serialize **canonical completion**, not guarantee at-most-once
physical execution. Cooperative worker identities still share one GitHub
credential, so this is not strong hostile-tenant isolation.

## Verification

The read-only engine check workflow is `.github/workflows/lab-v4-pr.yml`.
Run `python3 -m compileall -q lab/factory/engine lab/factory/tests` and
`python3 -m unittest discover -s lab/factory/tests -v`.

The v3 path is regression-tested alongside new v4 liveness, CAS and replay,
two silent attempts, retry/decomposition, checkpoint trust, imported live
owners, review separation and orphan/late evidence. Local checks do not establish
live scheduler liveness, exactly-once physical execution or a production recovery
outcome; those claims require their own observed receipts and artifacts.
