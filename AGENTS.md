# Assistant entry point

For the dual-lab workforce, first read [ops/WORKFORCE.md](ops/WORKFORCE.md) and the [director briefing](ops/DIRECTOR.md). Its registered roles and dispatch rules supersede earlier visitor-first scheduling guidance; existing admission, contributor, scientific scope and recovery constraints remain authoritative.

This is `bombadil-labs/research-lab`, a collaborative, multi-program research
workshop. Read [README.md](README.md), [CONTRIBUTING.md](CONTRIBUTING.md) and the
exact claim or source material relevant to the user’s request. Yang–Mills was the first
program; its old contract and archives do not define every new task.

## Help someone make a first contribution

If your assignment is to bring a collaborator's existing research into the lab,
start with what they have. An attributed note or source pointer can begin as an
**unassessed lead**; it does not need a full packet. For assessment, help select
**one representative finding, counterexample or method**. The default handoff
is a claim with enough definitions, assumptions and construction/input details
for the lab to independently check it. **The lab builds its own validation
packet.** The contributor's research archive, implementation, execution receipt
and internal lab schemas are not prerequisites. Keep the original question and
terminology visible.

For an authorized import proposal, use a focused draft PR. Its description or
one Markdown file can supply the following; attach other artifacts only where
the claim needs them. Leads may remain incomplete and explicitly unassessed.

| Include | Enough to begin review |
| --- | --- |
| Question and result | What was being asked, what the work establishes, and what remains uncertain |
| Original source | Repository/publication and version if known, supplied files/excerpts and their availability; distinguish retrievable evidence from contributor-reported provenance |
| Contributors | Original authors and code/experiment/derivation contributors, separately identifying import preparers; qualify agent names by source session and keep unknown identities explicit |
| Specification for checking | Definitions, construction or algorithm, input/data generation, parameters and predicted result sufficient for the lab's check; supplied implementations and historical outputs are optional aids |
| Scope and contrary evidence | Assumptions, limitations, negative or inconclusive cases, and any existing review |
| Possible connections | Optional reusable methods, relevant concepts or named algorithms; distinguish a proposed analogy from an established mapping |
| Requested next step | What you want the lab to review, preserve or help integrate |

