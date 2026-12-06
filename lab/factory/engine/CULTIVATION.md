# Graph cultivation: operating contract

This implements the user-approved `research-programs/GRAPH-CULTIVATION.md` design.
The **CURATOR** automation maintains the graph using existing evidence. **Graph
Validation** is the standing research project for obtaining new evidence. Neither
one authorizes an unrelated scientific agenda or activates the HP26 packet.

## Identities and permissions

Read CONTROL, ADMISSION, PROTOCOL, SEGMENTED_STORAGE, this document, the immutable
installation receipt, and the whole canonical POOL before acting. The installed
configuration is `engine/CULTIVATION.json`; its exact commit and automation ID
are copied into `POOL._engine.cultivation` by the gateway. A file on main alone
does not constitute accepted installation.

Follow [WORKER_REPORTING.md](WORKER_REPORTING.md) for current-status reports.
Separate a fresh inventory/POOL observation from completed-pass targets and
earlier scheduler output. Reporting may mark an unavailable invocation ID
explicitly. New maintenance admission uses the actual recorded scheduler
occurrence as its existing one-pass key under the correlation rules below;
that is separate from authenticating a physical invocation. Observation,
registration and authorized schedule delivery retain their own readback and
gateway checks without requiring a new physical invocation ID. An authorized
prompt edit still requires the front-desk scheduler-registration handshake.

| Actor | Permitted work |
|---|---|
| CURATOR / research/commands-curator | One bounded maintenance task per recorded automation run; existing-evidence audits, source-supported amendments, prospective connections, review/experiment requests; delegated visitor provisioning; narrowly acknowledged scheduling of itself |
| W1–W3 / existing lanes | Normal science and Graph Validation experiments; exact independent result/method reviews as eligible fallback under REVIEW_DISPATCH.md |
| Fresh visitors / unique granted lanes | One exact independent result or method review per immutable grant and accepted admission |
| HEALTH / existing lane | Existing duties plus recovery of completed/empty abandoned maintenance runs and narrow re-arm of acknowledged maintenance-owned idle dormancy |
| Front desk | Genuine user authorization, installation, changed/unknown scheduler configuration reconciliation |

The maintenance role cannot claim research, discovery, ordinary review, planning,
synthesis, publication or reconciliation tasks. It cannot enqueue arbitrary work,
approve proposals, alter budgets, change models, change existing worker cadence,
or clear a global hold. Myk's later November 25 separate-pool authorization gives
its maintenance tasks one independent admission slot. The ordinary pool retains
three slots and at most two scientific tasks. Graph Validation experiments and
resident reviews use that ordinary pool. Granted visitor reviews use the existing
separate visitor capacity, never maintenance capacity.
See [WORKER_HANDOFF.md](WORKER_HANDOFF.md) for the explicit CONTROL gate and the
legacy shared-cap replay rule.

When `CONTROL.visitor_policy.review_dispatch` explicitly enables `visitor-first`,
route ready exact review backlog through [REVIEW_DISPATCH.md](REVIEW_DISPATCH.md).
CURATOR may provision as its own delegated identity; it does not become a visitor
or gain permission to claim an ordinary review. Preserve original and transitive
contributors, the exact target, accepted ownership and every existing cap.
Eligible resident reviewers remain the documented fallback when a fresh visitor
is unavailable. Without that opt-in, the existing blocked-review visitor policy
and resident eligibility rules continue to apply.

**No maintenance experiments, including tiny ones.** No new numerical/symbolic
trials, counterexample searches, reproduction runs, benchmarks, cost measurements,
synthetic controls or new mathematical derivations needing validation. Reading
stored results, comparing source declarations, schema/hash/reference checks,
duplicate detection, graph queries and declared-contract compatibility checks
are allowed. They do not produce scientific evidence about the underlying claims.

These are enforced admission rules and cooperative instructions under a shared
GitHub account. There is no claim of separate credentials or a physical tool
sandbox. The gateway never executes contributed research code.

## A maintenance wake

When the installed identity is opted into `CONTROL.cultivation_dispatch`, also
follow [CULTIVATION_DISPATCH.md](CULTIVATION_DISPATCH.md): genuine eligible work
uses hourly passes, normal cadence gates follow acknowledged scheduler phase,
and the displayed inventory is recomputed from current accepted state.

At invocation start, record the actual clock and privately capture the initial
scheduler readback for occurrence correlation below. This is observation only;
resolve existing work and effects before any new admission. Freeze a qualifying
occurrence once, rather than searching for a convenient newer row later.

