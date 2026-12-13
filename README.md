# Yang–Mills Frontier Lab

Read-only research archive and working notebook for investigating standalone rigorous contributions to the **actual** four-dimensional SU(2) Yang–Mills mass-gap frontier.

**Status: research, no mass-gap proof, no verified physical exponential clustering estimate.**

This is the **independent GitHub research repository** at [`bombadil-labs/ym-frontier-lab`](https://github.com/bombadil-labs/ym-frontier-lab), not a fork or checkout of the upstream construction. It preserves dated source-based research notes, executable finite diagnostics, negative results, and claim statuses from the conversation. The original local bootstrap commit (`a633360`) is preserved in a separate Git bundle; the GitHub import commit (`6f86213`) preserves the same tracked snapshot on top of the repository's preexisting initial README commit.

## How we generate questions

**[Intuition Pumps — narrative gauges and relational stories](INTUITION_PUMPS.md)** preserves the Turtle Beam, Wet Math, holonic-coherence, and associative reasoning that inform this lab. It includes twelve narrative pumps, mathematical neighbors, unfinished questions, and a translation-record template. Myk's originating frame remains distinct from assistant interpretations and testable mathematical claims.

The intuition atlas records **why we thought to ask a question**; the [research contract](RESEARCH_CONTRACT.md) specifies **what an answer must establish**. Neither replaces the other. Preserve the strange image, test the precise translation, and keep failures and corrections visible.

## Live lab dashboard and current research

- **[Open the protected live dashboard](https://ym-frontier-dashboard.vercel.app)** — one-screen proof status, two active project tracks, latest evidence and independent review.
- [P1 — normalized connected response](lab/projects/selected-response/PROJECT.md), [P2 — Branches and fixed-tag Lean](lab/projects/branches-formalization/PROJECT.md).
- [New bounded task registry](lab/projects/LIVE_TASKS.json); [dashboard refresh and handoff protocol](dashboard/README.md).
- [Final completed prior sprint](https://github.com/bombadil-labs/ym-frontier-lab/blob/387d3ec1bb0514f02c11d66cea123ba06185e95f/lab/iterations/2026-11-14T1530Z-S/SYNTHESIS.md) remains archived. Its older recurring tasks were disabled; the registry at lab/TASKS.json is historical.

The dashboard's GitHub Action writes **only** generated `dashboard/data.json` to main; research evidence stays on branches until reviewed. The site is protected by Vercel SSO, and timestamps expose staleness when refreshes are delayed.

## Scheduled research lab (November 14, 2026)

The initial five independent, **bounded** scheduled tasks conducted Yang–Mills-first research: joint-loop response (A), signed exact-cover normalization (B), physical reverse transport (C), adversarial review (D), and synthesis/steering (S). They wrote to non-main branches and were subsequently stopped by the synthesis coordinator; the 12-cycle proposal was superseded by the actual finite sprint. A new separate two-project sprint is recorded above. They are not guaranteed parallel compute subagents; task model/effort is UI-controlled. No PRs or merges are automated.

- [Research operating protocol](lab/RESEARCH_LAB.md)
- [Initial falsifiable queue](lab/QUEUE.md)
- [Task IDs and branches](lab/TASKS.json)
- [Synthesis steering branch](../../tree/research/synthesis/lab/steering/LATEST.md)

**Main remains a reviewed archive; active exploratory evidence is branch-scoped until promoted.**

## Mission

Use [the actual Yang–Mills source](https://github.com/yang-mills-group/OpenAI-YM-20261028) to identify **a missing physical correlation/response estimate**, with cutoff, volume, flags, branch choices, observable footprints, physical scales, and spectral reconstruction tracked explicitly. Use [Groovy](https://github.com/bombadil-labs/groovy-commutator), Turtle Beam, and holonic coherence to generate questions and alternative representations; preserve raw associations in the [intuition atlas](INTUITION_PUMPS.md). Before a substantive mathematical experiment, select a source-matched, falsifiable question. Never claim a proof from a toy analogy or a noise/perimeter factor.

## Repositories and provenance

- Construction upstream: `yang-mills-group/OpenAI-YM-20261028` pinned at `3456e5e75cf8d4cd558955a5c7638fba2d68f464` (historical source analyzed).
- Existing related research and PRs: `rohanarun/yang-mills-mass-gap-auto-research` main previously checked at `ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6`; PRs #10–#13 were open at latest local check. Do not duplicate its existing theorems or PR #13 regular-sector tails.
- Our source files are under `runs/`, unchanged from dated local research artifacts. `catalog.json` records file hashes and `CLAIMS.json` classifies assertions and their limitations.

## Fast navigation

- [Intuition pumps](INTUITION_PUMPS.md): originating stories, relational frames, associative leads, and translation records
- [Research contract](RESEARCH_CONTRACT.md): the real target, proof gates, and epistemic hygiene
- [Claim registry](CLAIMS.json): evidence classes, duplication risks, next steps
- [Run index](RUN_INDEX.md): all recovered report/script directories
- [Forking and GitHub setup](FORK_SETUP.md): true fork vs independent research repo
- `runs/`: point-in-time research notes and executable finite controls

## Working practice

1. Begin each session with exact missing YM obligation; read latest cumulative ledger; pin source commits. When selecting a new route, consult the intuition atlas and preserve the original question separately from its mathematical translation.
2. Prefer one bounded source-backed question and a falsifying test to unbounded CA excursions.
3. Keep proofs, written derivations, exact finite checks, toy models, conjectures, and physical estimates **separately classified**.
4. Track negative outcomes with reproducer, not just positive claims.
5. Never merge or open upstream PRs on a conditional estimate dressed as a physical result.

## Local checks

```sh
python3 scripts/check_catalog.py
python3 -m compileall -q runs
```

The script checks SHA256 integrity only; it is **not** mathematical proof verification or a full replay of all research scripts. Use the command recorded in each run for its own diagnostics.

## Origin and attribution

The notebooks reflect assistant-generated investigations in collaboration with the user during November 2026. The upstream Yang–Mills source and `rohanarun` research remain independent, credited primary sources. Importing this archive does not make it an official fork or an upstream-accepted result.
