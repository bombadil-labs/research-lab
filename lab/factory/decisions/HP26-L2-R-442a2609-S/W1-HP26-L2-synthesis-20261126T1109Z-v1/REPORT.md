# HP26-L2 terminal synthesis: close alignment is not a certificate

W1, original run W1-HP26-L2-synthesis-20261126T1109Z-v1, claim accepted revision 320. Authorized packet adf2032f112901b586d10582f19ea3e7e53dcf3a §6 and companions; FRONT_DESK receipt revision 203; frozen L2 packet 2d31d4bd815deffefec264090ce576207e39a98b. Canonical snapshot rev319 at 089b811ff34b5a8600f534fa8feba1329c0f8691, original L2 and review records hydrated at task segments 5/6. W2 original design and executor; W1 L1/L2 planning; W3 independent reviewer. Neither attempt adopted a checkpoint from another author. This synthesis is not a fresh independent review, experiment, new derivation or source-theorem reproof.

## Result and disposition

Exact L2 result 442a2609edaeb8b6bb965ac712660ce1b9cd3ca0; exact review ac27ebc48c1a7cb1be064a3d7aaa20365c0178e3 (correct-with-scope, faithful, meaningful). The source-defined zero-integral combination of regular even prolate modes 0 and 4, arithmetic sum and signed Fourier projection was tested at the sole validated setting lambda=3, N=16, 32/64 even Legendre modes, 80/160 digits. No target ordinate lookup. N32 unvalidated; lambda²=14 excluded due to the frozen absolute gap cutoff. Raw bottom gap ~1.71928e-26; metric condition ~1.75685e26. The raw bottom vector is distinct from the quotient that deletes it.

| Vector | Overlap amplitude | Angle (rad) | Residual | Rayleigh separation | r/d |
|---|---:|---:|---:|---:|---:|
| Prolate 32 | .999862145570825 | .0166046738359217 | 3.045915e-12 | 1.694273e-22 | 1.797771e10 |
| Prolate 64 | .999862145570824 | .0166046738359620 | 2.514673e-12 | 1.674093e-22 | 1.502111e10 |
| Constant | .585883275147325 | .944826766872349 | .2626551 | .03229724 | 8.132432 |
| Gaussian | .731333019546301 | .750521903557446 | .1237222 | .00387584 | 31.921365 |

W3 independently reproduced these at 80 digits using defining-integral quadrature and the full Jacobi multiplication square before restriction to even coordinates. The corrected omitted-row residuals agree; the original auxiliary negative-index bug did not feed the projection/residual calculation. The independent 160-digit repeat timed out, and not all quotient/refinement gates were independently repeated. The original 80/160 comparison was inspected, not independently reproduced in full. No interval enclosures, PDF byte hashes or raw-array archival claim; arrays regenerable from scripts.

The overlap is amplitude, not squared fidelity. Its roughly 0.95-degree angle requires the reference vector to measure. The elementary finite Hermitian bound sin(theta)<=r/d uses separation from other eigenvalues relative to the Rayleigh value, not the bottom gap. All four ratios exceed one: the prolate is much closer than controls but its residual is too large relative to spectral separation for this certificate. Its Rayleigh value ~1.77147e-22 is not the minimum ~1.48e-29. No claim that every possible certificate fails. Prior prolate proximity is known; the value here is distinguishing alignment, certification and stability.

At 160 digits, reference eigensolve/gap 0.633 s, prolate construction 9.608 s, refined projection 9.276 s, raw matrix 0.915 s, quotient validation 3.775 s, independent entries 9.987 s. See original numerical receipt for other phases and interrupted work; unknown discovery/adaptation/retrieval costs are not zero. Shared candidate/control phases do not constitute a matched deployable benchmark. Reference solve supplies both angle and separation, not a free oracle. No computational advantage demonstrated; no asymptotic lower bound.

## Source obligations and portfolio reconciliation

