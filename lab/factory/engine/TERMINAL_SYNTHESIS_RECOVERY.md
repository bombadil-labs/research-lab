# Recover an unsubmitted terminal synthesis

The December 6 repair covers one missing state: the original synthesis saved
its complete final artifacts during its admission, but ended before submitting
the terminal decision. Its expired owner cannot publish, `recover_handoff`
requires an already accepted handoff, and empty/partial recovery must preserve
these final files. This is the case recorded in issue #56 for JOINLAB26.

Version 1 of `recover_terminal_synthesis` admits only the frozen **stop** of an
existing-evidence synthesis with `no_continuation: true`. It cannot enqueue,
pause, renew, cancel other work, or approve new science. HEALTH and the original
resident owner (W1/W2/W3, still registered in CONTROL.workers) may use the enabled
standing operational recovery authority in CONTROL.operational_recovery.
The original owner inspects its actual frozen artifacts and submits a fresh
recovery command in the same wake; it need not wait for daily HEALTH. Other
residents and visitors cannot submit this operation. FRONT_DESK uses a normal immutable
main-branch authorization preserving the actual user decision and binding the
exact recovery data.

## Required evidence

- The task is still the original running synthesis with the exact worker/run
  and generation, matching worker slot and one accepted original claim. Its
  lease is expired and its last heartbeat is at least 180 minutes old.
- The original REPORT.md, RESULT.json and any METHODS.json are regular files
  under the original run namespace. The artifact commit is an ancestor of the
  freshly observed coordination head; its committer timestamp falls within the
  original admission. Both complete namespace inventories and every file's Git
  blob identity match. Missing, changed, additional or ambiguous files reject.
  Git timestamps are cooperative provenance, not cryptographic authorship proof.
- The trusted host verifies the original planner identity and the method-policy
  version actually admitted. RESULT explicitly records `decision.action: stop`,
  `decision.scope` equal to the question, `decision.new_science_tasks: 0`,
  `no_continuation: true`, `new_research_agenda: false`,
  `experiments_performed: false` and `new_derivations_performed: false`.
- The frozen `parent_task_ids` and `parent_result_commits` are paired by index.
  They bind exactly the task's completed direct independent review(s) and their
  completed scientific target(s), with matching result, target and review status.
- There is no accepted handoff/result for this original generation, no newer
  question decision, no descendant of the synthesis, and no other nonterminal
  task in this question. Recovery cannot cancel or overlook newer obligations.
- Normal enablement, user/approval holds, current question authorization and
  legacy publication-lock exclusion remain binding.

Submit a fresh command in HEALTH's or the original resident owner's existing lane, or an exact FRONT_DESK
authorization using the existing main-branch procedure:

```json
{
  "schema": "lab-command-v1",
  "id": "HEALTH-recover-terminal-synthesis-UNIQUE",
  "type": "recover_terminal_synthesis",
  "expected_revision": 123,
  "task_id": "EXACT_ORIGINAL_SYNTHESIS",
  "data": {
    "version": 1,
    "source_run_id": "EXACT_ORIGINAL_RUN",
    "source_generation": 1,
    "artifact": {
      "branch": "research/project-coordination",
      "commit": "EXACT_40_CHARACTER_ORIGINAL_ARTIFACT_COMMIT",
      "report_path": "lab/factory/decisions/TASK/RUN/REPORT.md",
      "result_path": "lab/factory/decisions/TASK/RUN/RESULT.json",
      "methods_path": "lab/factory/decisions/TASK/RUN/METHODS.json"
    }
  }
}
```

Omit `methods_path` only when the original namespace has no sidecar and the
original admission does not require one. Do not include an expired lease token,
new run ID or requested action; the host derives the stop from the frozen result.

## Atomic outcome and limits

The trusted gateway reads canonical state and the current namespace at one exact
coordination head, and publishes using that same expected-head CAS. A concurrent
write forces new verification. Recovery remains strict-revision; a rejected
request needs a new ID after rereading state. Unknown outcomes require resolving
the original receipt first.

An accepted transaction records the stop, completes the original synthesis,
releases its owner slot, and preserves original execution credit and artifacts.
The operational rescuer and source claim are recorded separately in
`terminal_synthesis_recovery`. It invents no accepted historical handoff ID and
does not assert scheduler death. No new work, round renewal, resource budget or
external side effect is created. Other questions and completed evidence remain.

Identical accepted-command replay restores a missing standalone receipt before
the host rereads the now-terminal owner. Existing historical events, grants and
recovery commands keep their previous contract. Any condition outside this
narrow route remains an explicit blocker for assessment.

The read-only state audit names this candidate for a sufficiently silent expired
synthesis. That diagnostic does not establish that final artifacts exist; HEALTH
must inspect the source and obtain the ordinary accepted gateway receipt.
