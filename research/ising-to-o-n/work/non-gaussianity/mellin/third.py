# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""三分量的两个实剂量和闭圈费用。沿用 estimate.py 的归一化。"""

import estimate as e
from flint import arb, fmpq as Q, fmpq_poly

b = Q(17, 125)
u = Q(23, 10)
h = 1 / (4 * u**2 * (Q(1, 3) - b**2))
d = 2 * b * u
t = Q(7, 50)
g = Q(11, 100)
beta = Q(1129, 10000)
x = e.x


def weight(a):
    """返回加权对数和及其导数。"""
    m1 = (-a).exp()
    m2 = (a / 2).exp()
    n1 = (d * a).exp()
    n2 = (-b * u * a).exp()
    co = (u * a).cos()
    si = (u * a).sin()
    w1 = (m1 + 2 * m2) / 3
    w2 = (n1 + 2 * n2 * co) / 3
    dw1 = (m2 - m1) / 3
    dw2 = (d * n1 - 2 * u * n2 * (b * co + si)) / 3
    return w1.log() + h * w2.log(), dw1 / w1 + h * dw2 / w2


def interval(left, right, depth=0):
    mid = (left + right) / 2
    radius = arb((right - left) / 2)
    value = weight(arb(mid))[0]
    assert value > 0
    err = abs(weight(arb(mid, radius))[1]) * radius
    if value > err:
        return 1
    assert depth < 32
    return interval(left, mid, depth + 1) + interval(mid, right, depth + 1)


def scalar_cost():
    assert h < Q(151, 1000) and d < 1 and u**2 * (1 + b**2) < 9
    assert -Q(1, 4) + h * d * (1 + b**2) * u**2 > Q(6, 25)
    assert arb(Q(3, 200)).exp() < Q(51, 50)
    assert (arb(d) * Q(5, 2)).exp() - 2 * (-arb(b * u) * Q(5, 2)).exp() > 3
    print("单圈比较区间数", interval(Q(1, 200), Q(5, 2)))
    p = (1 + x) * (1 - x / 2)**2
    r = (1 - d * x) * ((1 + b * u * x)**2 + (u * x)**2)
    price = Q(128, 1000) * x**3 + Q(1079, 1000) * x**4
    pol = 2 * price.derivative() * p * r + p.derivative() * r + h * r.derivative() * p
    assert pol % x**2 == 0
    pol = pol // x**2
    # 将 [0,0.45] 的等分小段代为非负幂。非常数项只计负项
    for j in range(200):
        coeff = pol((x + j) * Q(9, 4000)).coeffs()
        assert coeff[0] + sum(min(c, 0) for c in coeff[1:]) > 0
    print("辅助费用指数", arb(h), "开路剂量", arb(d * t))


def open_cost():
    e.beta = beta
    low = arb(0)
    tail = e.integral(e.weight**2)
    for j in range(e.M):
        square = Q(2 * j + 1, 2) * e.integral(e.weight * fmpq_poly.legendre_p(j))**2
        tail -= square
        low += square * e.shifted(j)
    result = low + tail / 8
    print("首铃试函数", result)
    assert result < -1 / t and tail > 0 and e.shifted(e.M) < Q(1, 8)
    assert e.shifted(e.M + 1) < Q(1, 8)
    e.beta = -g
    assert e.shifted(e.M) < Q(1, 8) and e.shifted(e.M + 1) < Q(1, 8)
    a0, a1 = e.angular_blocks(0)
    rad = [e.shifted(j).sqrt() for j in range(e.M)]
    lo = e.sandwich(a0, rad)
    err = e.sandwich(a1, rad) / 8
    print("正剂量低阶平方迹、交叉块", (lo * lo).trace(), err.trace())
    assert (lo * lo).trace() < 122
    assert err.trace() < 1 and arb(122).sqrt() + 1 / (Q(56, 5) - Q(3, 16)) < Q(56, 5)
    assert Q(56, 5) * d * t < 1


def third_trace():
    base = Q(11, 100)
    high = Q(3, 2) * base
    angular = [e.angular_blocks(order) for order in range(e.M)]
    value = arb(0)
    for j in range(e.J + 1):
        roots = [e.multiplier(l, e.step * j).sqrt() for l in range(e.M)]
        for order, (block, rest) in enumerate(angular):
            lo = e.sandwich(block, roots[order:])
            err = e.sandwich(rest, roots[order:]) * arb(base)
            bound = ((lo * lo * lo).trace() + 3 * (lo * err).trace()
                     + 3 * high * err.trace())
            value += bound * (1 if j == 0 else 2) * (1 if order == 0 else 2)
    bulk = value * e.step / (2 * e.pi)
    c = arb(Q(7, 2))
    coeff = arb(Q(19, 16)).gamma() / (2 * e.pi.sqrt() * arb(Q(27, 16)).gamma())

    def series(p):
        return arb(e.M)**(-p) * (1 + Q(e.M) / (p - 1))

    degree = c**3 * (2 + Q(1, e.M)) * (e.step / (2 * e.pi) * series(Q(19, 8))
                 + coeff * series(Q(11, 8)))
    freq = c**3 * e.M**2 / e.pi * arb(e.J * e.step)**Q(-19, 8) * Q(8, 19)
    all_cost = bulk + (degree + freq) * e.integral(e.weight**3) / 2
    print("三次迹低阶项、总上界", bulk, all_cost)
    assert all_cost < 36


def exponent():
    cost = Q(128, 1000) * t**3 * 36 + Q(1079, 1000) * t**4 * Q(261, 10)
    result = (beta - h * g - cost) / (1 + h)
    print("总真空费用、净指数", arb(cost), arb(result))
    assert result > Q(63, 1000)


if __name__ == "__main__":
    scalar_cost()
    open_cost()
    third_trace()
    exponent()
