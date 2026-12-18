"""Exact obstruction for one frozen tiling candidate; standard library only.

The input traces are sums of |Ahat|^2 over characters of exact order q.
Their normalized Ramanujan inverse is the unit-averaged difference count
h_beta = M^-1 sum_alpha trace_alpha R(alpha,beta).  No points of the
large set or ambient group are enumerated.  See the accompanying proof for
why positive h_beta forces a nonnegative normalized complement to vanish
on that gcd shell.  This checker does not prove a family-wide obstruction.
"""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from math import gcd, prod
from pathlib import Path
import json
import time

PRIMES = (41, 43, 47, 53)
EXPONENTS = tuple(product(range(5), repeat=4))
INDEX = {a: i for i, a in enumerate(EXPONENTS)}
N = prod(PRIMES)
M = N**4
ORIGIN = (4, 4, 4, 4)
TARGET = (1, 1, 1, 1)
SIGNATURE_SHA256 = "98d859248d646c91657e877ef9fc004d5e36922cb46fe3ed6a49b1b65a74ebe2"


def normalized_ramanujan(p, alpha, beta):
    if alpha <= beta:
        return Q(1)
    if alpha == beta + 1:
        return Q(-1, p - 1)
    return Q(0)


def phi_prime_power(p, exponent):
    return 1 if exponent == 0 else (p - 1) * p**(exponent - 1)


def ramanujan_prime_power(p, exponent, x):
    # Difference of two full character sums, each evaluated by orthogonality.
    if exponent == 0:
        return 1
    return (p**exponent * (x % p**exponent == 0)
            - p**(exponent - 1) * (x % p**(exponent - 1) == 0))


def validate_signature(data):
    assert data["primes"] == list(PRIMES)
    assert data["N"] == N and data["M"] == M and data["volume"] == N**3
    records = data["signature"]
    assert len(records) == 625
    for exponents, record in zip(EXPONENTS, records):
        assert record["exponents"] == list(exponents)
        assert record["order"] == prod(p**a for p, a in zip(PRIMES, exponents))
        assert type(record["trace"]) is int and record["trace"] >= 0
        assert type(record["zero"]) is bool
        assert record["zero"] == (record["trace"] == 0)
    traces = [record["trace"] for record in records]
    assert traces[0] == N**6 and sum(traces) == M * N**3
    assert sum(t == 0 for t in traces) == data["zero_count"] == 439
    assert data["parseval_verified"] is True
    return traces


def inverse_shell_average(traces):
    """Transpose tensor contraction, followed by the Fourier inverse factor."""
    values = list(traces)
    for axis, p in enumerate(PRIMES):
        output = [Q(0)] * 625
        for i, beta in enumerate(EXPONENTS):
            for alpha in range(5):
                source = beta[:axis] + (alpha,) + beta[axis + 1:]
                output[i] += normalized_ramanujan(p, alpha, beta[axis]) * values[INDEX[source]]
        values = output
    return [value / M for value in values]


def support_and_identity(traces, averages):
    assert len(averages) == 625 and all(h >= 0 for h in averages)
    assert averages[INDEX[ORIGIN]] == N**3
    shell_sizes = [prod(phi_prime_power(p, 4 - b) for p, b in zip(PRIMES, beta))
                   for beta in EXPONENTS]
    assert sum(h * size for h, size in zip(averages, shell_sizes)) == N**6
    support = [beta for beta in EXPONENTS if min(beta) >= 1 and beta != ORIGIN]
    assert len(support) == 255
    assert all(averages[INDEX[beta]] > 0 for beta in support)
    proper = [alpha for alpha in product((0, 1), repeat=4) if alpha not in ((0, 0, 0, 0), TARGET)]
    assert len(proper) == 14 and all(traces[INDEX[alpha]] > 0 for alpha in proper)
    assert traces[INDEX[TARGET]] == 0
    # Expand the indicator identity at every shell; integrating against y
    # gives N*y(all beta>=1) = 1 + prod(p-1)*g_1111 when proper g vanish.
    for beta in EXPONENTS:
        expanded = sum(prod((p - 1) * normalized_ramanujan(p, 1, b) if a else Q(1)
                            for p, a, b in zip(PRIMES, alpha, beta))
                       for alpha in product((0, 1), repeat=4))
        assert expanded == N * (min(beta) >= 1)
    assert prod(p - 1 for p in PRIMES) > 0
    return support, proper


