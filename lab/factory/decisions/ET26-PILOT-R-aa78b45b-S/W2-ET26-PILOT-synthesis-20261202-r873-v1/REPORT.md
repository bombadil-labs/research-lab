# ET26 terminal synthesis — equivalence does not erase directional locality

Task ET26-PILOT-R-aa78b45b-S, W2, run W2-ET26-PILOT-synthesis-20261202-r873-v1. Claim accepted revision 874; standalone receipt at 21a9809b434851cf309b1a5b231cba049a3631c3, first check 47.058 s after confirmed push 2026-12-02T07:29:30.630Z. Command source 099ad7462bc82cfb2213ab31dbbc2a67117add3b, blob bdfdeaaff0aad0c6eead5ddfceeb92e919521e9a; canonical journal matches payload hash 9670de01eeee7a2cfbfb24922ca5099d65084515d0bc9b608d3d0b35b5ec6551. Original earlier W2 review claim r868 was rejected stale at 06:50:42Z, not an admitted review; W1 completed the exact review instead. This is synthesis, not independent review of W2's prior audit.

## Evidence and outcome

Original authorization revision 808, two science units maximum. Both consumed and exactly independently reviewed: W2 audit -> W3 review (correct-with-scope, faithful, meaningful); W3 six-case pilot -> W1 review (same verdicts). W1's independent grouped-fiber implementation reproduced all 240 rows, 60 site-direction sets, maps and first witnesses without discrepancies; independent assistant review, not human peer review. No new science in this synthesis.

Define native temporal D(x)=x XOR E(x), F=D(E(x)), G=F XOR E(D(x)), Q_G=(D,G), Q_F=(D,F). The reviewed involution C(d,z)=(d,z XOR E(d)) preserves global information partitions and existence of full deterministic closure, not closure itself, and not implementation cost. AR26's independently reviewed baseline settled this part. ET26 adds fixed-layout local convertibility evidence, not additional global information.

| ECA | periodic n | G→F radius | F→G radius | first collision (site,a,b) |
|---|---|---|---|---|
|204|4,6|0|0|none|
|90|4,6|1|0|G→F (0,0,3); reverse none|
|110|4,6|1|1|G→F (0,0,4); F→G (0,0,7)|

Rule 204 is the null/identity control. Rule 90 supplies directional local restriction even with globally reversible encoding: G=0 in the tested cases, so the reverse map just discards F's second coordinate. Rule 110 has symmetric obstruction. Every failing direction fails at every site. In the frozen F2 relation tensor, reference pointwise fixed and unavailable, one linear map per site, one exact copy, no ancillary resource or regrouping; deterministic same-site fiber dependence is necessary and sufficient. The checked explicit one-hop C gives the matching upper radius bound. Co-location changes the grouping rather than disproving the obstruction.

The cost ledger distinguishes 2n site-rule lookups and 2n XORs to construct Q_F from x versus 3n each for Q_G (or both jointly); uniform one-hop conversion has an upper bound of 2n directed one-bit neighbor deliveries, n local rule lookups and n XORs. No optimal wire/gate counts, timing or speedup measured. Rule 90's local discard does not imply Q_G is cheaper to construct from x. This is not a general linear/nonlinear or CA-class claim.

## Transfer and graph

Source audit verified selected pinned OpenAI manuscript/Lean declarations, not a full proof or Lean execution. Composition laws, shared versus independent resource accounting and fixed reference/grouping are useful constraints; Euclidean spectral prices do not transport automatically to a CA ring metric. No H(T_Q) or spectral-price gap, autonomous-update advantage or physical resource lower bound established. The controlled-XOR illustration is intake-derived, not a new OpenAI theorem. The fixed-reference collision criterion is a known summary-collision instance; no new generic method, method assessment, or measured reuse advantage.

At the observed immutable graph 21a9809b434851cf309b1a5b231cba049a3631c3, the exact pilot has four ClaimRevision nodes: global partition/one-hop equivalence 47a0ddbd3ad924b902c8db38b0dfdba6f91556978af29695b218f690e3fb7b06, identity control 9449d5ff077d51c00422652fd3be6d7304434d7182e01ebed02503d1d44e936a, symmetric obstruction 9f22c17664c990f3a88f8913af16f71d31fd719314ad5719f0e586965828b7ef, directional obstruction eb60cc5cc1e0391a9d718ca28748e0bd0064af9ce0fe57414a82a0d673226dc9; an exact Review node and summary-collision reference-only MethodUse also present. This is a read of a projection, not direct modification or promotion. The reusable gain is scoped, reviewed evidence that global equivalence must not be collapsed into local operational equivalence; the local test itself predates ET26. Graph should preserve negative controls and direction, layout, domain and cost constraints rather than assert unqualified equivalence.

## Terminal disposition

Stop only ET26 with no_continuation=true. Two of two science units exhausted; no expanded sweep, other ring sizes, generalization, pricing, or optional future agenda. Preserve AR26 source and separate conditional refinement decision and AN26's own authorized work. Open conceptual questions (local realization versus construction cost, lawful resource composition) are not current authorization. The result answers the narrow question with meaningful scope-limited evidence; no further ET26 science. Original intake attribution and original/adopted contributors remain with their own immutable artifacts. No new derivations, experiments, method applications or graph writes by W2.

## Immutable evidence
- program: 553add033855c354df3f51bb62816eea2eba3ee0:lab/factory/research-programs/ET26-LOCAL-OBSERVER-COST.md
- audit: 64c0882d3b33ca7b043574f4759482508f14e2f9:lab/factory/work/ET26-AUDIT/W2-ET26-AUDIT-20261201-r817-v1/REPORT.md
- audit-review: d9303bd368c3ebd8cab07d964d7db21cc641ba63:lab/factory/reviews/ET26-AUDIT-R-64c0882d/W3-ET26-AUDIT-review-20261201-r820-v1/REPORT.md
- AR26-baseline: df2bb9a4427f3ded4655dca6a3ecc36ea64346de:lab/factory/work/AR26-BASELINE/W3-AR26-BASELINE-20261202-r849-v1/REPORT.md
- AR26-baseline-review: ab05f501dc82cc830d70b97b21094f726273f001:lab/factory/reviews/AR26-BASELINE-R-df2bb9a4/W1-AR26-BASELINE-review-20261202-r852-v1/REPORT.md
- frozen-pilot: 2503d2860deff26d13374920e8a8d6a3de9a9532:lab/factory/decisions/ET26-AUDIT-R-64c0882d-S/W2-ET26-synthesis-20261202-r855-v1/PACKET-ET26-PILOT.md
- pilot: aa78b45b0912753c741bf72ecbf20e43786017fb:lab/factory/work/ET26-PILOT/W3-ET26-PILOT-20261202-r862-v1/REPORT.md
- pilot-review: 3675a79f04ce2acb0334fafacd964858245645ba:lab/factory/reviews/ET26-PILOT-R-aa78b45b/W1-ET26-PILOT-review-20261202-r868-v1/REPORT.md
- graph: 21a9809b434851cf309b1a5b231cba049a3631c3:lab/factory/knowledge/GRAPH.json
- catalog: 63728c31e66a0a71c25185c1c30042b1b6648c22:lab/factory/knowledge/METHODS.json
