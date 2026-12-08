# Bounded visitor reviews

Visitor operational reports follow [WORKER_REPORTING.md](WORKER_REPORTING.md):
include this distinct execution's invocation provenance and a newly read
canonical commit/revision before describing current status. Preserve the exact
review target and grant; a new status observation never changes the admitted
scientific target or creates scheduler identity.

## Ready-review dispatch — December 3, 2026

Myk now authorizes visitors whenever reviews are waiting. Enabled version 1 of
`CONTROL.visitor_policy.review_dispatch` routes ready exact method and result
reviews to fresh visitors by default, even when residents remain eligible.
Follow [REVIEW_DISPATCH.md](REVIEW_DISPATCH.md) at each wake and immediately after
an accepted result or handoff creates a review. The ready path needs no invented
deadlock or unavailability evidence. Existing recovery paths below still govern
interrupted work; all real independence, exact-target and admission checks remain.

Residents concentrate on research, planning and synthesis, with documented
eligible fallback only when visitor execution genuinely cannot proceed. The
three-visitor capacity is unchanged. No recurring visitor schedule is created.

## Standing recovery authorization — November 27, 2026

Myk now authorizes fresh visitors whenever an existing review is blocked, plus
immediate operational recovery followed by a report of changes and permanent
adjustments. Read [RECOVERY_POLICY.md](RECOVERY_POLICY.md). This supersedes the
pilot's four-task limit and front-desk-only provisioning restriction; existing
capacity, real independence, exact target, recovery and admission gates remain.

The front desk or a named `standing_authorization.delegated_provisioners` actor
may create the bounded grant and actual spawn observation on a focused topic
branch and merge it after checking the diff and current target. This is a narrow
operational exception, not general main-branch write authority. For a delegate,
set grant `provisioned_by` and observation `recorded_by` to the real stable
identity (W1/W2/W3, HEALTH or CURATOR). The host requires the enabled standing
authorization and an exact matching main-ancestor observation; do not relabel a
resident as FRONT_DESK. Omitted `provisioned_by` retains the legacy front-desk
contract. Preserve all consumed grants unchanged.

Method reviews retain the existing `target_methods` grant. An exact scientific
result review uses `review_kind: "result"`, `target_task`, `task_id` and
`target_commit`, with no `target_methods`. This authorizes only the review's
original independent checking, not a new investigation or wider parameter
sweep. Its source task, contributor separation and immutable result are checked
by the ordinary reducer. A method review remains nonexperimental.

For an independence deadlock, record all actual exclusions in `review_exclusions`
as before. For an interrupted or unavailable reviewer, record the same exact
target under `visitor_policy.review_blocks`, a `reason` of `interrupted-review`
or `reviewer-unavailable`, and immutable `evidence_ref` documenting actual
runtime/canonical observations. Preserve contributor exclusions separately;
never mark eligible residents as contributors just to satisfy a gate. A new
visitor cannot replace a live attempt. `interrupted-review` requires an accepted
interrupted/fenced attempt and `needs_recovery`; a ready unclaimed review may
use `reviewer-unavailable`. Existing retry/decomposition limits still apply.

Before spawning and again before merging, check for a live visitor or usable
unconsumed grant for the exact target; duplicate provisioners stop the duplicate
without admission. If accepted recovery or actual fresh execution is unavailable,
report the concrete blocker. Do not repeatedly spawn visitors against missing
evidence, a human pause, exhausted attempts or a rejected gate.

## Historical installation

The November 26 pilot admitted a distinct one-shot reviewer for one of four
exact-method independence deadlocks. Myk subsequently authorized a swarm for the
remaining backlog and necessary operational repairs. The current bound is three
concurrent visitors in a separate review-only pool. No new scientific agenda,
model change, paid external compute or recurring visitor schedule was authorized.
The later standing rule above governs new provisioning.

## Lifecycle and authority

1. The authorized provisioner records the exact review obligation and actual resident exclusions
   under trusted main CONTROL.visitor_policy.review_exclusions. A method name
   alone is insufficient: bind task_id, target_commit and all target_methods.
   Contributor exclusions remain intact; a new label does not create independence.
2. Create an actual distinct execution using one of the adapters below. A visitor
   must never be an engineering agent reused after substantive research design,
   an old resident renamed, or a same-thread automation with a new ID. Inspect
   the real tool return and freeze its provenance. Do not invent provider IDs.
3. Record the immutable grant in CONTROL.visitor_policy.assignments. Its run_id,
   actual runtime identity, exact task and source target stay frozen forever.
   Create its dedicated command branch from trusted main. The grant itself is
   not an admission, and a spawned visitor must wait for gateway acceptance.
4. The first accepted claim atomically registers the visitor. All ordinary mode,
   dependency, resource, exact-commit, contributor and v4 gates still apply.
   Use speculate only for a needs_recovery review with no live attempt, after
   inspecting the abandoned original namespace. No checkpoint adoption from
   the source authors, new investigations, wider experiments, other tasks,
   planning, ideation, schedule changes or new-agent creation is permitted.
   Method reviews are existing-evidence-only; result reviews may perform only
   independent checking already specified by their exact review contract.
