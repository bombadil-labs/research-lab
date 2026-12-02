# Frozen ET26-PILOT — unchanged authorized six-case design

Source 553add033855c354df3f51bb62816eea2eba3ee0:lab/factory/research-programs/ET26-LOCAL-OBSERVER-COST.md; authorization revision 808. ET26-AUDIT exact independent review d9303bd368c3ebd8cab07d964d7db21cc641ba63 and relevant AR26-BASELINE exact independent review ab05f501dc82cc830d70b97b21094f726273f001 accepted. See REPORT.md for gate decision and provenance. Use original section below unchanged, including the condition now established. Read the original model and source record, both reviewed reports, and preserve actual contributor provenance. No new mathematical design or experiments by W2 in this handoff.

## Unit 2 — ET26-PILOT, conditional

Only run if the reviewed audit and the relevant reviewed AR26/equivalent baseline
leave an unresolved, nonduplicate native locality question. The six cases are
exactly ECA rules **204, 90, 110**, each on periodic rings **4 and 6**, all `2^n`
states. Rule 204 is the identity/local control, 90 the linear control, and 110
the nonlinear case. These labels do not authorize a CA-classification claim.

Use Wolfram rule convention
`E(x)_i = (rule >> (4*x_{i-1}+2*x_i+x_{i+1})) & 1`, indices modulo n.
Enumerate source states by binary integers, x_i=(integer >> i)&1. Freeze a
truth-table check of rule 204 as identity before running the target comparisons.

For each case and each direction Q_G->Q_F and Q_F->Q_G, at each site enumerate
the four possible source labels and their attained target labels. A source
label with two target labels is a no-conversion witness. Preserve the
lexicographically first `(site, source_state_a, source_state_b)` with a<b,
equal source label and unequal target labels. Otherwise emit each explicit
local basis map and verify it on every x. This exactly decides the stated
zero-communication criterion; do not replace it with a rank-only heuristic.

Verify the explicit one-hop conversion on all inputs:

```
new_second_i = old_second_i XOR E(D(x))_i
```

The same circuit works in both directions: it reads d from i-1,i,i+1 and
the second coordinate at i. Thus a radius-one upper bound is supplied in advance
for these elementary rules. A failed radius-zero test plus this verified
construction establishes minimal observation radius one **in this declared
model**, not minimum total wire price or optimal Boolean gate count.

Controls are the rule-204 case, the reverse conversion, and the single-party
co-location C construction. The last is a sanity check explicitly changing
the allowed grouping; it must not be used to erase a fixed-layout obstruction.
Retain the reference identity throughout. No spectral-price evaluator or
arbitrary geometric embedding search is requested. The periodic adjacency
graph fixes locality; its shortest-path metric is not silently identified with
a Euclidean placement. No H(T_Q) value is evaluated by this pilot.

Report both per-site results and each whole-case result; every negative needs
its exact witness. A radius-zero conversion in both directions is a useful
equivalence result. One-way availability is a one-way restriction, not equivalence.
All six cases must be reported, including nulls. Do not infer behavior at other
ring sizes, rules, coordinate groupings, or coefficient fields.

Keep separate: information partition; zero-communication convertibility;
observation radius; construction resources; and full-observer closure. Count
the communication and local operations of the explicit conversion as upper
bounds, not optimal costs. Constructing the observers from x is a separate
cost: the straightforward shared computation uses E(x), E^2(x), and for Q_G
also E(D(x)); state the exact reuse, XORs and rule evaluations charged. This
fixed implementation is not an optimality proof. Never treat future-D values
as a free oracle. Record timing only if actually measured. No autonomous-update
advantage may be inferred without whole-observer closure and its update costs.

Stop after these six cases. No automatic radius sweep, further CA rules,
empirical complexity classes, new cryptanalysis, or larger research program.


## Graph integration and terminal disposition

Use accepted REPORT/RESULT/BUNDLE/METHODS and exact eligible review through the
existing gateway. Only the trusted projector updates the shared graph. Preserve
the immutable local source snapshot plus external commit/URL/hash attribution.
Do not call a read-only source check `verified-formal-proof`.

Candidate reusable lessons are: composition laws as an abstraction check;
shared-label versus independent-resource accounting; explicit locality and
reference contracts; global information equivalence versus local conversion;
and a fixed-reference functional-dependence test. These are subjects for
assessment, not preapproved method IDs. Label a proposed wet transfer as an
analogy until its precise model and theorem are supported. Preserve failed
transports and elementary/known-baseline explanations.

After required exact reviews and a terminal disposition for the optional pilot,
synthesize what changed in the graph, what is known, what remains open, and
whether ET26 adds anything beyond AR26 or existing methods. Close with
`no_continuation: true`. A future source supplied by Myk can motivate a separate
composition proposal; this packet does not preauthorize unknown future material.

