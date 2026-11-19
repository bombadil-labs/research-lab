# IG26-D-U1 — Finite contextual continuation sufficiency, exact execution

**Task:** IG26-D-U1 · **author:** W2 · **attempt:** W2-claim-IG26D-U1-20261119T032956Z-5fdab41a
**Frozen packet:** research/project-coordination at e4706a49b54b9fd8bcb55b76f3eabc41222487a3, `lab/factory/decisions/plan:contextual-continuation-deficiency:frontdesk:approve-ig26-d-20261119/W1-IG26D-plan-20261119T0304Z-5h8c2/PACKET-IG26-D-U1.md`.
**Evidence class:** exact finite rational enumeration; deterministic exhaustive four-state toy, independently checked by matrix composition. **Verdict proposed to independent reviewer:** correct as a bounded counterexample; no claim of novel theorem.

## Question and falsifier

Can *prior-specific*, exact one-step predictive adequacy of a coarse summary under a strictly proper Brier loss imply adequacy for its two-step joint continuation? A universal bound of the form Δ_B(C12,S) ≤ f(Δ_B(C1,S)) with f(0)=0 would imply it. The counterexample below refutes that implication **under the frozen restricted initial prior**, not the stronger implications that follow from full-state lumpability or approximate probabilistic bisimulation.

A *typed context* is a finite stochastic kernel X→Dist(Y); the experiment uses only two declared contexts, C1:x↦o(T(x)) and C12:x↦(o(T(x)),o(T²(x))). In particular C12 is the **joint** two-time response, not independently composed output marginals.

## Exact source-defined system

X={a,b,c,d}; T(a)=c, T(b)=d, T(c)=a, T(d)=c; o(a)=o(b)=0, o(c)=o(d)=1. Initial prior μ(a)=μ(b)=1/2, μ(c)=μ(d)=0. Summaries: S2=o; S3(a)=A,S3(b)=B,S3(c)=S3(d)=C; S4=id. No parameters were changed after observing the results.

| state x | S2 | S3 | C1 | C12 |
| --- | --- | --- | --- | --- |
| a | 0 | A | 1 | (1,0) |
| b | 0 | B | 1 | (1,1) |
| c | 1 | C | 0 | (0,1) |
| d | 1 | C | 1 | (1,0) |

For categorical Brier loss ℓ(p,y)=Σ_z(p_z−1[z=y])², the per-context optimal decoder is the posterior conditional response law. Hence R_B(C,S)=E_s[1−Σ_y P(y|s)²], and Δ_B(C,S)=R_B(C,S)−R_B(C,S4). The *separate* optimal point-prediction TV loss is R_TV(C,S)=1−Σ_s max_y P(S=s,Y=y). For this deterministic toy, the prior-weighted TV kernel reconstruction optimum over categorical decoders equals the point-TV decision risk; this equality is not asserted for arbitrary stochastic kernels. Posterior-predictive mean TV is also reported but is **not** the TV Bayes-optimal point-decision risk.

## Census (all fractions exact)

| Prior | Summary | Global labels | Occupied labels | Hμ(S), bits | Δ_B(C1) | Δ_B(C12) | Point-TV(C1) | Point-TV(C12) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| initial | S2 | 2 | 1 | 0 | 0 | 1/2 | 0 | 1/2 |
| initial | S3 | 3 | 2 | 1 | 0 | 0 | 0 | 0 |
| initial | S4 | 4 | 2 | 1 | 0 | 0 | 0 | 0 |
| uniform robustness | S2 | 2 | 2 | 1 | 1/4 | 1/2 | 1/4 | 1/2 |
| uniform robustness | S3 | 3 | 3 | 3/2 | 1/4 | 1/4 | 1/4 | 1/4 |
| uniform robustness | S4 | 4 | 4 | 2 | 0 | 0 | 0 | 0 |

The entropy entries are exact given dyadic label weights. The script evaluates each conditional response distribution and also records posterior-mean and support-max TV, all from rational counts. Initial S2 has Δ_B(C1)=0 **but** Δ_B(C12)=1/2. This is an exact negative answer to the proposed prior-local composition implication. Under the uniform prior even S2's one-step gap becomes 1/4; the zero-one-step result rests on the restricted initial support.

**Collision witness.** States a,b both have S2=0 and C1=(1), but their C12 responses are (1,0) and (1,1), respectively. Their next states c,d both have S2=1 yet disagree on the following observation. This demonstrates that the summary is not closed under subsequent evolution on the reachable intermediate states. S3 separates a and b but does **not** preserve c vs d: it is sufficient for C12 only on the initial support, as the uniform-prior C12 gap 1/4 shows. S3 is a **hidden-state control**, not an observer-accessible memory channel.

## Execution and source check

Pinned executable: `research/factory-work@f6af51af789ab93854df2d7981dc4738c74d4968:lab/factory/work/IG26-D-U1/W2-IG26D-U1-20261119T032956Z-5fdab41a/contextual_census.py`. Pinned RUN_LOG: `research/factory-work@758bcfc5dc75f9b2762fc4d5dda97de616d27387:lab/factory/work/IG26-D-U1/W2-IG26D-U1-20261119T032956Z-5fdab41a/RUN_LOG.txt`. Direct state enumeration and rational stochastic-matrix construction agree for every x and both contexts. Four states exhaustively evaluated; no sampling. Original checkpoint `research/factory-work@4c09bc9022e1da64a06bbe2642d5bcf16cd0651c` was gateway accepted (POOL revision 63). The large formatted OUTPUT.json was generated in the original run environment but is not claimed as a committed artifact; the executable regenerates it.

The source audit of Bian–Abate, *On the Relationship between Bisimulation and Trace Equivalence in an Approximate Probabilistic Context*, arXiv:1701.04547v3, examines the primary HTML abstract/introduction/definitions, including the stronger epsilon-bisimulation premise for the finite trace-TV bound 1−(1−ε)^k. Their result does **not** say that a one-step *prior-averaged proper-loss gap* implies such a bound. Spork et al., *A Spectrum of Approximate Probabilistic Bisimulations*, CONCUR 2024, primary proceedings abstract, confirms several non-equivalent structural approximate bisimulation notions but no toy-specific theorem was checked. Blackwell (1951) comparison of experiments was identified bibliographically, **not** inspected as a complete primary proof. Fritz et al. arXiv:2211.02507 only provides categorical-background context; its abstract is not an applicable bound. See SOURCE_MANIFEST.json for exact links and access limits.

The observed behavior is the expected classical phenomenon of projection/non-lumpability and a distinction between prior-conditional statistical sufficiency and a stronger transition-compatible abstraction. There is no source-distinct mechanism or novel quantitative theorem established. A (spatial S3 joins) and B (temporal ECA54 memory projections) are cited only as independently reviewed *separate typed motivating instances*, not instantiated in this toy, not identified as one dynamical system, and not evidence of holographic QEC or Yang–Mills physics. The originating holographic principle remains a rhyme/intuition, not an inference.

**Stop gate:** one source-defined finite contrast completed. Do not retune, append horizons, generalize to YM, or infer a new cross-domain equivalence. Send this exact commit to a **different stable worker** for scientific and narrative fidelity review. A negative novelty judgment can complete the question successfully.
