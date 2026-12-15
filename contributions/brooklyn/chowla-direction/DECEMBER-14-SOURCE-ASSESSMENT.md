# A new all-orders source changes the next Chowla step

December 15, 2026. External source assessment, awaiting lab review.

The original question remains whether methods from the recent RH work can
establish ordinary Chowla correlations. A newly located source addresses that
question directly. Its verification now has priority over extending our older
conditional reductions. This note records a statement-level check and, in the
December 15 update below, an inspected external mechanical verification report.
It does not establish an unconditional Chowla proof or independent lab review.

## Source and credit

Vlado Vojdanovski, [Ordinary Chowla correlations of all orders,
Hexagon 2612.02033v2](https://hexagonmath.org/2612.02033v2), dated December 14,
2026. The [repository](https://github.com/Vlado-V/ordinary-chowla/tree/eb022d3b81880c295389e55757edebb56e03eb8d)
is pinned at `eb022d3b81880c295389e55757edebb56e03eb8d`.
Its provenance record credits Vojdanovski with direction and source/scope
selection, and OpenAI Codex agents with mathematical development, writing,
dependency adaptation and formalization. Independent human review and priority
are not established by that record.

Import preparation: Brooklyn Rose Ludlow's assistant,
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:/root`.
No contribution to the external proof is claimed.

## What the public declarations actually say

In the pinned [Solution.lean](https://github.com/Vlado-V/ordinary-chowla/blob/eb022d3b81880c295389e55757edebb56e03eb8d/Solution.lean),
`OrdinaryChowla.shifts` takes `Chowla.DirichletGRH`, a fixed nonempty finite
set of natural shifts, and asserts convergence to zero of the ordinary
normalized Liouville product sum through every integer cutoff. The finite set
enforces distinctness. It is not a logarithmically weighted mean.

`OrdinaryChowla.localUniformity` takes the same GRH premise and a fixed order
at least two. Its window length may be any integer function tending to
infinity and eventually at most the starting scale. The public
`localCriterion` instead gives an unconditional equivalence between all-order
shift cancellation and the iterated local Gowers statement.

The exact [GRH definition](https://github.com/Vlado-V/ordinary-chowla/blob/eb022d3b81880c295389e55757edebb56e03eb8d/Chowla/GRH/Statement.lean)
quantifies over primitive Dirichlet characters of every positive modulus,
with explicit trivial-zero exclusions. This is stronger input than RH for
the Riemann zeta function alone. The external proof of this premise is not
imported by the displayed solution: it remains a theorem argument.

The [formalization record](https://github.com/Vlado-V/ordinary-chowla/blob/eb022d3b81880c295389e55757edebb56e03eb8d/formalization.yaml)
explicitly excludes a quantitative rate, varying shifts and some stronger
auxiliary manuscript statements. Its reported axiom checks are source-reported
checks, not executions performed for this note.

## Why this changes our decision

Our previous local-nilsequence audit lacked an applicable all-length theorem.
The newly displayed statement has the relevant length quantifiers. Subject
to proof and definition validation, it supplies a candidate direct route to
the original qualitative question, without completing our particular
ten-cycle trace argument first.

This does **not** automatically prove the remaining estimate in
[EDGE-TRIM-REDUCTION](EDGE-TRIM-REDUCTION.md). There the affine coefficients,
masks, number of summands and total positive weight vary with the outer scale.
A fixed-family qualitative limit does not by itself bound that moving weighted
family at the required rate. Preserve the existing signed-cycle obligation as
unproved unless a separate uniformity argument pays these dependencies.

Likewise, a general local Gowers conclusion must be matched to our exact
nilsequence models and normalization before using it in an older reduction.
The direct all-orders conclusion may make that detour unnecessary for the
original problem. Verification should settle which route remains useful.

## Method worth checking first

The manuscript's Appendix A.4--A.5 retains the cost of rare intersections
when conditioning prime rows. Its subsequent approximation aims to keep the
original class of nilsequence tests during scale changes. These are specific
mechanisms to investigate, not a consequence of the label "RH" alone.

The [formal proof guide](https://github.com/Vlado-V/ordinary-chowla/blob/eb022d3b81880c295389e55757edebb56e03eb8d/PROOF.md)
locates the corresponding approximation in `Minimax`, `LocalLift` and
`Raising`, and the final arithmetic estimate in `Terminal`.
The top-level [Chowla.lean](https://github.com/Vlado-V/ordinary-chowla/blob/eb022d3b81880c295389e55757edebb56e03eb8d/Chowla.lean)
assembles the shift theorem from those inputs. Its `all_lengths` declaration
then derives local uniformity from the shift theorem. Thus citing the two
displayed endpoints as independent evidence for each other would not verify
the underlying argument.

## Mechanical evidence update: December 15

The author's [mechanical preflight run 49289192381](https://github.com/Vlado-V/ordinary-chowla/actions/runs/49289192381)
completed successfully on December 14 at 14:41:32 UTC, at the exact source
commit `eb022d3b81880c295389e55757edebb56e03eb8d` used above. We downloaded
and inspected its `mechanical-report-chowla000001` artifact (ID
`16764007102`). The extracted `mechanical-report.json` has SHA-256
`f75c2d6636fc18f273e64dfdde1e11639d70646d6dafefc9ffb661b381344238`.

The report records `pass`, stage `complete`, at 14:41:24 UTC. Its comparator
targets `OrdinaryChowla.shifts`, `patterns`, `affine`, `localCriterion` and
`localUniformity`, permitting only `propext`, `Classical.choice` and
`Quot.sound`. The default Lean kernel accepted the solution; the additional
`con-ron --verified` check accepted 118,996 declarations and `nanoda` also
accepted, both with exit code zero. The report lists no errors or warnings.
The toolchain is Lean 4.35.0. The run invokes the Palomar reusable pipeline at
`e54accd4d2753bddebc7a485cad6f6ca73ec6df5`.

This is evidence of an **author-hosted mechanical check of the conditional
package**, stronger than a README assertion. It is not a local rerun,
independent human review, or acceptance into the Palomar registry. The
comparator lists no separate `definition_names` targets; matching the formal
statements and imported definitions to the intended mathematics remains a
distinct assessment. Its theorem arguments still include Dirichlet GRH where
specified above. Checking axioms does not discharge an explicit hypothesis.

The remaining direct route is to verify the proposed GRH input and compose it
with these declarations in one checked dependency graph. Our earlier source
comparison found compatible primitive-character statements, but the inspected
[OpenAI package at `d8a83e95`](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/lean)
uses Lean 4.34.1 and Mathlib
`d13f23b723b8a846827a245b89c10fc7d3f11612`, while this candidate uses Lean
4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.
No common build or compiled adapter has been established here. Separate
successful checks would not themselves certify that composition.

## Bounded verification request

First reproduce the pinned conditional check and assess statement fidelity,
using the run and report above as the reference. Then check the proposed GRH
input's proof status, exact interface and dependency compatibility. Attempt a
common build with an explicit adapter and inspect the final theorem's axioms
and remaining arguments before removing GRH from any claim. The repository's
`scripts/check-axioms.py` was read but was not separately executed here.
Review of the cost-preserving approximation and terminal estimate should
target concrete discrepancies or hypothesis questions, rather than repeatedly
enumerating the same source files.

Stop this first assessment with either a reproduced, correctly scoped
conditional statement or an exact build, definition, hypothesis or proof gap.
Do not silently strengthen it to uniform growing coefficients, general
higher-degree polynomial Chowla, or our masked trace bound.

## What was checked here

Read the complete pinned README, Challenge, Solution, GRH statement,
formalization record, top-level assembly, proof guide, comparator policy and
axiom-check script. Inspected the manuscript's opening statements and outline,
Appendix A.4 conditioning proof and the beginning of A.5. The 98-page proof
and transitive Lean dependency graph were not fully read. No Lean build,
Comparator run, axiom-report reproduction, numerical experiment or independent
review was performed locally. The later update inspected the external run and
its downloaded report; it did not reproduce that execution. The deliberate
Challenge placeholders are comparison
targets; this note does not misidentify them as proof-library failures.
