# Situated routes through method memory

This November 25, 2026 user-authorized refinement extends
[METHOD_MEMORY.md](METHOD_MEMORY.md). It makes carried information and changes
in inquiry explicit. It does not change the original task, admission process,
checkpoint cadence, independent scientific review, stop gates, models or budget.

## The operating loop

After ordinary admission and reading the exact original packet:

1. Retrieve relevant methods by concepts, named algorithms and directional
   mappings. Inspect the existing constraint, transition and encounter records
   under the catalog's `cartography` field and their immutable evidence when
   they bear on the task. A familiar name is a retrieval handle, not a proof.
2. State what is available at the current point: the representation, exact
   input, assumptions, preserved witnesses, normalization, domain restrictions
   and unresolved conditions. Equal representation labels do not imply equal
   available information.
3. Where explicit transport contracts exist, check a proposed route before
   executing it. Missing facts stay unknown; discarded information does not
   silently reappear. Search only the bounded existing catalog. A search result
   is a candidate for the already admitted work, not permission for new work.
4. Execute and validate the actual operation, preserving immutable receipts.
   Record any useful change in what became salient, what receded, what remained
   available and which next operations became possible. These are attributed
   worker reports, not measurements of neural or latent states.
5. If a transfer breaks down, retain the constraint it exposed, with its exact
   counterexample or an explicitly tentative explanation. When comparing lines
   of inquiry, retain a mismatch, partial overlap, tension or `none` when that
   is what the evidence supports. Do not force a unifying claim.
6. A useful route may be packaged as a new scoped method candidate with its
   complete component expansion. Use the existing method-review process. A
   composed method is not independently supported merely because its parts are.
7. Complete the original scientific obligation through the gateway. Unvisited
   possibilities remain unvisited records. Synthesis may enqueue only ordinary
   authorized descendants, with exact parent commits and the existing stop gate.

This is inspired by the distinction between situated exploration and reusable
operations in Myk's Shadow Walker, read at
`bombadil-labs/shadow-walker@d1656bd781fb2f30ecab101aaee4e2f92e103abc`,
`skills/shadow-walker/SKILL.md` and `docs/cartography-synthesis.md`.
It is a lab adaptation, not a connection to or mutation of that application.
The lab retains its own autonomous admission and independent-review workflow.

## Versioned rollout

The trusted policy is now version 2. Only **new claims and new speculative
attempts** receive `method_policy_version: 2`. Their existing `METHODS.json`
sidecar includes a `cartography` disposition. A valid empty disposition is:

```json
{
  "schema": "research-cartography-v1",
  "disposition": "no-change",
  "rationale": "No useful inquiry change or new reusable operation was established in this bounded unit.",
  "transitions": [],
  "constraints": [],
  "frontier": [],
  "encounters": []
}
```

Place that object in the bundle's `cartography` field and adapt the rationale
honestly. An empty extraction and no-change disposition are both valid.
Recording a new method, transition, connection or frontier is never mandatory.

Existing v1 attempts retain the v1 contract. An orphan's original attempt
version controls recovery, even if a newer replacement was admitted under v2.
The synthesis already running at the deployment cutoff is not upgraded in
place. No historical traversal reports are fabricated to fill the new fields.
The previous full run synthesis and its exact coverage manifest remain intact.

## Transport contracts

A method may have up to eight `transports`. Each contract has:

| Field | Meaning |
|---|---|
| `schema`, `id` | `research-transport-contract-v1` and a unique local contract ID |
| `from`, `to` | Registered representation concept IDs |
| `relation` | `exact-representation`, `one-way-reduction`, `lossy-summary`, or `analogy` |
| `requires` | Additional literal fact requirements, combined with method preconditions |
| `preserves` | Fact keys explicitly carried to the next state |
| `produces` | Literal facts the declared operation establishes |
| `forgets` | Named information intentionally discarded |
| `meaning` | Scope and interpretation, especially any retained sidecar |

