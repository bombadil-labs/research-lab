# Segmented POOL storage — user-authorized November 24, 2026

## Authority and compatibility

The authoritative **logical** pool and its v3/v4 reducer semantics are unchanged.
The gateway is the only writer. Neither workers nor HEALTH may manually edit the
POOL snapshot, archive objects, journals, receipt indexes or branch refs.

The physical `research/project-coordination:lab/factory/POOL.json` is now a
compact manifest and working-state projection when
`_storage.schema == "lab-pool-storage-v1"`. Older commits without `_storage`
contain the original full monolithic state. The gateway transparently accepts
both physical formats. It always reconstructs the full logical state before
calling the deterministic reducer. A storage-only migration leaves revision,
lease tokens, worker slots, attempts, results, approvals, and journal hashes
unchanged; its atomic Git commit records the migration.

## Reading a current task and the complete history

Fetch current POOL first, exactly as before. For a large file whose Contents
response has empty content but a SHA, use the Git blob API with that exact SHA;
do not interpret empty content as an empty queue. All ongoing tasks (ready,
running, blocked, needs_recovery and other nonterminal states) are full records.
For terminal tasks, the top-level `tasks` array retains all IDs, status,
question, dedupe keys, dependency/parent commit pins, authors, result refs,
review targets, attempt identities and progress clocks. A terminal entry with
`_archive: {bucket, index}` is an index, not the entire historical task.

For detailed terminal tasks (e.g. original attempt token, checkpoint
contributors, prior scope, artifact/late-evidence history), pin the POOL's
exact coordination commit. Find
`_storage.task_segments[str(bucket)].path`, read that JSON at the same commit,
and use `records[str(index)]`. The full task is preserved byte-for-byte at
the logical JSON level. If a later accepted review or late-evidence event
changes an archived record, it gets a new immutable bucket path; earlier
bucket files and commits remain accessible.

`_engine.journal` and `_engine.receipts` are the **recent tail**, not all
history. Use `_storage.journal_count` and `receipt_count` for complete
accepted totals. For an older accepted command ID, read its standalone receipt
as always, or use `_storage.receipt_index[command_id]` to locate the ordinal
in `_storage.journal_segments`. That file contains `journal` and
`receipts` for the sealed prefix. For a full audit, concatenate journal
segments in listed order, then the tail; union archived receipt maps and
the tail receipt map. The hash chain and exact replay facts are unchanged.
The standalone receipt namespaces and worker receipt INDEX are unchanged.

All pending/reported/failed effects (including late evidence/decomposition)
remain full records in `_engine.outbox`. Verified, superseded and
not-required terminal effects keep identity, kind, disposition and resolution
reference; full payloads/observations/evidence are in the analogous
`_storage.outbox_segments[str(bucket)].path`, `records[str(index)]`.
Superseded never means delivery succeeded. Counts in POOL are not missing
effects simply because their detailed payloads have been archived.

Always fetch referenced archives at the same pinned coordination commit;
compare the manifest reference and the archive's SHA-256 content digest if
auditing. The gateway checks every object's digest, contiguous event revisions,
previous/event hashes, receipt bijection, exact summary indexes, full logical
state digest, and exact round-trip equality before publishing.

## Atomic storage and failure behavior

The trusted GitHub host reads a pinned branch head and expected physical POOL
blob SHA. It encodes the full state with deterministic content-addressed
immutable segments, builds a Git tree with the new POOL and newly required
archive objects, reuses existing archive blobs by SHA, and creates a child
commit of that exact branch head. A **non-forced** branch ref update publishes
everything at once. If any other writer moves the branch, a divergent commit
is rejected; use fresh snapshot/CAS retry as in the existing protocol.
An unsuccessful ref update leaves only unreachable Git objects, never a
partial accepted transition. Older archive objects are never deleted.

After successful publication the gateway reads the exact commit back and
reconstructs the logical state before reporting success. If publication is
uncertain or post-commit readback fails, the workflow fails operationally:
the next run can recover the accepted embedded receipt. Never fabricate a
rejected receipt for an ambiguous publication or repeat an accepted action.

## Limits and future work

The reducer still receives a hydrated logical snapshot and reads archival
history when needed. Content-addressed object caching within each gateway
invocation reduces repeated requests, but this is not yet an incremental
database or bounded total-replay-cost redesign. POOL retains compact
historical indexes, so its size still grows slowly with the number of
obligations and command IDs. The large-file fallback remains in place.
Old archived versions remain reachable for audit; branch history and
standalone indexes/graph have independent scaling limits. No research scope,
worker schedule, budget, model, external publication or approval is changed.
