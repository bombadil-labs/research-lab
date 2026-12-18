# Unknown-clock compatibility from timestamp prefixes

This extension retains every compatible constant clock, phase, periodic
binary occupancy and event matching in a supplied finite model. It uses
timestamps and silence up to a cutoff, without a tempo map or supplied
alignment. It is separate from the fixed-meter hard/Gaussian APIs in README.

Brooklyn Rose Ludlow's agenda is to retain all sufficiently explanatory
rhythmic interpretations. The recent subdivision question links timing
precision to complexity. Our finite pattern family and period bounds are
model choices, not a perceptual complexity law or a reconstruction of the
unavailable subdivision image.

## Model and exact criterion

Observe distinct rational times 0 <=t_1<...<t_n<=C in CLOSED [0,C], C > 0, from
one stream. Silence after the last observation counts. Supply rational
0<p_min<=p_max and eps>=0 with 2 eps<p_min, nonnegative integer miss/extra
budgets D/E, and a finite nonempty list of nonzero binary words.

For word w of length L, occupied slots j satisfy w[j mod L]=1.
Unknown p lies in [p_min,p_max], phase phi in [0,Lp], nominal a_j=phi+jp.
Each slot produces one event within [a_j-eps,a_j+eps]. At most D events
produced inside [0,C] may be missing; at most E observations may be extras.
Events outside the window consume neither budget. Jitter choices are independent
constraints, not independent random variables. The spacing assumption
prevents order reversal. No tempo drift or multiple events per slot.

Let I contain occupied slots with eps<=a_j<=C-eps: their ENTIRE jitter
intervals lie inside [0,C]. Compatibility holds exactly when there is a
partial increasing one-to-one matching such that

    |t_i-a_j|<=eps at each match,
    n-number_of_matches<=E,
    number_of_unmatched_slots_in_I<=D.                       (1)

Necessity: each unmatched slot in I requires a missing event. Sufficiency:
assign matches their observed times, delete unmatched slots in I, and place
every other unmatched slot outside[0,C]. The latter is possible whenever
a_j<eps or a_j>C-eps. Disjoint jitter intervals preserve order; unmatched
observations are extras.

When C>=2 eps, equality at either censoring boundary belongs to I.
When C<2 eps, I is empty. An event at0 or C is observed under this CLOSED-window
contract. Different acquisition conventions require a different model.

## Finite algorithm and strict boundaries

Every potentially matched or forced slot index lies in

    -L-ceil(eps/p_min) <= j <= ceil((C+eps)/p_min).

For each word, traverse these occupied slots and branch:

- match one later unused observation, charging skipped observations as extras;
- place the slot outside on the left: phi+jp<eps;
- place it outside on the right: phi+jp>C-eps; or
- charge it as a deletion if the budget permits.

Deleting an exterior slot may overcount cost but is harmless; the exterior
branches also retain every minimally charged explanation. At the end, charge
remaining observations as extras. Every valid matching has a branch, and
every completed feasible branch gives an explanation. Hence the completed
union is exactly the set in(1). Regions/encodings can overlap.

Branches intersect a bounded rational period/phase polygon with closed
matching inequalities and STRICT exterior inequalities. Exact Fraction
clipping computes the closed hull, retaining segments and points.
All strict inequalities remain attached. For a nonempty closed hull, each
strict affine constraint is satisfiable somewhere exactly when some vertex
satisfies it strictly. The average of all distinct vertices therefore
simultaneously tests all strict constraints. If it fails, the branch is
empty. This justifies strict-feasibility handling even in lower dimensions.

Region.vertices describes the CLOSED hull and may include excluded endpoints.
Use region.contains(p,phi); region.witness supplies a feasible rational point.
Matches identify observation/slot indices. charged_deletions is a budget
witness, not an inferred physical set of missed strokes.
Equivalent word/phase encodings remain labeled, not counted as independent votes.
There is no tempo mesh, preferred interpretation or probability.

## API and resource semantics

From this directory or with it on the Python import path:

```python
from fractions import Fraction as F
from latent_clock import compatible_regions

result = compatible_regions(
    [0, 1, 2], F(21, 10), [(1,), (1, 1, 1, 0)],
    period_min=1, period_max=1, epsilon=0,
    missed=0, extras=0, max_nodes=10000,
)
assert result.status == "COMPLETE"
assert {r.pattern_index for r in result.regions if r.contains(1, 0)} == {0, 1}
```

Only int/Fraction inputs; float/bool rejected. Word bits are integer 0 or 1.
Empty observations are valid. The complete input is validated before search.
max_nodes bounds attempted states; an oversized slot-index range returns
INCOMPLETE before allocating it. Returned regions are always sound, but
INCOMPLETE may omit hypotheses. An empty incomplete result proves nothing.
This is not a wall-time, memory or rational bit-size guarantee.
Enumeration/output may grow exponentially; no large-recording speed claim.

## Evidence and ambiguity control

From the repository root:

```text
python -B -m unittest discover -s contributions/brooklyn/metric-refitting -p "test_*.py" -v
```

All 28 test methods pass: 17 existing and 11 new. New tests cover censoring
equalities, empty/short windows, zero-jitter endpoints, missing/extra budgets,
retained aliases, isolated clock p=7/11, degenerate strict feasibility,
resource stops and invalid inputs.

A separately written generative oracle enumerates each slot as an observed
timestamp, an event outside the window, or an inside event then deleted.
It does not call the solver's matching/polygon code. Agreement holds at 254
specified rational parameter cases over five observation/budget configurations
and three words; the oracle also validates every returned region's witness
in those configurations. These finite checks supplement the written argument,
not an exhaustive continuum check. Both implementations have the same author;
separate code is not independent review.

The example above has two unchanged repeat patterns explaining (0,1,2)
through C=2.1. Word (1) next produces an event at 3; word (1,1,1,0) at 4.
Any common causal point forecast has worst absolute error at least 1/2 over
these two hypotheses. Clock estimation alone does not recover future occupancy.

## Limits, attribution and requested check

This API computes prefix compatibility. The separate extension
[NEXT-EVENT-PREDICTION.md](NEXT-EVENT-PREDICTION.md) now implements future
prediction sets with consistent matching histories, unresolved boundary slots
and explicit future miss rules; future extras are excluded. Incremental
cross-cutoff tracking remains unimplemented. Arbitrary future extras destroy
informative earliest-observed-event bounds.
No recording, listening, calibration, physical timing, full grammar or
open-conjecture result is claimed.

Nolan Koblischke's [December 8 Anthropic account](https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data)
motivated injected controls and later withheld prediction. This is an
evaluation-method analogy; astronomical dynamics supplies no rhythm theorem.
The algorithm is elementary exact feasibility, not a consequence of a recent
AI mathematics announcement or a novelty claim.

Brooklyn supplied the agenda. In source session
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, /root formulated/author-checked the
model and criterion, implemented the solver and generative controls, and
prepared this extension. Earlier contributor/check scopes remain in README
and GAUSSIAN-COMPATIBILITY and do not cover this extension.
No independent preparation review, lab assessment or formal build was obtained.
Requested lab check: model fidelity, censoring equalities, branch completeness,
strict polygon feasibility, degeneracies and sound INCOMPLETE semantics.
