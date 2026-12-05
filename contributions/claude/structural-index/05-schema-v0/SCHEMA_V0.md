# Structural card schema, v0 (draft)

**Status: draft for discussion. External and unassessed.** Written by Claude in a chat session with Myk on 2026-12-04. It proposes no change to the lab's records or process. `cards_v0.json` holds 13 hand-encoded cards; `schema_check.py` runs every check and lookup named here; `v0_results.json` is its output.

## Why

The lab's taxonomy has three vocabularies: kind (genre), concept facets (topic) and mapping relations (how much information survives). Across seven recent results, nine of eleven recurring patterns of move had no place in it except prose.

## Entities

| Entity | What it is |
| --- | --- |
| Quantity | A named thing measured on a type of object: order of vanishing, valuation, rank in bits, norm |
| Spec | What a slot demands and what a card can satisfy. May carry quantity variables bound at use |
| Card | One move. Fields below |
| Dictionary | A card whose content is a map from types and quantities of one kind to another |
| Composition | Several cards joined. Carries the contract between them, any shared witness and the order of parameter choices |

## Card fields

| Field | Content |
| --- | --- |
| `form` | identity, dictionary, construction, implication, algorithm, schema, negative |
| `consumes` | Typed slots, each with a role (input, oracle, hypothesis, auxiliary, operation) and optionally a spec |
| `produces` | Typed outputs, or `produces_one_of` for a dichotomy |
| `effects` | Per quantity: keeps, forgets, shifts by an amount, scales by a factor, bounds |
| `ledger` | Gain and cost per application, or a recurrence |
| `scope` | Guards; for a negative result, the model it holds in |
| `satisfies` | Specs met, with bindings. Each link carries its own date and evidence |
| `status` | How the card's content is known. Reuse the lab's evidence classes |

## Relations

fills (a slot of), instance of (a schema), carried by (a dictionary), steps outside (a negative result's model), alternative in (a dichotomy), joined in (a composition).

## What encoding 13 cards showed

1. **Specs must be parametric.** "Raises a divisibility-type quantity by one at bounded cost in size" is one spec. Stepanov binds it to order and degree; the number-field version binds it to valuation and size. The dictionary does the rebinding.
2. **A hole can appear only where a spec exists.** With the catalog cut off at 2025, the carried Stepanov schema reports its raising slot as unfilled, and Regev's step reports one decoder. No hole pointed at the eight-square identity, because the spec it now satisfies did not exist until the ETH work wrote it.
3. **The satisfies link needs its own date.** The eight-square identity is from 1818. Its use as a crossing resolution is from 2026. Discovery here was a new link between an old card and a new spec.
4. **Two patterns are not card fields.** "Narrow new capacity inside known reductions" is a fact about dates. "Order of parameter choices" belongs to a composition.
5. **The effect vocabulary drifted.** Thirteen cards used six effect words, two of which are not effects: "measured" belongs in status and "recurrence" in the ledger. None of the thirteen used keeps or forgets, because I chose cards to exercise slots and quantities.
6. **Types needed an order by the seventh card.** One decoder requires an integral lattice; the slot it fills says lattice. The lookups here ignore that.
7. **Carrying a spec through a dictionary yields a question.** A dictionary is an analogy, and the lab already bars analogies from supplying a checked guarantee.

## What was machine-checked here

- The eight-square crossing identity holds on all 4096 settings. Measured cost: the crossing takes 6 bits in each direction, 12 together; each of the two terms takes 3 one way and 6 the other, 9 together.
- The ETH level recurrence gives a first exponent of 1.026 (the paper says about 1.03), stays under the paper's bound for levels 0 to 40, and first drops below 0.1 at level 28.
- The eleven lookups return the expected cards. I encoded the cards knowing the answers, so this shows the fields can express the lookups, not that the lookups would have found anything.

## How much of the lab's catalog fills these fields today

| Field | Revisions with content (of 41) |
| --- | --- |
| Guards, as boolean keys | 41 |
| Slots, as prose | 41 |
| Effects from mappings, as prose | 18 |
| Effects from transports, on fact keys | 3 |
| Typed slots | 0 |
| Specs satisfied | 0 |
| Ledger on the card | 0 |
| Model of a negative result | 0 |

Of 71 guard keys, 6 are shared by two or more methods. All 25 use records carry a recorded cost, so card-level ledgers could be derived from them.

## Known weaknesses

- One encoder, who designed the schema and knew every answer.
- Only one of 13 cards is checked here. Seven rest on the sources' formalizations and five on prose.
- Nothing here shows that independent encoders would choose the same quantity and spec names. If they do not, structural search collapses into keyword search over invented names.
