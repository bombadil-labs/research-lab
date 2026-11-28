"""Exact finite controls for the three-point transfer note; standard library only."""
from fractions import Fraction
from functools import cache
from itertools import combinations, product
import json
from math import prod


def require(condition, message):
    if not condition:
        raise AssertionError(message)


@cache
def liouville(n):
    require(n >= 1, "Liouville input must be positive")
    sign, p = 1, 2
    while p * p <= n:
        while n % p == 0:
            n //= p
            sign = -sign
        p += 1
    return -sign if n > 1 else sign


def triple(n, shift):
    return prod(liouville(n + j * shift) for j in range(3))


def centered_sum(primes, q, cutoff):
    r = q * prod(primes)
    total = Fraction(0)
    for n in range(1, cutoff + 1):
        if n % q == 0:
            centered = prod(Fraction(n % p == 0) - Fraction(1, p)
                            for p in primes)
            total += liouville(r) * centered * triple(n, r)
    return total / cutoff


def omitted_subset_sum(primes, q, cutoff):
    # The expansion sign cancels lambda(z), since z has |omitted| prime factors.
    total = Fraction(0)
    d = prod(primes)
    for size in range(len(primes) + 1):
        for omitted in combinations(primes, size):
            z = prod(omitted)
            t = q * (d // z)
            total += Fraction(sum(triple(v, z)
                                  for v in range(1, cutoff // t + 1)),
                              cutoff * z)
    return total


def check_centered_expansion():
    cases = []
    inputs = list(product(((11,), (11, 31), (11, 31, 41)),
                          (1, 3, 7), (17, 64, 127)))
    # Exercise a nonempty full-divisibility term even for the largest tuple.
    inputs += [(primes, q, q * prod(primes) + 1)
               for primes, q in product(((11,), (11, 31), (11, 31, 41)), (1, 3, 7))]
    for primes, q, cutoff in inputs:
        direct = centered_sum(primes, q, cutoff)
        expanded = omitted_subset_sum(primes, q, cutoff)
        require(direct == expanded, f"centered expansion: {primes}, {q}, {cutoff}")
        cases.append({"primes": list(primes), "q": q, "cutoff": cutoff,
                      "exact_normalized_sum": str(direct)})
    return cases


def check_dilation():
    cases = mismatches_without_label = 0
    for r, m in product(range(1, 33), range(1, 65)):
        target = triple(m, 1)
        dilated = triple(r * m, r)
        require(liouville(r) * dilated == target, "corrected dilation")
        mismatches_without_label += dilated != target
        cases += 1
    require(mismatches_without_label > 0, "missing-label negative control")
    require(triple(1, 1) == 1 and triple(2, 2) == -1,
            "explicit r=2, m=1 missing-label control")
    return {"cases": cases, "mismatches_without_label": mismatches_without_label,
            "negative_control": {"r": 2, "m": 1, "target": 1,
                                 "without_label": -1}}


def check_twist():
    cases = 0
    for x, r in product(range(1, 65), range(1, 33)):
        y = x + 2 * r
        require(liouville(r) * liouville(x + r) == liouville(y * y - x * x),
                "difference-of-squares twist")
        cases += 1

    vertices = [3, 25, 87, 65]
    matrix = [[0] * 4 for _ in range(4)]
    twisted = [[0] * 4 for _ in range(4)]
    twists = []
    for i in range(4):
        j = (i + 1) % 4
        x, y = sorted((vertices[i], vertices[j]))
        sign = liouville((y - x) // 2) * liouville((x + y) // 2)
        twists.append(sign)
        matrix[i][j] = matrix[j][i] = sign
        twisted[i][j] = twisted[j][i] = sign * sign
    require(twists == [-1, -1, 1, -1], "Liouville cycle signs")
    require(prod(twists) == -1, "cycle twist is not a vertex gauge")
    squared = [[sum(matrix[i][k] * matrix[k][j] for k in range(4))
                for j in range(4)] for i in range(4)]
    require(squared == [[2 * (i == j) for j in range(4)] for i in range(4)],
            "signed cycle square equals twice the identity")
    require(all(sum(row) == 2 and sum(abs(x) for x in row) == 2
                for row in twisted), "twisted cycle has norm exactly two")
    return {"identity_cases": cases, "vertices": vertices, "twists": twists,
            "cycle_product": prod(twists), "base_norm_squared": 2,
            "twisted_norm": 2,
            "scope": "generic spectral control, not the source divisor graph"}


def check_singleton_centering():
    cases = []
    for p in (2, 3, 5, 7, 11, 13):
        bare = sum(Fraction(z == 0) - Fraction(1, p) for z in range(p)) / p
        twisted = sum((Fraction(z == 0) - Fraction(1, p)) * (2 * (z == 0) - 1)
                      for z in range(p)) / p
        require(bare == 0, "bare singleton is centered")
        require(twisted == Fraction(2 * (p - 1), p * p),
                "residue-dependent sign destroys singleton cancellation")
        cases.append({"p": p, "bare": str(bare), "twisted": str(twisted)})
    return cases


def main():
    print(json.dumps({"status": "passed", "centered_expansion": check_centered_expansion(),
                      "dilation": check_dilation(), "twist": check_twist(),
                      "singleton_centering": check_singleton_centering()},
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