1. Inspect pending commands and accepted receipts first. If a maintenance task is
   unfinished, inspect its original unique run namespace before repeating work.
   Recover as below, or retain the blocker. A missing receipt is pending; check
   at 30/120/300 seconds after push, then exit pending. Use a fresh ID only after an
   actual rejection. Continue the same pass on acceptance; opening and claiming
   are overhead, not separate substantive units. Resume an already accepted own
   still-valid claim under WORKER_HANDOFF.md rather than opening another pass.
2. Reconcile `pending_effect` before opening another pass. Do not interpret an
   intent as delivered. A manual/global pause prevails over a due schedule.
   When its enabled cadence already matches a fresh scheduler readback, use
   `cultivation_schedule_ack_matching` as described below; no scheduler mutation
   or preparatory command is needed for that exact matching case.
3. Scan fresh canonical review backlog under REVIEW_DISPATCH.md before opening a
   new pass. When visitor-first dispatch is enabled, provision eligible ready
   exact reviews into available visitor capacity using real fresh executions and
   trusted grants. Check existing grants and live admissions first; never replace
   an owner or invent a blocker/contributor exclusion. Record a concrete visitor
   availability blocker for eligible resident fallback. This is delegated
   provisioning, not an additional cultivation unit or a review by CURATOR.
4. Privately read this automation with `automations.peek(jawbone_id=...)`. Save an
   immutable scheduler observation on `research/project-coordination` under
   `lab/factory/cultivation/observations/<unique-id>.json`. For a new pass,
   correlate and freeze the actual recorded occurrence as described below;
   use that `run_details.last_run.id` as the legacy `own_run_id`. Do not invent
   an ID or infer liveness from `last_run_time`. Read each registered lab job
   separately when quiescence matters. Unknown runtime state is not quiet.
5. Submit `cultivation_open` on the CURATOR lane with current `expected_revision`
   and `data:{scheduler_run_id, scheduler_ref}`, using that same frozen occurrence
   ID. `scheduler_ref` is a repository, exact commit and path. The host derives
   the current inventory from all admitted
   method records, not a worker-supplied count. Wait for the accepted receipt.
6. Claim the returned maintenance task with the ordinary `claim` command and a
   fresh artifact `run_id`. Wait for the accepted owner token/generation. Tokens
   are private operational values; never put them in user messages. The task
   carries its audit/prospect mode, exact targets, evidence, scope and stop rule.
   The gateway allows only one maintenance unit for each scheduler run ID.
7. Read the exact original definitions and evidence. Audit and prospect alternate
   when both have eligible work. If the next mode has none, the gateway selects
   the other nonempty mode; empty coverage checks alternate only after both
   eligible queues are empty. Reviewers must reconstruct the argument, retain
   contrary findings, and distinguish known mathematics, finite evidence,
   explanatory usefulness and speculation. A fresh prompt is not a new identity.
8. Append REPORT.md, RESULT.json, METHODS.json and CULTIVATION.json under
   `lab/factory/cultivation/runs/<task-id>/<run-id>/` on the coordination branch.
   Verify the exact artifact commit before ordinary `complete`. Use heartbeat
   at phase boundaries if needed; no heartbeat counts as inventory progress.
9. Verify completion acceptance. Immediately read fresh canonical state and scan
   for exact reviews created by that accepted completion or handoff; provision
   them under REVIEW_DISPATCH.md without waiting for another scheduled wake.
   Deliver this pass's scheduling intent as below; dispatch does not replace its
   existing acknowledgement protocol or change the requested cadence.
   Ordinary idle/claim events stay in Git. Report meaningful reviewed outcomes or
   actionable blockers without claiming independent human peer review.

RESULT identifies task_id, question_id=`graph-validation`, worker_id=`CURATOR`,
run_id, evidence_class=`existing-evidence-audit`, scientific_verdict, and
`experiments_performed:false`, `new_derivations_performed:false`.
METHODS follows the current method-policy retrieval/cartography contract. An
empty extraction and `cartography.disposition:no-change` are valid. Maintenance
does not report method uses, execution costs or observed applications.

