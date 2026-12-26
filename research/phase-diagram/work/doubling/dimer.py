"""相邻两颗未读自旋，温度得分的混合差。全程使用有理数。"""

from fractions import Fraction
from math import comb, factorial

degree = 100
f = [factorial(n) for n in range(degree + 2)]


def coefficient():
    z = [Fraction(0)] * (degree + 1)
    x = z.copy()
    xy = z.copy()
    for k in range(degree // 2 + 1):
        for j in range(k // 2 + 1):
            for h in range(k - 2 * j + 1):
                ell = 2 * j + h
                for i in range((degree - 2 * k - h) // 2 + 1):
                    n = 2 * k + 2 * i + h
                    a = i + j + h
                    weight = Fraction(
                        comb(k, ell) * 18 ** (k - ell) * 2**ell
                        * f[ell] * f[a] * 17 ** (i + j) * 30**h,
                        f[2 * k + 1] * f[2 * a + 1] * f[i] * f[j] * f[h],
                    )
                    u = Fraction(8 * i, 17) + Fraction(4 * h, 15)
                    v = (Fraction(8 * j, 17) + Fraction(4 * h, 15)
                         + Fraction(8 * (k - ell), 18))
                    z[n] += weight
                    x[n] += weight * u
                    xy[n] += weight * (u * v - Fraction(h, 225))
    return z, x, xy


def dilate(a):
    return [n * c for n, c in enumerate(a)]


def product(a, b, *rest):
    p = [sum(x * y for x, y in zip(a, b[n::-1])) for n in range(degree + 1)]
    return product(p, *rest) if rest else p


def check():
    z, x, xy = coefficient()
    h = [a - b - 2 * c + 2 * d for a, b, c, d in zip(
        product(z, z, dilate(xy)), product(z, xy, dilate(z)),
        product(z, x, dilate(x)), product(x, x, dilate(z)),
    )]
    assert [n for n, a in enumerate(h) if a > 0] == [3, 5, 7, 9]
    assert [n for n, a in enumerate(h[:10]) if a < 0] == [6, 8]
    assert 5 * h[5] > sum((10 - n) * max(0, -h[n]) for n in range(10))
    t = Fraction(309, 500)
    assert sum(c * t**n for n, c in enumerate(h)) < -Fraction(1, 30)
    n = degree + 1
    assert Fraction(12 * n**3 * 30 ** (n - 2), f[n]) < Fraction(1, 10**6)
    print("0.618 <= t <= 1 verified")


if __name__ == "__main__":
    check()
