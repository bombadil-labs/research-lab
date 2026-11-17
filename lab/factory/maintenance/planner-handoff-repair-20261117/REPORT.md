# Planner handoff repair — pre-deployment evidence

User request: “Ok, please go ahead and repair and then update the state machine to account for this case in the future.” This is infrastructure maintenance, not a research unit, review, proposal approval or claimed scientific result.

## Actual incident

At observed canonical POOL revision 33, `plan:gluing-adequacy:frontdesk:approve-ig26-a-20261116` remained running under W2 generation 1 after its lease expired at 2026-11-17T01:52:46.671073Z. Its original run is `W2-plan-IG26A-20261117T0023Z-d4r8`. The REPORT/RESULT/packet are committed at `5b20a7e74417966560855a38d6fedb5b240f1f86` under that exact decision namespace. Command `W2-enqueue-IG26A-U1-20261117T0030Z-d4r8` was accepted at revision 32, creating one child `IG26-A-U1` dependent on the still-unfinished planner. No repeated scientific experiment is needed.

Existing v4 orphan recovery supports only research/discovery/review; ordinary planner completion rejects expired leases. This left completed planning evidence stranded behind its publication lock.

## Change

1. Add narrowly scoped `recover_handoff`: the trusted host verifies original-run immutable evidence and actual packets; the reducer verifies one exact accepted enqueue/decision, original generation, expired lease, active controls and preserved scope. It finalizes the original planner without replaying effects, changing children or crediting the rescuer as research author.
2. Add optional atomic `finalize: true` on enqueue/decision, so parent completion and child creation/question decision share one queue CAS. Missing/invalid evidence rolls back the whole transition.
3. Recover standalone receipts from the canonical embedded accepted receipt before re-opening a terminal owner. This fixes the commit-before-receipt crash window for admitted commands.
4. Recognize a gateway-created conditionally approved initial planner as an initial plan for lineage checks; no conditional approval or activation rule changes.
5. Update the authoritative protocol and worker wake policy, without changing schedules/models/CONTROL/ADMISSION/INBOX or science budgets.

## Executed local tests

`python3 -m compileall -q lab/factory/engine lab/factory/tests`: exit 0.

`python3 -m unittest discover -s lab/factory/tests -v`: 22 new deterministic tests passed locally. The local checkout contains these new tests and the exact fetched engine source, not the repository's entire existing test suite. Full-suite CI must pass before deployment. Tests use synthetic facts and fake API storage, including a real reducer/host path with a simulated crash after POOL CAS. They do not run science or assert scheduler death.

Covered: expired legacy completion rejection; exact original evidence recovery; health recovery; source-author preservation; other worker-slot preservation; child readiness; live lease and wrong generation rejection; wrong question/author/namespace/missing packet/changed child rejection; holds/disabled controls; ambiguity; idempotence and exact journal replay; stale owner fencing; atomic enqueue and stop decision; whole-transition rollback; conditional planner lineage; retained armed-B gate; missing standalone receipt after accepted state.

## Scope and deployment gate

This report does not claim the live repair is already accepted. Deploy tested code through a maintenance PR; then submit `recover_handoff` on W2's existing command lane with current revision and original artifact. Verify the actual accepted receipt and canonical POOL before reporting operational completion. Do not manually edit POOL or remove the child's dependency. No research, B activation, C approval, scheduler/model changes or external publication is part of this repair.
