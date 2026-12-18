"""Frozen eight-case calibration; output stays outside the contribution tree."""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import sys
import time
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "groovy-reproduction" / "source"))
import groovylib as source
import codec

def sha(data):
    return hashlib.sha256(data).hexdigest()

def run(destination):
    destination.mkdir(parents=True, exist_ok=True)
    records = []
    for rule in (110, 30, 27, 74):
        for seed in (23001, 23002):
            start = time.perf_counter()
            _, _, fine = source.g_field(rule, seed, 1024, 1024, burn=64)
            velocity = (1, 2) if rule == 110 else (0, 1)
            field = source.coarse_xor(source.reframe(fine, *velocity), 8)
            grid = field.tolist()
            generation_seconds = time.perf_counter() - start
            modes = []
            for mode in range(4):
                start = time.perf_counter()
                blob = codec.encode(grid, mode)
                encode_seconds = time.perf_counter() - start
                start = time.perf_counter()
                decoded = codec.decode(blob)
                decode_seconds = time.perf_counter() - start
                assert decoded == grid, (rule, seed, mode)
                assert codec.encode(grid, mode) == blob, "nondeterministic encoding"
                filename = f"rule{rule}-seed{seed}-mode{mode}.gpc"
                (destination / filename).write_bytes(blob)
                modes.append(dict(mode=mode, file=filename, bytes=len(blob),
                                  sha256=sha(blob), roundtrip=True,
                                  encode_seconds=encode_seconds,
                                  decode_seconds=decode_seconds))
            record = dict(rule=rule, seed=seed, velocity=velocity,
                          shape=list(field.shape), cells=int(field.size),
                          ones=int(field.sum()), packed_payload_bytes=(field.size+7)//8,
                          field_u8_sha256=sha(field.tobytes()),
                          generation_seconds=generation_seconds, modes=modes)
            records.append(record)
            print(json.dumps({"rule":rule,"seed":seed,
                              "bytes":[m["bytes"] for m in modes]}), flush=True)
    files = [HERE/"codec.py", HERE/"test_codec.py", HERE/"experiment.py",
             HERE/"PROTOCOL.md", HERE.parent/"groovy-reproduction"/"source"/"groovylib.py"]
    output = dict(scope="frozen external calibration; coarse target; fixed shared decoder",
                  python=platform.python_version(), numpy=np.__version__,
                  platform=platform.platform(), cases=records,
                  sources={str(p.relative_to(HERE.parent)):dict(bytes=p.stat().st_size,
                           sha256=sha(p.read_bytes())) for p in files})
    (destination/"RESULTS.json").write_text(json.dumps(output,indent=2)+"\n",encoding="utf-8")
    return output

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    if args.output.exists() and any(args.output.iterdir()):
        parser.error("output directory must be new or empty; preserve previous runs")
    run(args.output)
