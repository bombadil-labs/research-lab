"""Pure admission-v4 attempt transitions.

No network or model authority here. Each mutation is persisted ONLY by
machine.apply + runner's expected-SHA POOL compare-and-swap. Host facts are
required for checkpoint/result verification, not values in worker commands.
"""
from __future__ import annotations
from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
import re

SHA = re.compile(r"^[0-9a-f]{40}$")
SPECULATION_SECONDS = 3 * 60 * 60
SUSPECT_SECONDS = 90 * 60
MAX_NONTERMINAL = 3
MAX_ATTEMPTS = 4
MAX_CONCURRENT = 2
ELIGIBLE_KINDS = frozenset({"research", "discovery", "review"})


class AttemptRejected(ValueError):
    pass


def check(ok, reason):
    if not ok:
        raise AttemptRejected(reason)


def instant(value):
    check(isinstance(value, str), "Timestamp required")
    value = datetime.fromisoformat(value.replace("Z", "+00:00"))
    check(value.tzinfo is not None, "Timestamp must have timezone")
    return value.astimezone(timezone.utc)


def attempts(task):
    return task.setdefault("attempts_v4", [])


def legacy_id(owner):
    key = (owner.get("worker_id", "") + ":" + owner.get("run_id", "")).encode()
    return "legacy-" + sha256(key).hexdigest()[:20]


def migrate_v3_task(task):
    """Import a running v3 owner without invalidating its token or generation."""
    if task.get("kind") not in ELIGIBLE_KINDS or task.get("status") != "running":
        return False
    if "attempts_v4" in task:
        return False
    owner = task.get("owner") or {}
    check(owner.get("worker_id") and owner.get("run_id") and
          owner.get("token") and owner.get("generation"),
          "Cannot migrate running task without valid owner")
    record = dict(id=legacy_id(owner), worker_id=owner["worker_id"],
                  run_id=owner["run_id"], token=owner["token"],
                  generation=owner["generation"], state="running",
                  started_at=owner["claimed_at"],
                  progress_at=owner["claimed_at"],
                  heartbeat_at=owner.get("heartbeat_at", owner["claimed_at"]),
                  checkpoints=[], adopted_checkpoints=[],
                  speculative=False, migrated_from_v3=True)
    task["attempts_v4"] = [record]
    task["winning_attempt_id"] = None
    return True


def active(task):
    return [a for a in attempts(task) if a["state"] == "running"]


def nonterminal(task):
    return [a for a in attempts(task) if a["state"] in {"fenced", "interrupted"}]


def eligible(task, now, threshold=SPECULATION_SECONDS):
    """Timeout is based on newest durable progress, not heartbeat traffic."""
    check(task.get("winning_attempt_id") is None, "Task already completed")
    check(task.get("status") in {"running", "needs_recovery"}, "Task not recoverable")
    live = active(task)
    if not live:
        return task.get("status") == "needs_recovery"
    latest = max(instant(a["progress_at"]) for a in live)
    return (instant(now) - latest).total_seconds() >= threshold


def require_stale(a, now, threshold=SPECULATION_SECONDS):
    check((instant(now) - instant(a["progress_at"])).total_seconds() >= threshold,
          "Attempt still within progress grace period")


def mark_decomposition(task):
    if len(nonterminal(task)) >= MAX_NONTERMINAL and not active(task) and not task.get("winning_attempt_id"):
        task["status"] = "blocked"
        task["failure_kind"] = "decomposition-needed"
        task["decomposition_requested"] = True
        return True
    return False


def fence(task, *, attempt_id, now, reason="no-verified-progress"):
    """Revoke admission privileges, NOT assert process death or scientific failure."""
    chosen = next((x for x in active(task) if x["id"] == attempt_id), None)
    check(chosen is not None, "Only a running attempt may be fenced")
    require_stale(chosen, now)
    chosen["state"] = "fenced"
    chosen["fenced_at"] = now
    chosen["fence_reason"] = reason
    if not active(task):
        task["status"] = "needs_recovery"
    mark_decomposition(task)
    return deepcopy(chosen)


