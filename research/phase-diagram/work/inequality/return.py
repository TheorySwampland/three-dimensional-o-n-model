"""八步初返和九步记忆的有理数证书。从本目录以 python -B 运行。"""

from collections import Counter
from fractions import Fraction as F
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "xy"))
from memory import canonical, next_step


def returns():
    # 用一维整数记三维格点，宽度 8 的盒中不会发生进位歧义。
    steps = (1, -1, 100, -100, 10000, -10000)
    counts, reach = Counter(), Counter()

    def visit(path):
        if path[-1] in steps:
            reach[len(path), max((x+50) % 100 - 50 for x in path)] += 1
        if path[-1] in steps and 1 in path:
            repeated = tuple(sorted(t for t in Counter(path).values() if t > 1))
            counts[len(path), repeated] += 1
        if len(path) < 8:
            for dx in steps:
                y = path[-1] + dx
                if y:
                    visit(path + [y])

    visit([0])
    assert [sum(v for (j, _), v in counts.items() if j == l)
            for l in (2, 4, 6, 8)] == [1, 13, 282, 7049]
    for d in range(1, 5):
        cost = sum((k-d+1)*mult*F(218, 1000)**l * F(559, 1000)**(l-1)
                   for (l, k), mult in reach.items() if l >= 4 and k >= d)
        assert 4*cost < F(3, 5)/6**d
    return counts


def transition():
    paths = {()}
    for _ in range(9):
        paths = {canonical(p + (s,)) for p in paths for s in next_step(p)}
    assert len(paths) == 39640
    indices = {p: i for i, p in enumerate(paths)}
    return [[indices[canonical(p[1:] + (s,))] for s in next_step(p)]
            for p in paths]


def estimate(m, x, y, q, z, s, paths, loops):
    x, y, q = F(x, 1000), F(y, 1000), F(q, 1000)
    z = F(z, 10000)
    assert z <= F(218, 1000)
    u = (m * F(218, 1000))**2 * (6 + 30*x)
    for d, a in ((m, x), (m+2, y)):
        assert a * ((d - 2*a/(1+a))/(1-a))**2 > u
        assert m/q > d
        assert (m/q - d)**2 > (1 + F(2, m))**2 * u*a
    p = sum(z**l * q**(l-1) * count /
            prod(1 + 2*q*j/m for t in ts for j in range(1, t))
            for (l, ts), count in loops.items())
    a = z*z*q + z**4 * q**3 * (2 + 5/(1 + 2*q/m))
    assert 7*p + 15*a < 1
    assert a >= F(s, 1000)*(1+p)
    lam = 47600 - 8*s
    assert z*F(lam, 10000) < 1+p

    # 取任意整数测试向量，最后一步逐行精确检验。
    vec = [1000000] * len(paths)
    den = [1000 + s*(5-len(row)) for row in paths]
    for _ in range(32):
        vec = [1000*sum(vec[j] for j in row)//d for row, d in zip(paths, den)]
    assert 1000*min(vec) > 138*max(vec)
    assert 5*min(v for v, row in zip(vec, paths) if len(row) == 5) > 3*max(vec)
    assert all(10000000 * sum(vec[j] for j in row) < lam*d*v
               for row, d, v in zip(paths, den, vec))
    print(m, z, "通过")


if __name__ == "__main__":
    paths, loops = transition(), returns()
    for args in [(3, 448, 231, 410, 2151, 19),
                 (4, 414, 251, 453, 2159, 21),
                 (5, 395, 265, 484, 2164, 23),
                 (6, 384, 276, 506, 2169, 24),
                 (7, 377, 283, 524, 2173, 25),
                 (10, 364, 298, 559, 2180, 28)]:
        estimate(*args, paths, loops)
