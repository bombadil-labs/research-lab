# HP26 — What makes a spectral construction explanatory?

**Version:** 2026-11-25-v2. **Status:** source-pinned front-desk planning packet; not an admitted research result or an accepted portfolio authorization.

**Repository:** `bombadil-labs/research-lab`, repository ID `1457475334`.

**Origin:** Myk's current-chat request to plan a creative next research spike around Hilbert–Pólya and Connes, and to assess experiments for their contributions to the lab's reusable method graph. The attached message is motivation, not a mathematical source. The planning contributor is W2; this packet is not independent scientific review.

**Main source baseline:** `1c1a8ba6dbf33ddd23f6ac1213a12fff01f8bb1c`. **Coordination baseline:** `266a0646e228a18dfcd5c84b4b0d0bd171f7ec6d`, POOL revision 197. Read current CONTROL, ADMISSION, PROTOCOL, SEGMENTED_STORAGE, V4_WORKER_WAKE, METHOD_MEMORY and METHOD_CARTOGRAPHY before execution. This packet supplies scientific scope; it does not override those operational gates.

Companion files in `HP26-SPECTRAL-STRUCTURE/`: `SOURCES.json`, `DESIGNS.json`, `METHOD_REUSE.json`, `EVAL_DESIGN.json`, and `READINESS.md`. Source IDs below resolve through the manifest. Every research/review/plan/synthesis task must read its relevant section of this exact packet before working.

## 1. Central question and proposed yield

**When does a passage from arithmetic into spectral geometry explain structure, and when does it merely relocate information already supplied to the construction?**

Hilbert–Pólya is a motivating destination. The bounded program investigates the information carried by specific constructions and the obstructions to composing their maps. A successful spike can produce a reproducible implementation, a sharply localized missing estimate, a useful counterexample, or a reusable method with a tested scope. Discovery of a new operator is not a success requirement.

There are two independent assessments for each unit:

1. **Scientific yield:** what question was answered, refuted, narrowed, or left unresolved in the admitted mathematical setting?
2. **Reusable yield:** did the unit supply a procedure, representation-change contract, decisive obstruction, or diagnostic that can be tested on another object?

Neither assessment substitutes for the other. A known theorem can have explanatory value; that is not mathematical novelty. A collection of tags or additional graph edges is not evidence of reusable value. `No reusable extraction` remains a valid, sometimes preferable, outcome.

### Evidence vocabulary

- **Known mathematics:** an identified theorem or construction in the sources, with its actual assumptions and domain.
- **Reproduction:** a checked implementation or derivation of that source-defined object, with a pinned version and independently inspected output.
- **Explanatory model:** a deliberately simpler object that isolates a specific mechanism. Its correspondence to the source is an additional obligation.
- **Speculation:** a proposed bridge, unexplored route, or explanation without its required proof/evidence. It is retained as an unvisited frontier, not as an established transport.

The current Alpöge announcement and independent verification report are contextual sources [ALP-ANN, ALP-CHECK]. This packet does not assert that an exhaustive audit of that formal development has ruled out every spectral construction. The operator question stands on its own. No RH proof, new proof-equivalence, uniform convergence theorem, or formal Lean check is claimed by this plan.

## 2. Why this follows from the lab's reviewed work

The earlier RH26 portfolio is complete/stopped in canonical state. The relevant syntheses are immutable sources, not instructions to reopen their experiments:

| Earlier result | Consequence for HP26 |
|---|---|
| RH26-A: depth and defects depend on the retained arithmetic structure; unrestricted extensions can destroy a restricted invariant [LAB-A] | Record what defines an operator: its input, domain, metric, normalization and allowed changes. Test dependence on those choices. |
| RH26-B: identical real summaries can conceal distinct integer structure [LAB-B] | Equal spectra, equal traces, or equal Gram data do not automatically identify the underlying arithmetic object. Specify the requested observable before declaring equivalence. |
| RH26-C1: a full transform with boundary data can be invertible while a truncated observer is not [LAB-C1] | Carry measures, domains, kernels and boundary terms through Mellin/Fourier/log-coordinate changes. Distinguish detection from reconstruction. |
| RH26-C: finite controls and a source-specific loss ledger do not supply a uniform infinite claim [LAB-C] | Separate finite matrix correctness, approximation quality, and the theorem needed for a limit. |

