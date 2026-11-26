# Bounded visitor reviews

The November 26 pilot admitted a distinct one-shot reviewer for one of four
exact-method independence deadlocks. Myk subsequently authorized a swarm for the
remaining backlog and necessary operational repairs. The current bound is three
concurrent visitors in a separate review-only pool. No new scientific agenda,
model change, paid external compute, recurring visitor schedule, or autonomous
resident provisioning is authorized.

## Lifecycle and authority

1. Front desk records the exact review obligation and all resident exclusions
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
   the source authors, experiments, new mathematical derivations, other task,
   planning, ideation, schedule changes or new-agent creation is permitted.
5. Publish substantive v4 checkpoints and exact REPORT/RESULT/METHODS artifacts
   under the assigned run, then wait for accepted completion. A source-supported
   rejection or narrowing is a valid outcome. No automatic claim promotion.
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

Front desk commits a `lab-visitor-spawn-observation-v1` JSON file on trusted main
under `lab/factory/visitors/spawns/<unique>.json`, recording provider, tool,
recorded_by=FRONT_DESK, actual recorded_at, parent_task=/root,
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
registered visitor with an exact matching method-review grant consumes it. A
visitor-like label or ordinary worker cannot gain an extra slot. Normal workers
retain three admissions, at most two scientific tasks; maintenance retains one.
The separate pool is for these finite exact reviews, not extra research units.

If the visitor budget key is absent, historical shared/ordinary accounting stays
unchanged. CONTROL contexts and verified spawn facts are retained in the journal
for deterministic replay. Existing consumed grants must remain unchanged. Front
desk alone provisions visitors; workers and CURATOR cannot expand the registry.
A blocked visitor remains a blocker, never evidence of scientific exhaustion.
