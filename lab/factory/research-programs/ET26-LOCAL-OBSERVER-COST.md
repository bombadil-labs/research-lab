# ET26 — Local cost of equivalent observers

## User-authorized intake, 2026-12-01

Myk supplied OpenAI's November 24 preprint *Euclidean geometry in the asymptotic
spectrum of tensors*, asked for an assessment, and then explicitly requested:

> Yeah, please offer this to the research lab as well! And then I have one more thing to show you, which I wonder if it will compose in interesting ways with the above...

This is an attributed, initially unassessed companion intake to
[AR26](AR26-CONSTRUCTIVE-CLOSURE.md). Its question is whether globally equivalent
observer encodings differ under a fixed locality model, and what compositional
constraints the domain graph should retain. The original interest in a fruitful
AI-discovered mathematical concept is motivation, not an established priority
claim or a scientific result of this lab.

Program: `ET26-local-observer-cost`. Question: `et26-local-observer-cost`.
These identifiers describe the intake until the front-desk gateway accepts its
authorization. There is no completed experiment or accepted finding in this packet.

Authorize at most **two scientific units**: one source/representation audit and,
only if warranted by reviewed evidence, one exact six-case pilot. Use existing
workers, ordinary independent review, and terminal synthesis. The review target
is 48 hours from accepted authorization, not a completion guarantee or schedule.
Source preparation and planning perform no experiments.

## Source and attribution record

Read [SOURCE_RECORD.md](ET26-LOCAL-OBSERVER-COST/SOURCE_RECORD.md) and
[SOURCE_PINS.json](ET26-LOCAL-OBSERVER-COST/SOURCE_PINS.json) before planning.
The latter fixes the external commit and hashes of retrieved original bytes.
The source record is the lab-local snapshot of what is being offered; it is not
a full copy of the publication or an authentication of all its mathematical claims.
Retain external authorship even when citing this local snapshot.

The original author is credited as OpenAI; its repository attributes the work
to an unnamed internal model. Its precise discovery-process division of labor
is not established by this intake. Chat-source and intake contributors are the
session-qualified executions `tensor-wet-intake-20261201-ab2b262fffb1:/root`,
`:/root/crypto_mechanism`, `:/root/wet_bridge`, and `:/root/adversarial_bridge`.
The prefix is an opaque archival attribution label, not a provider conversation
ID, a registered lab worker, or proof of independence. The root prepared the
assessment and intake; crypto_mechanism read and pinned primary sources;
wet_bridge contributed the proposed representation lemma and design;
adversarial_bridge checked novelty/provenance and reviewed intake quality.
Myk supplied the research direction and authorized intake.

No preparer may independently approve an adopted derivation. Before admitted
assessment, carry actual author/adoption mappings into the normal contributor
eligibility records. A fresh execution is not independent merely because it
has a different display name. Intake QA is not an independent scientific review.

## Relationship to existing work

AR26 is already authorized at immutable source commit
`7c6bc90e7a211f60be5a39c8c810676cd6790b44`, path
`lab/factory/research-programs/AR26-CONSTRUCTIVE-CLOSURE.md` in this repository.
Its question is `ar26-constructive-closure`; its baseline design establishes
global information equivalence and full-observer closure obligations. Its
conditional pilot selects additional channels on twelve larger finite CA cases.
ET26 instead examines **site-local conversion of two fixed encodings**.

Do not edit AR26's frozen packet, enlarge its budget, repeat its pilot, or
reinterpret its in-flight planner. Read its actual current tasks and any accepted
results/reviews. Reuse the independently reviewed baseline when available. The
ET26 audit can proceed while that baseline is pending; the optional ET26 pilot
must wait for its relevant independently reviewed result or an already accepted
equivalent baseline. Do not invent a completed parent or claim an unavailable
result has been read. Bind dependencies to actual task IDs and exact result
commits when those exist.

The planner must inspect the current and archived method graph for existing
coverage, including summary-collision, operator-change-of-representation,
explicit-cost-minimax, and the prior observer/representation programs listed
in AR26. These are search anchors, not new registered concepts or assumed current
assessments. Pin the actual revisions read. If an existing result settles the
proposed distinction, preserve the source connection and close the duplicate.
Stopped programs remain stopped.

## Representative question and mathematical model

Let `X={0,1}^n` and let `E:X->X` be one synchronous Boolean CA update. Define

```
D(x) = x XOR E(x)
I(d,x) = x XOR d
G(x) = D(E(x)) XOR E(D(x))
Q_G(x) = (D(x), G(x))
Q_F(x) = (D(x), D(E(x)))
C(d,z) = (d, z XOR E(d))
```

