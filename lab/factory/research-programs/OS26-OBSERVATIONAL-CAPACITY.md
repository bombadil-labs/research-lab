# OS26 — Observational symmetry and continuity of capacity

**Status:** user-authorized research intake packet; not an admitted finding, completed experiment, claim of novelty, or amendment to prior programs. **Date:** 2026-12-01. **Program:** `OS26-observational-capacity`. **Question:** `os26-capacity-under-observation`.

## Origin and purpose

Myk requested: “Ok, yeah, now you're thinking with wetness. Can you grab whatever strikes you from the last few turns and chuck it into the research-o-tron's intake funnel for me please :)”

The preceding discussion moved from a quest for an invariant property or “lawful relationship” to **identity as continuity of a capacity**. It introduced the phrase **observational symmetry**, distinguished observer-to-observer equivariance from an attempted exchange of observer/observed roles, and brought in dependent origination, Terrence Deacon's *absential* constraints, sat–cit–ānanda, and the question whether these ideas illuminate Hilbert–Pólya. These are originating intuitions and philosophical associations, **not established scientific results**. Myk reported the personal experience motivating the search for a deeper psyche/matter connection; this is testimony about the origin of the questions, not a mathematical proof or evidence of an underlying unified ontology.

The strongest possible scientific yield is more modest: an operational vocabulary for transformations that preserve an entity's **repertoire of possible responses** rather than a fixed scalar value, with exact counterexamples and explicit costs/limitations. If existing automata, bisimulation, viability, or process semantics already supply the whole construction, report that fact. An honest no-novelty/no-transport outcome is useful.

This packet adds **one bounded question** (max two scientific units: one source-and-method audit, one conditional finite pilot), plus normal exact independent assessment and terminal synthesis. 48 hours from accepted admission is a review *target*, not a completion promise or new schedule. No new model, worker, paid compute, budget, graph write, or global permission.

Read [SOURCE_RECORD.md](OS26-OBSERVATIONAL-CAPACITY/SOURCE_RECORD.md) first; preserve source and attribution distinctions.

## What must not be conflated

1. **Conservation:** `C(E(s))=C(s)` for an invariant under actual dynamics. A local continuity equation additionally requires a local flux and no source term; it does not follow from arbitrary spatial translation symmetry.
2. **Equivariance:** a specified change of state `T` and of action/output labels `rho` preserves the semantics of observations/interventions. It need not conserve a scalar.
3. **Closure:** for an observer `Q`, `Q∘E=Ehat∘Q` on its attained image. In finite deterministic dynamics, full state is a trivial closed observer; compression/maintenance/transport are essential cost questions.
4. **Capacity:** a specified set of future action/output traces available from a state, *under declared allowed interventions and horizon*. A capacity can change under evolution. Its existence is not a Noether charge, consciousness, intentionality or identity in the metaphysical sense.
5. **Noether proper:** continuous variational symmetries of an action under appropriate hypotheses give conserved currents. Stone's theorem produces self-adjoint generators of strongly continuous unitary groups, which is a different result. Discrete relabelings/CA shift equivariance are not automatically Noether symmetries.
6. **Absential:** Deacon's inquiry concerns constraints, unrealized possibilities, functions and constitutive absence in higher-order self-maintaining organization. A finite transition system's forbidden actions offer only a deliberately limited operational analogy. Do not infer autogenesis, subjective value or cognition from CA trace sets.
7. **Sat–cit–ānanda / dependent origination / unus mundus:** philosophical lenses, not observed degrees of freedom. Keep their differences visible. The words “symmetry,” “capacity,” and “self-maintaining” are not automatically translations among these traditions.

## Relationship to canonical programs

