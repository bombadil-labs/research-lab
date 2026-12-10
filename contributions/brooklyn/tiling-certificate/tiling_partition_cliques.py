"""Partition-independent shell coverage by exact transversal cliques.

Local research only. Checks 255 shells, never a full Fourier signature,
LP or enumeration of A. An uncovered shell means this argument is silent.
"""
from itertools import combinations, product
from math import gcd
from pathlib import Path
import hashlib
import json

PRIMES = (41, 43, 47, 53)
H = tuple(p**3 for p in PRIMES)
D1, D2, D3 = 2173, 1505, 47
# Fiber coordinates are singleton transversals; intervals are half-open.
BOXES = (
    ("Q1", 0, ((0, 1), (D3, H[1]), (0, D1), (0, H[3]))),
    ("Q2", 1, ((0, D2), (0, 1), (D1, H[2]), (0, H[3]))),
    ("Q3", 2, ((D2, H[0]), (0, D3), (0, 1), (0, H[3]))),
    ("Q4 lower", 3, ((0, D2), (0, D3), (0, D1), (0, 1))),
    ("Q4 upper", 3, ((D2, H[0]), (D3, H[1]), (D1, H[2]), (0, 1))),
)


def capacity(p, length, valuation):
    """Maximum pairwise exact-valuation clique in one integer interval."""
    step = p**valuation
    return min(p, (length + step - 1) // step)


def witness(beta, fiber, intervals):
    active = [j for j in range(4) if j != fiber and beta[j] < 4]
    if not active:
        assert beta[fiber] < 4  # Only the excluded origin could fail this.
        return "one long fiber", 1
    size = PRIMES[fiber] + 1
    if any(capacity(PRIMES[j], intervals[j][1] - intervals[j][0], beta[j] - 1) < size
           for j in active):
        return None
    points = [tuple(lo + r * PRIMES[j]**(beta[j] - 1) if j in active else lo
                    for j, (lo, hi) in enumerate(intervals)) for r in range(size)]
    assert all(all(lo <= y < hi for y, (lo, hi) in zip(point, intervals)) for point in points)
    for x, y in combinations(points, 2):
        for j, p in enumerate(PRIMES):
            if j != fiber:
                assert gcd(p * (x[j] - y[j]), p**4) == p**beta[j]
    # Pigeonhole gives two points with the same of p_i block colors.
    # Their whole long fibers supply any requested positive beta_i.
    p = PRIMES[fiber]
    delta_t = 0 if beta[fiber] == 4 else p**(beta[fiber] - 1)
    assert 0 <= delta_t < p**3
    assert gcd(p * delta_t, p**4) == p**beta[fiber]
    return "same-color diagonal clique", size


def main():
    coverage, uncovered, counts = [], [], {}
    for beta in product(range(1, 5), repeat=4):
        if beta == (4, 4, 4, 4):
            continue
        witnesses = []
        for name, fiber, intervals in BOXES:
            result = witness(beta, fiber, intervals)
            if result:
                witnesses.append({"box": name, "kind": result[0], "size": result[1]})
        if witnesses:
            coverage.append({"beta": beta, "witnesses": witnesses})
            first = witnesses[0]["box"]
            counts[first] = counts.get(first, 0) + 1
        else:
            uncovered.append(beta)
    expected = list(product((1, 2, 3), range(1, 5), (3,), range(1, 5)))
    assert uncovered == expected
    assert len(coverage) == 207 and len(uncovered) == 48
    # Q4 cannot improve this even across its two boxes: every transverse
    # exact-valuation clique has at most p_j < p4 possible next digits.
    assert max(PRIMES[:3]) < PRIMES[3]
    capacities = [{"box": name, "fiber": fiber + 1,
                   "transverse_capacities_beta_1_2_3": {
                       str(j + 1): [capacity(PRIMES[j], hi - lo, k) for k in range(3)]
                       for j, (lo, hi) in enumerate(intervals) if j != fiber}}
                  for name, fiber, intervals in BOXES]
    report = {"status": "207 shells forced for every partition by clique argument; 48 unresolved",
              "scope": "Frozen primes and Ui; does not assert unresolved shells can be absent. Equal block sizes are not needed for the forced coverage.",
              "primes": PRIMES, "thresholds": [D1, D2, D3],
              "covered": coverage, "uncovered": uncovered,
              "first_witness_counts": counts, "capacities": capacities,
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    Path(__file__).with_name("tiling-partition-clique-result.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k not in ("covered", "uncovered")}))


if __name__ == "__main__":
    main()
