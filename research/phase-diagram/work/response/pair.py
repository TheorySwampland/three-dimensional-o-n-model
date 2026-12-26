"""首次返回与边界费用的有理数检验。与 pair.cpp 同目录运行。"""
from collections import Counter
from fractions import Fraction as F
from math import isqrt, prod
from pathlib import Path
import runpy


def check_boundary():
    steps = (1, -1, 100, -100, 10000, -10000)
    reach = Counter()

    def visit(path):
        if path[-1] in steps:
            reach[len(path), max((x+50) % 100 - 50 for x in path)] += 1
        if len(path) < 8:
            for dx in steps:
                y = path[-1] + dx
                if y:
                    visit(path + [y])

    visit([0])
    for d in range(1, 5):
        cost = sum((k-d+1)*mult*F(220, 1000)**l * F(570, 1000)**(l-1)
                   for (l, k), mult in reach.items() if l >= 4 and k >= d)
        assert 4*cost < F(33, 100)/6**d


def lower_bound(m, h):
    # Q_m(h) 的分子截至 32，分母以等比级数补尾。
    a = F(m, 2)
    num, den, term = 0, 0, 1
    for k in range(33):
        num += term * (a/(a+k)-1/(a+k+1))
        den += term
        ratio = h/(4*(k+1)*(a+k+1))
        term *= ratio
    assert ratio < 1
    return num/(den + term/(1-ratio))


def check(m, x, y, q, w, z0, loops):
    v = F(218 if m < 5 else 220, 1000)
    cross = F(isqrt(x*y*10**12)+1, 10**9)
    x, y, q, w = (F(j, 1000) for j in (x, y, q, w))
    z = F(z0, 10000)
    assert z < v and cross**2 > x*y
    assert q <= F(570, 1000)
    u = (m*v)**2 * (6 + 30*x)
    for d, a in ((m, x), (m+2, y)):
        assert a * ((d - 2*a/(1+a))/(1-a))**2 > u
        assert m/q > d and (m/q - d)**2 > (1+F(2, m))**2 * u*a
    if m < 12:
        h = (m*v)**2 * (6+12*x+16*cross+2*y)
        assert lower_bound(m, h) > w
    else:
        assert q == w
    p = sum(z**l * q**(l-1) * count /
            prod(1 + 2*q*j/m for t in ts for j in range(1, t))
            for (l, ts), count in loops.items()) + (w-q)*z*z
    a = z*z*w + z**4 * q**3 * (2 + 5/(1 + 2*q/m))
    assert 7*p + 15*a < 1
    assert a >= F(21, 1000)*(1+p)
    assert z*F(47137, 10000) < 1+p
    print(m, z, "通过")


if __name__ == "__main__":
    check_boundary()
    directory = Path(__file__).resolve().parents[1]
    loops = runpy.run_path(str(directory / "inequality/return.py"))["returns"]()
    for args in [(3, 448, 231, 410, 448, 2170),
                 (4, 414, 251, 453, 487, 2177),
                 (5, 400, 270, 481, 511, 2181),
                 (6, 389, 280, 503, 530, 2185),
                 (7, 381, 288, 520, 546, 2188),
                 (8, 376, 294, 534, 557, 2190),
                 (9, 372, 299, 546, 567, 2193),
                 (10, 368, 302, 555, 575, 2195),
                 (11, 366, 306, 563, 582, 2196),
                 (12, 364, 309, 570, 570, 2196)]:
        check(*args, loops)
