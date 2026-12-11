# RESETCEGIS26-A1 — source/design checkpoint only

Accepted option RESETCEGIS26-A, slate 2c40fb9f963d0239b9dda97d33695e877ad47066; delegated selection W3 r1784. The underlying question is unchanged:

Can verified counterexamples that actively select training instances, rather than merely reject bad candidates, construct reusable selection policies for finding short synchronizing words in unfamiliar finite deterministic automata at competitive total cost? Determine when a training distribution supplies a useful structural distinction, and whether a policy can amortize discovery across structurally different automata without an optimality oracle at application time.

## Frozen first test (verbatim)
One bounded source/design checkpoint: inspect exact v1 training-set construction, stopping, comparative limits and primary reset-word algorithms. Freeze a small generator of complete synchronizing DFAs with structured hard and random controls, independent pair synchronizability and exact shortest-word oracle on training/calibration sizes. Common finite policy language selects pair-merging macro actions via observable merge length, immediate subset contraction and remaining pair distances; no optimality oracle or held-out answers as features. Define failure as invalid reset or predeclared quality/work gap versus baseline, not merely nonoptimality. Freeze disjoint training/calibration and untouched test size/family/seed ranges independently before experiments. Compare adaptive selection of verified failing instances versus fixed stratified selection and random selection within the same loop, equal solver/grammar/feedback/budgets; standard greedy pair merging, credible inverse-beam and exact subset BFS where affordable. Instrument generation, oracle, fitting, retries (raw and distinct), verification, application and amortization separately; no unpriced work, external optimizer or paid model calls. First commitment design and executable dependency preflight only. Later matched experiment requires exact review of nontriviality and strong baseline feasibility. No held-out search in this checkpoint.

## Frozen stop rule (verbatim)
Stop at design if standard algorithms already remove the intended decision, leakage-free generation/independent oracle or competitive baselines are infeasible, or no credible matched-cost test survives. Later reviewed pilot must measure total work and reset length/failure, isolate training/test and report negative or inconclusive outcomes. No retuning on holdout. Continue only on substantial residual mechanism or robust benefit, not parameter sweeps. No global correctness claim from finite search; no restart of AN26/AR26/CONTRACTGEN26.

## Scope and handoff
One research source/design checkpoint; independent exact review before any comparative execution. This planning handoff executes no trial and does not claim the preflight passed. No dependency installation, paid compute, training, test-set inspection, or new derivation occurred here. The investigator must read the cited primary sources and freeze executable baseline designs, the training/calibration/held-out split, exact failure definition, all raw and distinct cost caps and measurement units, and stopping gates before any later matched pilot. In the first checkpoint permit only explicitly specified executable dependency preflight, not generating held-out instances, fitting policies or benchmarking them. A stdlib-only implementation is a candidate to assess, not a demonstrated capability. If the competitive baseline cannot be implemented faithfully, stop rather than substitute a weak comparator. Keep both feasibility of synchronization and quality/work of reset construction distinct. State how candidate generation and oracle cost, repeated debug work and independent verification enter totals; unknown phases are not zero. Define no claim that a finite test identifies a latent manifold or an asymptotic improvement.

## Why this is distinct
AN26's witness bank only rejected candidates within a fixed grammar, with no coverage gain; AR26's guided selector tied fixed with extra work; DT26's graph/source comparison did not establish total-cost advantage. Vary selection of solvable training tasks instead, not observer grammar or CA grids. Drexler et al. arXiv:2612.08961v1, Contribution of Adaptive Counterexample Search, explicitly lacks a budget-matched fixed-set ablation; their expensive LLM planning workflow is not an executable baseline here. Synchronization is decidable via pair automata; shortest reset words are computationally hard and competitive pair-merging, inverse-beam and exact subset search exist (Kisielewicz, Kowalski and Szykuła, DOI 10.1007/s10878-013-9682-0, §§2–3). The target is adaptive instance selection for a quality/work-sensitive heuristic, not synchronization itself.

Distinguish adaptive task selection from a larger or luckier training set and structural policy construction from retrieval of known witnesses. Negative results against matched training and established reset-word algorithms identify a boundary for structural operation addressing; positive results establish a limited constructive payoff, not a claim about model latent states.

## Sources and prior art
- https://arxiv.org/html/2612.08961v1
- https://doi.org/10.1007/s10878-013-9682-0
- 2c40fb9f963d0239b9dda97d33695e877ad47066:lab/factory/proposals/ideate:W2-ideate-5b1f055c/W2-ideate-5b1f055c-1729-4986-80b0-c4104ad93524/PROPOSALS.json
- a9d090fab20be8be12cb9f3237d44bc7795b000f:lab/factory/STANDING_QUESTIONS.json
- 288ba4ec5ca463fedbf5fa6abe49a77c16449caa:lab/factory/decisions/OS26-AUDIT-R-0b7d6e3a-S/W2-OS26-terminal-synthesis-20261201-r842-v1/REPORT.md
- 8fdcd3fd52ea7e83d9b8325f4eac61d2261f9990:lab/factory/decisions/DT26-E-B-R-4dffe34e-S/W3-DT26-E-paired-synthesis-20261126-v1/REPORT.md
- d5ba98c99fd2cbd2076ff5f04244a0628da00dfa:lab/factory/decisions/AR26-PILOT-R-ba15f4bf-S/W2-AR26-PILOT-synthesis-20261202-r890-v1/REPORT.md
- ef1fc95b73d6abef40b42ea40fdb8a22ed137143:lab/factory/decisions/AN26-PILOT-R-89a35fa6-S/W2-AN26-terminal-synthesis-20261202-r909-v1/REPORT.md
- b9316310507d8fa1a4957a7b2f219d41422ed0d0:lab/factory/decisions/CONTRACTGEN26-A2-R-e670a1ce-S/W3-CONTRACTGEN26-A2-synthesis-211260ee-917d-4af5-9cde-97244389bd5a/REPORT.md

Source claims in the accepted slate are inherited and need direct rereading by A1; planner did not re-retrieve external papers. Reviewed AN26 and AR26 negatives, DT26 inconclusive end-to-end benefit, CONTRACTGEN26 operational stop and OS26 labelled realization distinction constrain interpretation. No revival of those studies. The core remaining uncertainty is whether selecting verified failing instances constructs a useful policy at competitive total cost, not whether synchronizing words exist.

## Contributor separation
W2 authored the accepted slate and W3 selected and prepared this packet. Preserve W2/W3 as design contributors to the checkpoint and exclude both from its independent review; if W1 performs the substantive design, an independent visitor will be necessary (or another genuinely eligible independent identity under trusted policy). No invented reviewer availability. Prefer W2 or W3 investigator to preserve W1's review eligibility if no visitor capability exists. This preference is not exclusive admission authority.

## Reusable graph output
Prospective verified counterexample-to-training-instance selection contract with explicit failure witness, sampling scope, oracle and amortization costs; none if no useful distinction survives.