`C` is self-inverse and `Q_F=C o Q_G`. This is the native temporal Boolean D,
not the spatial difference operator appearing in other lab methods. The
encodings induce the same global state partition. Consequently, existence of
a deterministic update of the whole observer is the same for both encodings;
when defined, quotient updates are conjugate by C on their attained images.
The lab must not search for different information content or different exact
closure outcomes between these two encodings. Any distinction concerns the
cost or locality of their realization under an explicitly fixed model.

Fix coefficient field F2 for the proposed finite check. Each site i holds its
two-bit pair `Q_i(x)=(d_i,z_i)`, encoded by the four basis vectors of F2^4.
Keep a separate reference factor with distinct basis vector e_x for every
original x. Define the exact relation tensor

```
T_Q = sum_{x in X} e_x^R tensor (tensor_{i=0}^{n-1} e_{Q_i(x)}).
```

The reference factor is frozen **pointwise**: every allowed conversion applies
the identity to R. It supplies no readable data or communication to sites.
The sites may each apply an arbitrary F2-linear map from F2^4 to F2^4.
No additional shared tensors, inter-site messages, postselection branches or
input-dependent choice of maps are free. Test one copy exactly, with no
catalysts, asymptotic conversion, or approximation. Site grouping remains fixed. This is
a zero-inter-site-resource model; it does not make local physical computation
free in a claim about actual implementation cost.

**Proposed elementary lemma, supplied for independent checking:** a product
`id_R tensor (tensor_i A_i)` sends `T_Q` exactly to `T_P` iff for every site i,
`Q_i(x)=Q_i(y)` implies `P_i(x)=P_i(y)` for all x,y. Distinct fixed reference
labels prevent cancellation across different source states. Each source-state
coefficient must become its specified nonzero simple target tensor, so a local
basis vector cannot have two different target labels. Conversely, local
functions define basis-linear maps; choose a fixed target label for unused
source labels. Check both directions separately. The criterion is ordinary
functional dependence in this model, not a new tensor invariant or a theorem
that arbitrary tensors reduce to fiber checks.

If the reference may be transformed, the input correspondence can change. If
sites are merged, joint operations become local. Neither change answers the
fixed-layout question. Equality of flattening ranks alone does not prove a
local conversion; an exact collision witness or explicit maps are decisive.
Failure of the criterion does not imply a spectral-price gap, an asymptotic
lower bound, or a minimum communication cost in a different resource theory.

## Unit 1 — ET26-AUDIT

1. Check the pinned paper's introduction and price calculus against the source
   record. Identify F's direct-sum additivity, tensor-product multiplicativity,
   and local-restriction monotonicity; H is a scaled logarithm, not itself an
   additive direct-sum invariant. Preserve compatibility across auxiliary sites.
   Explain the cut-rank-average failure, shared versus independent labels, and
   the difference between prescribed Euclidean distances and an arbitrary metric.
2. Read the exact formalization scope and cited Lean declarations. The catalogue
   reports finite-dimensional Euclidean constructions over every field; the
   infinite-dimensional Hilbert extension is unformalized there. A conditional
   mean-width lemma is not evidence that all its upstream inputs are unproved.
   Conversely, a catalogue or source-code read is not a compiled proof receipt.
   No full 86-page audit or Lean rebuild is part of this unit.
3. Independently check the three-site controlled-XOR illustration in SOURCE_RECORD
   using the elementary flattening-rank obstruction. Its geometric prices are
   conditional applications of the paper's pricing theorem. Do not attribute
   this particular example to OpenAI or claim it establishes a native-CA gap.
4. Check the fixed-reference lemma above, its quantifiers, and the explicit
   global conversion C. Reuse AR26's accepted global-equivalence/closure result
   when available; do not create duplicate empirical work while waiting.
5. Search for existing functional-dependence and representation-cost coverage.
   Explain whether a finite native-CA distinction remains useful to determine.
   Return a source-to-method table with each item labeled external statement,
   independently checked elementary deduction, analogy, open question, or failed
   transport. An empty method extraction or known-baseline conclusion is valid.

Stop after this source scope, elementary argument, and duplicate check. A
counterexample to the supplied lemma, an invalid tensor encoding, or missing
source hypotheses narrows or rejects the proposed transfer. Preserve the error.
The fixed pilot cannot proceed until this audit has an eligible independent
review of its exact result and approves the stated model without unresolved
changes. A repair to the model requires a new frozen proposal before experiments.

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
