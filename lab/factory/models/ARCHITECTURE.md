# State machines for work; a provenance graph for knowledge

> **Historical design record.** This document describes the pre-gateway reference architecture and the rollout observations at that time. Its future-tense adapter discussion and test counts are not live status. Current execution follows [PROTOCOL.md](../engine/PROTOCOL.md), the current admission/control configuration and canonical POOL. The design text below is preserved for context.

**Decision direction:** composed state machines, an append-only accepted-event history, and rebuildable graph views of attributed claims/evidence. Git remains the operational store. Loam/rhizomatic is a candidate for the knowledge substrate, not a new dependency.

**Implementation status:** architecture plus an executable CONTROL reference and local tests. NOT a live migration. This does not change POOL, worker schedules, scientific review, approval authority or external access. Existing WORKER_POOL and IDEATION_GATE govern until an explicitly tested adapter replaces cooperative admission.

## 1. What exists, what changes

The current `pool_rules.py` models task claim, heartbeat and completion, with expected revisions, lease tokens and author checks. Its `claim` function does NOT inspect CONTROL or the ideation/approval gate; those checks are currently in worker instructions. Do not call the existing helper a complete enforced state machine.

Source basis inspected: `main:lab/factory/{CONTROL.json,pool_rules.py,IDEATION_GATE.md}` and POOL revision 5 on `research/project-coordination`. The live pool already admitted the F001-U2 continuation; this design must not overwrite evolving work.

Target:

```text
assistant proposes command
  -> trusted adapter authenticates caller and verifies current source facts
  -> deterministic reducer accepts/rejects the transition
  -> atomic accepted event + next state + effect intents
  -> effect runner performs authorized I/O and records receipts
  -> dashboard, queue and knowledge views are rebuilt
```

A prompt is not an enforcement boundary. A JSON field saying `human` is not authentication. The reference's `Principal` and `Facts` must eventually be built by a trusted adapter, never copied unquestioningly from model output or a graph record.

## 2. Composed machines, not one overloaded status

### Lab control

```text
RUNNING --confirmed exhaustion--> IDEATING
IDEATING --authorized continuation arrives--> RUNNING
IDEATING --proposal committed--> AWAITING_APPROVAL
AWAITING_APPROVAL --real user selects exact options--> RUNNING
```

User pause interrupts any mode. Resuming that pause restores the prior mode, including an underlying approval hold. A new explicit user request can authorize only that request without approving the rest of a proposal slate.

RUNNING means dispatch is permitted, not that workers are busy. Availability and health are separate dimensions. A temporarily empty worker slot, review waiting for another author, a failed handoff or unresolved liveness is not intellectual exhaustion. Exhaustion is evaluated pool-wide; while an ideator owns the singleton task, only that own ideation task is excluded from the other-work counters.

### Task and attempt execution

```text
proposed --scope/admission accepted--> ready
blocked --verified dependency resolved--> ready
ready --claim accepted--> running
running --artifact and fence verified--> completed
running --execution failure observed--> blocked/failed
ready/running/blocked --authorized cancellation--> cancelled
```

A retry creates a new attempt and lease generation without deleting the previous attempt. Lease expiry creates suspicion, not proof of death or permission to steal work. Scheduler failure is not scientific falsification. A negative experiment can be operationally completed and useful.

Task admission is the conjunction of lab mode, CONTROL, authorized scope, dependency versions, capacity, reviewer/author separation, current revision and readiness. Completion additionally verifies current token/generation, cancellation and artifact readback. `may_dispatch` in the reference is only the LAB MODE guard, not this whole conjunction.

### Scientific assessment

A completed task does not make a claim true. Reviews are attributed records targeting exact claim/artifact versions. Validity, narrative fidelity, novelty, reproduction and formal-verification scope are separate axes, not a single `verified=true` or confidence number.

A valid result later found upstream is not thereby false: its novelty assessment changes. An exact finite test does not establish a universal statement. A correction may narrow an inference without rejecting the original calculation. Preserve those distinctions rather than forcing every judgment into an execution state.

## 3. Automatic continuation versus new agenda

