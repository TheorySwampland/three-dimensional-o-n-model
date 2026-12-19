"""Exact labelled-edge coefficients for two mirror layers, using integers."""

from collections import Counter
from itertools import product
from math import comb, prod


def subindices(m):
    return product(*(range(k + 1) for k in m))


def convolve(first, second, cap):
    result = Counter()
    for m, a in first.items():
        for n, b in second.items():
            total = tuple(i + j for i, j in zip(m, n))
            if all(i <= j for i, j in zip(total, cap)):
                choices = prod(comb(i, j) for i, j in zip(total, m))
                result[total] += a * b * choices
    return result


def count(rows, n):
    """Return the divergence counts for an explicit list of signed columns."""
    result = Counter()
    for signs in product((-1, 1), repeat=len(rows)):
        net = [0] * n
        for row, sign in zip(rows, signs):
            for vertex, weight in row:
                net[vertex] += sign * weight
        result[tuple(net)] += 1
    return result


def coefficient(edges, horizontal, vertical):
    n = len(vertical)
    cap = horizontal + vertical
    assert len(edges) == len(horizontal)
    zero = (0,) * n
    gap, pair = (1, -1) + zero[2:], (1, 1) + zero[2:]
    twice_gap, twice_pair = (2, -2) + zero[2:], (2, 2) + zero[2:]
    z, u, v, a, d = (Counter() for _ in range(5))
    for m in subindices(horizontal):
        rows = [((i, 1), (j, -1)) for (i, j), k in zip(edges, m)
                for _ in range(k)]
        ordinary = count(rows, n)
        if not (ordinary[zero] or ordinary[gap]):
            continue
        for h in subindices(vertical):
            columns = [((i, 2),) for i, k in enumerate(h) for _ in range(k)]
            marked = count(rows + columns, n)
            w = m + h
            values = (ordinary[zero] * marked[zero],
                      ordinary[gap] * marked[gap],
                      ordinary[gap] * marked[pair],
                      ordinary[twice_gap] * marked[zero],
                      ordinary[zero] * (marked[twice_gap] - marked[twice_pair]))
            for bucket, value in zip((z, u, v, a, d), values):
                if value:
                    bucket[w] = value

    def four(first, second, third, fourth):
        left = convolve(first, second, cap)
        right = convolve(third, fourth, cap)
        return convolve(left, right, cap)[cap]

    return (four(u, u, u, u), four(v, v, v, v),
            four(a, d, z, z), four(d, d, z, z))


if __name__ == "__main__":
    square = ((0, 2), (1, 2), (0, 3), (1, 3))
    theta = square + ((0, 4), (1, 4))
    for edges, m, h, expected in (
        (square, (3, 3, 1, 1), (1, 1, 1, 1), (864, 864, 36, 0)),
        (theta, (1, 1, 1, 1, 2, 2), (0, 1, 1, 1, 1), (0, 96, -40, 0)),
    ):
        values = coefficient(edges, m, h)
        assert values == expected
        print(values)
