"""Contract the four-leg graph with labelled replica indices and integers.

From this directory run uv run --no-project python example.py .
No matrix eigenspace formula or external dependencies are needed.
"""

from collections import defaultdict
from itertools import product
from math import gcd


def local(n):
    """N^2 (N+2) times the single-vertex fourth moment."""
    tensor = defaultdict(int)
    for i, j in product(range(2 * n), repeat=2):
        value = n if i // n == j // n else n + 2
        for index in ((i, i, j, j), (i, j, i, j), (i, j, j, i)):
            tensor[index] += value
    return dict(tensor)


def cross(tensor):
    return {(i, k, j, l): value for (i, j, k, l), value in tensor.items()}


def mark(tensor, n):
    return {index: value if index[0] < n else -value for index, value in tensor.items()}


def join(left, right):
    # Contract positions (3, 4) to (1, 2) in the displayed order.
    row = defaultdict(list)
    for (i, j, k, l), value in right.items():
        row[i, j].append((k, l, value))
    result = defaultdict(int)
    for (i, j, a, b), value in left.items():
        for k, l, other in row[a, b]:
            result[i, j, k, l] += value * other
    return {index: value for index, value in result.items() if value}


def power(tensor, k):
    if k == 1:
        return tensor
    half = power(tensor, k // 2)
    even = join(half, half)
    return join(even, tensor) if k % 2 else even


def ratio(n, m, j, l, k):
    vertex = local(n)
    left = power(cross(power(vertex, l)), k)
    right = cross(power(cross(power(vertex, m)), j))
    signed = join(join(left, mark(vertex, n)), right)
    plain = join(join(left, vertex), right)
    pairs = list(product(range(2 * n), repeat=2))
    a = sum(signed.get((i, u, i, u), 0) * (1 if u < n else -1) for i, u in pairs)
    b = sum(plain.get((i, u, i, u), 0) for i, u in pairs)
    g = gcd(a, b)
    return a // g, b // g


if __name__ == "__main__":
    for data in ((3, 7, 14, 4, 78), (4, 7, 144, 4, 130)):
        a, b = ratio(*data)
        print(data, "numerator bits", abs(a).bit_length(), "denominator bits", b.bit_length())
        print("floor(10^12 I / W_0) =", 10**12 * a // b)
        assert a < 0 < b
