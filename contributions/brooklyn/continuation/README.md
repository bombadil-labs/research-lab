# Completed records and continuing memory

This external contribution supplies one finite example: a summary can preserve
all likelihood information about a completed experiment while losing the state
needed to continue it. Counts and signed sums retain the source information in
a persistent-axis measurement record; they can omit its last axis. Retaining
that axis repairs the specified passive continuation.

This is an unassessed import proposal, not an admitted lab result. Please review
the argument, reproduction, provenance and contributor mapping, then decide
whether to preserve it as an example associated with the existing
`summary-collision` method. No new registered method, task or graph entry is
asserted. The proposed storage path is open to integration review.

## Origin and attribution

The committed handoff excerpt says, **“Completed records and continuing memory
differ.”** It and the replication excerpts in `sources/` are directly inspectable
evidence in this PR. [SOURCE_MANIFEST.json](SOURCE_MANIFEST.json) records their
byte hashes and the contributor's declarations of original local paths, line
ranges and whole-file hashes.

The full originals are not committed or otherwise made available to lab
reviewers by this packet. Their existence, hashes and the correspondence of
the excerpts to those originals are contributor-reported provenance, not
independently verified by reviewers. Hashing the included excerpts verifies
their bytes only; it does not establish that correspondence or endorse the
historical claims. The same boundary applies to the selected catalogue entry.

The retrospective catalogue's BIP099 seed says, **“A compressed record can be
sufficient for what happened while omitting the state needed to continue.”**
This is the retrospective agent's formulation, not a recovered direct quotation
from Brooklyn. The mathematical presentation and verifier below are a fresh
Codex reconstruction of that bounded example.

- Brooklyn Rose Ludlow directed the originating research program and requested
  this contribution.
- The source catalogue credits research agents with the model's formalization
  and a historical director with its audit. Their individual identities are not
  established by these source files; do not silently attribute their derivations
  to the importing assistant or invent worker IDs.
- Codex `/root/continuation` prepared this packet and verifier; Codex `/root`
  coordinates the import. Both are qualified by source session
  `01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, with contributor IDs
  `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:/root/continuation` and
  `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:/root`, respectively. These are
  contributors, not independent reviewers of their own reconstruction.
- The original cloud source named by BIP099 differs in filename from the local
  handoff recovered here. The manifest preserves that distinction rather than
  claiming the two files are byte-identical.

This identity mapping is a contributor declaration for this import, not lab
registration or authentication. Maintainers must register the applicable
review exclusions; adding these labels does not update review-eligibility
records. Unknown historical contributor identities remain unknown.

## Exact model and question

At each step a fresh source qubit with fixed Bloch vector `r` is measured along
an axis `A_t` in `{0,1,2}`. The initial axis is uniform, and its Markov kernel is

```text
K_eta(a,b) = eta * 1[a=b] + (1-eta)/3,  0 <= eta <= 1.
Pr(B_t=b | A_t=a, r) = (1 + b*r_a)/2,  b in {-1,+1}.
```

**Eta is known and fixed; r is the unknown source parameter.** The source is
fresh at each measurement; outcomes are conditionally independent given axes.
Axes evolve independently of the source and outcomes. A record is the ordered
history `h=((A_1,...,A_N),(B_1,...,B_N))`. Let `n_a` count occurrences of axis
`a`, and let `S_a` sum the outcomes on that axis. The candidate summary is
`T(h)=(n,S)`.

Its probability factors as

```text
Pr_r(h) = Q_eta(A_1,...,A_N) * L_r(n,S)
Q_eta = (1/3) * product_{t=1}^{N-1} K_eta(A_t,A_{t+1})
L_r = product_a ((1+r_a)/2)^((n_a+S_a)/2)
                    * ((1-r_a)/2)^((n_a-S_a)/2).
