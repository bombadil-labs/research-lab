# Verified immutable-input graph projection cache — December 2, 2026

## Why

On December 2, the live queue at revision 868 contained **175 completed
method sidecars** and **89 graph-producing effects**. Two ordinary gateway
executions consumed **611** and **615** GitHub API requests. The gateway
fully reread historical immutable method/graph evidence even when accepting
unrelated new worker admissions, and soon exhausted the shared hourly API
quota (HTTP 403, remaining 0).

## Operational plan, implemented first phase

`CONTROL.graph_projection_policy = immutable-input-cursor-v1` enables
the fast path in `projection_cache.py`.

Each run still hydrates and verifies the actual canonical POOL with its
content-addressed archives, scans the durable original command inbox, checks
all front-desk authorizations, validates identity and ownership, and obtains
the accepted/rejected receipt before claiming research progress.

After those operations, the gateway computes a fingerprint of **every**
accepted graph-producing effect's original payload and journal time, every
completed method sidecar's exact immutable result reference and contributors,
the three current trusted-main source/index/vocabulary blob hashes, and all
trusted engine Python source code. Fingerprinting does not reread the 175
historical method sidecars or 89 result/bundle pairs.

If the fingerprint matches the prior full build and it was validated less
than 24 hours ago, the gateway fetches the current graph and method catalog
at **one immutable coordination commit** and verifies both body SHA-256
digests and Git blob identities against the cursor. It returns the same
graph digest and counts, never an unverified or stale scientific upgrade.
The existing gateway then performs its separate canonical outbox readback
and reconciliation using exact accepted effects.

If any source changes, engine code changes, the output files differ,
a required read fails, or the cursor is missing/older than 24 hours,
the original deterministic graph + method projector runs in full. The gateway
independently verifies both published output documents at one pinned commit
before writing the replaceable cache cursor. A crash before cursor publication
will merely cause another full build. No duplicate admitted work or cached
receipt is possible through this cache.

Cursor: `research/project-coordination:
lab/factory/knowledge/PROJECTION_CURSOR.json`.

The cache file is **only a projection attestation**, not a source of
authority, a scientific result, or a scheduler liveness assertion. Manual
holds, source pin checks, archive/journal continuity, CAS publication,
standalone receipts and independent review remain unchanged.

### December 7: tolerate unrelated main commits

The December 6 projection failure has an
[exact historical input replay](../maintenance/projection-integrity-20261207/REPLAY.md).
A dashboard-only commit moved main during an otherwise valid full rebuild;
the old whole-head equality check rejected it after writing the correct graph.

Full rebuilds now read all three mutable source files at the original immutable
main commit. If main advances, verification compares those exact source blob
identities at a newly pinned commit. Changed or unavailable graph inputs still
fail closed; an unrelated dashboard publication does not. The executing code
remains frozen in the trusted checkout and in the fingerprint. The cursor
records both source and verification commits, and rebuild diagnostics name the
failed phase without exposing command contents.

## Monitor before further optimization

Gateway diagnostics now record `graph_projection.mode` (full-verified /
verified-cursor / full-legacy) and `request_phases` (API calls by phase).
Compare the first cold full rebuild with the next verified cache-hit run;
only then claim a measured improvement. Also inspect whether the *original*
pending W1 command has an accepted standalone and embedded receipt, rather
than assuming a successful workflow is an admitted research action.

A full rebuild occurs at least every 24 hours **on the next existing
gateway invocation**, without adding scheduled jobs. The existing weekly
state-machine audit remains separate.

If the shared REST budget is still regularly exhausted, phase two should
reduce front-desk repeated receipt reads (currently dozens per wake), the
historical graph-reconciliation receipt sweep, and display projection reads
through their own source-verified immutable indexes. These improvements must
not weaken verification of original commands or conceal failures.


## Phase two: historical gateway receipt verification

The live cold-run diagnostic (December 2, gateway 46828046577) recorded
**584 total requests**, broken out into 335 for graph projection and
**94 for outbox reconciliation**. The latter was mostly a separate GET for
every old, unchanged trusted projector receipt, despite immutable Git blob
identities.

`CONTROL.projector_receipt_policy = verified-projector-receipt-index-v1`
enables `projector_receipts.py`. On the first enabled run, every historical
projector receipt is still parsed and compared to the canonical journal
command, accepted receipt and trusted source record. The gateway then records
its exact Git blob SHA plus a canonical, order-independent digest of the
expected logical receipt in
`lab/factory/receipts/GATEWAY/VERIFIED_INDEX.json`.

On later runs, a single **pinned complete Git tree** verifies the unchanged
blob SHA for each receipt alongside the canonical expected logical digest.
If the index is absent, an entry changed, or the physical receipt is missing,
the gateway re-reads the original receipt or republished the exact accepted
one. Conflicting bytes, wrong modes, incomplete trees or changed original
commands fail closed. An interrupted index write only costs another cold
check; it never creates, admits, fabricates, or loses a research command.

The index is replaceable performance metadata, not authority. Legacy recorded
control snapshots retain their original exact-read path. Full journal/archive
hydration, accepted effect reconciliation, original standalone receipt recovery,
and the protected publication CAS are unchanged. The distinct
`verified-cursor` graph mode and request-phase counters remain available to
measure both improvements under real Actions runs.