A state has exactly `representation` and `facts`. Facts are a bounded map of
named Boolean, integer or string literals. Missing means unknown. `true`, `1`
and `"true"` are distinct. No implicit theorem proving, coercion or inverse is
available. Only explicitly preserved or produced facts survive a step;
unlisted facts become unknown too. This conservative convention makes forgetting
visible, including a missing boundary term or normalization assumption.

These are declarations to inspect against the actual source and execution.
The checker does not decide the mathematical truth of a guard or output, and
the state dictionary is not a full model of cognition or of a mathematical
object. Representation names are not sufficient semantic types. The original
input/output evidence, method scope and narrative still matter.

An `analogy` can be indexed and discussed, but cannot supply a checked transport
guarantee. No inverse is inferred for any relation. Review states `rejected`,
`needs-revision` and `conflicting-assessments` block a route; `--reviewed-only`
also excludes unassessed definitions.

### A concrete route from the existing RH26 work

The two new adapters in `knowledge/methods/seeds/20261125-transports.json`
provide three contracts:

| Step | Output representation | Arithmetic input still available? |
|---|---|---|
| `gram-only` | Column Gram matrix | No |
| `gram-with-matrix` | Same column Gram matrix, with an explicit original-matrix sidecar | Yes |
| `index-from-retained-matrix` | Separate saturation-index certificate | Requires that retained matrix |

The integer vectors `(5, 0)` and `(3, 4)` have the same column Gram value 25,
but indices 5 and 1 in their respective rational-span saturations. An actual
coordinate-gcd calculation and the independent bounded minor routine confirm
that finite control. A Gram-only route cannot provide the original input for
the second operation; carrying the input makes the operation available. This
does not invert a lossy summary or give the geometric and arithmetic objects a
universal isomorphism.

The contracts are new **unassessed operational adapters**, pinned to earlier
evidence. The original RH26 result reviews do not review these new definitions.
Keeping the full original matrix is an explicit storage cost, not compression.

### Local route tools

Download the catalog at one exact coordination commit. Use
`engine/methods.py` against that local file:

```sh
python3 lab/factory/engine/methods.py /tmp/METHODS.json --find-routes /tmp/route-query.json
python3 lab/factory/engine/methods.py /tmp/METHODS.json --check-route /tmp/pinned-route.json
python3 lab/factory/engine/methods.py /tmp/METHODS.json --compose-route /tmp/pinned-route.json
```

A search query contains `initial` and `goal` states. Optional budgets are
`max_steps` (1–6; default 4), `max_expansions` (1–500; default 200), and `limit`
(1–20; default 8). A concrete example is:

```json
{
  "initial": {
    "representation": "integer-lattice",
    "facts": {
      "integer_entries": true,
      "integer_matrix_retained": true,
      "ambient_lattice_fixed": true,
      "matrix_within_bound": true,
      "exact_arithmetic": true
    }
  },
  "goal": {
    "representation": "saturation",
    "facts": {"gram_computed": true, "saturation_index_computed": true}
  },
  "max_steps": 3,
  "max_expansions": 20
}
```

Each returned `route` can be saved as a pinned-route file. Its nonempty `steps`
contain exact `method_ref` values (commit, path, method ID, content digest) and
`transport_id`. Explicit checks allow at most 12 steps. Only registered catalog
edges are enumerated; the search does not invent an intermediate theorem.
An already satisfied declared goal returns `initial_goal_satisfied: true` with
no traversal. Reused compositions check their pinned component paths and current
component review states too; packaging cannot hide an unresolved or rejected
component. Expansion is bounded to 64 steps and six nested route levels.
This example requests both geometric and arithmetic certificates. If the only
goal is an index, the direct lattice routine needs no Gram detour; the existence
of this composed route is not an argument for taking it in every task.

The search retains path and carried fact state instead of collapsing all visits
to a representation label. Within one path it skips revisiting an identical
encoded state, so this is deliberately incomplete. If a repeated operation
changes something not encoded in facts, that state model is inadequate for the
search. Results are deterministic bounded candidates, **not a globally shortest
proof, a minimum-cost route or an impossibility result**. A found goal stops
extension of that candidate. Remaining blocked frontier is diagnostic.

