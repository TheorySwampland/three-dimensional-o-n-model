"""Exact nonnegative-coefficient check in trace.md.

Run with uv run --with python-flint==0.9.0 python trace.py 5
Use an extra argument 0, 1 or 2 to check just the indicated pair type.
All coefficient arithmetic takes place in a multivariate integer ring.
"""

from itertools import combinations, permutations
from sys import argv

from flint import fmpz_mpoly_ctx


def cycles(permutation):
    unseen = set(range(len(permutation)))
    count = 0
    while unseen:
        i = min(unseen)
        count += 1
        while i in unseen:
            unseen.remove(i)
            i = permutation[i]
    return count


def cases(n):
    yield (0, 1)
    if n >= 3:
        yield (0, 2)
    if n >= 4:
        yield (2, 3)


def orders(n, f):
    e = (0, 1)
    pairs = sorted([e, f])
    group = []
    for p in permutations(range(1, n)):
        pi = (0,) + p
        acted = sorted(tuple(sorted((pi[i], pi[j]))) for i, j in pairs)
        if acted == pairs:
            group.append(pi)
    edges = tuple(combinations(range(1, n), 2))
    for seq in permutations(edges):
        if all(seq <= tuple(tuple(sorted((pi[i], pi[j]))) for i, j in seq)
               for pi in group):
            yield seq


def green(n, seq, x):
    """G_{ij} = 1 + U_{ij}, after taking site 0 as root."""
    m = len(seq)
    U = [[0 for _ in range(n)] for _ in range(n)]
    for k, (i, j) in enumerate(seq):
        U[i][j] = U[j][i] = sum(x[k:m])
    for i in range(1, n):
        nbr = [v if i == u else u for u, v in seq if i in (u, v)]
        z = x[m+i-1]
        if nbr:
            z += U[i][nbr[0]]
        if len(nbr) >= 2:
            j, k = nbr[:2]
            if seq.index(tuple(sorted((i, k)))) < seq.index(tuple(sorted((j, k)))):
                z += U[i][k] - U[j][k]
        U[i][i] = z
    return [[1 + val for val in row] for row in U]


def direction(A, edge):
    p, q = edge
    I = range(len(A))
    return [[A[i][p]*A[q][j] + A[i][q]*A[p][j] for j in I] for i in I]


def certificate(A, f, d, data):
    I = range(len(A))
    U = direction(A, (0, 1))
    V = direction(A, f)
    r, s = f
    W = [[U[i][r]*A[s][j] + A[i][r]*U[s][j]
          + U[i][s]*A[r][j] + A[i][s]*U[r][j] for j in I] for i in I]
    P = P1 = P2 = P12 = 0
    for permutation, weight in data:
        z, b, c, h = weight, 0, 0, 0
        for i, j in enumerate(permutation):
            h = h*A[i][j] + b*V[i][j] + c*U[i][j] + z*W[i][j]
            b, c = b*A[i][j] + z*U[i][j], c*A[i][j] + z*V[i][j]
            z = z*A[i][j]
        P += z
        P1 += b
        P2 += c
        P12 += h
    return (P12 + d*U[r][s]*P)*P - P1*P2


def correct(seq, x, d, data):
    A = green(5, seq, x)
    A[4][4] = A[1][4] + A[2][4] - A[1][2] + x[9]
    C = certificate(A, (2, 3), d, data)
    i, j, k = (seq.index(edge) for edge in ((1, 4), (2, 4), (1, 2)))
    assert i < k and j < k
    adjustments = []
    for m, c in C.terms():
        if c >= 0:
            continue
        pair = next(((l, h) for l in range(i, k) for h in range(j, k)
                     if m[l+1] and m[h+1] >= 1 + (l == h)), None)
        if pair is None:
            raise ValueError((seq, m, c))
        l, h = pair
        e = list(m)
        e[l+1] -= 1
        e[h+1] -= 1
        e[10] += 1
        adjustments.append((m, tuple(e), c))
    for m, _, _ in adjustments:
        C[m] = 0
    for _, e, c in adjustments:
        for step in range(k, 6):
            a = list(e)
            a[step+1] += 1
            C[tuple(a)] += c
    return C, len(adjustments)


def verify(n, which):
    ring = fmpz_mpoly_ctx.get(['w'] + ['x%d' % i for i in range(n*(n-1)//2)])
    w, *x = ring.gens()
    d = w + 1
    data = [(p, 2**(n-k) * d**(k-1))
            for p in permutations(range(n)) for k in [cycles(p)]]
    for idx, f in enumerate(cases(n)):
        if which is not None and idx != which:
            continue
        count = exceptions = adjusted = 0
        smallest = None
        for seq in orders(n, f):
            C = certificate(green(n, seq, x), f, d, data)
            low = min(C.coeffs())
            if low < 0 and n == 5 and idx == 2:
                C, used = correct(seq, x, d, data)
                low = min(C.coeffs())
                exceptions += 1
                adjusted += used
                print('adjust', count, used, low, flush=True)
            if low <= 0:
                raise ValueError((n, f, seq, low))
            smallest = low if smallest is None else min(low, smallest)
            count += 1
            if count % 30 == 0:
                print('checked', n, idx, count, flush=True)
        print('complete', n, idx, count, smallest, exceptions, adjusted, flush=True)


if __name__ == '__main__':
    for size in range(2, int(argv[1]) + 1):
        verify(size, int(argv[2]) if len(argv) >= 3 else None)
