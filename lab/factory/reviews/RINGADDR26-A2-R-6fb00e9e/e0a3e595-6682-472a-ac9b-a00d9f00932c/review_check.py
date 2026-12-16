"""Exact finite control for RINGADDR A2. Print first feasible generator per p."""
from collections import deque

def times(a, b):
    result = 0
    while b:
        if b & 1:
            result ^= a
        a <<= 1
        b >>= 1
    return result

def ring(f, e):
    powers = [1]
    for _ in range(e):
        powers.append(times(powers[-1], f))
    mod = powers[-1]
    size = 1 << (mod.bit_length()-1)
    def reduce_poly(x):
        while x >= size:
            x ^= mod << (x.bit_length()-mod.bit_length())
        return x
    table = [[reduce_poly(times(a,b)) for b in range(size)] for a in range(size)]
    return table, [reduce_poly(x) for x in powers], [reduce_poly(x<<1) for x in range(size)]

def possible(table, shift, p, q):
    # Spatial cycles supply all output choices, including shorter periods.
    n = len(shift)
    loc, reps, periods = {}, [], []
    for x in range(n):
        if x in loc:
            continue
        node = len(reps)
        reps.append(x)
        y, steps = x, 0
        while y not in loc:
            loc[y] = (node,steps)
            y,steps = shift[y],steps+1
        periods.append(steps)
    inverse = {v:k for k,v in enumerate(shift)}
    domains = [set(y for y in range(n) if period % periods[loc[y][0]] == 0) for period in periods]
    domains[0] = {0}
    edges, maps = [], []
    for x in reps:
        dest, twist = loc[table[p][x]]
        edges.append(dest)
        images = [table[p][y] ^ table[q][x] for y in range(n)]
        for _ in range(twist):
            images = [inverse[v] for v in images]
        maps.append(images)
    incoming = [0]*len(reps)
    for dest in edges:
        incoming[dest] += 1
    leaves = deque(i for i,k in enumerate(incoming) if not k)
    while leaves:
        i = leaves.popleft()
        dest = edges[i]
        domains[dest].intersection_update(maps[i][y] for y in domains[i])
        incoming[dest] -= 1
        if not incoming[dest]:
            leaves.append(dest)
    # Try each base value on a surviving cycle, checking all reduced domains.
    seen = set()
    for i,k in enumerate(incoming):
        if not k or i in seen:
            continue
        cycle, j = [], i
        while j not in seen:
            cycle.append(j)
            seen.add(j)
            j = edges[j]
        def closes(y):
            start = y
            for j in cycle:
                if y not in domains[j]:
                    return False
                y = maps[j][y]
            return y == start
        if not any(closes(y) for y in domains[i]):
            return False
    return True

for f,e in [(3,1),(3,2),(3,4),(7,1),(7,2),(11,1),(11,2)]:
    table, generators, shift = ring(f,e)
    for p in range(len(table)):
        feasible = [possible(table,shift,p,q) for q in generators]
        j = feasible.index(True)
        assert feasible == [k>=j for k in range(e+1)]
        print(f,e,p,j)
