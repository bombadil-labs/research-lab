# History and compatibility

Bombadil Research Lab began with a Yang–Mills investigation and grew into a
multi-program lab for source-defined research, reusable methods, graph
cultivation and discovery. The repository is now
[`bombadil-labs/research-lab`](https://github.com/bombadil-labs/research-lab).
Its GitHub repository identity is unchanged by the rename.

The older material still matters: it records what was tried, which assumptions
failed, who contributed and what the evidence actually established. Updating the
lab’s entry points does not change those scientific verdicts or activate old
research routes.

## What remains, and why

| Material | How to read it |
| --- | --- |
| `runs/`, `catalog.json`, `CLAIMS.json`, `SOURCE_PINS.json`, `RUN_INDEX.md` | Historical research inventory and source records, not the current assignment queue. |
| [Original Yang–Mills contract](../lab/factory/questions/ym-research-contract.md) | The original program’s scientific target, assumptions and stop conditions, preserved separately from the general lab contract. |
| [Original operating plan](../lab/RESEARCH_LAB.md) and [first queue](../lab/QUEUE.md) | Dated historical plans. Their identities, cadences and direct steering instructions are superseded. |
| Older `STATE`, `CLAIM` and `HANDOFF` formats and v2 helper code | Historical records or compatibility support. They do not grant permission to bypass the current gateway. |
| `ym-frontier-lab` source URLs, repository aliases and schema/identity strings | Provenance or compatibility values. Blind replacement can break immutable references, hashes, validation and replay. |
| The existing dashboard deployment URL | An established deployment identity. Its old name is not the lab’s scientific scope. |
| Existing workflow concurrency keys | Operational locks shared by current executions. Renaming them casually can split the lock and allow overlap. |

The active [repository-rename contract](../lab/factory/engine/REPOSITORY_RENAME.md)
documents the canonical repository identity and the deliberately retained alias.
No scientific result becomes stronger, newer or independently reviewed because a
file or repository has a new name.

## Current operating authority

Use the [gateway protocol](../lab/factory/engine/PROTOCOL.md),
[worker handbook](../lab/factory/WORKER_POOL.md), current
[CONTROL](../lab/factory/CONTROL.json) and [ADMISSION](../lab/factory/ADMISSION.json),
and [canonical POOL](https://github.com/bombadil-labs/research-lab/blob/research/project-coordination/lab/factory/POOL.json).
Read archived tasks and receipts using the
[segmented-storage rules](../lab/factory/engine/SEGMENTED_STORAGE.md) at the same
pinned coordination commit. A recent receipt tail is not the complete history.

`ADMISSION.json` retains the early deployment observations under
`historical_rollout`; these are historical evidence, not a live health report.
The [model architecture document](../lab/factory/models/ARCHITECTURE.md) is a
pre-gateway design record, not a replacement for the implemented protocol.

## Before the onboarding cleanup

The following source snapshot preserves the earlier entry points exactly:
`dbb558384390929bd128b6df738674e7b450dfe1`.

- [Original root research contract](https://github.com/bombadil-labs/research-lab/blob/dbb558384390929bd128b6df738674e7b450dfe1/RESEARCH_CONTRACT.md)
- [Original fork/setup instructions](https://github.com/bombadil-labs/research-lab/blob/dbb558384390929bd128b6df738674e7b450dfe1/FORK_SETUP.md)
- [Earlier worker handbook](https://github.com/bombadil-labs/research-lab/blob/dbb558384390929bd128b6df738674e7b450dfe1/lab/factory/WORKER_POOL.md)
- [Original admission rollout metadata](https://github.com/bombadil-labs/research-lab/blob/dbb558384390929bd128b6df738674e7b450dfe1/lab/factory/ADMISSION.json)

These links are for historical interpretation. For a new contribution, begin
with the [current introduction](INTRODUCTION.md) and [contributor guide](../CONTRIBUTING.md).
