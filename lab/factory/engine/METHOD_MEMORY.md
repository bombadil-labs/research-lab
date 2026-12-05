# Method memory: retrieve, apply, assess, extract

This is the November 25, 2026 user-authorized lab augmentation. Read the original
task packet and ordinary admission rules first. Method memory helps execute an
already authorized task; it does not authorize a question or extend a stopped
route. Existing schedules, models, budgets and scientific review rules apply.

## What changes in an admitted run

For new research, discovery, review, plan and synthesis claims, and new v4
speculative attempts, the trusted gateway records the current `method_policy_version`
on the admitted owner/attempt. Those runs include an immutable `METHODS.json`
beside their `RESULT.json`. The final artifact reference includes `methods_path`.
An empty extraction is valid. A new method is never mandatory.

Version 2 adds [METHOD_CARTOGRAPHY.md](METHOD_CARTOGRAPHY.md): explicit carried
information, bounded transport-route checks, candidate composition and attributed
inquiry records. New v2 bundles also include a `cartography` object with either
a useful bounded record or an honest `no-change` disposition. Existing v1 runs
remain v1 through completion/recovery. Exact contracts and partial overlaps do
not imply a universal isomorphism or a measured latent-space geometry.

Existing attempts retain their original contract, including orphan recovery.
The policy does not retroactively demand a new file from an old completed run.
A new speculative replacement has the new contract; it must still preserve
adopted checkpoint contributors and the original scientific scope.

After accepted admission:

1. Pin the current coordination commit and read
   `lab/factory/knowledge/METHODS.json`. Read the method definitions and evidence
   for relevant candidates, not only their search scores. Use concepts, a named
   algorithm, a source/target representation or a concrete failed route.
2. Record the retrieval query, exact catalog reference and selection rationale.
   Resolve preconditions against the actual task. Unknown is distinct from true.
   If nothing applies, record `no-applicable-method` and proceed with the admitted
   work. A missing catalog can be recorded as `unavailable`; it is not an empty
   scientific queue or a reason to invent a new agenda.
3. Apply the chosen procedure with the original falsifier, controls and stop
   gate. Return the requested result. When useful, also return a scoped reusable
   procedure or an improved variant with its own exact evidence. A promising
   variant remains a hypothesis until assessed.
4. Preserve the costs of discovery, retrieval, adaptation, execution and
   validation separately. Record observed metrics and units; use `null` or omit
   unmeasured phases. A shorter solution expression is not measured execution
   time. An execution improvement is not automatically an end-to-end improvement.
5. Commit evidence first, then the report/result/method bundle referring to that
   already immutable evidence. Verify exact bytes and the artifact SHA. Complete
   through the ordinary gateway. Use atomic planner finalization for plans and
   syntheses. A committed artifact is not an accepted completion.

The trusted projector rebuilds the method catalog and the attributed knowledge
graph from registered historical extractions and accepted method sidecars.
Workers never edit these shared projections, POOL or archives.

## Retrieval

The optional [operation-card view](OPERATION_CARDS.md) exposes the same exact
methods through their structural inputs, outputs, guards and procedures. Use
`--operation-cards` with the existing query and context flags to search that
expanded vocabulary. The shared repertoire has non-exclusive concept contexts;
viewing a method there leaves its original applications and evidence intact.
It introduces no new mandatory sidecar, inferred equivalence or method assessment.

`engine/methods.py` is a local standard-library CLI. Download the catalog at an
exact coordination commit, then query the local copy:

```sh
python3 lab/factory/engine/methods.py /tmp/METHODS.json --query 'SNF'
python3 lab/factory/engine/methods.py /tmp/METHODS.json --query 'Mori Zwanzig'
python3 lab/factory/engine/methods.py /tmp/METHODS.json --from algebra --to geometry
python3 lab/factory/engine/methods.py /tmp/METHODS.json --from gram-matrix --to joint-law --relation exact-representation --context '{"bare_wilson_endpoint":true,"coupling_fixed":true}'
python3 lab/factory/engine/methods.py /tmp/METHODS.json --query 'same summary different answer' --context '{"finite_domain":true,"exact_target":true}'
```

