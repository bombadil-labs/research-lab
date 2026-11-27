"""Exact finite check of the historical scalar composition, not CA dynamics."""

from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
INPUTS = tuple(product((0, 1), repeat=4))


def bit(mask, *inputs):
    index = 0
    for value in inputs:
        index = 2 * index + value
    return (mask >> index) & 1


def scalar_image(left, right):
    return sum(
        bit(right, bit(right, a, b), bit(left, c, d)) << i
        for i, (a, b, c, d) in enumerate(INPUTS)
    )


def anf(mask):
    coefficients = [(mask >> i) & 1 for i in range(16)]
    for variable in range(4):
        for i in range(16):
            if i & (1 << variable):
                coefficients[i] ^= coefficients[i ^ (1 << variable)]
    return coefficients


def degree(mask):
    # The zero polynomial is grouped with constants for this count.
    return max((i.bit_count() for i, c in enumerate(anf(mask)) if c), default=0)


def digest_masks(masks):
    data = json.dumps(sorted(masks), separators=(",", ":")).encode("ascii")
    return sha256(data).hexdigest()


def calculate():
    blocks = {scalar_image(left, right) for left, right in product(range(16), repeat=2)}
    embedded = {
        sum(
            bit(rule, *(x for j, x in enumerate(xs) if j != omitted)) << i
            for i, xs in enumerate(INPUTS)
        )
        for omitted in range(4)
        for rule in range(256)
    }

    # An independent definition scans every four-input function for an
    # irrelevant input; it does not construct any three-input embedding.
    irrelevant_input_masks = {
        mask for mask in range(65536)
        if any(
            all(((mask >> i) & 1) == ((mask >> (i ^ (1 << j))) & 1)
                for i in range(16))
            for j in range(4)
        )
    }
    assert embedded == irrelevant_input_masks
    assert len(embedded) == 4 * 256 - 6 * 16 + 4 * 4 - 2  # inclusion-exclusion

    # Invert the Boolean Mobius transform by evaluating every returned ANF.
    for mask in blocks:
        coefficients = anf(mask)
        for i in range(16):
            reconstructed = sum(c for j, c in enumerate(coefficients) if j & i == j) % 2
            assert reconstructed == ((mask >> i) & 1)

    intersection = blocks & embedded
    witness = scalar_image(0, 1)  # left=0, right=NOR under index 2*a+b
    witness_rows = [[a, b, c, d, (witness >> i) & 1]
                    for i, (a, b, c, d) in enumerate(INPUTS)]
    assert all(value == (a | b) for a, b, c, d, value in witness_rows)
    assert [i for i, c in enumerate(anf(witness)) if c] == [4, 8, 12]
    assert witness in intersection and degree(witness) == 2

    result = {
        "scope": "f_R(f_R(a,b),f_L(c,d)); scalar truth tables only",
        "component_pairs": 256,
        "image_size": len(blocks),
        "image_degree_counts": dict(sorted(Counter(map(degree, blocks)).items())),
        "eca_union_size": len(embedded),
        "intersection_size": len(intersection),
        "intersection_degree_counts": dict(sorted(Counter(map(degree, intersection)).items())),
        "nonlinear_intersection_size": sum(degree(mask) > 1 for mask in intersection),
        "image_masks": sorted(blocks),
        "intersection_masks": sorted(intersection),
        "eca_union_sha256": digest_masks(embedded),
        "witness": {
            "left_mask": 0, "right_mask": 1, "effective_mask": witness,
            "function": "a OR b", "anf": "a XOR b XOR (a AND b)",
            "truth_table_columns": ["a", "b", "c", "d", "output"],
            "truth_table": witness_rows,
        },
        "controls": {
            "eca_union_equals_direct_irrelevance_scan": True,
            "eca_union_equals_inclusion_exclusion": True,
            "all_image_anf_tables_reconstructed": True,
            "witness_equals_or_on_all_16_inputs": True,
        },
    }
    assert (len(blocks), len(embedded), len(intersection)) == (149, 942, 59)
    assert result["nonlinear_intersection_size"] == 44
    return result


def serialized_result():
    return json.dumps(calculate(), indent=2, sort_keys=True) + "\n"


if __name__ == "__main__":
    actual = serialized_result()
    expected = (HERE / "expected.json").read_text(encoding="utf-8")
    if actual != expected:
        raise SystemExit("FAIL: enumeration differs from expected.json")
    manifest = json.loads((HERE / "SOURCE_MANIFEST.json").read_text(encoding="utf-8"))
    for source in manifest["sources"]:
        for artifact in source["included_artifacts"]:
            data = (HERE / artifact["path"]).read_bytes()
            if sha256(data).hexdigest() != artifact["sha256"]:
                raise SystemExit("FAIL: source artifact digest mismatch: " + artifact["path"])
    print("PASS: 256 pairs; 149 image functions; 942 ECA embeddings; 59 overlap, 44 nonlinear")
    print("PASS: direct irrelevance scan, inclusion-exclusion, ANF reconstruction, OR witness")
    print("PASS: expected result and included source artifact hashes")
    print("expected.json SHA256: " + sha256(actual.encode("utf-8")).hexdigest())
