# Durable gateway recovery and diagnostics

User-authorized workflow mitigation, November 29, 2026. These changes operate
the existing gateway; they do not grant research admission, change scientific
scope or assert that a scheduled worker is executing.

## Reconcile original inputs

The trusted-main Actions workflow scans the durable inbox on existing pushes
and once each hour at minute 17. A failed or coalesced trigger therefore does
not require a replacement command to provoke another scan. Every sweep retains
the original immutable command and normal receipt/idempotency checks. A prior
accepted embedded receipt recovers an interrupted receipt publication; an
unknown result remains pending. The workflow keeps its existing serialized,
non-cancelling concurrency group and has a fifteen-minute execution limit.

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
