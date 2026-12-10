"""Independent checks of the frozen symbolic tile and one nonzero trace.

The witness calculation imports no candidate builder or interval/trace API.
It uses independently constructed residue histograms and collision sums.
Other checks compare independent expectations with the implementation APIs.
Run using the existing groovy-py311 Python environment (NumPy available).
"""
import hashlib
import importlib.util
import json
from itertools import product
from math import prod
from pathlib import Path
import platform
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent


def independent_witness():
    """No import or call to tiling_symbolic_trace or its candidate builder."""
    primes = (41, 43, 47)
    h = tuple(p ** 3 for p in primes)
    components = (((0, 1505), (0, 47), (0, 2173)),
                  ((1505, h[0]), (47, h[1]), (2173, h[2])))
    sizes = [prod(b - a for a, b in bounds) for bounds in components]
    assert sum(sizes) % 53 == 0
    block = sum(sizes) // 53

    def prefix_boxes(bounds, rank):
        if rank == 0:
            return []
        if rank == prod(b - a for a, b in bounds):
            return [bounds]
        answer, head = [], []
        for i, (lo, _) in enumerate(bounds):
            stride = prod(b - a for a, b in bounds[i + 1:])
            digit, rank = divmod(rank, stride)
            if digit:
                answer.append(tuple(head) + ((lo, lo + digit),) + bounds[i + 1:])
            head.append((lo + digit, lo + digit + 1))
            if not rank:
                break
        return answer

    def box_histogram(bounds):
        counts = []
        for p, (lo, hi) in zip(primes, bounds):
            counts.append(np.array([(hi - 1 - r) // p - (lo - 1 - r) // p
                                    for r in range(p)], dtype=np.int64))
        return (counts[0][:, None, None] * counts[1][None, :, None]
                * counts[2][None, None, :])

    def primitive_energy(histogram):
        # For three distinct primes, expand each c_p(z)=p*[p|z]-1.
        # Collision sums use Python integers; squaring in int64 would overflow.
        answer = 0
        for mask in range(8):
            axes = tuple(i for i in range(3) if not (mask >> i & 1))
            marginal = histogram.sum(axis=axes) if axes else histogram
            collision = sum(int(v) ** 2 for v in np.asarray(marginal).flat)
            weight = prod(primes[i] for i in range(3) if mask >> i & 1)
            answer += (-1) ** (3 - mask.bit_count()) * weight * collision
        assert answer >= 0
        return answer

    # All histogram entries and sums are at most |Q4|, well inside int64.
    assert sum(sizes) < np.iinfo(np.int64).max
    whole = np.zeros(primes, dtype=np.int64)
    energies = []
    for j in range(53):
        histogram = np.zeros(primes, dtype=np.int64)
        offset = 0
        for bounds, size in zip(components, sizes):
            begin = max(j * block - offset, 0)
            end = min((j + 1) * block - offset, size)
            if begin < end:
                for box in prefix_boxes(bounds, end):
                    histogram += box_histogram(box)
                for box in prefix_boxes(bounds, begin):
                    histogram -= box_histogram(box)
            offset += size
        assert histogram.min() >= 0 and int(histogram.sum()) == block
        energies.append(primitive_energy(histogram))
        whole += histogram
    assert int(whole.sum()) == sum(sizes)
    reduced = 53 * sum(energies) - primitive_energy(whole)
    # The long fourth fiber contributes 53^6 to squared amplitude.
    # Primitive p_i^2 frequencies repeat each primitive p_i frequency p_i times.
    multiplier = 53 ** 6 * prod(primes)
    trace = multiplier * reduced
    assert reduced == 29445930694
    assert multiplier == 1836561127510069
    assert trace == 54079251675955988561157886
    return {"exponents": [2, 2, 2, 1], "order": 41 ** 2 * 43 ** 2 * 47 ** 2 * 53,
            "blocks": 53, "histogram_shape": list(primes),
            "Q4_size": sum(sizes), "block_size": block,
            "reduced_primitive_trace": reduced, "multiplier": multiplier,
            "trace": trace, "uses_candidate_implementation": False}


