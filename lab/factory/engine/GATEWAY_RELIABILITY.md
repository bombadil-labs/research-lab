# Durable gateway recovery and diagnostics

User-authorized workflow mitigation, November 29, 2026. These changes operate
the existing gateway; they do not grant research admission, change scientific
scope or assert that a scheduled worker is executing.

## Reconcile original inputs

The December 7 [public Actions restoration](ACTIONS_BUDGET.md) restores exact
registered command/scout JSON pushes and the bounded hourly durable sweep at
minute 17. The main-only control caller separately watches authorization and
gateway workflow files, so copying the stable lane caller does not create a run
per lane. All paths invoke the same trusted-main reusable job. It checks public
visibility, canonical repository identity, actor, event and branch before
allocating a standard Ubuntu runner.

A sweep retains original immutable commands and normal receipt/idempotency
checks. A prior accepted embedded receipt recovers interrupted receipt
publication; an unknown result remains pending. Never create a new command
merely to provoke another scan. GitHub can delay or coalesce triggers; the
hourly sweep is recovery, not a guaranteed worker wake or receipt deadline.

The Actions runner retains its serialized, non-cancelling concurrency group and
fifteen-minute bound. The optional [connector host](CONNECTOR_HOST.md) verifies
its actual account and trusted-main source, and relies on existing atomic Git
compare-and-swap and bounded conflict handling; it does not claim to share the
Actions mutex. Paused canonical state remains paused in either host.

Malformed JSON or a malformed command envelope is quarantined by exact blob
identity in the receipt index, allowing unrelated commands and lanes to proceed.
When the malformed input still has a valid command ID and canonical JSON hash,
the gateway also writes an ordinary rejected receipt. Invalid JSON cannot have
that command hash; its quarantine record is an input-format disposition, not an
accepted or rejected scientific transition. Preserve the input and submit any
corrected command under a new ID after inspecting the record. A changed consumed
command stays visibly blocked, with its original index/receipt unchanged.

Read failures, corrupt Git content, inaccessible artifacts and ambiguous writes
are operational failures. They are never classified as malformed input simply
to clear the queue. No retry modifies a command or writes canonical state outside
the gateway's normal admission and compare-and-swap path.

## Reduce archive API work and honor throttling

A second sparse checkout reads only coordination storage as an optional cache;
only the main checkout supplies executable code. The host accepts a cached
archive only when its canonical JSON SHA-256 matches its content-addressed name.
The ordinary unpacker still verifies descriptors, journal continuity, receipt
identity, summary indexes and the complete logical state digest. A missing or
corrupt cached object is fetched at the exact pinned coordination commit. Cache
warm-up failure is harmless; the verified API read path remains available.

GET requests have at most three attempts. Short explicit rate-limit resets and
`Retry-After` values are honored, with no individual wait above thirty seconds.
Long resets defer to a later durable sweep. Permission failures without rate-limit
evidence are not retried. Transient network/server GET failures receive bounded
backoff. Mutation requests are never blindly retried because their result may
already have committed.

For an empty-maintenance recovery, the state and namespace-absence proof use
one exact coordination commit. Publication also requires that exact head;
even an intervening artifact commit with an unchanged POOL blob forces the
gateway to reread state and recheck the namespace before attempting recovery.

## Diagnose without relying on expiring Actions logs

The runner writes `gateway-diagnostics.json` at phase boundaries and records
processed-command count, outcome, request/retry/cache counts and sanitized failure
categories. HTTP diagnostics distinguish an observed throttle from a permission
or policy failure and preserve numeric reset information. They omit exception
messages, response bodies, URLs, arbitrary headers, command bodies and leases.

At exit the gateway attempts to publish the same report at
`research/project-coordination:lab/factory/diagnostics/gateway/<run-id>-<attempt>.json`.
This is an operational sidecar, not a canonical-state edit or admission receipt.
An Actions artifact and job summary preserve the local report independently when
possible, including after an unsuccessful runner exit. If GitHub itself refuses
the diagnostic write, the local report records that publication failure; if the
job is killed, the last phase checkpoint may remain `running` and is not proof
of a live process. A failure before the runner starts may have no report.

Use actual push/scheduled workflow runs when diagnosing the gateway. The
commit-workflow connector helper returns only pull-request-triggered runs and
cannot establish that a push-triggered gateway invocation is absent. Preserve
the exact input and examine its receipt, independent diagnostic report and actual
workflow run before deciding on a bounded rerun or repair.

## Deploy the job definition as well as the code

December 1 diagnosed an incomplete workflow rollout: old command lanes still
contained a five-minute job definition without the archive cache or diagnostic
steps. Checking out main loaded the new Python code but did not replace the job
GitHub had already created from the pushed branch. W2 run `46678844723` and W3
run `46683155888` were cancelled at that old limit, while main run
`46678520989` completed with the new definition.

`.github/workflows/lab-admission.yml` is now a stable entry workflow. Its job
calls `bombadil-labs/research-lab/.github/workflows/lab-admission-runner.yml@main`.
The reusable workflow on trusted main owns the existing fifteen-minute bound,
verified archive cache, diagnostic preservation and the single non-cancelling
`lab-admission-gateway-v3` concurrency group. Do not duplicate that group in the
caller. A relative reusable-workflow path would resolve at the old command-lane
commit and recreate this deployment problem.

Deploy the reusable workflow on main first. Then copy the exact main entry
workflow into every existing registered command lane, including retained visitor
lanes that can submit late evidence, preserving each branch's current ancestry
and every immutable command. Re-read the branch before updating; never reset a
lane to main. New lanes start from current trusted main. Changes to trigger
filters or caller permissions still require the same lane rollout; changes to
the reusable job are picked up from main by a new invocation. Verify actual
push-run job steps and an accepted original receipt after deployment. Local
workflow checks alone cannot prove that all live branches were upgraded.

The called workflow retains the caller's event payload and actor/repository
context. It receives the ordinary `GITHUB_TOKEN` automatically and requests only
the existing `contents: write` permission; no blanket secret inheritance is
needed. The code still comes from trusted main, and the gateway's repository-ID,
actor, command-lane, admission and immutable-evidence gates remain unchanged.
This is the production lab's explicit trusted-main deployment policy, not a
claim that a moving branch reference is an immutable build. Actions records the
resolved reusable-workflow commit in its run metadata. A rerun of failed jobs
can reuse that old resolved version; use a new authorized invocation after a
rollout when verifying the new definition.

The qualified repository path is intentional. GitHub does not redirect reusable
workflow references after a repository rename; a future rename must update the
callers. Forks do not acquire lab authority: the existing immutable repository-ID
guard rejects them. An independent deployment needs its own reviewed repository
identity and workflow reference; it must not inherit production admission.

GitHub's primary references: [reuse workflows](https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows),
[caller context, token permissions and reruns](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations),
and [workflow-call event payloads](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_call).


