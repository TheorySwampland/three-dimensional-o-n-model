"""Evaluate the symmetric three-stage contraction in ray.md."""

from itertools import product

from contraction import vertex


def count():
    # A, B and C carry indices a, b and c. The fourth index i stays fixed.
    keys = list(product(range(2), repeat=4))
    state = {
        (a, b, c, i): 2 * (a == i) * (b == c)
        + 6 * ((a == b) * (i == c) + (a == c) * (i == b))
        for a, b, c, i in keys
    }
    for _ in range(3):
        state = {
            (d, e, f, i): sum(
                (vertex(a, d, b, e) * (c == f) + vertex(a, d, c, f) * (b == e))
                * state[a, b, c, i]
                for a, b, c in product(range(2), repeat=3)
            )
            for d, e, f, i in keys
        }
    return sum(state[a, b, b, a] for a, b in product(range(2), repeat=2))


if __name__ == "__main__":
    total = count()
    assert total == -256
    print(total)
