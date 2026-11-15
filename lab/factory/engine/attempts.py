"""Attempt-level speculative execution primitives (v4 candidate).

Pure state transitions; persistence/admission must wrap each call in the
existing expected-SHA gateway compare-and-swap. This module never changes POOL
directly and cannot authenticate scheduler facts.
"""
from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
import re

SHA = re.compile(r"^[0-9a-f]{40}$")
MAX_NONTERMINAL = 3
SPECULATION_SECONDS = 3 * 60 * 60
SUSPECT_SECONDS = 90 * 60


class AttemptRejected(ValueError):
    pass


def check(condition, reason):
    if not condition:
        raise AttemptRejected(reason)


def instant(value):
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    check(parsed.tzinfo is not None, "Timestamp must be timezone aware")
    return parsed.astimezone(timezone.utc)


def attempts(task):
    return task.setdefault("attempts_v4", [])


def eligible(task, now, *, threshold=SPECULATION_SECONDS):
    """A stalled candidate is sufficient; no unsupported death claim."""
    check(task.get("status") == "running", "Task is not running")
    check(task.get("winning_attempt_id") is None, "Task already has winner")
    live = [a for a in attempts(task) if a["state"] == "running"]
    if not live:
        return False
    latest = max(instant(a["progress_at"]) for a in live)
    return (instant(now) - latest).total_seconds() >= threshold


def begin(task, *, attempt_id, worker_id, run_id, token, now,
          speculative=False, max_attempts=4, max_concurrent=2,
          candidate_stable_authors=()):
    """Create a fenced attempt. Speculation does not cancel predecessor."""
    check(task.get("winning_attempt_id") is None, "Already completed")
    all_attempts = attempts(task)
    check(attempt_id and all(a["id"] != attempt_id for a in all_attempts),
          "Duplicate attempt id")
    check(all(a["run_id"] != run_id for a in all_attempts), "Duplicate run")
    check(worker_id and run_id and token, "Missing execution identity")
    check(sum(a["state"] == "running" for a in all_attempts) < max_concurrent,
          "Speculative concurrency cap")
    check(len(all_attempts) < max_attempts, "Attempt budget exhausted")
    check(not any(a["state"] == "running" and a["worker_id"] == worker_id
                  for a in all_attempts), "Worker already executing task")
    if task.get("kind") == "review":
        check(worker_id not in set(task.get("target_authors", [])) |
              set(candidate_stable_authors), "Self-review is forbidden")
    if speculative:
        check(eligible(task, now), "No progress timeout established")
    else:
        check(task.get("status") in {"ready", "running"},
              "Task not claimable")
        check(task.get("status") == "ready" or not any(
            a["state"] == "running" for a in all_attempts),
            "Duplicate non-speculative claim")
    record = dict(id=attempt_id, worker_id=worker_id, run_id=run_id,
                  token=token, generation=len(all_attempts) + 1,
                  state="running", started_at=now, progress_at=now,
                  heartbeat_at=now, checkpoints=[], speculative=speculative)
    all_attempts.append(record)
    task["status"] = "running"
    return deepcopy(record)


def locate(task, attempt_id, token):
    found = [a for a in attempts(task) if a["id"] == attempt_id]
    check(len(found) == 1, "Unknown attempt")
    a = found[0]
    check(a["token"] == token, "Invalid attempt fencing token")
    check(a["state"] == "running", "Attempt is no longer active")
    check(task.get("winning_attempt_id") is None, "Task already completed")
    return a


def heartbeat(task, *, attempt_id, token, now):
    a = locate(task, attempt_id, token)
    a["heartbeat_at"] = now
    return deepcopy(a)


def checkpoint(task, *, attempt_id, token, now, artifact):
    """Progress requires a host-verified immutable checkpoint commit.

    Caller must verify the exact Git commit and artifact content first.
    Each checkpoint is append-only, stage monotonic and identity-bound.
    """
    a = locate(task, attempt_id, token)
    check(isinstance(artifact, dict), "Checkpoint artifact missing")
    check(SHA.fullmatch(artifact.get("commit", "")) is not None,
          "Checkpoint must use an immutable commit")
    check(artifact.get("branch") and artifact.get("path"),
          "Checkpoint ref incomplete")
    check(artifact.get("attempt_id") == attempt_id,
          "Checkpoint belongs to a different attempt")
    stage = artifact.get("stage")
    check(type(stage) is int and stage > len(a["checkpoints"]),
          "Checkpoint stage must advance")
    check(stage == len(a["checkpoints"]) + 1,
          "Checkpoint stage must not skip")
    a["checkpoints"].append(deepcopy(artifact))
    a["progress_at"] = now
    a["heartbeat_at"] = now
    return deepcopy(a)


def complete(task, *, attempt_id, token, now, artifact):
    """First VALID completion admitted by serial CAS wins, not first upload."""
    a = locate(task, attempt_id, token)
    check(isinstance(artifact, dict) and
          SHA.fullmatch(artifact.get("commit", "")) is not None,
          "Verified result commit required")
    check(artifact.get("attempt_id") == attempt_id,
          "Result belongs to another attempt")
    # Gateway must have independently read and validated the artifact.
    check(artifact.get("gateway_verified") is True,
          "Unverified artifact cannot win")
    a["state"] = "completed"
    a["completed_at"] = now
    a["result"] = deepcopy(artifact)
    task["winning_attempt_id"] = attempt_id
    task["status"] = "completed"
    for other in attempts(task):
        if other["state"] == "running":
            other["state"] = "superseded"
            other["superseded_at"] = now
    return deepcopy(a)


def report_interruption(task, *, attempt_id, token, now, evidence_ref):
    """Record non-terminal execution. Never assign a scientific verdict."""
    a = locate(task, attempt_id, token)
    check(bool(evidence_ref), "Interruption must be auditable")
    a["state"] = "interrupted"
    a["interrupted_at"] = now
    a["interruption_evidence_ref"] = evidence_ref
    if not any(x["state"] == "running" for x in attempts(task)):
        task["status"] = "needs_recovery"
    return deepcopy(a)


def diagnose(task, *, threshold=MAX_NONTERMINAL):
    """Several nonterminal attempts request decomposition, not blind retries."""
    all_attempts = attempts(task)
    nonterminal = [a for a in all_attempts if
                   a["state"] in {"interrupted", "superseded"}]
    count = len(nonterminal)
    return {"nonterminal_attempts": count,
            "needs_decomposition": count >= threshold and
            task.get("winning_attempt_id") is None,
            "checkpoint_count": sum(len(a["checkpoints"]) for a in all_attempts)}
