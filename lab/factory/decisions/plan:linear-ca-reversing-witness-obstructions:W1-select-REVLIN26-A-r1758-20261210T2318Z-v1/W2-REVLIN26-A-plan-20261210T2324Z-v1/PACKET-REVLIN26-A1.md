# REVLIN26-A1 — frozen source/proof checkpoint

## Immutable authority
bombadil-labs/research-lab@2a4ede33a3603d9fb65d80f8a8fae7fc21b16bb3:lab/factory/proposals/exhaustion-20261210-r1756/13224333-8052-41e9-94b9-7b1883389cbc/PROPOSALS.json; option REVLIN26-A. Standing questions SQ-GROOVY-DYNAMICS and SQ-CAPACITY-REPRESENTATION. Original frozen option (verbatim JSON data):

```json
{
  "id": "REVLIN26-A",
  "question_id": "linear-ca-reversing-witness-obstructions",
  "domain": "Symbolic dynamics, algebra over Laurent polynomial rings",
  "question": "For translation-invariant reversible linear cellular automata on a finite number of tracks over a finite field, which structural invariants and module decompositions determine whether a native finite-radius LINEAR involution reverses time, and can they construct such a witness or give a certified obstruction without enumerating all local rules? Seek a classification or useful algorithm for a nontrivial subclass, not a universal decision procedure.",
  "standing_question_ids": [
    "SQ-GROOVY-DYNAMICS",
    "SQ-CAPACITY-REPRESENTATION"
  ],
  "expected_insight": "Separate the capacity to run backwards from a native local symmetry that exchanges temporal directions, and the information needed to find it from the information needed to verify it. A tractable subclass or obstruction would give a concrete operation address and show why a doubled extension does not certify native symmetry.",
  "difference_from_prior_work": "ET26 establishes directional locality despite equivalent global information; OS26 distinguishes realization and repertoire; AR26 and AN26 do not establish adaptive advantage. None solves the linear reversing-intertwiner problem. Prior unselected RELCIRCUIT26-B concerned factor-preserving block compilation, not reversing involutions. Gajardo/Salo arXiv:2612.11063v1 Definition 1 and §6 give a general undecidability boundary and open questions; no implication of undecidability for this algebraically restricted subclass. Similarity over a fraction field versus integral Laurent modules and strong reality are established algebraic subjects; classification novelty is unverified.",
  "first_test": "One source/design and proof commitment: inspect exact Gajardo/Salo v1 definitions, reduction statement and limitations, existing linear reversible CA and strong-reality/module similarity literature. Freeze F in GL_d(F_q[z,z^-1]), d=2 or 3 over a specified odd finite field first; H must be in the same Laurent matrix group with H^2=I and H F H=F^-1. Separate general nonlinear reversers, reflection (not shift commuting), and extra tracks. Start from a supplied opposite-shift pair and single shift, a nontrivial coupled zero-net-index matrix, plus a unimodular conjugation control. Derive or source an exact necessary-and-sufficient constructive criterion for a nontrivial restricted family if credible; investigate the linear intertwiner module H F=F^-1 H, the nonlinear involution condition and Laurent integrality separately. A field-level solution is not sufficient. Compare direct bounded Laurent-coefficient solving (unknown beyond bound), polynomial matrix/module techniques and an explicit independently checked witness, charging witness radius, alphabet and search. If source already settles classification, identify a concrete remaining constrained construction or stop. No ECA grid and no claim about arbitrary CA or Groovy G from the theorem.",
  "stop": "First commitment is bounded to one source/proof-design unit, no paid tools; freeze exact fields, dimensions, controls and proof obligations before experiments. Continue only on an independent review identifying a substantial unresolved integral/involutory obstruction or a construction beyond standard similarity; choose a later bounded proof or certificate search from that evidence. Stop if known classification settles the target without an application, the witness contract is ill-defined, or only larger brute-force search is offered. Native failure in a restricted class does not rule out nonlinear or extended reversal.",
  "effort": "Source/proof-design checkpoint; later reviewed mathematical construction, obstruction or algorithm only on explicit leverage.",
  "graph_contribution": "A scoped reversing-witness contract with distinction between necessary conjugacy, involution, integral realization, witness supply and extension; negative domain boundary if appropriate.",
  "evidence_task_ids": [
    "ET26-PILOT-R-aa78b45b-S",
    "OS26-AUDIT-R-0b7d6e3a-S",
    "AR26-PILOT-R-ba15f4bf-S",
    "AN26-PILOT-R-89a35fa6-S"
  ],
  "discovery_candidate_ids": [
    "discovery:88204d029765c7353813f600"
  ],
  "discovery_rationale": "Pinned scout inspected exact v1; current direct HTML read confirms Definition 1 and §6. The general theorem motivates a restricted algebraic construction question; not evidence that this subclass is open."
}
```

