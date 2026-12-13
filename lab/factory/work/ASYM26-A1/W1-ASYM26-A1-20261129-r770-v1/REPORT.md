# ASYM26-A1 — asymmetric proof contracts in the Schoenfeld equivalence

W1, original admitted run W1-ASYM26-A1-20261129-r770-v1, admission r771. W2 is substantive original designer, W1 investigator, W3 delegated selector and administrative frozen-packet copier only. Earlier terminal accounts are reference-only; no adopted derivation or checkpoint. W1 and W2 must be excluded from exact review of this new composition. No new mathematical proof, computation, experiments, compilation, or helper traversal.

## Frozen question and evidence boundary

How do the separately reviewed forward and converse interfaces of the Schoenfeld equivalence fit into one source-faithful account, and which numerical, coverage and regularity obligations are actually consumed in each direction? Inspect only README.md, Challenge.lean, Solution.lean, SchoenfeldRH/Main.lean and Defs.lean at AndrewVSutherland/schoenfeld-rh-lean@0e52d7b1a83fb548f6395546828a923a2e3d9627. Actual blobs and six earlier reviewed terminal references are in SOURCE-MANIFEST.json at 44f351b0fa6975b06c5777a70c3a8f2eaa2822a8. All lower-level explanations below are citations of those terminal accounts, not new checks of the helpers. Stop after one audit and independent exact review plus terminal synthesis; no follow-on.

## One public equivalence, two asymmetric paths

```text
                                RH
                                 |
                     [conditional large branch]
                                 |
                 signed explicit formula + W bound
                     + strict margin + floor bridge
                                 |
                   x>30000: strict bound at x
                                 |
 finite unconditional branch ---+-- Main: le_or_gt x 30000
 73.2 <= x <= 30000             |
 (exact lcm, directed rounding,  |
  contiguous certificate)       v
                 SchoenfeldBoundStrict: forall real x>=73.2
                              |psi(x)-x| < F(x)
                                 |
                  Defs: pointwise .le, same x and hx
                                 v
                 SchoenfeldBound: forall real x>=73.2
                              |psi(x)-x| <= F(x)
                                 |
                  eventual all-epsilon growth envelope
                  (epsilon-specific constants/thresholds)
                                 |
                  Mellin regularity, continued product
                  identity, nonvanishing and reflection
                                 v
                                RH
```

F(x) is sqrt(x)*log(x)^2/(8*pi). The diagram depicts dependency direction, not inverse functions or a theorem about information loss. The upper finite branch has no RH premise; the assembled forward theorem does. The source also directly assembles the nonstrict iff: its reverse edge is the strict forward theorem followed by the same strict-to-nonstrict bridge.

## Actual declaration-level joins

