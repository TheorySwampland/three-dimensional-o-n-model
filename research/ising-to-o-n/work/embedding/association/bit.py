"""Interval certificate for the conditional semicircle operator.
Run using uv run --with python-flint python bit.py.
"""
from math import comb, factorial

from flint import arb, arb_mat, ctx

ctx.prec = 144


def check_temperature():
    n = 1200
    central = [comb(2 * k, k) for k in range(n + 1)]
    total = 0
    for i in range(n + 1):
        choose = 1
        partial = 0
        for k in range(i + 1):
            partial += choose * choose * central[k]
            choose = choose * (i - k) // (k + 1)
        total = total * 36 + central[i] * partial
    assert 1000 * total < 1504 * 36**n


def indices(degree):
    for n in range(degree + 1):
        for b in range(n + 1):
            yield (n - b, b)


def grid_moment():
    """Raw integrals on every second-coordinate grid, one first coordinate at a time."""
    order = 44
    step = arb(1) / 50
    r = range(order + 1)
    keys = list(indices(12))
    values = {}
    for a, b in indices(2 * order + 12):
        if b % 2:
            value = arb(0)
        elif b:
            value = values[a, b - 2] * (b - 1) / (a + b)
        elif a > 1:
            value = values[a - 2, 0] * (a - 1) / a
        else:
            value = arb(1) if a == 0 else 2 / arb.pi()
        values[a, b] = value
    matrix = arb_mat([[values[a + i, b + j] for a, b in keys for j in r] for i in r])
    ygrid = arb_mat([[(j * step) ** k / factorial(k) for j in range(157)] for k in r])
    for i in range(-156, 157):
        v = arb_mat([[(i * step) ** k / factorial(k) for k in r]]) * matrix
        full = arb_mat([[v[0, l * len(r) + k] for k in r] for l in range(len(keys))]) * ygrid
        for j in range(157):
            yield i, j, {key: full[l, j] + arb(0, "1e-25") for l, key in enumerate(keys)}


def centered(raw):
    """Moments of W, after separately centering the two coordinates."""
    den = raw[0, 0]
    a, b = -raw[1, 0] / den, -raw[0, 1] / den
    ax, by = [arb(1)], [arb(1)]
    for _ in range(12):
        ax.append(a * ax[-1])
        by.append(b * by[-1])
    tmp, cm = {}, {}
    for i, j in indices(12):
        tmp[i, j] = sum(comb(i, k) * ax[i - k] * raw[k, j] for k in range(i + 1))
    for i, j in indices(12):
        value = sum(comb(j, k) * by[j - k] * tmp[i, k] for k in range(j + 1))
        cm[i, j] = value * scale[i, j] / den
    return cm


beta = arb(13) / 25
ratio = arb(67) / 25
scale = {(i, j): (beta * ratio).sqrt()**i * (beta / ratio).sqrt()**j
         for i, j in indices(12)}


def verify(cm):
    threshold = arb(163) / 1000
    trace = arb(0)
    xx, yy, xy = arb(0), arb(0), arb(0)
    for n in range(2, 7):
        weight = sum(comb(n, i) * cm[2*i, 2*n-2*i] for i in range(n+1)) / factorial(n)
        trace += weight if n < 6 else weight * 35 / 24
        if n == 6:
            rest = weight * 35 / 24
            break
        for i in range(n + 1):
            j = n - i
            x, y = cm[i+1, j], cm[i, j+1]
            k = comb(n, i)
            xx += k * x * x / factorial(n)
            yy += k * y * y / factorial(n)
            xy += k * x * y / factorial(n)
    delta = threshold - trace
    c = delta + rest
    a = delta * threshold - c * cm[2, 0] - xx
    b = delta * threshold - c * cm[0, 2] - yy
    d = c * cm[1, 1] + xy
    return delta > 0 and a > 0 and b > 0 and a*b > d*d


if __name__ == "__main__":
    check_temperature()
    count = 0
    for i, j, raw in grid_moment():
        assert verify(centered(raw)), (i, j)
        count += 1
    assert count == 49141
    print("All interval tests passed.", count)