## Source obligations and domain
Read https://arxiv.org/html/2612.11063v1 Definition 1, Theorem 3, §§5–6; https://arxiv.org/abs/1205.1003 (Baake–Neumärker–Roberts, Theorem 2); Baake–Roberts J. Phys. A 30 (1997) 1549–1573, §2.2, https://web.maths.unsw.edu.au/~jagr/BR97.pdf. Search actual strong-reality/conjugacy results over Laurent polynomial rings and module similarity; report exact citations, limits, and unresolved access. A theorem about constant matrices, finite cyclic lattices, or GL(2,Z) is not a theorem over the Laurent ring.

Let R=F5[z,z^-1], K=F5(z), d=2. F in GL2(R) acts on bi-infinite two-track configurations via a finite Laurent convolution; H must be in GL2(R), commute with shift, satisfy H F=F^-1 H and H^2=I. Test the family F_b=[[z,b],[0,z^-1]], b in R. Set delta=z-z^-1. Freeze controls b=0, b=1, b=4+2z; negative determinant control F=diag(z,1); and a unimodular conjugation of each with P=[[1,z+1],[0,1]], using P F P^-1. A reflection z->z^-1 or doubling F⊕F^-1 is an out-of-domain contrast, not a native certificate.

## Prospective structural proof and falsifier
Start from the exact linear intertwiner equations, not a brute force grid. Check whether they force H=[[a,c],[d,-a]] and delta*a=-b*d (including all degenerate b cases). Use g=gcd(delta,b), delta'=delta/g, b'=b/g; test parametrization a=-b'k,d=delta'k. Derive or refute the candidate necessity that k be a unit if H^2=I, and the candidate criterion existence of a Laurent unit k with b'^2 k^2 congruent to 1 mod delta'. If correct, c=(1-b'^2 k^2)/(delta'k) is a constructive candidate; handle delta' a unit separately. Since units are c0 z^n, use the roots ±1 to decide the finite residue condition without a radius search. For b=4+2z the residues are 1 and 2, so test whether their squares obstruct the same involution normalization, despite possible weak integral reversal. In particular test the candidate H=[[-b,(z-b^2)/delta],[delta,b]] for weak reversal and its square; verify exact Laurent divisibility and determinant rather than accept the suggestion. These are planning hypotheses, not reviewed theorems. For each control, independently multiply matrices over R and report exact witness, invariant or reason for unknown. A counterexample to the parameterization or criterion falsifies it; do not rescue it by changing the domain.

Compare (i) fraction-field eigenline exchange, (ii) finite bounded Laurent-coefficient solving only as a diagnostic (negative search is unknown outside its radius), (iii) the integral module/gcd and unit-residue criterion. Charge witness radius, 25-symbol alphabet, arithmetic operations or explicitly unmeasured costs; count search as well as verification. If prior art already solves the family, distinguish reproduction from new evidence. No finite periodic ring result certifies the bi-infinite Laurent result. No nonlinear reverser obstruction follows. The primary question remains the integral involutory obstruction or constructive criterion for a nontrivial family; if credible after review, next direction could be nonsplit eigenmodules / involution normalization or certified obstructions in a larger class, not more b enumeration. Do not enqueue that continuation before independent review. Stop on the approved gate, not on mere convenience. No ECA grid, no general decidability or Groovy-G claim.

Design contributors W1 and W2. Prefer W1 or W2 for science to preserve W3 as possible independent reviewer; preserve actual contributors and visitor-first rules. One source/proof unit followed by exact independent review. No paid tools.

## Evidence pins
[
  {
    "repository": "bombadil-labs/research-lab",
    "commit": "2a4ede33a3603d9fb65d80f8a8fae7fc21b16bb3",
    "path": "lab/factory/proposals/exhaustion-20261210-r1756/13224333-8052-41e9-94b9-7b1883389cbc/PROPOSALS.json"
  },
  {
    "commit": "4f3ed783dbac0fd522e4168d51f5761945d31de8",
    "path": "lab/factory/STANDING_QUESTIONS.json",
    "repository": "bombadil-labs/research-lab"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "ET26-PILOT-R-aa78b45b-S",
    "commit": "39c9a12ef94bafb77873364ccd1a20d4aa993568",
    "path": "lab/factory/decisions/ET26-PILOT-R-aa78b45b-S/W2-ET26-PILOT-synthesis-20261202-r873-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "OS26-AUDIT-R-0b7d6e3a-S",
    "commit": "288ba4ec5ca463fedbf5fa6abe49a77c16449caa",
    "path": "lab/factory/decisions/OS26-AUDIT-R-0b7d6e3a-S/W2-OS26-terminal-synthesis-20261201-r842-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "AR26-PILOT-R-ba15f4bf-S",
    "commit": "d5ba98c99fd2cbd2076ff5f04244a0628da00dfa",
    "path": "lab/factory/decisions/AR26-PILOT-R-ba15f4bf-S/W2-AR26-PILOT-synthesis-20261202-r890-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "AN26-PILOT-R-89a35fa6-S",
    "commit": "ef1fc95b73d6abef40b42ea40fdb8a22ed137143",
    "path": "lab/factory/decisions/AN26-PILOT-R-89a35fa6-S/W2-AN26-terminal-synthesis-20261202-r909-v1/REPORT.md"
  }
]
