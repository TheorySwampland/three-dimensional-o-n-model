"""Exact Taylor coefficient in the two-square XY example in cycle.md."""

from fractions import Fraction
from functools import cache
from itertools import product
from math import factorial

order = 8
edge = ((0, 1), (1, 2), (2, 3), (3, 0), (3, 4), (4, 5), (5, 2))
vertex = frozenset(range(6))
probe = ((3, -8), (2, 2), (1, 1), (2, -2), (1, 3), (0, 1))
zero = (Fraction(0),) * (order + 1)
one = (Fraction(1),) + zero[1:]


def add(a, b, sign=1):
    return tuple(u + sign * v for u, v in zip(a, b))


def multiply(a, b):
    result = list(zero)
    for i, u in enumerate(a):
        if u:
            for j, v in enumerate(b[: order + 1 - i]):
                result[i + j] += u * v
    return tuple(result)


@cache
def bessel(n):
    result = list(zero)
    for j in range((order - n) // 2 + 1):
        result[n + 2 * j] = Fraction(1, factorial(j) * factorial(j + n))
    return tuple(result)


@cache
def forest(region):
    # Keep a maximal forest in the induced subgraph of the original graph.
    chord = []
    tree = []
    part = {x: x for x in region}
    for a, b in edge:
        if a not in region or b not in region:
            continue
        left, right = part[a], part[b]
        if left == right:
            chord.append((a, b))
        else:
            tree.append((a, b))
            for x in region:
                if part[x] == right:
                    part[x] = left
    leaf = []
    while tree:
        x = next(v for v in region if sum(v in e for e in tree) == 1)
        e = next(e for e in tree if x in e)
        leaf.append((x, sum(e) - x))
        tree.remove(e)
    return chord, leaf


@cache
def current(region, i=None, j=None):
    if i is not None and (i not in region or j not in region):
        return zero
    chord, leaf = forest(region)
    result = zero
    for flow in product(range(-order, order + 1), repeat=len(chord)):
        debt = [(v == i) - (v == j) for v in range(len(vertex))]
        value = list(flow)
        for (a, b), m in zip(chord, flow):
            debt[a] -= m
            debt[b] += m
        for x, y in leaf:
            value.append(debt[x])
            debt[y] += debt[x]
            debt[x] = 0
        if any(debt) or sum(map(abs, value)) > order:
            continue
        term = one
        for m in value:
            term = multiply(term, bessel(abs(m)))
        result = add(result, term)
    return result


def coefficient():
    weight = {}
    for mask in range(1, 1 << len(vertex), 2):
        region = frozenset(i for i in vertex if mask >> i & 1)
        term = current(region)
        for subset, w in weight.items():
            if subset < region:
                term = add(term, multiply(w, current(region - subset)), -1)
        weight[region] = term

    total = zero
    for i, (u, a) in enumerate(probe):
        row = zero
        for j, (v, b) in enumerate(probe):
            term = current(vertex, i, j)
            for region, w in weight.items():
                term = add(term, multiply(w, current(vertex - region, i, j)), -1)
            monomial = list(zero)
            monomial[u + v] = a * b
            row = add(row, multiply(term, monomial))
        print(i, *row)
        total = add(total, row)
    print("sum", *total)
    assert total == zero[:-1] + (Fraction(-3, 4),)


if __name__ == "__main__":
    coefficient()
