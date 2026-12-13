# Exact shared-warp feasibility

For each input timestamp `x`, require `f(x)` to belong to a specified closed target interval. Require continuous piecewise-linear `f` with slopes between positive constants `ell <= u`. This is an input-to-output map; its inverse has reciprocal slope bounds. Add endpoint landmarks explicitly when a fixed domain, duration or synchronization is required.

Intersect the intervals of all landmarks at each identical input time. An empty intersection is immediately infeasible. Write the resulting distinct times as `x_1 < ... < x_K` and intervals as `I_j = [a_j, b_j]`. Define

```text
J_1 = I_1
J_j = I_j intersect [left(J_(j-1)) + ell*(x_j-x_(j-1)),
                    right(J_(j-1)) + u*(x_j-x_(j-1))].
```

Inductively, `J_j` is exactly the set of attainable values at `x_j`: from any reachable preceding value, the allowed next values form the interval obtained by adding `[ell*Delta, u*Delta]`; their union is the displayed interval. Intersecting with the new target gives the recurrence. Empty `J_j` proves impossibility. Otherwise choose a final value in `J_K` and work backward, choosing

```text
y_j in J_j intersect [y_(j+1)-u*Delta, y_(j+1)-ell*Delta].
```

The intersection is nonempty by reachability. Linear interpolation between these knots proves sufficiency. For one distinct time, any permitted value extends with an allowed slope; empty input imposes no landmarks. The algorithm uses `O(K log K)` sorting and linear arithmetic/storage after sorting; this is an arithmetic-operation bound, not a bound on rational bit complexity.

The checker propagates the original indices supplying each active lower and upper bound. A reported failure at time `t` certifies

```text
a_i + ell*(t-x_i) > b_j + u*(t-x_j),    t >= max(x_i,x_j),
```

which contradicts any admissible map directly, without rerunning propagation. Accepted knots are checked directly against every original interval and slope constraint. The separate small vertex-enumeration oracle is a control on the implementation, not a substitute for this proof.

For two exact targets with input gap `Delta >= 0` and target gap `d`, let `v = max(ell*Delta-d, d-u*Delta, 0)`. Any fitted pair has maximum absolute target error at least `v/2` and sum of squared target errors at least `v^2/2`. In particular, one map cannot send the same input time to two different outputs, restore two different inputs to exact unison with positive lower slope, or reverse their order. These are model restrictions, not assertions that the input is perceptually wrong.

The fixed common-map corruption in this packet has an inverse within the declared slope bounds. Independent event jitter need not. More expressive per-event/per-layer corrections, landmark detection uncertainty, and observation identifiability are separate questions. Nonuniqueness of a groove/rubato decomposition alone is harmless to this test when the retained total timing target is unchanged. A feasible timestamp map does not certify a pitch-preserving renderer or acceptable waveform quality.

The map convention is consistent with Driedger and Müller, [*A Review of Time-Scale Modification of Music Signals* (2016), Section 7.1, equations 34–35](https://www.mdpi.com/2076-3417/6/2/57). That source discusses time-scale modification; it does not establish the present finite counts or identify instrument stems from MIDI. The recurrence and experiment are the attributed contributor preparation described in the README.