Optional route `costs` use the same discovery, retrieval, adaptation, execution
and validation phases as method uses. Unknown phases stay unknown and unlike
units are never added. Search does not rank by these costs. Making a path into
a shorter name or packaging a procedure is not a measured runtime improvement.

`--compose-route` emits an unregistered candidate: its `composition` retains
the entire expansion and its `transport` is derived conservatively from the
declared input facts and final carried state. To submit it as a method, supply
the usual scope, procedure, limitations, evidence and preconditions, use the
returned transport as its sole `transports` entry, and retain `composition`.
The gateway verifies every component against admitted/registered immutable
definitions, forbids weakened input assumptions or invented output guarantees,
and inherits component contributors. No recursive code is executed. The new
definition still requires exact independent assessment.

## Cartographic records

There are at most 16 entries in each of four arrays. Nonempty arrays require
`disposition: recorded`; empty arrays require `no-change`.

### Transitions

A transition has `id`, `kind` (`application`, `revisit`, `reframe`), `status`
(`proposed`, `observed`, `blocked`), a `before` state, `shift`, immutable `basis`,
execution `evidence`, and local `revealed_constraints` IDs. Only `observed` has
an `after` state. Proposals have basis sources but no execution evidence;
blocked/observed records require immutable evidence. A blocked transition must
retain at least one constraint. Do not write an arrival for an untraversed path.

`shift` has `provenance` (`worker-report` or `retrospective-reconstruction`), a
`summary`, and four arrays: `newly_salient`, `receded`, `preserved`,
`new_affordances`. Report only useful distinctions. Retrospective reconstruction
must remain labelled as reconstruction, never an original contemporaneous
report. No private reasoning transcript or purported latent-vector metric is
required or represented by these fields.

An application names its selected method-use `use_id`. If that exact method
declares transports, it also names the exact `transport_id`. An observed
application must agree with its use context and declared before/after contract.
An observation that contradicts that contract belongs in a blocked application
with its counterexample evidence and revealed constraint. This checks record
consistency, not scientific truth. Non-application reframings carry no invented
method-use identity.

### Constraints, frontiers and encounters

- A constraint has `id`, `statement`, `scope`, `status` (`candidate` or
  `observed-counterexample`), reciprocal `revealed_by` transition IDs and
  evidence. An observed counterexample needs immutable evidence; a candidate
  may have no executed evidence. A local failure is not a universal no-go result.
- A frontier has `id`, `question`, `status` (`unvisited`, `blocked`, `withdrawn`),
  `origin` (`operation-adjacent`, `breakdown`, `comparison`, `reframing`), immutable
  `basis` and `scope`. It is an advisory possibility, not a queued task or an
  arrival. Ordinary authorization determines whether it is ever explored.
- An encounter has `id`, at least two distinct immutable `bases`, `outcome`,
  `scope`, `summary` and explicit `uncertainty`. Outcomes are `correspondence`,
  `tension`, `mismatch`, `partial-overlap`, `convergence`, and `none`. None of these
  labels establishes a theorem or promotes a claim.

The trusted projector adds attributed transition/constraint/frontier/encounter
records to the existing catalog and graph. It retains exact source references,
component order and method uses. Workers never write those projections or POOL.
No-change dispositions remain in the accepted immutable bundle even though they
create no graph nodes. Existing source reviews and new method assessments remain
separate. Scientific synthesis must still preserve distinct pending siblings.

## Engineering checks

`python3 lab/factory/engine/cartography_evals.py` runs bounded arithmetic and
record-preservation controls; `method_evals.py` retains the previous 114 checks.
The full `unittest` suite checks scope/guard failures, lost inputs, false
inverses, analogy rejection, exact composition, contributor inheritance,
independent review, v1/v2 admission/recovery, planner finalization, segmented
storage and replay. These are engineering checks, not independent mathematical
review or a benchmark of overall lab productivity.
