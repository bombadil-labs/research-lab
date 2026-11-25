# Graph cultivation and useful interchanges

**Status:** proposed architecture, 25 November 2026. Companion to the HP26
planning packet. This document is not an admitted research task, a method
assessment, a live scheduler configuration, or authorization to bypass a hold.
The associated `GRAPH-CULTIVATION.json` is a design contract, not a gateway
command. No new job has been activated by this planning addendum.

## User intent

Myk proposes looking for densely connected nodes, asking what it costs to reach
them and what becomes accessible from there. Myk also proposes a recurring graph
maintenance job that independently scrutinizes claims, finds missing connections,
tries both narrower and wider scopes, slows down as the remaining work decreases,
and stops after two no-ops when no other lab jobs are running. Separate contexts
for scrutiny and exploration are explicitly contemplated.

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

## 2. One scheduler, two work modes, separate assessment

Propose one maintenance scheduler with two explicit modes. Each execution does
one bounded unit and loads a fresh task packet. The new job participates in the
existing task limits; it cannot add further schedulers or expand concurrency.

| Mode | Question | Permitted useful outputs |
|---|---|---|
| Audit | What exactly is supported, and where does it fail? | Exact-commit assessment; missing premise; counterexample; narrower candidate revision; duplicate or contradiction report; invalidated downstream-route report. |
| Explore | What additional route or larger scope might this enable? | Missing-connection candidate; carefully scoped generalization; compositional candidate; explicit analogy; discriminating test and falsifier; recorded failure to extend. |

Switch modes across execution contexts. An exploration packet includes pinned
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

## 3. A finite backlog with meaningful priorities

Construct a reproducible, bounded work inventory from a pinned catalog and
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
2. Pending admission or independent review.
3. Blocked by missing evidence, access, liveness, capacity or authorization.
4. Deferred as low priority.
5. Disposed at this exact revision with a reason.

Blocked and deferred are not nonexistent. A bounded exploration inventory is not
the set of every mathematically possible connection. A completed scan records its
candidate-generation policy, budget and coverage, so a no-op never means that all
future discoveries are impossible.

Adding exploratory candidates can increase the backlog; that is not sufficient
reason to keep accelerating forever. Require a justified discriminating test,
deduplicate lineage, bound candidates per unit, and cap maintenance effort per
epoch. Repeated low-yield expansion is a stop signal. Discovery remains within
approved scope; a promising cross-domain frontier can be stored without turning
into a newly authorized scientific agenda.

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

Useful progress means a scoped adjudication or reusable finding, including a
negative result. An increased candidate count alone is not progress. Persist the
chosen cadence and reason, add hysteresis, and never run more often than hourly.
Use actual scheduler updates rather than waking an expensive worker hourly just
to discover that it is not due. Record the tool acknowledgement separately from
the scheduling intent; a Git intent is not confirmation of scheduler delivery.

A no-op is admissible only after the bounded inventory has been inspected with
complete coverage, no eligible work or pending assessment remains within the
maintenance scope, sources are readable, and no relevant blocker exists. Busy,
rate-limited, gate-blocked, interrupted, unreadable, budget-exhausted and
self-review-ineligible runs have distinct outcomes and never increment no-ops.

The two no-ops must be separate runs on the same semantic epoch, with both audit
and exploration coverage recorded. If a pass needs several wakes, persist its
cursor; a partial scan is not a no-op. Any relevant new accepted result, changed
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

## 5. Admission and implementation sequence

The inspected gateway has no standalone method-audit path. Simply scheduling a
prompt would not make the intended reviews admissible. Implement the following
as a reviewed lab increment before activating the maintenance schedule:

1. Add a bounded maintenance intake and stable scheduler identity with a narrow
   role. Its proposals are immutable, deduplicated and independently admitted;
   it cannot mutate POOL, shared projections, scientific authorization or source
   evidence. Preserve existing worker caps and accepted modes.
2. Add exact method-revision review targets, including registered historical
   seeds, with existing contributor and adoption exclusions. Do not manufacture
   a fictitious research result merely to reuse a result-only review path.
3. Admit bounded exploration separately from review. Proposed cross-domain
   science requires its own legitimate authorization. Candidate/frontier storage
   alone does not create a task or reopen a stopped question.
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

## 6. Evaluations before activation

These are proposed tests, not recorded successful executions:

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
| Two empty complete passes are separated by relevant new evidence | The streak resets; the schedule remains active. |
| Two complete empty passes share an epoch, both modes were covered, and lab quiescence is verified | Only the maintenance job is disabled; HEALTH is unchanged. |
| A new accepted semantic delta arrives after dormancy | Only an explicitly installed re-arm rule may restart this job; a user pause still wins. |
| Exploration keeps inventing near-duplicate candidates | The deduplication and epoch effort bound stop an endless maintenance loop. |

For utility, compare the same bounded tasks with ordinary retrieval and with
interchange guidance. Hold input facts, outputs, evidence standards and total
search budget fixed. Record route validity, precondition failures avoided,
decision-relevant negative results, independently useful transfers, and all cost
phases. A useful failure of the hub heuristic is retained. No benchmark win is
claimed from the architecture alone.

## Acceptance boundary

This addendum is complete as a design when its sources, states, cadence and eval
expectations are explicit and versioned. Implementation is complete only after
admission and persistence are tested, the exact automation is registered, one
real bounded run is accepted, and independent review plus quiet/dormant behavior
have evidence. None of those later operational or scientific outcomes is implied
by this planning commit.
