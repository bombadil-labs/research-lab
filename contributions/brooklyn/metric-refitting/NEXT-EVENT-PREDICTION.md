# Exact next-event sets with ambiguous rhythm clocks

Brooklyn Rose Ludlow's objective is to preserve all sufficiently explanatory
rhythmic interpretations. Prefix compatibility need not imply a unique future:
events (0,1,2) through time 2.1 fit both the every-pulse pattern and repeating
(1,1,1,0), whose next events are 3 and 4. This extension computes that entire
forecast set while retaining one consistent prefix/future history.

## Model and claim

Use the constant-clock model in [LATENT-CLOCK-COMPATIBILITY.md](LATENT-CLOCK-COMPATIBILITY.md):
one ordered rational timestamp stream in CLOSED [0,C], a supplied finite
family of nonzero periodic binary words w, p in [p_min,p_max], phase phi in
[0,Lp] for word length L, and independent bounded jitter choices eps with
2eps<p_min. Occupied slot i emits one event in

    I_i=[l_i,u_i]=[phi+ip-eps, phi+ip+eps].

At most D_p prefix events may be missing and at most E_p prefix observations
may be extras. Supply a separate nonnegative future miss budget D_f. There
are NO future extras. Predict the first observed event tau STRICTLY after C.
No probabilistic independence is assumed: jitter choices are free within
their intervals. The clock and word remain unchanged into the future.

`forecast_events` returns a labeled finite union of exact rational intervals,
including open endpoints, if status is COMPLETE. Every point in the union
is realized by a whole history satisfying the model, and every possible
first future event is included. Parameter regions and matching/omission labels
are retained for inspection. Aliases and overlapping branches are not votes.

## Same-history criterion

Fix p,phi,w and a valid increasing partial matching M from prefix observations
to slots. Require at most E_p unmatched observations. A candidate occupied
slot j must be unmatched, follow every matched slot, and have tau in
I_j intersect (C,infinity). For every earlier unmatched occupied slot i<j:

| Interval | Required disposition |
| --- | --- |
| l_i<0 | Can be placed before 0 for free |
| l_i>=0 and u_i<=C | Compulsory prefix omission; count P |
| l_i>C | Compulsory future omission; count F |
| 0<=l_i<=C<u_i | Omission can belong to either side; count B |

The exact additional condition is

    P<=D_p, F<=D_f, P+F+B<=D_p+D_f.

Equivalently allocate b of the B flexible events to the prefix, with
0<=b<=B, P+b<=D_p and F+B-b<=D_f. All counts and budgets are integers.
The spacing condition makes intervals disjoint and ordered; in particular
at most one interval can straddle C, though the allocation formula is general.

Necessity: each earlier unobserved slot must occur before 0 or be omitted.
Otherwise it creates an unmatched prefix observation or a future observation
before tau. Counting compulsory and flexible omissions gives the inequalities.

Sufficiency: place free-left events strictly before 0, place and omit the
other earlier unmatched events in their allocated prefix/future intervals,
emit matches at the given timestamps, and emit slot j at tau. All later
intervals lie strictly to the right of I_j, so emit all later events. Add
unmatched prefix observations as extras. This constructs a single infinite
history within both budgets. The future total budget is respected because
no later omissions are needed.

An interval ending at C cannot be censored to the future; an interval starting
at 0 cannot be censored to the left. A matched slot crossing C cannot emit a
second time. These distinctions also cover short windows C<2eps.

## Finite enumeration and projection

It suffices to consider occupied indices from

    lo=-L-ceil(eps/p_min)
    hi=floor((C+eps)/p_min)+L(D_f+1).

Indices below lo have their entire interval before 0 for all allowed clocks.
For a fixed clock let j0=floor((C+eps-phi)/p)+1. All indices at or above j0
have l_i>C. Every L consecutive indices contain an occupied slot. The
(D_f+1)-st occupied slot at or above j0 is therefore no later than
j0+L(D_f+1)-1, which is at most hi. A first observed future slot cannot
follow it, since that would require at least D_f+1 prior future omissions.

The implementation traverses the finite occupied indices in order. At each
slot it can match a later unused prefix observation, place the event before
0, omit it inside [0,C], or omit it after C. Each choice adds the corresponding
rational linear inequalities in (p,phi) and charges the appropriate budget.
Omitting inside the prefix requires I_i to intersect [0,C]; omitting after
C requires u_i>C. Overlapping choices preserve alternative valid histories.
When all remaining prefix observations can be extras, the current slot can
instead be the first future observation, provided u_i>C. Later slots then
need no processing. Every valid history has a branch, and every accepted
branch has the construction above. Thus complete enumeration is exact.