- [Noether observer-duality lead](../../../docs/research-notes/2026-12-01-noether-observer-duality.md): earlier *unassessed* conceptual synthesis. This packet targets **intervention-conditioned potential behavior**, not a second copy of its examples.
- [AR26 constructive closure](../AR26-CONSTRUCTIVE-CLOSURE.md): failure-sensitive observer repair and whole-observer closure; preserve its frozen scope and use exact reviewed baselines when available.
- [ET26 local observer cost](../ET26-LOCAL-OBSERVER-COST.md): information-equivalent native Boolean observers under fixed-reference site-local conversion; preserve its pending/accepted reviews, do not borrow its second unit or infer spectral lower bounds.
- [HP26 spectral structure](../HP26-SPECTRAL-STRUCTURE.md) and [DT26 partial transport](../DT26-DOMAIN-TRANSPORT.md) are **stopped** with reviewed findings. HP26's significant lesson is that an unmarked operator spectrum, a marked trace/functional, and input independence are different observables. DT26 already checks whether transported partial operations retain their domains. Do **not** reopen either or repeat their controls. Hilbert–Pólya offers a method comparison, not an additional spectral experiment authorized by OS26.
- Native Wet Math uses Boolean temporal `D(s)=s XOR E(s)`, `I(d,s)=s XOR d` and `G(s)=D(E(s)) XOR E(D(s))`; `G` is not thereby curvature, a gauge field, or a Noether current. Intertwining by an invertible unitary preserves spectral structure but does not independently produce the zeta zeros.

Check current/archived graph coverage and actual review status before planning. Existing methods named “operator-change-of-representation”, “memory-capacity-control”, “summary-collision” and prior bisimulation/lumpability are **lookup hints**, not validated discoveries. Avoid forcing graph novelty.

## The representative check: observational symmetry of **available futures**

Fix a *finite controlled transition system* `(X,A,F,O)`, with state space `X`, allowed actions `A`, transition `F_a:X→X`, and output `O:X→Y`. For a fixed horizon `h`, define

```
Trace_h(s; a1,...,ah) = ( O(s), O(s1), ..., O(sh) ),
s0=s,  sj=F_aj(s_(j-1)).
K_h(s) = { Trace_h(s; a1,...,ah) : (a1,...,ah) in A^h }.
```

This `K_h` records possible **output histories**, with action identities forgotten, no probability/multiplicity, no identity of internal causes. A *labeled* response map `R_h(s): A^h→Y^(h+1)` retains more: which action realizes each trace. These are different observables. A static observable is `O`; a passive `h`-step future trace under idle actions is yet another. Equality of `K_h` need not imply equality of `R_h`, passive histories, bisimulation, or infinite-horizon closure. Neither set should be called “the identity of s” without an external criterion.

For a state transformation `T` and a permutation `σ:A→A`, if for every action `a`,

```
T(F_a(s)) = F_(σ(a))(T(s))
O(T(s)) = O(s),
```

then `K_h(Ts)=K_h(s)` for every horizon; more strongly
`R_h(Ts)(σ(a1),...,σ(ah)) = R_h(s)(a1,...,ah)`.
This is an elementary **equivariance theorem** to audit and derive, not a conjecture or novel Noether theorem. These equations may express preservation of **capacity under an observational symmetry**. They do not imply `K_h(E(s))=K_h(s)` (conservation along evolution). Also distinguish a map swapping observer and observed roles from an automorphism merely relabeling states and interventions; the former needs its own operational definition.

The source audit should contrast the finite-horizon capacity set with known language/trace equivalence, bisimulation, process coalgebras, viability theory and automata minimization; it should locate at least one genuine difference between an extensional capability set and a labeled response map, or conclude that the proposal is standard vocabulary without further yield.

## Unit 1 — OS26-AUDIT (initial; source and mathematical audit only)

- Check the definitions, above theorem, its converse (which is **not** claimed), and one explicit hand derivation with clear quantifiers.
- Re-read HP26/DT26 and the prior Noether note to identify already reviewed obligations. Compare Noether vs Stone, gauge versus observational relabeling, and operator spectrum versus a marked functional. Do not run a new Hilbert–Pólya spectral search, zeta-zero matching or Lean proof.
- Treat Deacon's absential as a philosophical framing of excluded counterfactuals, not as proof that finite CA constraints instantiate biological teleodynamics. State where the formal set-of-traces model fails to capture history-dependent self-maintenance or value.
- Record the most informative candidate operational distinctions and a source-to-method/negative-transport table, with references and actual assessed status. Propose the optional pilot **only** if an independently eligible review finds that the exact controlled-systems question is distinct enough from the existing graph/program results. Otherwise source-only terminal synthesis, no new method claim.

One scientific unit, one exact independent review. Stop at an auditable mathematical/source map. A missing premise, false theorem, lack of source access or duplication is a valid negative outcome. No experimental claim before that review.

