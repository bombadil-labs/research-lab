# Research dashboard

**URL:** https://ym-frontier-dashboard.vercel.app — private Vercel SSO protection enabled on all deployments. Project: `ym-frontier-dashboard` in the authenticated Vercel account; GitHub source `bombadil-labs/research-lab`, root directory `dashboard/`.

The dashboard is a static HTML + JSON site with **no client-side GitHub credential**. The payload `dashboard/data.json` contains only curated claim text and evidence links; it is deployed from a private repo. Never expose GitHub tokens, private credentials, connector data, or unredacted sensitive files.

The lab works across domains. The dashboard combines coordination updates with recorded project snapshots and findings, including the original Yang–Mills program. Its project cards are not a complete inventory of active work: the gateway retains `STATE.json`'s `dashboard_projects` as historical fields. Read the [canonical queue](https://github.com/bombadil-labs/research-lab/blob/research/project-coordination/lab/factory/POOL.json) for current assignments and program coverage; hydrate its segments as described in [segmented storage](../lab/factory/engine/SEGMENTED_STORAGE.md). The Yang–Mills proof gates and scientific status describe that program, not a lab-wide research target.

## Update contract

The input sources are:

| Source | Branch | Output |
|---|---|---|
| Lab mission, historical project records and evidence | `main` | `lab/projects/PORTFOLIO.json` |
| P1 recorded research snapshot | `research/selected-response` | `lab/projects/selected-response/LATEST.json` |
| P2 recorded research snapshot | `research/branches-formalization` | `lab/projects/branches-formalization/LATEST.json` |
| Retained workshop card definitions | `research/project-coordination` | `lab/factory/STATE.json` → `dashboard_projects` |
| Workshop cards' latest completed reports | `research/factory-work` | `lab/projects/<project-id>/LATEST.json` |
| Independent assistant review | `research/new-project-review` | `lab/reviews/LATEST.json` |
| Research steering | `research/project-coordination` | `lab/projects/COORDINATION.json` |

Each displayed report must have a dated, immutable checkpoint + `RESULT.json` + executed reproducibility evidence **first**. Its `LATEST.json` pointer is published **last**, after the exact commit and path are verified. The dashboard builder reads that pointer, never assumes a scheduled task ran or passed, and does not assert a novel theorem from task completion.

The current gateway writes workshop report pointers, review assessments and coordination projections after accepting the corresponding artifacts. Those projections are display inputs; they do not authorize work. The synthesis link prefers the coordination record and falls back to the explicitly labeled historical sprint synthesis when no coordination link is available. Historical `ym-*` schema identifiers remain supported compatibility contracts.

**Automatic refresh:** `.github/workflows/refresh-lab-dashboard.yml` rebuilds the projection on relevant branch pushes and as a fallback twice per hour. It checks out `main`, fetches only the named research branches, runs `node dashboard/build-data.mjs`, then commits only `dashboard/data.json` if it changed. Vercel Git integration deploys the refreshed `main` automatically. This is the sole explicit exception allowing a bot to write to `main`; research workers must not. Review changes in source and isolate GitHub workflow edits. No expensive research Actions jobs are allowed.

**Refresh status:** The site shows the latest evidence timestamp, not an implicit claim of being perfectly realtime. GitHub Actions and Vercel can be delayed/disabled; check the workflow run and the newest artifact commit if the dashboard appears stale.

## Minimal research handoff schema

An individual project branch maintains `lab/projects/<project-id>/LATEST.json`:

```json
{
  "schema": "ym-project-handoff-v1",
  "project_id": "selected-response",
  "updated_at": "2026-11-14T17:00:00Z",
  "status": "complete",
  "headline": "Precise, evidence-grounded result",
  "summary": "What was tested and established, without claiming more.",
  "next_gate": "Next bounded falsifier",
  "evidence": "Written source proof / Lean replay / exact finite test / etc.",
  "limitations": "No full selected-law physical rate, if still true",
  "checkpoint_url": "https://github.com/bombadil-labs/research-lab/blob/<immutable-commit>/lab/projects/selected-response/runs/<timestamp>/CHECKPOINT.md",
  "commit": "<40-digit-actual-artifact-commit>",
  "findings": [{
    "title": "Novel observation",
    "summary": "Scope and reason it matters",
    "type": "written",
    "label": "Source-specific · unreviewed",
    "url": "https://github.com/bombadil-labs/research-lab/blob/<immutable-commit>/lab/projects/selected-response/runs/<timestamp>/CHECKPOINT.md",
    "date": "2026-11-14T17:00:00Z"
  }]
}
```

Keep JSON valid and source evidence links immutable. The projector validates status and limits string sizes; it does not verify theorem correctness. Reviewer branch `lab/reviews/LATEST.json` holds separate per-project scope verdicts with reviewed commit SHA. Coordinator `lab/projects/COORDINATION.json` holds the concise steering verdict and handoff link.

## Local build

```sh
git fetch --no-tags origin \
  '+refs/heads/research/selected-response:refs/remotes/origin/research/selected-response' \
  '+refs/heads/research/branches-formalization:refs/remotes/origin/research/branches-formalization' \
  '+refs/heads/research/new-project-review:refs/remotes/origin/research/new-project-review' \
  '+refs/heads/research/project-coordination:refs/remotes/origin/research/project-coordination' \
  '+refs/heads/research/factory-work:refs/remotes/origin/research/factory-work'
node dashboard/build-data.mjs
# Open dashboard/index.html via a local static HTTP server if desired
```

Run from the repository root after fetching all five refs. The builder reads `refs/remotes/origin/...` directly; missing refs can remove report or review detail from the generated snapshot. Edit mission and portfolio presentation in `lab/projects/PORTFOLIO.json`, then regenerate `dashboard/data.json` with these inputs. The refresh workflow's `lab/projects/**` trigger includes that source file.

The dashboard reads a versioned snapshot rather than querying GitHub in the browser. No claim of physical Yang–Mills mass gap exists in the retained program data.
