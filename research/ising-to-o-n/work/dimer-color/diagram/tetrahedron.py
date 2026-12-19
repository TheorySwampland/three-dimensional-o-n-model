"""Exact verification of the four-port tetrahedron substitution in tetrahedron.md.

Run with uv run tetrahedron.py. Only integers are used. Codes 0..2 represent
L channels, 3..5 represent R channels, 6 represents A, and 7..9 represent
the three B channels. Vertices use the local order v, v XOR 1, v XOR 2, v XOR 3,
where the first slot is the external edge.
"""

from collections import Counter
from itertools import combinations, product
from math import prod

STATES = (1, -1, 2, -2, 3, -3, 4, -4)
S = (1, 1, 1, 1)
T = (1, 1, -1, -1)
D = (2, 2, 0, 0)
ZERO = (0, 0, 0, 0)


def charge(states):
    return tuple(states.count(i)-states.count(-i) for i in range(1, 5))


UNIT = {charge((x,)): x for x in STATES}


def patterns(ext, marks):
    """Count possible tensor monomials at the specified external input."""
    def last(v, x, y):
        c = charge((ext[v], x, y))
        return UNIT.get(tuple(a-b for a, b in zip(marks.get(v, ZERO), c)))

    def local(v, incident):
        tail = tuple(incident[v ^ i] for i in (1, 2, 3))
        head = ext[v]
        assert charge((head,)+tail) == marks.get(v, ZERO)
        if v in marks:
            if marks[v] == D:
                return 7 + tail.index(head)
            return 6
        if all(abs(x) == abs(head) for x in tail):
            return tail.index(head)
        return 3 + tail.index(-head)

    data = Counter()
    # Fix the three edges of the triangle 012. The remaining edges 03,13,23
    # are forced by conservation at vertices 0,1,2.
    for x, y, z in product(STATES, repeat=3):
        a, b, c = last(0, x, y), last(1, -x, z), last(2, -y, -z)
        if None in (a, b, c):
            continue
        term = (local(0, {1: x, 2: y, 3: a}),
                local(1, {0: -x, 2: z, 3: b}),
                local(2, {0: -y, 1: -z, 3: c}),
                local(3, {0: -a, 1: -b, 2: -c}))
        data[term] += 1
    return data


def polynomials():
    twice_k, single, double = Counter(), Counter(), Counter()
    for i in (1, 2, 3):
        same = tuple(1 if j in (0, i) else -1 for j in range(4))
        split = tuple(1 if j == 0 else -1 if j == i
                      else 2 if (j ^ i) > j else -2 for j in range(4))
        twice_k.subtract(patterns(same, {}))
        two = patterns(split, {})
        twice_k.update(two)
        twice_k.update(two)
        marked = tuple(1 if j in (0, i) else 2 for j in range(4))
        for x in range(4):
            double.update(patterns(marked, {x: D}))
            for y in range(4):
                if x != y:
                    double.update(patterns(marked, {x: S, y: T}))
    for x in range(4):
        single.update(patterns((1, 2, 3, 4), {x: S}))
    return twice_k, single, double


def atoms():
    # For a low-ratio core, include its elementary ray Q_i=2 and either 0 or 2
    # in each of the two remaining J entries. It has A^2 <= K sum(B_i).
    # The zero-J case is an unmarked routing tensor.
    for i in range(3):
        for a, b in product((0, 2), repeat=2):
            j = [0]*3
            j[(i+1) % 3], j[(i+2) % 3] = a, b
            k = a+b
            l = tuple(2*(i != x)+j[x] for x in range(3))
            r = tuple(2*(i == x)+k//2 for x in range(3))
            yield l+r, k, 1
    # High-ratio cores have R_i=1, K=1, J_i=1 on just one channel.
    for i in range(3):
        yield tuple(1+(i == x) for x in range(3))+(1, 1, 1), 1, 2


def simplify(poly):
    for term, weight in poly.items():
        if weight:
            factors = tuple((i, t) for i, t in enumerate(term) if t < 6)
            marked = tuple(i for i, t in enumerate(term) if t >= 6)
            yield weight, factors, marked, max(term)-7


def evaluate(polys, choice):
    W = [x[0] for x in choice]
    twice_k, single, double = polys
    k2 = sum(w*W[0][a]*W[1][b]*W[2][c]*W[3][d]
             for (a, b, c, d), w in twice_k.items())
    ts = [0]*4
    us = [[0]*3 for _ in range(4)]
    cross = [[0]*4 for _ in range(4)]
    for w, factors, (i,), _ in single:
        for j, t in factors:
            w *= W[j][t]
        ts[i] += w
    for w, factors, marked, channel in double:
        for j, t in factors:
            w *= W[j][t]
        if len(marked) == 1:
            us[marked[0]][channel] += w
        else:
            i, j = marked
            cross[i][j] += w
    # u2 is twice the least allowed diagonal coefficient.
    u2 = [sum(row)-max(row) for row in us]
    return k2, ts, u2, cross


def check(polys, choice):
    k2, ts, u2, cross = evaluate(polys, choice)
    assert k2 >= 0
    active = [i for i, (_, k, _) in enumerate(choice) if ts[i] and k]
    if not active:
        return 'zero'
    # The diagonal coefficient in 2 K B is at least d/n times the
    # coefficient of the corresponding square in A^2.
    n = [2*choice[i][1]*choice[i][2]*ts[i]**2 for i in active]
    d = [k2*u2[i] for i in active]
    assert all(di >= ni for ni, di in zip(n, d))
    if sum(ni*(prod(d)//di) for ni, di in zip(n, d)) <= prod(d):
        return 'cauchy'
    for i, j in combinations(active, 2):
        assert k2*cross[i][j] >= 2*ts[i]*ts[j]
    return 'cross'


def main():
    K, A, B = polynomials()
    polys = (K, tuple(simplify(A)), tuple(simplify(B)))
    family = tuple(atoms())
    assert len(family) == 15
    report = Counter(check(polys, case) for case in product(family, repeat=4))
    assert sum(report.values()) == 15**4
    print(dict(report))


if __name__ == '__main__':
    main()
