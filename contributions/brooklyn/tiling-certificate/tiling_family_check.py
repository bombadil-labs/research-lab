"""Standard-library exact check of the fixed-parameter family obstruction.

Proof dependencies: source geometry proves207 clique and32 two-zero shells.
Four connector shells are also checked but not needed by the exact dual.
Dual sign convention: slack_beta = z*equality_rows - sum(lambda*R) - R_1111.
For a feasible y, slack*y = upper - sum(lambda*g) - g1111. Nonnegative
free-column slack, y and g therefore imply g1111 <= upper = 0.
"""
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from math import prod
from pathlib import Path
import json

PRIMES = (41, 43, 47, 53)
N = prod(PRIMES)
EXPONENTS = tuple(product(range(5), repeat=4))
ORIGIN = (4, 4, 4, 4)
TARGET = (1, 1, 1, 1)
PROPER = {a for a in product((0, 1), repeat=4) if 0 < sum(a) < 4}


def local(p, a, b):
    return Q(1) if a <= b else Q(-1, p - 1) if a == b + 1 else Q(0)


def row_value(alpha, beta):
    return prod(local(p, a, b) for p, a, b in zip(PRIMES, alpha, beta))


def coverage_controls():
    silent = {(a, b, 3, d) for a in (1, 2, 3) for b in range(1, 5) for d in range(1, 5)}
    # The earlier clique proof/checker supplies these207 forced H shells.
    clique = {b for b in EXPONENTS if min(b) >= 1 and b != ORIGIN and b not in silent}
    assert len(clique) == 207 and len(silent) == 48
    # Full transverse residue boxes support the diameter-two connector proof.
    intervals = (((47, 79507), (0, 2173), (0, 148877)),
                 ((0, 1505), (2173, 103823), (0, 148877)),
                 ((1505, 68921), (0, 47), (0, 148877)),
                 ((1505, 68921), (47, 79507), (2173, 103823)))
    connectors = set()
    for fiber, box in enumerate(intervals):
        transverse_primes = [p for i, p in enumerate(PRIMES) if i != fiber]
        assert all(hi - lo >= p >= 3 for (lo, hi), p in zip(box, transverse_primes))
        connectors.add(tuple(0 if i == fiber else 1 for i in range(4)))
    cases = [("12", 47, 2173, 101650, 41, 43, (1, 2, 3)),
             ("13", 43, 47, 79460, 47, 41, (1, 2)),
             ("23", 41, 1505, 67416, 43, 47, (1, 2, 3))]
    expected = [362973946731, 7708872972, 163835672, 6707888457,
                152437074, 191138553563, 4654904284, 112823572]
    margins, two_zero = [], set()
    for pair, p, low, high, c_low, c_high, exponents in cases:
        for b in exponents:
            m = p**(b - 1)
            ceil = lambda n, d: (n + d - 1) // d
            edges = low * (high // m - ceil(high, p * m))
            degree_low = ceil(high, m) - high // (p * m)
            degree_high = ceil(low, m) - low // (p * m)
            margin = c_low * c_high * edges - c_high * low * degree_low - c_low * high * degree_high
            assert margin > 0
            margins.append({"pair": pair, "exponent": b, "margin": margin})
            for c in range(1, 5):
                two_zero.add((0, 0, b, c) if pair == "12" else (0, b, 0, c) if pair == "13" else (b, 0, 0, c))
    assert [v["margin"] for v in margins] == expected
    assert len(connectors) == 4 and len(two_zero) == 32
    forced = clique | connectors | two_zero
    assert len(forced) == 243 and ORIGIN not in forced
    return forced, margins


def terms(records, allowed):
    result = {}
    for record in records:
        alpha = tuple(record["alpha"])
        assert alpha in allowed and alpha not in result and isinstance(record["value"], str)
        result[alpha] = Q(record["value"])
    return result


def check(data, forced):
    assert data["schema"] == 1 and data["primes"] == list(PRIMES)
    assert data["thresholds"] == [2173, 1505, 47] and data["target"] == list(TARGET)
    assert data["required_spatial_zeros"] == {"clique": 207, "two_zero": 32, "total": 239}
    multipliers = terms(data["fourier_nonnegative_multipliers"], set(EXPONENTS))
    assert all(value >= 0 for value in multipliers.values())
    equality = data["equality_multipliers"]
    proper = terms(equality["proper_squarefree"], PROPER)
    z_mass, z_origin = Q(equality["total_mass"]), Q(equality["origin_mass"])
    upper = z_mass + z_origin / N
    assert upper == Q(data["exact_upper_bound"]) == 0
    slack = {}
    for beta in EXPONENTS:
        value = z_mass + (z_origin if beta == ORIGIN else 0)
        value += sum(weight * row_value(alpha, beta) for alpha, weight in proper.items())
        value -= sum(weight * row_value(alpha, beta) for alpha, weight in multipliers.items())
        value -= row_value(TARGET, beta)
        slack[beta] = value
        if beta not in forced:
            assert value >= 0, (beta, value)
    # Exact attainable baseline; nontrivial binary shells are universally free.
    baseline = {b: prod(Q(p - 1, p) if v == 0 else Q(1, p) for p, v in zip(PRIMES, b))
                for b in product((0, 4), repeat=4)}
    assert sum(baseline.values()) == 1 and baseline[ORIGIN] == Q(1, N)
    assert not set(baseline).intersection(forced)
    fourier = {a: sum(mass * row_value(a, b) for b, mass in baseline.items()) for a in EXPONENTS}
    assert min(fourier.values()) >= 0 and all(fourier[a] == 0 for a in PROPER)
    assert fourier[TARGET] == 0
    return slack, len(multipliers), len(proper) + 2


def expect_rejection(action):
    try:
        action()
    except AssertionError:
        return
    raise AssertionError("Deliberately corrupted certificate accepted")


def main():
    here = Path(__file__).resolve().parent
    raw = (here / "tiling-family-certificate.json").read_bytes()
    data = json.loads(raw)
    proved, margins = coverage_controls()
    connectors = {tuple(0 if i == fiber else 1 for i in range(4)) for fiber in range(4)}
    forced = proved - connectors
    assert len(proved) == 243 and len(forced) == 239
    # Independent prime-power character-sum formula controls every local case.
    for p in (2, 3, 5):
        for a, b in product(range(5), repeat=2):
            phi = 1 if a == 0 else (p - 1) * p**(a - 1)
            count = 1 if a == 0 else p**a * (b >= a) - p**(a - 1) * (b >= a - 1)
            assert Q(count, phi) == local(p, a, b)
    slack, inequality_count, equality_count = check(data, forced)
    assert {b for b, value in slack.items() if value < 0} == forced
    bad = deepcopy(data)
    bad["fourier_nonnegative_multipliers"][0]["value"] = "-1"
    expect_rejection(lambda: check(bad, forced))
    bad = deepcopy(data)
    bad["equality_multipliers"]["total_mass"] = str(Q(bad["equality_multipliers"]["total_mass"]) + Q(1, N))
    expect_rejection(lambda: check(bad, forced))
    needed = next(b for b in sorted(forced) if slack[b] < 0)
    expect_rejection(lambda: check(data, forced - {needed}))
    result = {"status": "PASS; exact g1111=0 family relaxation certificate",
              "certificate_sha256": sha256(raw).hexdigest(),
              "checker_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "proved_forced_shells": 243, "required_forced_shells": 239,
              "prior_clique_shells": 207, "optional_connector_shells": 4,
              "new_two_zero_shells": 32, "edge_cover_margins": margins,
              "checked_slack_columns": 625, "free_columns": 386,
              "connector_slacks": [{"beta": b, "slack": str(slack[b])} for b in sorted(connectors)],
              "positive_free_slacks": sum(v > 0 for b, v in slack.items() if b not in forced),
              "nonnegative_fourier_multipliers": inequality_count,
              "equality_multipliers": equality_count, "exact_upper_bound": "0",
              "baseline_fourier_orders_checked": 625, "baseline_target_value": "0",
              "local_ramanujan_controls": 75, "deliberate_corruption_rejections": 3,
              "omitted_forced_shell_rejected": needed,
              "scope": "Frozen primes and thresholds; the written universal source-geometry proof is a dependency. No claim for other parameter choices."}
    (here / "tiling-family-check-result.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
