# Explicit GitHub connector gateway host

**Current role (December 7):** this is an optional operator recovery runtime.
The normal [public-repository Actions path](ACTIONS_BUDGET.md) executes the
trusted-main gateway after a worker's immutable command push. Scheduled workers
do not need a local shell, Python process or this adapter. The December 6
scheduled-worker capability blocker is preserved in the budget history.

The connector host is a separate runtime for the existing admission gateway.
It uses the authenticated GitHub connector to carry the gateway's repository
operations. It does not consume GitHub-hosted Actions runner minutes, require
an exported GitHub token, or create a new hosted service. ChatGPT execution and
GitHub API limits still apply. It is not a continuously running daemon.

## Enablement and identity

The default is disabled. A reviewed main change must explicitly install:

```json
{
  "connector_host": {
    "schema": "lab-connector-host-v1",
    "enabled": false,
    "repository_id": "1457475334",
    "allowed_actor_ids": ["603525"]
  }
}
```

Change `enabled` only under actual user authority. The account must also appear
in the existing `allowed_github_actors`. The bootstrap obtains the account ID
and login from the actual `github_get_profile` tool and repository identity and
write permission from the actual repository GET. Supplied JSON assertions,
copied Actions environment variables and model-generated facts are insufficient.
The transport driver is a trusted operational adapter under the same connected
account; it is not an adversarial multi-tenant authentication system.

## Trusted source bootstrap

1. Resolve current main through the connector and download its engine sources
   into a fresh isolated checkout. Verify the bootstrap file's Git blob SHA
   **before executing it**; code cannot authenticate itself before it executes.
2. Start `python3 -I lab/factory/engine/connector_host.py --checkout <absolute-root>
   --main-commit <exact-sha> --diagnostics <private-local-json>
   --rpc-dir <private-empty-directory>`.
3. The stdlib-only bootstrap obtains fresh account/repository/main observations,
   compares every engine Python file against the complete immutable tree and
   rejects missing, altered, extra, symlinked or compiled/cached executable files.
   It then imports the verified runner. Use a clean runtime checkout without
   `__pycache__`; `-B` alone does not prevent reading preexisting bytecode.
4. Policy/configuration reads are pinned to that same main commit. Before each
   visible write the host verifies main has not moved. A changed main requires
   a new verified invocation, not a policy bypass.

The existing Actions entry path remains unchanged. Connector execution uses an
explicit `ConnectorInvocation`, records `execution_kind: connector`, and never
sets `GITHUB_ACTOR`, `GITHUB_RUN_ID` or other fictional Actions provenance.

## Bounded private RPC driver

`connector_bootstrap.js` and `connector_driver.js` provide the repeatable
preparation and transport functions for `functions.exec`. Resolve trusted main,
fetch both JavaScript files at that exact commit, and verify their Git blob
hashes before evaluating them. They are administrator code; never evaluate a
worker command, artifact, response body or inbox file as JavaScript.

After loading the verified functions, prepare and start one invocation:

```js
const context = {tools, load, store};
const prepared = await prepareConnectorGateway(context, {
  key: 'unique_gateway_invocation_key',
  baseDir: '/absolute/scratch/directory',
  expectedMainCommit: exactMainCommit
});
const progress = await driveConnectorGateway(context, prepared);
text(progress); // sanitized status only
```

The preparation helper downloads a fresh isolated engine checkout, verifies
every executable blob, and saves its returned options under
`connector-prepared:<key>`. The driver keeps its separate process/request state
under `<key>`. Re-evaluate the same verified driver in subsequent exec cells and
continue with the same key and prepared options:

```js
const prepared = load('connector-prepared:unique_gateway_invocation_key');
const progress = await driveConnectorGateway({tools, load, store}, prepared);
text(progress);
```

Preparation also uses the gateway's existing `LAB_ARCHIVE_CACHE_DIR` capability.
It reads POOL at one immutable coordination commit and selects only the journal,
task and outbox objects referenced by that manifest. Missing objects are fetched
in parallel batches of at most eight. A verified standalone stdlib helper runs
with `python3 -I -B`, imports no engine modules, checks actual returned UTF-8 bytes
against the Git blob SHA and reported size, and recomputes each JSON object's
content-addressed SHA-256. Private batch files avoid putting large payloads into
shell arguments. Only fully verified batches publish through atomic local
renames; cache directories are mode 0700 and files mode 0600. No unreferenced
archive inventory is downloaded.

The shared cache lives at `<baseDir>/lab-connector-archive-cache`. Each preparation
rechecks the canonical content digest of every referenced cached object. Valid
objects are reused; corrupt regular files are replaced only with verified
downloads. Symlinks, unexpected permissions and changed directory identity stop
preparation. The returned `archiveCacheDir` is part of the saved invocation
identity and cannot change on resume. The driver validates the private directory
and its device/inode before explicitly setting `LAB_ARCHIVE_CACHE_DIR` in the
isolated host. With no selected cache it clears an inherited cache setting.
The existing host still verifies all manifest descriptors, journal and receipt
relationships, and the full reconstructed state digest. A newer coordination
head can require additional objects, which the unchanged reader fetches normally.

Cache reuse applies only when later invocations share the same filesystem.
Fresh worker environments still benefit from parallel preparation but cannot
assume an earlier worker's cache exists. The sanitized `archiveCache` summary
records the preparation commit and referenced/reused/downloaded counts. Setting
`prepareArchiveCache: false` explicitly disables this preparation optimization;
the gateway then retains its ordinary immutable archive reads.

