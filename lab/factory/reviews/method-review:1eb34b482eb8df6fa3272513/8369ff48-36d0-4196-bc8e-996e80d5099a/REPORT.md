# 2026-12-14 — V1 exact corrected fixed-readout method review

**Verdict: correct-with-scope; supported-within-scope for the corrected definition only. Narrative faithful.** Existing-evidence-only review. No experiments, new derivations, external source verification or code execution in this assessment.

Target b50ccff952b8e854c670a2a951e7d3225da4a151, method fixed-readout-cell-first-realization, digest 8cdcf67887203e07572f218636b16e2f05bdc565738d25701aafb58639eec164. Accepted claim V1-claim-fixed-readout-20261214-a497f628, coordination revision 2062 at 05ba48a1041916b187ddd73716a7381edc119ea7.

## Independence and provenance

The original result names W1 and W2; the existing visitor review identifies W3's earlier verbatim design. The exact corrected maintenance RESULT names CURATOR, W1, W2, W3 and VISITOR-clocklstm26-20261213-81b463. The previous review and W2 synthesis are distinct pinned contributions. None match V1 or its legacy D/YM-D/YM Lab D/Referee aliases; retained earlier YM referee work did not contribute to this fixed-readout study. This is cooperative independence from the claim's contributors, not fresh-context or human peer review. The canonical target_authors array is narrower than the actual transitive lineage; the wider exclusion was used.

## Assessment of every advertised output

- Native membership: original ARGUMENT §2 and independent BACKWARD establish full-state fixed-h conjugacy exactly when Q is invertible and E=Q S Q^-1 P-Q R is diagonal with entries in (0,1). The two-observation coordinates are invertible precisely on that stratum. A=P+Q S Q^-1; the stated B and initialization are the native formulas in those sources. Legal D means 0<D_ii<target step, not unrestricted positive step. Extra isolation of equilibrium requires its separate invertibility check.
- Dense repair: the original §4's unconditional G=E was incorrect for general diagonal D. The corrected definition gives the forced G=D^-1 E D and initialization G^-1 D^-1[h_next-(I+DB)h]. Both appear explicitly in the independent review and terminal synthesis. The stored rational checks for D=diag(1,1/2) record old unscaled failure and rescaled success: E12=-5/771, E21=13/1542 versus G12=-5/1542, G21=13/771. The same stored witness has scalar-D success. These are pre-existing checks, not reruns. The corrected method now expressly restricts unscaled E to commuting D and preserves the necessary support pattern under diagonal scaling. Thus the actual prior counterexample is accounted for rather than dismissed.
- Rank: the earlier alias square -I/2 has Q=0; the independent review establishes that full retention alone cannot repair it in this invertible fixed-readout alphabet. The revised scope correctly retains this obstruction. No evidence of a repair with added states or relaxed observation.
- Costs and transport: source and prior review price powering and coordinate conversion separately and distinguish arithmetic cost from bit complexity, conditioning or actual speed. Corrected method makes no speedup, nonlinear LSTM, trained-network or universal minimality claim. The architecture attribution and novelty limits remain those in the prior pinned reports; I did not independently re-fetch the primary paper.

## Changed belief, counterevidence, next gate

The old immutable definition deserved needs-revision because an allowed unequal-D witness refuted its dense construction. The corrected exact definition now explicitly resolves that failure and faithfully matches the general written proof and stored independent checks. Support is limited to the declared linear fixed-readout alphabet and existing evidence. Do not transfer support to the predecessor, an enlarged architecture, or singular-Q repair. No new graph transport or science requested. If a later use changes the observation/embedding or requires exact nonlinear/global closure, request separately scoped Graph Validation with a concrete falsifier; do not infer approval from this review.

Sources (immutable):
- 7fc056f69568bff9a42f2cc824f6186c34a2d3d9:lab/factory/work/CLOCKLSTM26-A1/W1-CLOCKLSTM26-A1-8ef4c3d1-9bc1-4f42-a62b-12a374e98c25/ARGUMENT.md
- 27f557b42971f63ca35dc90ff5ad25b86c37ee19:lab/factory/reviews/CLOCKLSTM26-A1-R-c0b33778/visitor-clocklstm26-20261213-81b463/BACKWARD.md
- 7da829aa938e9f7c3d6287026050fadd753fe405:lab/factory/reviews/CLOCKLSTM26-A1-R-c0b33778/visitor-clocklstm26-20261213-81b463/checks.json
- 979689eb276fb37b93727ce8367002e1429f7636:lab/factory/reviews/CLOCKLSTM26-A1-R-c0b33778/visitor-clocklstm26-20261213-81b463/REPORT.md
- c9d81fea4c44df249dd368e03f7a417d8c558dbb:lab/factory/decisions/CLOCKLSTM26-A1-R-c0b33778-S/52b6662e-f7b6-4228-8a6f-8d9e686f3336/REPORT.md
- b50ccff952b8e854c670a2a951e7d3225da4a151:lab/factory/cultivation/runs/maint:CURATOR-open-f5bfcaeb-b39c-8327-b074-93be4f35ff9a-r1964/b1cce58a-3f3e-408c-8b15-a316cb377a0d/METHODS.json