def implementation_checks(module):
    # Fixed expectations previously computed from direct cyclic point histograms.
    boxes = (((0, 0, 3), (2, 0, 2)), ((1, 3, 5), (4, 2, 4)))
    expected = {1: 100, 2: 4, 3: 56, 4: 8, 6: 152, 8: 48,
                9: 78, 12: 16, 18: 78, 24: 96, 36: 12, 72: 72}
    for a, b in product(range(4), range(3)):
        trace = sum(module.local_data(2, x[0], y[0])[0][a]
                    * module.local_data(3, x[1], y[1])[0][b]
                    for x in boxes for y in boxes)
        assert trace == expected[2 ** a * 3 ** b]

    def expand(parts):
        return [point for box in parts
                for point in product(*(range(a, b) for a, b in box))]

    assert expand(module.lex_slice(((2, 5), (-1, 3)), 3, 10)) == [
        (2, 2), (3, -1), (3, 0), (3, 1), (3, 2), (4, -1), (4, 0)]
    miniature = (module.lex_slice(((0, 2), (0, 3), (0, 2)), 10, 12)
                 + module.lex_slice(((2, 4), (3, 5), (2, 6)), 0, 3))
    assert expand(miniature) == [(1, 2, 0), (1, 2, 1), (2, 3, 2), (2, 3, 3), (2, 3, 4)]

    primes = (41, 43, 47, 53)
    h = tuple(p ** 3 for p in primes)
    # Independent rank-to-point specification from the source's Q_i conditions.
    parts = [[((0, 1), (47, h[1]), (0, 2173), (0, h[3]))],
             [((0, 1505), (0, 1), (2173, h[2]), (0, h[3]))],
             [((1505, h[0]), (0, 47), (0, 1), (0, h[3]))],
             [((0, 1505), (0, 47), (0, 2173), (0, 1)),
              ((1505, h[0]), (47, h[1]), (2173, h[2]), (0, 1))]]
    _, real_boxes, _ = module.frozen_boxes()

    def select(components, rank):
        for bounds in components:
            size = prod(b - a for a, b in bounds)
            if rank >= size:
                rank -= size
                continue
            point = []
            for i, (lo, _) in enumerate(bounds):
                digit, rank = divmod(rank, prod(b - a for a, b in bounds[i + 1:]))
                point.append(lo + digit)
            return point
        raise AssertionError("rank outside components")

    def contains(box, point):
        for p, period, (r, lo, hi), z in zip(primes, h, box, point):
            if (z - r) % p:
                return False
            t = ((z - r) // p) % period
            if not lo <= t < hi:
                return False
        return True

    checked = 0
    for i, components in enumerate(parts):
        total = sum(prod(b - a for a, b in bounds) for bounds in components)
        assert total % primes[i] == 0
        block = total // primes[i]
        for j in range(1, primes[i] + 1):
            for rank in ((j - 1) * block, (j - 1) * block + block // 2, j * block - 1):
                y = select(components, rank)
                for t in (0, h[i] - 1):
                    point = [p * value for p, value in zip(primes, y)]
                    point[i] += j + primes[i] * t
                    point[3] -= 1
                    assert sum(contains(box, point) for box in real_boxes) == 1
                    checked += 1
    assert checked == 1104
    return {"wrapped_trace_orders": len(expected), "lex_boundary_controls": 2,
            "equal_blocks": sum(primes), "rank_point_memberships": checked}, real_boxes


def main():
    witness = independent_witness()  # Runs before importing the implementation.
    source = HERE / "tiling_symbolic_trace.py"
    spec = importlib.util.spec_from_file_location("reviewed_symbolic_trace", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    checks, boxes = implementation_checks(module)
    receipt_path = HERE / "tiling-symbolic-trace-result.json"
    receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    source_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    assert receipt["script_sha256"] == source_hash
    assert receipt["boxes"] == json.loads(json.dumps(boxes))
    saved = next(v for v in receipt["signature"] if v["exponents"] == witness["exponents"])
    assert saved["order"] == witness["order"] and saved["trace"] == witness["trace"]
    assert sum(v["trace"] for v in receipt["signature"]) == receipt["M"] * receipt["volume"]
    assert receipt["zero_count"] == sum(v["trace"] == 0 for v in receipt["signature"])
    output = {"status": "PASS; independent witness and frozen-box checks; no LP",
              "witness": witness, "checks": checks, "saved_parseval_verified": True,
              "source_sha256": source_hash,
              "source_result_sha256": hashlib.sha256(receipt_path.read_bytes()).hexdigest(),
              "qa_script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "python": platform.python_version(), "numpy": np.__version__}
    target = HERE / "tiling-symbolic-qa-result.json"
    target.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