def controls():
    for p in (2, 3, 5):
        for alpha, beta in product(range(5), repeat=2):
            actual = Q(ramanujan_prime_power(p, alpha, p**beta), phi_prime_power(p, alpha))
            assert actual == normalized_ramanujan(p, alpha, beta)
    # Independent small non-symmetric set: direct differences and shell means.
    p, exponent, points = 3, 2, (0, 1, 3)
    modulus = p**exponent
    traces = [sum(ramanujan_prime_power(p, a, x - y) for x in points for y in points)
              for a in range(exponent + 1)]
    for beta in range(exponent + 1):
        shell = [x for x in range(modulus) if gcd(x, modulus) == p**beta]
        direct = Q(sum((x - y) % modulus in shell for x in points for y in points), len(shell))
        inverse = sum(traces[a] * normalized_ramanujan(p, a, beta) for a in range(exponent + 1)) / modulus
        assert direct == inverse


def expect_rejection(check):
    try:
        check()
    except AssertionError:
        return
    raise AssertionError("Deliberately corrupted control was accepted")


def main():
    started = time.perf_counter()
    source = Path(__file__).with_name("tiling-symbolic-trace-result.json")
    raw = source.read_bytes()
    assert sha256(raw).hexdigest() == SIGNATURE_SHA256, "Frozen signature bytes changed"
    data = json.loads(raw)
    traces = validate_signature(data)
    controls()
    averages = inverse_shell_average(traces)
    support, proper = support_and_identity(traces, averages)
    corrupt = json.loads(raw)
    corrupt["signature"][0]["trace"] += 1
    expect_rejection(lambda: validate_signature(corrupt))
    corrupt_averages = list(averages)
    corrupt_averages[INDEX[(1, 1, 1, 1)]] = Q(0)
    expect_rejection(lambda: support_and_identity(traces, corrupt_averages))
    corrupt_traces = list(traces)
    corrupt_traces[INDEX[(1, 0, 0, 0)]] = 0
    expect_rejection(lambda: support_and_identity(corrupt_traces, averages))
    report = {
        "status": "exact fixed-candidate obstruction verified",
        "scope": "This certified frozen A and gcd-shell complements only; not a family-wide theorem or a general answer to the open problem.",
        "signature_sha256": SIGNATURE_SHA256,
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "primes": PRIMES, "N": N, "M": M,
        "shells": 625, "positive_difference_shells": sum(h > 0 for h in averages),
        "zero_difference_shells": sum(h == 0 for h in averages),
        "forced_zero_mass_shells": [{"beta": beta, "difference_average": str(averages[INDEX[beta]])} for beta in support],
        "proper_squarefree_forced_fourier_zeros": [{"alpha": alpha, "A_trace": traces[INDEX[alpha]]} for alpha in proper],
        "identity": "N * y(all beta >= 1) = 1 + product(p-1) * g_1111",
        "origin_mass": str(Q(1, N)), "target_exponents": TARGET,
        "target_order": N, "exact_target_value": "0",
        "normalized_ramanujan_controls": 75, "direct_small_set_control": True,
        "deliberate_corruption_rejections": 3,
        "elapsed_seconds": time.perf_counter() - started,
    }
    Path(__file__).with_name("tiling-obstruction-result.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k not in ("forced_zero_mass_shells", "proper_squarefree_forced_fourier_zeros")}))


if __name__ == "__main__":
    main()
