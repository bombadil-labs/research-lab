# Trusted projection publication repair

The cartography implementation was merged in PR #11 at
`31de6b0505cd033f5f946bb4a70aa91d5f0b54d2`. Its exact-head CI passed. The
ordinary trusted gateway then encountered HTTP 500 from GitHub's Contents API:

- Run `45649501249`, job `139329802145`: updating the existing
  `lab/factory/knowledge/METHODS.json` failed.
- Recovery run `45650432142`, job `139333135054`: updating the existing
  `lab/factory/receipts/INDEX.json` failed. Before that failure the gateway had
  accepted `W2-inspect-cartography-deployment-20261125T1558Z-c7n4` at revision
  196 and created its standalone receipt successfully. The command was
  submitted on W2's normal command lane at
  `00fa7f5e3a5c8ce5dca3a4056366d04649b69d8c`.

Readback at coordination commit `5114bc50acd78cdaf459fccbb9e8cb1f90432123`
confirmed that the method projection was still the earlier 27-definition
catalog. These failures do not establish a general GitHub outage. They show
that the existing-file Contents update path failed twice, while new-file
creation and the gateway's Git data publication path worked in this session.

## Bounded change

The trusted host now uses Git data commits for existing-file updates. It reads
the current branch head, checks the caller's expected file blob against that
exact commit, builds a one-file tree over its existing tree, and publishes a
child commit with a non-forced ref update. An unrelated concurrent commit
therefore cannot be silently overwritten. Exact immutable readback must match
the intended bytes and Git blob hash. An identical current file needs no new
commit.

A 5xx response to ref publication is treated as ambiguous. The host checks
whether the branch now points at the exact proposed commit and verifies its
file before reporting success. Otherwise it fails operationally without a
blind retry or force update. New-file creation remains create-only. The
existing segmented POOL writer is unchanged.

This is a deployment repair within the current augmentation authorization.
Workers still cannot write canonical projections, receipts, POOL or archives.
The normal gateway performs every such write. There are no schedule, workflow,
model, budget, policy-scope or scientific-claim changes.

## Verification

Eight focused regression tests cover catalog and index updates when the
Contents update path fails; stale blobs; concurrent artifact preservation;
lost responses after publication; failed publication; failed readback;
idempotent identical writes; and create-only receipt behavior. All 244 gateway
regression tests pass locally; the 114 method-memory and 21 cartography eval
checks also pass. Live projection must still be checked after deployment;
this document alone does not claim it succeeded.

Primary API references:
- https://docs.github.com/en/rest/git/trees#create-a-tree
- https://docs.github.com/en/rest/git/refs#update-a-reference
