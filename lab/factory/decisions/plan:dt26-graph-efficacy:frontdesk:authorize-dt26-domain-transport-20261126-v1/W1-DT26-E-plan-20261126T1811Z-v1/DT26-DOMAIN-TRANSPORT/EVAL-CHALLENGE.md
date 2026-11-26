# DT26-E — common mathematical input (v1, frozen before either arm)

This is a self-contained finite benchmark, not an RH theorem or a claim of novel mathematics. Both arms receive exactly this mathematical input, no answer key. No experimental output exists in this packet. The source-only arm may consult this file, elementary references listed below and ordinary language/library documentation, but not the lab's catalog, graph, old research outputs, or the other arm's work until its own result and ledger are frozen. General knowledge already in a resident context cannot be removed. The graph arm receives the same file plus the separately pinned lab catalog/graph and method tools.

## Objects

For each N in {12,20}, enumerate all ordered pairs (u,v) in X_N=(Z/NZ)^2, represented by residues 0..N-1. Three action letters A,B,C:

- A(u,v)=(u,u^{-1}v mod N) only if gcd(u,N)=1; otherwise undefined.
- B(u,v)=(v,u).
- C(u,v)=((u+v) mod N,v).

Apply a word left to right. When an action is undefined, terminate immediately, recording the 1-based position of failure. On success return the final base observation O(u,v)=((u+v) mod 4,(uv) mod 4). For the empty word return O of the starting pair. Consider every word over A,B,C of length 0,1,2 (13 words, length then lexicographic order). The target is the ordered tuple of tagged success observations or tagged failure positions for all 13 words. Undefined is never a successful value.

Freeze these candidate state descriptions, where g(x)=gcd(x,N), all residue computations refer to the original u,v:

- S0=O.
- S1=(O,u mod 4).
- S2=(O,g(u),g(v)).
- S3=(O,u mod 4,g(u),g(v)).
- S4=(O,u mod 4,g(u),g(v),g((u+v) mod N)).
- S5=(u,v), full-state reference.

For both N, determine exactly which candidate descriptions suffice to determine the entire target for every microstate. Give explicit lexicographically first conflicting state pair in each failed candidate (pairs ordered by (u,v,u',v') with first state lexicographically less than second); report the first word separating that pair, and whether the distinction is definedness, first-failure position, or a successful output. For each passing candidate, give an exhaustive certificate, not just a sample. Count occupied labels and ceil(log2(labels)); report nominal field widths or explicit encoding assumptions separately. Rank passing candidates by occupied labels, then candidate ID; full-state control is not automatically meaningful compression. Do not optimize candidates after observing outputs.

Controls: use full-state S5 (must pass); independently verify modular inversion via enumeration of residues for all states with g(u)=1, and compare to the implementation's inverse; repeat with only the empty word (all candidates containing O must pass; S5 must also pass); rerun with only length <=1 words to expose dependence on continuation horizon; check domain and word counts. No random sample, extrapolation, numerical tolerance, or hidden new fixtures. Include real scripts, raw or regenerable tables, commands, exact answer hashes using documented canonical JSON encoding, and clear records of every mismatch or incomplete component. A reviewer can reconstruct all data directly from these definitions.

## Equal deliverables for both arms

Before computing, freeze candidate ordering, word order, predicted outcomes (or unknown), implementation plan and allowed source list. Commit this plan in the admitted original namespace. Produce one REPORT/RESULT/BUNDLE/METHODS with comparable per-N and per-candidate verdicts, witnesses, counts, controls and measured phase ledger. Use at most two independent code implementations per arm, only standard local tools; no paid external calls. Record discovery/retrieval/adaptation/execution/validation wall-clock seconds, actual commands and local operation counts where instrumentable. Mark missing measurements unknown, not zero. Distinguish local code time from elapsed human/agent/scheduler time. No unsupported claim of hidden tokens, model internals or cognitive savings.

Common mathematical source: the definitions above; modular inverse existence follows from Bézout's identity (state it and prove the elementary finite use or cite a standard source). General source background permitted to both arms: John Hopcroft, "An n log n algorithm for minimizing states in a finite automaton" (1971), DOI 10.1016/B978-0-12-417750-5.50022-1, https://www.cs.cmu.edu/~cdm/resources/Hopcroft1971.pdf ; Antti Valmari and Petri Lehtinen, "Efficient Minimization of DFAs with Partial Transition Functions" (2008), https://arxiv.org/abs/0802.2826 . These are related algorithms, not claims that the exact benchmark has been published. Access and cite actual declarations if invoked; no external proof claim is necessary. No mathematical solution is supplied by these source links.

Stop after the two specified N values and controls. If incorrect, incomplete, contaminated, or cost-unmatched, preserve that outcome. No extra experiments to rescue the comparison.
