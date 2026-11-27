"""Exact checks of the imported timing example; Python standard library only."""

from fractions import Fraction as F
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def intervals(r, cycle=F(1)):
    if not F(5, 2) <= r <= 3 or cycle <= 0:
        raise ValueError("Require 5/2 <= r <= 3 and a positive cycle")
    short = cycle / (3 + 2 * r)
    return [short, short, short, r * short, r * short]


def onsets(durations):
    result, position = [], F(0)
    for duration in durations:
        result.append(position)
        position += duration
    return result


def align(candidate, prototype):
    # Fixed onset correspondence, one unrestricted common shift; no circular reassignment.
    shift = sum(b - a for a, b in zip(candidate, prototype)) / len(candidate)
    residuals = [a + shift - b for a, b in zip(candidate, prototype)]
    mse = sum(x * x for x in residuals) / len(residuals)
    return shift, residuals, mse


def preference(r, cycle=F(1)):
    actual = onsets(intervals(r, cycle))
    e4 = align(actual, onsets(intervals(F(5, 2), cycle)))[2]
    e12 = align(actual, onsets(intervals(F(3), cycle)))[2]
    return "4/4-associated" if e4 < e12 else "12/8-associated" if e12 < e4 else "tie"


def verify():
    manifest = json.loads((HERE / "SOURCE_MANIFEST.json").read_text(encoding="utf-8"))
    for key in ("original_work", "retrospective_index"):
        item = manifest[key]
        assert hashlib.sha256((HERE / item["copy"]).read_bytes()).hexdigest() == item["copy_sha256"]

    a = onsets(intervals(F(5, 2)))
    b = onsets(intervals(F(3)))
    assert a == [F(0), F(1, 8), F(1, 4), F(3, 8), F(11, 16)]
    assert b == [F(0), F(1, 9), F(2, 9), F(1, 3), F(2, 3)]
    shift, residuals, mse = align(b, a)
    assert shift == F(1, 48)
    assert residuals == [F(1, 48), F(1, 144), -F(1, 144), -F(1, 48), F(0)]
    assert mse == F(1, 72) ** 2

    crossing = F(93, 34)
    assert intervals(crossing)[0] == (F(1, 8) + F(1, 9)) / 2
    assert preference(crossing) == "tie"
    assert preference(crossing - F(1, 1000)) == "4/4-associated"
    assert preference(crossing + F(1, 1000)) == "12/8-associated"

    # Independent polynomial coefficients of onset positions in short duration s.
    coefficients = [F(0), F(1), F(2), F(3), F(3, 2)]
    mean = sum(coefficients) / 5
    assert mean == F(3, 2)
    assert sum((v - mean) ** 2 for v in coefficients) / 5 == 1

    ratios = [F(5, 2), F(8, 3), crossing - F(1, 1000), crossing,
              crossing + F(1, 1000), F(11, 4), F(3)]
    scales = [F(1, 3), F(1), F(2), F(7, 2)]
    for cycle in scales:
        for r in ratios:
            d = intervals(r, cycle)
            assert sum(d) == cycle
            assert d[0] == d[1] == d[2] < d[3] == d[4]
            assert onsets(d) == [cycle * x for x in onsets(intervals(r))]
            s = d[0]
            for endpoint in (F(5, 2), F(3)):
                target = onsets(intervals(endpoint, cycle))
                alpha, errors, value = align(onsets(d), target)
                assert sum(errors) == 0
                assert value == (s - intervals(endpoint, cycle)[0]) ** 2
                # Check the minimizer through the exact quadratic offset identity.
                for offset in (-cycle, -cycle / 7, cycle / 7, cycle):
                    alternative = sum((x + offset) ** 2 for x in errors) / 5
                    assert alternative == value + offset ** 2 > value
                assert value == cycle ** 2 * align(onsets(intervals(r)), onsets(intervals(endpoint)))[2]
            assert preference(r, cycle) == preference(r)

    for r, cycle in ((F(2), F(1)), (F(4), F(1)), (F(3), F(0)), (F(3), -F(1))):
        try:
            intervals(r, cycle)
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid domain accepted")

    return {
        "evidence_class": "exact rational checks plus written elementary derivation",
        "normalized_endpoints": {"4/4-associated": list(map(str, a)), "12/8-associated": list(map(str, b))},
        "ordinal_word": "SSSLL",
        "equal_error_ratio": str(crossing),
        "equal_error_short_duration_over_cycle": "17/144",
        "endpoint_alignment": {"shift_over_cycle": str(shift), "residuals_over_cycle": list(map(str, residuals)), "mse_over_cycle_squared": str(mse), "rms_over_cycle": "1/72"},
        "checked_ratios": list(map(str, ratios)),
        "checked_cycle_durations": list(map(str, scales)),
        "checks": ["source excerpt hashes", "endpoint cumulative sums", "ordinal inequalities and cycle conservation", "equal-error crossing and both sides", "fixed-correspondence phase minimum", "MSE equals squared short-duration difference", "positive time rescaling", "invalid input rejection"],
        "perceptual_experiment_performed": False,
        "novelty_assessed": False
    }


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O: assertions are the verification checks.")
    result = verify()
    expected = json.loads((HERE / "expected.json").read_text(encoding="utf-8"))
    assert result == expected, "Computed result differs from the recorded reference"
    print(json.dumps(result, indent=2, sort_keys=True))
