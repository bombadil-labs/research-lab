# Robust operations repair — December 7, 2026

## Authorization and starting evidence

Myk requested: “ok can you design and implement a robust plan to address the
issues you're seeing?” This follows the weekly state-machine audit reporting
canonical revision 1487, trusted main
`ac4a75913540daf19e447afaa605303c0983e7aa`, and five specific defects.

The implementation began with a fresh clone and exact canonical observation
at `0710d31fe30373c1c07d846713592b9da55e32be`, revision 1497. The audited W2
ideation had already recovered; RATECELL26-A1 was admitted to W1. The outbox
contained 43 delegated-selection notices and two user-resume intents. These
are historical starting observations, not a current queue report.

## Invariant and implementation

Every nonterminal obligation must expose either a bounded next action or an
explicit evidence dependency. A structurally valid queue is insufficient to
establish operational progress.

| Audit gap | Repair | Verification boundary |
| --- | --- | --- |
| Admission cannot identify its original runtime | Persist exact command/admission provenance; optional fresh invocation marker can correlate with an exact later scheduler result | Never infer a physical ID from latest rows; missing evidence remains unavailable |
| Partial ideation has no recovery route | Preserve immutable namespace inventory and contributors; fence under existing expiry/silence and exact-head guards; resume same task and epoch | No evidence deletion, forged completion, duplicate epoch or new scope |
| Historical external intents stay pending forever | Versioned deterministic retirement and exact scheduler-configuration readback | Preserve unknown delivery; no automatic scheduler/notification replay |
| State audit can miss operational stalls or vanish after projection errors | Independent fresh canonical audits, scheduler comparison and explicit effect/recovery dependencies | Current read failures remain unverified; old observations remain historical |
| Projection fails after unrelated main commits | Freeze actual projection inputs and compare their blob identities | Reject relevant source changes and corrupt output; ignore unrelated dashboard movement |

## Rollout sequence

1. Implement in isolated engineering branches; preserve concurrent research.
2. Reproduce the historical projection input and test the actual race.
3. Exercise recovery, incomplete evidence, replay, stale effects, lost receipts,
   pauses, contributor restrictions and canonical compare-and-swap.
4. Integrate independently reviewed patches and run the existing regression
   suite, connector tests and the historical replay against the integrated tree.
5. Capture actual scheduler readbacks and prepare a separate immutable
   front-desk authorization for the existing resume effect, binding only its
   exact original targets. Include both records in the engineering rollout;
   the observation commit must be an ancestor of the trusted authorization.
6. Publish and merge the reviewed engineering PR under this user authorization.
7. Observe a fresh trusted hosted gateway run and verify the exact accepted
   resume-effect receipt, canonical outbox retirement and state-audit output.
   A green job alone is insufficient; no scheduler mutation is required when
   the exact observed configuration already satisfies the intent.
8. Refresh canonical state immediately before the user-facing outcome report.

Existing reporting prompts already instruct each invocation to read current
WORKER_REPORTING.md and operational policy; the new provenance instructions
are loaded through that path. This repair does not depend on a worker shell,
change models/cadences, or require an extra recurring job. The separately
approved dedicated-reviewer design is outside these five audit repairs.

## Operational limits

Partial or ambiguous evidence may require explicit assessment instead of an
automatic transition. Physical scheduler identity remains unavailable until
actual binding evidence exists. Current notification delivery cannot be
certified by a GitHub record. Monitoring must expose these limits, rather than
declaring every residual obligation repaired.
