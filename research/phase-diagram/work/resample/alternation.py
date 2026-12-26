"""用有理区间验证 alternation.md 的单点界。"""

from fractions import Fraction as F
from channel import ratio_at


def ceiling(n: int) -> F:
    return {2: F(477, 1000), 3: F(759, 1000), 4: F(1012, 1000)}.get(
        n, F(255 * n, 1000)
    )


def verify(n: int, left: F, right: F, depth: int = 0) -> tuple[int, int]:
    hi = ratio_at(n, right)
    lo = ratio_at(n, left)
    m = right * hi[0][1]
    delta = m - left * lo[1][0]
    c = 6 * ceiling(n)
    raw = delta * (right + c * (1 + m)) / 2
    if n == 3:
        approved = raw < F(10095, 10000) and delta * (right + c * m) / 2 < F(68, 100)
    else:
        approved = raw < F(1999, 2000)
    if approved:
        return 1, depth
    if depth >= 22:
        raise ArithmeticError((n, left, right))
    center = (left + right) / 2
    a, i = verify(n, left, center, depth + 1)
    b, j = verify(n, center, right, depth + 1)
    return a + b, max(i, j)


if __name__ == "__main__":
    for n in range(2, 20):
        count, depth = verify(n, F(0), 24 * ceiling(n))
        print(f"N={n:2}  区间数 {count:4}  最大深度 {depth}")
