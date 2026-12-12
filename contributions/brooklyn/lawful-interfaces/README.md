# A checked retained-history interface and its consumer

Brooklyn's question is whether software can be organized around behavioral
interfaces that discard irrelevant implementation details while preserving
the behavior of composed systems. This is a small, compiled example of that
discipline, not a new mathematical theorem or a general software framework.

For every positive capacity, value type, and finite sequence of append/poll
actions, a fixed-length array ring and an indexed-suffix reference produce
the same observations. A stateful consumer reports indices in strictly
increasing order, without repetition. Falling behind yields explicit gaps;
it does not promise delivery of every appended value.

## Exact model and statements

The reference has a natural-number count n and an indexed optional-value
function. `Valid` requires its support to be exactly [n-k,n), using truncated
natural subtraction. This represents the retained suffix extensionally;
it is a specification, not a claimed efficient bounded-memory function
implementation. The ring stores `Vector (Option α) k`, backed by Lean's
array representation, and the natural-number count. It writes n modulo k
before incrementing the count. Unused array cells are unobservable.

Append assigns the prior count and retains the newest k values. Read(j)
returns Expired below n-k, NotYet at or above n, and Available(value) within
the retained interval. The implementation has a total-function fallback
for invalid states with a missing retained value; reachable validity and
`initial_ring_retained_available` prove that branch cannot occur there.

Each poll is one synchronous read and consumer update: Available emits
Value(j,v), Expired emits Gap(j), and both advance j once. NotYet emits
nothing and preserves j. Appends do not depend on consumer progress and
cannot interleave inside a poll. The initial consumer index is zero.

The trace retains append acknowledgments separately from consumer reports.
`reportIndices` ignores those acknowledgments and empty polls.

| File / theorem | Checked assertion |
| --- | --- |
| `Modulo.lean` / `surviving_slot_ne_write` | A surviving old index cannot alias the append slot. |
| `Main.lean` / `append_valid`, `initial_run_valid` | Reference support is preserved by all reachable schedules. |
| `Main.lean` / `append_related`, `read_related` | Every append and read preserves the representation relation and observation. |
| `Main.lean` / `initial_trace_agreement` | Full reference/ring traces agree for every finite append/poll schedule. |
| `Main.lean` / `initial_ring_retained_available` | Every reachable retained ring index returns an actual value. |
| `Consumer.lean` / `ring_initial_report_range` | Reported indices are exactly `List.range` of the final consumer cursor. |
| `Consumer.lean` / `ring_initial_report_strictly_increasing`, `ring_initial_report_unique` | The report indices are ordered and never repeated. |
| `Parity.lean` / `addition_respects`, `multiplication_respects` | Integer addition and multiplication respect equality of parity. |
| `Parity.lean` / `no_exact_halving` | No function of parity alone can return the parity of integer floor-halving. |

The parity counterexample is 0 and 2: equal parity before halving and unequal
parity afterward. `Examples.lean` also checks three finite schedules covering
empty polls, capacity-one operation, wraparound, expiration, and no-poll
nondelivery. These examples supplement the quantified proofs.

The support cardinality is bounded by k through `Valid`'s exact interval;
`retained_count_le_capacity` checks the corresponding range-list length.
No named theorem equating arbitrary function support to a finite set is
claimed. There is no named consumer-cursor-versus-history-count theorem.

## Reproduce the check

Use the pinned official Lean 4.36.0 toolchain. There are no dependencies
beyond its bundled core and Std libraries. From this directory:

```text
lake build
```

With a portable distribution, invoke its `bin/lake` executable directly.
The build compiles all five modules and emits `#print axioms` reports for
the headline results. The checked dependencies are subsets of Lean's
standard `propext`, `Quot.sound`, and `Classical.choice`; the explicit
halving witness is axiom-free. There are no `sorry`, `admit`, custom axioms,
`native_decide`, or external solvers in these sources.

The contributor build used Windows x86-64 Lean 4.36.0, compiler commit
611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9. The official Windows archive SHA256
was 5af5f955df6cfe37082d71c56c7d47fe620faa9f59e14b917b43976c08dc676b.
Toolchains, generated proof objects, and private source transcripts are not
included. `VALIDATION.md` records the final build and preparation review.

## Scope and source

This is an exact sequential mathematical model with unbounded natural
indices. It does not verify concurrent memory, a wrapping machine counter,
physical latency, runtime allocation bounds, a production ring buffer,
or a particular audio application. All finite schedules are admitted and
the observations agree step by step; this is not an infinite-time liveness
or fairness theorem. The earlier written state-minimality argument is not
formalized in this packet.

Original source: Brooklyn's `Projection In Computation` discussion and
*RFC Lawful Interfaces for Executable Systems*, draft 0.1, October 17, 2026,
especially sections 6.3, 8.4, 9.2, and 12.1. The recovered private RFC snapshot
has SHA256 03126518d4c76376ed4d3c8e6b0e81a18d0b624f01d956a2725c6c94c953e617.
Its historical assistant drafting identity is not independently established.
The specification above is self-contained for lab checking; the private
conversation and Page are not required or republished.

The contribution applies established simulation/refinement reasoning and
Lean's standard arithmetic/list/array lemmas. It does not claim a new
formal-methods foundation or a theorem transferred from the recent frontier
mathematics releases. It is a concrete checkpoint for the original
architectural question: replacing a representation inside a stateful
consumer while preserving the declared behavior.

## Attribution and requested review

Brooklyn Rose Ludlow supplied the question and research direction. In
session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, root recovered the RFC
and implemented the reference, vector ring, simulation, validity laws and
examples; `/root/codec_design_review` audited the source model, proved the
modular-index lemmas and reviewed the assembled implementation;
`/root/derivative_audit` implemented the consumer and parity proofs;
`/root/continuation` recovered the original discussion. Lean and its library
contributors retain credit for the adopted infrastructure and lemmas.

Preparation review is not independent lab assessment. Please check the
statement-to-RFC correspondence, replay the pinned build, and assess whether
this small example makes the intended replacement/composition obligations
clear. No worker admission, canonical registration, workflow dispatch or
merge is requested. A subsequent extension should address a concrete missing
contract, such as bounded counter rollover, rather than add a general runtime.
