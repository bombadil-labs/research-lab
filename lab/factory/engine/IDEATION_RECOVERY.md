# Interrupted ideation recovery

An exhaustion epoch has one proposal-preparation task. An interruption does not
authorize another `ideate`, a new slate, or loss of the original drafts.
Recovery revokes canonical admission rights; elapsed time does not prove that a
physical scheduler process terminated.

The December 7 operational repair adds `fence_partial_ideation` for the gap
between an empty namespace and a complete frozen slate. HEALTH may use this
bounded recovery under the standing recovery policy. FRONT_DESK may use an exact
immutable authorization backed by the user's operational-repair instruction.
Both paths retain pause, ownership, generation, exhaustion and retry limits.

## Choose the route from evidence

Read the exact admission and receipt, then inspect a complete immutable
coordination tree before classifying saved files. `liveness_audit` names possible
routes and evidence dependencies; it does not observe namespaces or authorize
the command itself.

| Observed state | Route and boundary |
| --- | --- |
| Live original admission | Continue only as the accepted original owner; inspect actual runtime evidence separately. |
| Expired admission, heartbeat gap below 180 minutes | Preserve the owner and files until the existing recovery window is eligible. |
| Expired and silent for 180 minutes; no files in any original run namespace | `fence_empty_ideation`, then accepted `resume_ideation` for the same task. |
| Same recovery window; one bounded original run namespace with drafts or only one final proposal file | `fence_partial_ideation`, then accepted `resume_ideation` carrying those originals. |
| Both `PROPOSALS.md` and `PROPOSALS.json` exist for a first-attempt parallel ideator | Assess the existing FRONT_DESK `recover_proposal` contract. The complete original slate must remain unchanged and satisfy its source, commit-window and admission checks. |
| Both final files exist for a retried or legacy ideator | Preserve the files and obtain a source-bound FRONT_DESK assessment. Version 1 original-proposal recovery does not authorize this case; do not relabel the files as drafts or empty. |
| Accepted fencing leaves the same task ready | `resume_ideation`, not a new exhaustion epoch. A ready fenced ideator is an intentional intermediate state. |
| New explicit portfolio supersedes the old proposal preparation | Use the existing `supersede_ideation` authorization and preserve obsolete evidence as deferred and unapproved. |
| Retry budget exhausted | Preserve all attempts and ask for the bounded decomposition or stop decision; do not reset the attempt counter. |
| Missing, ambiguous, truncated, nonregular or changing evidence; inconsistent gate | Retain the admission and name the exact missing source or history. No empty/partial classification is justified. |
| Disabled lab or manual/approval hold | Preserve the hold until its applicable accepted authorization. |

## Partial recovery command

Submit through HEALTH's existing registered lane, or a genuine FRONT_DESK
authorization on trusted main:

```json
{
  "schema": "lab-command-v1",
  "id": "unique-recovery-command",
  "type": "fence_partial_ideation",
  "expected_revision": 123,
  "task_id": "ideate:original-command",
  "data": {
    "version": 1,
    "source_run_id": "original-run",
    "source_generation": 1
  }
}
```

Use the actual current revision and original identity. Do not attach an expired
lease token or invent a replacement owner. The host reads POOL and the whole
proposal namespace at one coordination head, preserves every regular file by
path, Git blob hash and size, and publishes only if that head is unchanged.
Concurrent arrival of a final file forces a new read and classification. Empty
fencing now uses the same expected-head publication check.

The inventory is limited to one run directory, at most 128 regular files smaller
than 2 MB each. Both final filenames together, multiple epochs for the same run,
symlinks, invalid paths or incomplete inventories require assessment. Draft
contents are preserved as evidence, never promoted to a completed proposal.

Acceptance records `partial_ideation_recoveries`, the exact original
run/generation, and original contributors. It clears only that owner's slot and
keeps the same gate, standing-question context and task. `resume_ideation` uses a
fresh run namespace and returns all preserved inventories and contributors.
The resumed worker reads those source-pinned drafts before continuing, records
their contribution, and must not overwrite or silently repeat them. A final
slate still needs the normal accepted `propose` receipt.

Lost standalone receipt publication is idempotent: the embedded canonical
receipt is recovered before trying to inspect an already-fenced owner. A push,
workflow completion, successful test or audit recommendation is not admission.

## Regression coverage

`test_partial_ideation.py` exercises legacy and parallel gate preservation,
replay, authority and clock boundaries, unchanged scientific/outbox state,
contributor retention, namespace isolation, changed-head reinspection, late
final/draft arrival, lost standalone receipts, and same-epoch resumption.
