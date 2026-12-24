"""normal.md 的标量比较，仅用有理数。运行 uv run --no-project python -B normal.py。"""

from fractions import Fraction as F
from math import comb

from transfer import bessel_bound, walk_sum


def marked_moment(n):
    return F(comb(2 * n, n), 4**n * (n + 1))


def green():
    assert walk_sum(400) < F("1.49308")
    assert 1 + F(3, 8 * 401) + F(1, 10**6) < F("1.00094")
    assert 4**2 * (3 / (4 * F("3.14"))) ** 3 * F("1.00094") ** 6 < (
        20 * F("0.02342")
    ) ** 2
    total = 0
    for n in range(15):
        moment = sum(
            comb(n, i)
            * comb(n - i, j)
            * marked_moment(i)
            * marked_moment(j)
            * marked_moment(n - i - j)
            for i in range(n + 1)
            for j in range(n - i + 1)
        ) / 3**n
        total += (n + 1 - 12 * F(".124")) * moment
    assert total > F(".001")
    print("格林值与交错频率系数通过")


def projection():
    b = F(".477")
    r, s, t = F(".231965"), F(".118136"), F(".079126")
    for n, v in enumerate((r, s, t)):
        assert bessel_bound(n + 1, b)[1] < v * bessel_bound(n, b)[0]
    cap = F("2.155")
    assert (
        1 / b + F(".005") * r + s / 2 - F(".062") * (1 - 2 * r / b)
        < cap
    )
    assert (
        F("1.005") / b + (r + t) / 4 + F(".005") * s
        - F(".062") * (1 - 2 * s / b)
        < cap
    )
    assert (
        F("1.510") / b + b / 16 + b / 32 + F(".005") * b / 6
        - F(".062") * (1 + 4 / b**2 - F(1, 3))
        < cap
    )
    assert F(".505") / b < F(".248") * 2 / b**2
    print("完整法向投影通过")


def contradiction():
    beta, c, t = F(".477"), F(".5055"), F(".124")
    g, k = F(".34314"), F(".061385")
    bound = lambda z: 1 - z / 3 + (c * z - 1) / (6 * t)
    assert c > 2 * t and bound(F("2.155")) < F(".41")
    assert k - 2 * k**2 / 3 > g**2 / 2
    assert (1 + g) * (1 - 1 / (3 * beta)) > g + k
    assert bound(F("2.155") - F(".505") * g + F(".062") * k) < F(".343107")
    print("近邻读数矛盾通过")


if __name__ == "__main__":
    green()
    projection()
    contradiction()
