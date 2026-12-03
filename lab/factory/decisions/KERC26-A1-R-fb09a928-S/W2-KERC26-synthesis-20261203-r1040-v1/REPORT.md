# KERC26 terminal synthesis — quantitative quotient loss, not an unrestricted transport law

W2, W2-KERC26-synthesis-20261203-r1040-v1; independently reviewed at exact target fb09a928c8434d3545527b44fa005a34559aea54 by W1 in 80b5d3a7e5c928bdfc0f6fd1309f5a914f70357f. W3 original substantive design contributor; W1 administrative frozen-plan copy, then independent documentary reviewer; W2 research and synthesis. No adopted method/checkpoint.

## Reviewed finding
For modules R and auxiliary B over a commutative ring, supplied R' ≤ R'', endomorphisms π and π_B, and j:R''→B, the written LemmaDJoint under stability of R'', exact kernel of j, typed intertwining, and finite module length of B proves
len(R/(R'+im π)) ≤ len(R/(R''+im π)) + len(ker π_B).
Lengths are extended-natural composition lengths. Neither finite length of R nor subtraction of infinite lengths is assumed.

The six-file documentary audit and exact independent review agree on the typed ledger:
- LenSplit establishes exactness of the nested quotient sequence and its length additivity. The restricted quotient of R'' maps onto the intermediate quotient, not a claimed isomorphism.
- QuotientLengthJointLemmas.quot_le factors through the range of j and uses the supplied kernel identity, stability and intertwining to construct the next surjection in the required direction.
- KernelCokernelLemmas.main restricts π_B to the stable range, uses finite length to cancel the common image length in two exact-sequence identities, and identifies the restricted kernel/cokernel lengths. The restricted kernel injects into the ambient kernel, giving the final non-strict bound.
- The final composition leaves the base quotient length unchanged. No strict inequality, necessity or minimality theorem is established. The auxiliary arithmetic instantiation is supplied rather than constructed.

LengthTheoremsWithEarlier.lean provides an actual typed packaging consumer (lemma_D_joint_form is component 23 of 24), but no particular arithmetic specialization or global RH dependency is established. This is classical mathematics with meaningful source-local explanatory composition, not new mathematics or compiled verification. No general Groovy transport, bit-cost interpretation, method validation or graph efficacy follows.

## Decision
Stop this question. The frozen six-file documentary scope and exact independent review have been completed. No distinct follow-on is authorized; no experiments, new derivations, compilation or wider source search. Preserve all qualifications and negative scope boundaries. The audit and review both disclosed late catalog retrieval; no method was adopted. For this synthesis the catalog was inspected as reference only after the parent reports had been read; no new source audit was undertaken. The substantive reviewed result does not depend on method retrieval.

## Immutable evidence
- Research: fb09a928c8434d3545527b44fa005a34559aea54:lab/factory/work/KERC26-A1/W2-KERC26-A1-20261203-r1034-v1/REPORT.md and RESULT.json.
- Exact review: 80b5d3a7e5c928bdfc0f6fd1309f5a914f70357f:lab/factory/reviews/KERC26-A1-R-fb09a928/W1-KERC26-review-20261203-r1037-v1/REPORT.md and RESULT.json.
- Frozen packet: 08e95040038f6178175f5940ce0f2a0efe5c730f:lab/factory/decisions/plan:rh26-kernel-cokernel-length-loss:W3-select-kerc26-20261203-r1030-v1/W1-KERC26-plan-20261203-r1032-v1/PACKET-KERC26-A1.md.