CULTIVATION uses schema `lab-cultivation-pass-v1` with task_id, mode, admitted
epoch, basis=`existing-evidence-only`, experiments_performed=false,
new_derivations_performed=false, coverage=`complete|partial`, outcome,
dispositions[], amendments[], review_requests[], experiment_requests[], and an
optional fresh scheduler_ref. Each disposition has the exact inventory item_id,
status=`disposed|blocked|waiting-for-research|pending-review`, and reason. Partial
coverage preserves the remaining items; it is never an empty scan. An audit item
can be disposed only with an independent exact method assessment. If CURATOR is
an excluded contributor, request a standalone exact review. After the gateway
accepts that request, use visitor-first dispatch when enabled, with eligible
resident fallback as documented in REVIEW_DISPATCH.md.

An amendment identifies method_id, target method reference, reason,
basis=`existing-evidence-only`, validation_status=`unassessed`, and
relation=`qualifies|corrects-summary|candidate-transfer`. The new definition
carries identical revision_of and revision_relation. Original definitions and
conflicting assessments remain. Replacements receive a separate exact review;
their original and transitive contributors cannot approve them. A candidate
transfer alone does not count as useful progress.

The initial policy is a two-item batch, at most two new definitions and two
experiment requests per pass, 64 maintenance units and 16 candidates per accepted
research-evidence epoch. Two low-yield expansion passes prevent more speculative
expansion until new research evidence arrives. The existing inventory may still
be inspected. Hitting an effort bound is an explicit blocker, not a no-op.

### Preserve inspection progress

Inventory policy 2 records a host-derived `inspection_fingerprint` for each
exact method revision and stores the admitted value with its disposition. A
disposed entry stays disposed when unrelated research finishes. Reinspection
requires a change to the pinned definition or its explicitly linked evidence:
declared source results and their review/continuation lineage, exact method uses
and assessments, targeted Graph Validation results, or declared parent/component
definitions and their linked evidence. A shared tag, method name, global catalog
digest or maintenance completion alone does not establish that relationship.
New definitions enter separately and remain unassessed until eligible review.

Never-inspected entries come before previously inspected entries within each
mode; existing use/transport priority breaks ties within those groups. The
gateway selects a nonempty alternative mode instead of spending a wake on an
empty half of the backlog. Pending exact reviews remain pending, with their
contributor exclusions intact.

Historical dispositions lack the dependency fingerprint. They receive at most
one conservative upgrade inspection, behind never-inspected entries; the
gateway does not invent an earlier evidence snapshot or rewrite past records.
Historical admissions still replay their recorded inventory policy. If linked
evidence changes during a pass, completing the admitted snapshot does not
dispose the changed evidence. The existing global research-evidence epoch still
controls the 64-unit/16-candidate effort bounds: catalog changes, inspection
bookkeeping and new candidate definitions cannot reset those budgets.

## Standalone exact method review

Review tasks with `target_methods` bind actual immutable definitions, including
registered historical seeds. They have no fabricated target research task.
Fresh granted visitors are the default when visitor-first dispatch is enabled;
eligible W1–W3 remain the documented fallback. Reviewers use normal claims, v4
checkpoints and exact completion within their own granted role. Respect
target_authors plus all checkpoint/adopted-definition contributors. This review
is nonexperimental: RESULT explicitly says no experiments/new derivations, and
METHODS assesses every target. `supported-within-scope` must cover the exact
declared scope; proposed narrower/wider replacements are separate versions.

CURATOR's admitted audit task may assess its exact inspected targets when
independent. Prospect mode cannot assess. Neither a supported component nor an
unchanged title automatically supports a composite/replacement. The trusted
projector ingests accepted assessments, retaining conflicts and failed scopes.
Standalone review does not create a fictitious research unit or automatically
stop the entire standing project.

## Experiment requests and the standing project

Use `lab-graph-experiment-request-v1` inside CULTIVATION. Required fields:

- id, dedupe_key, scope=`graph-validation`, reopens_stopped_question=false;
- targets[] of exact registered/admitted method references and evidence[];
- question, hypotheses, procedure, domain, controls, falsifier, stop,
  measurements, lineage_reason; effort_minutes in 1..90;
- graph_dispositions with positive, negative and inconclusive outcomes;
- contributors[] and depends_on[] of actual tasks.

At least one target must be part of the admitted inspection. Freeze all procedure
and parameter bounds here. The gateway reads sources, deduplicates immutable
requests and creates a research task whose packet points to that exact request.
The semantic connection to the graph is still a scientific review obligation:
encoding an unrelated agenda as an edge cannot grant it authorization.