## Unit 2 — OS26-PILOT (optional, conditional on reviewed audit)

**Frozen toy corpus:** Wolfram ECA rules `0, 204, 184, 110` on periodic rings of lengths `n∈{4,6}`, exactly eight cases, all `2^n` binary states. The ECA convention is `E_i(s)=(rule >> (4*s_(i-1)+2*s_i+s_(i+1))) & 1`, indices modulo `n`. Rule 0 erases, 204 is identity, 184 preserves particle number under passive evolution, and 110 provides a nonlinear control. Do not assert these represent all Wolfram complexity classes.

**Actions:** `A={idle, flip_0,...,flip_(n-1)}`, one of these before each application of `E`. Define `F_a(s)=E(a(s))`. **Observation:** particle number `O(s)=Σ_i s_i`, not the full configuration. **Horizon:** exactly `h=2`. Exhaustively enumerate each of the `(n+1)^2` action words for each input state. Keep action labels for `R_2`; project to the *set*, not multiset, of achievable output traces for `K_2`. No priors, probability, average-case inference, adaptive policies or alternative outputs.

Predeclare checks:

1. Verify the predicted rotation relabeling: for each cyclic translation `T_k`, `T_k F_flip_i = F_flip_(i+k) T_k` and `O T_k=O`. Thus output-capacity `K_2` must agree on rotation-related states. A failure indicates convention/implementation error, not novelty.
2. For each rule and ring, compare equivalence partitions induced by `O`, `K_2`, labeled response `R_2` modulo the corresponding rotation of action indices, and passive output trace `P_2(s)=(O(s),O(E(s)),O(E²(s)))`. Neither refinement ordering between the unlabeled capacity and passive trace is pre-assumed. Report counts, both directions of witness types and the lexicographically first pair of input states exhibiting each inequivalence (or null).
3. Compare `K_2(E(s))` with `K_2(s)`; do not call this conserved without equality for every input. Compare passive `N(E(s))=N(s)` separately; rule 184 is a positive control for the latter, not a prediction for full interventional capacity.
4. For rule 0 and 204, explicitly document what any zero/identity behavior makes trivial; a “capacity” that is merely a restatement of particle count or a consequence of action forgetfulness is not a useful new invariant.
5. Inspect one-to-one action relabeling separately from unrestricted equivalence of capacity *sets*. Do not promote equality of cardinalities or artificial mappings to observational symmetry. If finite results repeat classical labeled-transition/trace equivalence, record that as known, not a discovered law.

**Output:** all eight exact tables, reproducible code/inputs, explicit witnesses/maps, a small account of which distinctions source/graph memories already contain, possible second-consumer suggestions (not run). Charge representation size and per-step evaluation/lookup cost symbolically when unambiguous; no real-world computation or tensor resource claim. Any genuinely new generic method must face a second consumer and independent review before graph method promotion.

**Stop:** after eight cases, one exact independent scientific review and terminal synthesis. No rule/ring/horizon sweeps, no automatic Class-IV discriminator program, no “proof” of Deacon/Advaita, no extrapolation to infinite CA, quantum physics or Hilbert–Pólya. If the audit concludes the model has no distinct leverage, **do not execute the pilot**. End with `no_continuation: true`.

## Broader open questions (memory only, not new tasks)

- Under what restricted **observer changes** does a compact repertoire of counterfactual interactions survive? When must the observer itself be transformed?
- Can absential constraints be represented as a forbidden-trace language *without* mistaking exclusion for intentionality?
- Is there a small, locally maintainable observer that tracks glider interaction capacities through collisions? A future proposal would need independent benchmarks, non-Class-IV controls, and explicit costs.
- Can a naturally constructed spectral realization retain marked arithmetic information under an intertwiner? **HP26 already examined this; consult its stopped results before proposing any continuation.** Unitarly equivalent generators share spectrum, not necessarily a chosen marked observable; inventing a diagonal operator with supplied zero ordinates is a negative control.
- Could a nontrivial Noether-type theorem for an observer-relative action be formulated? Not until an action, symmetry group, boundary terms and conserved current are supplied. Observer equivariance is not sufficient.

No graph edits or scientific verdict are authorized directly by this source packet. Existing gateway, contributor eligibility, research budgets and projector rules apply.
