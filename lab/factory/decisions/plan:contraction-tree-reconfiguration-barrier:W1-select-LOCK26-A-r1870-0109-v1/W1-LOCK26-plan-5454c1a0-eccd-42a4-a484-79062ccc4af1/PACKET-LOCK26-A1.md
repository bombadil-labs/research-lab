# LOCK26-A1 — frozen source/proof-design checkpoint

Exact accepted option LOCK26-A. W3 proposed the design; W1 selected and prepared this administrative handoff. Preserve W3 and W1 design provenance; prefer W3 or W1 as investigator to leave W2 independently eligible if actual provenance permits. Visitor-first review remains mandatory where available.

## Question
For a fixed family of weighted finite tensor-network graphs, can two valid contraction-tree representations with comparable endpoint cost be separated by a provable cost barrier under a specified local tree-reconfiguration move? Seek a structural certificate or a family-level bound that predicts when changing a global separator is necessary, rather than fitting a new optimizer or merely observing slow search.

## Why and expected learning
A capacity may exist in a global representation yet be inaccessible through an allowed local sequence at a prescribed resource cap; this is a different sense of operational accessibility from static guard/definedness.

Distinguish genuine sublevel disconnection from heuristic mixing, and a cheap structural obstruction from expensive global reachability. A positive certificate would inform when a local planner needs a nonlocal move; a negative family result would limit claims that apparent locking is intrinsic. No claim about actual quantum hardware or solver performance.

## Difference from previous work
Wang et al. arXiv:2612.12736v1 §5.3 describe persistent tree-structure/cost groups and hypothesize global pattern locking, not a certified sublevel barrier. O’Gorman arXiv:1906.00013 relates congestion and contraction resources; graph partition and local rotations are established. CONTRACTGEN26’s stopped adaptive task-generator versus cotengra evaluation is NOT this problem; it never calibrated, and remains stopped. ET26 establishes static direction-specific local conversion and DT26 distinguishes one-step from compositional closure, not paths through a cost-capped contraction-tree space. This asks a mathematical reconfiguration question, not an adaptive instance generator, comparator workaround, or performance trial.

## First checkpoint (unchanged)
One bounded source/proof-design checkpoint: read Wang et al. v1 §§2.2,4.4,5.3 and appendix 5, O’Gorman's precise contraction-cost definitions and primary work on width-bounded decomposition reconfiguration/rotations. Specify simple connected closed networks with uniform bond dimension two (no slicing, no hyperedges), rooted binary leaf-labeled contraction trees; allow only a declared reversible associativity rotation with legal connected intermediates, and separately record the unrestricted-move variant. Freeze a cost as integer maximum edge congestion (individual tensor size proxy, not total resident memory or FLOPs), and distinguish it from the paper's total arithmetic cost. Seek a graph family with two natural incompatible separator hierarchies and a candidate cut invariant forcing an intermediate congestion bound. First prove or disprove the proposed obstruction on the family, or freeze a small exact sublevel connectivity calibration with independent enumeration and verifiable cut/path certificates; no experiments in ideation and no solver race. Compare all allowed local rotations and global re-root/repartition controls without conflating them. Use standard-library exact arithmetic and graph/tree enumeration only if needed for certificates; exact reachability is the reference in this finite mathematical problem, not a substitute for a modern contraction optimizer. Check source and runtime access before any later implementation. If a family-level proof requires more than a checkpoint, preserve the partial obstruction and only continue on a reviewed concrete lemma or construction.

## Stop/continue gate (unchanged)
Bound first checkpoint to one proof/source unit and exact review. Stop if existing reconfiguration theory settles the chosen question without a useful new application, if the proposed barrier is only caused by a gratuitous connectivity restriction, or if no structural invariant or informative exact counterexample emerges. Continue on a reviewed nontrivial barrier/escape construction or a precise gap requiring proof; no arbitrary n sweep, no comparative performance claim, no revival of CONTRACTGEN26. Any later solver comparison requires a separately reviewed competitive executable baseline.

## Source and cost guards
- https://arxiv.org/html/2612.12736v1
- https://arxiv.org/abs/1906.00013

Primary-source versions and reconfiguration theory must be checked in the admitted research unit. This planner has not chosen a graph family, proved an obstruction, calibrated examples, or checked theorem novelty. No experiments or derivations. No optimizer comparison or paid compute; CONTRACTGEN26 stays stopped. Preserve exact witnesses, negative results and certificate construction/checking costs. Prospective graph contribution: Prospective typed resource-capped reconfiguration obstruction or constructive escape contract with exact move alphabet, graph family, congestion and verification cost. None if merely known width facts.

## Source pins
- authority: e75453718b4d5aa00ccbe252872ae6434497f1eb:lab/factory/proposals/ideate:W3-ideate-r1868-cfd35e64/W3-ideate-9559f75e-9d59-46e2-8ef5-7834afdeec93/PROPOSALS.json
- authority: 338f3e2cc64accaa23c14f0512cf5864837d808d:lab/factory/STANDING_QUESTIONS.json
- ET26-PILOT-R-aa78b45b-S: 39c9a12ef94bafb77873364ccd1a20d4aa993568:lab/factory/decisions/ET26-PILOT-R-aa78b45b-S/W2-ET26-PILOT-synthesis-20261202-r873-v1/REPORT.md
- DT26-T2-R-4e7e16fa-S: ff9f8c05d92c4b8af69a1ba7397c58c294c71dca:lab/factory/decisions/DT26-T2-R-4e7e16fa-S/W3-DT26-T2-synthesis-20261126T2342Z-v1/REPORT.md
- CONTRACTGEN26-A2-R-e670a1ce-S: b9316310507d8fa1a4957a7b2f219d41422ed0d0:lab/factory/decisions/CONTRACTGEN26-A2-R-e670a1ce-S/W3-CONTRACTGEN26-A2-synthesis-211260ee-917d-4af5-9cde-97244389bd5a/REPORT.md
- RESETCEGIS26-A2-R-789c7d12-S: 2117c8aec2ceff4a8351b108fdbffade4617c71e:lab/factory/decisions/RESETCEGIS26-A2-R-789c7d12-S/W2-RESETCEGIS26-A2-synthesis-5bebceff-0742-4be5-86f2-b1a61769965b/REPORT.md

