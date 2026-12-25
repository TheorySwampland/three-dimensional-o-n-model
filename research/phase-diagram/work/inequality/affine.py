"""仿射边的整数证书，见 affine.md。运行 uv run affine.py。"""

from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb, factorial, prod


def graph(E):
    return tuple(sorted(tuple(sorted(e)) for e in E))


def canon(E):
    """只按点重排，同一编号输出的图必同构。"""
    n = max(max(e) for e in E) + 1
    co = Counter(i for e in E for i in e)
    col = [co[i] for i in range(n)]
    NB = [[] for i in col]
    for x, y in E:
        NB[x].append(y)
        NB[y].append(x)
    for _ in range(n):
        a = [(col[i], tuple(sorted(col[j] for j in NB[i]))) for i in range(n)]
        m = {x: i for i, x in enumerate(sorted(set(a)))}
        b = [m[x] for x in a]
        if len(set(b)) == len(set(col)):
            col = b
            break
        col = b
    b = sorted(set(col))
    t = {v: [i for i in range(n) if col[i] == v] for v in b}
    best = None
    nbs = [Counter(NB[i]) for i in range(n)]

    def go(rem, prefix, seq):
        nonlocal best
        if not rem:
            if best is None or prefix > best:
                best = prefix
            return
        S, *R = rem
        for i in S:
            z = prefix + tuple(nbs[i][j] for j in seq)
            if best is not None and best[: len(z)] > z:
                continue
            rest = [[j for j in S if j != i]] + R if len(S) > 1 else R
            parts = []
            for T in rest:
                for d in sorted({nbs[i][j] for j in T}, reverse=True):
                    parts.append([j for j in T if nbs[i][j] == d])
            go(parts, z, seq + (i,))

    go([t[v] for v in b], (), ())
    return graph(
        (i, j)
        for i in range(n)
        for j in range(i)
        for _ in range(best[i * (i - 1) // 2 + j])
    )


def extend(E):
    """加一条边，允许在原边中间接入。"""
    n = max(max(e) for e in E) + 1
    for i, j in combinations_with_replacement(range(n + len(E)), 2):
        if i == j and i < n:
            continue
        Y = []
        u = min(n, i)
        v = j if j < n else n + int(i >= n)
        for l, (a, b) in enumerate(E):
            if i == n + l:
                Y.append((a, u))
                a = u
            if j == n + l:
                Y.append((a, v))
                a = v
            Y.append((a, b))
        yield graph(Y + [(u, v)])


def cores(rmax):
    C = {((0, 1),) * 3}
    for r in range(2, rmax + 1):
        yield r, sorted(C)
        if r < rmax:
            C = {canon(Y) for E in C for Y in set(extend(E))}


# 复射影空间。用系数元组表示圈多项式。
def add(x, y):
    u = list(x) + [0] * max(0, len(y) - len(x))
    for i, a in enumerate(y):
        u[i] += a
    return tuple(u)


def scale(x, c):
    return tuple(c * v for v in x)


def mul(x, y):
    a = [0] * (len(x) + len(y) - 1)
    for i, b in enumerate(x):
        if b:
            for j, c in enumerate(y):
                a[i + j] += b * c
    return tuple(a)


def cp(M):
    """先消有向自环及孤点，再递归处理。"""
    p = (1,)
    R = [list(r) for r in M]
    for i, row in enumerate(R):
        k = sum(row)
        for j in range(k - row[i], k):
            p = mul(p, (j, 1))
        row[i] = 0
    keep = [i for i, r in enumerate(R) if any(r)]
    A = tuple(tuple(R[i][j] for j in keep) for i in keep)
    return mul(p, route(A))


@lru_cache(maxsize=50000)
def route(A):
    """按入边的起点分批指定出边，约去一点。"""
    n = len(A)
    if n == 0:
        return (1,)
    if n == 2:
        z = A[0][1]
        p = (factorial(z),)
        for j in range(z):
            p = mul(p, (j, 1))
        return p
    j = min(range(n), key=lambda i: sum(A[i]))
    R = [[*r[:j], *r[j + 1 :]] for i, r in enumerate(A) if i != j]
    a = tuple(v for i, v in enumerate(A[j]) if i != j)
    b = tuple(r[j] for i, r in enumerate(A) if i != j)
    p = ()

    def rec(i, t, a):
        nonlocal p
        if i == len(b):
            p = add(p, scale(cp(R), t))
            return
        if b[i] == 0:
            return rec(i + 1, t, a)
        for r in subcounts(a, b[i]):
            q = t * factorial(b[i])
            for j, v in enumerate(r):
                R[i][j] += v
                q *= comb(a[j], v)
            rec(i + 1, q, tuple(v - w for v, w in zip(a, r)))
            for j, v in enumerate(r):
                R[i][j] -= v

    rec(0, 1, a)
    return p


@lru_cache(maxsize=50000)
def subcounts(a, m):
    if not a:
        return [()] if m == 0 else []
    return [
        (i, *r)
        for i in range(max(0, m - sum(a[1:])), min(a[0], m) + 1)
        for r in subcounts(a[1:], m - i)
    ]


def bidirected(E, n=0):
    if not n:
        n = max(max(e) for e in E) + 1
    M = [[0] * n for i in range(n)]
    for a, b in E:
        M[a][b] += 1
        M[b][a] += 1
    return cp(M)


# 实球面。每个点作无向配对。
@lru_cache(maxsize=10000)
def pairing(E):
    if not E:
        return (1,)
    d = Counter(i for e in E for i in e)
    if any(k % 2 for k in d.values()):
        return ()
    for j, (a, b) in enumerate(E):
        if a == b:
            U = pairing(E[:j] + E[j + 1 :])
            return tuple(x * (d[a] - 2) + y for x, y in zip((*U, 0), (0, *U)))
    i = min(d, key=d.get)
    stack = [b if a == i else a for a, b in E if a == i or b == i]
    H = tuple(r for r in E if i not in r)
    ans = [0] * (len(E) + 1)

    def step(v, H):
        if not v:
            for j, m in enumerate(pairing(H)):
                ans[j] += m
            return
        for j in range(1, len(v)):
            step(v[1:j] + v[j + 1 :], graph(H + ((v[0], v[j]),)))

    step(stack, H)
    return tuple(ans)


def evalp(p, N):
    ans = 0
    for a in reversed(p):
        ans = N * ans + a
    return ans


def setup(E, cp):
    """在足够大的二幂处代入平移后的参数。按删去的边集存值。"""
    m = len(E)
    n = max(max(e) for e in E) + 1
    D = Counter(i for e in E for i in e)
    t = 1 if cp else 2

    def fac(d, N):
        return prod(
            prod(N + t * j for j in range(d[i] // t, D[i] // t)) for i in range(n)
        )

    bnd = fac(Counter(), (t + 1 if cp else 4)) * (1 if cp else 2**m)
    bits = 2 * bnd.bit_length() + m + 2
    B = 1 << bits
    N = B + (t if cp else 3)
    W = []
    for i in range(1 << m):
        S = tuple(e for j, e in enumerate(E) if i >> j & 1)
        p = bidirected(S, n) if cp else pairing(S)
        W.append(fac(Counter(i for e in S for i in e), N) * evalp(p, N) if p else 0)
    if not cp:
        for k in range(m):
            for i in range(1 << m):
                if i >> k & 1:
                    W[i] += W[i ^ (1 << k)]
    W = W[::-1]
    mask = (B // 2) * sum(B**j for j in range(4 * m + 1))
    return W, mask, bits


def test(E, cp=True):
    """对一个删边集合同时求任意两枚标记的差。"""
    m = len(E)
    W, mask, bits = setup(E, cp)
    checks = 0
    for L in range(1 << m):
        J = [1 << j for j in range(m) if L >> j & 1]
        l = len(J)
        if l < 2:
            continue
        Y = [0]
        for k in J[:-1]:
            Y.extend([v + k for v in Y])
        G = [W[x] * W[x ^ L] for x in Y]
        for r, b in enumerate(J[:-1]):
            # 先按第一枚的取舍相减。最后一枚始终取零位。
            d = 1 << r
            D = [G[j] - G[j + d] for j in range(len(G)) if not (j & d)]
            checks += 1
            val = sum(D)
            if val & mask:
                return False, (L, b, J[-1], bits, val)
            for s in range(r + 1, l - 1):
                d = 1 << (s - 1)
                val = sum(v if not j & d else -v for j, v in enumerate(D))
                checks += 1
                if val & mask:
                    return False, (L, b, J[s], bits, val)
    return True, checks


def run():
    for rank, graphs in cores(5):
        for use_cp in (True, False):
            cases = 0
            for edges in graphs:
                ok, data = test(edges, use_cp)
                if not ok:
                    raise AssertionError((rank, edges, use_cp, data))
                cases += data
            print(rank, len(graphs), "CP" if use_cp else "O", cases, flush=True)


if __name__ == "__main__":
    run()
