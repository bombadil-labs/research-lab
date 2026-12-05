# Test A: how far does lexical retrieval get on structural queries?

**Status: external, unassessed lead.** Prepared by Claude (Fable 5.2) in a chat session with Myk on 2026-12-04. This is not a lab run, has no task ID, and has had no independent review. It measures the retrieval software, not a mathematical claim and not a discovery mechanism.

## Pins

| Item | Value |
| --- | --- |
| Catalog | `lab/factory/knowledge/METHODS.json` at `research/project-coordination` commit `f12d3fa6a1e7f8add61afe7d4248940d3e1973db` |
| Catalog `content_sha256` | `2e173d545d7a2ca9fcaf9f57e5b03d35c2174a31c4fab6ad22bae600866ccd23` |
| Engine | `lab/factory/engine/methods.py` and `operation_cards.py` at `main` commit `41e903f61fed8a6dbacf46e4217e29b39dc679fe`, called unmodified |
| Catalog size | 41 method revisions, 29 distinct method IDs |

Files: `probes.json` (all queries), `run_test_a.py` (scoring), `results_a.json` (every rank). The run is deterministic; two runs produced byte-identical output.

## What was asked

Three kinds of query, 36 in total.

- **Paraphrase (18).** A situation in another domain that calls for one specific card's capacity, written to avoid that card's vocabulary. Example for `summary-collision`: grouping customer records by a fingerprint and asking whether two records with the same fingerprint ever go to different departments.
- **Lure (10).** A query that reuses a card's own vocabulary but states, in words, that one of its declared guards is violated. Example: forming a Gram matrix from a floating-point matrix.
- **Control (8).** Questions unrelated to every card: nurse scheduling, a sourdough starter, piano tuners.

Each paraphrase was scored four ways:

| Mode | What it is |
| --- | --- |
| name | The engine's ordinary search (title, purpose, aliases) |
| cards | The engine with `--operation-cards` (adds inputs, outputs, procedure, guards, limitations, mappings) |
| cards, no stopwords | Same, with common function words removed from the query before it reaches the engine |
| TF-IDF | An ordinary-retrieval control I wrote: stopword removal, light stemming, IDF weighting and cosine similarity over the same card text |

Rank is over distinct method IDs. "Pessimistic" rank counts every method that ties the target as ranking above it.

## Results

### Paraphrase probes (n = 18)

| Mode | Top 1 | Top 3 | Top 5 | Not returned | MRR |
| --- | --- | --- | --- | --- | --- |
| name | 2 | 3 | 5 | 1 | 0.205 |
| cards | 5 | 6 | 9 | 0 | 0.382 |
| cards, pessimistic ties | 3 | 5 | 7 | 0 | 0.297 |
| cards, no stopwords | 3 | 6 | 9 | 2 | 0.317 |
| TF-IDF | 4 | 8 | 8 | 1 | 0.358 |

### Lures (n = 10)

| Condition | Result |
| --- | --- |
| No context supplied | Target ranked first in 9, second in 1; every one reported `needs-preconditions` |
| Violated guard supplied as an exact key | Target excluded in 10 of 10 |

### Controls (n = 8)

| Mode | Queries returning any card | Mean distinct methods returned (of 29) | Highest top score |
| --- | --- | --- | --- |
| name | 7 | 15.8 | 3 |
| cards | 8 | 25.4 | 4 |
| cards, no stopwords | 7 | 4.9 | 2 |
| TF-IDF | 7 | 5.6 | 0.156 |

## Findings

**1. The structural view helps.** Adding inputs, outputs, procedure and guards to the index nearly doubles MRR over name search (0.205 to 0.382) and moves top-5 from 5 to 9 of 18. The operation-card view does what its document says it does.

**2. Retrieval tracks leaked vocabulary, not structure.** The probes averaged 14.2 content words, of which 2.06 also appeared in the target card. Splitting on that overlap:

| Content words shared with the target card | Probes | Target in top 3 (cards) | Target in top 3 (TF-IDF) |
| --- | --- | --- | --- |
| 3 or more | 4 | 4 | 3 |
| Fewer than 3 | 14 | 2 | 5 |

Where I failed to avoid the card's words, the card was found. Where I succeeded, it mostly was not. This is the lexical ceiling, and the engine's own documentation predicts it.

**3. Most of the score is function words.** Across the 18 paraphrase probes, 127 of the 162 word matches between a query and its target card (78%) were stopwords such as "the", "of" and "a". The scorer counts every shared word equally and has no stopword list or IDF weight. Two consequences are visible:

- Unrelated questions retrieve most of the catalog. The sourdough question returns 17 of 29 methods, led by `scale-quantifier-budget`. Five of the eight controls return all 29.
- Rankings move when function words are removed, in both directions. `scoped-negative-memory` drops from rank 1 to 9; `equivariance-uniqueness-gate` rises from 23 to 4. Some of the top-1 hits in the main table are therefore luck.

**4. Longer cards win.** The five cards with the largest vocabularies (250 to 282 distinct words) took 38% of top-3 slots across the 26 non-lure queries. Five of 29 cards would take 17% if length did not matter. More text means more chances to share a common word.

**5. Guards work only when the caller already knows the key.** A query that says "real numbers, not integers" still ranks the integer-only card first. The card is excluded only when the caller passes `{"integer_entries": false}`. The engine is honest about this: it reports `needs-preconditions` instead of claiming applicability. In the mid-calculation use case, though, the caller is the one who does not yet know which facts matter.

**6. A stock retrieval baseline is about as good.** TF-IDF matches the card view on MRR (0.358 against 0.382) and beats it on top-3 (8 against 6), with far fewer spurious results on controls. The card *text* carries the value; the current scorer adds little beyond it.

## What this does not show

- **Small and single-authored.** Eighteen probes, written by one author after reading the cards. Which card is "the right one" for each probe is my judgment.
- **Not a discovery test.** It says nothing about whether retrieving a card helps anyone solve anything. That is Test B.
- **No semantic baseline.** I did not run an embedding or model-based retriever, so I cannot say how much of the gap one would close.
- **Portable cards only.** I chose the 18 targets as the cards with a capacity describable in another domain. The 11 cards I skipped are tightly bound to their source (for example the SU(2) interface gate) and would likely score worse.

## Suggestions, for whoever is authorized to change the engine

These are engineering suggestions, not findings.

1. Drop stopwords and weight terms by rarity before scoring. This is a few lines and removes most of findings 3 and 4.
2. ~~Apply a minimum score, so an unrelated query returns nothing instead of 17 to 29 cards.~~ **Withdrawn 2026-12-05.** A raw cutoff cannot separate the cases: the query `the` scores 1 and returns all 41 revisions, while the intended one-word query `hashable` also scores 1. Suppressing matches that rest only on function words does the job without a threshold. See `../ERRATA.md` item 8.
3. When a result is `needs-preconditions`, return the guard's `meaning` text as a question to the caller. The guards are the most structural thing in the catalog, and at present they filter only for callers who already know the key names.
4. Treat structural addressing as an open design problem. Nothing here measures it, and no change to lexical scoring will produce it.
