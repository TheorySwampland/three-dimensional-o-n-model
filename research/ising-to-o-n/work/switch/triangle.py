"""Exact finite counterexample to the unit-constant charged bridge comparison.

Run with `uv run triangle.py`. All inequalities are checked over the rationals.
"""

from collections import defaultdict
from fractions import Fraction
from math import factorial


def triangle_coefficients(order: int) -> tuple[dict[tuple[int, int], Fraction], Fraction]:
    """Truncate exp(cos(a-b)+cos b+10 cos a), setting the third angle to zero."""
    if order < 11:
        raise ValueError("The tail bound requires order + 2 > 12")
    # Fourier coefficients of twice the exponent.
    edges = [(1, -1, 1), (-1, 1, 1), (0, 1, 1), (0, -1, 1), (1, 0, 10), (-1, 0, 10)]
    power = {(0, 0): 1}
    total = defaultdict(int)
    denominator = 2**order * factorial(order)
    for k in range(order + 1):
        factor = denominator // (2**k * factorial(k))
        for (a, b), weight in power.items():
            if abs(a) <= 2 and abs(b) <= 2:
                total[a, b] += weight * factor
        if k < order:
            next_power = defaultdict(int)
            for (a, b), weight in power.items():
                for x, y, multiplicity in edges:
                    next_power[a + x, b + y] += weight * multiplicity
            power = next_power
    tail = Fraction(12 ** (order + 1), factorial(order + 1)) / (1 - Fraction(12, order + 2))
    return {p: Fraction(v, denominator) for p, v in total.items()}, tail


def main() -> None:
    coefficient, error = triangle_coefficients(60)
    upper = (
        (coefficient[2, -1] + error)
        * (coefficient[-1, 2] + error)
        * (coefficient[0, 0] + error)
    )
    lower = coefficient[2, -2] * coefficient[1, 0] * coefficient[0, 1]
    assert 0 < 10_000 * upper < 9_999 * lower
    print("H_a H_b / (G2_ab G_ac G_bc) < 9999 / 10000")


if __name__ == "__main__":
    main()
