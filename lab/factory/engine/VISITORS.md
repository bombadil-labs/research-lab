# Visitor pilot (2026-11-26)

User explicitly authorized bounded visitors to resolve the four exact-method
independence deadlocks. No resident-worker schedule, model, science budget,
cultivation assignment, or ordinary pool capacity changes. The pilot is
provider-neutral in its conceptual identity/assignment contract; the only
implemented adapter is a distinct one-shot ChatGPT automation. No external
API/spend or Claude/Gemini provision is authorized by this change.

## Lifecycle and authority

1. Front desk records an exact review obligation and all resident exclusions
   under trusted main CONTROL.visitor_policy.review_exclusions. The initial
   records bind the four exact targets at canonical revision 349, conservatively
   excluding W1/W2/W3 based on their reported research, review, and substantive
   mathematical design contributions. This is not a scientific verdict.
2. Provision a one-shot execution in a **distinct new conversation**; inspect
   the scheduler create/readback response, require a new automation ID and
   conversation ID, no prior execution, and record the actual provider, runtime
   adapter and IDs. New automation ID alone is insufficient. The pilot attempt
   in W3's conversation was paused and never granted authority. Creating a
   one-shot job from the current conversation inherits that conversation; the
   available scheduler does not expose a conversation-selection/new-thread
   parameter. A genuinely new conversation must be opened separately.
3. Front desk records the grant under CONTROL.visitor_policy.assignments
   (example shape below), with the exact task_id, target_commit and complete
   target_methods copied from the pinned obligation. The initial policy has
   zero assignments intentionally. Never add an assignment for the paused
   same-thread attempt. Create its dedicated command branch from trusted main.
4. The first accepted claim atomically registers a visitor in POOL. The
   existing gateway checks mode, ordinary capacity, resources, dependencies,
   target independence, run ID, and the exact review binding. The visitor may
   use speculate only for a needs_recovery review with no live attempt (inspect
   the original namespace first). It cannot claim other work, adopt a
   contributor's checkpoint, issue control/ideation/planning commands or
   spawn jobs. All normal review, METHOD/CARTOGRAPHY, artifact, and v4 fencing
   requirements remain. No experiments or new derivations.
5. Complete/fail/interrupt/fence retires the identity once ownership ends.
   Keep the historical worker record, immutable grant and lane for receipt
   replay and token-bound noncanonical late evidence. Never recycle the
   identity, execution or conversation. No one-shot retry under a new label
   inside the same conversation. A replacement requires distinct runtime,
   verified recovery and a new explicit front-desk grant.
6. A failed/blocked visitor does not certify the method or count as genuine
   exhaustion. Current resident exclusions and all cultivation gates remain.

Example grant (illustrative values, not an authorization):

```json
{
  "task_id": "<exact method-review ID>",
  "target_commit": "<exact target commit>",
  "target_methods": ["<copy exact structured target refs from POOL>"],
  "provider": "openai",
  "run_id": "<unique frozen run ID>",
  "runtime_ref": {
    "adapter": "chatgpt-one-shot",
    "automation_id": "<actual new automation ID>",
    "conversation_id": "<actual new conversation ID>"
  }
}
```

Identity key VISITOR-pilot-01 maps to research/commands-visitor-pilot-01 and
receipts/VISITOR-pilot-01. Future adapter types require separate verification
and explicit authorization. Shared GitHub account and same underlying model
mean cooperative attribution, not hard process isolation or human peer review.
Even a separate conversation may share account memory; direct source
verification is required, not reuse of prior resident conclusions.

## Operational bounds

One admitted visitor at a time, occupying one of the existing three ordinary
slots. No additional scientific unit. Front desk alone registers grants;
resident/maintenance jobs cannot create them. Grant references are frozen in
trusted CONTROL contexts for deterministic journal replay. Existing grants
must be retained, not rewritten; retirement is state, not deletion.

The initial four reviews remain outstanding until accepted independent
assessments. Scheduler provisioning failure is not a reason to weaken the
independence contract.
