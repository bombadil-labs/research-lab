# Graph cultivation and useful interchanges

**Status:** proposed architecture, 25 November 2026. Companion to the HP26
planning packet. This document is not an admitted research task, a method
assessment, a live scheduler configuration, or authorization to bypass a hold.
The associated `GRAPH-CULTIVATION.json` is a design contract, not a gateway
command. Merging these files makes the design canonical; activation still
requires its implementation and ordinary admission. No new job or validation
project is created or activated by this planning addendum or its merge.

## User intent

Myk proposes looking for densely connected nodes, asking what it costs to reach
them and what becomes accessible from there. Myk also proposes a recurring graph
maintenance job that independently scrutinizes claims, finds missing connections,
tries both narrower and wider scopes, slows down as the remaining work decreases,
and stops after two no-ops when no other lab jobs are running. Separate contexts
for scrutiny and exploration are explicitly contemplated.

**Subsequent user refinement:** maintenance agents never conduct experiments.
They may change the graph using existing evidence and nonexperimental checks.
Anything requiring experimental validation becomes a bounded task in an ongoing
graph-validation project, executed by research workers; its reviewed result then
feeds back into the graph. This restriction supersedes any interpretation of
"explore" below that would have maintenance generate experimental evidence.

The design should improve the graph's usefulness over time. More nodes, edges,
positive results, or accepted generalizations are not success criteria by
themselves. A precise negative boundary, a useful failed transfer, and a justified
decision to leave a claim alone can all be valuable outcomes.

## Inspected baseline

Repository: `bombadil-labs/research-lab`, numeric identity `1457475334`.

| Source | Immutable pin | Observation |
|---|---|---|
| Main controls and engine | `1c1a8ba6dbf33ddd23f6ac1213a12fff01f8bb1c` | Read CONTROL, ADMISSION, PROTOCOL, SEGMENTED_STORAGE, SPECULATIVE_V4, V4_WORKER_WAKE, METHOD_MEMORY, method_host.py, methods.py and method_routes.py. |
| Coordination POOL and catalog | `266a0646e228a18dfcd5c84b4b0d0bd171f7ec6d` | POOL revision 197; mode `ideating`. One nonterminal W3 ideation task. This is a snapshot, not a claim about later liveness. |
| `lab/factory/knowledge/METHODS.json` | Same coordination commit | 29 method definitions, 53 concepts, three use records, three explicit transports, zero independent method assessments. All 29 definitions are `unassessed-extraction`. |
| Catalog semantic digest | `96dbfbef452db62edcb2feab3a6966e6348da24de28c768401af7a050c46aa4d` | Exact baseline for a future delta scan. |
| HP26 plan | `be5d46317f7e667a81c8ae7fa94451cfa2d96245` | Three bounded initial units and two conditional continuations; prepared, not admitted. |

Existing review evidence for a source result does not assess the later method
extracted from it. The gateway currently permits method assessments only in an
admitted review of a result containing or selecting the method. There is no
general standalone review admission for the retrospective seed catalog.

Existing route search checks literal carried facts, direction, scope guards,
component provenance and review states. It is bounded enumeration, not a global
least-cost solver. Concept, citation, and provenance links are not executable
transports. These distinctions are retained.

## 1. Useful interchanges depend on the arriving state

A representation is a useful interchange when a particular arriving object,
with its particular retained information, can reach several useful destinations
through valid outgoing operations. Raw graph degree is only a discovery hint.

For each proposed interchange, retain:

- The exact incoming state and immutable route that reaches it.
- The facts retained, produced, forgotten, or still unknown on arrival.
- The useful outgoing targets reachable with those facts, each with its own
  route, assumptions, review status and evidence.
- Entry, exit, adaptation and verification costs in compatible measured units.
- Which requested observables survive; a cheap route that destroys the required
  observable cannot solve the original task.
- Whether each claimed door is already supported, conditionally applicable,
  an unreviewed candidate, or only an analogy.

Two paths to the same representation may arrive with different information and
therefore different onward possibilities. They cannot be merged solely because
the representation label agrees. Preserve state distinctions in memoization.

### Bounded search proposal

Start with a task's actual input state, desired output and current method
catalog. Generate legal direct routes and candidate detours using existing
transport checks. Inspect an explicit bounded neighborhood around each reachable
interchange. Report both the reachable opportunities and unresolved entry/exit
requirements. Do not run an all-pairs search over an ever-growing graph.