Each drive call performs about 45 seconds of work, then returns progress; an
already awaited tool operation can take longer. Resume promptly, within the
host's 300-second response deadline. Run only one driver call at a time for a
given key; separate gateway invocations use separate keys and private directories.
Read chunks may run in parallel; remote
mutations and local writes remain sequential. The driver saves a dispatch marker
before every remote tool invocation and saves the exact actual response before
writing it to the spool. A known response can therefore survive an interrupted
local transfer without redispatching its mutation. If an interrupted dispatched
mutation has no saved actual result, the driver returns `unknown` and refuses
to replay it. Resolve the canonical outcome through a fresh verified gateway
invocation and the existing receipt rules. Lost driver state is not permission
to reconstruct and resend an individual write.

The driver captures the host's small notice/completion stream in a separate
private local file. It reserves the file with mode 0600, verifies its device and
inode before handing its descriptor to the isolated host, and checks identity,
permissions and monotonically increasing byte offsets on every read. Partial
JSON lines are retained until complete. Replacement or truncation stops the
driver. Short filesystem reads avoid the exec service's five-second minimum
for an empty-stdin process poll on every RPC. Process polling remains only an
idle failure check or final session collection. Driver state version 2 requires
a fresh invocation key when replacing the earlier stdout-polling driver.

`blocked` means a local transfer/integrity issue retained the current phase.
Inspect the sanitized reason before continuing. Repeating the same call cannot
override a checksum, scope, file-identity or canonical-CAS failure.

`FileTransport` emits only a small notice containing a request ID, private file
path, exact byte length and SHA-256. The complete tool request is in a mode-0600
file in a mode-0700 directory. This avoids truncating a large atomic tree/POOL
request through an exec tool's output-token limit.

The driver reads the request in bounded chunks inside tool orchestration,
verifies its byte count/hash, and invokes exactly the named tool with exactly
the arguments. The allowlist is:

- `github_get_profile`, approved metadata/directory `github_fetch` reads, and
  full `github_fetch_file` reads at explicit repository refs;
- `github_create_tree` and `github_create_commit`;
- `github_update_ref` with a known original parent and `force: false`;
- `github_create_file` for create-only contents writes, or `github_update_file`
  with the exact prior blob SHA for replacements.

The driver writes `{id, ok: true, result: <actual tool result>}` to a private
temporary response file, then atomically renames it to `response-<id>.json`.
For a known HTTP failure it may return `{id, ok: false, error: {status: 409}}`;
unknown exceptions use `ok: false` without inventing a server status. A timeout,
malformed response, unmatched ID or unknown write outcome stops the invocation.
Never print raw requests, responses, commands, POOL, lease tokens or prompts.
Only sanitized counters, diagnostics and final completion status may be shown.
Do not reissue a mutation because a transport response was lost.

`JsonLinesTransport` is retained for bounded fixtures. Production uses private
files because Git trees and canonical-state payloads can exceed tool output
limits. The driver must not silently truncate a request or substitute its own
interpretation of a gateway transition.

## Preserved admission and publication guarantees

The adapter delegates to the existing `runner.main`, API read/hydration methods,
host facts, front-desk authorization checks, immutable command scanner, reducer,
segmented storage codec and receipt recovery. It does not hand-edit canonical
state, fabricate worker identity, relax source/review gates or resume a pause.

The generic GitHub fetch tool returns decoded file text for file/blob URLs;
that is not a REST contents metadata response. Full file reads therefore use
`github_fetch_file`, retaining its actual encoding and blob SHA. The adapter
recomputes the Git blob hash from the returned exact bytes before constructing
the REST-shaped envelope consumed by the unchanged gateway reader. Directory
and namespace observations remain generic metadata reads. A valid JSON document
alone never supplies missing file identity or size evidence.

Binary source-cache validation uses the already observed immutable Git tree to
map the exact blob SHA to its pinned file path, then requests base64 bytes with
`github_fetch_file`. The returned bytes, SHA and size must match that tree entry;
the existing evidence validator separately checks the original SHA-256 source
pin. A generic decoded-text blob response is usable only if its exact UTF-8
bytes reproduce the requested Git blob SHA. Lossy text and unknown binary
representations remain operational failures.

Canonical state still publishes through one Git tree and a single-parent commit
with nonforced ref compare-and-swap. Connector ref updates additionally supply
the exact expected parent to the MCP tool. A concurrent writer is preserved;
the existing bounded re-read/recompute path handles confirmed conflicts.
Multiple connector executions therefore rely on the canonical CAS, rather than
pretending they share Actions' workflow concurrency lock.

Contents writes retain create-versus-replace semantics. The connector cannot
use the contents endpoint for POOL, force a ref, write main, or update a ref to
a commit whose parent was not established during this invocation. Unknown write
outcomes remain operational failures. Accepted embedded receipts recover a lost
standalone receipt without repeating the admitted transition.

Gateway diagnostics are sanitized and publish under
`lab/factory/diagnostics/connector/<invocation-id>.json`; they are observations,
not admission receipts. A completion record means the gateway sweep ended.
Workers still require the exact accepted receipt before starting their work.

## Deployment verification

Before enabling a new connector deployment: run connector policy/transport tests, the production storage
CAS and receipt-crash cases, and the existing gateway suite; independently
review the actual host, caller hook and transport driver. After enabling, verify
one real authenticated invocation and its canonical receipt at an immutable
commit. A local fixture is not evidence of a deployed gateway. Keep the lab
paused until the replacement runtime and worker handoff are verified, then use
the applicable new exact front-desk authorization to resume. The December 7
Actions restoration follows its separate paused-canary and resume sequence in
ACTIONS_BUDGET.md; it does not require this adapter in every scheduled worker.

```sh
python3 -m unittest discover -s lab/factory/tests -v
node lab/factory/tests/test_connector_bootstrap.js
node lab/factory/tests/test_connector_driver.js
```

