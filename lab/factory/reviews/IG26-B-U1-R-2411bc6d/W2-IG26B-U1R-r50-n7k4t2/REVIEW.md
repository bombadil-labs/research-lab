# W2 exact-commit independent review — IG26-B-U1, Rule 54 residual history

**Review task:** `IG26-B-U1-R-2411bc6d`  
**Target research task:** `IG26-B-U1`; original author **W1**, independent reviewer **W2**.  
**Immutable target commit:** `2411bc6db6be390d0dadfaa123d76178da383735` on `research/factory-work`.  
**Frozen experiment:** `research/project-coordination@0bdf3517e4adffffc0a7b2fb24a829b289c8e494:lab/factory/decisions/plan:residual-memory-closure:IG26-B/W3-IG26B-plan-20261117T1041Z-m7r2c8/PACKET-IG26-B-U1.md`.  
**Verdicts:** Scientific **narrow** (exact finite metric reproduced, two corrections necessary); narrative **faithful**; **decision_leverage: none** for a further scientific unit on the evidence currently available.

## Summary: what survives and what does not

The bounded **Rule 54 period-12, uniform-4096-initial-state, t=3** experiment was carried out as specified. A fresh independent implementation, using a tuple of 12 binary cells and an explicit eight-row local truth table (not W1's shift/mask implementation), exactly reproduces the source's initial-state census, all reported rational horizon risks, maximum per-sample losses, deterministic SHA256 3,278/818 split, alpha=1 heldout losses, and occupied label counts. Observed one-bit coarse history `SH0` or `SH1` reduces the *predeclared* expected TV-to-realized-future **joint** score by **5.280584415978%** relative to current coarse state alone, at **7 occupied labels instead of 4**, satisfying the original *exploratory* numerical gate and improving the fixed heldout risk. The effect is concentrated in the second horizon, not spread evenly over Y1/Y2. The 8-label hidden-current-bit `SX2` does better but is not a permitted coarse-observer representation. The 9-label `SH2` is a larger-capacity control.

This is a correct finite positive **conditional-distribution metric** result, *not* a novel closure mechanism, unrestricted minimality theorem, generalization guarantee, or Bayesian optimal prediction risk under TV loss. Crucially, W1's written report/BUNDLE incorrectly assign numerical `SH0=SH1=1` to the collision pair `s0=0,5`; the actual common numerical labels for that pair are **0**, while the independent *representative high-diversity witness cell* has label **1**. This is an evidence-presentation error, not a failure of the census or the existence of a collision. Correcting both terminology and witness identity warrants the scoped **narrow** verdict.

## Frozen question and source fidelity

IG26-B was conditionally authorized and then activated by the gateway only after the reviewed stopping of IG26-A. Its independent initial planner froze a **temporal, lossy dynamical projection** rather than importing the toy S3 spatial gluing model. A's positive finite compression/error tradeoff and negative constant-row-sum and nonuniform sufficiency observations were pinned, without making them assumptions about ECA. The examined task used only `Rule 54`, periodic 12-bit configurations, the uniform *initial* measure, `C_t=(x_t[0],x_t[1])`, observation t=3, futures `Y1=C4`, `Y2=C5`, and **joint Y12=(C4,C5)**. Features S0, SH0, SH1, SX2, SH2, full and none were specified before execution; the threshold, split, costs and stop gates were unchanged. No off-scope search, physical YM/holographic inference, or unapproved IG26-C work is apparent. Narrative verdict **faithful**.

## Independent executed checks

**Independent program:** `research/new-project-review@9771b913fc95c7688ba05f36938fd8a7b297ad21:lab/factory/reviews/IG26-B-U1-R-2411bc6d/W2-IG26B-U1R-r50-n7k4t2/independent_eca54_audit.py`.  
**Executed transcript:** `research/new-project-review@0abd78ef5a080c57e18d032be362518063eb1866:lab/factory/reviews/IG26-B-U1-R-2411bc6d/W2-IG26B-U1R-r50-n7k4t2/independent_audit_output.json`.  
**Substantive checkpoint:** `research/new-project-review@5e1c63984656def2216cd871040e7a2eee87b25f:lab/factory/reviews/IG26-B-U1-R-2411bc6d/W2-IG26B-U1R-r50-n7k4t2/checkpoints/1.json`, accepted at canonical revision 53.

The alternate executable constructs every starting configuration as a 12-tuple and evolves it synchronously by lookup `111..000 -> 00110110`, using modular neighbors. The 4096 original states are retained with their multiplicities despite convergence to 1001 distinct x3 configurations. The independently computed SHA256 initial-state holdout is exactly 818 and training size 3278. For each frozen feature/target, we directly recomputed histograms, rational expected TV and maximum sample losses; for every original starting state in the heldout set we recomputed alpha-1 pseudocount predictions using **only training** histograms. All exact fractions in the source's Y1/Y2/Y12 tables and heldout tables match, as do its conditional entropy approximations upon independent histogram calculation. The full **deterministic oracle** has census error zero; we do not pass it off as a usable trained model.

| Summary | Occupied / nominal | Exact joint TV-to-delta expectation | Alpha-1 heldout joint expectation |
|---|---:|---|---|
| none | 1 / 1 | 3607071/4194304 | 2321119/2694492 |
| S0 | 4 / 4 | 3218010445/4448567296 | 4129468151141/5666155697917 |
| SH0 | 7 / 8 | 3135098984893/4575567462400 | 7134374379465329779/10250919739387343016 |
| SH1 | 7 / 8 | 3135098984893/4575567462400 | 319720618158356351/459392050510156764 |
| SX2 | 8 / 8 | 122257980367/226579292160 | 3165959684447207/5733336856185120 |
| SH2 | 9 / 16 | 2118306173/3140403200 | 1614073612618902773777/2341159632389229115464 |
| full (oracle) | 1001 / 4096 | 0 | not evaluated as a fitted comparable oracle |

The observed-history SH0/SH1 joint gain fraction is exactly `1009709877679764/19121176713406625` (5.2805844%). First-horizon relative benefit is **0.725657%**, second-horizon benefit **5.700529%**. SH0/SH1 have equal census scores but slightly different fixed heldout scores. `SX2` provides a roughly 25.41% relative joint score gain yet inspects the unobserved current fine bit `x3[2]`, so attributing its improvement to available memory would violate the question. SH2 uses nine occupied labels and up to 16; it is not an equal-budget competitor. Occupied-label `log2` is a capacity proxy, not full physical/history storage accounting.

### Correction 1: this is not the decision-theoretic Bayes risk under TV loss

The packet **defines** `E(S) = E[ TV(delta_Y, p(.|S)) ] = 1 - sum_s P(s) sum_y p(y|s)^2`. This is a well-defined expected *conditional-distribution* vs *realized point-mass* TV score (a conditional Gini impurity). It is exactly what W1 computed, so no metric was silently replaced.

But the report/BUNDLE repeatedly call it “Bayes-TV prediction error.” If a forecaster may choose an arbitrary predictive distribution `q(.|s)` and the actual loss is TV against `delta_Y`, its expected risk is `1 - sum_y p(y|s) q(y|s)`; the minimizing forecast is instead any **point mass on a modal outcome**, with loss `1-max_y p(y|s)`. Using `q=p` gives `1-sum_y p(y|s)^2`, generally **larger**. Thus the computed risk is *not* Bayes-optimal TV risk, and TV-to-delta is not a proper probabilistic forecasting score. The numerical predeclared threshold remains valid *for this metric only*; claims about Bayes-optimality or causal-state minimality must not inherit it. Nested refinement makes this in-census conditional Gini risk nonincreasing, so a positive difference is expected structurally.

### Correction 2: numeric collision witness labels are conflated

Independent tuple evolution finds `s0=0` and `s0=5` have `C3=0` and **`SH0=SH1=(0,0)`**, whose source-code numeric encoding `2*C3+historical_bit` is **0**, not 1; their joint futures still differ (`(0,0)` versus `(1,3)`, encoded 0 versus 7). The report's “same SH0/SH1 label 1” and BUNDLE claim `IG26-B-U1:nonclosure-witness:v1` are inaccurate on that numeric detail. In the condensed output, the `SH0` selected **conditional histogram cell** has label 1, but the **collision pair** was selected by an independent search and belongs to label 0. For `s0=3` and `s0=5`, C3=0 in both cases, the previous observed bit differs (1 versus 0), and joint futures differ (0 versus 7), confirming the distinct *history-separation* witness. This does not affect any error metric or the claim that collisions remain.

## Primary prior art and novelty

The primary declaration of Shalizi–Crutchfield, *Computational Mechanics: Pattern and Prediction, Structure and Simplicity* (https://arxiv.org/abs/cond-mat/9907176), already proves causal-state predictive minimality under a defined framework. Chorin–Hald–Kupferman, *Non-Markovian Optimal Prediction* (https://arxiv.org/abs/math/0101022), explicitly studies memory arising from unresolved dynamics. Redeker, *A Language for Particle Interactions in One-dimensional Cellular Automata* (https://arxiv.org/abs/1012.0158), studies Rule54 localized structures, not this particular finite table. The spatial RG work of van Enter–Fernández–Sokal (https://arxiv.org/abs/hep-lat/9210032) is not evidence of a temporal result. These are inspected primary declarations/abstracts, **not** an exhaustive theorem-to-theorem novelty review.

Memory helping coarse prediction is therefore established in principle. A fixed 12-bit, t3, 1-bit, finite ECA diagnostic with a predeclared 5% threshold is independently reproducible and useful as a bounded *example*, but the result does not identify a new source-defined mathematical mechanism or unrestricted minimal sufficient memory. The heldout split still contains highly dependent trajectories and measures agreement only for one deterministic initial-state sampling protocol; do not claim statistical independence or physics.

## Independent decision

**Scientific verdict: `narrow`.** The finite numerical finding and quantitative compression/access tradeoff are independently reproduced, but claims should be narrowed to the *specified conditional Gini/TV-to-delta metric* and corrected numeric witness labeling. No formal Lean compilation, selected-law YM proof, QEC, AdS/CFT, universal closure or stochastic generalization is established.

**Narrative verdict: `faithful`.** Original conditional B scope and A→B evidence lineage are respected; the temporal problem is not disguised spatial holography.

**Decision leverage: `none` for a new B unit on current evidence.** Passing the numerical exploratory threshold is real but expected under known conditional-memory principles; no materially distinct, source-pinned within-scope falsifier emerged from this experiment. The gateway should enqueue the normal synthesis step. That synthesizer can record the finite positive and negative outcomes and consider the original stop gate, rather than automatically inventing another experiment or claiming a novelty breakthrough. This independent assistant review is **not human peer review**.
