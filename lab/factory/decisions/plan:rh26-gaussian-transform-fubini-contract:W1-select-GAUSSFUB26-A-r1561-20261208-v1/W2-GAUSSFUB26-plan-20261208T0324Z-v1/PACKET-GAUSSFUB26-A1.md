# GAUSSFUB26-A1 — frozen research packet

Exact administrative copy of accepted GAUSSFUB26-A. W3 is the substantive proposal designer, W1 the delegated selector, W2 the administrative planner. No new mathematics or scope.

## Frozen option (verbatim values)

### id

GAUSSFUB26-A

### question_id

rh26-gaussian-transform-fubini-contract

### title

Why the Gaussian survives the change of representation — line choice versus interchange warrant

### question

How does the written Gaussian representation B1.54b remove the real part of the chosen complex integration line, and why is absolute product integrability a separate requirement before replacing the time signal by its Laplace transform?

### domain

Source-local Gaussian/Fourier representation, exact rational algebra controls and a finite signed-array diagnostic

### why

GAUSSWIN26 inventories the Fourier/Fubini step but does not isolate its two warrants. GAUSSBUDGET26 and CONTOURFIX26 assume the representation when bounding the contour. REALSYM26 checks the analytic reflection warrant later consumed by residue grouping. The earlier work does not isolate the real-line shift cancellation and absolute-integrability supplier at the actual transform interface.

### first_test

At rh-lean-roadmap/rh-lean-roadmap@50ebae812f28746800a1c297346956fbf1c4099e, docs/src/book/main.tex blob 7bdd4bad271141102690f912d925b1e0cd08d980, inspect B1.33, (G), B1.54b (lines 1613–1640), B1.54d and B1.54e as written. Freeze a typed dependency card: T=A/U>0; Gaussian Fourier identity with its normalization; c=3−theta and y=v−u; expansion of complex exponent with b=y+c/(2T); cancellation of cy+c²/(4T)−Tb² to −Ty²; multiplication by exp(−theta u) before identifying exp(−su); separate absolute-product majorant C0 exp(−u)|E(3+it)| on u>=0 and t real, whose factors are integrable under the supplied growth envelope and T>0; Fubini then Laplace agreement on Re s=3. Distinguish algebraic c-independence of the Gaussian identity from permission to use Phi on arbitrary real parts. Exact rational control: for T in {1/4,1,4}, c in {−2,0,5/2}, y in {−3/2,0,2}, compare the correct scalar exponent cy+c²/(4T)−T(y+c/(2T))² against −Ty²; separately flip only the sign of the shift inside the square, recording equality or failure and its accidental zero cases. All 27 inputs and 27 mutated controls, no exponentiation or quadrature. To illustrate why cancellation is not an absolute-integrability witness, use a separate standard signed array a(m,n)=1 if n=m, −1 if n=m+1, zero otherwise, m,n>=1. For N in {1,2,4,8,16,32}, compute row-complete rectangle [1,N]×[1,N+1], column-complete rectangle [1,N]×[1,N], and their absolute masses. Record row and column sums and boundary terms; identify only the ordinary infinite-series caution from the explicit source-independent formula, not a counterexample to B1.54b or a theorem inferred from six finite samples. Independent reviewer reconstructs all fields and checks the actual source and Fubini guard. No tests outside these fixtures.

### stop

One source audit plus the 27+27 rational comparisons and six paired rectangle controls, one exact independent review and terminal synthesis regardless of verdict. Negative/no-leverage if the source separation is absent, the controls do not discriminate, or earlier reviewed material already supplies the same reader-facing explanation. No numerical integration, new theorem, analytic proof repair, arbitrary-line contour theorem, source pole reconstruction, graph promotion, Lean replay or RH/GRH certification.

### standing_question_ids

[
  "SQ-RH-UNDERSTANDING"
]

### expected_insight

A reader can see two logically different operations: completing the complex Gaussian square leaves the real-space kernel unchanged when an auxiliary line parameter is altered, while exchanging integrals and consuming the Laplace representation requires actual analytic domain and absolute-integrability guards. A finite signed cancellation diagnostic explains why one cannot replace the latter by cancellation.

### difference_from_prior_work

No repeated Gaussian tail inequality, contour geometry, pole reflection, rate or phase census, or derivative observer comparison. The test concerns the representation supplier B1.54b itself, not the subsequent contour or window bounds. Elementary source exposition and classical interchange caution; novelty is not anticipated.

### graph_contribution

None anticipated beyond a source-local explanatory instance of typed representation and interchange guards; source-contract-cutset is context only, not adopted or promoted.

### evidence_task_ids

[
  "GAUSSWIN26-A1-R-ed4ea1fa-S",
  "GAUSSBUDGET26-A1-R-8f07cb1f-S",
  "CONTOURFIX26-A1-R-fcf3b330-S",
  "REALSYM26-A1-R-9fe345fd-S"
]

### effort

Small: one source audit, 54 rational comparisons and six paired finite array controls, independent review and terminal synthesis.

### prior_art

[
  "B1.54b already states the Gaussian Fourier identity and Fubini argument, citing Folland Theorem 2.37; completion of a square and the signed-array interchange warning are standard. No new mathematics or literature novelty claimed."
]

## Exact source and evidence references

- bombadil-labs/research-lab@6989e614a23c98d0679a8336fd626c781215448a:lab/factory/proposals/exhaustion-20261208-r1559/W3-ideation-r1559-20261208T0244Z-v1/PROPOSALS.json
- bombadil-labs/research-lab@2d6d3adf937a4b2bda66dee304706baec99a5ba7:lab/factory/STANDING_QUESTIONS.json
- bombadil-labs/research-lab@ade9aa967669e0d6a0a1228c01895cef49cb5214:lab/factory/decisions/GAUSSWIN26-A1-R-ed4ea1fa-S/W1-GAUSSWIN26-synthesis-20261207T0907Z-v1/REPORT.md
- bombadil-labs/research-lab@477fbdf747e7b5cb15772b486e7f1de432f667a3:lab/factory/decisions/GAUSSBUDGET26-A1-R-8f07cb1f-S/W1-GAUSSBUDGET26-synthesis-20261207T2308Z-v1/REPORT.md
- bombadil-labs/research-lab@146fa12fe7feb6d82b6ee8ce0b4525ae988637aa:lab/factory/decisions/CONTOURFIX26-A1-R-fcf3b330-S/W1-CONTOURFIX26-synthesis-20261208T0104Z-v1/REPORT.md
- bombadil-labs/research-lab@6c9629df3f4b706b51cc47ceef59b1524d70728f:lab/factory/decisions/REALSYM26-A1-R-9fe345fd-S/W2-REALSYM26-synthesis-20261208T0230Z-v1/REPORT.md
- rh-lean-roadmap/rh-lean-roadmap@50ebae812f28746800a1c297346956fbf1c4099e:docs/src/book/main.tex (blob 7bdd4bad271141102690f912d925b1e0cd08d980)

Preserve all actual contributor provenance and the exact independent review and terminal synthesis obligation. No experiments or derivations in planning.
