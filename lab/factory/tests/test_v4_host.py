"""The GitHub host, not command JSON, authenticates checkpoint provenance."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"engine"))
from machine import Rejected
from runner import verified_checkpoint, host_facts

SHA="a"*40
PATH="lab/factory/work/R1/run-A/checkpoints/1.json"


class FakeGithub:
    def __init__(self,body=None):
        self.body=body or {"schema":"lab-checkpoint-v1","task_id":"R1",
            "attempt_id":"A","stage":1,
            "progress_summary":"Executed a finite calculation with saved exact inputs",
            "remaining_work":"Run the independent source comparison",
            "contributors":["W3"],"evidence":[]}
    def request(self,method,path,body=None):
        if method=="GET" and path=="compare/"+SHA+"...research%2Ffactory-work":
            return {"status":"ahead"}
        raise AssertionError("Unexpected request: "+path)
    def json(self,ref,path):
        if ref==SHA and path==PATH:return self.body, "b"*40
        raise AssertionError("Unexpected checkpoint readback")
    def read(self,ref,path):
        return "materialized evidence","c"*40


class HostVerificationV4(unittest.TestCase):
    def setUp(self):
        self.task={"id":"R1","kind":"research"}
        self.attempt={"id":"A","worker_id":"W1","run_id":"run-A",
                      "adopted_checkpoints":[]}
        self.ref={"branch":"research/factory-work","commit":SHA,"path":PATH}
    def test_checkpoint_source_contributors_come_from_pool(self):
        output=verified_checkpoint(FakeGithub(),self.ref,self.task,self.attempt)
        self.assertEqual(output["contributors"],["W1"])
        self.assertEqual(output["ref"],self.ref)
        self.assertEqual(output["stage"],1)
    def test_wrong_branch_and_namespace_rejected(self):
        with self.assertRaises(Rejected):
            verified_checkpoint(FakeGithub(),{**self.ref,
                "branch":"research/project-coordination"},self.task,self.attempt)
        with self.assertRaises(Rejected):
            verified_checkpoint(FakeGithub(),{**self.ref,
                "path":"lab/factory/work/OTHER/run-A/checkpoints/1.json"},
                self.task,self.attempt)
    def test_forged_checkpoint_author_rejected(self):
        body=FakeGithub().body.copy()
        body["attempt_id"]="B"
        with self.assertRaises(Rejected):
            verified_checkpoint(FakeGithub(body),self.ref,self.task,self.attempt)
    def test_noninformative_checkpoint_rejected(self):
        body=FakeGithub().body.copy()
        body["progress_summary"]="done"
        with self.assertRaises(Rejected):
            verified_checkpoint(FakeGithub(body),self.ref,self.task,self.attempt)
    def test_missing_pinned_evidence_rejected(self):
        body=FakeGithub().body.copy()
        body["evidence"]=[{"commit":SHA,"path":"does-not-exist.json"}]
        class Missing(FakeGithub):
            def read(self,ref,path):
                return None,None
        with self.assertRaises(Rejected):
            verified_checkpoint(Missing(body),self.ref,self.task,self.attempt)


if __name__=="__main__":
    unittest.main()
