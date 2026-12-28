"""Evaluate the two-dimensional index contraction in obstruction.md."""

from itertools import product


def vertex(a, b, c, d):
    return 3 * (a == b) * (c == d) - (a == c) * (b == d) - (a == d) * (b == c)


def contraction():
    out = [0, 0, 0]
    for d, a, u, v, i, j, k, l in product(range(2), repeat=8):
        weight = vertex(d, i, u, k) * vertex(i, j, k, l) * vertex(j, a, v, l)
        out[0] += weight * (d == a) * (u == v)
        out[1] += weight * (d == u) * (a == v)
        out[2] += weight * (d == v) * (a == u)
    return tuple(out)


if __name__ == "__main__":
    value = contraction()
    total = 2 * value[0] + 6 * (value[1] + value[2])
    assert value == (80, 0, -48)
    assert total == -128
    print(value, total)
