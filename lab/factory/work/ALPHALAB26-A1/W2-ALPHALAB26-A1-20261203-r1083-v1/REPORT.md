# ALPHALAB26-A1 — When a symmetry chooses the missing phase

W2, exact frozen packet 7d5ab0b2a151e2cd808bf0bc785a63113d10ec1a. W3 substantive original design contributor; W1 administrative copy only. No adopted method or other contributor. One unit; stop after exact independent review and terminal synthesis.

## Source and scope
One primary file, CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 src/Formalism/AlphaUniqueness/Statement.lean, expected and observed blob 28ec29f6c8bb4b4951204ae7bc7fd41e3052dcff. It defines polar, IsUQuad (norm, negation, polar additivity in first argument), Nondeg, gsum and qRef; AlphaRefine and AlphaUnique are Prop declarations, not inspected proof inhabitants. qRef sums over 0<=i<j<l. AlphaRefine/Unique require odd l, alternating psi, sigma preserving psi and orbit-sum zero, with additive types. The Gauss sign interface separately requires l prime and l mod 4=1, among other conditions; our l=3 fails the latter. No application of that interface. No qDiscr identification. No analytic transform.

## Exact worked example
Group order (00,10,01,11), addition XOR. psi((a,b),(c,d))=ad+bc mod 2. The committed script actually executed the same sixteen candidates and two settings. All triple/pair checks are exhaustive. Negation is identity in F2^2, so the negation check uses Q(x)=Q(x). No extra parameter.

| q in fixed order | Q=(-1)^q | Gauss sum | invariant under cycle | invariant under identity |
|---|---|---:|---|---|
| 0001 | +++- | 2 | no | yes |
| 0010 | ++-+ | 2 | no | yes |
| 0100 | +-++ | 2 | no | yes |
| 0111 | +--- | -2 | yes | yes |

All four satisfy the refinement equation at all sixteen pairs. The twelve other functions fail. All four have the same polar sign matrix (rows ++++, ++--, +-+-, +--+), satisfy IsUQuad (including all 64 polar-add triples), and are nondegenerate: each nonzero column contains -1. All squared absolute Gauss sums are four; this is a finite observed instance of the GaussAbs relation, not a proof of its general statement.

Cycle sigma(a,b)=(b,a+b): map 00→00,10→01→11→10. Odd l, additivity, bilinearity, alternation, psi invariance, and orbit-sum zero all pass. For each nonzero x the three unordered orbit pairs each have psi=1; qRef=1+1+1=1 mod 2, while qRef(0)=0. Exact enumeration yields the unique invariant refinement 0111, with Gauss sum -2.

Identity sigma: odd l, additivity, alternating bilinear form and psi invariance pass, but 3x=x so orbit sums are (00,10,01,11), not zero pointwise. All four refinements are invariant. The raw source formula gives 0000 since all terms are psi(x,x)=0, and fails the refinement equation. This is a failed guard, not a counterexample to the guarded proposition. No comparison to qRef as a theorem conclusion is asserted for this setting.

## Disposition
Polarization specifies the pairwise relation but does not distinguish these four phase choices. The valid symmetry/orbit contract selects exactly one in the finite example; the raw Gauss sum distinguishes it from the three others even though its magnitude and polar form agree. This is a distinct educational mechanism beyond the earlier quotient-length example and WEIL26 documentary source audit; no new general mathematics, no arithmetic/RH or Groovy transport, no measured understanding, no Lean compilation. No further case, supplier hunt or follow-on authorized. Exact independent reviewer must exclude W2 and W3.

## Evidence and method retrieval
Immutable execution tables, script and source manifest at f7fbda8e390aef745caa240ddc4c7724fa04c525. Catalog screened before source and execution at 62a7698eed93c5c037184a60fb57f1d430b589ac; no direct phrase match in 41 definitions, not exhaustive semantic retrieval. No method adoption, new method or graph efficacy claim. 
