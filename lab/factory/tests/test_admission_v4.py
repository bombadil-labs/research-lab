"""Deterministic admission-v4 transition tests; no Git/network required."""
import sys
import unittest
from copy import deepcopy
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1] / "engine"))

from machine import bootstrap, apply, replay, Principal, Facts, Rejected

T0="2026-11-15T01:00:00Z"
T3="2026-11-15T04:01:00Z"
T6="2026-11-15T07:05:00Z"
SHA="a"*40


def control():
    return {"enabled":True, "workers":{w:"automation-"+w for w in ["W1","W2","W3"]}, "budgets":{
        "max_running_tasks":3, "max_concurrent_research_tasks":2,
        "lease_minutes":90,"max_execution_retries":2,
        "pause_after_consecutive_no_leverage_units":2,
        "research_units_per_checkpoint_round":6}}


def initial():
    t={"id":"R1", "kind":"research","question_id":"Q1",
       "status":"ready","priority":40,"created_at":T0,
       "round":1,"attempt":0,"generation":0,"owner":None,
       "resource_keys":["research:Q1"],"authored_by":[],
       "depends_on":[],"dedupe_key":"unit-test:R1"}
    return bootstrap({"schema":"research-worker-pool-v2", "revision":0,
        "questions":[{"id":"Q1","status":"ready","round":1,"research_units_consumed":0}],
        "tasks":[t], "workers":{w:{"current_task":None} for w in ["W1","W2","W3"]},
        "approval_gate":{"status":"running"}}, {"base":"test"})


def facts(now=T0, token="", **extra):
    return Facts(now=now,control=control(),lease_token=token,
                 intake=({"id":"Q1","intent":"research"},), **extra)


def principal(w):
    return Principal(w,"front_desk" if w=="FRONT_DESK" else "worker",
                     "main:authorization" if w=="FRONT_DESK" else "lane:"+w)


def cmd(state, action, cid, worker="W1", **kw):
    return {"schema":"lab-command-v1", "id":cid,
            "expected_revision":state["revision"],"type":action,
            "task_id":kw.pop("task_id","R1"),
            "run_id":kw.pop("run_id","run-"+cid),
            "data":kw.pop("data",{}),**kw}


def migrate(state, at=T0):
    c=cmd(state,"migrate_v4","admin-migrate",worker="FRONT_DESK")
    return apply(state,c,principal("FRONT_DESK"),
                 facts(at,user_decision={"decision_ref":"explicit-user-v4"}))[0]


def claim(state,w="W1",aid="A",at=T0, action="claim"):
    c=cmd(state,action,"claim-"+aid,worker=w,attempt_id=aid,run_id="run-"+aid)
    s,r=apply(state,c,principal(w),facts(at,token="secret-"+aid))
    return s,r


def result(aid):
    root="lab/factory/work/R1/run-"+aid+"/"
    return {"branch":"research/factory-work","commit":SHA,
            "report_path":root+"REPORT.md","result_path":root+"RESULT.json",
            "bundle_path":root+"BUNDLE.json"}


def artifact(aid,verdict="negative-result"):
    return {"ref":result(aid),"task_id":"R1","attempt_id":aid,
            "bundle_validated":True,"evidence_class":"exact-finite-test",
            "scientific_verdict":verdict}


def finish(state,w,aid,at=T6):
    generation=next(a["generation"] for a in state["tasks"][0]["attempts_v4"]
                    if a["id"]==aid)
    c=cmd(state,"complete","complete-"+aid,worker=w,attempt_id=aid,
          generation=generation,lease_token="secret-"+aid,
          data={"artifact":result(aid)})
    return apply(state,c,principal(w),facts(at,artifact=artifact(aid)))