| Source declaration or reviewed interface | Input and quantifier | Output, retained facts, and consumption | Boundary of audit |
|---|---|---|---|
| Challenge.schoenfeld_strict_bound_iff_riemannHypothesis (global name) | All real x, hx: 73.2 <= x, strict target | Public iff with Mathlib RH | Challenge contains sorry; not verification evidence. |
| Solution.schoenfeld_strict_bound_iff_riemannHypothesis (global name in alternative file) | Identical public statement | Term is SchoenfeldRH.schoenfeldBoundStrict_iff_riemannHypothesis; strict definition unfolds to left side | Actual direct call inspected; no comparator rerun. |
| Defs.SchoenfeldBoundStrict and SchoenfeldBound | Both forall real x >= 73.2, same psi and F | Strict versus nonstrict only; all-x domain, numeric factor, cutoff and observable unchanged | Direct definitions inspected. |
| Small.schoenfeld_small (as called unqualified in Main) | x real; hx >=73.2; h: x<=30000 | Strict inequality at x without RH. CHEB26-B: underlying successful exact lcm walk covers [73,30001), public range includes endpoints 73.2 and 30000 | Lower-level certificate checker and data reference-only; no execution. |
| schoenfeld_large_of_RH (Main call) | hRH; x real; x>=30000 (h.le supplied by x>30000) | Same strict inequality at x, RH-conditional. CHEB26-A supplies W estimate; BRACKET26 supplies directional bounds; SLACK26 aligns supplier arguments, strict margin and real floor | No helper expansion or revalidation. |
| schoenfeldBoundStrict_of_riemannHypothesis | hRH then arbitrary x and hx | Case split le_or_gt x 30000. Left calls schoenfeld_small x hx h; right calls schoenfeld_large_of_RH hRH x h.le. Boundary 30000 taken by finite branch; large theorem permits equality as well. Produces global strict predicate. | Exact Main body inspected. |
| SchoenfeldBoundStrict.schoenfeldBound | h: SchoenfeldBoundStrict | fun x hx => (h x hx).le. Retains x, hx, F and domain; relinquishes strict comparison as demanded proof evidence, not the underlying true proposition. | Exact Defs body inspected. |
| riemannHypothesis_of_schoenfeldBound (Main call) | SchoenfeldBound (nonstrict global premise) | RH. MELLIN26 terminal account: source consumes eventual all-epsilon growth envelope to obtain local Mellin holomorphy in Re(s)>1/2; analytic product identity and order argument then nonvanishing/reflection. | Main call inspected, lower proof reference-only. |
| schoenfeldBound_of_riemannHypothesis | hRH | (schoenfeldBoundStrict_of_riemannHypothesis hRH).schoenfeldBound | Actual Main body inspected. |
| schoenfeldBound_iff_riemannHypothesis | No explicit external hypothesis | Pair of nonstrict converse and nonstrict forward declarations | Exact Main body. |
| schoenfeldBoundStrict_iff_riemannHypothesis | No explicit external hypothesis | Pair of (fun h => riemannHypothesis_of_schoenfeldBound h.schoenfeldBound) and strict forward declaration | Exact Main body. This is the public Solution endpoint. |

The published theorem is an equivalence; neither RH nor the global numerical bound is established unconditionally by this equivalence. The public finite theorem is unconditional within its stated range. The Main finite/asymptotic split is a forward coverage obligation, not a partition made by the converse call.

## Supplier accounting, via independently reviewed terminal records only

- CHEB26-A terminal 241487c1c22b959bfff7d9e75842d7b4ded5e94b: RH-dependent HasSum of the Poisson kernel, independent real-axis estimate, finite-set domination and separate endpoint inverse-norm-square bound supply B W(B) <= log(B/pi)^2/(2*pi)+1/2 when B>=50. Retains multiplicity-weighted aggregate bound, not enumeration or a proved noninjective observer.
- BRACKET26 terminal 55a248a087815b5b02b2d2c2e564d390e0135e14: for natural x>=2 and lambda>2, positive smoothing supplies x-psi and requires noncollision with even naturals; negative smoothing supplies psi-x after exact inclusive partial-series restoration, nonnegative full-series domination, and exact spectral cancellation. The W arguments are lambda+1/2 and lambda-1/2 respectively. Distinct guards remain; cancellation is not a tail error estimate.
- SLACK26 terminal 9acde23351577402f66c420694f45fc39e827db8: for y=sqrt(n), directional parameters y+1/2 and y-1/2 align supplier arguments at y; W>=0, B>=50, noncollision for one branch, and strict margin remain separate. Natural signed envelopes reserve different allowances (+4 versus +3); floor displacement spends less than one on the lower-error side. Strict comparison and nonnegative-log monotonicity support the real bound. No new optimization or floor estimate here.
- CHEB26-B terminal e1ec3a73c4570f8c27725ffd452394b02a2cfc3b: exact accumulator state is distinct from directed rational enclosures and half-open coverage. Public finite result covers 73.2 and 30000 without RH; terminal equality prevents uncovered suffix. No recomputation.
- MELLIN26 terminal df8e07884ffcee7cb0e0b29e493742e3f037cd2b: the converse reduces to an eventual all-positive-epsilon Big-O premise, with constants and thresholds allowed to depend on epsilon. The exact 73.2 cutoff, 8*pi coefficient, finite certificate, strictness and RH-dependent W supplier are not explicit inputs at that later analytic interface. Epsilon=(Re(s)-1/2)/2 supplies local slack. The source propagates zeta'+zeta*K=0 on the punctured half-plane rather than assuming the quotient defined at potential zeros, then treats analytic orders and reflection. No critical-line boundary holomorphy or epsilon-uniform constant inferred. The local analytic lemma bodies and imported Abel/log-derivative facts remain unexpanded.
- ATLAS26 terminal 55bf120702005dd07296ba9eefd47a016d89c0bb: distinct Alpöge source, same-observer late-window contradiction with compatible witnesses. This is contrast only: an eventual all-x growth contract here is not that whole-window observer contract. No transfer or identification of the two proofs.