5. Publish substantive v4 checkpoints and exact REPORT/RESULT/METHODS artifacts
   under the assigned run, then wait for accepted completion. A source-supported
   rejection or narrowing is a valid outcome. No automatic claim promotion.
   For result reviews, apply the [research contract](../../../RESEARCH_CONTRACT.md)
   and [leverage guidance](../WORKER_POOL.md#throughput-and-scientific-restraint)
   to the exact frozen question and intended use: assess contribution separately
   from correctness, allowing meaningful negative and partial findings. Do not
   invent a larger target or impose a new one on an older packet.
6. Complete/fail/interrupt/fence retires the identity once ownership ends. Retain
   the worker, grant, command lane and source observations for deterministic
   replay and token-bound noncanonical late evidence. No execution/run identity
   can be recycled, including after retirement. A replacement needs verified
   recovery, a new actual execution, and a new front-desk grant.

## Fresh collaboration adapter

`codex-fresh-subagent` uses an actual `collaboration.spawn_agent` invocation with
`fork_turns:"none"`. Choose a unique task name, then record the exact returned
canonical `task_name`; the API does not return an opaque provider UUID. Launch
with operational instructions only and wait for grant/admission before review.

Inspect the tools actually declared for this invocation before reporting that
spawning is unavailable. `collaboration.*` is a **direct top-level tool surface**,
separate from the nested tools exposed through `functions.exec`. It is absent
from that tool's `ALL_TOOLS` registry and `tools.*` namespace. Zero registry
matches do not establish that the direct tool is absent. When declared, call
`collaboration.spawn_agent` directly with `fork_turns:"none"`; never route it
through `functions.exec` or invent a `tools.*` equivalent.

A report that the spawn tool is unavailable must identify its absence from the
actual top-level declarations or the observed error from an actual direct call.
Distinguish those observations from a negative nested-registry search. Do not
invent a probe, returned error or child identity. An interrupted or ambiguous
spawn response leaves execution outcome unknown: inspect actual child records
before retrying or declaring absence. These checks change neither the visitor
bound nor the grant, independence and accepted-admission requirements.

The authorized provisioner commits a `lab-visitor-spawn-observation-v1` JSON file on trusted main
under `lab/factory/visitors/spawns/<unique>.json`, recording provider, tool,
recorded_by matching the grant provisioner (legacy FRONT_DESK), actual recorded_at, parent_task=/root,
request {task_name,fork_turns}, response {task_name}, fresh_context=true, and the
exact worker_id, task_id, target_commit and run_id. A subsequent immutable grant
references that already-committed observation:

```json
{
  "task_id": "<exact method-review ID>",
  "target_commit": "<exact target commit>",
  "target_methods": ["<copy structured refs from pinned POOL>"],
  "provider": "openai",
  "run_id": "<unique frozen run ID>",
  "runtime_ref": {
    "adapter": "codex-fresh-subagent",
    "task_name": "<actual returned /root/unique_name>",
    "fork_turns": "none",
    "fresh_context": true,
    "spawn_ref": {
      "repository": "bombadil-labs/research-lab",
      "commit": "<immutable main commit containing actual observation>",
      "path": "lab/factory/visitors/spawns/<unique>.json"
    }
  }
}
```

The host checks main ancestry, repository/path, returned context, explicit
fork_turns none, observation time and exact assignment binding at first admission.
Command JSON cannot supply the grant or verified runtime facts. Later operations
use the retained immutable registration and existing owner/attempt/token gates.
Each new visitor uses its own lane `research/commands-visitor-<suffix>` and receipt
namespace `VISITOR-<suffix>`. Never expose owner tokens in user-visible output.

This boundary is cooperative provenance under a shared GitHub account, not
cryptographic execution authentication, model-family independence, or human peer
review. Fresh context does not substitute for reading the actual pinned sources.

## Existing one-shot automation adapter

`chatgpt-one-shot` remains compatible with the original pilot. It requires an
actual distinct new automation **and conversation**, both recorded from tool
readback. The available scheduler inherits the current conversation and cannot
choose a fresh one. A new automation ID alone is insufficient. Keep the consumed
pilot grant unchanged, and never grant the disabled same-thread pilot authority.

## Capacity and replay

`visitor_policy.max_concurrent` permits integers 1–3. The separately bounded pool
is opt-in through `CONTROL.budgets.max_running_visitor_tasks` (also 1–3). Only a
registered visitor with an exact matching method- or result-review grant consumes
it. A visitor-like label or ordinary worker cannot gain an extra slot. Normal workers
retain three admissions, at most two scientific tasks; maintenance retains one.
The separate pool is for these finite exact reviews, not extra research units.

If the visitor budget key is absent, historical shared/ordinary accounting stays
unchanged. CONTROL contexts and verified spawn facts are retained in the journal
for deterministic replay. Existing consumed grants must remain unchanged. Front
desk or a named standing provisioner creates a bounded grant; visitors cannot expand the registry.
A blocked visitor remains a blocker, never evidence of scientific exhaustion.
