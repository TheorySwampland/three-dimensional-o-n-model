"""用有理系数和向上取整验证 branch.md 的单点界。"""

from fractions import Fraction
from math import comb, factorial


ORDER = 90
SCALE = 1 << 112
DEGREE = 80


def arctangent_interval(q):
    lower = sum(
        Fraction((-1) ** k, (2 * k + 1) * q ** (2 * k + 1)) for k in range(60)
    )
    return lower, lower + Fraction(1, 121 * q**121)


def pi_upper():
    _, a = arctangent_interval(5)
    b, _ = arctangent_interval(239)
    return 16 * a - 4 * b


def ceiling(x):
    return -((-x.numerator) // x.denominator)


def scaled_power(n, d):
    # 第 k 项是 SCALE * (n/d)^k 的下界，误差不超过 k。
    assert 0 <= n <= d
    values = [SCALE]
    for _ in range(ORDER):
        values.append(values[-1] * n // d)
    return values


def coefficient(dimension, radius, target):
    # t[j] 是 R^j E|X|^j / j!。奇 j 只乘非正系数，故用下界。
    t = [Fraction(1)]
    if dimension % 2:
        moment = Fraction(1, 2)
        for k in range(3, dimension, 2):
            moment *= Fraction(k, k + 1)
        t.append(radius * moment)
    else:
        moment = Fraction(2)
        for k in range(2, dimension, 2):
            moment *= Fraction(k, k + 1)
        t.append(radius * moment / pi_upper())
    for j in range(2, ORDER + 1):
        t.append(t[j - 2] * radius**2 / (j * (dimension + j - 2)))

    first, second = [], []
    for j in range(ORDER + 1):
        value = t[j]
        row, other = [], []
        factor = (-1) ** j * (2 - 3 * Fraction(2, 3) ** j)
        for k in range(0, ORDER + 1, 2):
            ratio = Fraction(
                (dimension - 1 + k) * (dimension + 1 + k),
                (dimension + j + k) * (dimension + j + k + 2),
            )
            row.append(ceiling(SCALE * value * (ratio - target)))
            other.append(ceiling(SCALE * value * ratio * factor))
            value *= radius**2 / ((k + 2) * (dimension + j + k))
        if not j % 2:
            first.append(row)
        second.append(other)
    return first, second


def multiply(coefficient_upper, power_lower):
    return coefficient_upper * (
        power_lower if coefficient_upper < 0 else power_lower + ORDER
    )


def evaluate(table, y, x, step):
    # 按横向和纵向的幂依次代入，结果已乘 SCALE^3。
    values = []
    for j, row in enumerate(table):
        inner = sum(multiply(a, b) for a, b in zip(row, y, strict=True))
        values.append(multiply(inner, x[j * step]))
    return values


def verify(dimension, grid):
    radius = Fraction(1518 * dimension, 1000)
    error = (68 * radius**2 + 32 * radius) / (8 * grid**2)
    threshold = Fraction((dimension - 1) * 100000, 476 * 253 * dimension) ** 2
    target = threshold - error - Fraction(1, 4000)
    assert 0 < target < 1
    first, second = coefficient(dimension, radius, target)
    tail = Fraction(1, 10**10)
    assert 100 * radius ** (ORDER + 1) / factorial(ORDER + 1) * 10**7 < tail
    unit = factorial(DEGREE)
    rows = [
        [
            comb(i, k) * (unit // comb(DEGREE, k))
            for k in range(min(i, ORDER // 2) + 1)
        ]
        for i in range(DEGREE + 1)
    ]
    largest = None
    for j in range(grid + 1):
        d = grid * grid + j * j
        x = scaled_power(grid * grid - j * j, d)
        y = scaled_power(2 * grid * j, d)[::2]
        a = evaluate(first, y, x, 2)
        b = sum(evaluate(second, y, x, 1)) + ceiling(SCALE**3 * tail)
        maximum = max(
            sum(u * v for u, v in zip(a, row)) + b * unit for row in rows
        )
        if largest is None or maximum > largest:
            largest = maximum
    assert 20 * largest < -unit * SCALE**3
    print(dimension, grid, ceiling(Fraction(1000 * largest, unit * SCALE**3)))


if __name__ == "__main__":
    for dimension, grid in enumerate((100, 125, 170, 200, 260, 330, 450, 625, 1300), 2):
        verify(dimension, grid)
