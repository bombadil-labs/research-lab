# Research workshop — operations

Myk's chat is the front desk, private Git holds the canonical records, and the
dashboard projects accepted evidence. The workshop supports separately scoped
research questions. Yang–Mills was its first program; its proof target and
retired routes do not define every subsequent project.

## Start here

| Need | Authoritative starting point |
|---|---|
| Worker scope, permissions and scientific limits | [WORKER_POOL.md](WORKER_POOL.md) and [CONTROL.json](CONTROL.json) |
| Commands, admission and accepted receipts | [engine/PROTOCOL.md](engine/PROTOCOL.md) and [ADMISSION.json](ADMISSION.json) |
| Current assignments, mode, attempts and approval gate | [Live coordination POOL](https://github.com/bombadil-labs/research-lab/blob/research/project-coordination/lab/factory/POOL.json) |
| Pending receipts and continuation of an existing claim | [WORKER_HANDOFF.md](engine/WORKER_HANDOFF.md) |
| Attempt recovery when the live pool selects v4 | [SPECULATIVE_V4.md](engine/SPECULATIVE_V4.md) and [V4_WORKER_WAKE.md](engine/V4_WORKER_WAKE.md) |
| Archived tasks, receipts and journal history | [SEGMENTED_STORAGE.md](engine/SEGMENTED_STORAGE.md) |
| Exhaustion, proposals and human approval | [IDEATION_GATE.md](IDEATION_GATE.md) |

Read current main configuration and the current coordination branch before
acting. Live mode and assignments come from POOL; enabled schedules and runtime
liveness require their own readbacks. A static README, rollout note or dashboard
is not a live-state report. If POOL uses segmented storage, its recent journal
and receipt tail are not the whole history: resolve archives at the same pinned
coordination commit.

Other useful entry points:

- [Registered schedules](POOL_TASKS.json) and the [question inbox](INBOX.json),
  preserving research/fallow/hold intent and original words.
- [Standing questions](engine/STANDING_QUESTIONS.md) for durable curiosities that
  guide proposal generation without authorizing experiments.
- [Automatic research discovery](engine/DISCOVERY.md) and its
  [proposal-only backlog](https://github.com/bombadil-labs/research-lab/blob/research/project-coordination/lab/factory/discovery/BACKLOG.json).
- [Graph cultivation](engine/CULTIVATION.md), [method memory](engine/METHOD_MEMORY.md)
  and [method cartography](engine/METHOD_CARTOGRAPHY.md).
- [Bounded visitor reviews](engine/VISITORS.md) and
  [repository rename compatibility](engine/REPOSITORY_RENAME.md).
- [Narrative intuition atlas](../../INTUITION_PUMPS.md).

## How work proceeds

Workers first resolve pending commands and any existing claim. They select one
ready, authorized task, submit an immutable command on their registered lane,
and wait for an **accepted gateway receipt before substantive work**. Follow the
paced receipt checks and resumption rules in WORKER_HANDOFF. Workers never edit
POOL, its archives or its event journal directly.

Work preserves the frozen question, intuition, falsifier and scope. Evidence is
append-only at a unique task/run path and pinned to an immutable commit. The
gateway admits completion, schedules exact-commit independent review, and
records follow-up and projection intents. Completion is an execution outcome;
it is not scientific approval. The reviewer must be outside the result's full
contributor set, including adopted checkpoint authors.

Reviewed findings may support materially different continuations within the
user's existing scope. Workers propose a new agenda for Myk's approval; an
explicit user research request authorizes its stated scope.
An empty queue does not authorize invented work: resolve reviews, recoverable
handoffs, conditional follow-ons and installed cultivation before entering the
singleton ideation gate.

## Capacity and identities

The configured ordinary pool has three admissions, at most two scientific, with
one task per worker identity and one shared publication/planning resource.
W1–W3 are hourly worker slots; HEALTH performs daily reconciliation. CURATOR has
a separate single maintenance admission. Up to three separately admitted
visitors may perform only the exact method reviews in their front-desk grants.
SCOUT is a separate proposal-only literature feed and consumes no research or
maintenance admission. CONTROL and the specific role protocols govern these
boundaries; a held admission does not establish that a process is currently live.

Human access to the repository or a shared ChatGPT project does not register a
worker identity. Visitors need an actual distinct execution, an immutable exact
task grant, their dedicated lane and gateway acceptance. No general external
model import or autonomous expansion of the worker registry is implied.

Up to four questions may be active. Each question has six research units per
checkpoint round, renewable through independent review and an explicit
within-scope decision. Two consecutive no-leverage units pause a route. The
original four-investigations-per-day cap and six-hour fixed roles are historical.

## Recovery and human control

Ordinary claims use a 90-minute lease. Accepted checkpoints record substantive
progress; a heartbeat alone does not. Expiry is not proof of worker death.
Use the applicable gateway recovery path for completed orphans, stalled v4
attempts, planner handoffs and empty ideators. Preserve failed attempts and
partial evidence. Operational recovery never turns a scientific failure into
permission to repeat a stopped experiment.

Daily HEALTH checks actual run records, delayed receipts, failures, artifacts,
review coverage, projection drift and intended schedules. It reports unknown
liveness rather than guessing. The weekly portfolio review is part of that
daily pass. Routine claims and idle wakes remain in Git/dashboard; meaningful
reviewed findings and urgent blockers are surfaced.

Myk can pause the lab or a question in chat. User/front desk owns CONTROL, INBOX
and general schedule changes. Worker permissions exclude external publication,
PRs/merges, purchases, paid APIs, expensive CI, deployments, secret access and
new agents or schedules. The narrowly authorized approval-gate suspension and
cultivation scheduling paths are documented in their protocols. Existing model
and effort choices remain unchanged; no guaranteed isolated context or
simultaneous execution is claimed.

## Research history

The early F001-U1 replica local-swap investigation was independently reviewed as
scientific **narrow**, narrative **faithful**. The raw free swap failed; that did
not exclude a general weighted change-of-variables possibility. Its migration
receipt and immutable result/review pins remain in [WORKER_POOL.md](WORKER_POOL.md).
That handoff is history, not a statement of today's queue.

The P1 worst-case single-link contraction route remains paused, and P2 generic
fixed-tag symmetry remains a retired upstream duplicate. No physical
selected-law exponential correlation bound or mass-gap proof has been
established. The intuition atlas generates questions; source evidence settles
mathematical claims.

The [earlier operating notes](https://github.com/bombadil-labs/research-lab/blob/dbb558384390929bd128b6df738674e7b450dfe1/lab/factory/README.md)
preserve the v2 rollout and its later overrides. They are historical context,
not a fallback admission procedure.

## Local protocol development

```sh
python3 -m unittest discover -s lab/factory/tests -v
```

Run this from the repository root when changing the engine. These checks cover
local state transitions and host behavior; they do not establish live scheduler
concurrency, notification delivery or exactly-once physical execution.
[pool_rules.py](pool_rules.py) and its older local tests remain historical helpers,
not the live queue mutation path.
