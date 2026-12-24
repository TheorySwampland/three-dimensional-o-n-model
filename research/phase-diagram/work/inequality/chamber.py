"""用整数多项式检验 weyl.md 中总次数有限的卷积。"""

from collections import defaultdict
from functools import cache
from math import comb, factorial


@cache
def moment(i, j):
    """球面偶矩去掉分母。k 为跨端点配对数。只在 i+j 为偶数时使用。"""
    return tuple(
        (
            k,
            factorial(i) * factorial(j)
            // (
                factorial((i - k) // 2)
                * factorial((j - k) // 2)
                * 2 ** ((i + j) // 2 - k)
                * factorial(k)
            ),
        )
        for k in range(i % 2, min(i, j) + 1, 2)
    )


@cache
def weight(a, b):
    """S^a T^b 在 x,y 中的次数对及系数。"""
    return tuple(
        (i + k, a - i + k, comb(a, i) * comb(b, k))
        for i in range(a + 1)
        for k in range(b + 1)
    )


@cache
def power(i, j):
    """将 i>j 时的两项对称和或 i=j 时的单项改用 S,T 表示。"""
    if i == j:
        return tuple((0, k, (-1) ** (j - k) * comb(j, k)) for k in range(j + 1))
    r = i - j
    return tuple(
        (
            r - 2 * p,
            k,
            (-1) ** ((j - k) % 2) * r * comb(r - p, p) * comb(j + p, k) // (r - p),
        )
        for p in range(r // 2 + 1)
        for k in range(j + p + 1)
    )


@cache
def denominator(h, k, total):
    """补到公共分母的乘子，在 N-2 中从低到高列系数。"""
    assert k <= h and h + k <= total
    poly = [1]
    for r in list(range(h, total)) + list(range(k, total // 2)):
        poly = [0] + poly
        for t in range(len(poly) - 1):
            poly[t] += (2 * r + 2) * poly[t + 1]
    return poly


def convolution(a, b, c, d):
    total = (a + c) // 2 + b + d
    raw = defaultdict(int)
    for i, j, f in weight(a, b):
        for k, l, g in weight(c, d):
            if (i + k) % 2:
                continue
            u, v = sorted(((i + k) // 2, (j + l) // 2), reverse=True)
            for p, r in moment(i, k):
                for q, s in moment(j, l):
                    if p >= q:
                        raw[u, v, p, q] += f * g * r * s

    expanded = defaultdict(int)
    for (u, v, p, q), value in raw.items():
        for i, j, w in power(p, q):
            expanded[u, v, i, j] += value * w

    result = defaultdict(int)
    for (u, v, i, j), value in expanded.items():
        if value:
            for k, w in enumerate(denominator(u, v, total)):
                result[i, j, k] += w * value
    return result


def verify(limit):
    count = terms = checksum = 0
    for m in range(limit + 1):
        for n in range(m, limit + 1, 2):
            for b in range(m // 2 + 1):
                for d in range(b if m == n else 0, n // 2 + 1):
                    poly = convolution(m - 2 * b, b, n - 2 * d, d)
                    assert all(coefficient >= 0 for coefficient in poly.values())
                    count += 1
                    terms += sum(coefficient > 0 for coefficient in poly.values())
                    checksum += sum(poly.values())
    print(limit, count, terms, checksum)


if __name__ == "__main__":
    verify(24)
