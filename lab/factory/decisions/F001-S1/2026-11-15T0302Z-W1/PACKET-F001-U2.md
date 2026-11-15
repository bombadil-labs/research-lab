# F001-U2 — Balanced, gauge-randomized two-copy kernel: finite SU(2) feasibility

**Task ID:** F001-U2. **Kind:** research. **Origin:** continuation, no new human approval. **Budget family:** ym-connected-replica-method, second research unit of initial round. **Parents:** F001-U1 @ \`6dc8f358a967c38c72f9152e07b3a0ae94a35d09\`; independent F001-R1 @ \`59053b4f032b416dc1fd5808f0962ea77d126c8b\`. **Pumps:** IP-09, IP-04, IP-06. **Exact user-approved question:** can a relational difference between two field histories be attenuated through a local operation without confusing gauge coordinates with physical information?

## Bounded question

On a finite 4D SU(2) Wilson torus, can the raw partial edge swap be transformed into an **exactly reversible two-copy Markov proposal that is gauge-equivariant in distribution**, by Haar-randomizing two independent gauge frames and applying a Barker balanced accept/reject rule? If so, **does its actual acceptance for gauge-equivalent flat inputs deteriorate toward zero at high inverse coupling β**, making the unaligned operation quantitatively useless as a uniform physical-contrast coupling?

This is a new *weighted probability kernel* proposal, NOT the previously falsified free raw swap, not P1 one-link worst-case contraction, not a standard identity passed off as novelty, and not the full selected-law clustering problem itself.

## Frozen mathematical setup

- Actual source law: \`yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464\` \`YM/Wilson/Law.lean\`. \`energy(U)=∑_{positive faces p} price(faceValue(U,p))\`; \`law=exp(-βE)/Z\` against product probability Haar. Verify the exact source definitions and current revisions before computation. \`YM/Gauge/MatrixGroup.lean\` and \`YM/Lattice/Faces.lean\` ground SU2 group/gauge and plaquettes. Do not assume what is not source-proved.
- Choose n=4 or another source-admissible finite side and B the four positive edges of one plaquette. Two disjoint gauge-invariant trace observables F (reads inside B), G (reads entirely outside B), with complete supports documented.
- On independent pairs x=(U,V), let Γ=(g,h) be independent site-gauge transformations; define \(T_\Gamma=\Gamma^{-1}T_B\Gamma\). For each Γ, let \(r_\Gamma(x)=\rho(T_\Gamma x)/\rho(x)\) and \(p_\Gamma(x)=r_\Gamma(x)/(1+r_\Gamma(x))\), where ρ is the **positive full pair Wilson weight**, not an activity coefficient.
- Define a Markov proposal that draws Γ from product site Haar, performs \(T_\Gamma\) with probability pΓ, otherwise retains x. Verify: reference-measure preservation of TΓ, source Wilson detailed balance at fixed Γ, gauge equivariance of Γ-averaged kernel, gauge-invariant Q contrast flip on accept and preservation on reject. Check exact algebra *before* numerical testing.
- The standard contrast identity suggested by synthesis is \(\operatorname{Cov}=\tfrac12\mathbb E[Q(1-r)/(1+r)]\), with \(1-2p=\tanh(\beta\delta E/2)\). It is known Barker-style algebra, not the target result.

## One discriminating source test

After exact written law checks, run one small, reproducible **continuous SU(2) quaternion** Haar-gauge diagnostic with a fixed seed (not just center ±I). For initially flat gauge-equivalent pairs, measure the Barker acceptance as a function of β, e.g. 0,1,2,4,8; provide raw results, sample count, uncertainty, reproducible Python script and units. Use *actual full positive-face Wilson energy* and check unaltered plaquettes, β=0 p=1/2, common/independent gauge controls and the U1 center witness. An exact integral or asymptotic proof is preferable if derived without adding unsupported assumptions; numerical trend alone is not a theorem. Keep computational cost small.

**Decisive failure condition:** no valid detailed-balance/gauge-in-distribution kernel, or source-compatible acceptance demonstrably collapses in high-β flat/gauge-equivalent case so there can be no uniform positive-acceptance mechanism for this unaligned random-frame proposal. If only familiar MCMC machinery and no nontrivial source-specific acceptance/control results survive, retire this implementation. A finite negative result is still useful.

**Success with scope:** a source-aligned, exact validated quotient-level kernel plus a quantitatively nontrivial acceptance or interface structure that survives this initial test, not merely the universal Barker identity. Even success at the bare Wilson endpoint is ONLY permission to frame a separately reviewed full-selected-law test, not physical correlation decay.

## Mandatory boundaries

Source-selected histories have nonlinear shared site/bond tags, signed exact-cover gas, full reference+regular interactions, long path/read halos, conditional Selected positivity and scale/phase constraints. This unit must **not** import bare Wilson acceptance or a 20-face shell into that generated law. Do not claim Selected construction, cutoff/volume/stage-uniform connected rates, OS/time spectral bridge, Lean compilation, paper originality, or mass gap. Review Ising-gauge/Potts-gauge current coupling and Barker/Peskun prior art; report overlap.

Keep original narrative, the new proposal, source-matched algebra, actual observations and what the translation loses separate. Freeze hypotheses/falsifier first. Commit REPORT.md, RESULT.json, executed scripts/output and source manifest to a unique immutable \`research/factory-work:lab/factory/work/F001-U2/<run-id>/\`. Fenced queue completion generates one review bound to that artifact, by a different worker. Do not launch F001-U3 before review and synthesis. Do not activate fallow boundary-continuation or invent unrelated projects.

**Stop gate:** two no-leverage units pause; U2 is only one research unit in an ongoing, already-authorized question, NOT approval to continue indefinitely. **No PR / no physical proof.**
