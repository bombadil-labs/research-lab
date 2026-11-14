# GitHub workflow: actual fork vs our local research ledger

Two different jobs are involved. Do not conflate them:

**(A) Research history.** This local Git repository records our notebook artifacts and checks as independent research. It is NOT a clone/fork of any remote repository and does not share a Git ancestry with either GitHub repository.

Recommended: create a new, separately named GitHub repository such as `ym-frontier-lab` within your preferred GitHub account or organization, then push this local repo using `git remote add origin https://github.com/OWNER/ym-frontier-lab.git` and `git push -u origin main`. To reproduce the current history on another machine, use the `.bundle` file provided with this archive, or unzip the source and run `git init`.

**(B) Formal Lean proofs and proposed upstream PRs.** For source-level work, use GitHub's **Fork** action on `https://github.com/yang-mills-group/OpenAI-YM-20261028`, create a topic branch, and submit rigorously scoped changes upstream only after review. Keep the upstream Git ancestry intact. We can develop source-instantiated Lean proof files inside this fork later. Do not push this independent bootstrap Git history onto the fork's main branch.

**(C) Existing research PRs.** `rohanarun/yang-mills-mass-gap-auto-research` is a separate research effort, with relevant contributions and open branches. Fork it only when preparing a contribution there, so that Git ancestry and attribution are preserved. Our local ledger can be imported in a topic branch with selected files rather than merged as unrelated Git history.

The connected default GitHub tool in this session can read repositories and modify existing repositories/branches, but exposes neither a `fork_repository` nor `create_repository` action. No remote fork or push has been performed. The remote creation step must be done through the GitHub UI or another supported client.

## Minimal manual fork workflow

1. Visit `https://github.com/yang-mills-group/OpenAI-YM-20261028` and choose **Fork**; select an owner you can write to.
2. Preserve the source's main/default branch and upstream history; create a topic branch for a specific proof.
3. Share the resulting repository URL here. Once available to the connector, we can use the normal GitHub read/write actions to manage files and PRs.

## Standalone research repo workflow

1. Create a separate `ym-frontier-lab` GitHub repository (private initially if you prefer).
2. On your machine: `git clone <new repo>` or `git clone --mirror` only if you intend to preserve a remote history. To import this existing local repository, use the provided bundle: `git clone ym-frontier-lab.bundle ym-frontier-lab` then set `origin` and push.
3. Keep notebooks and tests in `runs/`, with a durable `CLAIMS.json`; never claim that generated local files are upstream proof artifacts.
