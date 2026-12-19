# /// script
# requires-python = ">=3.11"
# dependencies = ["gmpy2>=2.1"]
# ///
"""Exact coefficient certificate for the double-layer height test in height.md."""

from fractions import Fraction
from math import factorial
from gmpy2 import mpz


EDGE_DEGREE = 20
CUTOFF = 10
DEGREE = 54
SCALE = factorial(EDGE_DEGREE)
BITS = ((8 * SCALE) ** 28).bit_length() + 4
DIGIT = mpz(1) << BITS
MASK = (mpz(1) << (BITS * (DEGREE + 1))) - 1
STATES = range(-CUTOFF, CUTOFF + 1)
EXTENDED = range(-2 * CUTOFF, 2 * CUTOFF + 1)


def bessel(n):
    """Encode SCALE times I_n(2x), truncated in x, in base DIGIT."""
    n = abs(n)
    terms = mpz(0)
    for k in range((EDGE_DEGREE - n) // 2 + 1):
        value, remainder = divmod(SCALE, factorial(k) * factorial(k + n))
        assert remainder == 0
        terms += mpz(value) << (BITS * (n + 2 * k))
    return terms


I = {n: bessel(n) for n in range(-3 * CUTOFF, 3 * CUTOFF + 1)}


def edge(g, n):
    """Pair of horizontal Bessel factors with x**abs(g) removed."""
    return (I[n] * I[g - n]) >> (BITS * abs(g))


def end(a):
    """First column and convolution with the next two vertical factors."""
    first = {
        (t, u): (
            edge(a, t) * edge(-a, u)
            * sum(edge(-a, s) * I[t + s] * I[u - s] for s in STATES)
        ) & MASK
        for t in STATES for u in STATES
    }
    row = {
        (i, u): sum(first[t, u] * I[i - t] for t in STATES) & MASK
        for i in EXTENDED for u in STATES
    }
    return {
        (i, j): sum(row[i, u] * I[j - u] for u in STATES) & MASK
        for i in EXTENDED for j in EXTENDED
    }


def signed_sum(a):
    """Sum both signs of a, with middle height fixed at +2."""
    table = end(a)
    shift = BITS * (a + 2 - abs(a - 2))
    return {
        (i, j): sum(
            edge(a - 2, r) * table[i + r, j - r]
            + ((edge(-a - 2, r) * table[-i - r, -j + r]) << shift)
            for r in STATES
        ) & MASK
        for i in STATES for j in STATES
    }


def weight(left, right):
    value = sum(
        edge(2, i) * edge(-2, j) * left[i, j] * right[i, j]
        for i in STATES for j in STATES
    ) & MASK
    return [(value >> (k * BITS)) & (DIGIT - 1) for k in range(DEGREE + 1)]


def multiply(a, b):
    result = [mpz(0)] * (2 * DEGREE + 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


def certify_tail():
    # Bounds are for the normalized weight of one pair of endpoint heights.
    cutoff = 4 * Fraction(4, 3) ** 2 / (3**16 * factorial(11) * factorial(6))
    assert cutoff < Fraction(1, 10**17)
    edge_tail = 2 * Fraction(2, 3) ** 21 / factorial(21)
    assert 27 * Fraction(4, 3) * edge_tail < Fraction(1, 10**17)
    omitted = 4 * 38 * 4**10 * Fraction(4, 3) ** 8 / 10**17
    # I_0(4) < 12 by summing the first five terms and a geometric tail.
    assert sum(Fraction(4**j, factorial(j)**2) for j in range(5)) + (
        Fraction(4**5, factorial(5)**2) / (1 - Fraction(4, 36))
    ) < 12
    degree_tail = Fraction(4 * 12**10 * 3**8, 3**55)
    assert omitted + degree_tail < Fraction(1, 10**7)


def main():
    certify_tail()
    halves = {a: signed_sum(a) for a in (1, 2, 3)}
    w = {(a, c): weight(halves[a], halves[c]) for a in (1, 2) for c in (2, 3)}
    for v in w.values():
        assert sum(x * 3**(DEGREE - k) for k, x in enumerate(v)) < (
            10000 * SCALE**28 * 3**DEGREE
        )
    positive = multiply(w[1, 3], w[2, 2])
    negative = multiply(w[1, 2], w[2, 3])
    diff = [x - y for x, y in zip(positive, negative)]
    lower = sum(
        value * 3**(2 * DEGREE - k)
        for k, value in enumerate(diff) if k == 0 or value < 0
    )
    assert 100 * lower > 3 * 3**(2 * DEGREE) * SCALE**56
    print("Constant term:", Fraction(int(diff[0]), SCALE**56))
    print("Truncated difference > 3/100. Each normalized remainder < 1/10^7.")


if __name__ == "__main__":
    main()