Historical result reviews do not independently assess the later extracted method definitions. The method catalog currently contains unassessed extractions; use their original evidence and review them again in the new setting. Exact method references are in `METHOD_REUSE.json`.

HP26 does not revive old IG26-C/E, arbitrary Boolean-lift invariance, a stopped generic lattice exercise, or a Yang–Mills agenda. Its new objects are the cited spectral realizations, finite Weil-form constructions, and the source-defined prolate comparison.

## 3. Broad map: different destinations require different edges

The first map has five deliberately different examples:

| Family | Source to inspect | Distinction to preserve |
|---|---|---|
| An operator made by putting supplied zero ordinates on a diagonal | Explicit negative-control definition in S1 | Encoding supplied answers is not an independent derivation. |
| Bost–Connes arithmetic dynamics | [BC95], §6, Proposition 23 and Theorem 25 | A zeta partition function and a zero-ordinate spectrum are different observables. |
| Connes's adelic absorption construction | [CON98], §§III, VII, VIII | Missing spectral lines and a relative trace must retain their comparison object and sign. |
| Meyer's spectral interpretation | [MEY04], §§1–5 | A nuclear Fréchet-space realization is not automatically a self-adjoint operator on a positive Hilbert space. |
| Connes–Consani–Moscovici's finite construction | [CCM25], Theorem 1.1; §§2–6 | Quotient, metric and domain are part of the construction. Its numerical approximation question has separate obligations. |

The map is not a ranking of “more true” approaches. Each answers a different question. A full spectral package should record at least

`input provenance → algebra/representation → space and metric → operator and domain → observable/trace → comparison map → limiting claim`.

In addition to algebraic/geometric tags, index direction, what is preserved, what is forgotten, whether a target is used as input, and which assumptions are unresolved. Equal endpoint names are insufficient to compose two edges.

### Three creative hypotheses to test, not announce as discoveries

**H1 — The meaningful carrier may be a package rather than an operator alone.** A trace, cyclic vector, quotient, grading, or metric can carry information absent from an unmarked operator. Test the smallest concrete instances before trying to unify the source constructions. This is informed by existing operator-algebra and spectral-representation ideas, not a claim to invent them.

**H2 — The arithmetic contribution may be measurable through interventions.** If an approximation changes when a prime contribution is removed, this is more informative than a fit alone. But changing interval size also changes the observer. Hold one fixed while changing the other; never interpret a simultaneous change as a clean arithmetic effect.

**H3 — An approximate route can be useful before it becomes an exact correspondence.** A cheap approximate vector might identify the expensive operator's relevant direction, or expose the spectral gap that prevents a stable transfer. Test approximation cost, residual, gap, alignment, and retained input together. An approximation that loses its required data is not a reusable shortcut.

## 4. Question S: what does a spectral realization preserve?

**Question ID:** `hp26-spectral-carriers`.

### S1 — A source-audited atlas with two discriminating controls

**Kind:** bounded discovery/research. **Initial unit:** yes. **Scope:** exactly the five rows in §3, plus [BUR98] for the positivity/functional viewpoint. No survey expansion beyond a necessary cited definition.

**Algorithm and artifacts:**

1. For each row, write a declaration card with the actual input, target quantity, operator, space, domain, metric/duality, multiplicity convention, trace or functional, theorem locator, assumptions, and unproved step. Use `unknown` when a source does not justify a field.
2. Draw only source-supported directional maps. Label an exact representation, a one-way reduction, a lossy summary and an analogy differently. Record any change in object category, such as Fréchet space to Hilbert space, as an obligation rather than an inferred edge.
3. Run the two controls below using exact symbolic arithmetic or elementary identities. Their purpose is to test the proposed *classification*, not to manufacture a new theorem.
4. Answer one concrete explanatory question: which of the five constructions could answer a question about zero locations, which could answer a question about multiplicities, and which require a retained trace/functional to do so? Cite the specific declaration supporting each answer.
5. Produce `ATLAS.json`, the two control scripts/outputs, an input-dependence ledger, and at most three candidate transport/obstruction records.

