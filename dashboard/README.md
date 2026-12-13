# Live research dashboard

**URL:** https://ym-frontier-dashboard.vercel.app — private Vercel SSO protection enabled on all deployments. Project: `ym-frontier-dashboard` in the authenticated Vercel account; GitHub source `bombadil-labs/ym-frontier-lab`, root directory `dashboard/`.

The dashboard is a static HTML + JSON site with **no client-side GitHub credential**. The payload `dashboard/data.json` contains only curated claim text and evidence links; it is deployed from a private repo. Never expose GitHub tokens, private credentials, connector data, or unredacted sensitive files.

## Update contract

The input sources are:

| Source | Branch | Output |
|---|---|---|
| Canonical projects, historical evidence, mission | `main` | `lab/projects/PORTFOLIO.json` |
| P1 latest completed research | `research/selected-response` | `lab/projects/selected-response/LATEST.json` |
| P2 latest completed research | `research/branches-formalization` | `lab/projects/branches-formalization/LATEST.json` |
| Independent assistant review | `research/new-project-review` | `lab/reviews/LATEST.json` |
| Research steering | `research/project-coordination` | `lab/projects/COORDINATION.json` |

Each worker writes a dated, immutable checkpoint + `RESULT.json` + executed reproducibility evidence **first**. Only after the exact commit and path are verified does it update its respective `LATEST.json` pointer **last**. The dashboard builder reads the latest pointer, never assumes a scheduled task ran or passed, and does not assert a novel theorem from task completion.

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
  "checkpoint_url": "https://github.com/bombadil-labs/ym-frontier-lab/blob/<immutable-commit>/lab/projects/selected-response/runs/<timestamp>/CHECKPOINT.md",
  "commit": "<40-digit-actual-artifact-commit>",
  "findings": [{
    "title": "Novel observation",
    "summary": "Scope and reason it matters",
    "type": "written",
    "label": "Source-specific · unreviewed",
    "url": "https://github.com/bombadil-labs/ym-frontier-lab/blob/<immutable-commit>/lab/projects/selected-response/runs/<timestamp>/CHECKPOINT.md",
    "date": "2026-11-14T17:00:00Z"
  }]
}
```

Keep JSON valid and source evidence links immutable. The projector validates status and limits string sizes; it does not verify theorem correctness. Reviewer branch `lab/reviews/LATEST.json` holds separate per-project scope verdicts with reviewed commit SHA. Coordinator `lab/projects/COORDINATION.json` holds the concise steering verdict and handoff link.

## Local build

```sh
git fetch origin research/selected-response research/branches-formalization research/new-project-review research/project-coordination
node dashboard/build-data.mjs
# Open dashboard/index.html via a local static HTTP server if desired
```

The dashboard is intentionally **not** a live GitHub API browser; its updated static snapshot is both faster and safer for a private lab. No claim of physical Yang–Mills mass gap exists in the current data.