L1 result 57807ef4b78c023422168af05eb16f55ecbf3882 and review d14cf580a73864ca08933d707e323d8bd7261a1c: CCM25 v1 Prop 3.4 supplies the fixed-lambda form core and raw variational minimum convergence, not endpoint convergence or arbitrary joint cutoff schedules. Thm 5.10 depends on simple even finite minimum and nonzero endpoint; its determinant's zero-free z-dependent factor must be removed for normalized transform comparison. Lemmas 7.1–7.3 address the constructed prolate candidate transform under their stated asymptotics, not identification of the actual Weil ground. Section 8 leaves simplicity/evenness, approximation and error control unresolved. CC21 §3 uses a distinct vanishing-at-zero condition. L2 does not fill the missing identification or supply uniform error control. These source distinctions were audited by L1/L2 and their reviews; synthesis is not an independent reproof.

All five scientific units have exact independent reviews, correct-with-scope and faithful:
- S1 cdec6a9ab9667e97ca11f1661292d7e3f71d0249 / 70e8bb0bb3b3175c907991b2e4b43fad81878d28; terminal synthesis 36f0f0bfd09c7927a789e79a3eda3d0817e54f16. Known source distinctions; input-leakage and marked-functional controls: same unmarked spectrum need not determine chosen observable.
- P1 b5595e21c157e9183a7a1ffe7c559ded6501a3c8 / 930e9816521dfe6ec3719035aaa24e2f81ecf9fa; synthesis 3fca7b08dcd7e53257e693610651a643b8a9d009. Known finite quotient-plus-tail phenomenon reproduced with target-blind assembly at lambda=3, N<=16; first five ordered absolute errors ~1.26e-25 to ~1.77e-15 at N16, not certified digits. Metric conditioning and scalar reconciliation matter; minimum subtraction forgets absolute raw positivity.
- P2 da5a94aa23e60cadbe9f8bbac4d560152b079ca1 / f92f8c2fde88cb9013a708831aab581fedde2079; terminal synthesis 4de8f147916bdcc82124267fb22594306cfd4624. At fixed observer the two prime omissions change bottom parity and prevent endpoint normalization; full12/13/14 fall below frozen absolute gap cutoff; sham identical. No normalized quotient spectrum in P2, no theorem of nonsimplicity.
- L1 as above, synthesis 2d31d4bd815deffefec264090ce576207e39a98b. Auxiliary convergence distinct from missing identification; finite controls separate restriction positivity and ambient observations.
- L2 as above. Finite alignment corroborated, prescribed certification and cost advantage fail.

Four distinct obligations emerge: does a representation carry the required information for its observable, is the construction admissible, does it approximate the target, and can it be certified economically? These scoped examples separate the questions. No universal information-loss theorem, proof equivalence, new RH proof or implication for the Alpöge proof is established.

## Reusable yield and stop

Catalog pinned at 089b811ff34b5a8600f534fa8feba1329c0f8691: source-contract-cutset supported within source-audit scope, not an absent theorem; scoped-negative-memory unassessed; explicit-cost-minimax unassessed and designed for frozen configuration search rather than the fixed-setting ledger. No new method use, adoption, composition or extraction. P1 scalar-shift and P2 normalization-gate cartography and L2 finding bundle retain the failures. No new generalized certificate or second consumer assessed; alternative certificates remain unvisited, not authorized.

Stop hp26-spectral-transfer: L1/L2 both independently reviewed; frozen setting exhausted; certificate vacuous and no cost advantage; five-unit cap reached. no_continuation=true. All HP26 branches terminal upon acceptance; no L3, threshold relaxation, alternative certificate, additional settings or proof-development extension. Preserve initial decision target 2026-11-26T23:28:38.815504Z and final horizon 2026-11-27T05:18:25.798720Z. Cultivation and outstanding method reviews remain distinct; not pool-wide exhaustion or ideation authority. No schedule/model/budget, external repository or scientific scope changes.
