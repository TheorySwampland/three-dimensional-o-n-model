"""Certify a non-real winding zero for the four-by-four-by-four periodic XY model.

Run with uv run winding.py. All inequalities use rational interval arithmetic.
See winding.md for the analytic reduction and the remainder estimate.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import comb, factorial


class Interval:
    """Closed rational intervals with outward rounding after each operation."""

    scale = 10**24

    def __init__(self, lo, hi=None):
        if hi is None:
            hi = lo
        assert lo <= hi
        k = self.scale
        self.lo = Q((lo * k) // 1, k)
        self.hi = Q(-((-hi * k) // 1), k)

    @staticmethod
    def coerce(x):
        return x if isinstance(x, Interval) else Interval(x)

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __add__(self, other):
        other = self.coerce(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __mul__(self, other):
        other = self.coerce(other)
        values = [a * b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Interval(min(values), max(values))

    __rmul__ = __mul__

    def bound(self):
        return max(abs(self.lo), abs(self.hi))


def column(x, r):
    # Terms at the two possible endpoint values, and everywhere between them,
    # form an alternating sum with decreasing moduli from k=1 onward.
    assert -2 < x.lo <= x.hi < -1
    assert 0 <= r < 4
    ans = Interval(0)
    power = Interval(1)
    for k in range(13):
        ans += power * Q(1, factorial(k) ** 4 * (k + 1) ** r)
        power *= x
    tail = Q(2**13, factorial(13) ** 4)
    return ans + Interval(-tail, tail)


def trace_weight():
    left = Q("-1.070707774433622")
    right = Q("-1.070707774433620")
    assert column(Interval(left), 0).hi < 0 < column(Interval(right), 0).lo
    root = Interval(left, right)
    values = [Interval(0)] + [column(root, r) for r in range(1, 4)]
    matrix = [
        [
            values[(j - i) % 4] * (root if j < i else 1) * Q(1, 4)
            for j in range(4)
        ]
        for i in range(4)
    ]
    power = [[Interval(int(i == j)) for j in range(4)] for i in range(4)]
    weight = {}
    for length in range(1, 17):
        power = [
            [
                sum(power[i][k] * matrix[k][j] for k in range(4))
                for j in range(4)
            ]
            for i in range(4)
        ]
        if length % 2 == 0:
            weight[length] = sum(power[i][i] for i in range(4))
    return weight


def neighbours(vertex):
    i, j = divmod(vertex, 4)
    return tuple(
        4 * ((i + a) % 4) + (j + b) % 4
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))
    )


ADJ = tuple(neighbours(v) for v in range(16))


@cache
def cover(mask):
    """Count permutations by the tuple of their nontrivial orbit lengths."""
    if not mask:
        return Counter({(): 1})
    first = (mask & -mask).bit_length() - 1
    left = mask ^ (1 << first)
    answer = cover(left).copy()  # fixed point

    def extend(v, available, length):
        for w in ADJ[v]:
            if w == first:
                assert length % 2 == 0
                for tag, count in cover(available).items():
                    answer[tuple(sorted((*tag, length)))] += count
            elif available & (1 << w):
                extend(w, available ^ (1 << w), length + 1)

    extend(first, left, 1)
    return answer


def polynomial():
    weight = trace_weight()
    counts = cover((1 << 16) - 1)
    assert counts[()] == 1 and counts[(2,)] == 32
    p = [Interval(0) for _ in range(9)]
    for tag, count in counts.items():
        factor = Interval(count)
        for length in tag:
            factor *= weight[length]
        p[8 - sum(tag) // 2] += factor
    return p


def main():
    p = polynomial()
    # Translate p(X) by a rational complex centre. Powers have exact fractions.
    x, y = Q("1.3624"), Q("0.7108")
    powers = [(Q(1), Q(0))]
    for _ in range(8):
        a, b = powers[-1]
        powers.append((a * x - b * y, a * y + b * x))
    translated = []
    for j in range(9):
        a, b = Interval(0), Interval(0)
        for k in range(j, 9):
            c, d = powers[k - j]
            w = p[k] * comb(k, j)
            a += w * c
            b += w * d
        translated.append((a, b))

    upper = [a.bound() + b.bound() for a, b in translated]
    assert upper[0] < Q(1, 5000)
    assert translated[1][1].hi < -5
    assert max(upper[2:]) < 100
    radius = Q(1, 1000)
    nonlinear = sum(upper[k] * radius**k for k in range(2, 9))
    margin = 5 * radius - upper[0] - nonlinear
    assert margin > Q(1, 250)
    assert 3**131 < 10**63
    eta = Q(1, 10**100)
    tail = 10**63 * 100**17 * eta / (4**16 * (1 - 100 * eta))
    assert tail < Q(1, 1000)
    print("Certified boundary margin > 1/250")
    print("Certified analytic remainder < 1/1000 for 0 < beta/2 <= 10^(-100)")


if __name__ == "__main__":
    main()