Check the present claim separately from correspondence to an unavailable
historical original. If a missing item is essential to the claim, request that
item, agree a narrower claim or leave it blocked; preserve useful work. A
synthetic substitute cannot verify a claim about a particular missing dataset
or run. See [the claim handoff](CONTRIBUTING.md#the-minimum-claim-handoff).

Maintainers pin the incoming claim and arrange bounded validation through the
normal project-authorization and gateway-admission path. Admitted lab work
produces the internal evidence artifacts; a different eligible reviewer
assesses its exact result commit. Preserve source attribution, disclose any
adopted code/data/derivation and carry contributors into eligibility records.
Maintenance agents can propose a check but cannot perform experiments. Incoming
claims and their eventual lab validation remain separate records.

Do not manufacture a run, task ID or completed result to make an import look
native. Pin the incoming claim and supplied evidence at an immutable commit before formal
assessment or registration. Preserve its external origin even when it is copied
into this repository. Unknown contributor identity does not establish reviewer
independence; maintainers must arrange the eligibility mapping.
Plain-language concept suggestions are welcome; do not invent registered IDs.
An empty method extraction is also a useful outcome.

Use the PR discussion to agree on the smallest storage, registration and
contributor-mapping step that works. If an adapter is needed, identify that gap
and propose a focused engineering change. The lab should help accommodate the
contributor's evidence format. An engineering merge, scientific assessment and
graph incorporation are separate decisions; the graph can record an unassessed
claim without endorsing it. See the
[current integration boundary](CONTRIBUTING.md#the-current-integration-boundary).

When responding to review, address the concrete question, cite the relevant
source or revision, and say what changed. Consolidate feedback, preserve useful
disagreement, and avoid repeated checklist comments or replies to your own
automated messages. Do not assume every comment from a shared GitHub account
was written by the same human or assistant.

## Establish the role before acting

Read the current [Actions operating policy and budget history](lab/factory/engine/ACTIONS_BUDGET.md) before changing gateway execution or resuming scheduled work. December 7 restores standard public-repository Actions with pre-allocation public/repository guards. Fresh canonical state and the exact accepted resume receipt determine whether work may run; a deliberate pause is not a stall to auto-repair.

Use [fresh operational reporting](lab/factory/engine/WORKER_REPORTING.md) for
current lab status. Resolve a new canonical snapshot before the final report,
retain invocation and state provenance, and separate past recovery records
and previous scheduler output from current observations.

Read [standing operational recovery](lab/factory/engine/RECOVERY_POLICY.md)
when work is stuck. Myk's November 27 standing authorization permits immediate
bounded recovery followed by a report, including fresh visitors for blocked
existing reviews. Named delegated provisioners have the narrow main-branch
grant/observation exception described there; they retain their real identity.
The December 3 [visitor-first review policy](lab/factory/engine/REVIEW_DISPATCH.md)
extends provisioning to ready review backlog, including the same invocation
that publishes a result. Residents prioritize research, planning and synthesis;
review fallback requires actual visitor unavailability, not merely an eligible
resident. Existing review admissions, capacity and contributor gates remain.
This does not activate new research or permit direct canonical-state edits.
The December 3 [cultivation dispatch policy](lab/factory/engine/CULTIVATION_DISPATCH.md)
gives genuine maintenance backlog the existing hourly cadence and aligns normal
gates to acknowledged scheduler phase. Read current projected inventory at its
recorded revision; completed pass targets are not current debt. Recovery backoff,
the single CURATOR slot and one unit per actual run remain binding.
The separate November 27 [proposal-selection delegation](lab/factory/engine/PROPOSAL_SELECTION.md)
permits named ordinary workers to choose one bounded option from an accepted
source-pinned slate through `select_proposal`. Do not wait for another human
reply when that policy applies; record the choice and report it.

- **Explanation, review of the repository, or import preparation:** inspect the
  requested sources and state what is known. Do not assume a worker identity or
  turn an import proposal into an admitted finding.
- **User-authorized documentation/engineering work:** use an isolated topic
  branch, preserve unrelated work and review the actual change. Follow the
  user’s authorization for publishing or merging. Do not use this path to change
  scientific scope, schedules, models, budgets or grants without authorization.
- **Registered research/review/curation execution:** read current main CONTROL,
  ADMISSION, [PROTOCOL](lab/factory/engine/PROTOCOL.md), relevant mode/role guides,
  and canonical POOL on `research/project-coordination`. Use only the assigned
  stable identity and command lane. Work requires an accepted gateway receipt.

Repository access is not admission. Never impersonate W1/W2/W3, CURATOR, HEALTH,
SCOUT or a visitor, and never self-register or fabricate human approval. A
delegated resident uses its own command lane and the trusted selection policy;
the front-desk path requires actual user authority.

## Protect the record

Only the trusted gateway writes canonical POOL, archive state, journals,
receipts and shared knowledge projections. Do not use direct edits as a repair
or as a substitute for a missing/rejected command receipt. Follow
[SEGMENTED_STORAGE.md](lab/factory/engine/SEGMENTED_STORAGE.md) when reading
archived records; the recent journal tail is not the full history.

For admitted work, follow checkpoint/recovery rules before repeating an
interrupted run. Keep exact source/result commits and original/transitive
contributors. Never expose lease tokens in user-visible output. Review your
assigned exact target, and do not independently review work you authored or
adopted. Assistant review is not human peer review.

## Prediction reporting

Use [the public prediction report](PREDICTIONS.md) for Wet Math / Turtle Beam forecasts. When reporting a relevant development, cite its prediction ID and the evidence revision. For authorized documentation updates append dated events there, preserving prior statements and negative outcomes. Within a restricted worker lane, flag the proposed entry in the permitted handoff for maintainer review. Never publish private source links or treat a draft as a frozen test.

## Scientific and method discipline

Read [RESEARCH_CONTRACT.md](RESEARCH_CONTRACT.md), then the original task packet.
Use the task’s domain, controls, falsifier and stopping condition. Keep known
mathematics, written arguments, finite tests, numerical diagnostics and
speculation distinct. Preserve negative findings and narrative fidelity.

When an admitted task requires method memory, follow
[METHOD_MEMORY.md](lab/factory/engine/METHOD_MEMORY.md) and
[METHOD_CARTOGRAPHY.md](lab/factory/engine/METHOD_CARTOGRAPHY.md). Search hits,
algorithm names and dense graph regions are advisory. Do not infer inverses,
equivalence, novelty or measured speedups from a graph connection. Empty
extraction and an honest no-change record are valid.

For outside work, use the [import preparation guidance](CONTRIBUTING.md#importing-existing-work).
Current validators require lab-local immutable evidence references. Preserve
external origin and contributor attribution; never disguise external evidence
as an accepted internal result. Outside-assistant onboarding is not automatic.

Use checks proportional to the actual change. Preserve historical source pins,
schemas, repository aliases and scientific artifacts; consult
[docs/HISTORY.md](docs/HISTORY.md) before removing legacy names.