**Control S1a — partition function versus target spectrum.** Use the source Hamiltonian `H e_n = log(n) e_n` and arithmetic isometries `S_b e_n = e_(bn)`. Check the commutator on a basis and the convergent heat-trace identity for real beta > 1. Report the spectrum and the partition-function observable in different fields. Compare with `D e_j = gamma_j e_j` whose input file contains precomputed ordinates. The latter has exact target agreement by construction; the input audit must catch it. The diagonal control does not disprove the possibility of an independently defined operator.

**Control S1b — support, weight, and operator multiplicity.** Freeze support `{2,5}` and two positive weight vectors `(1,1)` and `(2,3)`. Construct the two weighted two-point Hilbert spaces and multiplication by the coordinate. Inspect an intertwining unitary, the ordinary operator trace, and the marked-vector/weighted functional. Predict before execution which observables distinguish the weights. This is an exact finite control for information loss, not a critique of a source construction until an actual source map has been matched to it. Do not identify a scalar measure's atom weight with an eigenspace dimension without checking the representation.

**Falsifier:** a declaration card or transport assertion fails if its required metric, multiplicity, domain, trace sign, or input independence is absent; revise or reject that assertion. A universal claim of interchangeability is falsified by a valid same-summary/different-observable witness.

**Reusable candidates:** a spectral-realization declaration card; an input-dependence audit; a “marked functional retained” transport guard. A plausible second consumer is a finite moment-reconstruction or graph-spectrum problem; the candidate must pass one non-zeta test before it is recommended for reuse.

**Stop:** one atlas, two controls, one exact independent review. If the distinctions add nothing beyond already indexed material and no concrete false inference is prevented, record no leverage and close the question. No automatic S2 or literature crawl.

## 5. Question P: what do the prime contributions actually do?

**Question ID:** `hp26-prime-spectral-model`.

### P1 — Faithful finite implementation, with independent construction checks

**Kind:** bounded research. **Initial unit:** yes. **Exact source:** [CCM25] v1, §§2–5; formula locators in `SOURCES.json`. The source's reported numerical settings in §6 are a reference benchmark, not the required size of this pilot.

**Frozen pilot:** lambda = 3; N in `{4,8,16}`; working decimal precision in `{80,160}`. At most one extension to N = 32, only after all smaller cases pass. Report that these are bounded pilot settings; do not present them as reproduction of the paper's high-accuracy table. No zero ordinates enter matrix assembly, eigenvector selection, normalization, cutoff choice, or stopping rules.

Here “held out” means withheld from this implementation's construction stage. The source model and its published experiments are already known; this is not a fresh statistical holdout or a claim that the model's historical discovery was blind to the zeros.

**Implementation sequence:**

1. Transcribe the chosen source conventions into a short ledger before coding: multiplicative measure, Fourier sign and scale, zero extension, endpoint evaluation, parity, matrix index ordering, and quotient map.
2. Build the finite Weil matrix from its arithmetic and archimedean terms. Use the source's explicit convolution/basis formulas for the primary implementation. Independently evaluate a fixed cross-check set of entries from the defining integrals, handling the removable endpoint singularity before quadrature. Cross-check indices are `(0,0), (0,1), (1,1), (1,-1), (N,N), (N,N-1)` in the signed basis; deduplicate if needed.
3. Compute the bottom eigenpair, the next eigenvalue, parity error, and endpoint-normalization denominator. Apply the source construction only when its prerequisites resolve at the available precision. No replacement eigenvector is chosen to improve target agreement.
4. Represent the quotient explicitly. Record the induced operator `A` and positive quotient metric `G`. Verify the identity `G A = A* G` at increased precision, and independently inspect the Hermitian representative obtained from `G^(1/2) A G^(-1/2)`. Keep the ordinary Euclidean residual as a separate diagnostic. Do not silently replace an operator with its Hermitian part.
5. Freeze matrix files, conventions, source hashes and implementation commit. The source operator includes both the finite quotient and the unchanged complementary scaling modes. Include the tail values `n*pi/log(lambda)` for `|n| > N` when selecting its five lowest positive values; retain component labels and multiplicities. Do not silently compare the quotient spectrum alone with the full operator. Only then compare with held-out zero ordinates, labeling missing or unresolved candidates. The target lookup is an evaluation operation with its own provenance.
6. Report entry discrepancies, matrix/eigenpair/metric residuals, minimum positive metric eigenvalue, condition estimates, parity, precision stability, error by target index, and costs by phase. Store enough data to rerun without target files present.

