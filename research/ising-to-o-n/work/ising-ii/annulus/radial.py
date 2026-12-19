"""Integer certificate for the radial bound in radial.md. Run with uv run radial.py."""

from functools import lru_cache
from math import comb, factorial, isqrt

SCALE = 10**14
GRID = 200
ORDER = 32
HAAR_SCALE = 4**22


def ceil_ratio(x, y):
    return (x + y - 1) // y


def haar_moment(i, j):
    """HAAR_SCALE times the Haar moment of cos^i sin^j."""
    if i % 2 or j % 2:
        return 0
    numerator = HAAR_SCALE * factorial(i) * factorial(j)
    denominator = (
        4 ** ((i + j) // 2)
        * factorial(i // 2)
        * factorial(j // 2)
        * factorial((i + j) // 2)
    )
    if numerator % denominator:
        raise ArithmeticError("Haar moment denominator")
    return numerator // denominator


KEYS = [(i, j) for i in range(13) for j in range(0, 13 - i, 2)]
# All integrals use the common denominator HAAR_SCALE * GRID^ORDER * ORDER!.
COEFFICIENT = {
    (i, j): [
        haar_moment(i + n, j)
        * GRID ** (ORDER - n)
        * (factorial(ORDER) // factorial(n))
        for n in range(ORDER)
    ]
    for i, j in KEYS
}
TAIL = 2 * HAAR_SCALE * GRID**ORDER * 4**ORDER


def integral(endpoint):
    powers = [endpoint**n for n in range(ORDER)]
    return {
        key: sum(a * b for a, b in zip(coefficients, powers))
        for key, coefficients in COEFFICIENT.items()
    }


def check_cell(cell, left, right):
    """Return integer upper bounds for trace and Schur expression minus target."""
    lo = {k: SCALE * left[k] // (right[0, 0] + TAIL) for k in KEYS}
    hi = {k: ceil_ratio(SCALE * (right[k] + TAIL), left[0, 0]) for k in KEYS}
    lo[0, 0] = hi[0, 0] = SCALE

    @lru_cache(None)
    def moment(i, j):
        """Upper bound on SCALE * abs(E[(cos - m)^i sin^j])."""
        lower = upper = 0
        for k in range(i + 1):
            power = i - k
            a = comb(i, k) * lo[1, 0] ** power * lo[k, j] // SCALE**power
            b = ceil_ratio(comb(i, k) * hi[1, 0] ** power * hi[k, j], SCALE**power)
            if power % 2:
                lower -= b
                upper -= a
            else:
                lower += a
                upper += b
        return max(abs(lower), abs(upper))

    c = max(
        -20 * SCALE // 1000,
        18 * SCALE // 1000 - ceil_ratio(36 * SCALE * (cell + 1) ** 2, 1000 * GRID**2),
    ) - 165 * SCALE // 100000
    lam = min(SCALE // 2, SCALE // 2 + c)
    for parity in (0, 1):
        r2 = r3 = b2 = b3 = w2 = 0
        k1 = moment(2 - 2 * parity, 2 * parity)
        for n in range(2, 7):
            for k in range(parity, n + 1, 2):
                numerator = comb(n, k) * 47 ** (n - 1)
                denominator = factorial(n) * 100 ** (n - 1)
                r = ceil_ratio(numerator * moment(2 * (n - k), 2 * k), denominator)
                b = ceil_ratio(
                    numerator * moment(n - k + 1 - parity, k + parity) ** 2,
                    SCALE * denominator,
                )
                if n == 2:
                    r2 += r
                    b2 += b
                else:
                    r3 += r
                    b3 += b
                    for j in range(parity, 3, 2):
                        w2 += ceil_ratio(
                            numerator * 47 * comb(2, j) * moment(n - k + 2 - j, k + j) ** 2,
                            200 * SCALE * denominator,
                        )

        determinant = (lam - r2) * (lam - r3) - w2 * SCALE
        if determinant <= 0 or lam <= r2 + r3:
            raise ArithmeticError(("Schur denominator", cell, parity))
        numerator = (
            (lam - r3) * b2
            + (lam - r2) * b3
            + 2 * (1 + isqrt(SCALE * b2 * b3 * w2))
        )
        excess = k1 + ceil_ratio(SCALE * numerator, determinant) - SCALE // 2 - c
        if r2 + r3 > 208 * SCALE // 1000 or excess > -4 * SCALE // 10000:
            raise ArithmeticError(("insufficient margin", cell, parity))
        yield r2 + r3, excess


def verify():
    left = integral(0)
    max_trace, max_excess = 0, -SCALE
    for cell in range(4 * GRID):
        right = integral(cell + 1)
        for trace, excess in check_cell(cell, left, right):
            max_trace = max(max_trace, trace)
            max_excess = max(max_excess, excess)
        left = right
    print(f"{4 * GRID} intervals, 2 parities, scale {SCALE}")
    print(f"trace <= {max_trace}/{SCALE}")
    print(f"Schur excess <= {max_excess}/{SCALE}")


if __name__ == "__main__":
    verify()
