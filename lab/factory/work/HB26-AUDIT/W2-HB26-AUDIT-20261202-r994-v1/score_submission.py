#!/usr/bin/env python3
"""Frozen interface only; not executed in audit. Labels and declared evidence
acknowledgments, not a mathematical witness verifier. Read RUBRIC.json and a
submission JSON list of {id,label,evidence}; evidence must be the exact rubric
requirement string for mechanical agreement. Independent reviewer must verify
actual matrix/basis/fiber evidence if a pilot is later admitted."""
import json, sys
from pathlib import Path

def score(rubric, submission):
    expected = {c["id"]: c for c in rubric["cases"]}
    got = {}
    for item in submission:
        if item["id"] not in expected or item["id"] in got:
            raise ValueError("unknown or duplicate case")
        got[item["id"]] = item
    return [{"id": k, "present": k in got,
             "label_agrees": got.get(k, {}).get("label") == v["expected_label"],
             "evidence_ack_agrees": got.get(k, {}).get("evidence") == v["evidence_requirement"]}
            for k, v in expected.items()]
if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: score_submission.py SUBMISSION.json")
    rubric = json.loads(Path(__file__).with_name("RUBRIC.json").read_text())
    submission = json.loads(Path(sys.argv[1]).read_text())
    print(json.dumps(score(rubric, submission), indent=2))
