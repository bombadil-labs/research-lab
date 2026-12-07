# External effects and independent monitoring — December 7, 2026

An accepted command, a requested external action, an observed configuration and
confirmed delivery are different facts. Keep their original evidence and do
not turn a later healthy snapshot into proof that an earlier tool call worked.

## Preserve effects through partial failure

Every enabled gateway invocation audits a newly resolved canonical commit
before graph work and again after projection, outbox reconciliation and display
publication. Failure in those stages leaves the original effect available for
the next invocation and produces a degraded diagnostic. It does not reject an
accepted worker command, grant a replacement admission or repeat the command.
A partially successful inbox scan also proceeds to the independent audit.

If the final canonical read fails, the diagnostic says current state is
unverified. A preceding successful observation is retained only as historical.
The audit includes exact canonical head, revision and observation times. The
separate discovery feed may continue only when a fresh canonical read succeeds.

`effect_audit.inspect` lists unresolved outbox effects and a pending cultivation
scheduler generation without exposing their payloads or credentials. Age is a
reason to inspect the original evidence; it is not permission to retry an
ambiguous update or evidence of process death. An unacknowledged prepared
cultivation effect is inspected before opening another maintenance pass.

For a prepared scheduling effect, first read the exact installed automation.
If the requested configuration is already present, follow the existing exact
acknowledgement route. If only the prior configuration is observed, keep the
same prepared intent and follow its authorized update/readback protocol. An
unexpected prompt, schedule, enabled flag, timezone or timing mode requires the
existing front-desk reconciliation. Never issue a second update merely because
the first call's acknowledgement is missing.

## Retire obsolete bookkeeping without fabricating delivery

`CONTROL.external_effect_policy = source-pinned-effects-v1` adds two bounded
rules to the trusted projector's existing reconciliation command:

- A delegated selection notice can become `superseded` only when its exact
  accepted authorization identifies closed questions, every descendant is
  terminal, and a later accepted delegated selection is recorded. A paused or
  active question and the newest selection notice stay unresolved.
- An older user-resume intent can become `superseded` after a later accepted
  global pause. This also handles historical resume effects whose payload did
  not list workers; an omitted scope is never interpreted as an empty scope.

Both rules preserve `delivery_verification: unknown`, the original payload and
history. They cannot prove notification delivery or that a scheduler resumed.
The versioned control opt-in keeps earlier journal replay unchanged. Current
effects require their own applicable immutable evidence; successful graph
projection is not external delivery evidence.

## Join canonical and scheduler observations

HEALTH and the recurring audit should use `report_snapshot.assess_schedulers`
when they have a fresh `capture` snapshot, an exact trusted actor-to-automation
registry and timestamped actual scheduler readbacks. The helper accepts:

```python
assess_schedulers(snapshot, configured_automations, {
    "W1": {"observed_at": observation_time, "automation": actual_peek_record},
}, observed_at=audit_time)
```

It requires evidence no older than ten minutes and exact automation IDs. An
unavailable, wrong or stale readback remains unverified. It reports disabled
registered schedules in running mode and correctly associated recorded
failures, while retaining deliberate global pauses. A previous result is
identified separately by run ID and start time; retry reuse of an ID cannot
make old output current. No prompts, output bodies or owner credentials appear
in the combined report.

A matching recorded result does not bind that scheduler attempt to an
outstanding admission or establish process liveness. Recovery still needs its
exact original command, checkpoints, provenance and existing accepted gateway
route. Neither this helper nor the periodic gateway audit performs recovery.
