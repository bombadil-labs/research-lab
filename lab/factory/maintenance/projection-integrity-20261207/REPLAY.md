# December 6 projection failure: reproduced and repaired

Gateway run [47621205140](https://github.com/bombadil-labs/research-lab/actions/runs/47621205140)
accepted one command and then failed in `projections` at 07:08:49 UTC. Its
[sanitized diagnostic](https://github.com/bombadil-labs/research-lab/blob/d96ca487ae9643ddedba72b60971e354f40d2b4e/lab/factory/diagnostics/gateway/47621205140-1.json)
retains `integrity_or_input_guard`, without the exception text. Later failures
of the same diagnostic class occurred in runs 47642709023, 47653803078 and
47665230380. Those later inputs have not been replayed here.

## Exact replay

The first run checked out main `0e63dca675c95da8d8fd6a6e7c672e54c2e6c622`.
After admission, canonical state was revision 1317 at
`8b022613e34a13aa489ecada4d274a043b92c738`. During its full graph rebuild,
the dashboard advanced main to `64bb91bdb9e570d5297aff1c84a64dd50c28937e`;
the entire diff is `dashboard/data.json`. All three graph source blobs
remained identical. The gateway published its graph at
`c08271ea2c384cce3f30d1f08a402e7a66a7652e`, then failed.

Before the repair, an offline execution of the actual current projector with
this historical hydrated state and all original immutable artifact objects
raised **`Trusted main changed during graph reconstruction`**. It nevertheless
generated a graph identical to the historical published graph, with SHA-256:

`699392d4485b939e5f00818664f27745d059af1904436e9b8f331a70cfcfbc6f`.

This identifies a concrete failure mechanism that reproduces the observed
input, write and failure sequence. The absent original exception traceback
is not retroactively claimed as observed evidence.

## Repair

`project_verified` now freezes every mutable graph source read at the same
immutable main commit used by its input fingerprint. A moved main head is
checked by comparing the actual three source blob identities. A dashboard
write can therefore finish without invalidating a valid projection. A changed,
missing or unreadable graph source still rejects attestation. New mutable
source dependencies must be registered in the fingerprint inventory.

The executing code remains fixed by the trusted checkout and separately
hashed in the input fingerprint. A later code version forces a rebuild, even
when input files are unchanged. The cursor records the source commit and the
main commit at which its input equality was checked. Output body digests,
blob hashes, original accepted effects, canonical CAS and receipt checks
retain their existing requirements. No admission or scientific state changes.

Sanitized diagnostics record which full-rebuild phase failed: building,
source verification, output verification or cursor publication. They retain
no raw command, lease token or exception body.

## Verification

The ordinary deterministic tests replay the recorded main-head sequence and
exercise actual-source changes, unknown source dependencies, unavailable
source pins, code invalidation and corrupt output rejection. The full offline
historical replay uses all source objects from a full clone, verifies Git blob
identities and archive hashes, compares the reconstructed graph with the
saved graph, and permits only in-memory projection writes:

```sh
python3 lab/factory/maintenance/projection-integrity-20261207/replay_projection.py
```

A shallow clone missing historical objects cannot perform this full replay;
it fails explicitly. The small deterministic regression remains in the normal
test suite. Successful replay verifies this engineering repair, not a new
scientific result or live production recovery.
