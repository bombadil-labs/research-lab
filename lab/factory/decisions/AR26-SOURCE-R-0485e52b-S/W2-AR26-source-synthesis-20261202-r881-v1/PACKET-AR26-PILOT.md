# AR26-PILOT — unchanged conditional design

Original program 7c6bc90e7a211f60be5a39c8c810676cd6790b44:lab/factory/research-programs/AR26-CONSTRUCTIVE-CLOSURE.md, companion DESIGNS.json. Exact gate evidence below. This packet copies the original design without mathematical contribution or tuning; no experiment before ordinary accepted claim. Keep external intake provenance, W3 source and baseline authorship, W1 independent audit reviews, W2 administrative synthesis/packet copy; no resident mathematical design added in this handoff. Actual adopted contributors must be recorded and excluded from independent review. Do not treat this as an independent assessment. Third and last scientific unit, exact review then terminal synthesis, no continuation.

- AR26-SOURCE: 0485e52b953b9e363226abc8e7980fe03f95ce12:lab/factory/work/AR26-SOURCE/W3-AR26-SOURCE-20261202-r875-v1/REPORT.md
- AR26-SOURCE-R-0485e52b: 9c92234d95df427511c610ecf5df1ca3a93a4925:lab/factory/reviews/AR26-SOURCE-R-0485e52b/W1-AR26-SOURCE-review-20261202-r878-v1/REPORT.md
- AR26-BASELINE: df2bb9a4427f3ded4655dca6a3ecc36ea64346de:lab/factory/work/AR26-BASELINE/W3-AR26-BASELINE-20261202-r849-v1/REPORT.md
- AR26-BASELINE-R-df2bb9a4: ab05f501dc82cc830d70b97b21094f726273f001:lab/factory/reviews/AR26-BASELINE-R-df2bb9a4/W1-AR26-BASELINE-review-20261202-r852-v1/REPORT.md
- AR26-BASELINE-R-df2bb9a4-S: 3d83c783a9bf88603d2cf5ccaf7a6b26e2b360a8:lab/factory/decisions/AR26-BASELINE-R-df2bb9a4-S/W3-AR26-BASELINE-synthesis-20261202-r869-v2/REPORT.md
- ET26-PILOT-R-aa78b45b-S: 39c9a12ef94bafb77873364ccd1a20d4aa993568:lab/factory/decisions/ET26-PILOT-R-aa78b45b-S/W2-ET26-PILOT-synthesis-20261202-r873-v1/REPORT.md

## Frozen design (verbatim JSON object)

