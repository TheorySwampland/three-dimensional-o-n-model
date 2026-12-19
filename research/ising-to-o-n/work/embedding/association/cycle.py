"""A rational counterexample to the overlap lattice condition on a four-cycle.

Run with uv run cycle.py. No third-party dependency is needed.
"""

from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import factorial

DEGREE = 40
COUPLING = 2


def pair(k):
    """Return a point on the positive unit quarter-circle."""
    return Q(k * k - 1, k * k + 1), Q(2 * k, k * k + 1)


@cache
def coefficient(x, order):
    """The order-th Fourier coefficient of exp(x cos) truncated to DEGREE."""
    return sum(
        (x / 2) ** (2 * k + order) / (factorial(k) * factorial(k + order))
        for k in range((DEGREE - order) // 2 + 1)
    )


def integral(k, ell):
    first = pair(k), pair(6), pair(ell)[::-1], pair(6)[::-1]
    total = Q(0)
    for a, b, c in product((1, -1), repeat=3):
        signs = 1, a, b, c
        edge = []
        for i, (r, t) in enumerate(first):
            rr, tt = first[i - 1]
            x = 2 * COUPLING * (r * rr + signs[i] * signs[i - 1] * t * tt)
            assert abs(x) <= 4
            edge.append(x)
        for order in range(DEGREE + 1):
            w = Q(1 if order == 0 else 2)
            for x in edge:
                w *= coefficient(x, order)
            total += w
    return total / 8


def main():
    # The error of the product of the four truncated exponentials is
    # <= 4 e^16 4^(DEGREE+1)/(DEGREE+1)! by telescoping. Use e < 3.
    error = Q(4 * 3**16 * 4 ** (DEGREE + 1), factorial(DEGREE + 1))
    z = {(k, ell): integral(k, ell) for k, ell in product((5, 7), repeat=2)}
    assert min(z.values()) > error
    high = (z[7, 5] + error) * (z[5, 7] + error)
    low = (z[7, 7] - error) * (z[5, 5] - error)
    assert high < low
    for key, x in z.items():
        print(*key, float(x))
    print("Certified absolute error below", float(error))
    print("Certified upper bound on FKG ratio", float(high / low))


if __name__ == "__main__":
    main()
