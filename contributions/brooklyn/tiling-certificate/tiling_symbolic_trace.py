"""Exact Ramanujan traces of the frozen lexicographic four-prime set tile.

Source construction: Kiss--Laba--Marshall--Somlai, arXiv:2507.11672v2,
specialized in tiling-four-prime-candidate.md. Root proposed the box-trace
method; codec_design_review checked its algebra; codec_engine implements it.
No elements of the large set are enumerated and no LP is attempted.
"""
from functools import lru_cache
from itertools import product
from math import prod
from pathlib import Path
import hashlib
import json
import platform
import time


def arcs(start, length, modulus):
    start %= modulus
    end = start + length
    return ((start, min(end, modulus)), (0, max(0, end - modulus)))


def congruent_pairs(a, b, c, d, shift, modulus):
    """Count x in [a,b), y in [c,d), x-y=shift modulo modulus."""
    qa, ra = divmod(b - a, modulus)
    qb, rb = divmod(d - c, modulus)
    overlap = sum(max(0, min(v, z) - max(u, w))
                  for u, v in arcs(a, ra, modulus)
                  for w, z in arcs(c + shift, rb, modulus))
    return modulus * qa * qb + qa * rb + qb * ra + overlap


@lru_cache(None)
def local_data(p, left, right):
    """Coordinate tuple (r,l,u) denotes r+p*[l,u), modulo p^4."""
    r, lo, hi = left
    s, low, high = right
    counts = [(hi - lo) * (high - low)]
    for beta in range(1, 5):
        counts.append(0 if (r - s) % p else congruent_pairs(
            lo, hi, low, high, -(r - s) // p, p ** (beta - 1)))
    values = (counts[0],) + tuple(p ** a * counts[a] - p ** (a - 1) * counts[a - 1]
                                  for a in range(1, 5))
    return values, counts[4]


def lex_slice(bounds, start, stop):
    """Disjoint boxes for the half-open lexicographic rank interval."""
    size = prod(hi - lo for lo, hi in bounds)
    assert 0 <= start <= stop <= size
    if start == stop:
        return []
    if start == 0 and stop == size:
        return [bounds]
    if len(bounds) == 1:
        lo, _ = bounds[0]
        return [((lo + start, lo + stop),)]
    lo, _ = bounds[0]
    stride = prod(hi - low for low, hi in bounds[1:])
    first, offset = divmod(start, stride)
    last, tail = divmod(stop, stride)
    if first == last:
        return [((lo + first, lo + first + 1),) + box
                for box in lex_slice(bounds[1:], offset, tail)]
    answer = []
    if offset:
        answer += [((lo + first, lo + first + 1),) + box
                   for box in lex_slice(bounds[1:], offset, stride)]
        first += 1
    if first < last:
        answer.append(((lo + first, lo + last),) + bounds[1:])
    if tail:
        answer += [((lo + last, lo + last + 1),) + box
                   for box in lex_slice(bounds[1:], 0, tail)]
    return answer


def frozen_boxes():
    primes = (41, 43, 47, 53)
    h = tuple(p ** 3 for p in primes)
    d1, d2, d3 = 2173, 1505, 47
    full = tuple((0, x) for x in h)
    parts = [
        [((0, 1), (d3, h[1]), (0, d1), full[3])],
        [((0, d2), (0, 1), (d1, h[2]), full[3])],
        [((d2, h[0]), (0, d3), (0, 1), full[3])],
        [((0, d2), (0, d3), (0, d1), (0, 1)),
         ((d2, h[0]), (d3, h[1]), (d1, h[2]), (0, 1))],
    ]
    boxes, report = [], []
    for i, components in enumerate(parts):
        sizes = [prod(b - a for a, b in component) for component in components]
        total = sum(sizes)
        assert total % primes[i] == 0
        block = total // primes[i]
        before = len(boxes)
        for j in range(1, primes[i] + 1):
            offset = 0
            block_volume = 0
            for component, size in zip(components, sizes):
                begin, end = max((j - 1) * block, offset), min(j * block, offset + size)
                if begin < end:
                    slices = lex_slice(component, begin - offset, end - offset)
                    for bounds in slices:
                        block_volume += prod(b - a for a, b in bounds)
                        coordinate = [(0, a, b) for a, b in bounds]
                        coordinate[i] = (j, 0, h[i])
                        r, a, b = coordinate[3]
                        coordinate[3] = (r - 1, a, b)  # A=A0-e4
                        boxes.append(tuple(coordinate))
                offset += size
            assert block_volume == block
        report.append({"family": i + 1, "Q_size": total, "block_size": block,
                       "boxes": len(boxes) - before, "volume": total * h[i]})
    return primes, boxes, report


def direct_ramanujan(p, alpha, z):
    if alpha == 0:
        return 1
    return (p ** alpha if z % (p ** alpha) == 0 else 0) - (
        p ** (alpha - 1) if z % (p ** (alpha - 1)) == 0 else 0)


def self_check():
    interval_cases = 0
    for m in range(1, 10):
        for a, c in product(range(-2, 3), repeat=2):
            for length, other in product(range(6), repeat=2):
                for shift in (-3, 0, 2):
                    actual = sum((x - y - shift) % m == 0
                                 for x in range(a, a + length) for y in range(c, c + other))
                    assert congruent_pairs(a, a + length, c, c + other, shift, m) == actual
                    interval_cases += 1
    slice_cases = 0
    for bounds in (((-1, 2), (2, 5)), ((0, 2), (0, 1), (-2, 1))):
        points = list(product(*(range(a, b) for a, b in bounds)))
        for a in range(len(points) + 1):
            for b in range(a, len(points) + 1):
                result = [point for box in lex_slice(bounds, a, b)
                          for point in product(*(range(lo, hi) for lo, hi in box))]
                assert result == points[a:b]
                slice_cases += 1
    local_cases = 0
    for p in (2, 3, 5):
        for left, right in product(((0, -1, 3), (1, 0, 2), (p, 1, 5), (-1, -2, 1)), repeat=2):
            values, _ = local_data(p, left, right)
            for alpha in range(5):
                direct = sum(direct_ramanujan(p, alpha, left[0] - right[0] + p * (x - y))
                             for x in range(left[1], left[2]) for y in range(right[1], right[2]))
                assert values[alpha] == direct
                local_cases += 1
    small_primes = (2, 3)
    small_boxes = (((0, 0, 2), (0, 0, 3)), ((1, 0, 1), (2, 0, 2)))
    points = [tuple(r + p * t for p, (r, _, _), t in zip(small_primes, box, ts))
              for box in small_boxes for ts in product(*(range(a, b) for _, a, b in box))]
    assert len(set(points)) == len(points)
    for alphas in product(range(5), repeat=2):
        direct = sum(prod(direct_ramanujan(p, a, x - y)
                          for p, a, x, y in zip(small_primes, alphas, left, right))
                     for left in points for right in points)
        symbolic = sum(prod(local_data(p, x, y)[0][a]
                            for p, a, x, y in zip(small_primes, alphas, left, right))
                       for left in small_boxes for right in small_boxes)
        assert direct == symbolic >= 0
    local_data.cache_clear()
    return {"interval_cases": interval_cases, "lex_slice_cases": slice_cases,
            "local_ramanujan_cases": local_cases, "two_prime_box_orders": 25}


def main():
    started = time.perf_counter()
    controls = self_check()
    primes, boxes, families = frozen_boxes()
    N = prod(primes)
    volume = sum(prod(b - a for _, a, b in box) for box in boxes)
    assert volume == N ** 3
    # Canonical unordered local keys halve cache storage; every factor is symmetric.
    def factors(left, right):
        result, overlap = [], 1
        for p, a, b in zip(primes, left, right):
            if a > b:
                a, b = b, a
            values, common = local_data(p, a, b)
            result.append(tuple((exponent, v) for exponent, v in enumerate(values) if v))
            overlap *= common
        return result, overlap
    work = 0
    pairs = []
    for i, left in enumerate(boxes):
        for j in range(i, len(boxes)):
            values, overlap = factors(left, boxes[j])
            if i != j:
                assert overlap == 0, (i, j, "overlapping boxes modulo prime powers")
            else:
                assert overlap == prod(b - a for _, a, b in left)
            terms = prod(len(v) for v in values)
            work += terms
            pairs.append((1 if i == j else 2, values))
    cost = {"boxes": len(boxes), "ordered_box_pairs": len(boxes) ** 2,
            "unordered_box_pairs": len(pairs), "naive_ordered_terms": 625 * len(boxes) ** 2,
            "nonzero_unordered_terms": work, "local_cache_entries": local_data.cache_info().currsize,
            "integer_multiplications_in_trace_loop": 7 * work}
    print(json.dumps({"preflight": cost, "controls": controls}), flush=True)
    assert work <= 30_000_000, "frozen run cost limit; stop before trace"
    trace = [0] * 625
    for multiplicity, values in pairs:
        for (a, va), (b, vb), (c, vc), (d, vd) in product(*values):
            trace[((a * 5 + b) * 5 + c) * 5 + d] += multiplicity * va * vb * vc * vd
    assert sum(trace) == N ** 4 * volume  # Parseval over every character of G.
    signature = []
    for index, alphas in enumerate(product(range(5), repeat=4)):
        value = trace[index]
        assert value >= 0
        if not any(alphas):
            assert value == volume ** 2
        elif all(a in (0, 2, 3, 4) for a in alphas):
            assert value == 0
        if all(a in (0, 1) for a in alphas):
            if all(a == 1 for a in alphas):
                assert value == 0
            else:
                amplitude = sum(row["volume"] for i, row in enumerate(families) if alphas[i] == 0)
                assert value == amplitude ** 2 * prod(p - 1 for p, a in zip(primes, alphas) if a)
        signature.append({"exponents": alphas, "order": prod(p ** a for p, a in zip(primes, alphas)),
                          "trace": value, "zero": value == 0})
    result = {"status": "exact frozen symbolic signature; no LP or new construction",
              "primes": primes, "N": N, "M": N ** 4, "volume": volume,
              "families": families, "controls": controls, "cost": cost,
              "parseval_verified": True,
              "zero_count": sum(v["zero"] for v in signature),
              "signature": signature, "boxes": boxes,
              "python": platform.python_version(), "elapsed_seconds": time.perf_counter() - started,
              "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    output = Path(__file__).with_name("tiling-symbolic-trace-result.json")
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"zero_count": result["zero_count"], "elapsed_seconds": result["elapsed_seconds"],
                      "result": str(output)}), flush=True)


if __name__ == "__main__":
    main()