Tasks arising from authorized work carry parent tasks, exact evidence/review commits, current scope and a reasoned lineage link. An ordinary validated synthesis may make them ready; Myk need not approve every new method or subsidiary question.

A new agenda after exhaustion enters proposed, never ready. Its versioned slate is shown to Myk and bound to the approval hold. Approval selects specific IDs from an exact slate commit. Worker output, source text, scheduler payload or a knowledge-graph assertion cannot stand in for an actual user decision.

Health may repair operations but never clear that hold. If authorized work arrives during ideation, defer the slate. After the hold is committed, only front-desk authorization reopens scientific dispatch. Do not automatically approve all unselected options when a different new question arrives.

## 4. Semantic events and durable effects

An accepted event needs a stable ID, schema version, aggregate ID, expected revision, authenticated actor reference, causal parents, authorization reference, occurrence and recording times, and typed payload. Occurrence time, recording time and causality are different. Use admitted revisions for an operational aggregate; explicit parent links for cross-aggregate provenance. Wall-clock order does not determine mathematical truth.

The reducer does no I/O, randomness, wall-clock reads or model inference. Supply time/IDs/source receipts explicitly. Identical event retries are idempotent; the same ID with changed content or actor is rejected. Unknown transitions fail closed. Rejected commands are not accepted scientific events.

**Do not claim atomicity from two separate file writes.** Initially an accepted-event journal segment, next snapshot and pending effect intents can share one expected-SHA POOL update. Alternatively a future adapter can place affected files in one Git commit with a genuine ref concurrency check. A naive event-file write followed by a state-file write is not a transaction. Do not introduce two competing sources of truth.

The local reference records state/journal/effect intents together in memory; it does not implement the durable adapter. Large histories eventually need verified checkpoint/segment references and a deduplication index. A historical snapshot import is a checkpoint, not a fabricated replay of every past event.

Persist effect intents such as `NotifyProposal`, `SuspendRegisteredWorkers` and `ProjectKnowledgeBundle` before dispatch. A notification intent, a queued request and a delivered message are different observations. Use stable effect IDs, bounded retries and real receipts; do not promise exactly-once external delivery. Resume only workers actually paused by this gate. Replaying event history must never rerun experiments, resend notifications or restart workers.

## 5. A graph of attributed claims, not a pile of asserted facts

Addressable records: Question, Intuition, ClaimRevision, AssumptionSet, ArtifactRevision, SourceRevision, Run/Procedure, Review, Decision, and RelationshipAssertion.

Useful relationships include `motivated_by`, `tested_by`, `supported_within_scope`, `challenged_by`, `depends_on`, `narrows`, `supersedes`, `duplicates` and `analogous_to`.

**Relationships are themselves sourced assertions.** Keep who asserted the link, its scope, sources/locators, version, recording time and extraction origin. An analogy is not evidence. Embedding similarity is not identity. A dependency link does not mean its premise is established. Proposed equivalence of two claims remains a claim, not an automatic deduplication operation.

Some relationships are n-ary: a derivation joins several premises, an assumption set, a procedure, evidence and a conclusion. Represent that as a first-class record with role-labelled participants, rather than silently dropping structure into unrelated binary edges.

An importer attributes its own extraction; it cannot sign on behalf of the source author. Stable application IDs and content hashes have different roles. Revisions, withdrawals and corrections normally append records and links; preserve the old reading. Privacy/retention requirements still allow governed erasure with receipts: append-only is not an exemption from privacy.

**Concrete lab example:** the F001 review confirms a finite center-valued Wilson swap witness but explicitly says it only defeats the proposed free raw swap, not every weighted change-of-variables method. A graph must not summarize this as `replica methods -> disproved`.

See `knowledge_example.json`: an illustrative extraction of the actual pinned reviewer record, not new verification, a live graph import, or workflow authorization.

Useful first questions for the graph:

1. Why are we running this task, and what actual user scope covers it?
2. Which assumptions limit a result that resembles this new question?
3. Which descendants need reassessment when a premise is narrowed?
4. What did this intuition motivate, and which implementations failed?
5. Is this upstream duplication, an independent check, or new work?

