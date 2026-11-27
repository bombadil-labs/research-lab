"""Reproduce the pinned MDL slice; keep source claims and corrections separate."""
import argparse
from collections import Counter
import hashlib
from itertools import product
import json
import math
from pathlib import Path
import platform
import sys
import time

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "source"))
import groovylib as source


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def local_bit(rule, a, b, c):
    return (rule >> (4 * a + 2 * b + c)) & 1


def affine(rule):
    coefficients = [(rule >> i) & 1 for i in range(8)]
    for bit in (1, 2, 4):
        for i in range(8):
            if i & bit:
                coefficients[i] ^= coefficients[i ^ bit]
    return all(not value or i.bit_count() <= 1
               for i, value in enumerate(coefficients))


def null_census():
    neighborhoods = list(product((0, 1), repeat=5))
    ring_states = np.array(neighborhoods, dtype=np.uint8)
    null_rules = []
    for rule in range(256):
        values = []
        for a, b, c, d, e in neighborhoods:
            left = local_bit(rule, a, b, c)
            middle = local_bit(rule, b, c, d)
            right = local_bit(rule, c, d, e)
            values.append(local_bit(rule, b ^ left, c ^ middle, d ^ right)
                          ^ middle ^ local_bit(rule, left, middle, right)
                          ^ local_bit(rule, 0, 0, 0))
        actual = source.g_apply(source.make_phi(rule), ring_states)[:, 2]
        require(actual.tolist() == values, f"defect mismatch for rule {rule}")
        if not any(values):
            null_rules.append(rule)
    affine_rules = [r for r in range(256) if affine(r)]
    require(set(null_rules) == set(affine_rules) | {4, 200}, "null census")
    return {"neighborhoods_per_rule": 32, "rules_checked": 256,
            "null_rules": null_rules, "affine_rules": affine_rules,
            "nonaffine_null_rules": sorted(set(null_rules) - set(affine_rules))}


