"""Exact finite checks of the frozen Chowla Gram-lattice probe (stdlib only)."""
import argparse
from itertools import combinations, product
import json
from math import gcd, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def determinant(matrix):
    """Bareiss elimination with exact integer division and row pivoting."""
    a = [list(row) for row in matrix]
    n = len(a)
    require(n > 0 and all(len(row) == n for row in a), "square matrix")
    sign, previous = 1, 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[k][k] * a[i][j] - a[i][k] * a[k][j]
                require(numerator % previous == 0, "exact Bareiss division")
                a[i][j] = numerator // previous
        previous = a[k][k]
        for i in range(k + 1, n):
            a[i][k] = 0
    return sign * a[-1][-1]


def determinant_leibniz(a):
    """Small independent determinant for checking the elimination routine."""
    from itertools import permutations
    total = 0
    for p in permutations(range(len(a))):
        inversions = sum(p[i] > p[j] for i in range(len(p))
                         for j in range(i + 1, len(p)))
        total += (-1) ** inversions * prod(a[i][p[i]] for i in range(len(p)))
    return total


def gram(b):
    return [[sum(row[i] * row[j] for row in b) for j in range(len(b[0]))]
            for i in range(len(b[0]))]


def maximal_minor_gcd(b):
    k = len(b[0])
    value = 0
    for rows in combinations(b, k):
        value = gcd(value, abs(determinant(rows)))
    return value


def kronecker(a, b):
    return [[x * y for x in ar for y in br] for ar in a for br in b]


