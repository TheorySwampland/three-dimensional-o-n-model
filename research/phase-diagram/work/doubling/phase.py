"""固定两端后 XY 相位响应的有理数检验。配合 phase.md。"""
from fractions import Fraction as F
from math import comb, factorial

beta = F("0.6453")
u0 = F(".096")
lam = F("34.3")
tol = F("1e-11")


def prod(*ps):
    out = [1]
    for p in ps:
        r = [0] * (len(out) + len(p) - 1)
        for i, x in enumerate(out):
            for j, y in enumerate(p):
                r[i + j] += x * y
        out = r
    return out


def check(lo, hi, t, u, k, small=False, beta=beta):
    a = 1 - 1 / (6 * beta)
    # 基准律正比于 exp(-2td)(1+u-2ud)，d=(1-z)/2。
    # 记号 lo, hi 是待排除能量 g 的两个端点。
    lo, hi, t, k = map(F, [lo, hi, t, k])
    assert 0 < t < 2 and 0 <= k <= F(1, 5)
    assert 0 <= u <= F(1, 10)
    base = prod([(-2 * t) ** j / factorial(j) for j in range(41)],
                [1 + u, -2 * u])

    def avg(num, n=0):
        assert n in range(3)
        assert sum(abs(x) for x in num) <= 1000
        series = [1] if not n else [
            comb(j + n - 1, n - 1) * k ** j for j in range(25)]
        return sum(x * F(comb(2*j, j), 4**j)
                   for j, x in enumerate(prod(base, num, series)))

    den = avg([1]) - tol
    assert den > 0 and avg([1 - hi, -2]) > tol
    J = 4 * (7 * (t - beta) + u * (7 + u) / (1 + 7*u) ** 2)
    assert J > 0
    if small:
        H = den * (1 + 3*k) / 2 * (1 + hi) / (2 - k + k*hi)
    else:
        num = prod([1, -1], [1 + lam * (1 - a), -2 * lam])
        assert avg(prod(num, [0, 3, 1])) < -tol
        h = avg(num, 1) * (1 + 3*k) / 2
        slope = avg(prod(num, [3, 1]), 2) / 2
        H = h + max(-k*slope, (1-k)*slope) + 2*tol
    assert H > 0
    margin = 1 - F("1.5165") * (1 - lo) - J / (1 + J) * (H / den)**2
    print(float(lo), float(hi), float(u), float(margin))
    assert margin > 0


if __name__ == '__main__':
    # 指数在非负 d 上的 Taylor 余项及 (1-kd)^(-n) 的尾和。
    p = F(1, 5)
    assert 1200 * (2 * F(4**41, factorial(41)) +
                   26 * p**25 / (1-p)**2) < tol
    g = F(".572")
    r = (1 + g) * (1 - 1/(3*beta)) - g
    assert 0 < r < F(3, 4) and r - F(2, 3)*r**2 > g**2 / 2
    check(".572", ".594", "1.4915", 0, ".174")
    check(".594", ".599", "1.51166", 0, 2*u0/(1+u0), small=True)
    check(".594", ".597", "1.40915", u0, ".17925")
    check(".597", ".59870", "1.41608", u0, ".18540")
    check(".59870", ".599", "1.41730", u0, ".18649")
    assert F(".599") - F(".3406") > 1 / (6*beta)
