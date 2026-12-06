# Bombadil Observatory

A private research workspace for Myk, Brooklyn and collaborators, at the existing
[protected dashboard](https://ym-frontier-dashboard.vercel.app).

The interface answers five everyday questions:

| Workspace | What it makes visible |
| --- | --- |
| Overview | Open questions, ready work, recent findings and decisions, attention items, cultivation |
| Portfolio | Each question's original packet, recorded stages, tasks, findings and latest synthesis |
| Atlas | Searchable methods and graph neighborhoods, exact-definition assessments, scope, conditions, preserved/lost information and source evidence |
| Frontier | Standing questions, source-backed literature leads, proposal and follow-on records |
| Operations | Recorded admissions, capacity, accepted progress, unresolved obligations and source freshness |

Global search, record links, keyboard navigation, responsive layouts, and a
list alternative to the graph support ordinary use. Pins and the previous-visit
timestamp are stored only in that browser. They are not shared annotations or
lab instructions. Record links still require the existing collaborator access.

## What the display means

This is a read-only projection of recorded evidence. It cannot admit a task,
select a proposal, retry a gateway command, change a schedule, or edit research
state. A task marked **Admitted** holds permission to work; its live process
state remains **unknown**. Accepted checkpoints and accepted results are
separate observations. Notification effects are follow-through obligations,
not automatically scientific blockers.

Milestones indicate recorded stages, not estimated percentage completion.
Independent-review labels bind an exact result commit. An assistant assessment
is not human peer review. A negative result or stopped route remains visible.
Methods retain separate definitions, assessments, references, adoption records,
and recorded costs; a graph link or positive reference does not establish a
speedup. Literature leads are visibly unapproved and retain their read depth.

Graph nodes and assertions come from the recorded graph. Multiway assertions
are displayed as intermediate records with their named roles. Role-map order
does not imply direction: these incidence links have no arrowheads. A mapping's
directional meaning, conditions, retained information and losses live in its
explicit semantic contract. Layout distance and neighborhood density have no
scientific meaning. The diagram is bounded to keep it readable; relationship
lists retain the full inspectable inventory.

## Sources and freshness

`build-data.mjs` reads a single immutable `research/project-coordination` commit
and a trusted main input commit. The projection consumes:

- `lab/factory/POOL.json`, including compact task indexes and verified archive
  shards for the most recent 24 completed records;
- `lab/factory/knowledge/METHODS.json` and `GRAPH.json`;
- the optional discovery backlog;
- main's `CONTROL.json`, `ADMISSION.json`, and `STANDING_QUESTIONS.json`.

The whole task inventory is retained. Older compact records may have less
expanded detail, and the latest-result feed is capped at 60 records. Their
immutable source links remain available. Missing optional sources are reported;
failed reads, malformed JSON, or digest mismatches fail the build rather than
pretending the queue is empty. The projector has no canonical write path.

Automatic GitHub-hosted dashboard refreshes are disabled under the December 6
[Actions budget repair](../lab/factory/engine/ACTIONS_BUDGET.md). The
[connector refresh](CONNECTOR_REFRESH.md) provides an explicit on-demand path
using the existing source-pinned projector and privacy checks. It publishes only
changed `data.json`; Vercel's existing Git integration deploys main. This adds no
recurring refresh schedule. Deployment queues can delay delivery.

While visible, the page checks the published snapshot every minute. It displays
the source snapshot time, canonical revision, and the time the browser checked.
Operations separately shows the latest recorded scientific evidence and health
scan. A snapshot older than 90 minutes is flagged. A failed refresh retains the
last readable snapshot with a warning; it never relabels old data as fresh.

The connector records its exact reviewed main source commit and coordination
commit. It looks through commits proven to change only generated `data.json`,
so publishing a snapshot cannot itself create another input change. Builds of
unchanged input are stable.

## Privacy and deployment

Keep the existing Vercel protection on **all deployments**. Deployment protection
is enforced by Vercel, not by the app's private-workspace label. `vercel.json`
builds a clean `dist/` and serves only these eight files:

`index.html`, `mark.svg`, `observatory.css`, `atlas.css`, `app.mjs`, `atlas.mjs`,
`view-model.mjs`, and `data.json`.

The read model is explicitly allowlisted. It excludes ownership tokens, raw
receipts, journals, scheduler credentials, and effect payloads. Build validation
also rejects credential/state-container keys. The browser has no GitHub token,
analytics, remote fonts, or third-party script dependency. Source strings are
escaped, links are validated, and CSP permits scripts and data requests only
from the app's origin. Evidence links open the user's existing authenticated
GitHub access; the Observatory does not extend that access to a collaborator.

## Development

There are no npm dependencies. With the repository's coordination ref fetched,
run from the repository root:

```sh
git fetch --no-tags origin \
  '+refs/heads/research/project-coordination:refs/remotes/origin/research/project-coordination'
node dashboard/build-data.mjs
node --test dashboard/test-*.mjs
node dashboard/build-site.mjs
```

The static host should serve `dashboard/dist`, never the repository root. The
Vercel project retains `dashboard` as its root directory and uses the checked-in
build settings. The old `factory-portfolio.mjs` and repository-link helpers are
retained for compatibility and historical tests; the active entry point is
`build-data.mjs` → `observatory-data.mjs`.

For an offline connector snapshot, `build-data.mjs --inputs /absolute/directory`
uses a `snapshot.json` containing `coordinationCommit`, `mainCommit`, and
`sourceTimestamp`. Coordination files live below `coord/` in that directory;
main source files must be the verified versions in the checkout. Missing files
must mean confirmed absence, not an API failure. This adapter does not establish
provenance by itself: the caller must verify the immutable input pins first.

Tests cover exact review targets, secret exclusion, segmented-storage digests,
missing-source failures, independent clocks, admission accounting, semantic
contracts, graph topology and bounded rendering, URL/HTML handling, local pins,
and deep links. Browser checks cover the five workspaces, inspection, search,
pins, graph-to-record navigation and narrow-screen layout.

## Deliberate first-release limits

The Observatory has no shared notes, collaborative pin lists, historical graph
replay, automated hypothesis generation, or live scheduler probe. Those need
separate contracts and evidence sources. This release makes the existing record
usable without creating a second source of research authority.