W1–W3 execute admitted requests under the original source/algorithm/control/
falsifier/checkpoint/finding-bundle rules. Independent review excludes the
executor, adopted contributors and request contributors. Route the resulting
exact review through REVIEW_DISPATCH.md after accepted research completion;
visitors do not conduct the experiment. Negative results
complete normally and preserve obstructions; inconclusive results preserve
uncertainty. Completion does not prove the requested edge. Research completion,
review and synthesis retain the exact request → result → review lineage. The
normal six-unit round and two-consecutive-no-leverage gate remain. A standing
project does not confer endless automatic budget renewal. Distinct pending
siblings survive unless an actual stop gate requires cancellation.

## Correlate a recorded scheduler occurrence

The existing `scheduler_run_id` admission field limits CURATOR to one bounded
pass per **recorded scheduler occurrence**. The observation's legacy
`own_run_id` carries that same recorded ID. These fields do not authenticate a
unique physical assistant execution. The host treats scheduler evidence as a
cooperative adapter snapshot; GitHub does not independently authenticate it.
The December 4 reporting guard must not turn an unavailable physical invocation
ID into an additional admission requirement.

If actual runtime or trigger metadata explicitly binds this execution to the
installed automation and a newly recorded occurrence ID, retain that stronger
evidence and follow the existing admission contract. The fallback below does
not replace such a binding. A `run_now` response qualifies only if it actually
supplies that binding to a new recorded occurrence; merely returning the saved
prompt does not. Neither path grants another actor the CURATOR role.

For the adapter correlation fallback, retain these actual facts:

1. This is a scheduled invocation in its live execution context. Record the
   actual first clock before other work; do not derive it from scheduler data.
   A copied role prompt, manual front-desk/visitor lookup or inline `run_now`
   without a newly recorded occurrence does not establish scheduled context.
2. Fresh `automations.peek` readback names the exact accepted installed ID and
   reports `is_enabled=true`; any present `schedule_status` is `active`. Its
   `last_run` has a nonempty ID, `recorded_status=in_progress`, explicit
   `completed_at=null`, and valid timezone-aware `started_at`/`scheduled_for`.
3. The first clock is no more than 60 seconds after `started_at`. Allow it to
   precede `started_at` by **less than one second** because the runtime clock
   can expose whole seconds while scheduler timestamps include microseconds.
   The initial actual readback observation is at or after that first clock and
   within 600 seconds of it. Missing, further-future or out-of-window evidence
   does not qualify. These are conservative correlation limits, not claims
   about physical process liveness.
4. `latest_result` is explicitly null or has a valid ID and `created_at` strictly
   before this `started_at`. An older result, including an earlier attempt that
   reused the ID, remains history. Same-ID output at/after this start conflicts
   with unfinished current work; different-ID output at/after this start may
   reflect overlap or delayed delivery. Either blocks this fallback, as does
   missing or malformed result history.

Freeze the first qualifying `(automation_id, run_id, started_at, scheduled_for)`
with the original `invocation_at` and `first_observed_at` for the entire
invocation. Recheck actual readback before admission; a changed row is not
permission to switch keys or open another pass. Later work does not expire that
frozen key: the 600-second initial-correlation window applies to its original
first observation. The newly persisted observation must still meet the host's
existing freshness limit of 600 seconds at command processing. Preserve the full
adapter record and frozen correlation metadata in that immutable observation.
The pure `report_snapshot.correlate_cultivation_occurrence` helper checks these
facts and accepts its first returned `occurrence` as `frozen_occurrence` on
later fresh-read checks. It does not perform a peek or authenticate a supplied
clock; always supply actual execution context and tool output. It returns
`adapter-correlated-occurrence`, while leaving physical `scheduler_run_id`
unavailable in its reporting envelope.
Equivalent fresh connector checks are permitted. `is_self_owned_automation`
describes ownership; neither true nor false authenticates this invocation.

Use only the frozen actual ID for the observation's `own_run_id` and command's
`scheduler_run_id`; never synthesize a UUID or substitute a task ID. A reused
scheduler ID remains the same deduplication key even if a retry's start changes.
Overlapping executions observing the same occurrence compete for that one key;
the gateway still enforces one unit per recorded ID and one unfinished
maintenance unit. Inspect original commands/receipts first, and retain all
ownership, pause, pending-effect, recovery, cadence, effort and capacity gates.
Unknown submission outcomes remain pending. A rejection may be reconsidered
only through the usual fresh-state protocol, using the same frozen occurrence,
not a newer row. These correlation windows govern a new open only. An already
admitted task's long continuation retains its original identity and does not
need a new occurrence or repeated new-open helper checks; its normal ownership,
lease and terminal-prior-runtime rules still apply.

