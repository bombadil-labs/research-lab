#!/usr/bin/env python3
"""Exact dependency-graph control for four-dimensional positive-axis Wilson faces.

This checks face-link support connectivity ONLY. It does not calculate SU(2)
integrals, the RG predictions, selected history, or a mass gap.
"""
from collections import defaultdict, deque
from itertools import combinations, product
from math import factorial
import json


def shifted(x, axis, n):
    y = list(x)
    y[axis] = (y[axis] + 1) % n
    return tuple(y)


def positive_face_links(x, i, j, n):
    assert 0 <= i < j < 4
    return ((x, i), (shifted(x, i, n), j),
            (shifted(x, j, n), i), (x, j))


def chain_length(n, offset):
    """Fewest distinct face factors in shared-link chain between two (1,2) faces."""
    assert 2 * offset < n
    faces = []
    link_to_faces = defaultdict(list)
    for x in product(range(n), repeat=4):
        for i, j in combinations(range(4), 2):
            edges = positive_face_links(x, i, j, n)
            face_id = len(faces)
            faces.append(edges)
            for edge in edges:
                link_to_faces[edge].append(face_id)
    a = positive_face_links((0, 0, 0, 0), 1, 2, n)
    b = positive_face_links((offset, 0, 0, 0), 1, 2, n)
    assert set(a).isdisjoint(b)
    starts = {p for edge in a for p in link_to_faces[edge]}
    goals = {p for edge in b for p in link_to_faces[edge]}
    frontier = deque((p, 1) for p in starts)
    seen = set(starts)
    while frontier:
        current, length = frontier.popleft()
        if current in goals:
            return length, len(faces)
        for edge in faces[current]:
            for nxt in link_to_faces[edge]:
                if nxt not in seen:
                    seen.add(nxt)
                    frontier.append((nxt, length + 1))
    raise AssertionError('expected connected torus face graph')


def cumulant_partition_bound(r):
    # B_r = sum_{k=1}^r (k-1)! * S(r,k), Stirling numbers S(r,k).
    stirling = [0] * (r + 1)
    stirling[0] = 1
    for n in range(1, r + 1):
        next_row = [0] * (r + 1)
        for k in range(1, n + 1):
            next_row[k] = k * stirling[k] + stirling[k - 1]
        stirling = next_row
    return sum(factorial(k - 1) * stirling[k] for k in range(1, r + 1))


def main():
    records = []
    for n in (5, 7):
        for offset in range(1, (n - 1) // 2 + 1):
            ell, nfaces = chain_length(n, offset)
            assert ell == offset, (n, offset, ell)
            assert nfaces == 6 * n**4
            B = cumulant_partition_bound(ell + 2)
            # Lower edge of Selected.Conv.band: beta > 1/2, hence
            # (2 beta M)^ell / ell! > M^ell / ell! >= 1.
            lower_numerator = B * nfaces**ell
            lower_denominator = factorial(ell)
            assert lower_numerator >= lower_denominator
            records.append({"torus_side": n, "face_offset": offset,
                            "shortest_face_chain": ell,
                            "positive_axis_faces": nfaces,
                            "B_ell_plus_2": B,
                            "global_remainder_lower_bound_at_beta_half":
                            str(lower_numerator) + '/' + str(lower_denominator)})
    print(json.dumps({"status": "PASS", "test": "4D face-support chain + vacuous global Taylor bound",
                      "cases": records}, indent=2))


if __name__ == '__main__':
    main()
