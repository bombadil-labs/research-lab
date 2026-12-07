# External effects and exact readback

The December 7 robust operational repair distinguishes an accepted intent,
observed external configuration, and actual delivery. They are different facts.
The gateway never sends notifications or changes scheduler settings while
reconciling its outbox.

## Deterministic retirement

Under `CONTROL.external_effect_policy: source-pinned-effects-v1`, the gateway
may retire an old delegated-selection notice only when its exact accepted
authorization and completed question obligations are preserved and a later
accepted selection exists. It may retire an old user-resume effect after a
later accepted pause. Resolution records retain the original events and
explicitly state that delivery is unknown. Current notices remain actionable;
scientific results and review obligations are not changed.

The versioned policy preserves historical replay. Newly emitted user-resume
effects pin the original worker IDs and automation IDs. Historical empty
user-resume payloads can be interpreted only as the ordinary worker registry
in the emitting event's own recorded CONTROL. This does not expand the effect
to CURATOR, HEALTH or later registrations.

## Configuration already satisfies the intent

For a current resume or suspension, FRONT_DESK may publish an immutable
`reconcile_external_effect` authorization backed by actual operational-repair
authority. Its data are exactly:

```json
{
  "version": 1,
  "effect_id": "<exact original outbox effect>",
  "observation_ref": {
    "branch": "main",
    "commit": "<immutable observation commit>",
    "path": "lab/factory/maintenance/<repair>/scheduler-observation.json"
  }
}
```

The observation uses schema `lab-scheduler-effect-observation-v1`, names the
same `effect_id`, records actual `observed_at` and `source: automations.peek`,
and contains `automations` for exactly the original target IDs. Each row keeps
the actual `id`, `is_enabled`, `schedule`, `updated_at` and SHA-256 of the exact
saved prompt. No prompt text, lease credential or guessed model setting is
needed. Preserve other actual scheduler fields when useful to the audit.

The host verifies main ancestry and the immutable bytes. The reducer checks
freshness (at most 30 minutes), complete target coverage, original registrations,
matching enabled states, current mode, and absence of a later opposite
transition. The immutable front-desk decision binds the entire request.
Mismatched, unavailable or old observations do not resolve the effect. A lost
acknowledgment replays the same accepted command; no scheduler operation is
repeated. An unrelated worker cannot use this administrative command.

Acceptance records `status: verified` with resolution `kind:
observed-satisfied`, `delivery_verification: unknown` and the exact observation
reference. It verifies the recorded configuration, **not** that an earlier
request caused it, a notification was delivered, a worker is alive, or the
external provider was authenticated independently by GitHub. The observation
has the same cooperative adapter trust boundary as existing cultivation
scheduler readbacks.
