"""Pure v4 attempt invariants and failure-injection regressions."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engine"))
from attempts import (AttemptRejected, begin, eligible, fence, heartbeat, checkpoint,
                      adopt_checkpoint, complete, report_interruption, late_evidence,
                      diagnose, migrate_v3_task, owner_id)

T0="2026-11-15T01:00:00Z"
T3="2026-11-15T04:01:00Z"
T6="2026-11-15T07:05:00Z"
COMMIT="a"*40


def task(kind="research"):
    return {"id":"R1", "kind":kind, "status":"ready",
            "authored_by":[], "target_authors":[]}


def claim(t, aid="A", worker="W1", now=T0, speculative=False):
    return begin(t, attempt_id=aid, worker_id=worker, run_id="run-"+aid,
                 token="secret-"+aid, now=now, speculative=speculative)


def evidence(aid, stage=1, **kw):
    return {"branch":"research/factory-work", "path":"x/checkpoints/1.json",
            "commit":COMMIT,"task_id":"R1","attempt_id":aid,
            "stage":stage, "progress_summary":"A concrete mathematical derivation was committed",
            "remaining_work":"Independent numerical verification pending",
            "host_verified":True, **kw}


def result(aid):
    return {"branch":"research/factory-work","commit":COMMIT,
            "task_id":"R1", "attempt_id":aid, "host_verified":True}


class SpeculativeAttempts(unittest.TestCase):
    def test_three_hour_threshold(self):
        t=task(); claim(t)
        self.assertFalse(eligible(t,"2026-11-15T03:59:59Z"))
        with self.assertRaises(AttemptRejected):
            claim(t,"B","W2","2026-11-15T03:59:59Z",True)
        self.assertTrue(eligible(t,T3))
        self.assertEqual(claim(t,"B","W2",T3,True)["state"],"running")

    def test_two_silent_attempts_can_make_progress(self):
        t=task();claim(t);claim(t,"B","W2",T3,True)
        c=claim(t,"C","W3",T6,True)
        self.assertEqual(c["replaced_attempt_ids"],["A"])
        self.assertEqual([a["state"] for a in t["attempts_v4"]],
                         ["fenced","running","running"])
        with self.assertRaises(AttemptRejected):
            complete(t,attempt_id="A",token="secret-A",now=T6,artifact=result("A"))
        complete(t,attempt_id="C",token="secret-C",now=T6,artifact=result("C"))
        self.assertEqual(t["winning_attempt_id"],"C")
        self.assertEqual(t["attempts_v4"][1]["state"],"superseded")

    def test_fence_does_not_claim_death(self):
        t=task();claim(t)
        with self.assertRaises(AttemptRejected):
            fence(t,attempt_id="A",now="2026-11-15T03:00:00Z")
        old=fence(t,attempt_id="A",now=T3)
        self.assertEqual(old["state"],"fenced")
        self.assertEqual(t["status"],"needs_recovery")
        self.assertNotIn("scientific_verdict",old)
        claim(t,"B","W2",T3,True)
        self.assertEqual(t["status"],"running")

    def test_no_checkpoint_heartbeat_does_not_extend_progress(self):
        t=task();claim(t)
        heartbeat(t,attempt_id="A",token="secret-A",now="2026-11-15T03:50:00Z")
        self.assertTrue(eligible(t,T3))

    def test_verified_checkpoint_resets_progress_only_on_new_stage(self):
        t=task();claim(t)
        with self.assertRaises(AttemptRejected):
            checkpoint(t,attempt_id="A",token="secret-A",now=T3,
                       artifact={**evidence("A"),"host_verified":False})
        checkpoint(t,attempt_id="A",token="secret-A",
                   now="2026-11-15T03:30:00Z",artifact=evidence("A"))
        self.assertFalse(eligible(t,T3))
        with self.assertRaises(AttemptRejected):
            checkpoint(t,attempt_id="A",token="secret-A",now=T3,
                       artifact=evidence("A"))
        self.assertEqual(len(t["attempts_v4"][0]["checkpoints"]),1)

    def test_orphan_checkpoint_reuse_and_provenance(self):
        t=task();claim(t);claim(t,"B","W2",T3,True)
        before=t["attempts_v4"][1]["progress_at"]
        adopt_checkpoint(t,attempt_id="B",token="secret-B",
                         source_attempt_id="A",artifact=evidence("A"))
        self.assertEqual(t["attempts_v4"][1]["progress_at"],before)
        self.assertEqual(t["attempts_v4"][0]["orphan_checkpoints"][0]["attempt_id"],"A")
        complete(t,attempt_id="B",token="secret-B",now=T3,artifact=result("B"))
        self.assertEqual(t["authored_by"],["W1","W2"])

    def test_first_verified_completion_and_late_evidence(self):
        t=task();claim(t);claim(t,"B","W2",T3,True)
        with self.assertRaises(AttemptRejected):
            complete(t,attempt_id="A",token="secret-A",now=T3,
                     artifact={**result("A"),"host_verified":False})
        complete(t,attempt_id="B",token="secret-B",now=T3,artifact=result("B"))
        with self.assertRaises(AttemptRejected):
            complete(t,attempt_id="A",token="secret-A",now=T3,artifact=result("A"))
        v=late_evidence(t,attempt_id="A",token="secret-A",now=T3,
                        artifact={**result("A"),"result_path":"R1/late/RESULT.json"})
        self.assertFalse(v["canonical"])
        self.assertEqual(t["winning_attempt_id"],"B")
        with self.assertRaises(AttemptRejected):
            late_evidence(t,attempt_id="A",token="secret-A",now=T3,
                          artifact={**result("A"),"result_path":"R1/late/RESULT.json"})

    def test_three_interrupted_attempts_trigger_decomposition(self):
        t=task()
        for n in range(3):
            aid=str(n)
            claim(t,aid,"W"+str(n+1),T0 if n==0 else T3, n>0)
            report_interruption(t,attempt_id=aid,token="secret-"+aid,
                                now=T3,evidence_ref="self-report:"+aid)
        self.assertTrue(diagnose(t)["needs_decomposition"])
        self.assertEqual(t["status"],"blocked")
        self.assertEqual(t["failure_kind"],"decomposition-needed")
        with self.assertRaises(AttemptRejected):
            claim(t,"D","W1",T6,True)

    def test_no_mutable_speculation(self):
        with self.assertRaises(AttemptRejected):
            claim(task(kind="synthesis"))

    def test_review_separation(self):
        t=task("review");t["target_authors"]=["W2"]
        with self.assertRaises(AttemptRejected):
            begin(t,attempt_id="A",worker_id="W2",run_id="run-A",
                  token="secret-A",now=T0,target_authors=t["target_authors"])
        claim(t,"A","W1")

    def test_migration_preserves_live_v3_owner(self):
        t=task();t.update(status="running",generation=7,attempt=1,
                         owner={"worker_id":"W1","run_id":"old-W1",
                                "token":"old-token","generation":7,
                                "claimed_at":T0,"heartbeat_at":T0})
        self.assertTrue(migrate_v3_task(t))
        self.assertFalse(migrate_v3_task(t))
        a=t["attempts_v4"][0]
        self.assertTrue(a["migrated_from_v3"])
        self.assertEqual(a["token"],"old-token")
        self.assertEqual(owner_id(t,"W1","old-token",7),a["id"])
        claim(t,"B","W2",T3,True)

    def test_immutable_token(self):
        t=task();claim(t)
        with self.assertRaises(AttemptRejected):
            heartbeat(t,attempt_id="A",token="wrong",now=T3)

    def test_attempt_limit(self):
        t=task();claim(t)
        for n in ["B","C","D"]:
            now={"B":T3,"C":T6,"D":"2026-11-15T10:10:00Z"}[n]
            claim(t,n,"W2" if n=="B" else ("W3" if n=="C" else "W1"),now,True)
        with self.assertRaises(AttemptRejected):
            claim(t,"E","W2","2026-11-15T14:10:00Z",True)


if __name__=="__main__":
    unittest.main()
