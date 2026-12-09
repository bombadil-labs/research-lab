# Planner resource isolation and pinned evidence waits (December 1, 2026)

The user explicitly authorized source-acquisition isolation and publication
serialization at finalization. This version opts in via trusted CONTROL:
`planner_publication_policy: atomic-finalize-v1` and
`planner_evidence_wait_policy: pinned-source-cache-v1`.

## Admission and publication

New plan/synthesis claims acquire only question-local planner ownership
(`planner-question:<question_id>`) instead of the global publication resource.
Other task-specific resource keys, ordinary capacity, independent-review,
scope, lease, manual pause and retry limits remain. Two planners for the
same question cannot overlap, including a legacy admission. The recorded owner
policy fixes the contract for that admission and historical replay; old live
admissions retain their legacy publication lease. No shared pointer writes by
a split planner. Write only unique append-only artifacts. Use **atomic**
`enqueue`/ `decision` with `finalize:true` and the verified original
REPORT/RESULT/packet/method evidence; bare `complete` still requires verified
original planner identity. The gateway's single serialized revision/CAS
transition is the publication boundary. Existing publish/reconcile and legacy
publication owners retain exclusivity; a split planner retries finalization
if one holds that resource. Never treat a rejected command as a result.

## Unavailable evidence: yield, not repeat a doomed claim

This first evidence-wait policy is deliberately restricted to planner tasks
with an immutable main portfolio packet and companion `SOURCE_PINS.json`
(`<packet stem>/SOURCE_PINS.json`, entries in `external_sources` with
repository, commit, path, sha256). No arbitrary source substitution.
Before yielding, preserve a nonfinal blocker report in the exact original
run's decision namespace with the original run identity, failed access
attempts, missing source/version, any useful partial work and contributors.
Submit `wait_for_evidence` with exact task_id, expected_revision, and data:
```json
{"source_run_id":"original-run","source_generation":1,
 "blocker_report_path":"lab/factory/decisions/<task>/<run>/PLANNING-PROGRESS.md",
 "missing_sources":[{"repository":"owner/repo","commit":"40-hex",
 "path":"source.pdf","sha256":"64-hex"}]}
```
The original still-valid worker must include the exact ordinary lease token
and generation; it may voluntarily yield before expiry. HEALTH or an
authenticated front desk may fence an expired admission only after 180
minutes since heartbeat. Same-head inventory and atomic publication
preconditions protect partial artifacts and reject final results or accepted
handoffs. An expired worker cannot revive itself or bypass those gates.
The receipt has `status: blocked, phase: waiting_for_evidence`.
The task is unowned, consumes no admission or publication lock, and retains
all its original source, retry and contributor history. The explicit
nonterminal phase is encoded under existing status `blocked` so old readers,
exhaustion and dependent-work gates remain conservative. It is **not** a
failed scientific result or completed plan. Do not claim it or use ordinary
execution retry. Independent programs can advance; dependent work cannot
pretend the blocked evidence is available.

An interrupted planner that wrote `REPORT.md` but no `RESULT.json` instead uses
[partial planner recovery](PARTIAL_PLANNER_RECOVERY.md#report-without-a-result-december-9)
when its ordinary recovery guards hold. That route preserves the draft and
requeues the same task; it does not waive this evidence-wait source contract.

## Acquire source outside planning admission; resume only with evidence

Source-cache preparation is nonexperimental evidence acquisition, outside a
planner lease; preserve exact source authorization and provenance. In an
append-only coordination commit, write for each requested digest
`lab/factory/source-cache/<sha256>/source.bin` (original exact bytes),
`readable.md` (usable source extraction with page labels and limitations),
and `manifest.json` (`schema: lab-source-cache-v1`, `source`: exact four
fields above, `readable_sha256`, `extraction_method`). Keep the file paths
immutable; do not substitute another edition. Source bytes are bounded to
10 MB and verified against the original SHA256 and Git blob identity. The
gateway checks the readable extraction bytes and declared provenance, **not**
the correctness of extraction, completeness of source interpretation, or
scientific truth. The new planner must still read and verify the required
passages. If the cache is inaccessible, do not submit a duplicate claim.
A resident, HEALTH or authorized front desk may submit
`resume_evidence_wait` with exact task, expected revision, and
`data: {wait_id,source_generation}` (current parked generation).
All missing source cache entries must be present and verified at the same
immutable coordination head; no manual hold or retry-budget bypass. Requeue
the same task, preserve wait history, then obtain a fresh accepted claim.

The audit records due evidence checks after six hours; this is a review
deadline, not automatic retry or guaranteed PDF retrieval. Check cache
availability without consuming an admission. Report a precise blocker if no
new source evidence is accessible. A repeated due observation should go to the
operational auditor, not start another futile planning attempt. Existing
non-manifest blockers still use the prior recovery/assessment paths.
