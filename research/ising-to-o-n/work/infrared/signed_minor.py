"""Exact three-label check for the signed radial inequality.

Run with uv run --with sympy --no-project python -B signed_minor.py.
The calculations use integer polynomials only.
"""

from sympy.polys.domains import ZZ
from sympy.polys.rings import ring


def certificate():
    _, k, s, t, r, u, v, h = ring("k,s,t,r,u,v,h", ZZ)
    alpha = 1 + k
    x, y, z = 1 + h, 1 + s + h, 1 + s + t + h
    a, b, c = y + r, z + u, (1 + s) * (1 + s + t) + v + h
    p = (
        alpha**2 * a * b * c
        + alpha * (a * z**2 + b * y**2 + c * x**2)
        + 2 * x * y * z
    )
    g = [
        [alpha**2 * b * c + alpha * z**2, alpha * c * x + y * z,
         alpha * b * y + x * z],
        [0, alpha**2 * a * c + alpha * y**2, alpha * a * z + x * y],
        [0, 0, alpha**2 * a * b + alpha * x**2],
    ]
    for i in range(3):
        for j in range(i):
            g[i][j] = g[j][i]
    sums = list(map(sum, g))

    def entry(i, j):
        hessian = g[i][j] * p.diff(h) - p * g[i][j].diff(h)
        square = sum(g[i][l] * g[l][j] for l in range(3))
        value = sums[i] * sums[j] + alpha * hessian - (alpha + 1) * square
        return value.evaluate(h, 0)

    result = [[entry(i, j) for j in range(3)] for i in range(3)]
    a, b, c = result[0]
    d, e = result[1][1:]
    f = result[2][2]
    minors = [
        a, d, f,
        a * d - b**2, a * f - c**2, d * f - e**2,
        (a * d - b**2) * f - (a * e - b * c) * e + (b * e - c * d) * c,
    ]
    for group in ([a, b, c, d, e, f], minors):
        for polynomial in group:
            if any(coefficient < 0 for coefficient in polynomial.values()):
                raise ArithmeticError("negative coefficient")
        print([len(polynomial) for polynomial in group])


if __name__ == "__main__":
    certificate()