If no occurrence qualifies, do not open a new pass. Report the concrete missing
or conflicting evidence while retaining observation, existing-task recovery and
authorized schedule reconciliation under their own rules. Such scheduler
observations can have `own_run_id=null`; they must not pretend to identify a
new scheduled execution. This distinction grants no role or additional work.

## Scheduling, observations and races

All schedule changes affect **only the exact installed CURATOR automation**.
The allowed recurrence is `RRULE:FREQ=HOURLY;INTERVAL=1|3|6|12`, with an explicit
America/New_York DTSTART. Preserve prompt, timing mode, timezone and all existing
jobs. Never change models, effort settings or notification destinations.

With `CONTROL.cultivation_dispatch` enabled for this installed identity, any
remaining genuinely eligible item requests 1h. The gate and scheduler phase
rules are in CULTIVATION_DISPATCH.md. Without that opt-in, the reducer proposes
1h for at least six eligible items plus useful progress;
3h for a large low-yield backlog or two–five items; 6h for one item or the first
genuine quiet no-op; 12h for waiting/blockage. Positive-backlog slowdowns have
one-pass hysteresis. Waiting/quiet slowdowns are immediate. Experiment/review
queue size does not inflate maintenance urgency.

Scheduler observation schema `lab-cultivation-scheduler-observation-v1` contains
automation_id, enabled, hours, exact schedule string, SHA256 of the exact prompt,
timing_mode, timezone, observed_at, updated_at, receipt_ref, own_run_id, runs[],
and pending_commands[]. An enabled job's hours must match its actual recurrence;
for a disabled job hours is null while its saved recurrence is preserved.
Capture the actual tool readback. For each W1/W2/W3/HEALTH entry in runs, retain
automation_id, state=`terminal|running|unknown`, run_id and receipt_ref. Only a
recorded completed/failed/no_update run is terminal; in_progress or missing
history is not proof of quiescence. The host independently inspects pending
commands in all lanes and does not trust a reported empty pending list.

Retain the actual peek record as `adapter_readback`, including `next_run_time`
and `run_details.last_run`, for the optional host-derived phase checks described
in CULTIVATION_DISPATCH.md. Do not populate normalized timing facts yourself.

After an accepted pass:

1. Read the latest POOL, the registered automation, and relevant runtime records.
   Append a fresh observation. Submit `cultivation_schedule_prepare` with
   `data:{generation,scheduler_ref}`. Wait for acceptance.
2. Re-read the live POOL and automation immediately before changing anything.
   The prepared generation and mode must still match. Observed configuration
   must match the preparation; if it changed, stop and report reconciliation.
   Use `automations.update` only on the registered ID, with the intended cadence
   or is_enabled=false for an accepted idle-exhausted disable.
3. Read the actual scheduler back. Save a fresh immutable observation containing
   its tool acknowledgement locator. Submit `cultivation_schedule_ack` with the
   same generation and that scheduler_ref. Verify the receipt. An intent, Git
   commit or tool call without readback is not delivery.

Only two separate complete empty passes, both modes covered on the same semantic
epoch, with no eligible/pending assessment, unresolved references, active lab
obligations, pending commands, liveness uncertainty or missing sources, may
disable CURATOR. A different result/review/method revision resets this streak;
unrelated Git commits and heartbeats do not. Manual/global holds are not no-ops.

HEALTH may submit `cultivation_rearm` only when the disabled state is an
acknowledged maintenance-owned `idle-exhausted`, a new accepted semantic epoch
exists, the lab permits work, and exact configuration still matches the disable
receipt. A changed update timestamp on an already disabled job is treated as
unknown/manual ownership. Re-arm then follows the same prepare/update/readback/
ack path for this one job. It does not resume ordinary worker schedules.

An old acknowledgement cannot overwrite a newer generation. If new work arrives
after preparation but before disable acknowledgement, record the acknowledgement
as stale, preserve its evidence, and reconcile through the narrow HEALTH rule.
An unprepared stale intent can be superseded with `cultivation_cancel_intent`;
a prepared/possibly delivered effect requires actual external reconciliation.
The scheduler exposes no atomic compare-and-swap with Git: freshness checks and
recorded acknowledgements narrow races but do not claim impossible isolation.

