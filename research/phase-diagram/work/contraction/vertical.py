"""核对 vertical.md 的无穷维数分组与两类单球面界。"""
from fractions import Fraction as Q


def nonnegative_on_unit(c0, c1, c2):
    if min(c0, c0 + c1 + c2) < 0:
        return False
    return (not (c2 > 0 and 0 < -c1 < 2 * c2)
            or 4 * c2 * c0 >= c1 * c1)


p = Q(253, 1000)
mesh = 1024
for n, L, f, g, c, d in (
    (3, Q(575, 100), Q(312, 100), Q(204, 100), Q(1), Q(190, 100)),
    (28, Q(485, 100), Q(261, 100), Q(173, 100), Q(85, 100), Q(162, 100)),
):
    k = Q(n, n + 2)
    for i in range(mesh):
        z, w = Q(i, mesh), Q(i + 1, mesh)
        e = (1 - k * z**2) / (1 + k * z**2)
        tau = (1 - z**4) / (1 + (1 - Q(2, n)) * z**2)
        sigma = ((1 - z**2) * (1 - k * z**2)
                 / (1 + Q(n - 2, n + 2) * z**2))
        a = w * (1 + e)
        for y, h in [(2 * p * L, f), (p * (1 + L), g)]:
            assert h >= a
            assert nonnegative_on_unit(h * h - (y * tau)**2, -2 * h * a,
                                       a * a + y * y * (tau * tau - sigma * sigma)), (n, z, y)
        m = Q(1, 2) if w == 1 else min(Q(1, 2), w * w * e / (1 - w * w))
        for y, h in [(2 * p, c), (p * (1 + L), d)]:
            assert nonnegative_on_unit(h * h - m - tau * y * y,
                                       -2 * w * e * y, (tau - sigma) * y * y), (n, z, y)
    bound = f + g + p * (Q(188, 100) * c + Q(293, 1000) * (d - c))
    assert bound < L
    print(n, mesh, 'checks per bound; total', bound, '<', L)

r = Q(272, 1000)
assert r > p * (1 + r * r)
assert p < r < 1
assert (1 - Q(271, 1000)**2) / (1 - 2 * p) < Q(188, 100)
assert Q(271, 1000) < p * (1 + Q(271, 1000)**2)
assert r * r / p < Q(293, 1000)
assert (Q(98, 10) * p * Q(28, 27) / Q(996, 1000))**2 < Q(27, 4)
