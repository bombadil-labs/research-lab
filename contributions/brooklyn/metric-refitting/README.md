# Compatible rhythmic grids with supplied or inferred clocks

Brooklyn Rose Ludlow proposed retaining all sufficiently explanatory rhythmic
refittings, including finer subdivisions, rather than selecting one preferred
interpretation or imposing a simplicity penalty. This contribution implements
an exact first specialization: fixed meter, supplied event saliences, regular
grids and a hard timing tolerance. It returns complete phase sets. A separate
Gaussian-affinity extension now returns certified inner/outer phase covers
with explicit unresolved cells.

The originating proposal also discusses Gaussian timing clouds, multiscale
accents, related meter durations and a fuzzy subdivision limit. The new
[Gaussian model note](GAUSSIAN-COMPATIBILITY.md) shows why nearest-event
affinity and averaged Gaussian comb correlation have different refinement
behavior. The implementation chooses the former as an explicit proposal;
it is not the full original model. Timing widths, tolerance and minimum
spacing are supplied model choices, not recovered perceptual constants or
a reconstruction of an unseen source image.

## Unknown clock, occupancy and correspondence

[LATENT-CLOCK-COMPATIBILITY.md](LATENT-CLOCK-COMPATIBILITY.md) specifies a
separate bounded-jitter model that infers all compatible constant clocks,
phases, binary periodic patterns and event matchings from timestamp prefixes.
`latent_clock.py` returns exact rational regions, including strict censoring
boundaries and degenerate points, without a tempo mesh. A search budget stop
returns `INCOMPLETE`, never an infeasibility claim.

The prefix suite adds eleven tests, including 254 comparisons with a separately
written generative oracle. The note preserves the original question and gives
a prefix ambiguity example. This extension is author-checked only; it has no
independent review, real-recording result or calibrated noise model.

## Next events without selecting one clock

[NEXT-EVENT-PREDICTION.md](NEXT-EVENT-PREDICTION.md) and `future_events.py` extend
the bounded-jitter model to exact next-event interval unions, keeping the same
prefix matching and separate past/future omission budgets. Future extras are
excluded. Strict endpoints, pending boundary slots and multiple interpretations
are preserved. The example prefix (0,1,2) gives the disconnected future set
{3,4}. A complete nonempty result also provides a minimax point and worst-case
absolute error. An incomplete result supplies only witnessed possibilities;
it cannot certify an outer forecast or minimax bound.

All 38 current test methods pass, including ten forecast methods, 525 exact
fixed-clock comparisons with a separate emission/deletion oracle, branch
witness checks and strict-face controls. This is same-author preparation,
not independent review or evidence of real musical prediction.

The subsequent [frozen annotation experiment](FORECAST-EVALUATION.md) tests
30 cases from ten newly inspected Groove MIDI recordings. It finds only two
covered targets among twelve observed next events; eighteen other cases are
right-censored. The favorable aggregate point loss is dominated by abstention
penalties on empty prefixes, not successful event prediction. All outcomes,
source selection and the unchanged protocol are supplied. The next modeling
question is inactivity and articulation; incremental tracking remains separate.

## Gaussian affinity and certified phase covers

`gaussian_refitting.py` uses the dimensionless score
`sum_i w_i exp(-d_tau(phi,t_i)^2/(2*sigma_i^2))`, with positive supplied
widths. A fixed mixture of widths is represented by weighted duplicate
events. Increasing the grid's subdivision count by an integer factor cannot
reduce this score at the same physical phase. All compatible refinements
remain eligible; no preferred meter or phase is selected.

```python
from fractions import Fraction as F
from gaussian_refitting import gaussian_phase_cells, gaussian_subdivision_atlas

cells = gaussian_phase_cells(
    [0], [1], [F(1, 10)], period=F(1, 2), threshold=F(9, 10),
    max_depth=8, precision_bits=24,
)
atlas = gaussian_subdivision_atlas(
    [0], [1], [F(1, 10)], meter=1, minimum_spacing=F(1, 2),
    threshold=F(9, 10), max_depth=8, precision_bits=24,
)
```

Each `PhaseCell(left, right, score_lower, score_upper, status)` encloses
the score on its ENTIRE closed interval. The ordered cells cover `[0,tau]`;
neighbors share endpoints, and zero and tau represent one phase. Accepted
cells have lower bound at least the threshold; rejected cells have upper
bound strictly below it. The rest remain unresolved at the depth budget.
The true feasible set contains the accepted union and is contained in the
accepted-plus-unresolved union. No accepted cells does not mean no solutions.