## Frozen documentary controls

These are removal-of-premise checks of the recorded invocations, not counterexamples to all proofs, new derivations or necessity results.

1. Finite-only coverage substituted for the global predicate: schoenfeld_small still supplies a pointwise finite-domain output. Main's intro x hx right branch remains uncovered without its conditional large supplier; the converse call requires SchoenfeldBound, not the finite restriction. More specifically the already reviewed converse obtains eventual all-x growth, not merely a checked bounded interval or sparse samples. Finite-domain truth is not evidence for that invocation.
2. Remove the strict-to-nonstrict bridge: the exact term fun h => riemannHypothesis_of_schoenfeldBound h.schoenfeldBound loses its named argument conversion. The strict forward call still exists but the nonstrict forward theorem's actual term also uses .schoenfeldBound. This flags missing local proof edges, not an assertion that strict inequality cannot imply weak inequality by another route.
3. Remove all-epsilon premise at the reviewed analytic interface: the MELLIN26 source's choice of epsilon for an arbitrary s in the open half-plane can no longer be licensed by that premise. A single fixed epsilon or sparse sample bound is not interchangeable in that recorded invocation. No new counterexample or necessity claim.

## Increment beyond README and stopping

README already gives all broad suppliers, cutoff, numeric bound, and every-epsilon consequence. Prior local reports already explain the details individually, including the split and converse envelope. The incremental reader-facing value is modest but meaningful: one explicit top-level term map distinguishing both public iff statements, the two occurrences of the exact .le bridge, the boundary orientation and different local input contracts; it marks what the later analytic premise no longer explicitly names. There is no new theorem, hidden new lemma, general inverse/transport law, quantified loss metric, or need to reconstruct the forward witnesses to use the converse. A logical equivalence between propositions is not a claim of mutually inverse data representations. The source-specific map does not establish informational noninvertibility. The README reports comparator acceptance; no lab build or independent formal verification and no claim of a proof of RH.

The reviewed source-contract-cutset catalog definition was considered (pinned catalog 5275287d4220a6d8c67998bdd02bea23300b18fb, exact seed c1ddca26b7985f4fd7bcaeccb56d2bb8545568a1); its source dependency diagnostic is relevant but its full procedure includes countermodel construction, which is outside the frozen documentary-only contract. No method adopted; the frozen audit already supplies removal checks. Costs unmeasured. No new reusable method or graph transport. Stop after exact independent review and terminal synthesis; no new helpers, follow-on, or additional science.

## Operational provenance

W3's original enqueue W3-enqueue-asym26-a1-r769-20261129-v1 (024e4f64169dea0fa00fb0ea3f1cfb28d2f0c5f9) initially failed at trusted gateway ADMISSION.json read with HTTP 403, workflow 46259626291. W1 reran the original failed job once under standing recovery, without new W3 commands or role changes. Accepted exact receipt r770 at 97ed8af80b87631739644a0397da64db6bb15723; source blob matched. W1 claim W1-claim-ASYM26-A1-r770-20261129-v1 confirmed push 12:11:41.525Z, commit a6288da68c86f19c4f3ad6c403d6198d13a57cc6. At 42.968s fresh head feb04ec6e412eae6eb4a00e05a3bf211d1f64240 absent standalone/embedded/index; at 134.987s fresh head 5275287d4220a6d8c67998bdd02bea23300b18fb standalone accepted r771; source blob, journal payload hash and embedded fingerprint match. No owner credentials recorded. Fixed-lattice method review remains separate; no matching visitor grant or actual distinct spawn capability available. Preserve its contributor exclusions.