class AdmissionV4(unittest.TestCase):
    def test_end_to_end_first_winner_creates_one_review(self):
        s=migrate(initial())
        s,a=claim(s)
        self.assertEqual(a["response"]["attempt_id"],"A")
        s,_=claim(s,"W2","B",T3,"speculate")
        s,r=finish(s,"W2","B",T3)
        self.assertEqual(r["response"]["status"],"completed")
        t=s["tasks"][0]
        self.assertEqual(t["winning_attempt_id"],"B")
        self.assertEqual(t["authored_by"],["W2"])
        self.assertEqual(sum(x["kind"]=="review" for x in s["tasks"]),1)
        self.assertEqual(sum(x["kind"]=="ProjectFindingBundle" for x in s["_engine"]["outbox"]),1)
        self.assertEqual(s["workers"]["W1"]["current_task"],None)
        self.assertEqual(s["workers"]["W2"]["current_task"],None)
        gen=next(a["generation"] for a in t["attempts_v4"] if a["id"]=="A")
        stale=cmd(s,"complete","too-late",attempt_id="A",generation=gen,
                  lease_token="secret-A",data={"artifact":result("A")})
        with self.assertRaises(Rejected):
            apply(s,stale,principal("W1"),facts(T6,artifact=artifact("A")))

    def test_two_silent_slots_do_not_deadlock(self):
        s=migrate(initial());s,_=claim(s);s,_=claim(s,"W2","B",T3,"speculate")
        s,r=claim(s,"W3","C",T6,"speculate")
        self.assertEqual(r["response"]["fenced_attempts"],["A"])
        self.assertEqual(s["workers"]["W1"]["current_task"],None)
        self.assertEqual(s["workers"]["W3"]["current_task"],"R1")
        self.assertEqual(sum(a["state"]=="running" for a in s["tasks"][0]["attempts_v4"]),2)

    def test_independent_fencing_unblocks_abandoned_single_owner(self):
        s=migrate(initial());s,_=claim(s)
        c=cmd(s,"fence_stalled","fence-A",worker="W2",data={"attempt_id":"A"})
        s,r=apply(s,c,principal("W2"),facts(T3))
        self.assertEqual(r["response"]["task_status"],"needs_recovery")
        self.assertIsNone(s["workers"]["W1"]["current_task"])
        s,_=claim(s,"W2","B",T3,"speculate")
        self.assertEqual(s["tasks"][0]["status"],"running")

    def test_global_capacity_counts_attempts_not_tasks(self):
        s=migrate(initial());s,_=claim(s);s,_=claim(s,"W2","B",T3,"speculate")
        t={"id":"R2","kind":"research","question_id":"Q1","status":"ready",
           "attempt":0,"generation":0,"owner":None,
           "resource_keys":["research:separate"],"authored_by":[],
           "depends_on":[],"round":1,"dedupe_key":"unit-test:R2"}
        s["tasks"].append(t)
        c=cmd(s,"claim","claim-C",worker="W3",task_id="R2",run_id="run-C",attempt_id="C")
        with self.assertRaisesRegex(Rejected,"Research capacity"):
            apply(s,c,principal("W3"),facts(T3,token="secret-C"))

    def test_approval_hold_rejects_speculation_and_fencing(self):
        s=migrate(initial());s,_=claim(s)
        c=cmd(s,"pause","admin-pause",worker="FRONT_DESK")
        s,_=apply(s,c,principal("FRONT_DESK"),
                  facts(T3,user_decision={"decision_ref":"pause-request"}))
        with self.assertRaises(Rejected):
            claim(s,"W2","B",T3,"speculate")
        with self.assertRaises(Rejected):
            apply(s,cmd(s,"fence_stalled","fence-paused",
                 data={"attempt_id":"A"}),principal("W1"),facts(T6))

    def test_migrated_v3_worker_can_complete_after_long_lease(self):
        s=initial()
        c=cmd(s,"claim","old-v3",run_id="old-W1")
        s,receipt=apply(s,c,principal("W1"),facts(T0,token="old-token"))
        owner=receipt["response"]["owner"]
        s=migrate(s,T3)
        task=s["tasks"][0]
        imported=task["attempts_v4"][0]
        self.assertEqual(imported["generation"],owner["generation"])
        self.assertEqual(imported["token"],"old-token")
        c=cmd(s,"complete","old-complete",generation=owner["generation"],
              lease_token="old-token",data={"artifact":result("A")})
        legacy=artifact("A");legacy["attempt_id"]=None
        s,r=apply(s,c,principal("W1"),facts(T3,artifact=legacy))
        self.assertEqual(s["tasks"][0]["status"],"completed")
        self.assertEqual(s["tasks"][0]["winning_attempt_id"],imported["id"])

    def test_checkpoint_adoption_excludes_contributors_from_review(self):
        s=migrate(initial());s,_=claim(s);s,_=claim(s,"W2","B",T3,"speculate")
        cref={"branch":"research/factory-work","commit":SHA,
              "path":"lab/factory/work/R1/run-A/checkpoints/1.json"}
        cp={"ref":cref,**cref,"task_id":"R1","attempt_id":"A","stage":1,
            "progress_summary":"A concrete exact source derivation was committed",
            "remaining_work":"Numerical independent controls pending",
            "contributors":["W1"]}
        c=cmd(s,"adopt_checkpoint","adopt-A",worker="W2",
              attempt_id="B",generation=2,lease_token="secret-B",
              data={"artifact":cref,"source_attempt_id":"A"})
        s,_=apply(s,c,principal("W2"),facts(T3,checkpoint=cp))
        s,_=finish(s,"W2","B",T3)
        self.assertEqual(s["tasks"][0]["authored_by"],["W1","W2"])
        review=next(x for x in s["tasks"] if x["kind"]=="review")
        self.assertEqual(review["target_authors"],["W1","W2"])
        for w in ["W1","W2"]:
            c=cmd(s,"claim","self-"+w,worker=w,task_id=review["id"])
            with self.assertRaisesRegex(Rejected,"Self review"):
                apply(s,c,principal(w),facts(T3,token="new-token"))
        c=cmd(s,"claim","third-review",worker="W3",
              task_id=review["id"],run_id="third-review")
        s,_=apply(s,c,principal("W3"),facts(T3,token="third"))
        self.assertEqual(s["workers"]["W3"]["current_task"],review["id"])

    def test_recover_orphaned_result_prevents_reexecution(self):
        s=migrate(initial());s,_=claim(s)
        c=cmd(s,"fence_stalled","fence-orphan",worker="W2",
              data={"attempt_id":"A"})
        s,_=apply(s,c,principal("W2"),facts(T3))
        self.assertEqual(s["tasks"][0]["status"],"needs_recovery")
        c=cmd(s,"recover_complete","adopt-original",worker="W2",
              data={"source_attempt_id":"A","artifact":result("A")})
        s,r=apply(s,c,principal("W2"),facts(T3,artifact=artifact("A")))
        self.assertTrue(r["response"]["recovered"])
        self.assertEqual(s["tasks"][0]["winning_attempt_id"],"A")
        self.assertEqual(s["tasks"][0]["authored_by"],["W1"])
        self.assertEqual(s["tasks"][0]["attempts_v4"][0]["state"],"recovered")
        self.assertEqual(sum(x["kind"]=="review" for x in s["tasks"]),1)
        self.assertEqual(next(x for x in s["_engine"]["outbox"]
                       if x["kind"]=="ProjectFindingBundle")["payload"]["worker_id"],"W1")

    def test_losing_attempt_late_science_is_preserved_without_second_review(self):
        s=migrate(initial());s,_=claim(s);s,_=claim(s,"W2","B",T3,"speculate")
        s,_=finish(s,"W2","B",T3)
        c=cmd(s,"late_evidence","late-A",worker="W1",attempt_id="A",
              generation=1,lease_token="secret-A",data={"artifact":result("A")})
        s,r=apply(s,c,principal("W1"),facts(T6,artifact=artifact("A")))
        self.assertFalse(r["response"]["canonical"])
        self.assertEqual(s["tasks"][0]["winning_attempt_id"],"B")
        self.assertEqual(s["tasks"][0]["late_evidence"][0]["worker_id"],"W1")
        self.assertEqual(sum(x["kind"]=="review" for x in s["tasks"]),1)
        self.assertEqual(sum(x["kind"]=="ReviewLateEvidence" for x in s["_engine"]["outbox"]),1)

    def test_pre_v4_orphan_result_without_attempt_id_recoverable(self):
        s=initial()
        c=cmd(s,"claim","old-v3-claim",run_id="old-W1")
        s,receipt=apply(s,c,principal("W1"),facts(T0,token="legacy-token"))
        s=migrate(s,T3)
        aid=s["tasks"][0]["attempts_v4"][0]["id"]
        c=cmd(s,"fence_stalled","old-v3-fence",worker="W2",
              data={"attempt_id":aid})
        s,_=apply(s,c,principal("W2"),facts(T3))
        original=artifact("A");original["attempt_id"]=None
        c=cmd(s,"recover_complete","old-v3-adopt",worker="W2",
              data={"source_attempt_id":aid,"artifact":result("A")})
        s,r=apply(s,c,principal("W2"),facts(T3,artifact=original))
        self.assertEqual(s["tasks"][0]["winning_attempt_id"],aid)
        self.assertEqual(s["tasks"][0]["authored_by"],["W1"])

    def test_needs_recovery_is_not_exhaustion(self):
        from machine import exhaustible
        s=migrate(initial())
        s["tasks"][0].update(status="needs_recovery",owner=None)
        s["tasks"].append({"id":"S1","kind":"synthesis","status":"completed",
                           "completed_at":T6,"result":{"no_continuation":True}})
        s["processed_intake_ids"]=["Q1"]
        s["_engine"]["health"]="healthy"
        with self.assertRaisesRegex(Rejected,"Pending, running or blocked"):
            exhaustible(s,facts(T6))

    def test_unresolved_late_evidence_blocks_ideation(self):
        from machine import exhaustible
        s=migrate(initial())
        s["tasks"][0].update(status="completed",completed_at=T3,
                             result={"commit":SHA})
        s["tasks"].append({"id":"S1","kind":"synthesis","status":"completed",
            "completed_at":T6,"result":{"no_continuation":True}})
        s["_engine"]["health"]="healthy"
        s["processed_intake_ids"]=["Q1"]
        s["_engine"]["outbox"].append({"kind":"ReviewLateEvidence","status":"pending",
                                        "payload":{"task_id":"R1"}})
        with self.assertRaisesRegex(Rejected,"Unresolved late scientific"):
            exhaustible(s,facts(T6))

    def test_replay_is_deterministic(self):
        anchor=initial()
        s=migrate(anchor);s,_=claim(s);s,_=claim(s,"W2","B",T3,"speculate")
        journal=deepcopy(s["_engine"]["journal"])
        contexts=deepcopy(s["_engine"]["contexts"])
        replayed=replay(anchor,journal,contexts)
        self.assertEqual(replayed,s)

    def test_scientific_negative_cannot_be_relabelled_execution_failure(self):
        s=migrate(initial());s,_=claim(s)
        c=cmd(s,"fail","fail-negative",attempt_id="A",generation=1,
              lease_token="secret-A",data={"artifact":result("A")})
        with self.assertRaisesRegex(Rejected,"Scientific negative/falsified"):
            apply(s,c,principal("W1"),facts(T3,artifact=artifact("A")))
        self.assertEqual(s["tasks"][0]["status"],"running")
        s,_=finish(s,"W1","A",T3)
        self.assertEqual(s["tasks"][0]["status"],"completed")
        self.assertEqual(s["tasks"][0]["result"]["scientific_verdict"],"negative-result")

    def test_stale_revision_fails_without_duplicate_side_effects(self):
        s=migrate(initial());s,_=claim(s);s,_=claim(s,"W2","B",T3,"speculate")
        original=deepcopy(s)
        winner,_=finish(s,"W2","B",T3)
        stale=cmd(original,"complete","complete-A",attempt_id="A",
                  lease_token="secret-A",generation=1,
                  data={"artifact":result("A")})
        with self.assertRaisesRegex(Rejected,"Stale expected revision"):
            apply(winner,stale,principal("W1"),facts(T3,artifact=artifact("A")))
        self.assertEqual(sum(x["kind"]=="review" for x in winner["tasks"]),1)


if __name__=="__main__":
    unittest.main()
