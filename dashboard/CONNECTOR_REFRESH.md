# Manual connector refresh

`connector-refresh.js` runs the existing Observatory projector and static privacy
check through the authenticated GitHub connector and a private local Node runtime.
It needs no GitHub token in the executor and allocates no Actions runner. It does
not create an automation or change Vercel deployment protection.

Load the helper only after verifying its blob against trusted main. In
`functions.exec`, evaluate it as a function body returning these named functions:
`driveDashboardRefresh`, `prepareDashboardPublication`, `publishDashboardRefresh`,
and `resolveDashboardPublication`. Pass `{tools, load, store}` as the context.

## Prepare and inspect

Call `driveDashboardRefresh(ctx, {key, root, maxSteps: 16})` with a new stable key
and an absolute private scratch root. The root must belong to the caller and have
mode 0700. It is created with that mode if absent. Subsequent calls need only the
same key and `maxSteps`. Optional `python` and `node` select local executables.

Repeat bounded calls until the status is `prepared`, `unchanged`, or `blocked`.
The helper resolves immutable main and coordination heads, verifies complete
tree inventories, and downloads only the projector, privacy-build assets, main
policy inputs, four canonical sources, and archive shards needed for the most
recent 24 completed tasks. Confirmed absence is allowed only for the optional
backlog. API failures never become absence.

Every downloaded or reused cache object is checked against its Git blob hash and
size before materialization. Raw source files stay in private scratch files and
are not returned in progress reports. The unchanged `build-data.mjs --inputs`
adapter builds the projection; the unchanged `build-site.mjs` performs the existing
forbidden-field check and eight-file static allowlist build.

The prepared result identifies its source commits, revision, local output path,
byte size, Git blob hash and SHA-256. It has made **no remote writes**. Exact equality
with main's existing `dashboard/data.json` returns `unchanged` without publishing.

## Publish the reviewed result

After checking the concrete artifact, call
`prepareDashboardPublication(ctx, key, prepared.output.sha256)`. Continue bounded
`driveDashboardRefresh` calls until `publish_ready`; these calls only transport
the local output internally. Then call `publishDashboardRefresh(ctx, key)`.

Before its first remote write, the publisher hashes the exact assembled upload
bytes and checks both the approved SHA-256 and Git blob hash, as well as byte size.
A same-size local edit or corrupted transport is rejected before upload. It then
requires the original main head and expected data blob, creates a blob matching
the reviewed output, verifies a tree changing only
`dashboard/data.json`, verifies a commit with that exact main parent, and updates
main using a nonforced compare-and-swap. It cannot update canonical branches.
If main moves, prepare a new snapshot. Never bypass the parent check.

An uncertain ref update returns `publication_unknown`. Use
`resolveDashboardPublication(ctx, key)` to read the actual head and ancestry;
this resolver never retries a write. Preserve the candidate identity until its
outcome is resolved. Do not submit an unrelated replacement publication.
Unexpected connector or local error text is withheld from returned status;
only fixed internal validation messages may be reported.

## Scope and limits

The main input pin skips only first-parent commits proven to change generated
data alone. This avoids publication feeding its own next input pin. It is a
conservative stable pin, not a claim that unrelated main changes or coordination
diagnostics are semantically irrelevant. Immutable blob caching avoids repeated
downloads; a changed source head can still regenerate the full read model.

The current projection is approximately 9 MB. Initial source acquisition is
approximately 6.8 MB plus projector/static assets; publication transfers the full
generated blob. Keep output and raw source contents out of chat/tool summaries.
This helper does not implement a periodic refresh. A future integration may
invoke it once at the end of an actual handoff, after reviewing its read/write
scope and current budget policy.

Publishing main can trigger the existing Vercel Git deployment. Keep all existing
deployment protection, CSP and static allowlist settings. No deployment settings
or visibility changes are made by this helper.

Run focused checks from a full repository checkout with:

```sh
node --test dashboard/test-connector-refresh.mjs
```

For an isolated test workspace, `DASHBOARD_PROJECTOR_ROOT` may point to a verified
checkout containing the existing projector and static assets. Tests use those
real modules and local synthetic canonical fixtures; they make no live writes.