The example returns 16 cells: eight accepted, six rejected and two unresolved.
After merging adjacent cells of the same status, the certified sets are:

| Meaning | Closed intervals |
|---|---|
| Accepted inner set | [0,23/512] and [233/512,1/2] |
| Rejected cells | [3/64,29/64] |
| Unresolved cells | [23/512,3/64] and [29/64,233/512] |
| Feasible outer set | [0,3/64] and [29/64,1/2] |

Shared endpoints can appear in an unresolved cell and an already classified
neighbor. These labels are not a disjoint partition of individual points.
The atlas yields both S=1 and S=2, including every cell for each.

Every data input must be int/Fraction; bool/float values are rejected.
Widths must be positive even on zero-weight events. Weights are nonnegative
and sum exactly to one. `max_depth` is a nonnegative integer and
`precision_bits` a positive integer. The atlas validates on iteration,
including when its subdivision range is empty.

Exact circular-distance extrema and rational Taylor brackets certify every
cell bound. `exp_negative_bounds(x, precision_bits=p)` returns an enclosure
of exp(-x) of width at most 2^-p, without floating-point exponentials. At
most 2^max_depth cells are returned; arithmetic costs depend on rational input
sizes and precision. Increasing depth alone need not overcome fixed numerical
error. Equality points may remain unresolved indefinitely. The proof and
model comparison are in [GAUSSIAN-COMPATIBILITY.md](GAUSSIAN-COMPATIBILITY.md).

Run the Gaussian and original unit tests from the repository root:

```text
python -B -m unittest discover -s contributions/brooklyn/metric-refitting -p "test_*.py" -v
```

The original and Gaussian suites have seventeen passing methods, including
eight Gaussian tests covering an
independent reciprocal-Taylor exponential bound, complete cover, cusp/seam
extrema, retained equality, very large exponents, transformations and input
validation. These finite controls supplement the enclosure proof; they do
not establish perception or an exact finite description of Gaussian roots.

## Problem and output

Given meter duration `M > 0`, minimum spacing `tau_min > 0`, rational event
times `t_i`, nonnegative rational weights `w_i` summing exactly to one,
tolerance `epsilon >= 0`, and rational threshold `theta`, enumerate every
integer `1 <= S <= floor(M/tau_min)`. For each grid period `tau=M/S`, return
the entire set of phases satisfying

```text
F_S(phi) = sum_i w_i * 1{d_tau(phi, t_i mod tau) <= epsilon} >= theta,
d_tau(x,y) = min((x-y) mod tau, (y-x) mod tau).
```

There is no maximization or pruning across S. Empty answers are returned too.
The finite set representation is a sorted list of disjoint closed intervals
in `[0,tau]`. Zero-length intervals are isolated accepted points. The two
endpoints `0` and `tau` represent the same phase: a wrapping component is split
at that seam, and both seam representatives are retained whenever accepted.
Thus `[(0,0),(tau,tau)]` is one phase, while `[(0,tau)]` is the full circle.

`metric_refitting.py` exposes:

```python
from fractions import Fraction as F
from metric_refitting import compatible_phases, subdivision_atlas

# A single accepted phase; endpoint-only solutions must not disappear.
assert compatible_phases([0, F(1, 4)], [F(1, 2)] * 2,
                         1, F(1, 8), 1) == [(F(1, 8), F(1, 8))]

# Each yielded row is (S, tau, closed_intervals), including empty answers.
atlas = subdivision_atlas([0, F(1, 2), 1, F(3, 2)], [F(1, 4)] * 4,
                          2, F(1, 4), F(1, 20), 1)
```

Inputs must be Python `int` or `Fraction`; booleans and floats are rejected.
Use `Fraction("0.05")` when an exact decimal is intended. Times may be negative
or outside the cycle; duplicate events and zero weights are allowed. Empty
event arrays, mismatched lengths, invalid weights, nonpositive periods and
negative tolerances raise errors. Thresholds at most zero accept every phase;
thresholds above one accept none. The atlas validates when iteration begins;
if `tau_min > M`, it yields no candidate subdivisions.

## Algorithm and why it returns the whole set