def liouville_sieve(limit):
    spf = [0] * (limit + 1)
    values = [1] * (limit + 1)
    for p in range(2, limit + 1):
        if not spf[p]:
            for n in range(p, limit + 1, p):
                if not spf[n]:
                    spf[n] = p
        values[p] = -values[p // spf[p]]
    return values


def liouville_trial(n):
    sign, p = 1, 2
    while p * p <= n:
        while n % p == 0:
            sign = -sign
            n //= p
        p += 1
    return -sign if n > 1 else sign


def sign_column_checks():
    checked, ranks = 0, {1: 0, 2: 0}
    for x in range(2, 7):
        for u in product((-1, 1), repeat=x):
            for v in product((-1, 1), repeat=x):
                b = list(zip(u, v))
                s = sum(a * c for a, c in b)
                positive = sum(a == c for a, c in b)
                negative = x - positive
                g = gram(b)
                require(g == [[x, s], [s, x]], "Gram identity")
                require(determinant(g) == 4 * positive * negative, "sign determinant")
                minor_gcd = maximal_minor_gcd(b)
                rank = 2 if minor_gcd else 1
                require(rank == (2 if positive and negative else 1), "rank")
                require(minor_gcd == (2 if rank == 2 else 0), "maximal minors")
                # In rank one the primitive sign column generates its saturation.
                require(gcd(*u) == 1, "primitive first column")
                ranks[rank] += 1
                checked += 1
    return {"pairs_checked": checked, "rank_counts": ranks,
            "rank_two_saturation_index": 2, "rank_one_saturation_index": 1}


def tensor_checks():
    cases = []
    bases = [([[1, 1], [1, -1]], (1, 2, 3), "square")]
    for tail in product((-1, 1), repeat=3):
        v = (1, *tail)
        if len(set(v)) > 1:
            bases.append((list(zip((1,) * 4, v)), (1, 2), "length_four"))
    for base, depths, label in bases:
        tensor = [[1]]
        base_det = determinant(gram(base))
        for m in range(1, max(depths) + 1):
            tensor = kronecker(tensor, base)
            if m not in depths:
                continue
            exponent = m * 2 ** (m - 1)
            actual_index = maximal_minor_gcd(tensor)
            actual_det = determinant(gram(tensor))
            require(actual_index == 2 ** exponent, "tensor saturation index")
            require(actual_det == base_det ** exponent, "tensor Gram determinant")
            left, right = [r[0] for r in tensor], [r[-1] for r in tensor]
            s = sum(r[0] * r[1] for r in base)
            require(sum(a * b for a, b in zip(left, right)) == s ** m,
                    "selected tensor columns retain powered correlation")
            cases.append({"base": label, "base_correlation_sum": s,
                          "depth": m, "shape": [len(tensor), len(tensor[0])],
                          "saturation_index": actual_index, "gram_determinant": actual_det})
    return cases


def controls():
    require(sum((-1) ** n for n in range(1, 17)) == 0, "alternating mean")
    require(sum((-1) ** n * (-1) ** (n + 1) for n in range(1, 17)) == -16,
            "alternating correlation")
    signs = [(u, v, u * v) for u, v in product((-1, 1), repeat=2)]
    for i, j in combinations(range(3), 2):
        require(sum(row[i] * row[j] for row in signs) == 0, "pairwise control")
    require(sum(prod(row) for row in signs) == 4, "triple control")
    adversaries = []
    for x in (4, 16, 256, 4096, 262144):
        for name, positive in (("balanced", x // 2), ("one_defect", x - 1)):
            negative = x - positive
            adversaries.append({"name": name, "X": x, "S": positive - negative,
                                "gram_determinant": 4 * positive * negative,
                                "saturation_index": 2})
    return {"alternating_and_pairwise_controls": "PASS", "adversaries": adversaries}


def run():
    for a in ([[0, 1], [1, 0]], [[1, 2], [2, 4]],
              [[2, -1, 3], [4, 0, 5], [7, 8, -2]],
              [[1, 2, 0, 1], [0, 0, 1, 3], [4, 1, 1, 2], [2, 1, 5, 0]]):
        require(determinant(a) == determinant_leibniz(a), "independent determinant")
    values = liouville_sieve(2 ** 18 + 2)
    for n in range(1, 4097):
        require(values[n] == liouville_trial(n), "trial division")
    for p in (2, 3, 5, 7, 11):
        for n in range(1, 1001):
            require(values[p * n] == -values[n], "prime multiplicativity")
    records, single, pair, triple = [], 0, 0, 0
    checkpoints = {2 ** j for j in range(4, 19)}
    for n in range(1, 2 ** 18 + 1):
        single += values[n]
        pair += values[n] * values[n + 1]
        triple += values[n] * values[n + 1] * values[n + 2]
        if n in checkpoints:
            positive = (n + triple) // 2
            negative = n - positive
            require(2 * positive - n == triple, "sign count parity")
            require(n * n - triple * triple == 4 * positive * negative, "data Gram")
            require(all(values[j] ** 2 == 1 for j in (n, n + 1, n + 2)), "diagonal control")
            records.append({"X": n, "single_sum": single, "pair_sum": pair,
                            "triple_sum": triple, "positive_products": positive,
                            "negative_products": negative,
                            "gram_determinant": n * n - triple * triple,
                            "rank": 2 if positive and negative else 1,
                            "saturation_index": 2 if positive and negative else 1})
    for row in records:
        if row["X"] <= 4096:
            direct = sum(prod(liouville_trial(n + h) for h in (0, 1, 2))
                         for n in range(1, row["X"] + 1))
            require(direct == row["triple_sum"], "independent triple prefix")
    return {"actual_liouville": records, "exhaustive_sign_columns": sign_column_checks(),
            "tensor_cases": tensor_checks(), "controls": controls(),
            "liouville_trial_limit": 4096,
            "scope": "Exact finite diagnostic; no asymptotic claim or RH instantiation."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="generate result fixture")
    args = parser.parse_args()
    result = json.loads(json.dumps(run()))
    path = HERE / "results.json"
    if args.write:
        path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
    else:
        require(result == json.loads(path.read_text(encoding="utf-8")), "committed fixture")
    print(json.dumps({"status": "PASS", "mode": "generate" if args.write else "compare",
                      "sign_pairs": result["exhaustive_sign_columns"]["pairs_checked"],
                      "tensor_cases": len(result["tensor_cases"]),
                      "largest_cutoff": result["actual_liouville"][-1]}, indent=2))
