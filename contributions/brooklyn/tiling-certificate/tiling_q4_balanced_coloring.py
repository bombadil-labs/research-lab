"""Exact compressed Q4 coloring proposal, conditional on stated pool choices.

No large sets or Fourier arrays are materialized. Types are residue boxes;
integer flows split their lexicographic component ranks into color rules.
"""
from collections import deque
from itertools import product
from pathlib import Path
import hashlib
import json
import time


class Flow:
    def __init__(self, n):
        self.graph = [[] for _ in range(n)]

    def add(self, u, v, cap):
        edge = [v, len(self.graph[v]), cap, cap]
        self.graph[u].append(edge)
        self.graph[v].append([u, len(self.graph[u]) - 1, 0, 0])
        return edge

    def solve(self, source, sink):
        total = 0
        while True:
            level = [-1] * len(self.graph)
            level[source] = 0
            queue = deque([source])
            while queue:
                u = queue.popleft()
                for v, _, cap, _ in self.graph[u]:
                    if cap and level[v] < 0:
                        level[v] = level[u] + 1
                        queue.append(v)
            if level[sink] < 0:
                return total
            cursor = [0] * len(level)

            def push(u, cap):
                if u == sink:
                    return cap
                while cursor[u] < len(self.graph[u]):
                    edge = self.graph[u][cursor[u]]
                    v, reverse, available, _ = edge
                    if available and level[v] == level[u] + 1:
                        sent = push(v, min(cap, available))
                        if sent:
                            edge[2] -= sent
                            self.graph[v][reverse][2] += sent
                            return sent
                    cursor[u] += 1
                return 0

            while sent := push(source, 10**30):
                total += sent


def used(edge):
    return edge[3] - edge[2]


