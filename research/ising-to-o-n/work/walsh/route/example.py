"""Exact Walsh table for the graph at the end of composition.md."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod


EDGES = ((0, 1), (1, 2), (1, 3), (2, 4), (4, 5),
         (0, 1), (1, 3), (2, 5), (3, 5), (0, 5))
SOURCE = ((1, 1, -1, -1, 0, 0),
          (1, -1, 1, -1, 0, 0),
          (1, -1, -1, 1, 0, 0))


def main():
    sector = {source: [] for source in SOURCE}
    for signs in product((-1, 1), repeat=len(EDGES)):
        divergence = [0] * 6
        for (start, end), sign in zip(EDGES, signs):
            divergence[start] += sign
            divergence[end] -= sign
        if tuple(divergence) in sector:
            sector[tuple(divergence)].append(signs[5:])

    table = Counter()
    minimum = area = 0
    for mask in product((0, 1), repeat=5):
        values = [sum(prod(sign for sign, flag in zip(signs, mask) if flag)
                      for signs in part) for part in sector.values()]
        triple = tuple(sorted(map(abs, values)))
        table[triple] += 1
        a, b, c = (v*v for v in triple)
        minimum += a*b
        area += 4*a*b - (c-a-b)**2

    for triple, count in sorted(table.items()):
        print(triple, count)
    print(minimum, area, Fraction(minimum, area))
    assert (minimum, area) == (22592, 66304)


if __name__ == "__main__":
    main()
