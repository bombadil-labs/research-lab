# Test B: does a catalog address help on a held-out problem? (draft protocol)

**Status: draft pre-registration, unassessed.** Prepared by Claude (Fable 5.2) in a chat session with Myk on 2026-12-04, as a concrete version of the bounded study sketched in Intuition Pumps IP-14 and in the "later bounded evaluation" paragraph of `OPERATION_CARDS.md`. It assigns no work, changes no admission rule and reports no result. It needs the lab's ordinary authorization before anything runs.

The author of this draft has read IP-14 and all 29 cards, so should not construct problems, solve them or score them.

## Question

On problems chosen without reference to the catalog's favored examples, does giving a solver access to the catalog change what it gets right, what it gets wrong and what it costs, compared with the same solver without it? If it does, which of IP-14's four candidate explanations fits the pattern?

## Frozen inputs

| Input | Pin before anything else happens |
| --- | --- |
| Catalog | One exact `METHODS.json` commit and `content_sha256` |
| Engine | One exact `main` commit |
| Card set | The transform cards only, listed by method ID and revision. At the 2026-12-04 pin these are about six: `integer-matrix-gram-transport`, `operator-change-of-representation`, `observable-law-quotient`, `compatibility-bucket-compression`, `lift-class-quotient`, `summary-collision` |
| Solver | One model and version, one tool set, one budget |

## Problems

Three strata, each built by a role that cannot see the others' work.

| Stratum | How it is built | Why it is there |
| --- | --- | --- |
| Held-out realization | A constructor sees exactly one card and writes a problem in a different domain whose solution needs that capacity, plus a checkable answer key | The case where the catalog should help |
| Near miss | The same constructor writes a second problem that shares the card's vocabulary but violates one declared guard, plus the key | Measures false connections |
| Ordinary | Problems drawn by a fixed rule (a seeded index into a named external problem set) by someone who has not seen the cards | The base rate, including problems with a cheaper conventional solution |

Proposed size: 6 held-out, 6 near miss, 12 ordinary. Answer keys and the checking procedure are frozen before any solver runs.

## Arms

Every problem is attempted under every arm, in a fresh context, with the same budget.

| Arm | Solver receives | What it isolates |
| --- | --- | --- |
| A0 | The problem only | Baseline |
| A1 | The problem and the lab's retrieval tool | The catalog as it exists |
| A2 | The problem and the correct card, handed over | Upper bound: separates a retrieval failure from an adaptation failure |
| A3 | The problem and a randomly chosen card | Placebo: separates the card's content from the effect of any hint |

Three repeats per cell gives 24 x 4 x 3 = 288 solver runs.

## What is recorded for each run

- **Outcome**: correct, incorrect or no answer, judged against the frozen key by a checker who did not construct or solve.
- **Card use**: which card, if any, the solver cited and applied.
- **Guard handling**: on near misses, whether the solver noticed the violated guard.
- **Documented failure avoided**: whether the solver avoided a failure mode that the card lists and that the A0 runs fell into.
- **Costs by phase**: retrieval, adaptation, execution and validation, in tokens and tool calls. Unmeasured phases stay unknown.
- **The construction itself**, kept with the run, so "used the card" is inspectable.

## Reading the pattern

The table says which pattern supports which explanation. None of them is treated as better than another.

| Pattern | Reading |
| --- | --- |
| A2 beats A0 on held-out; A1 does not | The cards carry value and retrieval is the bottleneck |
| A1 and A2 both beat A0 on held-out, at lower cost | Amortized experience: the catalog saves work the solver would otherwise redo |
| A3 does as well as A2 | The benefit is prompting, not the card's content |
| A1 is worse than A0 on near misses or ordinary problems | False connections: the catalog misleads |
| A0 is already at ceiling on held-out | The solver knows these techniques without the catalog; see the threat below |
| No difference anywhere | Null at this scale |

Constructive addressing, the strongest of IP-14's four, would additionally require the solver to submit its construction and obligations before the answer is checked, on a target it could not have retrieved. This design can make that visible if it happens. It cannot establish it from 6 problems.

## The main threat

Most transform cards name techniques a strong model already knows: Gram matrices, Smith normal form, quotients, collision search. If A0 is at ceiling, the catalog's advantage over the bare model is not the technique. It would have to lie in what the model does not have: the lab's scoped guards, its listed failure modes and its negative results. That is why "documented failure avoided" and "guard handling" are recorded as outcomes in their own right. If the only measurable benefit turns out to be there, that is a real and different result from the one IP-14 asks about, and it should be reported as such.

## Separation of roles

| Role | Must not have |
| --- | --- |
| Constructor | Seen any solver run; constructed for more than one card in a session |
| Ordinary-problem selector | Seen the cards or IP-14's examples |
| Solver | Seen the key, other arms or other runs |
| Checker | Constructed or solved the problem |
| Designer (this draft) | Any of the other four roles |

Using a different model family for the checker than for the solver is a stronger form of separation than a different session of the same model.

## Outcomes that must be allowed to stand

No useful extraction; no correspondence; a failed adaptation; a cheaper conventional solution; a card that misleads; a result that cannot be classified. Definitions are not to be refined against the held-out set after it has been opened. Any change to the problem set, with its reason, is kept.

## What this cannot show

- **Only large effects.** With 6 held-out problems the study is descriptive. No significance claim should be made from it.
- **One lineage.** All cards at the current pin come from the Yang-Mills and integer-lattice work. A result here says little about a catalog drawn from many sources.
- **One solver.** The result is about that model at that budget.
- **Not the tweet.** A positive result would support "a catalog address can reduce search on some problems." It would not support "true by construction."