**Controls:** independent integral versus closed-form entries; 80 versus 160 digits; a nontrivial basis change with metric transformed accordingly; a known small positive-metric matrix pair to check the implementation; the S1 diagonal-input warning. Basis changes are implementation controls, not different scientific attempts.

**Acceptance convention:** set relative residual tolerance `10^-30` for the high-precision algebraic checks and require stability of reported spectral values to at least 20 decimal places between the two precisions, or report fewer supported digits explicitly. Quadrature/entry errors must be bounded or conservatively estimated and propagated into the interpretation. These thresholds test implementation quality; they do not certify an infinite theorem. If the metric is too ill-conditioned to support the requested checks, report an unresolved numerical gate and stop rather than projecting away the problem.

**Falsifiers:** inconsistency between the two matrix constructions; a missing theorem prerequisite; unresolved parity or gap; failure of the weighted-adjoint identity after conventions are checked; target leakage; apparent agreement that disappears on precision increase. These can invalidate the implementation or its interpretation without falsifying the source theorem.

**Reusable candidates:** metric-aware spectral validation; a target-blind construction/evaluation split; a quotient-and-boundary provenance adapter. A graph-Laplacian or weighted finite-element generalized eigenproblem is a possible second consumer, subject to its own hypotheses.

**Stop:** one verified implementation or one precise blocker, then independent exact-commit review. One bounded debugging pass is allowed; repeated nonterminal attempts require decomposition through the ordinary gateway. Increasing size or precision beyond the stated cap is not an automatic continuation.

### P2 — Prime intervention versus observer intervention

**Conditional continuation:** only after P1 and its exact review establish a stable baseline. Use the largest *already validated* N, capped at 32. No additional spectral fitting.

**Prior-art gate:** [CC21] already studies prime-contribution interventions and positivity. P2 must first identify what the observer-controlled comparison of the later finite construction would add, or a reusable diagnostic it can actually validate. If it merely repeats that earlier experiment, close P without P2. The intervention idea itself is known.

**Frozen experiments:**

- Source-family comparison at lambda squared in `{12,13,14}`, holding N and precision fixed. Record all changes in the operator, not just which prime terms appear.
- At the fixed endpoint lambda squared = 14, compare the full matrix with a matrix omitting only the p = 13 contribution, and with a matrix omitting all finite-prime contributions. The latter two are controlled modifications; they are not the original arithmetic model and inherit no unverified theorem assumptions.
- Include a sham intervention that reorders summation without changing terms. It should agree within the independently estimated numerical error.

For each condition recompute every object that actually depends on the matrix, including the quotient metric and its prerequisites. Repeat P1's construction and precision checks at each new lambda; validation at lambda = 3 does not validate another parameter setting. Compare the first five positive candidates using the same quotient-plus-tail rule and a fixed ordered comparison, report any unresolved crossings, and also compare matrix norms and bottom-eigenvector angles. If a modified model fails the source prerequisites, that is an intervention outcome; do not force its spectrum into the same interpretation.

**Interpretation:** differences resolved above numerical error identify sensitivity within this finite family. They do not establish that a prime uniquely “causes” a particular zero, that prime effects are additive, or that more primes alone explain a simultaneous observer change. Report no resolved effect when that is the result. Do not convert matching digits into an invented probability of coincidence.

