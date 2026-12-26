"""用有理区间证明 channel.md 的单点不等式，2 ≤ N ≤ 19。"""

from fractions import Fraction as F
from functools import lru_cache


@lru_cache(maxsize=16)
def ratio_at(n: int, h: F) -> tuple[tuple[F, F], ...]:
    """m_j(h)/h 的包围值，依次返回 j=n,n+2,n+4。"""
    # R_j = 1/(j+h² R_{j+2})。只对最深处使用 0 ≤ R_j ≤ 1。
    size = 10**16
    p = h.numerator**2
    q = h.denominator**2
    low, high = 0, size
    answer = []
    for j in range(n + 96, n - 1, -2):
        base = j * q * size
        num = q * size**2
        low, high = num // (base + p * high), 1 + num // (base + p * low)
        if j <= n + 4:
            answer.append((F(low, size), F(high, size)))
    return tuple(reversed(answer))


def upper(n: int, left: F, right: F) -> F:
    # R_j(h) 递减，m_j(h) 递增。
    lo = ratio_at(n, left)
    hi = ratio_at(n, right)
    m = [right * y for x, y in hi]
    diff = m[0] - left * lo[1][0]
    c = F(153 * n, 200)
    w1_up = c * lo[0][1]
    w1_dn = c * hi[0][0]
    w2_up = F(3, 2) * c * w1_up * lo[1][1]
    w2_dn = F(3, 2) * c * w1_dn * hi[1][0]
    moment = (m[0] + w1_up * m[1] + w2_up * m[2]) / (1 + w1_dn + w2_dn)
    return diff * (right + 2 * c * (1 + moment))


def verify(n: int, left: F, right: F, depth: int = 0) -> tuple[int, int]:
    if upper(n, left, right) < F(1999, 1000):
        return 1, depth
    if depth >= 22:
        raise ArithmeticError((n, left, right))
    center = (left + right) / 2
    a, i = verify(n, left, center, depth + 1)
    b, j = verify(n, center, right, depth + 1)
    return a + b, max(i, j)


if __name__ == "__main__":
    for n in range(2, 20):
        count, depth = verify(n, F(0), F(153 * n, 50))
        print(f"N={n:2}  区间数 {count:4}  最大深度 {depth}")
