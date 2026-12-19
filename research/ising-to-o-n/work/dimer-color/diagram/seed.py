"""Integer interval certificate for the starting four-port graph in identity.md.

Run with uv run seed.py. All coordinates share the same implicit positive
scale. Every entry of the composition law is a polynomial with nonnegative
integer coefficients, so monotone propagation suffices.
"""

from typing import NamedTuple


class Interval(NamedTuple):
    low: tuple[int, ...]
    high: tuple[int, ...]


PRECISION = 10**60
POWERS = (3, 10, 10, 7, 8, 9, 6, 6, 6, 6, 5, 5, 5, 7, 6)


def combine(x, y):
    l, m, n, a, b, c = x
    u, v, w, r, s, t = y
    return (
        l*u,
        n*v + m*w + 6*a*r,
        n*w + m*v + 6*a*r,
        a*(v+w) + (m+n)*r + 4*a*r,
        b*s + c*t,
        b*t + c*s,
    )


def product(x: Interval, y: Interval) -> Interval:
    low, high = combine(x.low, y.low), combine(x.high, y.high)
    d = max(high)
    return Interval(
        tuple(a*PRECISION//d for a in low),
        tuple((a*PRECISION+d-1)//d for a in high),
    )


def interchange(x: Interval) -> Interval:
    def swap(a):
        return tuple(a[i] for i in (1, 0, 2, 4, 3, 5))
    return Interval(swap(x.low), swap(x.high))


def ratio(l, h, d, e):
    """Return enclosing integer bounds in millionths."""
    assert h >= l >= 0 and e >= d > 0
    return 10**6*l//e, (10**6*h+d-1)//d


def enclose(x):
    a, b = x
    p = ratio(a[3], b[3], a[4], b[4])
    q = ratio(a[5], b[5], a[4], b[4])
    k = ratio(2*sum(a[3:])-sum(b[:3]), 2*sum(b[3:])-sum(a[:3]),
              2*a[4], 2*b[4])
    return p, q, k


def main():
    x = Interval((1,)*6, (1,)*6)
    print("stage   m    p, q, k in millionths")
    for stage, m in enumerate(POWERS, start=1):
        y = interchange(product(x, x))
        x = y
        for _ in range(m-1):
            x = product(x, y)
        p, q, k = enclose(x)
        print(f"{stage:5} {m:3}   {p} {q} {k}")
    assert 10**6 <= p[0] <= p[1] <= 3*10**6
    assert 0 < q[0] <= q[1] <= 20000
    assert 0 < k[0] <= k[1] <= 20000


if __name__ == "__main__":
    main()