**Reusable candidate:** a matched-observer intervention protocol separating information-source changes from representation changes. The method is useful only if it actually distinguishes an implementation invariant, an observer effect, and an input effect in the frozen cases.

**Stop:** the six conditions (three source-family, two modified, one sham) and one review. No parameter search, extra prime removal grid, or optimization objective added after looking at the answers.

## 6. Question L: can a proposed bridge carry a useful certificate?

**Question ID:** `hp26-spectral-transfer`.

### L1 — Extract the real missing links before trying to cross them

**Kind:** bounded source-defined discovery. **Initial unit:** yes. **Sources:** [CCM25] §§7–8, [CC21] §3 and its relevant cited declarations, and the local/global distinction in [CON98]. Read actual declarations, not the introduction alone.

**Exact deliverable:** a dependency map with at most twelve substantive nodes and two candidate routes:

1. the finite matrix/quotient route toward a common limiting spectral object;
2. the source-defined prolate approximation route toward the relevant low mode and transform.

For each arrow record its domain, normalization, parameter quantifiers, comparison maps between spaces, topology, theorem status, and exact source locator. Separate a proved auxiliary approximation from an unproved identification with the eigenvector one needs. Inspect whether taking N to infinity at fixed lambda and then increasing lambda has the same justification as a chosen diagonal sequence; do not infer interchangeability.

Use the earlier `source-contract-cutset`, `operator-change-of-representation` and `scale-quantifier-budget` methods as candidate diagnostics, not as proofs of new facts. Identify the smallest set of missing obligations blocking the desired conclusion. An estimate that does not supply the needed topology or normalization does not close an arrow.

Do not treat a familiar method name as applicability. For example, the existing `representation-interface-gate` is scoped to positive smooth densities; its retrieval does not authorize a spectral-space application. The `normalization-ledger` is likewise scoped to normalized finite laws. A new spectral adapter requires its own definition and assessment. `METHOD_REUSE.json` records these blocked or adaptation-only retrievals explicitly.

**Checks:** give one finite example illustrating why a positive compressed form need not establish positivity on an enlarged space, and one domain/normalization example showing why comparing matrices without their embedding data is insufficient. These are inexpensive explanatory controls inside the audit, not separate research units. State exactly which source inference they do and do not challenge.

**Falsifier:** an alleged gap disappears under an actual source theorem, or an alleged proved arrow has an unmet condition. Correct the map in either case; a tidy graph is not a reason to preserve an erroneous distinction.

**Decision:** determine whether L2 can compute a source-faithful finite comparison within the existing limits. If it cannot, preserve the exact obstruction and close this route. A prerequisite result or review that has not yet arrived is a waiting dependency, not a scientific obstruction or no-leverage verdict. Preserve that conditional obligation. Do not replace the hard bridge with an arbitrary lookalike kernel.

**Reusable candidate:** a convergence-obligation cutset with explicit state carriers; a rule preventing “each approximant has property P” from becoming an unsupported claim about a different limit object. No generic theorem is renamed as a new result.

### L2 — Prolate-to-Weil alignment, priced as a possible shortcut

**Conditional continuation:** requires accepted exact reviews of P1 and L1 and a source-faithful construction frozen by L1. This is the most exploratory unit. Its purpose is to distinguish a useful finite approximation from a picture that hides instability.

**Frozen domain:** lambda in `{3, sqrt(14)}`; N in `{16,32}`, with N restricted to values P1 actually validated. At most four pairs. Every exact `(lambda, N, precision, conventions)` setting requires P1's construction, metric and stability checks; an N validated at lambda = 3 does not validate the sqrt(14) setting. Reuse an independently reviewed P2 check only when the whole setting matches, or perform the already required setting checks inside L2's existing effort bound. Otherwise omit that pair with a reason; do not increase the pair, precision or unit cap. If only N = 16 passed, use it alone. No new infinite-limit claim.

**Algorithm:**

