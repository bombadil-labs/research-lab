# Working with this repository

For contribution paths, start with [CONTRIBUTING.md](CONTRIBUTING.md). The current
research repository is [`bombadil-labs/research-lab`](https://github.com/bombadil-labs/research-lab).
Clone it with your existing GitHub access:

```sh
git clone https://github.com/bombadil-labs/research-lab.git
```

Use its current Git ancestry and a topic branch for authorized engineering or
documentation changes. Research artifacts and worker commands follow the
[gateway protocol](lab/factory/engine/PROTOCOL.md) and their assigned branches.
Cloning the repository does not create a worker grant or admit a research task.

## Historical fork instructions

This lab began as an independent research ledger for Yang–Mills work. It is not
a fork of either upstream Yang–Mills repository, and those projects have their
own ancestry and contribution rules. The original local bootstrap bundle also
has a different root from the GitHub repository. Do not force-push or merge
unrelated history to make those archives look like a common upstream.

The [original setup record](https://github.com/bombadil-labs/research-lab/blob/dbb558384390929bd128b6df738674e7b450dfe1/FORK_SETUP.md)
preserves the old bootstrap commit references and source-specific fork workflow.
Its statements about connector capabilities and outstanding forks describe that
time, not current access or permission.

An actual contribution to another project needs a specific authorized target
and that project’s current workflow. General work here does not authorize an
upstream fork, PR, comment or push. See [history and compatibility](docs/HISTORY.md)
for the legacy names and records deliberately retained in this repository.
