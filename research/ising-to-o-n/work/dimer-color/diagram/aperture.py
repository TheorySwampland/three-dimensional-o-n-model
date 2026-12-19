"""Exact checks for the local tensor in aperture.md. Run with uv run aperture.py."""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import factorial, prod

# The orbit coefficients of 108 P_1, in lexicographic order.
NUM = (0, 0, 0, 432, 2592, 0, 108, 108, 324, 0, 108, 216, 36,
       216, 108, 540, 9, 54, 9, 54, 0, 0, 54, 18, 108)

# The pairing certificate of 16 * 108 P_1. See check_pairings for orbit order.
WEIGHT = {28: 1, 36: 1, 53: 1, 71: 72, 72: 36, 75: 36, 81: 36,
          84: 16, 89: 48, 90: 24, 91: 48, 92: 24, 93: 48, 97: 96,
          100: 96, 104: 12, 106: 12, 108: 12, 110: 12, 118: 216,
          119: 216, 120: 216, 121: 216, 123: 216, 124: 216, 125: 216,
          126: 216, 128: 216, 129: 216, 133: 216, 134: 216}


# The auxiliary polynomial S and its pairing certificate, at the same scales.
SUPPORT_NUM = (0, 0, 0, 0, 0, 0, 108, 108, 324, 0, 108, 216, 36,
               216, 108, 324, 9, 54, 9, 54, 0, 0, 54, 18, 108)
SUPPORT_WEIGHT = {28: 1, 36: 1, 53: 1, 71: 72, 72: 36, 75: 36, 81: 36,
                  84: 16, 87: 96, 88: 96, 98: 96, 99: 96, 104: 12, 106: 12,
                  108: 12, 110: 12, 113: 216, 114: 216, 115: 432, 116: 432,
                  117: 216, 122: 216, 127: 432, 132: 432}


def monomials(nums):
    data = defaultdict(list)
    for m in range(3):
        uv = list(combinations_with_replacement(range(4), m))
        w = list(combinations_with_replacement(range(4), 4-2*m))
        for xyz in product(uv, uv, w):
            key = min(tuple(tuple(sorted(p[i] for i in s)) for s in xyz)
                      for p in permutations(range(4)))
            data[key].append(xyz)
    assert len(data) == len(NUM) == 25
    yield from ((v, xyz) for key, v in zip(sorted(data), nums)
                for xyz in data[key])


def coefficients():
    p0 = Counter()
    for i, j, k, l in product(range(4), repeat=4):
        p0[(i,), (j,), tuple(sorted((k, l)))] += 1
        p0[tuple(sorted((i, k))), tuple(sorted((j, l))), ()] += 1
    p2 = Counter(((), (), tuple(sorted(t))) for t in product(range(4), repeat=4))
    return p0, {t: v for v, t in monomials(NUM)}, p2, {t: v for v, t in monomials(SUPPORT_NUM)}


def observables(p):
    # Return K, 24 A and 6 B_i. The latter is independent of i.
    closed = Counter()
    for (u, v, w), c in p.items():
        multiplicities = Counter(w)
        if any(n % 2 for n in multiplicities.values()):
            continue
        factor = Fraction(3, 2) if 4 in multiplicities.values() else 1
        closed[tuple(sorted(u+w[::2]))] += c * 2**len(v) * factor
    return (Fraction(closed[0, 1], 2)-closed[0, 0],
            p.get(((), (), (0, 1, 2, 3)), 0), p.get(((), (), (0, 0, 1, 1)), 0))


