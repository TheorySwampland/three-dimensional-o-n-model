"""只用整数和有理数核对 parity.md，运行 uv run parity.py。"""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import factorial

from transfer import bessel_bound, walk_sum

B = Fraction("0.506")
A = Fraction("0.49")
SCALE = 10**15
LIMIT = 12


def check_scalar():
    assert walk_sum(400) < Fraction("1.49308")
    for x, factor in [(B, 1), (4 * B, 2)]:
        residual = (
            2 * factor * (x / 2) ** 13 / factorial(13) / (1 - x / 28)
        )
        assert residual + Fraction(50, SCALE) < Fraction(1, 10**9)
    assert bessel_bound(0, B)[1] ** 2 - 1 < Fraction("0.13432")
    assert bessel_bound(0, A)[0] > Fraction("1.060")
    assert bessel_bound(1, A)[0] > Fraction("0.252")
    assert bessel_bound(1, A)[0] / bessel_bound(0, A)[1] > Fraction("0.237")
    assert bessel_bound(1, B)[1] / bessel_bound(0, B)[0] < Fraction("0.246")
    print("标量界通过")


def array(x, normalized):
    out = {}
    den_low, den_high = bessel_bound(0, x) if normalized else (1, 1)
    for k in range(LIMIT + 1):
        low, high = bessel_bound(k, x)
        value = (SCALE * low) // den_high
        assert SCALE * high <= (value + 2) * den_low
        out[-k] = out[k] = value
    return out


def add_square(dest, source, multiplier):
    for i, j, a in source:
        for k, l, c in source:
            dest[i - k, j - l] += multiplier * a * c


def check_kernel(delta):
    g, h = array(B, False), array(4 * B, True)
    f = {
        (n, m): g[n] * g[m]
        for n, m in product(g, repeat=2)
        if (n + m) % 2 == 0 and g[n] * g[m] != 0
    }
    f[0, 0] -= delta * SCALE**2
    cap = 1778 if delta == 1 else 994
    q = defaultdict(int)
    for (k, l), weight in f.items():
        coeff = [
            (n + k, m + l, h[n + k] * h[m + l] * z)
            for (n, m), z in f.items()
            if n + k in h and m + l in h
        ]
        factor = cap * SCALE**2 if k == l == 0 else -10000 * weight
        add_square(q, coeff, factor)

    den = 10000 * SCALE**10
    assert all(
        v == q[-i, j] == q[i, -j] == q[j, i] for (i, j), v in list(q.items())
    )
    if delta == 0:
        lower = 2 * q[0, 0] - sum(map(abs, q.values()))
        assert lower * 10000 > 8 * den
    else:
        a = q[0, 0]
        b = 2 * q[2, 0]
        c = 4 * q[1, 1]
        d = 4 * q[2, 2]
        f3 = 4 * q[3, 1]
        residual = sum(map(abs, q.values())) - sum(
            map(abs, (a, 2 * b, c, d, 2 * f3))
        )
        assert min(f3, d) > 0
        assert c + 2 * f3 < 0 and b + d + 2 * f3 < 0
        lower = a + 2 * b + c + d + 2 * f3 - residual
        assert lower * 100000 > 5 * den
    print(f"δ = {delta}，截断后下界 {Fraction(lower, den)}")


def canonical(path):
    rename = {}
    out = []
    for direction in path:
        if direction not in rename:
            number = len(rename) // 2 + 1
            rename[direction], rename[-direction] = number, -number
        out.append(rename[direction])
    return tuple(out)


def next_steps(path):
    for direction in (-3, -2, -1, 1, 2, 3):
        vector = [0] * 4
        for step in reversed(path + (direction,)):
            vector[abs(step)] += 1 if step > 0 else -1
            if not any(vector):
                break
        else:
            yield direction


def check_walk():
    paths = {()}
    for _ in range(5):
        paths = {
            canonical(p + (d,)) for p in paths for d in next_steps(p)
        }
    assert len(paths) == 92
    adjacent = {
        p: [canonical(p[1:] + (d,)) for d in next_steps(p)]
        for p in paths
    }
    counts = {p: 1 for p in paths}
    for _ in range(30):
        new = {p: sum(counts[q] for q in adjacent[p]) for p in paths}
        rate = max(Fraction(new[p], counts[p]) for p in paths)
        counts = new
    assert rate < Fraction("4.808")
    print(f"自避路计数的增长率上界 {rate}")


if __name__ == "__main__":
    check_scalar()
    check_kernel(0)
    check_kernel(1)
    check_walk()
