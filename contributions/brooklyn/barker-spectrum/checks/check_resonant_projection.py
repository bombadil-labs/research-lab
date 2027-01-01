"""Exact rational checks for the original R8 four-site harmonic matrix.

RESONANT-PROJECTION.md gives the radical-independence and projection proofs.
Run without python -O so the exact assertions execute.
This script checks the finite matrix identities; it uses no numerical eigensolver.
"""
from fractions import Fraction as F
import json


def transpose(a):
    return [list(row) for row in zip(*a)]


def multiply(a, b):
    bt = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in bt] for row in a]


def determinant(a):
    a = [row[:] for row in a]
    result = F(1)
    for col in range(len(a)):
        pivot = next((i for i in range(col, len(a)) if a[i][col]), None)
        if pivot is None:
            return F(0)
        if pivot != col:
            a[pivot], a[col] = a[col], a[pivot]
            result = -result
        value = a[col][col]
        result *= value
        for i in range(col + 1, len(a)):
            ratio = a[i][col] / value
            for j in range(col + 1, len(a)):
                a[i][j] -= ratio * a[col][j]
            a[i][col] = F(0)
    return result


coords = [(0, 0), (1, 0), (0, 1), (1, 1)]
lookup = {point: i for i, point in enumerate(coords)}
edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
lap = [[F(4 if i == j else 0) for j in range(4)] for i in range(4)]
for i, j in edges:
    lap[i][j] = lap[j][i] = F(-1)
grad = [[F(0) for _ in range(4)] for _ in range(8)]
for n, point in enumerate(coords):
    for axis, step in enumerate(((1, 0), (0, 1))):
        for sign in (-1, 1):
            neighbor = tuple(point[j] + sign * step[j] for j in range(2))
            if neighbor in lookup:
                grad[2 * n + axis][lookup[neighbor]] = F(sign, 2)
dt = transpose(grad)
gram = multiply(dt, grad)
assert gram == [[F(i == j, 2) for j in range(4)] for i in range(4)]

bmat = [[F(0) for _ in range(12)] for _ in range(12)]
for i in range(4):
    for j in range(4):
        bmat[i][j] = F(i == j) + lap[i][j] + gram[i][j]
    for j in range(8):
        bmat[i][4 + j] = bmat[4 + j][i] = -dt[i][j]
for i in range(8):
    bmat[4 + i][4 + i] = F(4)

characters = [[F((-1) ** (a * x + b * y), 2) for x, y in coords]
              for a, b in ((0, 0), (1, 0), (0, 1), (1, 1))]
assert multiply(characters, transpose(characters)) == [
    [F(i == j) for j in range(4)] for i in range(4)]
for u, eigenvalue in zip(characters, (2, 4, 4, 6)):
    assert multiply(lap, [[x] for x in u]) == [[eigenvalue * x] for x in u]
    du = [row[0] for row in multiply(grad, [[x] for x in u])]
    jdu = [entry for n in range(4) for entry in (du[2*n+1], -du[2*n])]
    assert multiply(dt, [[x] for x in jdu]) == [[F(0)]] * 4
    # In the unnormalized basis (u,0),(0,Du), the exact block is
    # [[ell+3/2,-1/2],[-1,4]].
    left = u + [F(0)] * 8
    right = [F(0)] * 4 + du
    assert multiply(bmat, [[x] for x in left]) == [
        [(eigenvalue + F(3, 2))*x-y] for x, y in zip(left, right)]
    assert multiply(bmat, [[x] for x in right]) == [
        [-x/F(2)+4*y] for x, y in zip(left, right)]


def claimed_characteristic(t):
    return ((t-4)**4 * (t-3) * (t-F(9, 2))
            * (t*t-F(19, 2)*t+F(43, 2))**2
            * (t*t-F(23, 2)*t+F(59, 2)))


# Two degree-12 polynomials agreeing at 13 distinct rational points are equal.
for t in map(F, range(13)):
    actual = determinant([[t*F(i == j)-bmat[i][j] for j in range(12)]
                          for i in range(12)])
    assert actual == claimed_characteristic(t)

assert (19*19-17) == 8*43
assert (23*23-57) == 8*59
assert (19*19-17) % 43 == 0 and (2*19) % 43 != 0
assert (23*23-57) % 59 == 0 and (2*23) % 59 != 0

print(json.dumps({
    "matrix_dimension": 12,
    "site_order": coords,
    "gradient_gram": "I_4/2",
    "laplacian_eigenvalues": [2, 4, 4, 6],
    "characteristic_exact_checks": 13,
    "B_eigenvalues_multiplicities": [
        ["3", 1], ["9/2", 1], ["(19-sqrt(17))/4", 2],
        ["(19+sqrt(17))/4", 2], ["(23-sqrt(57))/4", 1],
        ["(23+sqrt(57))/4", 1], ["4", 4]],
    "scope": "Exact rational finite-matrix checks; see Markdown for frequency independence and L2 projection proof."
}, indent=2))
