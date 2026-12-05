# Operation cards: a shared repertoire of situated capacities

This December 3, 2026 user-authorized addition makes the existing method graph
available through an optional structural view. Myk's cultivation direction is
non-exclusive: an operation can acquire another realization and become available
to a shared repertoire while retaining its earlier uses, evidence and context.
The goal is reusable capacities, including capacities for working on operations.
A successful transfer between two named domains is one possible outcome.

The wider hypotheses and their sources are preserved in
[Intuition Pumps, section 9](../../../INTUITION_PUMPS.md#9-december-3-extension--a-repertoire-that-can-keep-growing).
The implementation here is a deterministic view of existing records. It does
not establish those hypotheses or measure a research advantage.

## What a card means

Each `OperationCard` is a view of **one exact method revision**. Its identity
retains the repository, commit, path, method ID and content digest used by
[method memory](METHOD_MEMORY.md). The original `MethodRevision`, mappings,
applications, assessments and cartography remain present and unchanged.

| Existing record | Card or graph view | Interpretation |
| --- | --- | --- |
| Exact method definition | Structural inputs, outputs, procedure, guards, scope and boundaries | A source-supported description of a declared capacity |
| Declared method concepts | Many-to-many `operation_context` links | Non-exclusive retrieval contexts; no ownership or inferred applicability |
| Mappings and transport contracts | Separate, unchanged contract facets | Each retains its own direction, requirements, preserved and lost information |
| Method-use records | `operation_use_record` links to the original records | Preserve selected/declined and positive, negative, no-gain, inconclusive or inapplicable dispositions |
| Explicit composition | Ordered `operation_component` links | Retain repeated components, exact references and unresolved dependencies |
| Method revision relation | `operation_revision_relation` link | Retain the prior description and the declared relationship |
| Independent method assessments | Original method review state and assessment IDs | No new assessment or wider scope is created by the view |

Concepts include representations and structural properties as well as domain
vocabulary. They are not all territories, and a card has no owning domain.
Several cards may share contexts; each card may have several contexts. Similar
titles, tags or procedures never merge identities or imply equivalence.

The shared repertoire is this network of available, scoped descriptions and
their relationships. Calling it a **rhizome** is a cultivation image: multiple
entry points and revisable connections. It introduces no privileged root, global
hierarchy or universal basis of operations. A candidate, contradiction or failed
use can be useful to retain without becoming a supported operation.

## Use the structural view

Pin and download the existing catalog at an exact coordination commit. Then:

```sh
python3 lab/factory/engine/methods.py /tmp/METHODS.json --operation-cards --query 'hashable summary function'
python3 lab/factory/engine/methods.py /tmp/METHODS.json --operation-cards --query 'hashable' --context '{"finite_domain":true,"exact_target":true}'
python3 lab/factory/engine/methods.py /tmp/METHODS.json --operation-cards --from algebra --to geometry
```

The structural query includes declared inputs, outputs, procedure, guards,
assumptions, limitations, failure modes, and each mapping/transport's information
contract. It also retains ordinary name, concept and algorithm-anchor matching.
This can retrieve a capacity using words absent from its name or source-domain
label. It remains lexical retrieval; it does not infer a semantic type or decide
whether two procedures are interchangeable.

Results include the actual contract text and exact source reference. Existing
literal guard checking applies: a missing fact stays `needs-preconditions`, a
mismatch is excluded by default, and Boolean `true` does not equal integer `1`.
`--reviewed-only` filters on the exact method's existing assessment. Satisfying
declared guards is not independent verification of a new application.

`retrieval.unknown_preconditions` supplies the exact key, required value and
meaning for each missing fact, ready for the caller to resolve. It does not infer
facts from the query or change the source card.

Both search modes apply the [informative-match filter](METHOD_MEMORY.md#retrieval):
function words alone cannot retrieve a candidate, while specific short terms
and explicit names, concepts and anchors remain usable. Queryless browsing and
the transport checker's behavior are unchanged.
Historical catalogs without a card field can use `--operation-cards` directly;
the CLI derives the view from their method records. No new sidecar is required.

## Cultivate the capacity, preserve the situation

Within an already admitted task or existing-evidence cultivation pass, ask:

1. What specific capacity does the source actually supply, and what conditions
   made it work? Keep the original result and its terminology accessible.
2. What becomes an explicit input when we abstract it: a representation,
   operation, constraint, observer, resource bound or other commitment? Which
   facts must be supplied again for a particular realization?
3. Does the proposed description add a usable distinction to the repertoire?
   A renamed method, another domain label, or more edges is not enough.
4. What would fail, remain unknown, or be lost in another situation? Keep the
   witness, scope and surviving alternatives. Record no useful abstraction when
   that is what the source supports. Empty extraction and no-change records
   remain first-class outcomes of the existing workflow.

Use the existing method-ingestion path for any new or changed abstraction.
Different readings can remain separate candidate definitions with exact source
references and their own scope; they need not compete for one canonical name.
Any proposed shared operation across realizations needs its own specification
and assessment. Merely viewing or grouping source methods does not establish it.

Maintenance uses stored evidence, declared-contract checks and source-supported
amendments. It can formulate a bounded Graph Validation request when new evidence
is necessary, following [CULTIVATION.md](CULTIVATION.md). The optional card view
does not add an extraction quota, change inspection priority or reset effort
budgets. No experiments or scientific derivations are performed by projection.

## Cards, specifications and constructors

A **card** makes a declared capacity discoverable. A **specification** describes
the conditions an acceptable realization must satisfy. A **constructor** supplies
a procedure that produces a realization, witness or new operation from given
inputs. A description may concern any of these, but they remain distinct.

Methods can describe operation-valued inputs and outputs in their existing
input/procedure fields. Explicit compositions keep their pinned component paths.
This release does not execute a general constructor, infer higher-order
compatibility, or turn a complete specification into an efficient algorithm.
The broader generative-addressing hypothesis stays in the intuition notebook.

For a later bounded evaluation, freeze candidate descriptions before choosing
independent target cases. Include an ordinary baseline, a plausible held-out
realization, and a near miss that shares vocabulary but violates a structural
condition. Allow partial overlap, no correspondence and a cheaper conventional
solution. Record preparation, retrieval, adaptation, execution and validation
costs, including failures and human effort. New scientific claims and new
compositions retain the ordinary independent-review requirement.

## Projection and engineering verification

`operation_cards.py` builds `research-operation-repertoire-v1` under the existing
catalog's optional `operation_repertoire` field. `methods.extend_graph()` adds
the view nodes and attributed links when that field is present. A caller can
request the original catalog shape with `include_operation_cards=False` when
using `methods.project()`; the legacy shape remains readable.

Only the trusted gateway publishes canonical `METHODS.json` and `GRAPH.json`.
No source definitions, evidence, reviews, grants, schedules or budgets are
rewritten. The existing projection cache hashes trusted engine Python files, so
the new module causes a normal rebuild after deployment. No third canonical
output or mandatory method-policy migration is introduced.

The focused engineering tests check source preservation, exact identities,
many-to-many contexts, structural retrieval, guard and review semantics,
negative/declined use records, information loss, ordered/repeated/unresolved
components, and historical-catalog CLI compatibility:

```sh
python3 -m unittest discover -s lab/factory/tests -p test_operation_cards.py -v
```

Those checks verify the software contract. They are not evidence for a new
mathematical result or a measured discovery mechanism.
