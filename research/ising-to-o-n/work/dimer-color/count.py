"""Exact checks for the labelled four-colour examples in obstruction.md."""

from fractions import Fraction
from itertools import permutations, product
from math import prod


def count_matching(rows, missing_left, missing_right):
    colors = frozenset(range(1, 5))
    columns = [set(c) for c in missing_right]
    choices = [list(permutations(colors - set(c))) for c in missing_left]
    assert all(len(row) == len(block[0]) for row, block in zip(rows, choices, strict=True))

    def count_row(i):
        if i == len(rows):
            return int(all(s == colors for s in columns))
        ans = 0
        for coloring in choices[i]:
            incident = list(zip(rows[i], coloring, strict=True))
            if any(k in columns[j] for j, k in incident):
                continue
            for j, k in incident:
                columns[j].add(k)
            ans += count_row(i + 1)
            for j, k in incident:
                columns[j].remove(k)
        return ans

    return count_row(0)


def boundary_counts(rows):
    rest = [()] * (len(rows) - 2)
    same = [(1,), (1,)] + rest
    direct = [(1,), (2,)] + rest
    reverse = [(2,), (1,)] + rest
    one = count_matching(rows, same, same)
    first = count_matching(rows, direct, direct)
    second = count_matching(rows, direct, reverse)
    return one, first, second, (first + second - one) // 2


def xy_counts():
    edges = [(0, 1), (0, 1), (0, 2), (1, 3)]
    sources = [(1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1)]
    configurations = [[] for _ in sources]
    for orientation in product((-1, 1), repeat=len(edges)):
        flow = [0] * 4
        for (i, j), sign in zip(edges, orientation, strict=True):
            flow[i] += sign
            flow[j] -= sign
        if tuple(flow) in sources:
            configurations[sources.index(tuple(flow))].append(orientation)
    charges = [0] * 3
    pairs = [0] * 3
    for chi in product((0, 1), repeat=len(edges)):
        def walsh(orientation):
            return prod(x**k for x, k in zip(orientation, chi, strict=True))

        v = [sum(map(walsh, block)) for block in configurations]
        for i in range(3):
            charges[i] += v[i]**4
            pairs[i] += (v[i - 1] * v[i - 2])**2
    return tuple(tuple(Fraction(z, 2**len(edges)) for z in row) for row in (charges, pairs))


if __name__ == "__main__":
    assert boundary_counts([[0, 1, 1], [0, 0, 1]]) == (12, 4, 8, 0)
    marked = [[0, 0, 1], [1, 2, 2], [0, 1, 2, 2]]
    assert boundary_counts(marked) == (48, 32, 16, 0)
    marked[-1] = [0, 1]
    assert count_matching(marked, [(1,), (3,), (2, 4)], [(2,), (4,), (1, 3)]) == 4
    assert xy_counts() == ((8, 1, 8), (2, 8, 2))
    print("Both matching examples and the XY example verified.")
