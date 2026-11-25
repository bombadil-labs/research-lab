# Repository locator and evidence identity

Myk authorized renaming the private repository to `bombadil-labs/research-lab`
on November 25, 2026, including dependent automation prompts and rules.
The existing GitHub repository has numeric ID `1457475334` and node ID
`R_kgDOVt9PBg`. This is a rename of that repository, not a new repository or a
copy of its history.

## Runtime

`repository_identity.py` declares the canonical name and the previous
`bombadil-labs/ym-frontier-lab` alias. The Actions host accepts either name only
when `GITHUB_REPOSITORY_ID` matches the existing repository ID. It sends API
requests to the actual name supplied by the verified Actions environment.
This lets the compatibility commit run before and after the rename without
depending on a write redirect. New display links use the canonical name.

Deploy this compatibility change before using GitHub Settings to rename the
repository. Verify the same numeric ID and default branch afterwards, then
verify a normal gateway run and its accepted receipt. A changed browser label
alone does not prove that automation or publication works.

## Immutable evidence

Do not rewrite old authorizations, receipts, research artifacts, seed records,
archive objects, method definitions or coverage manifests. Their original
content hashes and commit pins remain authoritative.

Both repository names are valid locators for evidence in this one private
repository. Reference comparison recognizes the alias while keeping commit,
path, method ID and method-content digest exact. Existing method revision IDs
and host-generated provenance retain the historical namespace; this namespace
is an identity convention, not the API endpoint. Original reference objects
are never mutated by comparison. Independent review and contributor inheritance
apply identically under either spelling.

Do not create another repository at the old name: that would break GitHub's
redirect and make historical links ambiguous. Unrelated repositories are not
added to the evidence allowlist.

## Automation and display

The four registered Research Pool automation prompts name the new repository
explicitly. During cutover they may use the old name only after verifying the
same numeric ID. Disabled historical jobs that mention the repository receive
the same locator update and remain disabled. Cadence, enabled state, model,
budget, worker identity and scientific scope are preserved.

The dashboard accepts both historical and current lab links and emits the
current locator while preserving the rest of each URL, including immutable
commit pins. Its existing Vercel project and protected hostname are independent
of the GitHub repository name; this change does not rename or expose that site.

The legacy task registries, YM research titles, scientific contracts and schema
names retain their original meanings. They are not active repository routing
rules. The canonical task state remains the coordination branch's segmented
POOL, managed only by the gateway.

Primary reference: https://docs.github.com/en/repositories/creating-and-managing-repositories/renaming-a-repository
