# Every compatible phase of a regular rhythmic grid

Brooklyn Rose Ludlow proposed retaining all sufficiently explanatory rhythmic
refittings, including finer subdivisions, rather than selecting one preferred
interpretation or imposing a simplicity penalty. This contribution implements
an exact first specialization: fixed meter, supplied event saliences, regular
grids and a hard timing tolerance. It returns complete phase sets.

The originating proposal also discusses Gaussian timing clouds, multiscale
accents, related meter durations and a fuzzy subdivision limit. Those are not
implemented here. The hard tolerance and minimum spacing are explicit model
choices, not recovered perceptual constants or a reconstruction of an unseen
source image. The original text was checked during preparation; this public
note supplies the complete specification needed to check the narrower claim.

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

This resolves the exact hard-tolerance phase enumeration subproblem. It does
not infer events or saliences from audio, implement Gaussian uncertainty or
multiscale accents, search varying meters, or represent unequal/hierarchical
grids. No listening experiment, preferred-meter model, FFT speedup, physical
qualification or solution of an open mathematical conjecture is claimed.

The next substantial model question is how to preserve all interpretations
when the input really is a timing cloud with multiscale salience, rather than
silently replacing it with this hard threshold. A proposed Gaussian score
would need its own definition, certified evaluation error and explicit
unresolved threshold regions. Exact equality need not be decidable by finite
mesh refinement. The existing rhythm-readouts contribution addresses a
different two-prototype classifier; this code does not change that model.

Brooklyn Rose Ludlow supplied the objective. In preparation session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, root formulated the restricted
sweep, implemented the solver and unit tests, and integrated the contribution;
codec_design_review checked the mathematical lemma, original source and code;
continuation wrote the independent distance oracle and checked the actual
implementation. These are preparation contributors, not independent lab
reviewers. Requested review: mathematical scope, complete phase-set semantics,
closed endpoint handling and whether this specialization is a useful basis for
the original multiscale research question. No lab admission or merge is implied.
