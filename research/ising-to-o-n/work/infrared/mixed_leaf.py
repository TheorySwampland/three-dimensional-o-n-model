"""Exact coefficient check for the three leading minors in mixed-leaf.md.

Run with uv run --with python-flint --no-project python -B mixed_leaf.py.
"""

from flint import fmpq, fmpq_mpoly_ctx


R = fmpq_mpoly_ctx.get(("a", "d", "v", "h", "t"))
a, d, v, h, t = R.gens()
b = a + d
k = t + fmpq(3, 2)
A, B = 1 + a, 1 + b
P = A * B + v
G = k**2 * A * B - 1
C = k * P - B - v
D = k * P - A - v
H = (a + b) * A * B
zero = R.constant(0)


def scaled_matrix():
    """The matrix of 8 k^3 (k+1) P^2 G^2 H times the lower bound."""
    # Linear forms G x, G y, G z, G Y_i, G Y_j and P G times the probe.
    X, Y, Z = [G, zero, zero], [zero, G, zero], [zero, zero, G]
    E = [k * A * C, -D, k * A - 1]
    F = [-C, k * B * D, k * B - 1]
    probe = [
        G * (A * P + v * (A + B + h)) - P * E[0] + P * F[0],
        -G * (B * P + v * (A + B + h)) - P * E[1] + P * F[1],
        -P * E[2] + P * F[2],
    ]
    matrix = [[zero for _ in range(3)] for _ in range(3)]

    def add(coefficient, first, second=None):
        """Add coefficient times the symmetric product of two linear forms."""
        if second is None:
            second = first
        for i in range(3):
            for j in range(3):
                matrix[i][j] += coefficient * (
                    first[i] * second[j] + second[i] * first[j]
                ) / 2

    p0 = 8 * k**2 * (k**2 - 1) * P * H * (P + v * (A + B + h))
    add(p0 * a, X)
    add(p0 * b, Y)
    add(k**4 * (k - 1) ** 2 * H, probe)
    p1 = 8 * k**2 * (k + 1) * a * b * P
    add(p1 * (H - a * A - b * B), Z)
    add(p1 * a * A, F)
    add(p1 * b * B, E)
    add(-p1 * H, E, F)
    p2 = 8 * (k + 1) * a * b
    add(p2 * H * C * D, X, Y)
    add(p2 * a * A * C**2, X)
    add(p2 * b * B * D**2, Y)
    return matrix


def substitute(poly):
    """Use v = xi/(k(1+xi)) and h = 2 v eta/(1+eta), clearing denominators.

    The output uses the slots of v and h for xi and eta.
    """
    v_degree, h_degree = poly.degrees()[2:4]
    groups = {}
    for exponents, coefficient in poly.terms():
        i, j = exponents[2:4]
        powers = (exponents[0], exponents[1], 0, 0, exponents[4])
        groups.setdefault((i, j), {})[powers] = coefficient

    result = zero
    for (i, j), part in groups.items():
        factor = 2**j * v ** (i + j) * (k * (1 + v)) ** (v_degree + h_degree - i - j)
        result += R.from_dict(part) * factor * h**j * (1 + h) ** (h_degree - j)
    return result


def main():
    (x, y, z), (_, u, w), (_, _, r) = scaled_matrix()
    minor2 = x * u - y**2
    minor3 = minor2 * r - (x * w - y * z) * w + (y * w - u * z) * z
    for index, minor in enumerate((x, minor2, minor3), start=1):
        expanded = substitute(minor)
        if not expanded or any(c <= 0 for _, c in expanded.terms()):
            raise ArithmeticError(f"Coefficient check failed for minor {index}")
        print(index, minor.degrees(), len(expanded))


if __name__ == "__main__":
    main()