Compare alternatives using a small table of applicability, useful destinations,
evidence status, information loss, and cost. Initially use nondominated options
instead of one opaque weighted score. If costs are unmeasured, report unknown;
do not declare the cheapest path. Search, failed probes, conversion, execution
and validation all count toward a future measured end-to-end comparison.

Deduplicate exact method revisions and duplicate evidence contributions before
reporting connectivity. Count distinct useful destination families separately
from multiple versions of the same operation. The provenance of corroborating
evidence matters; several assertions derived from one source are not several
independent confirmations.

Preserve a separate selection lane for low-degree bridges, counterexamples and
unfamiliar routes. A dense region can be redundant; one sparse bridge can open a
previously inaccessible region. Hub preference must not make the already familiar
portion of the graph the only portion that is explored. Queue age and neglected
regions should be visible in selection, with a bounded fairness rule.

At this baseline there are only three explicit transport contracts and no
independently assessed method definitions. The honest supported-hub result may
be empty. Exposing that limit is preferable to treating concept tags as routes.

## 2. One scheduler, two nonexperimental modes, separate assessment

Propose one maintenance scheduler with two explicit modes. Each execution does
one bounded unit and loads a fresh task packet. The new job participates in the
existing task limits; it cannot add further schedulers or expand concurrency.

| Mode | Question | Permitted useful outputs |
|---|---|---|
| Audit | What exactly does the existing evidence support? | Evidence-based exact-commit assessment; missing premise; an already documented counterexample; scope correction; duplicate or contradiction report; downstream dependency warning; experiment request when existing evidence is insufficient. |
| Prospect | What additional route or larger scope is worth investigating? | Missing-connection candidate; unassessed generalization or composition; explicit analogy; experiment specification with controls and falsifier. No experiment execution. |

Switch modes across execution contexts. A prospecting packet includes pinned
evidence and proposed claims. An audit packet asks the reviewer to reconstruct
the relevant reasoning from original evidence; it should not demand affirmation
of the explorer's preferred interpretation. Reviewers still receive all
material contrary evidence and provenance. Context separation must not hide
counterexamples or provenance.

Fresh contexts alone do not establish independence. A worker cannot approve a
claim it authored, a scope revision it proposed, or evidence it adopted through
checkpoints or derivations. Use a different stable eligible reviewer for exact
revision assessment. An auditor may reject an overbroad claim and propose a
narrower replacement, but the replacement remains unassessed until separately
reviewed. Supported component edges do not automatically approve a new composite
or a proposed widened domain.

Maintain immutable versions, explicit supersession/qualification relations and
the original evidence. Do not silently rewrite a reviewed claim to a narrower
meaning. Preserve conflicts until adjudicated; neither the latest timestamp nor
the number of agreeing records resolves a scientific disagreement.

The trusted projector can mark routes dependent on a disputed or rejected
component as unavailable or needing reassessment. A dependency alert is not a
new proof that every dependent theorem is false. Distinguish changed evidence,
changed applicability and actual counterexamples.

### The maintenance boundary

Maintenance can read and compare existing evidence, repair concept tags and
provenance, identify exact duplicates while preserving distinct scopes, expose
missing assumptions, record candidate relationships, and incorporate already
reviewed results. It can correct a summary to match its cited source or flag a
dependency as unsupported. Any required independent assessment and immutable
versioning still apply; permission to edit is not permission to self-approve.

The decision rule is: **if the proposed change requires a new experimental
outcome to justify it, maintenance must request that experiment and stop at an
explicit unresolved or candidate status.** A plausible narrowing is not exempt:
if its boundary is unknown, test the boundary in the validation project. A wider
claim already established by existing evidence can be considered through normal
evidence review without inventing an experiment requirement.

Maintenance may run deterministic housekeeping checks: schema and reference
validation, hashes, exact duplicate detection, graph queries, derived indexes,
and declared-contract compatibility checks. These operations inspect the stored
record; they do not create scientific evidence for the claims it contains.
Experiments include new numerical or symbolic trials, parameter sweeps, searches
for counterexamples, empirical reproduction runs, benchmarks, cost measurements,
and synthetic controls. A tiny or supposedly obvious experiment is still an
experiment. New mathematical derivations needing validation belong in research
review rather than being silently promoted as editorial corrections.

For example, a cited experiment covering only finite domains permits an
evidence-based correction of a summary that claimed an unrestricted result.
It does not establish which larger domains work. Maintenance may record that
question and design a boundary test; a research worker performs it.

