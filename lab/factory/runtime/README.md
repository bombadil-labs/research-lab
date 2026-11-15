# Guarded lab runtime and attributed knowledge pilot

**Status: published on an isolated review branch, not installed as the live lab runtime.** This package is additive under `lab/factory/runtime/`. It does not modify the existing `lab/factory/engine/`, live queue, admission workflow, controls, schedules or credentials.

## Publication correction

The preceding chat incorrectly said that the default GitHub connector exposed only reads. On rechecking, it exposed file, blob, tree, commit and branch writes, and the repository reported `push: true`. This publication uses those existing connector capabilities. No additional credentials or user repository changes were needed.

The current base `c6cb8ec093091490a0e7413d0ca3d697b1836ed1` already includes a separate GitHub Actions admission implementation and explicitly staged host extensions. This branch does not bypass, replace or complete that live migration. Integration requires reconciliation with that current implementation before any cutover.

## Reproduce

Requires Python 3.11+ and Git for the local immutable-artifact tests. Runtime modules have no third-party dependencies. Two optional structural-schema tests require `jsonschema`; the publication rerun had it installed and passed all 87 tests with no skips.

```sh
cd lab/factory/runtime
PYTHONPATH=.:tests python3 -m unittest discover -s tests -v
python3 -m lab_runtime validate-bundle fixtures/f001.findings.json
python3 -m lab_runtime pilot --output /tmp/ym-knowledge-pilot
```

The pilot imports 12 records extracted from pinned F001 source/review records. It repeats ingestion, exports the portable bundles and rebuilds a second index. The checked result is identical export/cursor, not new verification of the mathematical claims.

```sh
python3 -m pip install .
python3 -m lab_runtime pilot --output /tmp/ym-installed-pilot
```

## Guarded command boundary

The `Admission` service authenticates a configured bearer credential and supplies effective time, principal, exact-commit artifact receipts, operator decision records and scheduler terminal receipts. Clients supply only `id`, `type`, `expected_revision` and `data`; a caller-provided actor or role is not authority.

The reducer composes lab mode, enabled/approval/pause state, authorized question, dependencies, capacity, resources, reviewer independence, revision, lease ownership and generation. Existing-work continuations remain automatic after their required independent review. New agendas bind approval to an exact proposal artifact and selected options. A generic pause/resume cannot erase an underlying approval hold.

Accepted events, next snapshot, retry identity and effect intents are stored as one CAS aggregate. SQLite is the exercised durable adapter; the optional Git Contents adapter was tested with a simulated transport, not live racing writes. Identical command retries are idempotent; changed payload or actor under an accepted ID is rejected. Replay checks the journal and rebuilds state without performing effects.

Operational completion and scientific assessment are different. Negative research can complete successfully. Expired leases are not proof of worker death. A host-owned terminal receipt and matching failed run are required for recovery; cancelled or fenced workers cannot complete canonically.

## Typed findings and graph

Scientific completion requires an immutable result JSON and a separately committed finding bundle that references it. Commit the result first, then the bundle; this avoids a self-referential commit hash. A bundle requires attribution, exact source references, scope, limitations, evidence class and versioned review targets.

The SQLite knowledge index is rebuildable from portable bundles. It preserves contradictory reviews, role-labelled n-ary relationships, assumptions and qualifications. Wrong-version reviews remain recorded but are excluded from the applicable-review view. Withdrawals mask only the same producer's own assertions. Dependency queries nominate reassessment, not automatic invalidation. Analogies are not dependencies, and knowledge records cannot grant operational authority.

```python
from lab_runtime.knowledge import KnowledgeGraph

graph = KnowledgeGraph('/tmp/ym-knowledge-pilot/knowledge.sqlite',
                       {'front-desk-extractor'})
print(graph.explain('claim:F001-U1:finite-witness:v1'))
print(graph.affected_by('assumption:F001-U1:scope'))
```

The source fixture retains the reviewer's distinction: the particular free raw-coordinate swap fails, not all weighted replica methods. Importing this record does not rerun the physics calculation or certify originality.

## Local integration harness

`python3 -m lab_runtime serve --config /private/lab/server.json --port 4322` starts an authenticated loopback-only harness. The operator's configuration supplies `runtime_db`, an optional `initial_document`, protected `auth_file`, `decisions_file`, optional `terminal_receipts_file`, allowed `artifact_checkouts`, and optional `knowledge_db`/`knowledge_producers`.

Auth entries use distinct high-entropy bearer credentials stored as SHA-256 digests with actor IDs and roles. These are host files, never repository files or model-visible finding data. The test credentials in `tests/helpers.py` are explicitly synthetic test fixtures, not deployment secrets. The HTTP harness refuses public binding. Non-loopback hosting requires a separate hardened private transport and credential/access review.

An authenticated front-desk role alone is not proof of a real human decision: a protected operator decision record is also required. Faithfully recording user messages and supplying genuine terminal scheduler receipts remain deployment responsibilities. Workers must be unable to bypass the admission service for it to be mandatory enforcement.

## Effects and migration limits

Only local knowledge projection has an implemented outbox effect runner. Notification and scheduler actions are durable intents, not live integrations or delivery receipts. A future external runner must recheck current authority immediately before executing and record actual outcomes. Graph ingestion is idempotent across an ingestion-before-ack crash.

The importer accepts only an explicitly frozen, quiescent v2 queue and refuses running leases or an active ideation/approval gate. It creates a historical checkpoint, not fabricated prior events. No live POOL snapshot was imported in this publication.

Before deployment: reconcile this package with the current main-branch admission code; independently review it; drain/reconcile live work; verify a complete anchored snapshot; select one operational authority; provision protected worker/operator identities; remove direct bypass writes; and exercise a canary research-review-synthesis plus pause/approval cycle. Do not run independent writable Git and SQLite authorities in parallel.

The journal has a bounded Git document size and fails for a checkpoint rather than dropping history. Hash chaining detects accidental drift; it is not authorization against an actor that can rewrite the entire authoritative store. These local tests are not exhaustive model checking, production security certification, live Git concurrency proof or an exactly-once guarantee.

## Files and receipts

`lab_runtime/` contains the tested source; `tests/` the 87-test suite; `fixtures/` the source-pinned graph corpus and provenance; `finding_bundle.schema.json` the structural schema. The schema is whitespace-minified for publication without semantic changes. The original Python modules, tests and fixture bytes are preserved.

`receipts/PUBLICATION.json` records the correction and fresh test/pilot run. The previously supplied downloadable archive retains the original extended documentation, build logs and failed-then-fixed regression receipt; it is not replaced retroactively. This branch publishes the complete runnable source/test/fixture set plus fresh publication receipts, rather than claiming the earlier statement about missing write tools was correct.

No Loam service, external repository, user automation or scientific claim was modified. No PR or merge is opened by this publication.
