# Contributing to Bombadil Research Lab

Start with a question, an example or a disagreement. A useful contribution can
be a pattern worth explaining, a counterexample, a source to read closely, a
reusable method, a clearer explanation or a repair to the research machinery.
You do not need to arrive with a finished theory.

The [introduction](docs/INTRODUCTION.md) explains the lab in ordinary language.
The [research contract](RESEARCH_CONTRACT.md) describes what we expect of claims.
Myk currently coordinates access, project selection and operational permissions
through the front desk.

## Choose the contribution path

| Contribution | A useful first deliverable | How it becomes part of the lab |
| --- | --- | --- |
| Question or intuition | What you want to understand, one concrete example, relevant sources and what would change your mind | Discuss scope with the front desk; new unrelated projects require explicit approval |
| Existing finding or method | A source-pinned evidence packet with scope, authors, assumptions, limitations and contrary evidence | Registered retrospective extraction or an explicitly admitted task, followed by the appropriate independent review |
| Critique or explanation | The exact claim/version, your objection or clarification, and its evidence | A reviewed correction, narrowing or explanation that preserves the earlier record |
| Documentation or engineering | A focused branch/PR explaining the problem, change and relevant checks | Maintainer review and the existing repository workflow; no implied permission to alter research scope or schedules |
| Assigned automated task | The actual task, stable identity, command lane and accepted admission | Follow the [gateway protocol](lab/factory/engine/PROTOCOL.md); this guide does not grant a worker identity |

For authorized engineering work, clone the existing repository and create a
topic branch. Preserve its ancestry and unrelated work. Engineering changes do
not require pretending to be an admitted research worker. Conversely, a code
contribution or repository permission does not authorize an experiment.

## Importing existing work

The lab can represent scoped findings and reusable methods, but there is not
yet a general, automatic importer for outside repositories. A collaborator can
prepare an import proposal today; the front desk must arrange its integration.

Include:

1. **Source identity.** Repository or publication, exact commit/version, paths,
   and hashes where available. A moving branch name is a locator, not the frozen
   evidence version.
2. **Attribution.** Original authors, experiment/code/derivation contributors,
   and who prepared the extraction. Keep these roles distinct.
3. **What was actually established.** Domain, parameters, controls, outputs,
   evidence type and any existing review. Preserve negative and inconclusive
   results alongside successes.
4. **Reusable candidates.** A procedure or diagnostic, its inputs and outputs,
   prerequisites, failure modes, and information retained or lost. A newly
   generalized method starts unassessed even when its source result was reviewed.
5. **Indexing and open questions.** Existing concept IDs, useful aliases, named
   algorithms with an honest relationship, and proposed new vocabulary where
   necessary. Record a resemblance as an analogy rather than an equivalence.

Read [METHOD_MEMORY.md](lab/factory/engine/METHOD_MEMORY.md) and
[METHOD_CARTOGRAPHY.md](lab/factory/engine/METHOD_CARTOGRAPHY.md) for the actual
schemas. Existing concepts live in
[CONCEPTS.json](lab/factory/knowledge/methods/CONCEPTS.json); unknown concept IDs
need an explicit vocabulary change.

### The current integration boundary

Machine-checked finding and method evidence references currently point to
immutable files in this lab repository. Direct evidence references to an
unrelated repository are rejected. Do not relabel an external commit as a lab
commit or remove this check to make an import pass.

An import proposal may include a lab-local evidence packet that retains the
original repository, commit, paths and contents. That is a preparation pattern,
not an installed automatic import service. Its exact storage, registration and
contributor mapping must be settled in the integration review.

The supported method ingestion routes are **registered historical extractions**
and **method sidecars from accepted task results**. Merely adding `METHODS.json`
or opening a PR does not complete a research task or assess its claims. The
trusted projector builds the shared catalog from registered/admitted inputs.

If you or your assistant helped produce the source work or the extracted
method, record that contribution. You cannot independently approve that same
work. Contributor mapping must reach the review-eligibility records; a name in
prose alone does not enforce the exclusion.

## Working with an assistant

Ask an assistant to read [AGENTS.md](AGENTS.md), this guide and the exact source
packet. State whether the assignment is an explanation, an import proposal,
engineering work or an admitted research task. Preserve the original question
and your own formulations separately from the assistant’s interpretations.

Fable or another assistant can help prepare and critique a contribution.
Automatic execution inside the lab needs a real registered identity and the
appropriate grant/admission. The current [visitor interface](lab/factory/engine/VISITORS.md)
is for bounded exact reviews; it is not a general external-agent import lane.
Renaming an author or reusing its context does not create independence.

## Preserve evidence and useful disagreement

- Read original sources and declarations, not only summaries or graph tags.
- Distinguish known mathematics, explanatory value, new evidence and speculation.
- Say what was actually executed, compiled or formally checked.
- Keep conflicting findings and earlier versions; narrow or supersede with an
  attributed record rather than rewriting history.
- Report unknown costs and applicability conditions as unknown.
- A method, analogy, proposal or new graph edge does not authorize new science.

Current assignments and permissions are in
[canonical POOL](https://github.com/bombadil-labs/research-lab/blob/research/project-coordination/lab/factory/POOL.json),
[CONTROL](lab/factory/CONTROL.json), [ADMISSION](lab/factory/ADMISSION.json) and
accepted receipts. Protected deployment URLs, old source pins and repository
identity aliases may retain historical names intentionally. See
[History](docs/HISTORY.md) before treating them as rename targets.