def types():
    result = []
    r1_intervals = ((0, 100), (100, 1505), (1505, 1545), (1545, 1681))
    r2_intervals = ((0, 47), (47, 147), (147, 1849))
    r3_intervals = ((0, 2173), (2173, 2209))
    for x, y, z, residue in product(r1_intervals, r2_intervals, r3_intervals, range(53)):
        first = x[0] + (residue - x[0]) % 53
        count_x = max(0, (x[1] - 1 - first) // 53 + 1)
        if not count_x:
            continue
        eps = (int(x[0] < 1505), int(y[0] < 47), int(z[0] < 2173))
        zero_allowed = not ((47 <= y[0] < 147 and z[0] < 2173)
                            or x[0] < 100 or (1505 <= x[0] < 1545 and y[0] < 47))
        colors = sorted({(residue + 1681 * k) % 53 for k in range(eps[0], 41)})
        assert len(colors) == 41 - eps[0]
        result.append({"id": len(result), "r1": [first, x[1], 53], "r2": y, "r3": z,
                       "count": count_x * (y[1] - y[0]) * (z[1] - z[0]),
                       "eps": eps, "zero_allowed": zero_allowed, "colors": colors,
                       "weight": (43 - eps[1]) * (47 - eps[2])})
    assert sum(t["count"] for t in result) == 1681 * 1849 * 2209
    return result


def swap_zero(records):
    operations = [[] for _ in records]
    stats = []
    for weight in sorted({t["weight"] for t in records}):
        bad = [t for t in records if t["weight"] == weight and not t["zero_allowed"] and 0 in t["colors"]]
        good = [t for t in records if t["weight"] == weight and t["zero_allowed"] and 0 not in t["colors"]]
        color_base = 1 + len(bad)
        good_base = color_base + 53
        sink = good_base + len(good)
        flow = Flow(sink + 1)
        incoming, outgoing = [[] for _ in range(53)], [[] for _ in range(53)]
        demand = sum(t["count"] for t in bad)
        for i, t in enumerate(bad):
            flow.add(0, 1 + i, t["count"])
            for color in range(1, 53):
                if color not in t["colors"]:
                    incoming[color].append((t["id"], flow.add(1 + i, color_base + color, t["count"])))
        for i, t in enumerate(good):
            flow.add(good_base + i, sink, t["count"])
            for color in t["colors"]:
                outgoing[color].append((t["id"], flow.add(color_base + color, good_base + i, t["count"])))
        actual = flow.solve(0, sink)
        stats.append({"weight": weight, "demand": demand, "flow": actual, "nodes": sink + 1})
        assert actual == demand, stats[-1]
        for color in range(1, 53):
            assert sum(used(e) for _, e in incoming[color]) == sum(used(e) for _, e in outgoing[color])
            for tid, edge in incoming[color]:
                if used(edge):
                    operations[tid].append((used(edge), "remove_zero", color))
            for tid, edge in outgoing[color]:
                if used(edge):
                    operations[tid].append((used(edge), "add_zero", color))
    segments = []
    for t, changes in zip(records, operations):
        cursor = 0
        for count, kind, color in changes + [(t["count"] - sum(x[0] for x in changes), "unchanged", 0)]:
            assert count >= 0
            if not count:
                continue
            colors = set(t["colors"])
            if kind == "remove_zero":
                assert color not in colors
                colors.remove(0); colors.add(color)
            elif kind == "add_zero":
                assert 0 not in colors
                colors.remove(color); colors.add(0)
            assert t["zero_allowed"] or 0 not in colors
            segments.append({"type": t["id"], "start": cursor, "stop": cursor + count,
                             "colors": sorted(colors), "operation": kind})
            cursor += count
        assert cursor == t["count"]
    return segments, stats


def low_point_flow(records, segments):
    eligible = [(i, s) for i, s in enumerate(segments) if records[s["type"]]["eps"] == (1, 1, 1)]
    target = 1505 * 47 * 2173 // 53
    assert target * 53 == 1505 * 47 * 2173
    color_base = 1 + len(eligible)
    sink = color_base + 53
    flow = Flow(sink + 1)
    edges = []
    for i, (sid, segment) in enumerate(eligible):
        t = records[segment["type"]]
        count = segment["stop"] - segment["start"]
        flow.add(0, i + 1, count)
        for color in range(53):
            if color not in segment["colors"] and (color or t["zero_allowed"]):
                edges.append((sid, color, flow.add(i + 1, color_base + color, count)))
    for color in range(53):
        flow.add(color_base + color, sink, target)
    actual = flow.solve(0, sink)
    assert actual == 53 * target, (actual, 53 * target)
    assignment = [{"segment": sid, "color": color, "count": used(edge)} for sid, color, edge in edges if used(edge)]
    for sid, segment in eligible:
        assert sum(a["count"] for a in assignment if a["segment"] == sid) == segment["stop"] - segment["start"]
    assert all(sum(a["count"] for a in assignment if a["color"] == color) == target for color in range(53))
    return assignment, {"flow": actual, "target_per_color": target, "nodes": sink + 1}


def main():
    started = time.perf_counter()
    test = Flow(4)
    test.add(0, 1, 7); test.add(0, 2, 3); test.add(1, 3, 4); test.add(2, 3, 8)
    assert test.solve(0, 3) == 7
    records = types()
    segments, swaps = swap_zero(records)
    high_counts = [sum((s["stop"] - s["start"]) * records[s["type"]]["weight"]
                       for s in segments if c in s["colors"]) for c in range(53)]
    high_size = (68921 - 1505) * (79507 - 47) * (103823 - 2173)
    assert high_counts == [high_size // 53] * 53
    low_assignment, low_stats = low_point_flow(records, segments)
    report = {"status": "exact compressed Q4 balanced proper coloring; pool compatibility still needs full independent check",
              "zero_forbidden_union": "(47<=r2<147 and r3<2173) or r1<100 or (1505<=r1<1545 and r2<47)",
              "types": records, "segments": segments, "low_assignment": low_assignment,
              "swaps": swaps, "low_flow": low_stats, "high_count_per_color": high_counts[0],
              "total_count_per_color": high_counts[0] + low_stats["target_per_color"],
              "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "elapsed_seconds": time.perf_counter() - started}
    Path(__file__).with_name("tiling-q4-balanced-coloring-result.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k not in ("types", "segments", "low_assignment")}))
    print(json.dumps({"type_count": len(records), "segment_count": len(segments), "low_assignment_count": len(low_assignment)}))


if __name__ == "__main__":
    main()
