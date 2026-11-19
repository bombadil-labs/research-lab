# IG26-D-U1: Frozen finite continuation-sufficiency discriminator

STATUS: Planning packet only. No finite test has been executed or scientifically reviewed.
APPROVAL: Front-desk main@af73c4e6aa78c16007e9febd25352e76896a5fb8 approved IG26-D only from 4262934461c2e1da828c2deedd71d8e34d442eec, using the user's words: D: Test compressed descriptions. IG26-C and IG26-E remain unapproved.

## Original question and separation of domains
Does a compressed description remain adequate as a declared family of typed continuations grows or composes, and can a finite-budget description obey a nontrivial quantitative composition principle beyond Blackwell/Le Cam deficiency and approximate bisimulation? The holographic principle is an originating rhyme, NOT an assertion of QEC, AdS/CFT or bulk-boundary equivalence.
Reviewed A: positive 9-of-11 S3 class summary state-cost tradeoff, but nonzero response errors and constant transfer row-sum 60 that prevented backward marginal reweighting at the second spatial join. Exact research 66eec7540fc167afd4424c956d320aae8b91b785; independent review a2007394fce62d7caabab68682f61fa364586fb6; stop f4616ade162d8140ca76a9ee64c27cd93d7079f9.
Reviewed B: Rule54 temporal projection, 5.2805844% finite two-step conditional-Gini/histogram–delta TV improvement with 7 rather than 4 occupied labels; metric NOT Bayes-optimal TV decision risk, no novel causal-state/memory mechanism. Exact research 2411bc6db6be390d0dadfaa123d76178da383735; review f1a2fc0361793fa620d66b8b3bde3e10f13cf542; stop 3f9bed5375219b734cdf50b59493325a7d7a80ef.
A and B are TWO SEPARATE typed historical instances, NOT samples from one identified Markov system and NOT part of the newly executed toy.

## Abstract grammar, finite toy and controls (freeze all values)
General finite context grammar: objects are finite sets; an arrow K:X->Dist(Y) is a finite rational stochastic kernel. Constructors are identities, primitive deterministic/stochastic kernels, and typed composition L∘K. A context family is a declared finite list of such arrows and observables, never all imaginable contexts.
Executed toy: X={a,b,c,d}; deterministic time-homogeneous kernel T:X->X with T(a)=c, T(b)=d, T(c)=a, T(d)=c. Observation o:X->{0,1} has o(a)=o(b)=0, o(c)=o(d)=1. Prior mu(a)=mu(b)=1/2 and mu(c)=mu(d)=0. Its restricted initial support is essential. Do NOT alter it after seeing outputs.
Typed context C1: x maps to categorical Y1=o(T(x)) in {0,1}. Composite context C12: x maps to JOINT Y12=(o(T(x)),o(T²(x))) in {0,1}². C12 is NOT two independently optimized marginal responses.
Frozen summaries: S2=o (two labels globally); S3(a)=A, S3(b)=B, S3(c)=S3(d)=C (three labels globally, preserves o by deterministic postprocessing); S4=id_X (four labels). S3 uses a hidden fine-state distinction and is a cost/theoretical control, NOT an observer-available memory feature. Cost: global cardinality |im(S)|, plus explicitly separately reported entropy H_mu(S). Optional robustness control: the same fixed model under uniform mu_all on all X; no retuning.

## Proper scoring and decision risks
Proper prediction loss: Brier squared-probability loss ell(p,y)=sum_{z in Y}(p_z - 1[z=y])^2. For C and S compute R_B(C,S)=inf_{d:S(X)->Dist(Y)} E_{mu,C}[ell(d(S(x)),Y)], with separate optimal categorical decoder for EACH context. It equals E_s[1 - sum_y P(y|s)^2]. Define Delta_B(C,S)=R_B(C,S)-R_B(C,S4), a *prior-and-loss-specific Bayes-risk gap*, NOT general Le Cam deficiency.
Separately report genuinely Bayes-optimal point-decision TV: R_TV(C,S)=1-sum_s max_y P(S=s,Y=y), from predicting a point label. Do not label the conditional-Gini expression Bayes-TV. Optionally compute weighted kernel-reconstruction deficiency delta_mu(C,S)=inf_{D:S->Dist(Y)} sum_x mu(x) TV(C(x),D(S(x))) with exact finite optimization; if not computed, say so.
Use exact rational arithmetic, complete conditional output laws, pairwise same-summary/distinct-future witness, worst-case versus averaged error distinctions, occupied cardinality, and two independent execution methods (direct enumeration and transition-matrix composition). No floating-point-only claims.

## Predeclared falsifier and stop gate
Test whether Delta_B(C1,S2)=0 under only the fixed source prior implies Delta_B(C12,S2)=0. A universal composition bound using ONLY prior-specific one-step Delta and satisfying f(0)=0 would imply this. The candidate four-state model is INTENDED to provide a counterexample; predicted values are hypotheses, not pre-executed evidence. Compare S2/S3/S4 for C1 and C12 under Brier AND point-decision TV; check optional mu_all.
Explicitly check that initial-prior adequacy is not uniform over all X or over reachable intermediate states; no automatic Markov lumpability or epsilon-bisimulation conclusion. Known Bian–Abate tight trace-TV bound 1-(1-epsilon)^k assumes their approximate bisimulation premise, NOT just prior-local first-step risk. A negative for the naive implication is expected to be existing theory, not novel.
SUCCESS: exactly one reproducible four-state finite/cost comparison, exact witness, properly distinguished optimal decoder versus fixed histogram score, prior-art audit and independent different-worker exact-commit scientific AND narrative review. STOP after this one unit if the phenomenon is textbook Blackwell/Le Cam/non-lumpability/bisimulation, if full state or all contexts are needed to save a supposed bound, or if no source-distinct falsifier exists. Do not start a different CA/S3/YM/holography task or a broad theorem program.

## Source declaration and access limits
Blackwell (1951), Comparison of Experiments, https://doi.org/10.1525/9780520411586-009: bibliographic/abstract and modern exposition only, NOT full proof inspected.
Bian & Abate (2017), https://arxiv.org/abs/1701.04547: primary full HTML introduction and stated finite-horizon trace-TV theorem inspected.
Spork et al. (CONCUR 2024), https://doi.org/10.4230/LIPIcs.CONCUR.2024.37: primary conference abstract inspected; distinctions between approximate bisimulations, no toy-specific theorem checked.
Fritz et al. (2022), https://arxiv.org/abs/2211.02507: primary abstract on Markov-category causality/positivity only, not a relevant bound.
Channel ordering review (2025), https://pmc.ncbi.nlm.nih.gov/articles/PMC11764511/: secondary weighted Le Cam definition and decision-randomization criterion.
Shalizi–Crutchfield, https://arxiv.org/abs/cond-mat/9907176: causal-state prior art noted in accepted B independent review; recheck any new theorem.

After accepted research completion, queue one independent exact-commit review; no self-review. A result may be a valid exact negative and still be a completed task.
