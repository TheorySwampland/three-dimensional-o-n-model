"""整数展开核对 moment.md 的六变量多项式。只用 Python 标准库。"""

from collections import Counter
from itertools import combinations_with_replacement, permutations
from math import comb, prod


class MomentPolynomial(Counter):
    """项 (i, j, ...) 表示原点矩的积，系数可带符号。"""

    def __mul__(self, other):
        if isinstance(other, int):
            return MomentPolynomial({a: v * other for a, v in self.items()})
        result = MomentPolynomial()
        for a, u in self.items():
            for b, v in other.items():
                result[tuple(sorted(a + b))] += u * v
        return result

    __rmul__ = __mul__

    def __pow__(self, n):
        result = MomentPolynomial({(): 1})
        for _ in range(n):
            result *= self
        return result

    def __add__(self, other):
        result = MomentPolynomial(self)
        result.update(other)
        return result

    def __neg__(self):
        return self * (-1)

    def __sub__(self, other):
        return self + (-1) * other


def homogenize():
    raw = [MomentPolynomial({(): 1})]
    raw += [MomentPolynomial({(j,): 1}) for j in range(1, 6)]
    m = raw[1]

    def centered(n):
        return sum(
            ((-1) ** j * comb(n, j) * m ** (n - j) * raw[j] for j in range(n + 1)),
            MomentPolynomial(),
        )

    v, q, r, s = (centered(n) for n in range(2, 6))
    form = m**2 * (q * s - r**2 + 4 * v**2 * r - 3 * v**4 - 4 * v * q**2)
    form = form - (m * q + 2 * v**2) * (v * r - v**3 - q**2)
    terms = Counter()
    for indices, coefficient in form.items():
        if coefficient:
            assert len(indices) <= 6 and sum(indices) == 10
            padded = (0,) * (6 - len(indices)) + indices
            for order in permutations(padded):
                terms[order] += coefficient
    return terms


def beta_factor(j):
    """第 j 阶矩乘共同分母后的系数，按 n 的次数升序。"""
    values = [1]
    for i in range(5):
        constant = 2 * i + (1 if i < j else 2)
        values = [
            constant * a + 2 * b for a, b in zip(values + [0], [0] + values)
        ]
    return values


def expand(terms, size):
    factors = [beta_factor(j) for j in range(6)]
    result = Counter()
    for powers in combinations_with_replacement(range(6), size):
        value = sum(
            weight * prod(factors[j][d] for j, d in zip(order, powers))
            for order, weight in terms.items()
        )
        if value:
            for indices in set(permutations(powers)):
                result[indices] = value
    return result


def use_gap(polynomial, i):
    """把 n_i 换成 n_{i-1} 加第 i 个间隔。"""
    result = Counter()
    for powers, coefficient in polynomial.items():
        if not coefficient:
            continue
        degree = powers[i]
        for j in range(degree + 1):
            adjacent = (powers[i - 1] + degree - j, j)
            result[powers[: i - 1] + adjacent + powers[i + 1 :]] += (
                comb(degree, j) * coefficient
            )
    return result


if __name__ == "__main__":
    polynomial = expand(homogenize(), 6)
    for index in range(5, 0, -1):
        polynomial = use_gap(polynomial, index)
    coefficients = list(polynomial.values())
    assert min(coefficients) >= 0
    positive = [v for v in coefficients if v > 0]
    print(len(positive), min(positive), polynomial[(0,) * 6])