The query score is a transparent lexical/concept match, not a probability of
correctness, a cost estimate, or proof that the result is the best method.
Broader/narrower concepts expand retrieval. Aliases normalize accents, so
`Möbius` and `Mobius` work. A concept hierarchy is not a theorem implication.

Both ordinary and operation-card search require an informative lexical match,
an exact title/alias, a concept match, or a named algorithm anchor. Common
function words alone no longer retrieve a method: `the` returns no candidates,
while a specific short query such as `hashable` still works in the structural
view. Explicit names and anchors use the complete normalized query, including
their function words. An omitted query still browses the catalog with the
requested filters. A supplied query containing only punctuation or unmatched
function words returns no candidates.

This is a relevance filter, not a new ranking model or a numeric score floor.
Scores retain the existing shared-word count and concept/anchor bonuses, with
deterministic title/revision tie-breaking among eligible candidates. The
Observatory's separate text filters are unchanged.

Named anchors have one of four relations: `implements`, `uses`, `related`, or
`contrast`. An algorithm's familiar name is a discovery handle; its relationship
and scope remain visible. Algorithms, theorems and standard mathematical
constructions can all serve as named anchors. Their type of use must be honest.

Every representation mapping states direction, relation, preserved information
and lost information. Relations are `exact-representation`,
`one-way-reduction`, `lossy-summary`, and `analogy`. An exact representation is
exact only for the domain and observable class named by its method. A lossy map
is not automatically inverted. This release does not infer a universal
isomorphism or compute a globally shortest mathematical proof.

Guard mismatches exclude a method by default. Missing guard facts leave it
visible as `needs-preconditions`, so a worker can investigate applicability.
Search responses include `unknown_preconditions`: the exact `{key, equals,
meaning}` declarations for missing facts. Present those meanings and required
values to the caller and record the actual observed facts; query text never
satisfies a guard. In operation-card responses these descriptors live under
`retrieval`. They are response metadata, not changes to canonical definitions,
use records, or assessment state.
Only `--reviewed-only` restricts retrieval to methods with an independently
supported exact scope. Initially the retrospective extractions are unassessed:
the original result's review is not a review of the newly generalized method.

## Method bundle contract

Schema: `research-method-bundle-v1`. Required identity: `task_id`, `question_id`.
The three bounded arrays `methods`, `uses`, and `assessments` may all be empty.
There are at most 24 entries in each array. A required new-run bundle also has:

```json
{
  "retrieval": {
    "outcome": "no-applicable-method",
    "queries": ["the concept or procedure actually searched"],
    "rationale": "Why the retrieved methods did not satisfy this task's contract.",
    "catalog_ref": {
      "repository": "bombadil-labs/research-lab",
      "commit": "<exact 40-character coordination commit>",
      "path": "lab/factory/knowledge/METHODS.json"
    }
  }
}
```

This is a template, not a usable artifact: replace the placeholder with a real
immutable commit. Other retrieval outcomes are `candidates-found` and
`unavailable`; the latter requires an explanation and queries but no nonexistent
catalog reference.

A method definition includes:

| Field | Meaning |
|---|---|
| `id`, `title`, `purpose` | Stable logical name and the problem it addresses |
| `kind` | `algorithm`, `proof-technique`, `diagnostic`, `search-heuristic`, or `workflow` |
| `scope`, `inputs`, `outputs`, `procedure` | Concrete reusable contract and steps |
| `concepts`, `aliases` | Registered concept IDs and useful discovery names |
| `preconditions` | Literal guards `{key, equals, meaning}` checked against task context |
| `assumptions`, `limitations`, `failure_modes` | What must hold, what is not established, and how it fails |
| `evidence_level`, `evidence` | Evidence class and already committed private-lab artifacts |
| `mappings` | Direction, exact relation, preserved/lost information |
| `algorithm_anchors` | Named method/theorem, aliases, relationship and explanatory note |
| Optional `transports`, `composition` | Explicit fact-carrying contracts and an exact component path; see the cartography guide |