def begin(task, *, attempt_id, worker_id, run_id, token, now,
          speculative=False, max_attempts=MAX_ATTEMPTS,
          max_concurrent=MAX_CONCURRENT, target_authors=()):
    """Start a new attempt, fencing oldest stale attempt when at cap.

    The host/reducer must separately check global worker/capacity/resource
    budgets using the prospective updated state.
    """
    check(task.get("kind") in ELIGIBLE_KINDS, "Speculation not allowed for mutable task")
    check(task.get("winning_attempt_id") is None and
          task.get("status") in {"ready", "running", "needs_recovery"},
          "Task not executable")
    all_attempts = attempts(task)
    check(attempt_id and all(a["id"] != attempt_id for a in all_attempts),
          "Duplicate attempt id")
    check(all(a["run_id"] != run_id for a in all_attempts), "Duplicate run ID")
    check(worker_id and run_id and token, "Missing execution identity")
    check(worker_id not in set(target_authors), "Independent-review worker conflict")
    check(len(all_attempts) < max_attempts, "Attempt budget exhausted")
    check(len(nonterminal(task)) < MAX_NONTERMINAL,
          "Repeated nonterminal attempts require decomposition")
    live = active(task)
    check(not any(a["worker_id"] == worker_id for a in live),
          "Same worker cannot hold two attempts")
    if speculative:
        check(eligible(task, now), "Three-hour progress window not elapsed")
    else:
        check(task["status"] == "ready" and not live, "Only ready tasks receive initial claim")
    replaced = []
    if len(live) >= max_concurrent:
        check(speculative, "Non-speculative claim exceeds attempt capacity")
        oldest = min(live, key=lambda a: instant(a["progress_at"]))
        replaced = [fence(task, attempt_id=oldest["id"], now=now,
                          reason="bounded-speculative-replacement")["id"]]
    check(len(active(task)) < max_concurrent, "Attempt capacity exhausted")
    record = dict(id=attempt_id, worker_id=worker_id, run_id=run_id,
                  token=token, generation=max((a["generation"] for a in all_attempts), default=0) + 1,
                  state="running", started_at=now, progress_at=now,
                  heartbeat_at=now, checkpoints=[], adopted_checkpoints=[],
                  speculative=speculative, replaced_attempt_ids=replaced)
    all_attempts.append(record)
    task["status"] = "running"
    return deepcopy(record)


def locate(task, attempt_id, token, *, require_running=True):
    found = [a for a in attempts(task) if a["id"] == attempt_id]
    check(len(found) == 1, "Unknown attempt")
    a = found[0]
    check(a["token"] == token, "Lost attempt fencing token")
    if require_running:
        check(a["state"] == "running" and task.get("winning_attempt_id") is None,
              "Attempt has lost admission rights")
    return a


def owner_id(task, worker, token, generation, claimed_id=None):
    """Accept v3-style commands after migration if token/generation still live."""
    if claimed_id:
        return claimed_id
    hits = [a["id"] for a in attempts(task)
            if a["worker_id"] == worker and a["token"] == token
            and a["generation"] == generation and a["state"] == "running"]
    check(len(hits) == 1, "Missing or ambiguous attempt ID")
    return hits[0]


def heartbeat(task, *, attempt_id, token, now):
    a = locate(task, attempt_id, token)
    a["heartbeat_at"] = now
    return deepcopy(a)


def verified_checkpoint(artifact, task_id, attempt_id):
    check(isinstance(artifact, dict) and artifact.get("host_verified") is True,
          "Trusted host checkpoint verification required")
    check(SHA.fullmatch(artifact.get("commit", "")) is not None,
          "Exact checkpoint commit required")
    check(artifact.get("branch") and artifact.get("path") and
          artifact.get("task_id") == task_id and artifact.get("attempt_id") == attempt_id,
          "Checkpoint identity/path mismatch")
    check(type(artifact.get("stage")) is int and artifact["stage"] > 0,
          "Checkpoint stage invalid")
    check(artifact.get("progress_summary") and artifact.get("remaining_work"),
          "Checkpoint lacks meaningful progress manifest")


def checkpoint(task, *, attempt_id, token, now, artifact):
    """Advance progress only on fresh, host-read, uniquely staged evidence."""
    a = locate(task, attempt_id, token)
    verified_checkpoint(artifact, task["id"], attempt_id)
    check(artifact["stage"] == len(a["checkpoints"]) + 1,
          "Checkpoint stage must advance without a gap")
    a["checkpoints"].append(deepcopy(artifact))
    a["progress_at"] = now
    a["heartbeat_at"] = now
    return deepcopy(a)


def adopt_checkpoint(task, *, attempt_id, token, source_attempt_id, artifact):
    """Import a valid checkpoint including one orphaned before admission.

    Adoption does not reset progress_at: mere citation is not new computation.
    """
    recipient = locate(task, attempt_id, token)
    check(source_attempt_id != attempt_id, "Own checkpoint uses checkpoint command")
    source = next((a for a in attempts(task) if a["id"] == source_attempt_id), None)
    check(source is not None, "Unknown source attempt")
    verified_checkpoint(artifact, task["id"], source_attempt_id)
    key = (artifact["commit"], artifact["path"])
    check(not any((c["commit"], c["path"]) == key for c in recipient["adopted_checkpoints"]),
          "Checkpoint already adopted")
    record = deepcopy(artifact)
    record["contributors"] = sorted(set(artifact.get("contributors", [])) | {source["worker_id"]})
    recipient["adopted_checkpoints"].append(record)
    # Record evidence even if the original attempt ended before issuing a command.
    if not any((c["commit"], c["path"]) == key for c in
               source["checkpoints"] + source.get("orphan_checkpoints", [])):
        source.setdefault("orphan_checkpoints", []).append(deepcopy(artifact))
    return deepcopy(recipient)


