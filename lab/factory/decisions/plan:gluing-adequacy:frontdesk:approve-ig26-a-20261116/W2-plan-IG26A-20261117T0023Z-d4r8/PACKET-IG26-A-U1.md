# IG26-A-U1 · Frozen three-block S3 boundary-composition experiment

**Authorized question:** `gluing-adequacy` / Myk-approved IG26-A only, proposal commit `9c6e2eb8d7260a444b433e507b314e48f93469a5`.
**Parent plan:** `plan:gluing-adequacy:frontdesk:approve-ig26-a-20261116`. **Task kind:** research, one bounded unit. **Evidence target:** exact finite integer/rational enumeration, then independent different-worker review. **Not:** a new holography/AdS-CFT project, actual SU(2) selected law, proof of physical Yang–Mills clustering, or a quantum error-correcting code.
**Starting source:** `main:lab/factory/intuitions/IG26-A-holographic-rhyme.md`; `main:lab/factory/INBOX.json#boundary-continuation`; `main:INTUITION_PUMPS.md#IP-01,#IP-04`. The old fallow seed is background only; this new question is authorized by the exact IG26-A front-desk approval.

## 0. Freeze BEFORE computation

**Scientific obligation:** determine whether a task-specific, **strictly compressed** summary of a non-Abelian two-strand interface can predict two specified **joint** gauge-invariant response questions after both one and two spatial joins, with numerically exact worst-case total-variation error and cardinality cost. Test genuine second joining, not the archived one-link Gram/marginal counterexample.

**One falsifier:** if the candidate relational summaries yield no useful error–cardinality tradeoff beyond separate class labels and the complete simultaneous-conjugation orbit, or if all adequate summaries simply encode the full 11-orbit boundary, record the finite negative and stop the implementation after this unit. An exact equality at a chosen observable family is not a theorem about all future contexts.

**Assumptions/quantifiers:** fixed finite group `S3`, a fixed positive integer local factor graph below, every one of the 36 initial raw boundary states, all 6 group conjugations, every normalized configuration of one- and two-join models, exactly two predeclared joint-observable families, and the explicitly frozen finite set of summary maps below. The experiment has no thermodynamic, physical-distance, coupling-continuum, or holographic limit.

## 1. Explicit finite positive gauge-compatible surrogate

Let `G=S3` (the six permutations on three letters); use exact permutation multiplication and inverse, with identity `e`. An interface state is `b=(x,y) in G^2`, 36 **raw** possibilities, with diagonal conjugation `h·(x,y)=(hxh^-1,hyh^-1)`. This is the toy gauge action. Simultaneous-conjugation orbits on `G^2` number 11 by Burnside: `(6^2+3*2^2+2*3^2)/6=11`. These 11 orbits are the **full gauge-invariant interface baseline**, not a novel statistical compression.

Define positive integer functions (all equality tests are group equalities):
```
a(b0) = 1 + [x0=e] + [y0=e] + [x0=y0]
wB(b0,b1) = 1 + 2[x1=x0] + [y1=y0] + [x1*y1^-1=x0*y0^-1]
wC(b1,b2) = 1 + [x2=x1*y1] + 2[y2=y1*x1^-1]
               + [x2*y2^-1=x1*y1^-1]
```
All weights are strictly positive and invariant under simultaneous conjugation. This graph has three adjacent blocks `A,B,C` and two joins `A|B` then `AB|C`; neighboring block values are `b1,b2`. Use **globally normalized joined factor graphs**, not a silently substituted time-Markov chain:
```
P_AB(b0,b1)       = a(b0) wB(b0,b1) / Z_AB
P_ABC(b0,b1,b2)   = a(b0) wB(b0,b1) wC(b1,b2) / Z_ABC
```
`Z_AB` and `Z_ABC` are integer sums over 36² and 36³ configurations, respectively; calculate both exactly. Joining `C` can reweight the `AB` marginal. Do not claim that `P_AB` is automatically the `(b0,b1)` marginal of `P_ABC`. If preferred, separately show the row-normalized channel as a **control only**, not a substitute.

Gauge-invariant character `chi2` is the standard 2-dimensional irreducible `S3` character: identity→2, transpositions→0, 3-cycles→−1. `sgn` is the sign character. Define two pre-registered **joint** observable questions for `k=1,2`:
```
Y_k(bk)       = (chi2(xk), chi2(yk))
Z_k(b0,bk)    = (chi2(x0*xk^-1), chi2(y0*yk^-1))
```
Each component and each tuple is invariant under common conjugation. Compute the full **joint categorical law** for `Y` and `Z` separately, not only separate marginals or means. Keep `b0` as the conditioning boundary for both one- and two-join responses. The `Z` question is deliberately relational across the join, while `Y` probes the resulting two-strand interface.

## 2. Frozen summary competitors and reconstruction metric

