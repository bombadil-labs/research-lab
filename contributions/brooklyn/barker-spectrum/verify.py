"""Exact rational matrix checks for R8 section 3.2; run without python -O.

The written proof separately handles irrational frequency relations and the
infinite-dimensional spectral conclusion. No numerical eigensolver is used.
"""
from fractions import Fraction as F
from itertools import product
import json


def transpose(matrix):
    return list(zip(*matrix))


def multiply(left, right):
    return [[sum(x * y for x, y in zip(row, column))
             for column in transpose(right)] for row in left]


def apply(matrix, vector):
    return [sum(x * y for x, y in zip(row, vector)) for row in matrix]


def main():
    sites = ((0, 0), (1, 0), (0, 1), (1, 1))
    lookup = {point: index for index, point in enumerate(sites)}
    laplacian = [[F(4 if i == j else 0) for j in range(4)]
                 for i in range(4)]
    gradient = [[F(0) for _ in sites] for _ in range(8)]
    for n, point in enumerate(sites):
        for axis in range(2):
            for sign in (-1, 1):
                neighbor = list(point)
                neighbor[axis] += sign
                if tuple(neighbor) in lookup:
                    j = lookup[tuple(neighbor)]
                    laplacian[n][j] = F(-1)
                    gradient[2 * n + axis][j] = F(sign, 2)

    dt = transpose(gradient)
    gram = multiply(dt, gradient)
    assert gram == [[F(i == j, 2) for j in range(4)] for i in range(4)]
    characters = [[F((-1) ** (a * x + b * y), 2) for x, y in sites]
                  for a, b in ((0, 0), (1, 0), (0, 1), (1, 1))]
    assert multiply(characters, transpose(characters)) == [
        [F(i == j) for j in range(4)] for i in range(4)]
    for vector, eigenvalue in zip(characters, (2, 4, 4, 6)):
        assert apply(laplacian, vector) == [eigenvalue * x for x in vector]

    matrix = [[F(0) for _ in range(12)] for _ in range(12)]
    for i in range(4):
        for j in range(4):
            matrix[i][j] = F(i == j) + laplacian[i][j] + gram[i][j]
        for j in range(8):
            matrix[i][4 + j] = matrix[4 + j][i] = -dt[i][j]
    for i in range(8):
        matrix[4 + i][4 + i] = F(4)
    assert matrix == [list(row) for row in transpose(matrix)]
    mode = list(map(F, [-2] * 4 + [-1, -1, 1, -1, -1, 1, 1, 1]))
    assert apply(matrix, mode) == [3 * x for x in mode]

    # The same site sign acts on both local vector components (and momenta).
    average = [[F(0) for _ in range(12)] for _ in range(12)]
    signs = list(product((-1, 1), repeat=4))
    for local_signs in signs:
        diagonal = [1] * 4 + [s for s in local_signs for _ in range(2)]
        for i in range(12):
            for j in range(12):
                average[i][j] += diagonal[i] * matrix[i][j] * diagonal[j] / 16
    expected = [[matrix[i][j] if (i < 4) == (j < 4) else F(0)
                 for j in range(12)] for i in range(12)]
    assert average == expected
    scalar = [row[:4] for row in average[:4]]
    squared_frequencies = (F(7, 2), F(11, 2), F(11, 2), F(15, 2))
    for vector, eigenvalue in zip(characters, squared_frequencies):
        assert apply(scalar, vector) == [eigenvalue * x for x in vector]
    assert [row[4:] for row in average[4:]] == [
        [F(4 * (i == j)) for j in range(8)] for i in range(8)]

    # A graph Laplacian without the pinned boundary is a different model.
    unpinned = [[laplacian[i][j] - 2 * F(i == j) for j in range(4)]
                for i in range(4)]
    assert [laplacian[i][i] for i in range(4)] == [F(4)] * 4
    assert [unpinned[i][i] for i in range(4)] == [F(2)] * 4
    assert apply(laplacian, [F(1)] * 4) == [F(2)] * 4
    assert apply(unpinned, [F(1)] * 4) == [F(0)] * 4
    wrong_matrix = [row[:] for row in matrix]
    for i in range(4):
        wrong_matrix[i][i] -= 2
    assert apply(wrong_matrix, mode) != [3 * x for x in mode]

    print(json.dumps({
        "status": "PASS; exact Fraction matrix identities",
        "site_order": sites,
        "vector_order": "site-major x,y",
        "laplacian_diagonal": 4,
        "laplacian_eigenvalues": [2, 4, 4, 6],
        "gradient_gram": "I_4/2",
        "original_mode_eigenvalue": "3",
        "local_sign_conjugates_averaged": len(signs),
        "averaged_scalar_squared_frequencies": list(map(str, squared_frequencies)),
        "averaged_vector_squared_frequency": "4 (multiplicity 8)",
        "unpinned_graph_control": "distinct; proposed mode identity fails",
        "scope": "Finite rational identities only; no test of irrational relations or spectral-measure conclusions."
    }, indent=2))


if __name__ == "__main__":
    main()
