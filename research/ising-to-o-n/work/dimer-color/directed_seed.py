"""An integer certificate for the directed four-edge-colour counterexample."""

from fractions import Fraction
from itertools import combinations_with_replacement

SCALE = 10**190


def compose(x, y):
    """Join one incoming and one outgoing line, preserving their order."""
    a, b, c = x
    l, r, s = y
    return a * l + 3 * b * r, a * r + b * l + 2 * b * r, c * s


def swap(x):
    l, r, s = x
    return l, s, r


def normalize(low, high):
    # Both endpoints use exactly the same positive denominator.
    t = high[2]
    return (tuple(SCALE * x // t for x in low),
            tuple((SCALE * x + t - 1) // t for x in high))


def step(grid, j):
    # The cell search is just a way to choose a small list of actual graphs.
    # All assertions about their counts come from the final interval tests.
    keep = {}

    def offer(low, get_high):
        l, r, s = low
        if not (125 * r > s and r < 12 * s):
            return
        if j < 12:
            cell = (60 * r) // (r + s)
        else:
            cell = (3 * (j + 1) * (9 * r + l - 6 * s)) // s
            if abs(cell) > 20:
                return
        score = r + s - l
        if cell in keep:
            old_score, old_s = keep[cell][:2]
            if score * old_s >= old_score * s:
                return
        keep[cell] = (score, s, low, get_high())

    for a, b in grid:
        offer(a, lambda: b)
    for (a, b), (c, d) in combinations_with_replacement(grid, 2):
        low = compose(a, c)
        if j < 12:
            offer(low, lambda: compose(b, d))
        offer(swap(low), lambda: swap(compose(b, d)))
    return [normalize(lo, hi) for _, _, lo, hi in keep.values()]


def verify():
    grid = [((SCALE,) * 3, (SCALE,) * 3)]
    for j in range(360):
        grid = step(grid, j)
    chosen = []
    for (l, r, s), (ll, rr, ss) in grid:
        assert min(l, r, s) > 0 and l <= ll and r <= rr and s <= ss
        # u = R/S - (R+S-L)/(10S) - 1/2.
        lo = Fraction(9 * r + l, 10 * ss) - Fraction(3, 5)
        hi = Fraction(9 * rr + ll, 10 * s) - Fraction(3, 5)
        if lo >= -Fraction(6, 10000) and hi <= Fraction(6, 10000):
            assert r + s - ll > 0
            assert 100 * (rr + ss - l) <= s
            chosen.append((lo, hi))
    chosen.sort()
    assert chosen[0][1] <= -Fraction(4, 10000)
    assert chosen[-1][0] >= Fraction(4, 10000)
    for left, right in zip(chosen, chosen[1:]):
        assert left[1] < right[0]
        assert right[1] - left[0] <= Fraction(2, 10000)
    return len(chosen)


if __name__ == "__main__":
    print("Certified seed graphs:", verify())