1. Implement the specific low prolate modes and zero-integral combination referenced in [CCM25] equations (7.5)–(7.6), after checking their normalization and domain in the source. A proposed independent numerical route is an even orthonormal Legendre basis for the dimensionless Sturm–Liouville operator, using the polynomial three-term recurrence for multiplication by the coordinate. Use 32 and 64 even basis functions as the two truncations. Verify mode indexing and quadrature independently; do not infer full-Fourier invariance from an assertion about a compressed transform.
2. Apply the source arithmetic summation map to the compactly supported approximation and project it into the *same* finite Fourier space used by P1. Split numerical integration at support-induced breakpoints. Account separately for prolate discretization, arithmetic-sum truncation (if any), projection, and floating-point errors.
3. For a normalized projected candidate v, compute its angle to the true finite bottom mode, its Rayleigh quotient mu, residual `r = ||W v - mu v||`, and separation `d = min_(j>0) |epsilon_j - mu|`. Where d is resolved and positive, compare the elementary finite eigenbasis residual/angle estimate with the directly measured angle. Floating estimates are not rigorous enclosures unless the error bounds justify them.
4. Compare with a normalized constant vector and a fixed Gaussian projected into the same space. Keep all three controls independent of the target zeros. If the source candidate is nearly zero after projection, record a failed normalization gate.
5. Measure the costs of building the approximation and evaluating the residual separately from the full eigensolve. The reference bottom mode and separation computed from the full spectrum are benchmark information; they cannot be treated as free inputs to a claimed cheaper algorithm. Any deployable certificate needs an independently available gap bound or must charge for obtaining it. Any reuse claim must include the retained arithmetic matrix/action, projection data, accuracy target and validation work. A vector that takes longer to build and validate may still be explanatory but has not demonstrated an algorithmic saving.

**Falsifiers:** unresolved discretization errors; no gap allowing a useful residual bound; alignment no better than controls at the chosen accuracy; sensitivity to normalization not accounted for; cost exceeding the direct method without another demonstrated use. An uninformative bound is a result, not permission for an unlimited search.

**Reusable candidate:** an approximate-route certificate coupling residual, spectral separation, carried data and total cost. A second consumer could be a low eigenspace of a graph Laplacian. Transfer must be demonstrated on an actual finite test; analogy alone stays indexed as analogy.

**Stop:** the four-or-fewer frozen pairs, two controls, one review, and a decision on explanatory or reusable value. No growing cutoff campaign and no proof-development project hidden inside this unit.

## 7. What must come back to method memory

Each admitted unit uses the existing `METHODS.json` and cartography schemas. Workers do not write the shared catalog, graph or POOL directly.

At the beginning, retrieve by relevant concepts, known algorithm names and map direction. At completion, record the actual use and cost of the retrieved method, or explain why its preconditions were not satisfied. Candidate records should retain:

- representation before/after and the concrete object;
- operator domain, measure, metric and quotient data where applicable;
- marked functional, multiplicity convention and normalization;
- exact source/result/review commits;
- information preserved and forgotten, including any retained original input;
- what next operation becomes possible and what remains blocked;
- evidence class, unknowns, failure modes, and known prior-art anchors;
- discovery, retrieval, adaptation, execution and validation costs separately.

Suggested retrieval handles include **Hilbert–Pólya, Bost–Connes, Weil explicit formula, Mellin transform, Fourier transform, GNS construction, Rayleigh–Ritz, generalized eigenproblem, prolate spheroidal wave functions, Sturm–Liouville, trace formula, nuclear Fréchet space, inverse spectral problem, quotient metric, multiplicity, and information loss**. A named algorithm is a navigation aid; its name does not establish that its hypotheses hold here.

New concept IDs are local candidates until validated/projected through the existing system. Reuse the existing IDs for `operator`, `analysis`, `arithmetic-function`, `smooth-observer`, `information-loss`, `composition`, `counterexample`, and other genuine matches. Do not retag an operator-space issue as `integer-lattice` merely to create a connection.

### Candidate value test