Use one of the actual seed definitions under
`knowledge/methods/seeds/20261125.json` as a complete schema example. A larger
scope or changed procedure is a new immutable method revision. References carry
`repository`, `commit`, `path`, `method_id`, and `method_sha256` (the canonical
JSON SHA-256 of that exact definition). A renamed method is not automatically a
new mathematical idea.

A use record contains `id`, the exact `method_ref`, `selection` (`selected` or
`declined`), `use_mode`, `outcome`, `rationale`, `scope`, observed `context`,
immutable `evidence`, and phase-separated `costs`. Outcomes are
`useful-positive`, `useful-negative`, `no-gain`, `inconclusive`, or `inapplicable`.
If a precondition is unknown, selected use can support only an `inconclusive`
outcome. Violated guards reject selected use. A declined candidate is retained
as a disposition, not treated as executed.

`use_mode: reference` means the method was read/cited and the new implementation
or reasoning is independently produced. `use_mode: adopted` means code or a
derivation was actually incorporated. The host inherits contributors from the
registered definition or accepted source task for adoption. A reviewer cannot
adopt a target contributor's implementation/derivation as independent evidence.
Ordinary citation does not manufacture coauthorship.

Cost keys are explicit metrics such as `seconds`, `oracle_calls` or
`integer_operations`, with nonnegative measured values or `null`. The projector
computes a total for a metric only when every phase measures that same metric.
It never adds unlike units or converts missing phases into free zeros. An
optional `baseline` has an immutable artifact and `comparison_scope`; the
matched domain, outputs, hardware/operation model and validation burden belong
in that comparison. No performance gain is inferred solely from a use record.

## Independent assessment

An admitted exact-commit review can include `assessments` of definitions in its
target method bundle or methods actually selected by that target. Each records
the exact `method_ref`, `verdict`, `scope`, `rationale`, and evidence. Verdicts
are `supported-within-scope`, `needs-revision`, or `rejected`.

A new-policy review must give an explicit disposition for every new definition
in its target. Insufficient evidence can justify `needs-revision`; it must not
be silently upgraded or ignored. Assessing a previously defined method used by
the target is optional and must stay within the exact evidence and review scope.

The host binds the reviewer to the actual original attempt (including recovery),
checks that it did not author the method, and verifies the target relation. A
supported verdict must explicitly cover the exact declared method scope. If
only a smaller scope was checked, revise/narrow the definition instead. Host
verification authenticates attribution and evidence existence; scientific
judgment still belongs to the independent review. Assistant review is not human
peer review.

Definitions, uses and assessments remain separate. Conflicting assessments are
retained and make `--reviewed-only` exclude the contested method. No original
research verdict, historical review, search hit or user enthusiasm silently
promotes an extracted generalization.

## Synthesis and stopping

After reviewing the scientific result, synthesis asks whether it supplies a
reusable procedure, a useful specialization, a failed applicability condition,
or no general method. Preserve the original result/review pins and negative
controls. Distinguish known mathematics, source-specific explanatory value and
speculation. Store nothing new when extraction adds no useful distinction.

Successful extraction does not reopen a stopped question. Preserve pending
distinct siblings unless the real stop/no-leverage gate requires otherwise.
The original RH26 finish target remains in force. A method index is a reusable
memory of work already justified, not an indefinite new research program.

## Checks and bounded executable methods

`method_tools.py` contains two small standard-library routines:

- `summary_collision`: group finite states by exact summary and return a
  same-summary/different-answer witness, or an answer table scoped to the
  supplied enumeration. A sampled absence of a collision stays a sample result.
- `lattice_signature`: exact rational rank, determinantal divisors, saturation
  index and Smith invariant factors for integer matrices up to 6 by 6. It
  enumerates minors; it does not construct a Smith basis or claim a scalable
  general-purpose normal-form algorithm.

Run `python3 lab/factory/engine/method_evals.py` for the two eval suites and
`python3 -m unittest discover -s lab/factory/tests -v` for gateway integration
and regression tests. The gateway reads contributed method artifacts as data;
it never executes contributed code. A worker must inspect and validate code
within its admitted task before use.
