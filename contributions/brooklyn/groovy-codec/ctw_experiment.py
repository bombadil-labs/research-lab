"""Exploratory matched CTW baseline on the eight previously frozen targets."""
import argparse
import json
import math
from pathlib import Path
import platform
import time

from experiment import HERE, sha, source, np
from codec import HEADER, decode, encode, tree_context
from ctw import CTW


def kt_bits(counts):
    return -(math.lgamma(counts[0] + 0.5) + math.lgamma(counts[1] + 0.5)
             - math.lgamma(sum(counts) + 1) - 2 * math.lgamma(0.5)) / math.log(2)


def diagnostic(grid):
    model, quantized_bits = CTW(), 0.0
    marginal, leaves = [0, 0], {}
    for previous, row in zip(grid, grid[1:]):
        for column, bit in enumerate(row):
            features = tree_context(previous, column)
            counts = model.counts(features)
            quantized_bits -= math.log2(counts[bit] / sum(counts))
            model.update(features, bit)
            marginal[bit] += 1
            leaves.setdefault(features, [0, 0])[bit] += 1
    ideal = -model.log_probability / math.log(2)
    marginal_bits = kt_bits(marginal)
    full_bits = sum(kt_bits(n) for n in leaves.values())
    assert ideal <= min(marginal_bits + 1, full_bits + 31) + 1e-7
    return dict(ideal_ctw_bits=ideal, quantized_predictor_bits=quantized_bits,
                quantization_extra_bits=quantized_bits - ideal,
                marginal_kt_bits=marginal_bits, full_context_kt_bits=full_bits,
                ideal_component_bounds_pass=True)


def run(destination):
    destination.mkdir(parents=True, exist_ok=True)
    original = json.loads((HERE / "RESULTS.json").read_text(encoding="utf-8"))
    records = []
    for old in original["cases"]:
        rule, seed = old["rule"], old["seed"]
        _, _, fine = source.g_field(rule, seed, 1024, 1024, burn=64)
        field = source.coarse_xor(source.reframe(fine, *old["velocity"]), 8)
        assert sha(field.tobytes()) == old["field_u8_sha256"], "changed target"
        grid = field.tolist()
        # The integration must preserve every already-published legacy stream.
        for mode in old["modes"]:
            assert sha(encode(grid, mode["mode"])) == mode["sha256"], "legacy change"
        start = time.perf_counter()
        blob = encode(grid, 4)
        encode_seconds = time.perf_counter() - start
        start = time.perf_counter()
        assert decode(blob) == grid
        decode_seconds = time.perf_counter() - start
        assert encode(grid, 4) == blob, "unstable encoding"
        filename = f"rule{rule}-seed{seed}-mode4.gpc"
        (destination / filename).write_bytes(blob)
        metrics = diagnostic(grid)
        payload_bits = 8 * HEADER.unpack_from(blob)[4]
        metrics.update(actual_payload_bits=payload_bits,
                       arithmetic_extra_bits=payload_bits - metrics["quantized_predictor_bits"])
        record = dict(rule=rule, seed=seed, file=filename, bytes=len(blob),
                      sha256=sha(blob), field_u8_sha256=sha(field.tobytes()),
                      roundtrip=True, legacy_stream_hashes_match=True,
                      encode_seconds=encode_seconds, decode_seconds=decode_seconds,
                      diagnostics=metrics)
        records.append(record)
        print(json.dumps({"rule": rule, "seed": seed, "ctw_bytes": len(blob),
                          "quantization_extra_bits": metrics["quantization_extra_bits"]}), flush=True)
    files = [HERE / name for name in ("codec.py", "ctw.py", "experiment.py", "test_codec.py", "test_ctw.py",
                                      "ctw_experiment.py", "CTW-PROTOCOL.md", "RESULTS.json")]
    files.append(HERE.parent / "groovy-reproduction" / "source" / "groovylib.py")
    output = dict(scope="exploratory same-target causal feature-tree mixture; fixed shared decoder",
                  python=platform.python_version(), numpy=np.__version__, platform=platform.platform(),
                  cases=records, sources={str(p.relative_to(HERE.parent)): dict(
                      bytes=p.stat().st_size, sha256=sha(p.read_bytes())) for p in files})
    (destination / "CTW-RESULTS.json").write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists() and any(args.output.iterdir()):
        parser.error("output directory must be new or empty")
    run(args.output)
