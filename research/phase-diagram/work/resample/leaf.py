"""按 leaf.md 的两张参数图核对 XY 非孤立点的单星积分。"""

from fractions import Fraction as Q
from math import factorial
from functools import lru_cache

S = 2**92
J = 25
K = 24
L = 12


def atan(q):
    t = sum(Q((-1) ** k, (2 * k + 1) * q ** (2 * k + 1)) for k in range(40))
    return t, t + Q(1, 81 * q**81)


def pi():
    a, b = atan(5)
    c, d = atan(239)
    return 16 * a - 4 * d, 16 * b - 4 * c


PL, PU = pi()


def up(x):
    return -((-x.numerator) // x.denominator)


def mul(a, b):
    return -((-a * b) // S)


@lru_cache(None)
def moment(j, k, hi):
    # 角先验的 E[|X|^j Y^k]。hi 选择奇次矩中的 π 分母方向。
    assert k % 2 == 0
    if k:
        return Q(k - 1, j + k) * moment(j, k - 2, hi)
    if j >= 2:
        return Q(j - 1, j) * moment(j - 2, k, hi)
    return 2 / (PL if hi else PU) if j else Q(1)


def coefficient(j, k, sign):
    # 先处理 exp(0.46 X²)，把 c/3 与 b/3 的幂留在外面。
    m = sum(
        Q(23, 50) ** l / factorial(l) * moment(j + 2 * l, k + 4, sign > 0)
        for l in range(L + 1)
    )
    val = Q(3 ** (j + k), factorial(j) * factorial(k)) * (
        sign * m - (moment(j, k, False) / 5 if j == 0 else 0)
    )
    return up(S * val)


def w(j, sign):
    return [coefficient(j, k, sign) for k in range(0, K + 1, 2)]


base = [w(0, 0)] + [w(j, (-1) ** (j + 1)) for j in range(1, J + 1)]
second = w(2, 1)
fourth = w(4, 1)


def penalty(j):
    return [
        up(-S * Q(3 ** (j + k), 5 * factorial(j) * factorial(k)) * moment(j, k, False))
        for k in range(0, K + 1, 2)
    ]


p2, p4 = penalty(2), penalty(4)


def power(x, count):
    assert 0 <= x <= 1
    numer = x.numerator
    denom = x.denominator
    vals = [S]
    for _ in range(count):
        vals.append(vals[-1] * numer // denom)
    return vals


def subst(row, x):
    # 每行的幂近似误差不超过 J 个末位单位。
    assert len(row) == len(x)
    return -((-sum(r * (s if r < 0 else s + J) for r, s in zip(row, x))) // S)


@lru_cache(None)
def chart(u):
    n = (1 - u * u) / (1 + u * u)
    p = 2 * u / (1 + u * u)
    d = -Q(13, 100) - n * n / 5
    factor = up(S * sum(d**j / factorial(j) for j in range(13)))
    return n, p, factor


T = Q(117, 125)
ERR = up(S * Q(1, 10**9))
assert 1000 * (
    Q(23, 50) ** 13 / factorial(13) + Q(3**25, factorial(25))
) < Q(1, 10**9)
assert sum(Q(9, 4) ** k / factorial(k) ** 2 for k in range(8)) + 2 * Q(
    9, 4
) ** 8 / factorial(8) ** 2 < 5


@lru_cache(None)
def evaluate(kind, u, v):
    n, p, g = chart(u)
    if kind:
        m, q, _ = chart(v)
        c = T * (n + 2 * m)
        b = T * (p + 2 * q)
    else:
        c = T * (n + 2)
        b = T * p * v
    x = power(c / 3, J)
    y = power(b * b / 9, K // 2)
    vals = [subst(row, y) for row in base]
    z = subst([0] + vals[1:], x)
    z = vals[0] + mul(g, max(0, z)) + ERR
    # 在 0 至 c²/9 上取二次多项式的最大值。
    a = mul(g, subst(second, y)) + subst(p2, y) + ERR
    h = mul(g, subst(fourth, y)) + subst(p4, y) + ERR
    assert h < 0
    if a > 0:
        t = min(Q(a, -2 * h), c * c / 9)
        z += up(a * t + h * t * t)
    return z


def bound(kind, n, i, j):
    # 角点已留足双线性插值代价时结束，否则四等分。
    z = max(evaluate(kind, Q(i + x, n), Q(j + y, n)) for x in [0, 1] for y in [0, 1])
    if 2 * n * n * z + 525 * S < 0:
        return n
    assert n < 512, (kind, n, i, j, z / S)
    return max(bound(kind, 2 * n, 2 * i + x, 2 * j + y) for x in [0, 1] for y in [0, 1])


if __name__ == "__main__":
    for kind in [0, 1]:
        print(
            kind,
            max(bound(kind, 32, i, j) for i in range(32) for j in range(32)),
            evaluate.cache_info(),
            flush=True,
        )
