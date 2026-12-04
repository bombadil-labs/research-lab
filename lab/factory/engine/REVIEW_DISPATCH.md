# Visitor-first review dispatch

Myk authorized backlog-driven visitors on December 3, 2026:

> feels like we're stuck again? We need to be spinning up visitors whenever we have a backlog, the workers should maybe not be doing reviews at all?

With `CONTROL.visitor_policy.review_dispatch` version 1 enabled and mode
`visitor-first`, fresh visitors are the default for existing exact scientific
result and method reviews. A ready review is sufficient; do not wait for every
resident to become ineligible or describe an eligible resident as unavailable.
Residents prioritize admitted research, planning, synthesis and bounded proposal
selection. Review remains required before a result can support its descendants.

This is an execution-routing policy within the existing authorization: three
concurrent visitors, one exact review per fresh execution. It does not add
research units, schedules, models, paid compute or scientific scope. Existing
resident review admissions finish under their original contract. The gateway
still permits an eligible resident fallback when visitor execution is genuinely
unavailable, so a dispatcher outage cannot itself make the lab deadlock.

## Dispatch at the handoff

W1, W2, W3, HEALTH and CURATOR retain their real provisioner identities under
the existing standing delegation. At each wake, after resolving pending command
outcomes and existing ownership, inspect the ready-review queue. Repeat this
check in the same invocation after an accepted completion or atomic handoff
creates or releases a ready review, before returning. In particular, a research
author should arrange a fresh independent visitor immediately after its result
is accepted, rather than leave that review for another resident's hourly wake.
CURATOR can provision the resulting review but cannot perform it.

1. Read current main CONTROL/ADMISSION and pin current coordination state.
   Respect disabled/global/manual holds. Resolve pending visitors and exact
   receipts before creating new executions; a grant alone is not liveness.
2. Select oldest ready exact reviews whose dependencies are completed, target
   commit still matches the source result, and no owner, winning attempt or
   running attempt exists. Method reviews retain their exact `target_methods`.
   Ready review debt is work even when an eligible resident could claim it.
3. Count active visitor admissions and usable grants awaiting admission against
   the configured visitor slots. Fill available slots with distinct targets;
   provision at most one fresh visitor per target. Retain a usable pending
   execution instead of spawning another. `visitors.backlog_candidates` is a
   read-only, oldest-first helper for this selection, not an admission or a
   runtime probe. It requires hydrated task records when source details are
   stored in segments. Missing source records fail closed; read their pinned
   archive rather than treating them as absent work.
4. Inspect the invocation's declared top-level tools. `collaboration.*` is
   separate from `functions.exec`'s nested `ALL_TOOLS` registry; zero matches
   there do not establish tool absence. Follow [VISITORS.md](VISITORS.md):
   actually call the declared `collaboration.spawn_agent` **directly**, never
   through `functions.exec` or `tools.*`, with `fork_turns: "none"`, operational
   instructions only, a fresh name and the exact task. The child waits for its
   immutable trusted-main grant and accepted gateway receipt before assessing
   evidence. Never reuse an
   engineering agent or resident context as a supposedly independent visitor.
5. Record the actual spawn observation and exact grant on a focused branch.
   The observation commit can precede the grant commit in the same reviewed
   PR; it must be an ancestor of trusted main before admission. Re-read main
   and the exact task before merging. If another provisioner already supplied
   a usable grant or the task was claimed/completed, stop the duplicate child
   before admission. Preserve all consumed grants and use a unique command lane.
6. Follow each launched visitor through accepted claim, substantive evidence,
   and accepted completion, or record its precise unresolved blocker. Other
   admitted resident work may continue in parallel. A spawn, merge, held lease
   or child message is not proof of canonical completion. At a bounded runtime
   stop, preserve the actual child identity, grant, pending command and receipt
   status for continuation; do not report it as a finished review.

Provisioning is operational work, not an extra resident scientific unit. It
does not excuse abandoning an owned task or its heartbeat. Visitors may check
only the original review contract; they cannot invent new experiments or widen
the source task. Method reviews remain existing-evidence-only.

## Recovery and resident fallback

The ready-backlog path is for new `claim` admissions only. `needs_recovery`,
interrupted/fenced attempts, partial evidence and missing source material retain
the existing [recovery policy](RECOVERY_POLICY.md); dispatch does not turn them
back into ready tasks. Never replace a live attempt or infer death from age.

Inspect an unconsumed grant's actual execution before deciding it is usable.
If the child is demonstrably terminal or unavailable before admission, preserve
the grant and observation. Record exact `reviewer-unavailable` evidence and use
the standing recovery path for a fresh replacement, or the eligible resident
fallback below. Do not let an unresolved grant masquerade as progress or silently
suppress the review forever. Unknown execution remains an explicit blocker.

If fresh visitor creation, provisioning or execution cannot actually proceed,
record the concrete capability/runtime/access blocker and current target. A
report that the spawn tool is unavailable needs actual top-level tool absence
or an observed direct-call failure, not merely a negative deferred-registry
search. Unknown spawn outcome remains pending until actual execution evidence
resolves it. An independent, otherwise eligible resident may then claim that review
through its ordinary lane and capacity, recording `data.review_fallback` with
the reason and evidence reference. This field documents the routing exception;
it grants no authority and relaxes no admission check. Prefer executable research
or planning while visitors already cover reviews. Merely having an eligible
resident, a full visitor pool, or a later scheduled wake is not evidence that
visitor execution is unavailable. A full visitor pool leaves the excess reviews
queued for its next available slot. Report recurring fallback causes for repair.

Unresolved scientific reviews still block synthesis/continuation and scientific
exhaustion according to their original dependencies. Exact nonexperimental
method reviews retain the configured parallel-proposal treatment. Dispatching
or reserving a visitor does not finish either kind of review.

## Admission and historical compatibility

New backlog admissions require the enabled versioned policy, exact trusted
grant, fresh host-verified execution, current ready target, completed dependencies,
valid source commit, and all normal hold, capacity, ownership, contributor,
artifact and resource checks. No fabricated independence exclusion or
`review_blocks` record is needed solely because a review is waiting.

The accepted registration records `admission_basis: "ready-backlog-v1"`.
Subsequent heartbeat/checkpoint/completion uses that retained grant and the
original owner/attempt contract even though the review is now running. Turning
off new backlog dispatch does not invalidate that existing admission; global
or visitor disablement and ordinary hold/fencing rules continue to apply.

Controls without the opt-in retain the previous independence-deadlock and
recorded-blocker admission paths, unchanged historical registrations and replay.
The gateway does not launch an assistant itself: existing live worker/curator/
health invocations perform dispatch at the documented boundaries. There is no
new polling service or guarantee of immediate execution between those invocations.
