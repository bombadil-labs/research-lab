"""v4 admission attempt invariants; run with unittest discover."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engine"))
from attempts import (AttemptRejected, begin, eligible, heartbeat, checkpoint,
                      complete, report_interruption, diagnose)

T0="2026-11-15T01:00:00Z"
T3="2026-11-15T04:01:00Z"
COMMIT="a"*40


def claim(t, name="A", worker="W1", now=T0, speculative=False):
    return begin(t, attempt_id=name, worker_id=worker, run_id="run-"+name,
                 token="secret-"+name, now=now, speculative=speculative)


class SpeculativeAttempts(unittest.TestCase):
    def test_no_speculation_before_three_hours(self):
        t={"status":"ready"}
        claim(t)
        self.assertFalse(eligible(t, "2026-11-15T03:59:59Z"))
        with self.assertRaises(AttemptRejected):
            claim(t, "B", "W2", "2026-11-15T03:59:59Z", True)

    def test_second_attempt_after_stall(self):
        t={"status":"ready"}
        claim(t)
        claim(t, "B", "W2", T3, True)
        self.assertEqual([a["state"] for a in t["attempts_v4"]],
                         ["running", "running"])

    def test_first_valid_completion_wins(self):
        t={"status":"ready"}
        claim(t)
        claim(t, "B", "W2", T3, True)
        proof={"commit":COMMIT, "attempt_id":"B", "gateway_verified":True}
        complete(t, attempt_id="B", token="secret-B", now=T3, artifact=proof)
        self.assertEqual(t["winning_attempt_id"], "B")
        self.assertEqual(t["attempts_v4"][0]["state"], "superseded")
        with self.assertRaises(AttemptRejected):
            complete(t, attempt_id="A", token="secret-A", now=T3,
                     artifact={**proof, "attempt_id":"A"})

    def test_unverified_result_cannot_win(self):
        t={"status":"ready"}
        claim(t)
        with self.assertRaises(AttemptRejected):
            complete(t, attempt_id="A", token="secret-A", now=T3,
                     artifact={"commit":COMMIT, "attempt_id":"A"})
        self.assertNotIn("winning_attempt_id", t)

    def test_heartbeat_does_not_reset_progress_clock(self):
        t={"status":"ready"}
        claim(t)
        heartbeat(t, attempt_id="A", token="secret-A",
                  now="2026-11-15T03:45:00Z")
        self.assertTrue(eligible(t, T3))

    def test_checkpoint_resets_progress_clock(self):
        t={"status":"ready"}
        claim(t)
        checkpoint(t, attempt_id="A", token="secret-A",
                   now="2026-11-15T03:30:00Z",
                   artifact={"branch":"research/factory-work", "path":"check/1.json",
                             "commit":COMMIT, "attempt_id":"A", "stage":1})
        self.assertFalse(eligible(t, T3))

    def test_bad_checkpoint_is_not_progress(self):
        t={"status":"ready"}
        claim(t)
        with self.assertRaises(AttemptRejected):
            checkpoint(t, attempt_id="A", token="secret-A", now=T3,
                       artifact={"branch":"work", "path":"x", "commit":COMMIT,
                                 "attempt_id":"other", "stage":1})
        self.assertTrue(eligible(t, T3))

    def test_multiple_nonterminal_attempts_flag_decomposition(self):
        t={"status":"ready"}
        for n in range(3):
            t["status"]="ready"
            a=str(n)
            claim(t, a, "W1")
            report_interruption(t, attempt_id=a, token="secret-"+a,
                                now=T3, evidence_ref="scheduler:run-"+a)
        self.assertTrue(diagnose(t)["needs_decomposition"])
        self.assertEqual(diagnose(t)["nonterminal_attempts"],3)

    def test_review_separation(self):
        t={"status":"ready", "kind":"review","target_authors":["W2"]}
        with self.assertRaises(AttemptRejected):
            claim(t, "A", "W2")
        claim(t, "B", "W1")

    def test_budget_and_concurrency(self):
        t={"status":"ready"}
        claim(t)
        claim(t, "B", "W2", T3, True)
        with self.assertRaises(AttemptRejected):
            claim(t, "C", "W3", T3, True)

    def test_fence_wrong_token(self):
        t={"status":"ready"}
        claim(t)
        with self.assertRaises(AttemptRejected):
            heartbeat(t, attempt_id="A", token="wrong", now=T3)


if __name__=="__main__":
    unittest.main()