def complete(task, *, attempt_id, token, now, artifact):
    """First verified CAS admission wins. Late reports use late_evidence."""
    a = locate(task, attempt_id, token)
    check(isinstance(artifact, dict) and artifact.get("host_verified") is True
          and SHA.fullmatch(artifact.get("commit", "")) is not None,
          "Trusted host result verification required")
    check(artifact.get("attempt_id") == attempt_id and artifact.get("task_id") == task["id"],
          "Result/attempt identity mismatch")
    a["state"] = "completed"
    a["completed_at"] = now
    a["result"] = deepcopy(artifact)
    contributors = {a["worker_id"]}
    for ref in a["adopted_checkpoints"]:
        contributors.update(ref.get("contributors", []))
    task["authored_by"] = sorted(set(task.get("authored_by", [])) | contributors)
    task["winning_attempt_id"] = attempt_id
    task["status"] = "completed"
    for other in active(task):
        other["state"] = "superseded"
        other["superseded_at"] = now
    return deepcopy(a)


def report_interruption(task, *, attempt_id, token, now, evidence_ref):
    """Self-report of interrupted execution; never a scientific verdict."""
    a = locate(task, attempt_id, token)
    check(bool(evidence_ref), "Interruption receipt required")
    a["state"] = "interrupted"
    a["interrupted_at"] = now
    a["interruption_evidence_ref"] = evidence_ref
    if not active(task):
        task["status"] = "needs_recovery"
    mark_decomposition(task)
    return deepcopy(a)



def recover_complete(task, *, attempt_id, now, artifact, recovered_by):
    """Adopt a valid orphaned result without trusting old execution liveness.

    A fenced worker does not regain its completion token. A separate admitted
    worker/health recovery command must supply host-read immutable evidence.
    """
    check(not task.get("winning_attempt_id") and task.get("kind") in ELIGIBLE_KINDS,
          "Task already won or recovery not supported")
    record=next((a for a in attempts(task) if a["id"]==attempt_id),None)
    check(record is not None and record["state"] in {"fenced","interrupted"},
          "Only interrupted/fenced work is recoverable")
    check(isinstance(artifact,dict) and artifact.get("host_verified") is True and
          artifact.get("task_id")==task["id"] and
          artifact.get("attempt_id")==attempt_id and
          SHA.fullmatch(artifact.get("commit","")) is not None,
          "Recovery requires host-verified original result")
    record["state"]="recovered"
    record["recovered_at"]=now
    record["recovered_by"]=recovered_by
    record["result"]=deepcopy(artifact)
    contributors={record["worker_id"]}
    for used in record.get("adopted_checkpoints",[]):
        contributors.update(used.get("contributors",[]))
    task["authored_by"]=sorted(set(task.get("authored_by",[]))|contributors)
    task["winning_attempt_id"]=attempt_id
    task["status"]="completed"
    task.pop("decomposition_requested",None)
    if task.get("failure_kind")=="decomposition-needed":
        task.pop("failure_kind",None)
    for other in active(task):
        other["state"]="superseded"
        other["superseded_at"]=now
    return deepcopy(record)

def late_evidence(task, *, attempt_id, token, now, artifact):
    """Preserve valid, contradictory late findings without changing the winner."""
    a = locate(task, attempt_id, token, require_running=False)
    check(a["state"] in {"fenced", "superseded", "interrupted"},
          "Late evidence only for nonwinning attempts")
    check(artifact.get("host_verified") is True and
          artifact.get("task_id") == task["id"] and
          artifact.get("attempt_id") == attempt_id and
          SHA.fullmatch(artifact.get("commit", "")) is not None,
          "Verified immutable late result required")
    key = (artifact["commit"], artifact.get("result_path"))
    prior = task.setdefault("late_evidence", [])
    check(not any((e["commit"], e.get("result_path")) == key for e in prior),
          "Duplicate late evidence")
    contributors={a["worker_id"]}
    for used in a.get("adopted_checkpoints",[]):
        contributors.update(used.get("contributors",[]))
    entry = {**deepcopy(artifact), "worker_id": a["worker_id"],
             "contributors":sorted(contributors), "reported_at": now,
             "canonical": False}
    prior.append(entry)
    return deepcopy(entry)


def diagnose(task):
    stale = len(nonterminal(task))
    return {"nonterminal_attempts": stale,
            "needs_decomposition": stale >= MAX_NONTERMINAL and
              task.get("winning_attempt_id") is None,
            "checkpoint_count": sum(len(a.get("checkpoints", [])) +
              len(a.get("orphan_checkpoints", [])) for a in attempts(task)),
            "running_attempts": len(active(task))}
