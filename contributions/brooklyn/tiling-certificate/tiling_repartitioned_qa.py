"""Independent saved-coloring and sparse-obstruction checks; no Flow import.

Ranks are lexicographic within each type. Low assignments split each
segment consecutively in receipt order. Unique old/new color differences
identify high-plane swaps. Short sides rule out internal Q1/Q2/Q3 edges;
Q4 colors are injective on high-k1 planes, with an unused color for its
low point. Distinct low-residue components cannot have all first-three
valuations2. Cross-family H differences require zero colors; three pool
separations and the forbidden Q4 projection union exclude all six pairs.
The fourth-coordinate separation rules out both valuation2 and equality,
so the resulting missing shells are3333 and3334.
"""
import copy
import hashlib
import json
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
FORBIDDEN = "(47<=r2<147 and r3<2173) or r1<100 or (1505<=r1<1545 and r2<47)"
KEYS = ("zero_forbidden_union", "types", "segments", "low_assignment",
        "high_count_per_color", "total_count_per_color")


def semantic_digest(data):
    raw = json.dumps({k: data[k] for k in KEYS}, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode()).hexdigest()


def verify(data):
    assert data["zero_forbidden_union"] == FORBIDDEN
    ts, ss, aa = data["types"], data["segments"], data["low_assignment"]
    assert len(ts) == 1194 and len(ss) == 1290
    starts = {100: 0, 1505: 100, 1545: 1505, 1681: 1545}
    rects = {(y, z) for y in ((0, 47), (47, 147), (147, 1849))
             for z in ((0, 2173), (2173, 2209))}
    for i, t in enumerate(ts):
        assert t["id"] == i
        first, stop, step = t["r1"]
        assert stop in starts and step == 53
        assert starts[stop] <= first < min(stop, starts[stop] + 53)
        assert (tuple(t["r2"]), tuple(t["r3"])) in rects
        assert t["count"] == len(range(*t["r1"])) * (t["r2"][1]-t["r2"][0]) * (t["r3"][1]-t["r3"][0])
        x, y, z = first, t["r2"][0], t["r3"][0]
        eps = [int(x < 1505), int(y < 47), int(z < 2173)]
        assert t["eps"] == eps
        bad = (47 <= y < 147 and z < 2173) or x < 100 or (1505 <= x < 1545 and y < 47)
        assert t["zero_allowed"] == (not bad)
        assert t["weight"] == (43-eps[1]) * (47-eps[2])
        colors = [(x + 1681*k) % 53 for k in range(eps[0], 41)]
        assert len(set(colors)) == len(colors) and t["colors"] == sorted(colors)
    for x in range(1681):
        found = [t for t in ts if x in range(*t["r1"])]
        assert len(found) == 6 and {(tuple(t["r2"]), tuple(t["r3"])) for t in found} == rects
    high, low = [0]*53, [0]*53
    by_type, by_segment = [[] for _ in ts], [[] for _ in ss]
    for sid, s in enumerate(ss):
        assert type(s["type"]) is int and 0 <= s["type"] < len(ts)
        by_type[s["type"]].append((sid, s))
    for t, parts in zip(ts, by_type):
        cursor = 0
        for _, s in parts:
            assert s["start"] == cursor and s["stop"] > cursor
            cursor = s["stop"]
            old, new = set(t["colors"]), set(s["colors"])
            assert s["colors"] == sorted(new) and len(old) == len(new)
            removed, added = old-new, new-old
            if s["operation"] == "unchanged":
                assert not removed and not added
            elif s["operation"] == "remove_zero":
                assert removed == {0} and len(added) == 1
            elif s["operation"] == "add_zero":
                assert added == {0} and len(removed) == 1
            else:
                raise AssertionError("Unknown operation")
            assert all(type(c) is int and 0 <= c < 53 for c in new)
            assert t["zero_allowed"] or 0 not in new
            for c in new:
                high[c] += (s["stop"]-s["start"]) * t["weight"]
        assert cursor == t["count"]
    for a in aa:
        sid, c, n = a["segment"], a["color"], a["count"]
        assert type(sid) is int and 0 <= sid < len(ss)
        assert type(c) is int and 0 <= c < 53 and type(n) is int and n > 0
        by_segment[sid].append(a)
    for sid, s in enumerate(ss):
        t = ts[s["type"]]
        expected = s["stop"]-s["start"] if t["eps"] == [1, 1, 1] else 0
        assert sum(a["count"] for a in by_segment[sid]) == expected
        for a in by_segment[sid]:
            assert a["color"] not in s["colors"]
            assert a["color"] != 0 or t["zero_allowed"]
            low[a["color"]] += a["count"]
    q4 = 1505*47*2173 + (68921-1505)*(79507-47)*(103823-2173)
    assert q4 % 53 == 0 and len(set(high)) == len(set(low)) == 1
    assert all(high[c]+low[c] == q4//53 for c in range(53))
    assert data["high_count_per_color"] == high[0] and data["total_count_per_color"] == q4//53
    h4 = 53**3
    pools = [4300*2173*(1404*53), 100*(103823-2173)*(1405*53), 1640*47*h4]
    required = [(79507-47)*2173*h4//41, 1505*(103823-2173)*h4//43, (68921-1505)*h4]
    assert all(a >= b for a, b in zip(pools, required))
    assert 2173 < 47**2 and 1505 < 41**2 and 47 < 43**2
    assert 1404+1405 == 53**2
    # Disjoint half-open low-residue intervals for zero-pool pairs 1/2,1/3,2/3.
    for a, b, c, d in ((0,1404,1404,2809), (47,147,0,47), (0,100,1505,1545)):
        assert max(0, min(b,d)-max(a,c)) == 0
    origin_type = next(t for t in ts if 0 in range(*t["r1"]) and t["r2"][0] == t["r3"][0] == 0)
    origin_segment = next(sid for sid, s in by_type[origin_type["id"]] if s["start"] == 0)
    anchor = by_segment[origin_segment][0]["color"]
    assert origin_type["id"] == origin_segment == 0 and anchor == 6
    return {"types": len(ts), "segments": len(ss), "low_allocations": len(aa),
            "high_count_per_color": high[0], "low_count_per_color": low[0],
            "total_count_per_color": q4//53,
            "zero_pools": [{"capacity": a, "required": b, "surplus": a-b} for a,b in zip(pools,required)],
            "missing_difference_shells": [[3,3,3,3],[3,3,3,4]],
            "translation_anchor": [0,0,0,anchor]}


def sparse_identity():
    primes = (41,43,47,53)
    support = set(product((0,4), repeat=4))
    support.update(b for b in product(range(5), repeat=4) if b.count(0) >= 3)
    for last in (1,2,3):
        support.update(((0,0,4,last), (0,4,0,last), (4,0,0,last)))
    support.update(((3,3,3,3),(3,3,3,4)))
    assert len(support) == 39
    def R(alpha,beta):
        return prod(Q(1) if a <= b else Q(-1,p-1) if a == b+1 else Q(0)
                    for p,a,b in zip(primes,alpha,beta))
    for b in support:
        value = R((1,1,4,0),b) - (R((1,1,0,0),b)+46*R((1,1,1,0),b))/47
        expected = (Q(-47,46) if b in ((3,3,3,3),(3,3,3,4)) else
                    Q(-1,1680) if b in ((0,0,1,0),(0,0,2,0)) else
                    Q(-47,77280) if b == (0,0,3,0) else Q(0))
        assert value == expected
        indicator = sum(prod(p-1 for p,a in zip(primes,alpha) if a)*R(alpha,b)
                        for alpha in product((0,1), repeat=4))
        assert indicator == prod(primes)*(min(b) >= 1)
    return {"support_size": 39, "exact_column_identities": 39,
            "scope": "No PD witness on these39 shells; not a whole-candidate exclusion"}


def main():
    data = json.loads((HERE/"tiling-q4-balanced-coloring-result.json").read_text())
    assert data["script_sha256"] == hashlib.sha256((HERE/"tiling_q4_balanced_coloring.py").read_bytes()).hexdigest()
    result = verify(data)
    for corruption in range(3):
        bad = copy.deepcopy(data)
        if corruption == 0:
            bad["segments"][0]["stop"] -= 1
        elif corruption == 1:
            bad["low_assignment"][0]["count"] += 1
        else:
            s = next(s for s in bad["segments"] if not bad["types"][s["type"]]["zero_allowed"])
            s["colors"][0] = 0
        try:
            verify(bad)
        except AssertionError:
            pass
        else:
            raise AssertionError("Corrupted coloring accepted")
    result.update({"status": "PASS; coloring, two-hole proof and sparse obstruction checks",
                   "semantic_sha256": semantic_digest(data), "semantic_keys": KEYS,
                   "generator_sha256": data["script_sha256"],
                   "qa_script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                   "deliberate_corruption_rejections": 3, "sparse_obstruction": sparse_identity()})
    (HERE/"tiling-repartitioned-qa-result.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()