```

Thus the conditional distribution of an admissible history given its summary
is `Q_eta(h) / sum_{g:T(g)=T(h)} Q_eta(g)`, independent of `r` wherever the
summary has positive probability. This gives a source-independent recovery
kernel for the completed record. It is a written factorization argument for
this declared model, with finite checks below; no formal proof checker was run.

**Sufficiency does not mean equal probabilities for histories with the same
summary.** For example, all-positive axis sequences `(0,0,1)` and `(0,1,0)` have
the same summary, but their probability ratio is 4 at `eta=1/2`. Their different
Markov weights are source-independent. If eta were also unknown, the stated
sufficiency argument would not apply to that enlarged parameter family.

## A continuation witness and its repair

Take all-positive histories with axes `(0,1)` and `(1,0)` at `eta=1/2`. Their
summaries agree, but their next-axis distributions are respectively

```text
(1/6, 2/3, 1/6) and (2/3, 1/6, 1/6).
```

Their total-variation distance is `1/2`. Any prediction based solely on the
shared summary must incur error at least `1/4` on one history, by the triangle
inequality. The midpoint distribution attains that radius.

For fixed `r`, this TV distance also equals that between the joint next
`(axis,outcome)` laws. Writing the common conditional outcome law as
`e_r(b|a)=(1+b*r_a)/2`, their distance is
`(1/2)*sum_{a,b}|p(a)-q(a)|*e_r(b|a) = (1/2)*sum_a|p(a)-q(a)|`, since the
conditional probabilities sum to one. This equality retains the axis in the
readout and uses the same source state in both laws; it need not hold after
discarding the axis or changing the source between laws.

Adding the terminal axis to `(n,S)` repairs the one-step transition: the next
record law is `K_eta(A_N,a)*(1+b*r_a)/2`. Updating the counts, signed sums and
terminal axis after that record repeats the same passive mechanism. This is
parameterwise preservation, not an estimator that magically knows unknown `r`.
It does not assert closure under arbitrary interventions or changed dynamics.

For the finite checked horizons, the worst summary fiber has two possible
terminal axes at `N=2` and three at `N=3` for interior persistence. Averaging
the candidate axis laws gives radii `eta/2` and `2*eta/3`. The two-law triangle
bound and, for three axes, the fact that some coordinate of any center is at
most `1/3`, give matching lower bounds. At `eta=1`, only constant-axis histories
have positive probability, so counts already reveal the last axis and the
radius is zero. At `N=1` or `eta=0` it is also zero.

## Reproduce

From the repository root, using Python 3.10 or newer without optimization:

```sh
python contributions/brooklyn/continuation/verify.py
```

The standard-library verifier enumerates all supported axis/outcome histories
for `N=1,2,3` and `eta=0,1/2,1`. It uses exact fractions throughout. It checks
normalization, likelihood factorization, source-independent recovery at two
strictly interior Bloch vectors, terminal-axis one-step repair, the stated
minimax bounds, and the unequal-history-probability control. It compares the
result to [expected.json](expected.json) and verifies the included source
hashes. [RUN.json](RUN.json) records the actual preparation-time execution.
The positive-history counts are 6 at `N=1`; at `N=2` they are 36, 36, 12;
at `N=3` they are 216, 216, 24, ordered by eta.

## Limits and possible connections

This illustrates a failure of a summary to preserve a new target, not a novel
general sufficiency theorem. Its contribution to the lab is a specific
probabilistic example, explicit recovery map and boundary cases. It connects
to summary collisions, retained memory, and continuation adequacy. No inverse
for a generally lossy map follows.

The new executable evidence covers only the finite horizons and source values
listed above. The written factorization and update argument explain the model
beyond those cases, but the original full research archive, arbitrary-horizon
claims, divergence comparisons, physics interpretations and novelty have not
been revalidated. No comparison of agent efficacy or computational speedup was
performed. The historical replication report is source-reported evidence;
this import's execution is separately recorded and awaits lab review.
