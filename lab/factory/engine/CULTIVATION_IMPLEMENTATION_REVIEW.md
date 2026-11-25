# Graph cultivation implementation review — 2026-11-25

## Authorized behavior

Implements the reviewed Graph Cultivation design from PR #13 and Myk's request
to wire it up. Adds one CURATOR automation and a standing Graph Validation
project. Maintenance reads existing evidence; experimental work goes through
ordinary W1–W3 admission, exact independent review and synthesis.

The three-running-task/two-science-task limits, existing worker/HEALTH schedules,
models, and scientific authorization boundaries are preserved. HP26 remains a
proposal. Installation is a separate immutable front-desk command: code on main
does not imply accepted activation.

## Review findings addressed

- Historical method extractions lacked an exact independent assessment path.
  Standalone method review now binds actual immutable definitions, without a
  fictitious parent result. Maintenance audits may assess only independent exact
  targets; prospect mode cannot assess. Revisions preserve originals and inherit
  contributor exclusions.
- Scheduler delivery needed its own verified state. A generation-bound intent,
  preparation, external update, actual readback and admitted acknowledgement are
  separate. Pending, stale or uncertain delivery remains visible. Manual/global
  pauses are not automatically undone.
- Empty scans, waiting and unknown runtime are different outcomes. Two truly
  empty covered passes across both modes at one semantic epoch are needed for
  dormancy. Pending scientific work, command receipts, late evidence and unknown
  runtime block no-op counting.
- A claim's scientific result and an orchestration result are different.
  Maintenance cannot submit method executions or measured costs. New evidence
  needs a bounded frozen Graph Validation request, including negative and
  inconclusive graph dispositions.
- Interrupted maintenance must preserve original evidence and contributors.
  Complete orphan recovery and host-proven empty fencing are distinct; partial
  evidence blocks repeat work. Repeated empty interruptions require repair.
- An expired installation observation must receive a terminal rejection rather
  than repeatedly aborting the gateway. Front-desk host validation now records
  that rejection. Historical journal replay remains compatible.
- Main advanced during implementation with the separate ideation recovery fix
  at `7e630d57edd33b8aedaac385c6a4113a2483f628`. Its code, documentation and tests
  were retained. Explicit new intake preserves the superseded ideator's original
  and replacement run namespaces; revocation is not a scheduler-death claim.

## Verification

Local verification: **278 tests passed**, Python compile checks passed and
`git diff --check` passed. The full adapter fixture traverses real host validation
for open → claim → existing-evidence audit → complete → schedule preparation →
readback acknowledgement, and verifies the resulting graph assessment.

Negative cases cover science-role impersonation, exact self-review, broadened
scope, missing original evidence, manual pauses, stale generations, waiting
misclassified as no-op, duplicate scheduler runs, empty/orphan recovery and
expired installation observations. Route-query checks preserve carried facts,
sparse bridges, unknown costs and deduplicated explicit transport degree.

These tests validate software contracts, not the mathematical claims in the
graph. This is an assistant implementation review, not independent human peer
review. Live installation and scheduler delivery require their separate actual
receipts. Shared GitHub credentials and the scheduler's lack of cross-system CAS
remain explicit cooperative limitations.
