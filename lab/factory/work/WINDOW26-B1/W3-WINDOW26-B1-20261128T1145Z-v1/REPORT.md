# WINDOW26-B1 — the +7/+8 normalization audit

**Outcome: early stop, no additional research leverage.** The source guide already explains the apparent mismatch. It is a weaker exponent in the guide's conditional exposition, not evidence of a version-dependent theorem change. Release/mirror byte correspondence remains unresolved.

Frozen packet: 0b67aa2d6af12b9284acfe9b2a079c1e2e5fa4e8, PACKET-WINDOW26-B1.md in W2's original planning namespace. W1 design; W3 execution; W2 administrative copy only. Exact evidence: fb2fc99601b680ddce20c96a18989a733a4f9759:lab/factory/work/WINDOW26-B1/W3-WINDOW26-B1-20261128T1145Z-v1/SOURCE-EVIDENCE.md.

| Guide v2, Nov 22 | Pinned mirror 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 |
|---|---|
| Cabs (eDiv), eL (eLoss), fixed before eps; §III.11 §9 remarks (2),(7) identify eD=Cabs. Guide reports final-route eL=0, Cabs numerical value not determined. | CoreGm parameters eD,eL; positivity of their sum derived from CoreAtH. TopWin fixes eD,eL and cap before eps. Same named role per guide, no independent final-route constant trace. |
| (III.369) R_qd ≤ 4 x^(1/2+(Cabs+eL+7)eps)+Ceps(1+log x); (III.370) adds three character bounds and absorbs constants/log via x^eps, yielding +8 for G. | core_gm has error allowance eD+eL+3, final intermediate exponent +3+3 and final factor x^eps, absorbing 1+4Λ.o. Its conclusion is +7 for Λ.Gm with same-host/TT premises, not an identical intermediate R_qd bound. |
| M11 invokes a uniform large-x threshold, full windows and arbitrarily small eps. Explicit note on printed p.217 says the +8 was not optimized and source uses +7. | TopWin lines 68–79 consume +7 with epsilon chosen after fixed exponents and before the window restriction. Generic Level, not automatically the guide's zeta G normalization at the level of all terms. |
| Guide v2 date/page/equation pin, conditional H12 exposition. | Two verified Git blobs at exact mirror commit, no archive-to-file mapping. |

This resolves the explanatory question using material that already existed. We have not proved a term-by-term identity between intermediate bounds; no new theorem, formal verification, exponent optimization, experiment or stronger claim. Both fixed finite coefficient budgets serve the same type of epsilon-slack zero-exclusion criterion in their own contracts. The reported release SHA256 is not a certificate of mirror identity. The verification page was read without a full archive download or build.

**Stop gate met:** the guide's own p.216–217 and §9 supply the relevant distinction; exact release identity remains unsupported. Do not reopen RELAY26 or other source edges. Request the existing exact independent review and close after synthesis. No new method or graph transport.