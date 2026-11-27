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
| Existing finding or method | An attributed claim with enough definitions and conditions for the lab to check it; incomplete leads are welcome | The lab builds its own validation packet through authorized work, then obtains the appropriate independent review |
| Critique or explanation | The exact claim/version, your objection or clarification, and its evidence | A reviewed correction, narrowing or explanation that preserves the earlier record |
| Documentation or engineering | A focused branch/PR explaining the problem, change and relevant checks | Maintainer review and the existing repository workflow; no implied permission to alter research scope or schedules |
| Assigned automated task | The actual task, stable identity, command lane and accepted admission | Follow the [gateway protocol](lab/factory/engine/PROTOCOL.md); this guide does not grant a worker identity |

For authorized engineering work, clone the existing repository and create a
topic branch. Preserve its ancestry and unrelated work. Engineering changes do
not require pretending to be an admitted research worker. Conversely, a code
contribution or repository permission does not authorize an experiment.

## Importing existing work

**Contributors supply the claim; the lab builds the validation packet.** Send
enough information for us to independently check the selected claim. You do not
need to transfer a complete research archive, reproduce our artifact format or
run a new experiment for us. Existing notes, code and results are optional aids.
The front desk arranges integration; there is no general automatic importer.

### Start with what you have

An attributed note, question, source pointer or partial archive is enough to
begin an **unassessed lead** in an issue, PR or contribution document. Say what
seems useful, where it came from, who contributed if known, what is missing and
what help you want. Unknown details can stay unknown. Receiving a lead does not
establish its claims, activate a research task or register a graph entry.

Choose one representative claim when you are ready for assessment. A complete
archive, a newly invented method, a JSON bundle and a fresh experiment are not
prerequisites for opening the conversation. Ask for the specific missing item
that matters to the selected claim, rather than asking the contributor to
repackage everything.

### The minimum claim handoff

A single Markdown document, issue or PR description can be enough. There are
no mandatory contributor-side file names or schemas. Tell us:

| Item | Minimum useful content |
| --- | --- |
| Claim and scope | The question, one precise result or conjecture, domain, assumptions, limitations and relevant contrary evidence |
| Specification for checking it | Definitions, construction or algorithm, inputs/data or a precise way to generate them, parameters and the predicted result; specify controls or failure conditions where needed to understand the claim |
| Origin and available references | Where the claim came from and its version if known; optional papers, notes, code or results that help clarify it; mark missing essentials and unknown provenance explicitly |
| Attribution | Submitter, original authors, code/experiment/derivation contributors and import preparers, with their roles kept distinct and unknown identities marked unknown |
| Requested check | What you want the lab to establish, reproduce, challenge or explain; distinguish a mathematical claim, a numerical prediction and a claim about a particular historical run |

Ask only for what is essential to define and check the claim. A finite
counterexample may need only a formula and a witness. A simulation claim needs
enough of the model, data generation and measurement specification for the lab
to construct its own check; the contributor's implementation and execution
receipt are not mandatory. If a claim specifically concerns an unavailable
dataset or historical execution, a synthetic replacement does not verify it.
Request the missing essential, narrow the claim with the contributor, or leave
that part unresolved while preserving the useful remainder.

### The lab builds its validation packet

1. **Freeze the claim.** Preserve the contributor's wording and attribution in
   an immutable lab source record, along with definitions, assumptions, known
   gaps and the exact check proposed. Keep the original question separate from
   any narrower lab interpretation. The snapshot pins what we received; it does
   not authenticate an unknown original version or historical execution.
2. **Arrange authorized validation.** Route the bounded check through an
   existing authorized project or the normal project-approval path, then obtain
   gateway admission for lab execution. Define controls, falsifiers and a stop
   condition. A new incoming claim does not grant experimental authority.
3. **Produce lab evidence.** Develop the argument or implement and run the
   admitted check, recording actual inputs, outputs, code, environment and
   verification receipts as appropriate. Preserve negative and inconclusive
   outcomes. Create the required `REPORT.md`, `RESULT.json`, `BUNDLE.json` and
   method sidecar where the [protocol](lab/factory/engine/PROTOCOL.md) requires
   them; contributors do not have to create these internal artifacts.
