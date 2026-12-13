# GitHub workflow: actual fork vs our local research ledger

Two different jobs are involved. Do not conflate them:

**(A) Research history.** [`bombadil-labs/ym-frontier-lab`](https://github.com/bombadil-labs/ym-frontier-lab) records our notebook artifacts and checks as independent research. It is NOT a clone/fork of the Yang–Mills construction or of the separate research repository, and does not share their Git ancestry.

The private remote research repository is now created and populated. Clone it with `git clone https://github.com/bombadil-labs/ym-frontier-lab.git` (with GitHub access). The separately distributed original local `.bundle` retains the original bootstrap root commit `a633360`; the GitHub import commit `6f86213` preserves the same 64 tracked files as a follow-on commit to GitHub's pre-existing initial README. Do not force-push the unrelated original root history onto this remote.

**(B) Formal Lean proofs and proposed upstream PRs.** For source-level work, use GitHub's **Fork** action on `https://github.com/yang-mills-group/OpenAI-YM-20261028`, create a topic branch, and submit rigorously scoped changes upstream only after review. Keep the upstream Git ancestry intact. We can develop source-instantiated Lean proof files inside this fork later. Do not push this independent bootstrap Git history onto the fork's main branch.

**(C) Existing research PRs.** `rohanarun/yang-mills-mass-gap-auto-research` is a separate research effort, with relevant contributions and open branches. Fork it only when preparing a contribution there, so that Git ancestry and attribution are preserved. Our local ledger can be imported in a topic branch with selected files rather than merged as unrelated Git history.

The connected default GitHub tool can read and modify accessible repositories/branches but exposes neither a `fork_repository` nor `create_repository` action. It has imported the research snapshot to the private `bombadil-labs/ym-frontier-lab` remote. **No fork of the upstream Yang–Mills construction has been created.**

## Minimal manual fork workflow

1. Visit `https://github.com/yang-mills-group/OpenAI-YM-20261028` and choose **Fork**; select an owner you can write to.
2. Preserve the source's main/default branch and upstream history; create a topic branch for a specific proof.
3. Share the resulting repository URL here. Once available to the connector, we can use the normal GitHub read/write actions to manage files and PRs.

## Standalone research repo workflow

1. Research remote: `https://github.com/bombadil-labs/ym-frontier-lab` (private).
2. Clone that remote for current Git ancestry; the historical `.bundle` is a separate bootstrap archive with a different root commit, not a fast-forward replacement.
3. Keep notebooks and tests in `runs/`, with a durable `CLAIMS.json`; never claim that generated local files are upstream proof artifacts.
