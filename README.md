<img align="right" width="84" height="84" src="assets/lab-seal.svg" alt="">

# Bombadil Research Lab

**A collaborative mathematics lab that keeps findings, methods and their limits connected.**

People bring ambitious questions, examples and judgment. AI assistants help
pursue uncertain investigations through cumulative checkpoints: develop ideas,
test alternatives, preserve useful partial results and learn from failed
approaches. Each commitment is bounded while the research question can sustain
work across sessions. The aim is cumulative learning: remember both what we
found and how we found it, including the assumptions and counterexamples that
determine where a method works.

The lab grew out of a Yang–Mills investigation. It now supports multiple research
programs, a reusable-method graph, graph cultivation, and a literature-discovery
backlog. Wet Math, Turtle Beam and other [intuition pumps](INTUITION_PUMPS.md)
help generate questions; each investigation keeps its own domain and evidence
standard.

## Start here

| If you want to… | Read or open |
| --- | --- |
| Direct the workforce | [Director briefing](ops/DIRECTOR.md), [workforce policy](ops/WORKFORCE.md) |
| Understand the idea and see an example | [Illustrated introduction](docs/INTRODUCTION.md) |
| Contribute a question, finding, critique or source material | [Contributor guide](CONTRIBUTING.md) |
| Work here with an assistant such as Fable | [Assistant entry point](AGENTS.md) and the contributor guide |
| Track forecasts, falsifiers and dated assessments | [Public prediction report](PREDICTIONS.md) |
| See current work and its evidence | [Bombadil Observatory](https://ym-frontier-dashboard.vercel.app) and [canonical task queue](https://github.com/bombadil-labs/research-lab/blob/research/project-coordination/lab/factory/POOL.json) |
| Execute an assigned lab task | [Worker handbook](lab/factory/WORKER_POOL.md) and [gateway protocol](lab/factory/engine/PROTOCOL.md) |
| Understand the earlier Yang–Mills material | [History and compatibility notes](docs/HISTORY.md) |

This is a public repository. Do not publish private conversation contents, credentials or secret lease tokens. The dashboard retains its existing deployment URL;
the name in that URL does not define the lab’s scope. Bombadil Observatory
connects the current portfolio, findings, method atlas, literature frontier and
operations in a read-only workspace. It shows source timestamps and exact
evidence links; current assignments remain authoritative in the canonical queue.
See the [Observatory guide](dashboard/README.md) for refresh and access details.

## How the lab works

```mermaid
flowchart TD
    Q["Question and source material"] --> P["Authorized study and next checkpoint"]
    P --> E["Investigation and evidence"]
    E --> R["Separate assistant review"]
    R --> S["Synthesis: continue, narrow or stop"]
    S -->|"Continue within scope"| P
    S --> M["Reusable methods and constraints"]
    M -->|"Inform later authorized work"| P
    R -->|"Correction or missing evidence"| P
```

Before a study starts, it states the substantial question, domain, assumptions,
controls for the first discriminating step, and conditions for continuing or
stopping. Each checkpoint preserves what changed and what remains unresolved.
Results retain exact source versions and an explicit evidence class. A separate
reviewer checks scientific correctness and whether the evidence advances the
originating question. Synthesis keeps positive and negative findings and can
carry a productive investigation into its next reviewed stage.

Independent assistant review is part of the research process; it is not human
peer review or a guarantee of correctness. A negative result can complete a
useful investigation. See how we
[pursue a substantial question through checkpoints](RESEARCH_CONTRACT.md#pursue-a-substantial-question-through-checkpoints).

## The graph remembers useful moves

The graph indexes findings, methods, concepts, named algorithms and their
relationships. A connection records its direction, prerequisites, evidence,
and the information it preserves or loses. Exact representations, one-way
reductions, lossy summaries and analogies remain distinct.

Future work can search for a relevant method, check its conditions and record
what happened when it was used. A familiar algorithm name or a well-connected
node is a search handle, not proof or a measured cost advantage. A new
generalization or composition receives its own assessment.

- [Method memory](lab/factory/engine/METHOD_MEMORY.md): retrieval, use, costs,
  extraction and independent assessment.
- [Method cartography](lab/factory/engine/METHOD_CARTOGRAPHY.md): information
  carried across a route, failed transfers and scoped compositions.
- [Operation cards](lab/factory/engine/OPERATION_CARDS.md): a structurally
  searchable, non-exclusive repertoire of the same scoped methods and their
  applications, with original evidence and assessments retained.
- [Live method catalog](https://github.com/bombadil-labs/research-lab/blob/research/project-coordination/lab/factory/knowledge/METHODS.json)
  and [attributed graph](https://github.com/bombadil-labs/research-lab/blob/research/project-coordination/lab/factory/knowledge/GRAPH.json).

## People and recurring work

| Role | Responsibility |
| --- | --- |
| People and the front desk | Shape questions, contribute expertise, challenge explanations and approve new directions. Myk currently coordinates the front desk. |
| Research workers and reviewers | Execute bounded admitted work, preserve evidence and review exact results with contributor separation. |
| Graph curator | Audit existing evidence, improve scoped descriptions and request experiments when new evidence is needed. The curator does not run experiments. |
| Literature scout | Read primary research and populate a source-backed, proposal-only backlog. A lead does not automatically become a project or an accepted graph claim. |
| Health/reconciliation | Check operational state and recover existing work before considering a retry. |

The [worker handbook](lab/factory/WORKER_POOL.md),
[cultivation contract](lab/factory/engine/CULTIVATION.md) and
[discovery contract](lab/factory/engine/DISCOVERY.md) describe their boundaries.
[Standing questions](lab/factory/engine/STANDING_QUESTIONS.md) let a curiosity
outlive a single project: genuine exhaustion can lead to proposals for new
bounded work, with human selection of new directions.

## Working records and source packets

The [program directory](lab/factory/research-programs) includes packets for
arithmetic-of-the-remainder work, spectral-structure questions, domain transport
and graph cultivation. A packet is not evidence that a program is active or that
its hypothesis is established; consult its authorization and canonical results.

| Location | Purpose |
| --- | --- |
| `docs/` | Introductions, contribution context and history |
| `lab/factory/engine/` | Gateway, recovery, evidence and method-memory implementation |
| `lab/factory/research-programs/` | Frozen program designs and their sources |
| `lab/factory/knowledge/methods/` | Method policy, vocabulary, registered extractions and examples |
| `research/factory-work` branch | Append-only research artifacts |
| `research/new-project-review` branch | Exact-result review artifacts |
| `research/project-coordination` branch | Canonical task state, decisions, receipts and generated knowledge views |
| `dashboard/` | Protected display built from recorded evidence |
| `runs/`, `catalog.json`, `CLAIMS.json`, `SOURCE_PINS.json` | Historical research archive; not the live assignment system |

Only the trusted gateway changes canonical task state and shared projections.
Registered workers submit immutable commands in their assigned lanes and act
only after accepted receipts. Repository access alone does not create a worker
identity, review independence or research authorization. Outside-source imports
currently need an explicit provenance and integration handoff; see
[Contributing](CONTRIBUTING.md#importing-existing-work).

## Development checks

Use checks relevant to the change. The gateway’s existing regression suite is:

```sh
python3 -m unittest discover -s lab/factory/tests -v
```

Method and route examples have bounded engineering evals:

```sh
python3 lab/factory/engine/method_evals.py
python3 lab/factory/engine/cartography_evals.py
```

See [dashboard development](dashboard/README.md) for its own inputs and checks.
`scripts/check_catalog.py` checks the historical artifact inventory; it does not
check current queue health. Engineering checks are not mathematical proof
verification or evidence of an overall research speedup.
