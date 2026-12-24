# /// script
# dependencies = ["sympy"]
# ///

"""Check the rational identity in grid.md by polynomial expansion."""

from sympy import expand, symbols, together

m, g, r, d, u, v = symbols("m g r d u v")
h = r + d + 1 - u - v


def z(j):
    return j * (m + 2 * g - j)


def b(j):
    return j * (2 * g + j - 1) / ((g + j) * (g + j - 1))


B = (
    (u - r) * (2*g + u - v - 1) * (g + d) * (g + u) * (m - u - v + 1)
    / ((d + 1) * (2*g + u - 1) * (g + d - v) * (g + u - v) * (m - r - d))
)
C = (
    v * (g + d) * (g + r - v) * (g + u - v + 1) * (m - u - v + 1)
    / ((d + 1) * (u - d) * (g + v - 1) * (2*g + u - v) * (m - r - d))
)
D = h * (g + d) / ((d + 1) * (u - d) * (g + d - v) * (m - r - d))
E = (
    (u - r) * v * (g + d - 1) * (g + d) * (g + r - v) * (g + u)
    / (d * (d + 1) * (u - d) * (g + v - 1) * (2*g + u - 1) * (g + d - v))
)
F = (
    h * v * (g + d - 1) * (g + d) * (g + r - 1) * (g + u)
    / (r * d * (d + 1) * (u - d) * (g + v - 1) * (2*g + u - 1)
       * (g + d - v) * (m - r - d))
)
difference = (
    B + b(u - v + 1) * C + (z(g + u) + z(v) - z(g + d)) * D
    - b(d) * (E + b(r) * z(g + r) * F) - 1
)
numerator, denominator = together(difference).as_numer_denom()
assert expand(numerator) == 0 and expand(denominator) != 0
print("OK")