def check_counting_predictor():
    """A scalar counting implementation checks the archived vectorized scorer."""
    field = np.array([[(7 * i + 11 * j + i * j) % 13 < 6 for j in range(11)]
                      for i in range(70)], dtype=np.uint8)
    target, context = field[1:], field[:-1]
    for radius in (-1, 1, 2, 3):
        counts, ones = Counter(), Counter()
        heldout = []
        for row in range(len(target)):
            for column in range(target.shape[1]):
                key = () if radius < 0 else tuple(
                    int(context[row, (column + j) % context.shape[1]])
                    for j in range(-radius, radius + 1))
                y = int(target[row, column])
                if (row // 32) % 2:
                    heldout.append((key, y))
                else:
                    counts[key] += 1
                    ones[key] += y
        bits = []
        for key, y in heldout:
            probability = (ones[key] + 0.5) / (counts[key] + 1)
            bits.append(-math.log2(probability if y else 1 - probability))
        expected = math.fsum(bits) / len(bits)
        actual, bins = source.cond_bits_holdout(target, context, radius)
        require(abs(expected - actual) < 1e-12, f"score radius {radius}")
        require(bins == (0 if radius < 0 else 2 ** (2 * radius + 1)), "table size")
    return {"scalar_vectorized_agree": True, "radii": [-1, 1, 2, 3],
            "test_cells_in_fixture": len(heldout)}


def reproduce():
    manifest = json.loads((HERE / "SOURCE_MANIFEST.json").read_text(encoding="utf-8"))
    for item in manifest["copied_files"]:
        actual = hashlib.sha256((HERE / item["path"]).read_bytes()).hexdigest()
        require(actual == item["sha256"], f"source hash: {item['path']}")
    census = null_census()
    predictor = check_counting_predictor()
    runs = []
    # Seed 13 is the archived single-run anchor. 300..309 is its frozen full
    # MDL seed set; only s=8 is reproduced, not the full s=4,8,16 sweep.
    for seed in (13, *range(300, 310)):
        for rule, velocity in ((110, (1, 2)), (30, None)):
            rows = source.mdl_closure(rule, seed, s=8, N=4096, T=4096,
                                      vel=velocity)
            coarse_rows = 4096 // 8
            actual_test_cells = sum((i // 32) % 2 == 1
                                    for i in range(coarse_rows - 1)) * (4096 // 8)
            source_test_cells = (coarse_rows // 2) * (4096 // 8)
            for row in rows.values():
                require(all(math.isfinite(v) for v in row.values()), "finite score")
                require(abs(row["net_gain_kbit"] - row["gross_kbit"]
                            + row["table_kbit"]) < 1e-10, "source accounting")
                row["actual_cell_net_gain_kbit"] = (
                    (row["marginal"] - row["conditional"]) * actual_test_cells / 1000
                    - row["table_kbit"])
            runs.append({"rule": rule, "seed": seed, "velocity": velocity,
                         "source_test_cells": source_test_cells,
                         "actual_test_cells": actual_test_cells, "radii": rows})
    require(abs(runs[0]["radii"][2]["conditional"] - 0.349) < 0.001, "anchor bits")
    require(abs(runs[0]["radii"][2]["net_gain_kbit"] - 19.97) < 0.01, "anchor gain")
    require(abs(runs[1]["radii"][2]["net_gain_kbit"] + 0.27) < 0.01, "anchor null")
    summary = {}
    for rule in (110, 30):
        selected = [run["radii"][2] for run in runs
                    if run["rule"] == rule and run["seed"] != 13]
        summary[rule] = {}
        for key in ("conditional", "net_gain_kbit", "actual_cell_net_gain_kbit"):
            values = [row[key] for row in selected]
            summary[rule][key] = {"mean": float(np.mean(values)),
                                  "sample_sd": float(np.std(values, ddof=1)),
                                  "min": min(values), "max": max(values)}
    return {"scope": {"N": 4096, "T": 4096, "burn": 64, "pooling": "parity",
                       "block_scale": 8, "holdout_row_block": 32,
                       "radius_headline": 2, "assumed_table_penalty_bits_per_bin": 8,
                       "probability_quantization": "none",
                       "probability_smoothing": 0.5},
            "null_census": census, "predictor_check": predictor,
            "runs": runs, "ensemble": summary}


def compare(actual, expected, path="result"):
    if isinstance(expected, dict):
        require(actual.keys() == expected.keys(), path + " keys")
        for key in expected:
            compare(actual[key], expected[key], path + "." + key)
    elif isinstance(expected, list):
        require(len(actual) == len(expected), path + " length")
        for index, (a, e) in enumerate(zip(actual, expected)):
            compare(a, e, path + f"[{index}]")
    elif isinstance(expected, float):
        require(math.isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-10), path)
    else:
        require(actual == expected, path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="write results and execution receipt")
    args = parser.parse_args()
    started = time.perf_counter()
    result = json.loads(json.dumps(reproduce()))
    target = HERE / "RESULTS.json"
    if args.write:
        target.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
        from datetime import datetime, timezone
        receipt = {"executed_at_utc": datetime.now(timezone.utc).isoformat(),
                   "command": "python contributions/brooklyn/groovy-reproduction/verify.py --write",
                   "python": platform.python_version(), "numpy": np.__version__,
                   "platform": platform.platform(), "elapsed_seconds": time.perf_counter()-started,
                   "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                   "results_sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
                   "status": "checks passed; source theorem correction and accounting discrepancy retained"}
        (HERE / "RECEIPT.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8", newline="\n")
    else:
        compare(result, json.loads(target.read_text(encoding="utf-8")))
    print(json.dumps({"status": "PASS", "ensemble": result["ensemble"],
                      "nonaffine_null_rules": result["null_census"]["nonaffine_null_rules"]}, indent=2))