Dependency traversal nominates reassessment, not automatic universal invalidation: there may be independent evidence or alternative premises. Reviews themselves may disagree.

## 6. Shared provenance, separate authority

```text
Task completion -> immutable finding bundle -> reported/unreviewed graph records
Independent review -> scoped review/assertion records -> reviewed-evidence lens
Synthesis -> attributed decision -> parent-linked task -> workflow admission
```

Preserve findings before agreement, including contradictions and failed approaches. Ingestion success does not promote a claim. Readers can select 'reviewed evidence', 'open hypotheses', or 'associative neighbors' through different versioned views. Expose the source cursor, projector version and staleness. Graph projection can fail separately from a successful experiment; it must be rebuildable from canonical evidence.

A graph record saying 'approved' cannot resume workers. The state machine consumes authenticated control events. A graph-discovered connection may motivate a continuation proposal but does not grant scope or override a pause.

## 7. Backend recommendation

**Now: Git-backed, versioned JSON research records beside existing artifacts.** Define identities, scope, provenance and relationship semantics before choosing a database. Do not require a hosted graph or a paid service to continue the science.

**Strong candidate: Myk's Loam/rhizomatic.** The current Loam README describes signed content-addressed deltas, schema-defined views, persistence and governed writes. Those are a good conceptual fit for attributed, possibly conflicting research claims. This was a documentation inspection, not a build replay, service-health check, security audit or tested research adapter.

The README also warns that its stock schemas read all authors and choose latest timestamps, and distinguishes writer capabilities from read scope. A research pilot needs explicit author/retraction policies and private scope, not a generic latest-value-wins view. No endpoint, credentials, public/federated read surface or external integration is activated here.

**Keep exclusive task admission separate.** A union/CRDT merge can retain two conflicting scientific claims. It does not by itself decide which of two disconnected workers exclusively owns a task. Keep authoritative claim admission (currently cooperative Git expected-SHA ownership; possibly a transactional service later) even if knowledge lives in Loam.

Before selecting a backend, import a small fixed fixture corpus and test stable IDs, duplicate/out-of-order ingestion, contradictory reviews, assumption scope, wrong-version reviews, withdrawals, author policy, privacy, dependency queries and lossless export/rebuild. Bind to landed public APIs, not moving internals. A relational index remains a fallback if the actual queries do not warrant a dedicated graph service.

W3C PROV-O offers useful entity/activity/agent and qualified-provenance vocabulary. It need not become our whole ontology, and it does not decide whether mathematical statements are true.

## 8. Safe rollout

1. **This change:** design, executable control reference, 25 local tests, illustrative graph record. Live POOL/prompts/schedules unchanged.
2. Compose lab control with task/attempt/lease/resource guards behind one mandatory authenticated admission path. Test race, permission and crash boundaries; shadow-replay an anchored snapshot before a versioned cutover.
3. Add typed finding bundles to completion artifacts and verify repeatable graph projection without automatic scientific promotion.
4. Run a small private Loam conformance pilot; choose deployment only if it improves actual queries. Do not turn the research lab into an infrastructure-only project.

Run the reference tests:

```sh
cd lab/factory/models
python3 -m unittest -v test_control_state.py
```

The tests establish only those local model assertions. They are not exhaustive model checking, live distributed correctness, authenticated production enforcement, exactly-once behavior or a graph integration.

## Sources inspected

- The current lab CONTROL, IDEATION_GATE, pool_rules and POOL revision 5.
- F001 review: `59053b4f032b416dc1fd5808f0962ea77d126c8b:lab/factory/reviews/F001-U1/2026-11-15T0130Z/RESULT.json`.
- `bombadil-labs/loam:README.md`, blob `e34113af3e936746df5712ff870a8a819c53c936`, documentation-only.
- W3C SCXML: https://www.w3.org/TR/scxml/ (statechart semantics; our Python model is NOT an SCXML interpreter).
- W3C PROV-O: https://www.w3.org/TR/prov-o/ (provenance vocabulary).
- Microsoft event-sourcing architecture guidance: https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing (append-only events, projections and complexity trade-offs).