### Standing graph-validation project

At installation, register one ongoing **Graph Validation** project (proposed
logical ID `graph-validation`; not yet created). It persists across maintenance
cycles and contains finite, separately admitted experiments. Existing research
workers execute these tasks under normal capacity, provenance, checkpoint,
budget and independent-review rules. The maintenance identity is forbidden to
claim or execute experimental work, including experimental review reproductions.

Maintenance may submit within-scope experiment requests to this project without
seeking fresh human approval for every ordinary task. The gateway admits each
request; submission is not acceptance. The project scope is validation of exact
existing or proposed graph claims, transports, applicability boundaries,
compositions and cost comparisons. An unrelated scientific agenda is not made
authorized by expressing it as a possible graph edge. Preserve existing stop
gates and original scientific restrictions.

Each request must contain:

- Exact claim/method/edge revisions and source evidence motivating the question.
- The uncertainty or competing hypotheses, with no predetermined conclusion.
- A minimal bounded procedure, domain, controls, falsifier and effort/stop bound.
- Which measurements or proof obligations would distinguish the outcomes.
- Expected graph dispositions for positive, negative and inconclusive results.
- Provenance, contributor exclusions, deduplication key and dependency links.

The lifecycle is: maintenance observation -> immutable experiment request ->
gateway-admitted research task -> experimental evidence -> independent review ->
attributed graph update. An earlier candidate or warning can already be stored,
but the tested relationship remains unresolved until the evidence and review
justify a disposition. Successful task execution alone does not prove an edge.

Positive results may support a scoped connection; negative results may restrict
it or identify an obstruction; inconclusive results retain uncertainty. None
requires adding an affirmative connection. The trusted projector applies the
accepted records, and maintenance can subsequently organize or assess their
nonexperimental implications. Preserve the request-to-result-to-review lineage.

## 3. A finite backlog with meaningful priorities

Construct a reproducible, bounded maintenance inventory from a pinned catalog and
accepted evidence snapshot. Candidate classes include unassessed extracted
methods, conflicts, high-consequence reused claims, missing contract fields,
unresolved references, concrete failed routes, and explicitly proposed transfers.

Prioritize downstream consequence, uncertainty, current task relevance, plausible
decision value and age. Raw edge count alone is not priority. A high-impact
unsupported claim may deserve scrutiny before a well-supported busy node.

Each inventory item has a stable identity, exact target revision, mode, original
scope, expected evidence, falsifier, stop condition, contributor exclusions,
effort bound, disposition and lineage. Separate:

1. Eligible now.
2. Handed to Graph Validation: pending experiment admission, execution or review.
3. Blocked by missing evidence, access, liveness, capacity or authorization.
4. Deferred as low priority.
5. Disposed at this exact revision with a reason.

Blocked and deferred are not nonexistent. A bounded exploration inventory is not
the set of every mathematically possible connection. A completed scan records its
candidate-generation policy, budget and coverage, so a no-op never means that all
future discoveries are impossible.

Adding prospective candidates can increase the backlog; that is not sufficient
reason to keep accelerating forever. Require a justified discriminating test,
deduplicate lineage, bound candidates per unit, and cap maintenance effort per
epoch. Repeated low-yield expansion is a stop signal. Discovery remains within
approved scope; a promising cross-domain frontier can be stored without turning
into a newly authorized scientific agenda.

Keep the maintenance inventory separate from the experiment queue. Handing off
an experiment is useful maintenance progress, not permission for maintenance to
execute it or poll it continuously. Pending experiments prevent a claim of
pool-wide quiescence, while their number does not inflate the count of eligible
maintenance units used to select an hourly cadence. If only experiments remain,
record `waiting-for-research` and use the slower waiting cadence.

## 4. Adaptive cadence and honest dormancy

Proposed initial cadence policy, to calibrate after actual use:

| Remaining eligible bounded units | Next maintenance wake |
|---|---|
| Six or more, with recent useful progress | One hour |
| Six or more, without recent useful progress | Three hours, subject to the epoch effort/low-yield stop gate |
| Two to five | Three hours |
| One | Six hours |
| None, but lab work or a resolvable dependency is still active | Twelve hours, or an explicitly authorized earlier event |
| First verified no-op on a quiet stable epoch | Six hours for the independent second pass |
| Second verified no-op and verified lab quiescence | Disable only the maintenance schedule |

