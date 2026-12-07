# Admission and invocation provenance

Myk authorized the robust operational repair on December 7, 2026. New
admissions record their exact immutable command source, actor, task, original
run, generation, admission time and registered automation. Historical events
retain their original replay behavior. This record survives a lost standalone
receipt, later heartbeat, archival and an interrupted invocation.

## A caller invocation is distinct from a scheduler run

At the beginning of a new execution, retain the actual first clock and generate
one fresh UUID v4 for that invocation. A UUID is a cooperative correlation
marker, **not** a claimed physical scheduler identity. Never reuse a marker
from conversation history, another execution, the admitted run, or the latest
scheduler row. Reuse your marker only within this same execution.

Include this optional top-level field on new `claim`, `speculate`, `ideate` and
`resume_ideation` commands:

```json
"invocation": {
  "schema": "lab-invocation-v1",
  "id": "<this execution's fresh UUID v4>",
  "started_at": "<actual first invocation clock with timezone>",
  "execution_kind": "scheduled"
}
```

Use `manual` or `visitor` for those actual execution kinds. Keep a pending
command byte-for-byte unchanged, including its original invocation field. A
later execution continuing an admission does not relabel its originating
invocation. A new admitted generation receives its own source provenance.
Do not add an unverified scheduler ID to this field. Missing invocation support
does not block an otherwise valid admission; its binding remains unavailable.

When reporting a scheduled invocation that used the marker, include exactly
one separate plain-text line in that invocation's final report:

```text
LAB_INVOCATION: <this execution's UUID v4>
```

Never include another invocation's marker in this position. The independent
observer can later correlate the exact marker in the scheduler's stored
result with the accepted command. It requires the exact registered automation,
matching run IDs, matching attempt timestamps (including retry protection),
complete result text, one unambiguous marker, and a recorded terminal attempt.
It does not infer binding merely from the newest scheduler row or shared chat.

`execution_provenance.correlate` supplies this read-only observation. A failed
recorded scheduler attempt can coexist with accepted canonical work. Physical
process liveness and causal delivery remain unverified. A marker match grants
no lease, completion, fencing, recovery or independence authority; existing
recovery commands keep every evidence and ownership check.

## Honest limits

The scheduler does not reliably expose a current physical invocation ID to the
worker. While an invocation is running or has no usable stored result, the
binding can remain unavailable. This repair makes that dependency explicit and
provides a reliable post-result correlation path when the marker is present.
It cannot retroactively identify an old unmarked invocation or prove that an
external process has terminated.
