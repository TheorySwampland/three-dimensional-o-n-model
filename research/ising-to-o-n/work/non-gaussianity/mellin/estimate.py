# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""半球权的有限阶比较。见 cylinder.md 和 estimate.md。"""

from math import factorial
from flint import acb, arb, arb_mat, ctx, fmpq, fmpq_poly

ctx.prec = 140
M = 20
J = 50
lam = fmpq(15, 8)
a = 3 - lam
step = fmpq(1, 2)
beta = fmpq(1493, 10000)
slope = fmpq(1, 5)
x = fmpq_poly([0, 1])
weight = fmpq(3, 2) - x
pi = arb.pi()
constant = pi.sqrt() * arb(a / 2).gamma() / (2 * arb(lam / 2).gamma())


def integral(p):
    return p.integral()(1)


def multiplier(degree, frequency):
    z = acb(lam / 4 + fmpq(degree, 2), frequency / 2)
    return constant * abs(z.gamma() / (z + a / 2).gamma()) ** 2


def shifted(degree):
    z = lam / 4 + fmpq(degree, 2)
    b = (lam / 2 + beta) / 2
    return (constant * arb(z + b).gamma() * arb(z - b).gamma()
            / (arb(z + b + a / 2).gamma() * arb(z - b + a / 2).gamma()))


def test_open_chain():
    """用常数球函数，余项用未展开部分的二范数。"""
    total = arb(0)
    tail = integral(weight**2)
    for degree in range(M):
        moment = integral(weight * fmpq_poly.legendre_p(degree))
        square = fmpq(2 * degree + 1, 2) * moment**2
        tail -= square
        total += shifted(degree) * square
    assert tail > 0
    assert shifted(M) < fmpq(1, 8) and shifted(M + 1) < fmpq(1, 8)
    upper = total + tail / 8
    print("开路测试上界", upper)
    assert upper < fmpq(-501, 100)


def angular_blocks(order):
    """正交归一的连带 Legendre 基中，算出 W 和 W² 的低阶块。"""
    degrees = range(order, M)
    polys = []
    factors = []
    for degree in degrees:
        p = fmpq_poly.legendre_p(degree)
        for _ in range(order):
            p = p.derivative()
        polys.append(p)
        factors.append(arb(fmpq((2 * degree + 1) * factorial(degree - order),
                                2 * factorial(degree + order))).sqrt())
    d = M - order
    norm = (1 - x**2)**order
    blocks = []
    for power in (1, 2):
        g = weight**power * norm
        blocks.append(arb_mat(d, d, [
            factors[i] * factors[j] * integral(g * polys[i] * polys[j])
            for i in range(d) for j in range(d)
        ]))
    return blocks[0], blocks[1] - blocks[0] * blocks[0]


def sandwich(matrix, roots):
    d = matrix.nrows()
    return arb_mat(d, d, [roots[i] * roots[j] * matrix[i, j]
                          for i in range(d) for j in range(d)])


def finite_trace():
    base = fmpq(11, 100)
    assert multiplier(M, fmpq(0)) < base and multiplier(M + 1, fmpq(0)) < base
    high = fmpq(3, 2) * base
    angular = [angular_blocks(order) for order in range(M)]
    value = arb(0)
    for j in range(J + 1):
        roots = [multiplier(degree, step * j).sqrt() for degree in range(M)]
        for order, (block, rest) in enumerate(angular):
            d = sandwich(block, roots[order:])
            e = sandwich(rest, roots[order:]) * arb(base)
            d2, e2 = d * d, e * e
            d4 = d2 * d2
            if order == j == 0:
                assert (d4 * d4).trace() < fmpq(63, 20)**8
                assert e2.trace() < fmpq(1, 10)**2
                assert fmpq(63, 20) + fmpq(1, 10) / (fmpq(16, 5) - high) < fmpq(16, 5)
            bound = (d4.trace() + 4 * (d2 * e).trace() + 2 * e2.trace()
                     + 4 * high * (d * e).trace() + 4 * high**2 * e.trace())
            value += bound * (1 if j == 0 else 2) * (1 if order == 0 else 2)
    return value * step / (2 * pi)


def full_bound():
    c = arb(fmpq(7, 2))
    assert constant * (arb(2)**a) * (arb(a) * (1 + pi / 2) / M).exp() < c
    # p > 1 时对减函数的积分上界包括第一项
    def series(p):
        return arb(M)**(-p) * (1 + fmpq(M) / (p - 1))

    tail_degree = c**4 * (2 + fmpq(1, M)) * (
        step * series(fmpq(7, 2)) / (2 * pi) + series(fmpq(5, 2)) / 4)
    tail_frequency = (c**4 * M**2 / pi * arb(step * J)**fmpq(-7, 2)
                      * fmpq(2, 7))
    weighted_tail = integral(weight**4) / 2 * (tail_degree + tail_frequency)
    bulk = finite_trace()
    print("有限和、余项、四次迹上界", bulk, weighted_tail, bulk + weighted_tail)
    assert bulk < fmpq(25513, 1000) and weighted_tail < fmpq(524, 1000)
    assert bulk + weighted_tail < fmpq(26037, 1000)
    bound = arb(fmpq(16, 5))
    charge = -(1 - (slope * bound)**4).log() * fmpq(53, 4) / bound**4
    print("真空费用、净指数下界", charge, beta - charge)
    assert charge < fmpq(23207, 1000000)
    assert beta - charge > fmpq(126, 1000)


if __name__ == "__main__":
    test_open_chain()
    full_bound()
