# /// script
# dependencies = ["python-flint"]
# ///
"""用整数多项式核对 two.md 中两个二阶行列式的符号。"""

import flint

ring = flint.fmpz_mpoly_ctx.get(["a", "b", "c", "j", "y"])
a, b, c, j, y = ring.gens()
alpha = 1 + c
m, n, g = a + j, b + j, c + j
Q = (1 + y) * (2 * g + 1) * a * b
L = Q + j * (2 * a * b + (a + b) * (2 * g + 1))
H = g * L + Q
F = a * b * L + j * Q
B = a * b - j * g

# 分别清掉同一端点、两个不同端点的行列式的正分母。
T = (
    (F * (m * m + alpha * a) + alpha * j * B * Q)
    * ((n * H + B * L) ** 2 + alpha * H * (b * H + B * Q))
    - F * (m * (n * H + B * L) + alpha * (F - B * Q)) ** 2
)
U = m * (m * H + B * L) + alpha * (a * H + B * Q)
V = n * (n * H + B * L) + alpha * (b * H + B * Q)
E = F * ((2 * m * n + (2 * alpha - 1) * j) * H + F - 2 * alpha * B * Q) - B**2 * L * Q
M = 4 * j * F * H * U * V - E**2


def clear_and_check(poly, substitute):
    """代入 b = substitute/a 并乘以 a 的相应幂。"""
    ring = poly.context()
    degree = poly.degrees()[1]
    result = ring.constant(0)
    for k in range(degree + 1):
        part = ring.from_dict(
            {
                (exponent[0] + degree - k, 0, *exponent[2:]): value
                for exponent, value in poly.terms()
                if exponent[1] == k
            }
        )
        result += part * substitute**k
    values = [int(value) for _, value in result.terms()]
    assert min(values) > 0
    return degree, len(values), min(values), sum(values)


def excess():
    # v/j 大于一时，旧槽 j, y 分别改存 x, h。l 是新增的槽。
    ring = flint.fmpz_mpoly_ctx.get(["a", "b", "c", "x", "h", "l"])
    a, b, c, x, h, ell = ring.gens()
    alpha = 1 + c
    j = x + h
    m, n, g = a + j, b + j, c + j
    w = ell + h
    F = j + ell
    substitute = j * g + (g + 1) * ell + h
    U = m * (m + ell) + alpha * (a + w)
    V = n * (n + ell) + alpha * (b + w)
    E = F * (2 * m * n + (2 * alpha - 1) * j + F - 2 * alpha * w) - ell * w
    M = 4 * j * F * U * V - E**2
    T = (
        (F * (m * m + alpha * a) + alpha * j * w)
        * ((n + ell) ** 2 + alpha * (b + w))
        - F * (m * (n + ell) + alpha * (F - w)) ** 2
    )
    for name, poly in (("T+", T), ("M+", M)):
        print(name, *clear_and_check(poly, substitute))


if __name__ == "__main__":
    for name, poly in (("T", T), ("M", M)):
        print(name, *clear_and_check(poly, j * g + b))
    excess()
