"""Exact finite checks for the external persistent-axis example; Python stdlib only."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCES = ((F(0), F(0), F(0)), (F(1, 2), F(1, 3), F(1, 4)))


def summary(history):
    axes, signs = history
    return tuple(axes.count(a) for a in range(3)), tuple(
        sum(s for b, s in zip(axes, signs) if b == a) for a in range(3)
    )


def axis_weight(axes, eta):
    weight = F(1, 3)
    for a, b in zip(axes, axes[1:]):
        weight *= eta * (a == b) + (1 - eta) / 3
    return weight


def emission_product(history, source):
    axes, signs = history
    weight = F(1)
    for a, sign in zip(axes, signs):
        weight *= (1 + sign * source[a]) / 2
    return weight


def summary_likelihood(key, source):
    counts, signed_sums = key
    weight = F(1)
    for a in range(3):
        positives = (counts[a] + signed_sums[a]) // 2
        negatives = counts[a] - positives
        weight *= ((1 + source[a]) / 2) ** positives
        weight *= ((1 - source[a]) / 2) ** negatives
    return weight


def next_axis(last, eta):
    return tuple(eta * (a == last) + (1 - eta) / 3 for a in range(3))


def next_record(last, eta, source):
    return tuple(p * (1 + sign * source[a]) / 2
                 for a, p in enumerate(next_axis(last, eta)) for sign in (-1, 1))


def tv(p, q):
    return sum(abs(a - b) for a, b in zip(p, q)) / 2


def calculate():
    cases = []
    for length, eta in product((1, 2, 3), (F(0), F(1, 2), F(1))):
        groups = defaultdict(list)
        for axes in product(range(3), repeat=length):
            if axis_weight(axes, eta) == 0:
                continue
            for signs in product((-1, 1), repeat=length):
                history = (axes, signs)
                groups[summary(history)].append(history)

        max_radius = F(0)
        max_terminals = 0
        totals = [F(0)] * len(SOURCES)
        for key, histories in groups.items():
            terminals = sorted({h[0][-1] for h in histories})
            max_terminals = max(max_terminals, len(terminals))
            laws = [next_axis(a, eta) for a in terminals]
            center = tuple(sum(p[i] for p in laws) / len(laws) for i in range(3))
            radius = max(tv(p, center) for p in laws)
            assert radius == eta * (1 - F(1, len(terminals)))
            # Two-law TV triangle bound, or three-axis coordinate bound.
            lower_bound = (F(0) if len(laws) == 1 else
                           tv(laws[0], laws[1]) / 2 if len(laws) == 2 else 2 * eta / 3)
            assert radius == lower_bound
            max_radius = max(max_radius, radius)

            recovery_denominator = sum(axis_weight(h[0], eta) for h in histories)
            expected_recovery = [axis_weight(h[0], eta) / recovery_denominator for h in histories]
            for j, source in enumerate(SOURCES):
                probabilities = []
                repaired = {}
                for history in histories:
                    assert emission_product(history, source) == summary_likelihood(key, source)
                    probabilities.append(axis_weight(history[0], eta) * emission_product(history, source))
                    last = history[0][-1]
                    law = next_record(last, eta, source)
                    assert sum(law) == 1
                    extended_law = []
                    for a, sign in product(range(3), (-1, 1)):
                        extension = (history[0] + (a,), history[1] + (sign,))
                        probability = axis_weight(extension[0], eta) * emission_product(extension, source)
                        extended_law.append(probability / probabilities[-1])
                    assert tuple(extended_law) == law
                    assert last not in repaired or repaired[last] == law
                    repaired[last] = law
                mass = sum(probabilities)
                totals[j] += mass
                assert [p / mass for p in probabilities] == expected_recovery
        assert totals == [F(1)] * len(SOURCES)
        expected_radius = (F(0) if length == 1 or eta == 1 else
                           eta / 2 if length == 2 else 2 * eta / 3)
        assert max_radius == expected_radius
        cases.append({"length": length, "eta": str(eta),
                      "positive_histories": sum(map(len, groups.values())),
                      "summary_labels": len(groups), "max_terminal_axes": max_terminals,
                      "worst_history_radius": str(max_radius)})

    h1, h2 = ((0, 1), (1, 1)), ((1, 0), (1, 1))
    assert summary(h1) == summary(h2)
    p, q = next_axis(1, F(1, 2)), next_axis(0, F(1, 2))
    assert tv(p, q) == F(1, 2)
    h3, h4 = ((0, 0, 1), (1, 1, 1)), ((0, 1, 0), (1, 1, 1))
    assert summary(h3) == summary(h4)
    unequal_probability_ratios = [axis_weight(h3[0], F(1, 2)) * emission_product(h3, r)
                                 / (axis_weight(h4[0], F(1, 2)) * emission_product(h4, r))
                                 for r in SOURCES]
    assert unequal_probability_ratios == [F(4), F(4)]
    return {"evidence_class": "exact-finite-test", "source_parameters": [[str(v) for v in r] for r in SOURCES],
            "cases": cases, "checks": ["normalized full laws", "likelihood factorization",
            "parameter-independent within-summary recovery at the tested sources",
            "terminal-axis one-step repair", "minimax centers and matching lower bounds"],
            "witness": {"axes_a": [0, 1], "axes_b": [1, 0], "signs": [1, 1],
                        "next_axis_a": list(map(str, p)), "next_axis_b": list(map(str, q)), "TV": str(tv(p, q))},
            "same_summary_unequal_history_probability_ratio": "4"}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O: this verifier requires assertions.")
    result = calculate()
    assert result == json.loads((HERE / "expected.json").read_text(encoding="utf-8"))
    manifest = json.loads((HERE / "SOURCE_MANIFEST.json").read_text(encoding="utf-8"))
    for item in manifest["sources"]:
        actual = hashlib.sha256((HERE / item["included_path"]).read_bytes()).hexdigest()
        assert actual == item["included_sha256"], item["included_path"]
    print(json.dumps(result, indent=2) + "\nPASS: expected results and included source hashes agree.")
