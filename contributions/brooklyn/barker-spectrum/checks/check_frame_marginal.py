"""Exact frame-energy counts for the pinned four-site R8 model.

Labels 0..7 denote the eight D4 elements, with negation label xor 4;
0 is the pinned identity. Only equality and this involution enter H and T.
This checks combinatorics, not continuous moments or spectral support.
"""
from collections import Counter
from itertools import product
import json

EDGES = ((0, 1), (0, 2), (1, 3), (2, 3))
NEIGHBORS = tuple(tuple(j if i == n else i for i, j in EDGES if n in (i, j))
                  for n in range(4))


def energy(state):
    return sum(state[i] != state[j] for i, j in EDGES) + 2*sum(x != 0 for x in state)


counts = [Counter() for _ in range(4)]
partition = Counter()
for state in product(range(8), repeat=4):
    e = energy(state)
    partition[e] += 1
    for n in range(4):
        flipped = list(state)
        flipped[n] ^= 4
        d = energy(flipped)-e
        near = [state[j] for j in NEIGHBORS[n]]+[0, 0]
        independent_d = sum(x == state[n] for x in near)-sum(x == (state[n]^4) for x in near)
        assert d == independent_d and -4 <= d <= 4
        counts[n][d, e] += 1

assert all(c == counts[0] for c in counts)
table = counts[0]
assert sum(table.values()) == 8**4
for (d, e), number in table.items():
    assert table[-d, e+d] == number
assert Counter({e: sum(table[d, e] for d in range(-4, 5)) for e in partition}) == partition

# Independent conditioned-neighbor enumeration: first choose both neighboring
# labels and the opposite corner; then sum the eight possible central labels.
independent = Counter()
for left, right, opposite in product(range(8), repeat=3):
    for center in range(8):
        state = (center, left, right, opposite)
        e = (center != left)+(center != right)+(left != opposite)+(right != opposite)
        e += 2*sum(x != 0 for x in state)
        d = sum(x == center for x in (left, right, 0, 0))
        d -= sum(x == (center^4) for x in (left, right, 0, 0))
        independent[d, e] += 1
assert independent == table

print(json.dumps({
    'frame_states': 8**4,
    'site_tables_equal': True,
    'flip_energy_counts_verified': True,
    'detailed_balance_count_identity': 'N[-d,e+d]=N[d,e]',
    'partition_coefficients_ascending': [partition[e] for e in range(13)],
    'channel_coefficients_ascending': {
        str(d): [table[d, e] for e in range(13)] for d in range(-4, 5)},
    'scope': 'Exact frame marginal counts only; no continuous integration or spectral moment certificate.'
}, indent=2))