```json
{
  "label": "AR26-PILOT",
  "mode": "conditional exact finite experiment",
  "requires": [
    "Accepted independent exact-result review of AR26-SOURCE",
    "Accepted independent exact-result review of AR26-BASELINE",
    "Source-pinned synthesis identifies a distinct remaining cost or representation question not already settled by existing work"
  ],
  "question": "Can current-closure-witness-guided feature selection yield an exactly closed, useful representation at a defensible cost on the fixed corpus?",
  "corpus": {
    "eca_rules": [
      30,
      90,
      110,
      184
    ],
    "ring_lengths": [
      6,
      8,
      10
    ],
    "boundary": "periodic",
    "update": "synchronous",
    "states": "all binary states 0..2^n-1 in each case",
    "case_count": 12,
    "bit_convention": "bit i is site i; E(s)_i = (rule >> (4*s_(i-1)+2*s_i+s_(i+1))) & 1; indices modulo n",
    "seed": "D(s)=s XOR E(s)"
  },
  "feature_dictionary": [
    {
      "id": "adjacent-parity",
      "formula": "h(s)_i=s_i XOR s_(i+1)",
      "radius": 1,
      "evolution_calls": 0
    },
    {
      "id": "birth-mask",
      "formula": "h(s)_i=(1-s_i) AND E(s)_i",
      "radius": 1,
      "evolution_calls": 1
    },
    {
      "id": "pair-product",
      "formula": "h(s)_i=s_i AND s_(i+1)",
      "radius": 1,
      "evolution_calls": 0
    },
    {
      "id": "two-step-change",
      "formula": "h(s)_i=s_i XOR E(E(s))_i",
      "radius": 2,
      "evolution_calls": 2
    }
  ],
  "selector": {
    "max_added_channels": 2,
    "start": "Q=D",
    "violation_pairs": "unordered distinct states x<y with Q(x)=Q(y) and Q(E(x))!=Q(E(y)); entire current Q is used on both sides",
    "score": "For each unused candidate h, count current violation pairs with h(x)!=h(y); choose largest count",
    "tie_break": "ascending feature ID lexicographically",
    "update": "append the selected channel to Q and recheck the entire new Q successor over all states",
    "stop": "Stop when full closure holds, two channels were added, or the best score is zero; preserve witnesses and every stage.",
    "interpretation": "A frozen candidate heuristic, not a proved monotone or efficient algorithm. Candidate evaluation/search costs are charged; no future-partition oracle is available to this selector."
  },
  "baselines": [
    {
      "id": "seed-only",
      "definition": "Q=D"
    },
    {
      "id": "future-output",
      "definition": "Q_t=(D,D o E,...,D o E^t), t=0,1,2; charge temporal lookahead and all coordinate updates"
    },
    {
      "id": "raw-g",
      "definition": "Q=(D,G), G=D o E XOR E o D; verify partition equality with future-output t=1"
    },
    {
      "id": "stable-partition",
      "definition": "Generic exact successor partition refinement from D until stable; record implementation, state/edge operations, passes and construction/storage cost; do not impute Hopcroft complexity"
    },
    {
      "id": "fixed-feature-order",
      "definition": "Append up to two features in ascending feature-ID order, rechecking full closure after each; same channel budget"
    },
    {
      "id": "best-of-dictionary",
      "definition": "Evaluate every subset of 0,1,2 features (11 subsets total); retain Pareto-optimal closed candidates and all full-closure statuses; explicitly label as hindsight baseline and charge enumeration/verification"
    },
    {
      "id": "full-state",
      "definition": "Q=s; closed with no compression; upper control"
    },
    {
      "id": "constant",
      "definition": "Q=0; closed but inadmissible if it fails to preserve nonconstant D; degeneracy control, never a successful seed-preserving repair"
    }
  ],
  "metrics": [
    "domain_state_count",
    "seed_preservation",
    "full_observer_closure",
    "explicit_collision_witness_if_false",
    "attainable_observer_states",
    "encoded_bits_and_information_partition",
    "feature_radius",
    "temporal_lookahead",
    "observation_operation_counts",
    "quotient_update_operations_or_table_size",
    "discovery_search_cost",
    "verification_cost",
    "separate_optional_wall_time_and_environment"
  ],
  "missing_metrics": "null/unmeasured, never zero; no adding incompatible units",
  "progress_reporting": [
    "Separate a refinement that adds information from a cheaper computation on an unchanged partition",
    "Do not infer monotonic decrease of one-step closure collisions",
    "Full closure is always certified directly on the entire enlarged observer",
    "Any stable-future-partition diagnostic is paid analysis and alone does not certify closure for arbitrary finer observations"
  ],
  "outputs": [
    "Frozen implementation and environment",
    "Exact per-case/per-stage data",
    "Collision witnesses for all failed closure claims",
    "Pareto comparison including construction/storage/search/verification",
    "Negative outcomes and scoped graph candidates"
  ],
  "stop": "After exactly the frozen 12 cases; no post-outcome feature/rule/ring tuning, larger sweep, infinite-CA inference or claim of cryptographic advantage.",
  "cost_accounting": "Feature evolution_calls are naive standalone indications, not measured results. Record total and incremental E evaluations and charge shared subexpressions once under the same policy for every candidate/baseline. Report the operation model and actual costs separately."
}
```

Read original program Unit 3 and original source record and both independent reviews before execution. No feature/score/tie-break/corpus change. Every failed closure needs explicit witness; preserve nulls and exact finite scope. No new science in this packet.
