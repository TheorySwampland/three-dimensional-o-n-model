"""只用有理数核对 double.md 中的有限和。运行 uv run transfer.py。"""

from fractions import Fraction
from math import comb, factorial


def walk_sum(n_max):
    return sum(
        Fraction(
            comb(2 * n, n)
            * sum(comb(n, r) ** 2 * comb(2 * r, r) for r in range(n + 1)),
            36**n,
        )
        for n in range(n_max + 1)
    )


def bessel_bound(n, x):
    """返回 I_n(x) 的有理上下界。"""
    terms = [
        (x / 2) ** (n + 2 * j) / (factorial(j) * factorial(n + j))
        for j in range(13)
    ]
    low = sum(terms)
    ratio = (x / 26) ** 2
    return low, low + terms[-1] * ratio / (1 - ratio)


def check_bessel(table, base, x, power):
    den = bessel_bound(0, x)[0]
    assert table[0] == base
    for n, value in enumerate(table[1:], 1):
        assert bessel_bound(n, x)[1] <= den * Fraction(value, base) ** power


def test(a, c):
    key = tuple(sorted((abs(a), abs(c)), reverse=True))
    return {(1, 1): 100, (2, 0): 84, (2, 1): 78}.get(key, 60)


def row_bound(a, c, power, u, q):
    num = sum(
        (q[abs(n - a)] * q[abs(m - c)]) ** power
        * u[abs(n)]
        * u[abs(m)]
        * (test(n, m) if power == 1 else 1)
        for n in range(-4, 5)
        for m in range(-4, 5)
        if abs(n) + abs(m) >= 2
    )
    den = 10 ** (12 + 8 * power) * (test(a, c) if power == 1 else 1)
    return Fraction(num, den)


def main():
    walk = walk_sum(144)
    assert walk < Fraction("1.47761")
    print("p_0 + ... + p_288 <", Fraction("1.47761"))

    b = Fraction("0.507")
    q = [10000, 8381, 5545, 3100, 1524, 675, 275, 104, 37]
    u = [1000000, 245689, 30813, 2590, 164]
    check_bessel(q, 10**4, 4 * b, 2)
    check_bessel(u, 10**6, b, 1)
    tail = 4 * Fraction(5, 3) * (b / 2) ** 5 / (120 * (1 - b / 12))
    assert tail < Fraction("0.000062")
    for p, cap in [(1, "0.221"), (2, "0.157")]:
        bound = max(
            row_bound(a, c, p, u, q)
            for a in range(5)
            for c in range(a + 1)
            if a + c >= 2
        )
        whole = bound + tail * (Fraction(5, 3) if p == 1 else 1)
        assert whole < Fraction(cap)
        print(f"p = {p}, sup Tr/r <= {whole} < {cap}")


if __name__ == "__main__":
    main()
