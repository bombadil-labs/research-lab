# Bombadil Research Lab

## A living atlas for mathematical exploration

An introduction for collaborators.

[Repository overview](../README.md) · [How to contribute](../CONTRIBUTING.md)

Source snapshot: 26 November 2026.


## 1. The invitation

Bombadil Research Lab is a shared, AI-assisted workshop for mathematical exploration. People bring questions, examples and judgment. The lab helps turn those into bounded investigations, checkable evidence and methods that can be used again.

For Wet Math, the recurring interest is familiar: what changes when we change an observer, representation or scale? What survives? Can something discarded by one description become useful in another?

The aim is cumulative learning: keep the finding, the way it was reached, the conditions that made it work and the counterexamples that show where it stops. [1,2]

Questions, evidence, counterexamples and reusable methods connect through explicit, sourced relationships. A counterexample can redirect a route. The schematic below describes the approach; it does not assert that any particular result has been established.

```mermaid
flowchart TD
    Q["Question"] -->|"Motivates"| T["Bounded test"]
    T -->|"Produces"| E["Evidence"]
    E -->|"Supports within scope"| F["Finding"]
    E -->|"May expose"| C["Counterexample"]
    C -->|"Narrows"| F
    F -->|"May yield"| M["Reusable method"]
    M -->|"Suggests a route"| Q
```

**Ask freely. Test carefully. Keep the trail.**

## 2. A question takes a checkable path

A promising association is a starting point. The next move is to make one part of it precise enough to investigate: choose a domain, name the assumptions, decide what would count against the idea and set a stopping point. [1]

1. **Ask a bounded question.** Name the domain, assumptions, controls and what would change our mind.
2. **Investigate and preserve evidence.** Read exact sources; record the derivation, code or observations actually produced.
3. **Check the exact result.** A separate reviewer examines correctness, scope and fidelity to the original question.
4. **Synthesize what changed.** Keep positives and negatives. Decide whether to continue, narrow the route or stop.
5. **Extract and reuse.** Record any useful method or constraint, with its own scope and review status.

Independent here means a separate assistant review with contributor exclusions. It is not human peer review or a guarantee of correctness. Human critique remains valuable.

A negative result can be a successful piece of research. It may reveal a missing assumption, rule out a shortcut or save someone from repeating a failed route.

A finite test, a written argument, a numerical observation and a formally checked proof support different claims. A new generalization needs its own assessment. [1,2]

```mermaid
flowchart TD
    Q["Bounded question"] --> I["Investigation and evidence"]
    I --> R["Separate review"]
    R --> S["Synthesis"]
    R -->|"Needs correction"| Q
    S --> M["Reusable method or constraint"]
    S --> T["Stop or preserve uncertainty"]
    M -->|"Inform later authorized work"| Q
```

## 3. The graph is a map of moves

The graph is a growing map of findings, representations, methods and their relationships. Its arrows say what a connection means, which direction it works in and what conditions it needs. A resemblance is recorded as a resemblance. [2,3]

Connections distinguish exact representations within a stated scope, one-way reductions, lossy summaries and analogies. A connection is not assumed to be reversible.

### Same length, different arithmetic

| | Vector A | Vector B |
| --- | ---: | ---: |
| Coordinates | (5, 0) | (3, 4) |
| Squared length | 25 | 25 |
| Greatest common divisor of coordinates | 5 | 1 |

Both arrows have length 5. Yet the coordinates of (5, 0) have greatest common divisor 5, while those of (3, 4) have greatest common divisor 1. Length alone cannot recover that distinction.

This is an elementary illustration used in the lab's method guide, not a new theorem. The geometric summary is useful; it simply answers a different question from the arithmetic certificate. [3]

**Visual description:** on a square grid, an arrow from the origin to (5, 0) and an arrow from the origin to (3, 4) have equal length. The first stays on the horizontal axis; the second rises four units while moving three units right. Their equal lengths do not determine equal coordinate divisibility.

**One edge, made explicit**

- From a full vector to its squared length.
- Preserves: length.
- Discards: coordinate information and the GCD distinction.
- To answer the GCD question: keep the original coordinates or another sufficient certificate.

A well-connected method can be a useful place to explore. But more connections do not make it true, and fewer steps do not automatically make a route cheaper. The lab records assumptions and known costs; unknown costs remain unknown. [2,4]

## 4. People set the direction; the lab carries the work

The system spreads work across a few roles. Humans choose worthwhile directions and bring mathematical judgment. Assistants handle bounded tasks and preserve a record that others can inspect. Myk currently coordinates project approval through the front desk. [1]

| Role | Contribution | Output |
| --- | --- | --- |
| People & front desk | Choose questions, supply intuition and expertise, challenge explanations, and approve new directions. | Purpose and judgment |
| Research assistants | Carry out admitted, bounded investigations and save the evidence with its exact sources. | A result and its limits |
| Separate reviewers | Inspect the exact result or method, including negative evidence and the original question. | An attributed assessment |
| Graph curators | Read existing evidence, improve descriptions, inspect possible connections and request needed tests. | A clearer map and requests |
| Literature scout | Look for relevant new work and explain why it might be worth a bounded investigation. [5] | Proposals, not automatic projects |

