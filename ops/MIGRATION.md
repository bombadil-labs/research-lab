# December 14, 2026 workforce cutover checkpoint

Pre-migration trusted main: 7cfab649c5c2403cb04352bcfab1ec43c13e07ff. [Canonical coordination checkpoint](https://github.com/bombadil-labs/research-lab/blob/c454672aebbd8edcdf588affa2117760ae8aa107/lab/factory/POOL.json), revision 2060, observed 08:42 UTC, no held admissions. Keep EXUNIT26-A1, method-review:1eb34b482eb8df6fa3272513, and maint:CURATOR-open-f6fba904-b6a8-8327-b386-34f8ce4eb596-r2056 unchanged. All seven original active jobs were disabled. Last CURATOR execution recorded terminal at 08:42:28 UTC. The two newly-created registration canaries were disabled: both bound the same conversation. Prior recorded job history remains. No new paid resources.

## Explicit reuse, not new identity claims

- R1 (W1): reuse W1, scheduler ID `Automation_594defb8a7dc81919677dc3ca4429a1b`; prior recurrence: `BEGIN:VEVENT / DTSTART;TZID=America/New_York:20261114T220500 / RRULE:FREQ=HOURLY / END:VEVENT`; target minute 0.
- R2 (W2): reuse W2, scheduler ID `Automation_4ff2a1d5a758819192619cf9e9ec9585`; prior recurrence: `BEGIN:VEVENT / DTSTART;TZID=America/New_York:20261114T222500 / RRULE:FREQ=HOURLY / END:VEVENT`; target minute 18.
- R3 (W3): reuse W3, scheduler ID `Automation_5013205b8ee48191a48e3f4b9f44220c`; prior recurrence: `BEGIN:VEVENT / DTSTART;TZID=America/New_York:20261114T224500 / RRULE:FREQ=HOURLY / END:VEVENT`; target minute 36.
- E1 (E1): reuse YM Lab A — Joint Response, scheduler ID `6af81494e56481918c5e1dc404329cb1`; prior recurrence: `BEGIN:VEVENT / DTSTART;TZID=America/New_York:20261114T031500 / RRULE:FREQ=HOURLY;INTERVAL=6;COUNT=12 / END:VEVENT`; target minute 6.
- E2 (E2): reuse YM Lab B — Signed Gas, scheduler ID `6af81495b0cc8191be4347fb19bc6663`; prior recurrence: `BEGIN:VEVENT / DTSTART;TZID=America/New_York:20261114T031800 / RRULE:FREQ=HOURLY;INTERVAL=6;COUNT=12 / END:VEVENT`; target minute 24.
- E3 (E3): reuse YM Lab C — Physical Transfer, scheduler ID `6af8149676e88191b5ddd0807537e7d3`; prior recurrence: `BEGIN:VEVENT / DTSTART;TZID=America/New_York:20261114T032100 / RRULE:FREQ=HOURLY;INTERVAL=6;COUNT=12 / END:VEVENT`; target minute 42.
- V1 (V1): reuse YM Lab D — Referee, scheduler ID `6af814b171a88191a4ec6f892ae43e41`; prior recurrence: `BEGIN:VEVENT / DTSTART;TZID=America/New_York:20261114T043000 / RRULE:FREQ=HOURLY;INTERVAL=6;COUNT=12 / END:VEVENT`; target minute 12.
- V2 (V2): reuse YM D · Adversarial Review, scheduler ID `6af815c183508191b0f8206297b4c41c`; prior recurrence: `BEGIN:VEVENT / DTSTART;TZID=America/New_York:20261114T040000 / RRULE:FREQ=HOURLY;INTERVAL=2;COUNT=4 / END:VEVENT`; target minute 30.
- V3 (V3): reuse VISITOR-pilot-01, scheduler ID `Automation_1bb71294072081918f3d7aad85b9b60d`; prior recurrence: `BEGIN:VEVENT / DTSTART:20261126T174949Z / END:VEVENT`; target minute 48.
- L1 (CURATOR): reuse CURATOR, scheduler ID `Automation_9f9266668fa8819182d7bc2512642bf6`; prior recurrence: `BEGIN:VEVENT / DTSTART;TZID=America/New_York:20261125T152500 / RRULE:FREQ=HOURLY;INTERVAL=1 / END:VEVENT`; target minute 54.

Other old HEALTH, discovery, state-machine audit and legacy YM/visitor schedules remain paused/finished. The standalone prediction watch is separate. Do not expose prior conversation contents or raw conversation IDs publicly.

## Rollback

Disable the replacement schedules first, observe terminal or unresolved invocations, resolve exact pending commands and retain all new evidence. Revert the workforce policy and code through a reviewed forward PR based on the pinned original main; do not force-push, restore an old POOL or discard reviewer history. Drain or explicitly reconcile any new standing reviewer admission before disabling its registry. Restore original role prompts from the prior trusted operational documentation and prior scheduler history, original recurrence and registered scheduler IDs, and use normal canonical pause/recovery gates. Exact old chat prompt text is private; this is an operational rollback recipe, not a byte-identical prompt backup. If only one lab is affected, stop only that lab. Preserve independent review and never relabel prior contributors.
