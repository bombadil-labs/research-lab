"""Independent exact RINGADDR review. Pass the frozen author's orbit.py for comparison."""
import importlib.util
import sys
from functools import reduce
from operator import xor


def translate(state, steps, n):
    return sum(((state >> i) & 1) << ((i + steps) % n) for i in range(n))


def apply_rule(p, state, n):
    return reduce(xor, (translate(state, j, n) for j in range(n) if p & (1 << j)), 0)


def allowed_targets(n, p):
    # Each equation uses a separate bit position in a column vector.
    # A target is feasible exactly when its RHS lies in the column span.
    size = 1 << n
    cols = [0] * size
    for x in range(size):
        locations = [apply_rule(p, x, n)]
        locations.extend(translate(x, j, n) for j in range(n) if p & (1 << j))
        for address in locations:
            if address:  # d(0)=0
                cols[address] ^= 1 << x

    pivots = {}
    def remainder(v):
        while v:
            pivot = (v & -v).bit_length() - 1
            if pivot not in pivots:
                break
            v ^= pivots[pivot]
        return v

    for col in cols:
        residue = remainder(col)
        if residue:
            pivots[(residue & -residue).bit_length() - 1] = residue

    rhs_columns = [sum((translate(x, j, n) & 1) << x for x in range(size)) for j in range(n)]
    return [q for q in range(size) if remainder(reduce(xor, (v for j, v in enumerate(rhs_columns) if q & (1 << j)), 0)) == 0]


def enumerate_observers(n):
    size = 1 << n
    shift_tables = [[translate(x, -i, n) for i in range(n)] for x in range(size)]
    found = [set() for p in range(size)]
    maps = [[apply_rule(p, x, n) for x in range(size)] for p in range(size)]
    for table in range(0, 1 << size, 2):
        d = [sum(((table >> address) & 1) << i for i, address in enumerate(row)) for row in shift_tables]
        for p, e in enumerate(maps):
            q = d[e[1]] ^ e[d[1]]  # response to a single cell fixes any scalar target
            if all((d[e[x]] ^ e[d[x]]) == maps[q][x] for x in range(size)):
                found[p].add(q)
    return found


def main(author_file):
    spec = importlib.util.spec_from_file_location("frozen_author", author_file)
    author = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(author)
    for n in (2, 3, 4, 5, 6, 8):
        size = 1 << n
        ps = range(size) if n <= 5 else [0, 1, 2, 3, 5, 7, 9, 15, size - 1]
        brute = enumerate_observers(n) if n <= 4 else None
        total = 0
        for p in ps:
            actual = allowed_targets(n, p)
            assert actual == author.orbit(n, p) == author.truth(n, p), (n, p)
            if brute is not None:
                assert set(actual) == brute[p], (n, p)
            total += len(actual)
        print(n, len(ps), len(ps) * size, total, (1 << (size-1)) if brute is not None else "-")

if __name__ == "__main__":
    main(sys.argv[1])