When a graph question needs fresh evidence, curation writes an experiment request. Researchers perform the admitted study, a separate review checks it, and the result can then change the graph. Curation itself does not run experiments. [4]

Literature discovery creates a proposal-only backlog. A promising paper does not automatically launch an experiment or become an accepted graph claim. [5]

A larger curiosity can outlive any one project. When authorized work is genuinely exhausted, the lab can synthesize its findings and propose another bounded project. New, unrelated directions still await human approval. [6]

## 5. Your place in the work

A useful starting point is a question you cannot quite put down: a pattern, an awkward counterexample, a source worth reading closely or a connection you suspect others have missed. Your judgment can sharpen the question, change its direction or expose an assumption.

You do not need to arrive with a finished theory or operate the lab's automation. A sketch and one concrete example can be enough to start a conversation.

### Bring a question

What would you like to understand that the current explanation leaves opaque?

### Bring a pattern

Show an example that keeps recurring, and where you suspect the resemblance ends.

### Bring a counterexample

One case that breaks a proposed connection can be more useful than many friendly examples.

### Bring source material

A paper, notebook, branch or experiment log is a starting point. Preserve where it came from.

### Make a connection

Name what two descriptions share, what they treat differently and which assumptions matter.

### Improve an explanation

Ask whether a result answers the original question and whether another person can follow it.

### One possible starting question

For example: when two cellular-automaton states look the same through our chosen observer, what can still make their next observations differ? Start with the observer, two states and the distinction you care about. The lab can first check what earlier work already says.

For now, start with Myk and the question or source material. People and their assistants can prepare an evidence packet together. The [contributor guide](../CONTRIBUTING.md#importing-existing-work) explains the current boundary: a general importer from outside repositories is not yet installed. [7,8]

## 6. Keep the curiosity; keep the distinctions

A good contribution may be a useful explanation, a sharper question, a reusable procedure or a well-placed obstruction. Some connections will remain speculative. Some routes will stop. Keeping those distinctions visible is part of what makes the map useful.

The longer-term ambition is to make exploration itself more reusable: a study returns an answer and, when warranted, a better way to approach a family of questions. The graph is a tool for investigating that ambition, not evidence of a universal mathematical equivalence or an overall speedup. [2,3]

## Sources and optional reading

The guide is self-contained. These links document the current system. The repository is private; ask Myk for access. You do not need to read the implementation to take part.

[1] [How the research process works](https://github.com/bombadil-labs/research-lab/blob/dbb558384390929bd128b6df738674e7b450dfe1/lab/factory/engine/PROTOCOL.md). Admission, evidence, separate review and synthesis.

[2] [How methods become reusable](https://github.com/bombadil-labs/research-lab/blob/dbb558384390929bd128b6df738674e7b450dfe1/lab/factory/engine/METHOD_MEMORY.md). Contracts, concept tags, named algorithms, costs and assessments.

[3] [What a connection must carry](https://github.com/bombadil-labs/research-lab/blob/dbb558384390929bd128b6df738674e7b450dfe1/lab/factory/engine/METHOD_CARTOGRAPHY.md). Directional maps, information loss and the equal-length example.

[4] [How the graph is maintained](https://github.com/bombadil-labs/research-lab/blob/dbb558384390929bd128b6df738674e7b450dfe1/lab/factory/engine/CULTIVATION.md). Existing-evidence curation and requests for new experiments.

[5] [How outside research is discovered](https://github.com/bombadil-labs/research-lab/blob/dbb558384390929bd128b6df738674e7b450dfe1/lab/factory/engine/DISCOVERY.md). Literature leads, priorities and the proposal-only backlog.

[6] [How a curiosity outlives a project](https://github.com/bombadil-labs/research-lab/blob/dbb558384390929bd128b6df738674e7b450dfe1/lab/factory/engine/STANDING_QUESTIONS.md). Long-standing questions and proposals after genuine exhaustion.

[7] [Current method-import boundary](https://github.com/bombadil-labs/research-lab/blob/dbb558384390929bd128b6df738674e7b450dfe1/lab/factory/engine/methods.py). Method evidence currently refers to immutable lab-local files.

[8] [Current finding-import boundary](https://github.com/bombadil-labs/research-lab/blob/dbb558384390929bd128b6df738674e7b450dfe1/lab/factory/engine/knowledge.py). Finding evidence has the same repository restriction.


Repository: [https://github.com/bombadil-labs/research-lab](https://github.com/bombadil-labs/research-lab)

Source snapshot: `dbb558384390929bd128b6df738674e7b450dfe1` on 26 November 2026. This is an introduction, not an operating protocol. The diagrams are explanatory illustrations, not new experimental evidence.
