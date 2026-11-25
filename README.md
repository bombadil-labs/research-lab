# Bombadil Research Lab
**Production admission gateway:** Worker claims and completions now pass through the tested GitHub Actions gateway, not direct edits to `POOL.json`. Workers write immutable commands on their own `research/commands-w*` branches and act only on accepted receipts. See [the gateway protocol](lab/factory/engine/PROTOCOL.md) and [admission status](lab/factory/ADMISSION.json). The three hourly schedules are enabled; the first newly scheduled research handoff after cutover remains to be observed. The standalone 87-test runtime is preserved on `research/runtime-publication-v1` as a reference implementation, not installed over the newer gateway.


A private research notebook and semi-autonomous workshop, with Yang–Mills as its first program. Myk's chat is the primary interface. Unrelated questions enter with their own purpose, evidence standard and research/fallow/hold intent.

**Scientific status belongs to each source-pinned question and its reviews.** The original Yang–Mills program has no established mass-gap proof or verified physical exponential clustering estimate. Research infrastructure is not mathematical progress.

## Start here

- **[Live protected dashboard](https://ym-frontier-dashboard.vercel.app)** — project evidence, review verdicts and timestamps.
- **[Hourly worker-pool protocol](lab/factory/WORKER_POOL.md)** — state-driven workers, immediate Git claims, independent review, daily reconciliation.
- **[Live queue / who is working on what](https://github.com/bombadil-labs/research-lab/blob/research/project-coordination/lab/factory/POOL.json)** — authoritative task state, leases, dependencies and immutable result references.
- [Question inbox](lab/factory/INBOX.json) · [Control / pause](lab/factory/CONTROL.json) · [Current schedule registry](lab/factory/POOL_TASKS.json).
- [Intuition Pumps](INTUITION_PUMPS.md) · [Research contract](RESEARCH_CONTRACT.md) · [Claim archive](CLAIMS.json).

## Ongoing service, evidence-driven work

Three existing jobs now wake **hourly** as interchangeable workers, rather than six-hour fixed curator/investigator/reviewer roles. Each reads the queue, claims a ready task in Git BEFORE working, and records completion with immutable evidence. Research, review, synthesis and repair are task types. A worker cannot approve its own result.

Up to three tasks run at once, at most two investigations and one shared publication/planning operation. The old four-investigations/day cap is removed. Six-unit question rounds can renew after independent review and a reasoned within-scope decision; two consecutive no-leverage units still pause the method. Idle capacity is not an obligation to manufacture experiments.

A daily pass around **8 a.m. Eastern** checks failed/stale leases, blocked dependencies, orphan results, stale reviews, repo/dashboard drift and registered schedules. It recovers evidence before retrying and never steals work merely because a lease expired. Serious blockers are surfaced immediately; routine worker updates stay in Git and the dashboard. Weekly portfolio review is folded into the daily pass.

These are scheduled execution opportunities, not guaranteed simultaneous runs, freshly isolated chats, hard spend limits or exactly-once execution. Model/effort selections were not changed. Only user/front desk may change control, budgets, scope or schedules. No automatic external PRs, merges, paid compute, publication or new worker swarm.

## Current scientific handoff

**[F001 — Follow the disagreement](lab/factory/questions/ym-replica-exchange.md)** tested a two-copy local exchange against the actual Wilson law. Its first unit completed and was independently assistant-reviewed narrow/faithful. A naive free raw-coordinate swap failed; the reviewer preserved the distinction from valid weighted changes of variables. Pool migration queues synthesis of that result and a decision on a materially different continuation—not a replay.

Prior P1 worst-case single-link contraction stays paused; P2 generic fixed-tag symmetry formalization stays retired as an upstream duplicate. Boundary-continuation remains fallow, not automatically activated by higher throughput. Current statuses belong to the live queue; this paragraph is a migration snapshot.

## How we generate questions

The intuition atlas preserves Turtle Beam, Wet Math, holonic coherence, narrative gauges and unfinished associations. Myk's originating words remain separate from assistant interpretations and tested formalizations.

Scientific review asks whether the argument and evidence are sound. Narrative review asks whether we still answered the original question, or replaced it with an easier one. Neither substitutes for the other. Negative tests and corrections stay visible; failed translations do not erase their originating images.

## Provenance and source discipline

The [YM contract](RESEARCH_CONTRACT.md) targets an actual-source normalized gauge-invariant connected physical-distance estimate, including full footprints, cutoff/volume/stage, terminal covariance, scale increments and later spectral reconstruction. Non-YM questions keep their own contract.

- Construction: `yang-mills-group/OpenAI-YM-20261028`, historical pin `3456e5e75cf8d4cd558955a5c7638fba2d68f464`; reopen actual current declarations for new work.
- Related research: `rohanarun/yang-mills-mass-gap-auto-research`, historical pin `ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6`; check primary dependency modules and relevant PRs before novelty claims.
- [Run index](RUN_INDEX.md) and historical `runs/` preserve original artifacts/hashes. Later immutable reviews may supersede earlier claims.
- [Workshop overview](lab/factory/README.md), [dashboard protocol](dashboard/README.md), [local queue tests](lab/factory/test_pool_rules.py).

Research artifacts stay on private role-by-task branches; shared publication pointers require a queue lease. The existing lightweight dashboard workflow alone may write generated data to main. Historical STATE/CLAIM/HANDOFF pointers and older task registries do not control the v2 pool. Disabled legacy tasks and the unrelated prediction watch are unchanged.

This is an independent research repo, not an upstream Lean fork. Local bootstrap `a633360` remains in the original bundle; remote import `6f86213` preserved that snapshot. No assistant review is independent human peer review.

## Local checks

```sh
python3 scripts/check_catalog.py
python3 -m compileall -q runs
(cd lab/factory && python3 -m unittest -v test_pool_rules.py)
```

Integrity, syntax and local transition checks are not mathematical proof verification or a distributed-scheduler guarantee.