4. **Review and incorporate.** Obtain an eligible independent assessment of
   the exact result commit. Preserve the incoming claim and the lab result as
   distinct attributed records. The trusted projector incorporates registered
   evidence and its assessment; only the scoped conclusion actually supported
   by the validation may be promoted.

Independent validation can establish support for the present claim without
establishing correspondence to an unavailable manuscript or reproducing an old
run. Record those as separate questions. Reusing supplied code, data or a
derivation must be disclosed and carried into contributor provenance; a rerun
alone is not an independent implementation. The validation author cannot also
independently review that result. Graph maintenance may identify the need for
a check and propose it, but does not perform experiments.

For agents, qualify reusable labels such as `/root` with an opaque source-session
identifier. Preserve known original and transitive contributors; do not invent
historical identities or treat an unknown identity as evidence of independence.
Maintainers arrange the review-eligibility mapping before independent assessment.

### If you also want to preserve historical evidence

Existing packets are welcome without repackaging. For supplied evidence,
preserve versions, hashes and original contributor roles where available, and
label excerpts, unchanged copies and fresh reconstructions separately. Mark
unrun code and contributor-reported executions honestly. A run that generated
expected output is different from a later comparison against committed output.
Hash agreement identifies bytes, not scientific correctness or source fidelity.
An inaccessible original can stay explicitly unverified without blocking a
self-contained claim from entering the lab's own validation route.

### Optional connections

Suggest relevant concepts, aliases, named algorithms, open questions or reusable
procedures in ordinary language. Explain what a proposed connection preserves
or loses, and record resemblance as analogy rather than equivalence. Method
extraction is optional; a worked example or scoped negative result may be the
useful contribution. A newly generalized method starts unassessed even when its
source result was reviewed.

Maintainers preparing a registered extraction should read
[METHOD_MEMORY.md](lab/factory/engine/METHOD_MEMORY.md) and
[METHOD_CARTOGRAPHY.md](lab/factory/engine/METHOD_CARTOGRAPHY.md) for the schemas.
Existing concepts live in [CONCEPTS.json](lab/factory/knowledge/methods/CONCEPTS.json).
Plain-language suggestions do not create registered IDs; unknown concept IDs
need an explicit vocabulary change.

### The current integration boundary

Flexible contributor intake does not change the machine-checked artifact
contract for admitted work or introduce new gateway states. Finding evidence
references currently require immutable files under `lab/` in this lab repository;
method evidence references accept `lab/` or `runs/`. A `contributions/` packet is a proposed landing place,
not a supported canonical evidence reference by itself. Direct references to an
unrelated repository are rejected. Do not relabel an external commit as a lab
commit or remove this check to make an import pass.

Maintainers handle the smallest compatible claim snapshot, storage,
registration and contributor-mapping step, preserving the submitted claim,
origin and declared gaps. An admitted validation task uses its authorized
artifact path; an optional historical extraction needs explicit registration.
Do not fabricate task IDs or completed results to make outside work look native.

The supported method ingestion routes are **registered historical extractions**
and **method sidecars from accepted task results**. Merely adding `METHODS.json`
or opening a PR does not complete a research task or assess its claims. The
trusted projector builds the shared catalog from registered/admitted inputs.
Missing experiments remain proposed work: they require the applicable project
authorization and admission, and are never run by a graph-maintenance pass.

If you or your assistant helped produce the source work or the extracted
method, record that contribution. You cannot independently approve that same
work. Contributor mapping must reach the review-eligibility records; a name in
prose alone does not enforce the exclusion.

## Working with an assistant

Ask an assistant to read [AGENTS.md](AGENTS.md), this guide and the supplied claim
and any relevant source material. State whether the assignment is an explanation,
an import proposal, engineering work or an admitted research task. Preserve the original question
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