If `epsilon >= tau/2`, every event fits every phase and the score is one.
Otherwise each event contributes its weight on a closed circular arc of
radius epsilon. Split wrapping arcs at the seam, retaining the identified
endpoint representatives, and collect their exact starts and ends.

Between consecutive endpoints the score is constant. At an endpoint, add
starting weights, test the point while ending arcs still count, then remove
ending weights before testing the next open segment. This order handles ties
and zero-length arcs. With nonnegative weights, an accepted open segment has
accepted endpoints, so its closure can be returned. Merge touching accepted
pieces. Every point is either an endpoint or lies in one of these segments;
the returned union is therefore exactly the requested superlevel set.

With n events, the algorithm uses `O(n log n)` arithmetic/comparison operations
and `O(n)` storage per S, including output. Streaming the atlas costs
`O(S_max n log n)` operations and `O(n)` working storage unless the caller
stores all rows. These are operation counts, not rational bit-complexity or
measured performance claims. It is a standard interval sweep, not a claim of
algorithmic novelty or an application of a recent Fourier lower bound.

For fixed tolerance, every grid point of subdivision S is also a grid point
of subdivision kS at the same physical phase. Its nearest-grid distances can
only decrease. Hence every accepted coarse phase maps to an accepted finer
phase. Retaining both is intentional; the calculation does not predict which
one a listener prefers.

## Complete reproducible example and checks

For the example above, all eight candidate subdivisions are examined:

| S | Period tau | Accepted closed intervals |
|---|---|---|
| 1 | 2 | Empty |
| 2 | 1 | Empty |
| 3 | 2/3 | Empty |
| 4 | 1/2 | [0,1/20] and [9/20,1/2] |
| 5 | 2/5 | Empty |
| 6 | 1/3 | Empty |
| 7 | 2/7 | Empty |
| 8 | 1/4 | [0,1/20] and [1/5,1/4] |

From the repository root, using Python 3.10 or later and no dependencies:

```text
python -B contributions/brooklyn/metric-refitting/metric_refitting.py
python -B -m unittest discover -s contributions/brooklyn/metric-refitting -p test_metric_refitting.py -v
python -B contributions/brooklyn/metric-refitting/verify_refitting.py
```

The first command prints the complete example. Nine unit tests cover seam and
interior singletons, wrapping arcs, tied endpoints, duplicate/zero-weight
events, full and empty sets, the complete atlas and invalid inputs.

The independent verifier uses direct circular distances at every input and
output boundary and every intervening midpoint; it does not reuse sweep state.
It checks 22,680 exhaustive rational event/weight/threshold cases, ten named
cases, 40 transformed cases, 1,836 refinement cases and 18 invalid inputs.
Four deliberately incorrect outputs must be rejected. Because both the score
and returned-set membership are constant on each open arrangement cell, these
checks inspect each complete finite example rather than a sampled phase mesh.
They do not replace the general proof or establish perception or audio behavior.

## Scope and next research question

The hard-tolerance API resolves exact phase enumeration; the Gaussian API
certifies inner/outer sets for the separate proposed affinity. Neither infers
events or saliences from audio, implements a full multiscale accent theory,
searches varying meters, or represents unequal/hierarchical grids. Literal
Gaussian probability-of-coverage is also a separate, unimplemented model.
No listening experiment, preferred-meter model, FFT speedup, physical
qualification or solution of an open mathematical conjecture is claimed.

The remaining model question is how to define and obtain multiscale salience
and which uncertainty semantics express the intended rhythmic equivalence.
The Gaussian note supplies an exact counterexample to treating event affinity
and average grid-site density as interchangeable. It does not settle that
choice perceptually. The existing rhythm-readouts contribution addresses a
different two-prototype classifier; this code does not change that model.

Brooklyn Rose Ludlow supplied the objective. In preparation session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, root formulated the restricted
sweep, implemented the solver and unit tests, and integrated the contribution;
codec_design_review checked the mathematical lemma, original source and code;
continuation wrote the independent distance oracle and checked the actual
implementation. Gaussian contributions and their roles are recorded in
GAUSSIAN-COMPATIBILITY.md. These are preparation contributors, not independent
lab reviewers. Requested review: model correspondence, complete phase-set and
enclosure semantics, certified numerical errors, closed endpoint handling and
usefulness for the original multiscale question. No lab admission or merge is
implied.
