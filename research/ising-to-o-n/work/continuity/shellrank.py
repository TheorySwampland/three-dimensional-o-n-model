"""One-layer extension of the diagonal resolvent test. Run with uv run --with numpy."""
from itertools import product
import numpy as np

PRIME = 1009


def norm(x):
    return sum(map(abs, x))


def shell(r):
    return [x for x in product(range(-r, r+1), repeat=3) if norm(x) == r]


def outward(x):
    for a in range(3):
        for sign in (-1, 1):
            if sign*x[a] >= 0:
                yield x[:a] + (x[a]+sign,) + x[a+1:]


def rank(matrix):
    a = matrix.copy() % PRIME
    m, n = a.shape
    r = 0
    for j in range(n):
        candidates = np.flatnonzero(a[r:, j])
        if not candidates.size:
            continue
        i = r+int(candidates[0])
        a[[i, r]] = a[[r, i]]
        a[r, j:] = a[r, j:] * pow(int(a[r, j]), -1, PRIME) % PRIME
        k = r+1+np.flatnonzero(a[r+1:, j])
        a[k, j:] = (a[k, j:] - a[k, j, None]*a[r, j:]) % PRIME
        r += 1
        if r == m:
            break
    return r


def check(radius, d):
    source, target = shell(radius-1), shell(radius)
    q = len(target)-len(source)
    assert q == 8*radius-4
    values = {}
    unit = np.eye(q, dtype=np.int64)
    for j, x in enumerate(x for x in target if x[0] in (0, 1)):
        values[x] = unit[j]
    # At x=0 solve for its -1 neighbor, then propagate to both poles.
    hv = {x: np.zeros(d, dtype=np.int64) for x in target}
    index = {x: i for i, x in enumerate(source)}
    for y in sorted(source, key=lambda t: abs(t[0])):
        neighbors = list(outward(y))
        i = index[y]
        v = np.array([pow(3, (d*i+j+1)**3+113*(d*i+j), PRIME)
                      for j in range(d)], dtype=np.int64)
        for x in neighbors:
            hv[x] += v
        unknown = [x for x in neighbors if x not in values]
        if unknown:
            x, = unknown
            values[x] = -sum(values[u] for u in neighbors if u != x) % PRIME
        assert not np.any(sum(values[x] for x in neighbors) % PRIME)
    a = np.stack([np.outer(hv[x], values[x]).ravel() for x in target])
    got = rank(a.T)
    print(radius, d, got, d*q, flush=True)
    assert got == d*q


if __name__ == "__main__":
    for r in range(13, 26):
        check(r, 4)
    for r in range(7, 10):
        check(r, 2)
