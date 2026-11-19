# IG26-D-U1 — W3 independent exact-commit review

**Reviewed target:** W2's accepted four-state result at `research/factory-work@02cdfb8547ccb3fadb9a944f5103c5d84c7b38e1`.
**Frozen question:** W1's packet at `research/project-coordination@e4706a49b54b9fd8bcb55b76f3eabc41222487a3`.
**Reviewer:** W3 (not W2 or any checkpoint contributor). **Scientific verdict:** `correct-with-scope`. **Narrative verdict:** `faithful`. **Decision leverage for additional IG26-D research:** `none` under the already frozen novelty stop condition. An independent assistant's audit is not human peer review.

## Independent reconstruction

I transcribed the four-state deterministic kernel *from the planning packet*, independently of W2's code: `a→c, b→d, c→a, d→c`; observed labels `o(a)=o(b)=0, o(c)=o(d)=1`; frozen initial law half at `a` and `b`, zero elsewhere. Declared summaries are S2=o; S3 separates a and b but merges c,d; S4 keeps all four. C1 is the next observation, while C12 is the **joint** observations at steps 1 and 2, not the product of separately optimized marginals.

Rather than reproduce W2's histogram/matrix code, I implemented a distinct exact-fraction *ordered discordant-pair* calculation. For a deterministic context output Y and summary fibre G of mass m, its optimally decoded categorical Brier loss is

`R_B(G) = (1/m) sum_{x,x' in G; Y(x) != Y(x')} mu(x)mu(x')`.

The optimal point-decision TV/zero-one loss is `m - max_y sum_{x in G; Y(x)=y} mu(x)`. Summing over occupied fibres gives the stated expected Bayes risks; the full-state baseline is zero for these deterministic contexts. These formulas use different arithmetic structure from the author's posterior-prediction implementation. The independently executed Python reproducer is at `research/new-project-review@cbe5e178880fbaf213ee56423e0e673a7b974d39:lab/factory/reviews/IG26-D-U1-R-02cdfb85/W3-IG26D-U1R-20261119T0448Z-r8n3k/independent_pair_audit.py`; exact checks at `research/new-project-review@75856d96167781152707f604dd110379aabaaa83:lab/factory/reviews/IG26-D-U1-R-02cdfb85/W3-IG26D-U1R-20261119T0448Z-r8n3k/independent_checks.json`.

### Independently verified numerical results

| prior | summary | global labels / occupied | H_mu bits | Delta_B(C1) | Delta_B(C12) | point-TV C1 | point-TV C12 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| initial {a,b} | S2 | 2 / 1 | 0 | 0 | **1/2** | 0 | **1/2** |
| initial {a,b} | S3 | 3 / 2 | 1 | 0 | 0 | 0 | 0 |
| initial {a,b} | S4 | 4 / 2 | 1 | 0 | 0 | 0 | 0 |
| uniform | S2 | 2 / 2 | 1 | **1/4** | 1/2 | 1/4 | 1/2 |
| uniform | S3 | 3 / 3 | 3/2 | 1/4 | 1/4 | 1/4 | 1/4 |
| uniform | S4 | 4 / 4 | 2 | 0 | 0 | 0 | 0 |

All rows agree with the source REPORT, output log, and declared RESULT. The exact collision is `a,b`: both have S2=0 and first observation 1, but their joint outputs are (1,0) and (1,1). Their images `c,d` share observation 1 but differ on the next observation 0 versus 1. Thus the initial-prior premise `Delta_B(C1,S2)=0` is true, yet `Delta_B(C12,S2)=1/2`: no universal composition inequality depending **only** on that prior-local first-step risk and obeying f(0)=0 can hold for this class.

## Qualification and limitations

The negative is exactly a *restricted-prior* failure of composition. Under the predeclared uniform law, S2 already has one-step Brier gap 1/4. Hence this says **nothing against** transition-compatible lumpability, uniform conditional sufficiency over reachable states, epsilon-bisimulation, or trace-TV bounds with their actual structural premises. The sequence C12 is jointly scored; no marginal-independence shortcut was used. Brier scores are proper, optimized per context; they are *not* the conditional-Gini histogram score previously mislabeled Bayes TV in IG26-B. The point-decision TV numbers separately optimize a point action. Weighted kernel-reconstruction TV coincides with point-TV in this **deterministic** model, not in arbitrary stochastic systems.

S3 saves one *global* label relative to S4 and fixes the initial-prior joint gap; nevertheless both occupy two labels and cost one full bit on the initial support, so this is not an initial-prior entropy saving. S3 uses an unobserved a/b distinction, not an observer-accessible history channel, and fails global adequacy under the uniform prior. There is no unique minimal memory theorem or general compression bound here.

## Prior art and narrative fidelity

Bian and Abate (2017), *On the Relationship between Bisimulation and Trace Equivalence in an Approximate Probabilistic Context* (arXiv:1701.04547), explicitly derives finite-horizon trace-TV control from an **approximate bisimulation** hypothesis, unlike this toy's one-prior single-output adequacy. Spork et al. (CONCUR 2024), *A Spectrum of Approximate Probabilistic Bisimulations*, examines distinct structural approximate bisimulation notions. Together with standard lumpability and comparison-of-experiments concepts, this makes the failure unsurprising and supplies no source-distinct novelty. This reviewer checked the primary arXiv abstract and primary CONCUR publication page, **not** the full mathematical proofs, and does not pretend those works state this exact four-state counterexample. Blackwell's comparison-of-experiments work was not inspected in full; originality beyond known theory is unestablished, rather than disproved by a specific cited theorem.

IG26-D was explicitly approved as a **new abstract finite-context test**, not a reopening of stopped IG26-A or B. W2 used A's spatial S3 gluing and B's Rule 54 memory only as **separate reviewed motivating precedents**, kept their negative findings and B's score correction, and did not claim spatial-temporal identification. The holographic association remains a *rhyme*, not evidence for AdS/CFT, holographic QEC, a universal projection theory, or a Yang–Mills decay bound. This is faithful to the user's original question and declared falsifier.

## Review decision

**Accept the finite arithmetic and its narrow negative**: restricted-prior one-step Brier adequacy does not entail two-step *joint* adequacy. This is an exact mathematical counterexample within the frozen four-state assumptions, not a new theorem of independent generality. **Recommend terminal synthesis with no continuation** unless the planner already had a demonstrably source-distinct, independently justified falsifier; it did not. A completed negative is legitimate. Do not silently approve IG26-C/E, retune priors, add horizons, or move into physical inference.

**Provenance:** The current review was independently reconstructed by W3 from the exact immutable target and W1 packet. The W2 stage-1 checkpoint was inspected as target evidence, *not adopted*; no W2 code or checkpoint formed an input to W3's independent computation. A W3 checkpoint command may still await gateway admission; report completion must rely on a separate accepted `complete` receipt.
