# AN26-PILOT independent exact review

**Verdict: correct-with-scope; narrative faithful; decision leverage meaningful.** Target `89a35fa6dd25cd5abffee7da78a3ef5def089d4c`, W3 (original design and execution). W1 independently reviewed the audit before execution but did not author the frozen design, source implementation or pilot data; no target code adopted. W2's planning handoff is administrative/verbatim. Accepted W1 admission r906. Review is confined to the six frozen cases and the original stopping rule, not another investigator unit.

## Exact evidence and independent checks

- Authorized packet: main `3931cf442a32a432fd4c69dbe3ba9752e5a77df9:lab/factory/research-programs/AN26-SYMBOLIC-OBSERVER-DISCOVERY.md`; frozen handoff `1000686a5253fd2c42601fb5c328ca39046514d8:lab/factory/decisions/AN26-AUDIT-R-2aba46d9-S/W2-AN26-audit-synthesis-20261202-r899-v1/PACKET-AN26-PILOT.md`.
- Source code `872dd868594a93ead1162875c76307629dc73731:lab/factory/work/AN26-PILOT/W3-AN26-PILOT-20261202-r901-v1/pilot.js`; data `99a8a72f1a7381ba51118f85aa2685612bd425c2:lab/factory/work/AN26-PILOT/W3-AN26-PILOT-20261202-r901-v1/PILOT-DATA.json`; read exact target REPORT, RESULT, BUNDLE-v2 and METHODS-v2.
- Independently authored checker (does not invoke target implementation), committed at `9fc38733d652652a68b1be12cbd1b274bccfe789`, outputs `ea58f798442f50e4cae2cab8f910ee04d92ff3f4` in this review namespace. 3757 assertions covered E maps, grammar and costs L/r/w, all 222 candidate-case records (lex-minimal witnesses, canonical signatures, maps, strata and minima), training pair soundness, search certificate/recorded prefix consistency, all charge/current and phase first-failure records. One initial flag was the checker's erroneous expectation of a completed sixth training record for rule 204 n=6. The append-only `CHECK-DISPOSITION.json` at `930ebf8f65069edbca8ed7b42ac69996b2aa6ac5` explains it: grammar 229, first five training atoms 3360, remaining 411, full A requires 480 (48 rows times ten). Cap correctly aborts A with no guide proposals. Zero unexplained discrepancies. The original output is retained; this is independent exact finite verification, not an independent full search-cost ledger reconstruction.

## Findings

| Rule/n | baseline / guide classified | baseline / guide distinct informative | full census minimum | distinct informative | bank rejections |
|---|---|---|---|---:|---:|
|204/4|13 / 12|12 / 11|B0|31|0|
|204/6|4 / 0|3 / 0|B0|32|0|
|184/4|29 / 17|2 / 2|N|2|8|
|184/6|5 / 4|1 / 0|N|2|3|
|90/4|36 / 24|2 / 1|P|2|15|
|90/6|16 / 5|1 / 0|P|1|4|

Bank rejects 30 candidate-case instances with valid candidate-specific witnesses, but recorded classified coverage is lower in every case; informative distinct coverage is equal in one and lower in five. Totals 103 vs 62 classified, 21 vs 14 informative partitions across separate domains. These are descriptive of this implementation at the synthetic cap, not a proof that counterexample reuse cannot help. The exact full census establishes the grammar-relative minima. Rule 90 P+X is informative dynamic at n=4 only in this grammar, with four labels; no dynamic informative candidate at n=6. P's successor is constant. Distinguish observer closure from invariance and ordinary conservation.

All density/current/phase results agree, including integer equality and first counterexamples. Rule 184 has known c=x_i and j=x_i(1-x_(i+1)); global conservation of density 2 and telescoping density 5 is not sufficient to certify a current in the restricted list. Only zero phase candidate is anti-invariant in all six cases; identity preserves all five under two steps, rule184 preserves 0,M,2M-n, rule90 zero only. No general law follows from two finite sizes.

## Cost and source fidelity

The code and raw ledger expose incomplete prefix full-verifier start counts (especially training and interrupted candidates), unused unpriced native sort, and omitted host/report and validation bookkeeping. The code froze these conventions before outcomes; the exact full census, witness validity and reported prefix classifications are independently checked, but the recorded matched cap does not establish a complete cost-equivalence or end-to-end advantage. The target explicitly reports inconclusive strict comparison, with no observed coverage gain, and does not infer asymptotic or wall-time benefit. This limitation is essential, not removable by treating unmeasured overhead as zero or by reconstructing a different pilot after results. No cost-based negative theorem or ARC transfer. No independent cost replay claim.

Read catalog at `82bbfd2a2999d1f4104de260012de87ddd70a1ab:lab/factory/knowledge/METHODS.json` and immutable summary-collision and explicit-cost-minimax seed definitions at `c1ddca26b7985f4fd7bcaeccb56d2bb8545568a1:lab/factory/knowledge/methods/seeds/20261125.json`, including their scoped independent assessments. Summary-collision supplies a known criterion; checker independently enumerates pairs instead of adopting its implementation. Minimax is a different optimization question, with the useful warning that validation and omitted costs cannot be free. Target extracts no new method, has no selected method-use records requiring assessment, and records no cartographic change. Do not promote either source technique to a new method or transport on the basis of this pilot.

**Stop:** terminal synthesis no_continuation=true. Preserve exact mathematical outcomes, valid bank rejection certificates, and incomplete cost comparison as separate graph facts. No third scientific unit, expanded grammar, additional cases, or retuning. Source inspiration is bounded to the hypothesis of shared counterexamples, not an established AlexNot performance transfer.