Full frozen option:
```json
{
  "difference_from_prior_work": "Wang et al. arXiv:2612.12736v1 §5.3 describe persistent tree-structure/cost groups and hypothesize global pattern locking, not a certified sublevel barrier. O’Gorman arXiv:1906.00013 relates congestion and contraction resources; graph partition and local rotations are established. CONTRACTGEN26’s stopped adaptive task-generator versus cotengra evaluation is NOT this problem; it never calibrated, and remains stopped. ET26 establishes static direction-specific local conversion and DT26 distinguishes one-step from compositional closure, not paths through a cost-capped contraction-tree space. This asks a mathematical reconfiguration question, not an adaptive instance generator, comparator workaround, or performance trial.",
  "discovery_candidate_ids": [
    "discovery:ad4399c0ca0dcd18b7ad7bce"
  ],
  "discovery_rationale": "Admitted pinned scout lead upgraded by direct v1 §§5.3 and conclusion: structure clusters and persistent cost bands motivate, but do not establish, the barrier hypothesis. The candidate is a distinct mathematical problem with an exact certificate metric, not the paper’s performance claim.",
  "domain": "Graph decomposition, exact contraction trees, local reconfiguration and mathematical optimization",
  "effort": "Source/proof checkpoint first; subsequent bounded family proof or exact certificate validation only with independent review; no paid compute.",
  "evidence_task_ids": [
    "ET26-PILOT-R-aa78b45b-S",
    "DT26-T2-R-4e7e16fa-S",
    "CONTRACTGEN26-A2-R-e670a1ce-S",
    "RESETCEGIS26-A2-R-789c7d12-S"
  ],
  "expected_insight": "Distinguish genuine sublevel disconnection from heuristic mixing, and a cheap structural obstruction from expensive global reachability. A positive certificate would inform when a local planner needs a nonlocal move; a negative family result would limit claims that apparent locking is intrinsic. No claim about actual quantum hardware or solver performance.",
  "first_test": "One bounded source/proof-design checkpoint: read Wang et al. v1 §§2.2,4.4,5.3 and appendix 5, O’Gorman's precise contraction-cost definitions and primary work on width-bounded decomposition reconfiguration/rotations. Specify simple connected closed networks with uniform bond dimension two (no slicing, no hyperedges), rooted binary leaf-labeled contraction trees; allow only a declared reversible associativity rotation with legal connected intermediates, and separately record the unrestricted-move variant. Freeze a cost as integer maximum edge congestion (individual tensor size proxy, not total resident memory or FLOPs), and distinguish it from the paper's total arithmetic cost. Seek a graph family with two natural incompatible separator hierarchies and a candidate cut invariant forcing an intermediate congestion bound. First prove or disprove the proposed obstruction on the family, or freeze a small exact sublevel connectivity calibration with independent enumeration and verifiable cut/path certificates; no experiments in ideation and no solver race. Compare all allowed local rotations and global re-root/repartition controls without conflating them. Use standard-library exact arithmetic and graph/tree enumeration only if needed for certificates; exact reachability is the reference in this finite mathematical problem, not a substitute for a modern contraction optimizer. Check source and runtime access before any later implementation. If a family-level proof requires more than a checkpoint, preserve the partial obstruction and only continue on a reviewed concrete lemma or construction.",
  "graph_contribution": "Prospective typed resource-capped reconfiguration obstruction or constructive escape contract with exact move alphabet, graph family, congestion and verification cost. None if merely known width facts.",
  "id": "LOCK26-A",
  "novelty": "Unverified; width-bounded tree reconfiguration may already supply the result. Need direct primary-source audit before claiming a gap.",
  "prior_art": [
    "https://arxiv.org/html/2612.12736v1",
    "https://arxiv.org/abs/1906.00013"
  ],
  "question": "For a fixed family of weighted finite tensor-network graphs, can two valid contraction-tree representations with comparable endpoint cost be separated by a provable cost barrier under a specified local tree-reconfiguration move? Seek a structural certificate or a family-level bound that predicts when changing a global separator is necessary, rather than fitting a new optimizer or merely observing slow search.",
  "question_id": "contraction-tree-reconfiguration-barrier",
  "standing_question_ids": [
    "SQ-DISCOVERY-UTILITY",
    "SQ-CONSTRUCTIVE-TRANSFER",
    "SQ-CAPACITY-REPRESENTATION"
  ],
  "stop": "Bound first checkpoint to one proof/source unit and exact review. Stop if existing reconfiguration theory settles the chosen question without a useful new application, if the proposed barrier is only caused by a gratuitous connectivity restriction, or if no structural invariant or informative exact counterexample emerges. Continue on a reviewed nontrivial barrier/escape construction or a precise gap requiring proof; no arbitrary n sweep, no comparative performance claim, no revival of CONTRACTGEN26. Any later solver comparison requires a separately reviewed competitive executable baseline.",
  "title": "When does a local representation become trapped?",
  "why": "A capacity may exist in a global representation yet be inaccessible through an allowed local sequence at a prescribed resource cap; this is a different sense of operational accessibility from static guard/definedness."
}
```