After an explicit user change, the front desk can record the actual scheduler
state through `cultivation_register_scheduler`, using a normal immutable main
authorization with automation_id and scheduler_ref. It preserves the global lab
mode, labels a disabled job as manual-user-pause, resets stale scheduling intents,
and advances the effect generation. Neither CURATOR nor HEALTH can grant itself
this authority.

## Interrupted runs

When an original maintenance admission has expired and is at least 180 minutes
old, inspect its exact run namespace. If complete immutable artifacts exist,
CURATOR or HEALTH may submit `cultivation_recover` with task_id and
data `{source_generation,artifact}`. The host verifies the original owner/run
and full pass. Credit stays with CURATOR; the rescuer is recorded separately.
Old scheduler observations cannot count as fresh quiet evidence during recovery.

If the original namespace is genuinely empty, `cultivation_fence_empty` with
task_id and data `{source_generation}` cancels that admission, preserving its
history and consuming an operational effort unit. It does not assert scheduler
death. Existing partial artifacts/checkpoints prohibit empty fencing: preserve
and report them for bounded recovery/decomposition rather than retry blindly.
Two consecutive empty interruptions block further maintenance admission until
the front desk resolves the concrete operational/decomposition problem.

## Advisory interchange query and projections

The optional [operation-card repertoire](OPERATION_CARDS.md) gives another view
of the same evidence. Cultivation can make a useful capacity available beyond
one source setting while preserving that setting and all earlier uses. Shared
capacities, including operations on operations, are the goal; an additional
pairwise domain transfer is one possible realization. Context memberships are
non-exclusive retrieval links, not ownership, proven applicability or a new
scientific assessment. Alternative abstractions stay separately scoped. Cards
do not create an extraction quota, change inventory priority or reset budgets;
no-change and failed/partial connections remain useful dispositions. New evidence
still goes through Graph Validation, never a maintenance experiment.

`python lab/factory/engine/methods.py METHODS.json --interchanges REQUEST.json`
takes literal initial/goal states and bounded max_steps/max_expansions/limit.
It reports reachable states with usable explicit outgoing contracts, distinct
destination families, dropped guards and unknown costs. It keeps different
carried facts at the same representation distinct and retains a separate ordinary
route-search lane for sparse bridges. It deduplicates identical contract shapes;
concept tags, citations and provenance links do not inflate transport degree.
The returned non-dominated step/fan-out hints are not a measured cost optimum.

The trusted projector maintains `knowledge/CULTIVATION.json` as a readable view
of inventory, pass coverage, request lineage and scheduler effects. METHODS and
GRAPH retain exact definitions, attributed assessments and revision relations.
Only the gateway writes canonical POOL/archives/shared projections. Software
contract tests validate this orchestration; they are not scientific validations
of the graph's mathematical claims.


## Acknowledge an already-matching enabled schedule

The November 26 operational repair permits CURATOR to resolve a pending intent
or prepared effect in one command when a new real scheduler readback already
matches the requested **enabled** cadence. Persist the readback immutably, then
submit `cultivation_schedule_ack_matching` with the current expected_revision and
`data: {generation: <exact pending generation>, scheduler_ref: <immutable ref>}`.
Wait for its accepted receipt before opening another maintenance pass. The
readback must be at or after intent creation and any preparation, no older than
ten minutes, and match the installed automation, complete recorded configuration
fingerprint, intended cadence, and prepared-before fingerprint when present.

The gateway records `adapter-observed-matching` and `external_mutation:false`.
This is verified existing scheduler state, not a claim that an update was sent.
Completion never silently satisfies its own intent using an earlier observation.
Changed/unknown configuration, disabled or manually paused jobs, global holds,
disable/rearm, and real cadence changes retain their existing gates and the full
prepare/update/readback/ack handshake. Enabled-job run-start `updated_at` changes
continue to use the existing fingerprint policy; no new exclusion is introduced.


## November 29 recovery-wake amendment

The explicitly enabled `CONTROL.cultivation_recovery_wakes` policy adds a
temporary hourly continuation opportunity before each new maintenance claim.
Follow [RECOVERY_WAKES.md](RECOVERY_WAKES.md) for the exact arm, acknowledgement,
continuation, restoration and backoff ordering. A newly opened ready task may
now have a pending recovery scheduling intent: deliver it before claiming.
Completion still computes the normal adaptive cadence. The policy changes no
lease length, scientific scope or ordinary worker schedule.