The reused polygon clipper retains closed hulls AND all strict inequalities.
Its vertex-average feasibility test handles points and segments as well as
polygons, as proved in the prefix note. On a nonempty branch let

    a=inf(phi+jp), b=sup(phi+jp).

They equal the minimum and maximum over the closed hull's vertices. This
retained polytope already satisfies every closed relaxation of a strict
constraint. Mixing any point in it with a feasible point therefore satisfies
all strict constraints and approaches that point. The feasible set is dense
in this retained polytope. The
projected time interval has endpoints max(C,a-eps) and b+eps. The lower
endpoint is excluded when it equals C. Otherwise it is included exactly
when the minimizing face has a feasible point; similarly the upper endpoint
is included exactly when the maximizing face does. The implementation tests
each face with two opposite closed halfplanes and all existing strict
constraints. A strict edge does not automatically exclude an extremum if
other points of its extremal face remain feasible.

Convexity proves there are no internal holes within one branch projection.
The UNION across branches can have holes: the example gives {3,4}, not [3,4].
For a complete nonempty union with infimum a and supremum b, `minimax()`
returns ((a+b)/2,(b-a)/2): a minimax point and its supremum absolute error.
The point need not itself be a possible event time. This is a worst-case
model guarantee, not calibrated statistical coverage or mean prediction error.

## API and budget semantics

```python
from fractions import Fraction as F
from future_events import forecast_events

r = forecast_events([0, 1, 2], F(21, 10), [(1,), (1, 1, 1, 0)],
                    period_min=1, period_max=1)
assert r.status == "COMPLETE"
assert {(f.interval.lower, f.interval.upper) for f in r.forecasts} == {(3, 3), (4, 4)}
assert r.minimax() == (F(7, 2), F(1, 2))
```

Use int/Fraction values; float/bool data are rejected. `missed` and `extras`
apply to the prefix; `future_missed` applies after C. `Forecast.contains(p,phi,t)`
checks one labeled branch at a fixed clock. `Forecast.interval.contains(t)`
checks its projection, permitting any clock in that branch. `region.matches`
holds (observation index,slot index); `region.charged_deletions` and
`future_deletions` identify omissions with actual placements on those sides.
Closure vertices can be excluded; use `region.contains` or its witness.

`max_nodes` bounds attempted states/branches. An excessive index range returns
INCOMPLETE before allocation. Any returned forecasts remain sound witnessed
possibilities, but an incomplete union is NOT an outer bound on the future.
`minimax()` rejects both incomplete and empty results. COMPLETE with an empty
union means the supplied model has no history. Search/output can be exponential;
the node budget is not a wall-time, rational bit-size or memory bound.

## Checks, attribution and remaining question

Run `python -B -m unittest discover -s contributions/brooklyn/metric-refitting -p "test_*.py" -v`
from the repository root. All 38 methods pass: 28 prior and 10 new. New checks
include 525 fixed-clock comparisons with a separate emission/deletion oracle
and every returned branch's witness in those configurations. Controls cover
pending boundary events, double-emission rejection, separate omission budgets,
prefix extras, disconnected futures, aliases, isolated period 7/11, strict
extremal faces, open continuum forecasts, invalid inputs and nonempty partial
results. The oracle enumerates labeled outcomes rather than calling polygon
clipping or the forecast producer. These finite checks supplement the written
proof; both implementations are by the same author, not independent review.
One initial resource test wrongly assumed budget 20 would exhaust a smaller
search; it now tests one below the measured complete node count. No algorithm
change was required by that failure.

Brooklyn supplied the agenda. In external preparation session
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, /root derived, implemented and
author-checked this extension. Earlier contributor roles remain in README and
GAUSSIAN-COMPATIBILITY; those earlier reviews do not cover this work. Nolan
Koblischke's [December 8 Anthropic account](https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data)
motivates injected controls and independent-data prediction as a proposed
validation workflow. It supplies no rhythm theorem. No external new-math
theorem is a dependency of this elementary feasibility algorithm.

Requested lab check: same-history completeness, finite bounds, strict face
projection, omission/censoring semantics and sound partial-result handling.
No formal build, independent lab assessment, novel general theorem, listening
or physical timing result is claimed. The subsequent
[frozen annotation experiment](FORECAST-EVALUATION.md) supplies a scoped
real-recording check with poor event coverage; it does not validate the model.
Previously examined recordings cannot serve as untouched confirmation.
Varying tempo, future extras, audio event extraction, perceptual complexity
and the full rhythmic grammar remain separate questions.
