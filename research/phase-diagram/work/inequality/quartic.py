# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""交错图的三阶矩阵及四次式证书。推导见 quartic.md。"""

from fractions import Fraction
from itertools import combinations, product
from math import isqrt, prod

from flint import fmpz_mpoly_ctx


ring = fmpz_mpoly_ctx.get(["a", "r", "b", "s", "c", "x"])
a, r, b, s, c, x = ring.gens()
zero = ring.constant(0)


class Row(list):
    def __add__(self, other):
        return Row(y + z for y, z in zip(self, other))

    def __neg__(self):
        return Row(-z for z in self)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, factor):
        return Row(z * factor for z in self)

    __rmul__ = __mul__


e, t, v = (Row(y) for y in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))


def cross(u, w):
    return Row(u[i - 2] * w[i - 1] - u[i - 1] * w[i - 2] for i in range(3))


def adjugate(matrix):
    columns = [cross(matrix[i - 2], matrix[i - 1]) for i in range(3)]
    return [Row(row) for row in zip(*columns)]


def multiply(left, right):
    return [sum((y * z for y, z in zip(row, right)), Row([0, 0, 0])) for row in left]


def primitive(matrix):
    factor = zero
    for row in matrix:
        for value in row:
            factor = factor.gcd(value)
    return [Row(z // factor for z in row) for row in matrix]


def transfer(m):
    p = prod(m)
    q = sum(prod(batch) for batch in combinations(m, 3))
    u = sum(prod(batch) for batch in combinations(m, 2))
    d = sum(m)
    k = d - 2 * c - 1
    h = k + c
    g = 2 * p * (c + 1) + c**2 * (u - q) - 2 * c * q
    j = -q + (2 * c + 1) * u - c * (c + 2) * d + c**2
    # 依次为 K E[t²], K E[tv], 2HK E[v²] 的系数行
    tt = g * e + j * t + 2 * h * v
    tv = -p * c**2 * e + p * t + (j + u - q) * v
    vv = p * tt - p * c**2 * k * t - (q - u) * tv - g * k * v
    z = m[0] ** 2
    return [
        2 * h * k * (z**2 * e - z * t + v),
        2 * h * (z**2 * k * t - z * tt + tv),
        2 * h * (z**2 * k * v - z * tv) + vv,
    ]


def coordinates(m):
    k, l = m[2:]
    z = k * (k - c) * l * (l - c) * e + v + k * l * (t - c**2 * e)
    first = (k + l) * (k + l - c) * v
    last = first + (c + 1) * z - (k + l) * (k * l * (t - c**2 * e) + 2 * v)
    return [first, (c + 1) * z - first - last, last]


def shift(poly):
    return poly.compose(a + 2, a + 2 + r, a + 3 + b, a + 3 + b + s, c + 1, x)


def positive(poly):
    f = shift(poly)
    assert f(0, 0, 0, 0, 0, 0) > 0
    assert all(value >= 0 for _, value in f.terms())


def inverse():
    m = [a + c, r + c, b + c + 1, s + c + 1]
    w = coordinates(m)
    wt = multiply(w, transfer(m))
    # 求候选逆矩阵，以下再直接乘回核对
    matrix = primitive(adjugate(primitive(multiply(wt, adjugate(w)))))
    actual = multiply(matrix, wt)
    factor = actual[0][2] // w[0][2]
    assert actual == [row * factor for row in w]
    positive(factor)
    for row in matrix:
        for entry in row:
            positive(entry)
    print("三阶矩阵及正因子通过")
    return matrix


def determinant(column):
    first, middle, last = column
    return 4 * a * b * first * last - (a + c) * (b + c) * middle**2


def certificate(poly):
    # 先留出一个纯 a² 项。此处 a 是原参数减二。
    p = {key: int(value) for key, value in (poly - a**2).terms()}
    negative = [k for k in p if p[k] < 0]

    def candidates(k):
        for step in product((-1, 0, 1), repeat=5):
            for j in (0, 1, 2):
                delta = step + (j,)
                left = tuple(y - z for y, z in zip(k, delta))
                if p.get(left, 0) <= 0:
                    continue
                right = tuple(y + z for y, z in zip(k, delta))
                if p.get(right, 0) > 0:
                    yield left, right

    def score(pair):
        return p[pair[0]] * p[pair[1]]

    # 排序只用于寻找系数拆分，所有证书条件在下面逐个断言
    choices = {k: sorted(set(candidates(k))) for k in negative}
    order = sorted((Fraction(max(map(score, choices[k])), p[k] ** 2), k) for k in negative)
    for _, k in order:
        left, right = max(choices[k], key=score)
        need = p[k] ** 2
        assert left != right and 4 * score((left, right)) >= need
        assert all(i + j == 2 * m for i, j, m in zip(left, right, k))
        u = max(1, isqrt(need * p[left] // (4 * p[right])))
        w = (need + 4 * u - 1) // (4 * u)
        if w > p[right]:
            w = p[right]
            u = (need + 4 * w - 1) // (4 * w)
        assert 0 < u <= p[left] and 0 < w <= p[right] and 4 * u * w >= need
        p[left] -= u
        p[right] -= w
        p[k] = 0
    assert all(value >= 0 for value in p.values())
    print("四次式的单项式总数", len(p), "均值不等式次数", len(order))


def check():
    matrix = inverse()
    positive(determinant([row[2] for row in matrix]))
    ray = [(a - 2) * b, 2 * x * (a - 2) * b, x**2 * (a - 2 + c) * (b + c)]
    column = [sum(y * z for y, z in zip(row, ray)) for row in matrix]
    d = determinant(column)
    weight = 4 * c * (b + c) * (a + c) * (a + b + c + 1) * a**2
    quotient = d // weight
    assert d == weight * quotient
    certificate(shift(quotient))


if __name__ == "__main__":
    check()