def transformed(p):
    def coord(i, j, s):
        t = 4*(i//2)+2*j+8*s
        return {t: 1, t+1: (-1)**(i+j)}

    def forms(s, t):
        out = []
        for i in range(4):
            v = Counter()
            for j in range(2):
                for (a, v1), (b, v2) in product(coord(i, j, s).items(),
                                                coord(i, j, t).items()):
                    v[tuple(sorted((a, b)))] += v1*v2
            out.append(v)
        return out

    basis = (forms(0, 0), forms(1, 1), forms(0, 1))
    total = Counter()
    for term, c in p.items():
        if c == 0:
            continue
        s = {(): c}
        for f, part in zip(basis, term):
            for i in part:
                v = Counter()
                for (a, x), (b, y) in product(s.items(), f[i].items()):
                    if x*y:
                        v[tuple(sorted(a+b))] += x*y
                s = v
        total.update(s)
    return total


@lru_cache(None)
def match(vertices):
    if not vertices:
        return ((),)
    return tuple(((vertices[0], vertices[i]),)+r
                 for i in range(1, len(vertices))
                 for r in match(vertices[1:i]+vertices[i+1:]))


@lru_cache(None)
def pair_basis(i, j):
    """Classes of ordered pairs of matchings under S_i times S_j."""
    n = i+j
    m = match(tuple(range(n)))
    images = list(a+b for a in permutations(range(i))
                  for b in permutations(range(i, n)))
    index = {}

    def image(p, perm):
        return tuple(sorted(tuple(sorted((perm[u], perm[v]))) for u, v in p))

    out = []
    for p, q in product(m, repeat=2):
        if (p, q) in index:
            continue
        orbit = {(image(p, perm), image(q, perm)) for perm in images}
        index.update({k: len(out) for k in orbit})
        out.append((p, q, len(orbit)))
    return out, index


@lru_cache(None)
def pair_poly(i, j, group, p, q):
    z = Counter()
    n = i+j
    for bits in product((0, 1), repeat=n):
        row = [0]*n
        for bit, (u, v) in zip(bits, p+q):
            row[u] = 2*row[u]+bit
            row[v] = 2*row[v]+bit
        z[tuple(sorted((0, 2, 3, 1)[v]+4*group+8*(s >= i)
                       for s, v in enumerate(row)))] += 1
    return z


def check_pairings(p, weights, auxiliary=False):
    target = transformed(p)
    cert = Counter()
    offset = len(NUM)
    for i, j in product(range(5), repeat=2):
        if (i+j) % 2 or (i, j) > (4-i, 4-j):
            continue
        left, a = pair_basis(i, j)
        right, b = pair_basis(4-i, 4-j)
        for (p1, q1, r), (p2, q2, s) in product(left, right):
            entry = weights.get(offset, 0)
            assert entry == weights.get(offset - a[p1, q1]*len(right) - b[p2, q2]
                                       + a[q1, p1]*len(right) + b[q2, p2], 0)
            offset += 1
            if not entry:
                continue
            # No entry between two all-through global pairings.
            def through(m, l):
                return all(u < l <= v for u, v in m)
            assert not (through(p1, i) and through(p2, 4-i)
                        and through(q1, i) and through(q2, 4-i))
            if auxiliary:
                assert not (through(p1, i) and through(p2, 4-i))
            x = pair_poly(i, j, 0, p1, q1)
            y = pair_poly(4-i, 4-j, 1, p2, q2)
            for (u, c), (v, d) in product(x.items(), y.items()):
                term = tuple(sorted(u+v))
                coeff = c*d*r*s*entry
                cert[term] += coeff
                if (i, j) != (2, 2):
                    cert[tuple(sorted(k ^ 4 for k in term))] += coeff
    assert offset == 137
    assert all(cert[key] == target[key] for key in set(cert) | set(target))


def fourier_entries(p):
    """Complex components multiplied by (4!)^2."""
    entries = Counter()
    for (u, v, w), value in p.items():
        for bits in product(range(2), repeat=len(w)):
            a = [0]*16
            for i in u:
                a[2*i] += 1
                a[2*i+1] += 1
            for i in v:
                a[8+2*i] += 1
                a[9+2*i] += 1
            for i, b in zip(w, bits):
                a[2*i+b] += 1
                a[9+2*i-b] += 1
            entries[tuple(a)] += value*2**(len(u)+len(v))*prod(map(factorial, a))
    return entries


def key(p, q, r, s):
    out = [0]*16
    for i in range(8):
        a, b, c, d = (1-2*((k >> i) & 1) for k in (p, q, r, s))
        h = (a+b+c+d, a+b-c-d, a-b+c-d, a-b-c+d)
        j = next(j for j in range(4) if h[j])
        assert abs(h[j]) == 4
        out[(i//4)*8+2*j+(h[j] < 0)] += 1
    return tuple(out)


def psd_kernel(A):
    """Certify PSD and return a basis of the null space by congruence."""
    n = len(A)
    g = [list(map(Fraction, row)) for row in A]
    basis = [[Fraction(i == j) for j in range(n)] for i in range(n)]
    ker = []
    for k in range(n):
        v = g[k][k]
        assert v >= 0
        if not v:
            assert not any(g[k][k:])
            ker.append(basis[k])
            continue
        for i in range(k+1, n):
            f = g[i][k]/v
            if f:
                basis[i] = [a-f*b for a, b in zip(basis[i], basis[k])]
                for j in range(k+1, n):
                    g[i][j] -= f*g[k][j]
    return ker


def compression(A, G):
    return [[sum(x*y*c for x, row in zip(u, A) if x
                 for y, c in zip(v, row) if y) for u in G] for v in G]


def check_gram(polys):
    data = tuple(map(fourier_entries, polys))
    qs = [sum(2**i for i in t) for t in combinations(range(1, 8), 4)]
    blocks = defaultdict(list)
    for p, q in combinations_with_replacement(qs, 2):
        blocks[p ^ q].append((p, q))
    report = {}
    for k, pairs in blocks.items():
        i, j = (k & 15).bit_count(), (k >> 4).bit_count()
        orbit = min((i, j), (4-i, 4-j))
        if orbit in report:
            continue
        keys = [[key(p, q, r, s) for p, q in pairs] for r, s in pairs]
        g, h, t, aux = [[[table[x] for x in row] for row in keys] for table in data]
        ker = psd_kernel(g)
        for u in ker:
            assert all(sum(i*j for i, j in zip(u, r)) == 0 for r in aux)
        assert not any(any(row) for row in compression(h, ker))
        assert not psd_kernel(compression(t, ker))
        report[orbit] = len(pairs), len(ker)
    return report


if __name__ == '__main__':
    curves = coefficients()
    assert list(map(observables, curves)) == [(0, 0, 0), (0, 2592, 0),
                                             (Fraction(3, 2), 24, 6), (0, 0, 0)]
    check_pairings(curves[1], WEIGHT)
    check_pairings(curves[3], SUPPORT_WEIGHT, True)
    print(check_gram(curves))
