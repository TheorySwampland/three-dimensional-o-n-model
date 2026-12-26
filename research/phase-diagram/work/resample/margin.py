"""margin.md 低阶双副本的三对角证书，只用整数和有理数。"""

from fractions import Fraction as F
from itertools import accumulate
from math import comb, factorial, prod
from operator import mul


# 只需合并至总次数 M-1，第 S 次及以上本来即逐项非负。
S = 7
M = 14
C = F(1, 500)
PRECISION = 10**9


def constants(n: int) -> tuple[F, F]:
    top = F(477, 1000) if n == 2 else F(253 * n, 1000)
    for limit, b in ((2, 68), (3, 63), (4, 60), (5, 58), (6, 56),
                     (9, 54), (14, 52), (19, 50), (27, 49), (33, 48)):
        if n <= limit:
            return top, F(b, 4)
    raise ValueError(n)


def check_high(n: int, j: int, maximum: F) -> None:
    """全部 s≥S 的三对角归一化非对角元绝对值至多 1/2。"""
    v = n - 1 + 2 * j
    e = int(n >= 3)
    q = max(1, F(v + S - e, n + S + j))
    upper = maximum**2 * (j + 1) * q * (v + S)
    bound = ((v + 2 * S + 3) * (v - e)
             * ((1 - C) * (v + S) - j)
             * ((1 - C) * (v + S + 2) - j - 1))
    if upper > bound:
        raise ArithmeticError((n, j, upper, bound))


def double_factor(n: int, k: int) -> list[int]:
    return [1, *accumulate(range(n, n + 2 * k, 2), mul)]


def row_coeff(n: int, p: int, length: int):
    """各 (i,j) 的 A_l,Q_l。共同分母按 l 选取。"""
    radial = double_factor(p, M)
    sphere = double_factor(n, length + M)
    a, q = {}, {}
    den = [sphere[M + l]**2 * C.denominator
           * prod(range(n - 1 + 2 * l, n - 1 + 2 * l + M))
           for l in range(length + 1)]
    for d in range(1, M + 1):
        base = [comb(n + d + 2 * l - 2, l) for l in range(length + 1)]
        v = [n + d - 2 + 2 * l for l in range(length + 1)]
        scale = [den[l] // (C.denominator * v[l]) for l in range(length + 1)]
        moments = [[base[l] * radial[r] * radial[d - r]
                    * (scale[l] // (sphere[r + l] * sphere[d - r + l]))
                    for l in range(length + 1)] for r in range(d + 1)]
        for j in range((d - 1) // 2 + 1):
            i = d - 1 - j
            # 带号半径的奇奇积先作符号平均，读 (R^r U^(d-r)) 的系数。
            alpha = [2 * r * sum((-1)**h * comb(2 * j + 1, h)
                                 * comb(2 * i - 2 * j, 2 * (d - r - h))
                                 for h in range(2 * j + 2)
                                 if 0 <= d - r - h <= i - j)
                     for r in range(1, d + 1)]
            z = [sum(t * moments[r][l] for r, t in enumerate(alpha, 1))
                 for l in range(length + 1)]
            if min(z) <= 0:
                raise ArithmeticError((n, p, d, j))
            a[i, j] = [z[l] * ((C.denominator - C.numerator) * v[l]
                                - C.denominator * l) for l in range(length + 1)]
            q[i, j] = [z[l] * C.denominator * l for l in range(length + 1)]
            a[j, i] = a[i, j]
            q[j, i] = q[i, j]
    return den, a, q


def check(n: int, p: int) -> None:
    top, b = constants(n)
    length = int(b * top / (1 - 2 * C)) + 2
    for j in range(length):
        check_high(n, j, b * top)
    den, a, q = row_coeff(n, p, length)
    grid = [F(i, 20) * top for i in (0, 12, 14, 16, 18, 19, 20)]
    for start, end in zip(grid, grid[1:]):
        z = start * F(99, 100) * F(3, 2)
        coeff = [factorial(M) // factorial(d) * z.numerator**d
                 * z.denominator**(M - d) for d in range(M + 1)]
        half = b * end / 2
        for s in range(S):
            for j in range(s // 2 + 1):
                i = s - j
                weights = [(coeff[r] * coeff[u], (i + r, j + u))
                           for r in range(M - s)
                           for u in range(M - s - r)]
                az = [sum(w * a[v][l] for w, v in weights)
                      for l in range(length + 1)]
                qz = [sum(w * q[v][l] for w, v in weights)
                      for l in range(length + 1)]
                # 将各正主元下舍入至 PRECISION 分之一的整数倍。
                last = PRECISION
                for l in range(length):
                    num = (half.numerator**2 * qz[l + 1]**2
                           * den[l] * PRECISION**2)
                    div = (half.denominator**2 * az[l] * az[l + 1]
                           * den[l + 1] * last)
                    last = PRECISION - (num + div - 1) // div
                    if last <= 0 or (l + 1 == length and last * 2 < PRECISION):
                        raise ArithmeticError((n, p, end, i, j, l))


if __name__ == '__main__':
    for dimension in range(2, 34):
        for axes in range(1, min(dimension, 3)):
            check(dimension, axes)
        print(f"N={dimension:2}  T,B={constants(dimension)}  通过", flush=True)