Initial boundary maps:
- `S_full(b0)=(x0,y0)` — 36 raw states, exact control.
- `S_orbit(b0)=lexicographically least simultaneous conjugate of (x0,y0)` — 11 states, exact **gauge quotient** control. Verify exactness; gauge quotient alone is not a new compression.
- `S_sep(b0)=(class(x0),class(y0))` — separate loop-class summary, at most 9 cells.
- `S_rel(b0)=(class(x0),class(x0*y0^-1))` — relational, not guaranteed sufficient.
- `S_joint(b0)=(class(x0),class(y0),class(x0*y0^-1))` — joint-character candidate; explicitly count cells and test whether it simply reproduces all 11 orbits.

Here `class(g)` is one of three conjugacy classes `{identity,transposition,3-cycle}`. The candidate dictionary is frozen; do not add post-hoc features solely to advertise a success. A succinct optional exact Pareto search across subsets of these three class invariants is permitted, reporting all tested summaries and cardinalities.

For `J in {Y,Z}` and `k in {1,2}`, calculate conditional joint histogram `p_k(J|b0)` exactly from the appropriate **normalized joined law**. For each summary map `S`, define the reconstruction `p_k(J|S(b0))` using the corresponding joined-law conditioning and the actual positive prior on `b0` in that joined law. Do **not** mix the AB and ABC posterior weights. Compute
```
E_k^J(S) = max_{b0 in G^2} (1/2) Σ_{joint outcomes j}
           |p_k(j|b0) - p_k(j|S(b0))|
```
as reduced rational numbers. Also report the prior-weighted mean error and exact `|image S|`. Use error pairs `(max(E1^Y,E1^Z), max(E2^Y,E2^Z))` and summary-state count to show a Pareto table. Compare response errors after the **first** and **second** join, and characterize amplification or attenuation; any proposed general composition inequality needs its own explicit assumptions and proof. Verify `E_k^J(S_full)=E_k^J(S_orbit)=0` and gauge invariance by all six conjugations as internal controls.

## 3. Bounded execution and evidence requirements

Implement `S3` as explicit permutations with multiplication/inverse tables; enumerate exactly all `36^3=46,656` triples and both `36^2=1,296` pairs. Use integer weighted histograms and rational normalization (Python `fractions.Fraction` acceptable). Save executable code and actual terminal stdout/tests. Check character multiplication, gauge conjugacy, positive denominators, probability sums one, AB/ABC normalization, and joint vs separate histogram distinctions; include concrete boundary-pair witnesses for any inequivalence or compressed prediction failure. If a computation becomes unexpectedly large, checkpoint and stop rather than substitute floats without disclosure.

**Success:** a measured, nontrivial `E1/E2 vs |S|` tradeoff with a relational summary genuinely smaller than the 11 gauge orbits (preferably Pareto-improving on `S_sep` for at least one declared joint question at no larger count), or a decisive exact *negative* documenting why the full orbit data are necessary for these observables. A negative can complete the unit, but triggers the stop gate unless a new, independently reviewed mechanism provides decision leverage.

**Stop:** if the only message is old marginal-versus-joint insufficiency, the task-specific summary is merely lossless 11-orbit truth, the claimed error composition is extrapolated from a special finite example, or a new physical rate/mass gap/holographic code claim would be needed, stop this implementation and report the negative. No unrelated experiments.

Persist `REPORT.md`, `RESULT.json`, `SOURCE_MANIFEST.json`, actual script and output on `research/factory-work:lab/factory/work/IG26-A-U1/<run-id>/`. The RESULT must name the admitted attempt ID; typed BUNDLE claims must cite precommitted immutable evidence, and an independent *different stable worker* must review exact source commit and both scientific correctness and narrative fidelity. Only following that review can synthesis decide whether further within-scope gluing experiments are warranted.

## 4. Source/novelty guardrail

- [Oeckl–Pfeiffer, non-Abelian lattice duality](https://arxiv.org/abs/hep-th/0008095), Theorems 3.1/3.3: representation/intertwiner partition/loop duality already exists, for finite groups too. This is not a new gauge theory.
- [Donnelly–Freidel, local gauge subsystems](https://arxiv.org/abs/1601.04744): boundary fields and gluing already studied; do not call our toy original without deeper comparison.
- [Shalizi–Crutchfield, causal states](https://arxiv.org/abs/cond-mat/9907176): predictive equivalence/minimality under hypotheses already exists, and it is not identical to spatial composition here.
- [Almheiri–Dong–Harlow, QEC/AdS-CFT](https://arxiv.org/abs/1411.7041), [Pastawski–Yoshida–Harlow–Preskill, perfect-tensor holographic codes](https://arxiv.org/html/1503.06237v2), [Dong–Harlow–Wall, entanglement wedge](https://arxiv.org/abs/1601.05416): operator-algebra/QEC reconstruction requires a code subspace, isometries and region/access conditions. Our **positive classical S3 factor graph has none of those by default**; no claim of AdS/CFT, RT law or erasure correction.

The higher-order rhyme worth preserving is a **question**: does adequacy of an interface representation depend on what may legally be joined to it, rather than on a fixed bulk/boundary ontology? It is not a result and does not replace the above falsifier.