Useful maintenance progress means an evidence-backed correction or adjudication,
a completed bounded experiment handoff, or integration of a reviewed finding,
including a negative result. An increased candidate count alone is not progress.
Persist the chosen cadence and reason, add hysteresis, and never run more often
than hourly.
Use actual scheduler updates rather than waking an expensive worker hourly just
to discover that it is not due. Record the tool acknowledgement separately from
the scheduling intent; a Git intent is not confirmation of scheduler delivery.

A no-op is admissible only after the bounded inventory has been inspected with
complete coverage, no eligible work or pending assessment remains within the
maintenance scope, sources are readable, and no relevant blocker exists. Busy,
rate-limited, gate-blocked, interrupted, unreadable, budget-exhausted,
self-review-ineligible and waiting-for-research runs have distinct outcomes and
never increment no-ops.

The two no-ops must be separate runs on the same semantic epoch, with both audit
and nonexperimental prospecting coverage recorded. If a pass needs several wakes,
persist its cursor; a partial scan is not a no-op. Any relevant new accepted result, changed
method revision, independent assessment, contradiction or changed maintenance
scope resets the streak. A heartbeat or unrelated Git commit does not reset it.

Before sleeping, verify no other relevant lab run is in progress, no admitted
task/review/synthesis/recovery obligation is outstanding, and no submitted
command is awaiting a receipt. Check authoritative POOL and available scheduler
run information; unknown runtime state is not proof that nothing runs. Unrelated
personal automations are outside this lab quiescence check. An intentional user
pause always prevails and is not an exhaustion event.

Dormancy needs a wake-up path. Proposed installation rule: the existing HEALTH
job may re-arm only this maintenance job after a new accepted semantic graph
delta, and only when the lab is enabled and its mode permits the work. This
narrow permission must be recorded with the installation. It does not resume
ordinary workers, change their schedules, approve a proposal, or override a
global pause. Without an installed re-arm rule, dormancy requires a new explicit
front-desk restart; do not promise automatic event-driven behavior.

**Re-arm ownership and races:** distinguish a verified maintenance-owned
`idle-exhausted` disable from a manual/user pause, a fault disable, or an unknown
state. HEALTH may re-arm only the first, with the exact registered job identity
and its acknowledged disable provenance. It must not undo an individual manual
pause just because the lab-wide CONTROL remains enabled. Unknown or changed
scheduler configuration requires front-desk reconciliation.

Bind every sleep/reschedule intent to the job ID, semantic epoch and effect
generation. Re-read relevant graph and task state immediately before disabling
and verify the acknowledgement afterward. If new accepted work appears during
that interval, treat the old quiet decision as stale and reconcile only this
job through the installed rule. An old disable acknowledgement cannot override a
newer wake intent or any user pause. Missing scheduler observations remain
unresolved effects, not successful dormancy or permission to invent delivery.

## 5. Admission and implementation sequence

The inspected gateway has no standalone method-audit path. Simply scheduling a
prompt would not make the intended reviews admissible. Implement the following
as a reviewed lab increment before activating the maintenance schedule:

1. Add a bounded maintenance intake and stable scheduler identity with a narrow
   nonexperimental role. Reject experimental task claims by that identity in the
   gateway and forbid experimental execution in its instructions. Apply tool-use
   restrictions where the platform supports them. Its proposals are immutable,
   deduplicated and independently admitted; it cannot mutate POOL, shared
   projections, scientific authorization or source
   evidence. Preserve existing worker caps and accepted modes.
2. Add exact method-revision review targets, including registered historical
   seeds, with existing contributor and adoption exclusions. Do not manufacture
   a fictitious research result merely to reuse a result-only review path.
3. Register the standing Graph Validation project and bounded experiment-request
   admission. Existing research workers execute admitted experiments and an
   eligible different worker reviews them. The maintenance identity can request
   but cannot execute experiments. Proposed cross-domain science requires its
   own legitimate authorization; a candidate/frontier cannot reopen a stopped
   question. Verify request/result/review/update lineage and all verdict outcomes.
4. Implement persisted inventory, coverage, epoch, cursor, cadence, pending
   receipt and no-op state through the gateway. Recovery must inspect original
   immutable artifacts before repeating a unit.
5. Implement optional advisory interchange queries using explicit transports
   and carried state. Preserve current conservative route semantics.
6. Exercise the contract evaluations below, then configure exactly one new
   automation and its registry entry. Verify the scheduler acknowledgement and
   first ordinary admission before reporting that cultivation is operating.