A reusable extraction should identify an actual second consumer, its required inputs, and a nontrivial check that could fail. Assess applicability and cost alongside correctness. A negative result can contribute a precise blocked edge, but an untested guess at the cause cannot be promoted to a general no-go theorem. Do not promote historical method extractions merely because their source results were independently reviewed.

The final synthesis should report **findings, reusable procedures, blocked transfers, unvisited possibilities, and unresolved obligations** separately. Preserve distinct pending siblings until reviewed or stopped by an actual gate. Link every adopted conclusion to its immutable original evidence and independent review.

## 8. Executable scope, sequence and exit

This is a maximum of **three initial scientific units plus two conditional continuations**: S1, P1, L1, then P2 and L2 only when their prerequisite reviews justify them. Reviews and synthesis are additional required workflow tasks, not new scientific attempts. A speculative replacement of one unit is not an extra unit.

S1 and P1 can start independently after ordinary planning/admission. L1 is the third initial unit, subject to the existing two-scientific-task limit. P2 requires P1's accepted review; L2 requires P1's and L1's accepted reviews and the frozen source mapping. The scientific cap remains five even if tasks are renamed or divided for execution recovery.

**Cross-question handoff:** L2 belongs to `hp26-spectral-transfer`. Its continuation parents remain completed tasks in that question, as the gateway requires. Record P1's exact result/review as an additional prerequisite, using real admitted review task IDs in `depends_on` when available; do not forge a cross-question `parent_task_ids` lineage. If those task IDs or reviews are not available yet, retain the unadmitted conditional obligation and report the waiting dependency. Do not declare `no_continuation=true` merely because another approved sibling is still working.

Use existing workers, cadence, models, locks, checkpoint requirements and independent-review rules. Planning is not permission for W2 to independently review an adapter or written argument W2 contributed here. Reviewers must inspect exact original sources and immutable target commits. An assistant review is not human mathematical peer review.

No new agents, paid compute, costly Actions, public publication, contact, schedule/model/cost changes, or new shared-state writer are authorized by this packet. Local CPU work must fit the existing wake/lease limits; checkpoint substantive progress through the gateway. The numerical design is intentionally small. Stop/decompose under the existing repeated-failure rules rather than escalating resources.

**Timing:** preserve the recorded RH26 target `2026-11-27T05:18:25.798720Z`. If the next spike is admitted promptly, a 24-hour initial decision window leaves time for review and synthesis inside that existing horizon. Do not reset the horizon automatically after a delay. Once reviews and synthesis are due, finish them before considering any new branch of inquiry. Stop earlier on genuine exhaustion or the existing two-consecutive-no-leverage gate.

**Completion condition for the spike:** all admitted units have terminal dispositions, every scientific result has its own exact independent review, the three question syntheses reconcile positive/negative results and method candidates, and all graph projections remain attributed to their evidence. A concrete explanation of why an attractive bridge fails is a valid final product. A new operator or a new theorem is not required.

### Frontier retained but not queued

Berry–Keating models, de Branges spaces, stochastic-process reconstructions, generalized L-functions, quantum simulation, and a universal proof-search algorithm may be useful future comparisons. They are outside this bounded portfolio. Encountering their names does not admit them. A future extension needs a distinct evidence-derived question and the ordinary authorization/stop gates; it cannot be justified by edge count alone.

## 9. Operational handoff

This planning packet is intended for the existing front-desk `authorize_portfolio` path, which pins a packet on main and creates bounded planning tasks. Merging the packet only makes its reviewed design available on main; it does not submit an authorization or start research. The graph-cultivation companion likewise remains a proposed implementation design after merge. Do not submit a worker command pretending to be FRONT_DESK. The observed gate and artifact-readiness snapshot are recorded in `READINESS.md`.

As of revision 197, the older W3 ideation task is still running in canonical state. The gateway's current portfolio transition accepts `running` or `awaiting_approval`, not `ideating`. An elapsed lease does not establish terminal scheduler status. A valid ordinary reconciliation or owner finalization is required before admission; no POOL edit or protocol bypass is part of this packet. Retain this plan without starting its science until an accepted authorization receipt exists.