Current mode `ideating` is an admission blocker, not a reason to override the
existing singleton. Read live state again at implementation time. This design
does not make the HP26 packet active or extend the recorded research horizon.

The inspected gateway is authenticated by a shared GitHub account; worker lanes
are cooperative identities, not isolated credentials. Its admission checks can
reject unauthorized claims and canonical publications. They do not prove that
an agent physically cannot run arbitrary local code or use the shared account
outside the protocol. Keep the no-experiment instruction strict while describing
the actual enforcement honestly. Credential or execution sandbox changes would
be a separate implementation decision, not an implicit part of this merge.

## 6. Evaluations before activation

These are proposed implementation and research tests, not recorded successful
executions. Software implementation tests are run during development. Scientific
and performance evaluations are Graph Validation tasks for research workers;
the scheduled maintenance agent never executes them.

| Case | Required behavior |
|---|---|
| A generic concept has hundreds of index/provenance links | It is not reported as hundreds of usable transports. |
| A dense interchange is reached by a lossy edge that drops a later requirement | The onward route is blocked or marked conditional; the lost fact is visible. |
| Two paths reach the same label with different retained facts | Their onward affordances remain distinct. |
| A low-degree bridge is the only valid route to the target | It remains discoverable despite hub preference. |
| Repeated citations and duplicate method revisions inflate degree | Distinct support and target-family counts do not inflate. |
| A component is rejected after a composite was proposed | Dependent routes are flagged; earlier evidence and the candidate survive in history. |
| An auditor authors a narrower or wider replacement | That replacement is unassessed until an eligible different stable reviewer assesses it. |
| The same identity changes prompt or context | It cannot self-approve. |
| Unknown conversion cost competes with a measured route | Unknown is not treated as zero; no cheapest-path claim is made. |
| A read failure, active run, exhausted scan budget or pending receipt prevents work | No no-op is counted. |
| Maintenance identifies a useful numerical experiment, even a tiny one | It submits a bounded experiment request and performs no trial. |
| Maintenance proposes a scientific reproduction as an audit | It routes the reproduction to Graph Validation; changing the label does not grant execution permission. |
| An existing reviewed source justifies a tag, summary or scope correction | The normal graph amendment path accepts the supported correction without requiring an experiment. |
| A proposed narrowing depends on an untested boundary | The boundary remains unknown and an experiment is requested; narrowing does not evade validation. |
| Maintenance runs a schema/reference or declared-contract check | It may update operational metadata but cannot promote that check into new scientific evidence. |
| A graph-validation experiment returns negative or inconclusive | The graph preserves a scoped obstruction or uncertainty instead of forcing a positive edge. |
| Only graph-validation experiments or their reviews remain | Maintenance records waiting-for-research and slows down; no no-op or experimental execution occurs. |
| Two empty complete passes are separated by relevant new evidence | The streak resets; the schedule remains active. |
| Two complete empty passes share an epoch, both modes were covered, and lab quiescence is verified | Only the maintenance job is disabled; HEALTH is unchanged. |
| A new accepted semantic delta arrives after dormancy | Only an explicitly installed re-arm rule may restart this job; a user pause still wins. |
| A user manually pauses only the maintenance job while CONTROL stays enabled | HEALTH leaves it paused; only an acknowledged maintenance-owned idle disable is eligible for automatic re-arm. |
| New accepted work appears between the quiet scan and scheduler disable | The stale sleep intent is reconciled using its epoch/generation; no old acknowledgement overrides newer work or a user pause. |
| Prospecting keeps inventing near-duplicate candidates | The deduplication and epoch effort bound stop an endless maintenance loop. |

For utility, the research project compares the same bounded tasks with ordinary
retrieval and with interchange guidance. Hold input facts, outputs, evidence standards and total
search budget fixed. Record route validity, precondition failures avoided,
decision-relevant negative results, independently useful transfers, and all cost
phases. A useful failure of the hub heuristic is retained. No benchmark win is
claimed from the architecture alone.

## Acceptance boundary

This addendum is complete as a design when its sources, states, cadence and eval
expectations are explicit and versioned. Implementation is complete only after
admission, the experiment boundary, and persistence are tested, the standing
validation project and exact maintenance automation are registered, one
real bounded run is accepted, and independent review plus quiet/dormant behavior
have evidence. None of those later operational or scientific outcomes is implied
by this planning commit.
