"""积和式秩一导数的非对角系数比较，运行 uv run python minor.py。"""

from collections import Counter, defaultdict
from itertools import combinations, permutations
from math import comb


def coefficients(n, reduce_product=False):
    """α p² Q_01 / α²。每个对称矩阵变量的次数用三位表示。"""
    edges = tuple(combinations(range(n), 2)) + tuple((i, i) for i in range(n))
    a = {edge: 1 << (3 * k) for k, edge in enumerate(edges)}
    a.update({(j, i): code for (i, j), code in list(a.items())})
    p, r, t, s, h, fixed = (Counter() for _ in range(6))
    for perm in permutations(range(n)):
        cycles = 0
        used = set()
        for i in range(n):
            if i not in used:
                cycles += 1
                while i not in used:
                    used.add(i)
                    i = perm[i]
        # 先按有向行求导，之后才把反向的两条弧当成同一个变量。
        w = tuple(a[i, j] for i, j in enumerate(perm))
        total = sum(w)
        p[total, cycles] += 1
        r[total - w[0], cycles] += 1
        t[total - w[1], cycles] += 1
        if perm[0] == 1:
            fixed[total - w[0], cycles] += 1
        for i in range(n):
            s[total - w[i], cycles] += 1
            if perm[0] == 1 and i != 0:
                h[total - w[0] - w[i], cycles] += 1
    q = Counter()
    group = [(0, 1) + f for f in permutations(range(2, n))] if reduce_product else []
    actions = [tuple(a[f[i], f[j]] for i, j in edges) for f in group]
    for x, y, shift, sign in ((r, t, 0, 1), (fixed, s, 1, 1), (p, h, 1, -1)):
        seen = set()
        for (m, c), v in x.items():
            # 若只需逐点固定 0,1 后的轨道总和，可先对第一因子取轨道。
            if reduce_product:
                if (m, c) in seen:
                    continue
                marks = [(k, (m >> (3 * k)) & 7) for k in range(len(edges))
                         if (m >> (3 * k)) & 7]
                orbit = {(sum(w[k] * e for k, e in marks), c) for w in actions}
                seen.update(orbit)
                v *= len(orbit)
            for (other, d), w in y.items():
                q[m + other, c + d + shift - 2] += sign * v * w
    return a, edges, q


def orbit(n):
    """在保持无序对 {0, 1} 的群下，将同轨道系数相加。"""
    a, edges, terms = coefficients(n)
    index = {}
    poly = defaultdict(Counter)
    group = [p for p in permutations(range(n)) if {p[0], p[1]} == {0, 1}]
    for (m, c), coef in terms.items():
        if not coef:
            continue
        if m not in index:
            marks = [(i, j, m // a[i, j] % 8) for i, j in edges if m // a[i, j] % 8]
            for f in group:
                other = sum(a[f[i], f[j]] * e for i, j, e in marks)
                index[other] = m
        for k in range(c + 1):
            poly[index[m]][k] += coef * comb(c, k)
    return a, edges, index, poly


def reachable(n, m, a, edges, steps=2):
    """在给定步数内只保留度数不超过原上界的替换。"""
    degree = [3, 3] + [4] * (n - 2)
    for i, j in edges:
        exponent = m // a[i, j] % 8
        degree[i] -= exponent
        degree[j] -= exponent
    x, y = (k for k, d in enumerate(degree) for _ in range(d))
    queue = [(m, x, y, 0)]
    seen = {m}
    for z, u, v, dist in queue:
        if dist >= steps:
            continue
        # A_ij A_ik ≤ A_ii A_jk，保留各点度数。
        for i in range(n):
            neighbors = [j for j in range(n) if i != j and z // a[i, j] % 8]
            for index, j in enumerate(neighbors):
                for k in neighbors[index:]:
                    if j == k and z // a[i, j] % 8 < 2:
                        continue
                    w = z - a[i, j] - a[i, k] + a[i, i] + a[j, k]
                    if w not in seen:
                        seen.add(w)
                        queue.append((w, u, v, dist + 1))
                        yield w
        # A_ij ≤ A_ii，将 i 的一个空位移到 j。
        for i, other in ((u, v), (v, u)):
            for j in range(n):
                if i == j or not z // a[i, j] % 8:
                    continue
                w = z - a[i, j] + a[i, i]
                if w not in seen:
                    seen.add(w)
                    queue.append((w, j, other, dist + 1))
                    yield w


class Flow:
    """整数容量增广流。"""

    def __init__(self, size):
        self.adj = [[] for _ in range(size)]
        self.source = size - 2
        self.target = size - 1

    def edge(self, u, v, capacity):
        a = [v, capacity, None]
        b = [u, 0, a]
        a[2] = b
        self.adj[u].append(a)
        self.adj[v].append(b)

    def augment(self, u, limit):
        if u == self.target:
            return limit
        while self.ptr[u] < len(self.adj[u]):
            edge = self.adj[u][self.ptr[u]]
            v, capacity, reverse = edge
            if capacity and self.level[v] == self.level[u] + 1:
                flow = self.augment(v, min(limit, capacity))
                if flow:
                    edge[1] -= flow
                    reverse[1] += flow
                    return flow
            self.ptr[u] += 1
        return 0

    def maximum(self):
        result = 0
        while True:
            self.level = [-1] * len(self.adj)
            self.level[self.source] = 0
            self.ptr = [0] * len(self.adj)
            queue = [self.source]
            for u in queue:
                for v, capacity, _ in self.adj[u]:
                    if capacity > 0 and self.level[v] < 0:
                        self.level[v] = self.level[u] + 1
                        queue.append(v)
            if self.level[self.target] < 0:
                return result
            while pushed := self.augment(self.source, 10**12):
                result += pushed


def verify(n):
    a, edges, index, poly = orbit(n)
    pos = {m: i for i, m in enumerate(poly)}
    target = {
        m: {index[w] for w in reachable(n, m, a, edges) if w in index}
        for m, z in poly.items() if min(z.values()) < 0
    }
    deficits = []
    for k in range(1 + max(max(z) for z in poly.values())):
        flow = Flow(len(pos) + 2)
        total = 0
        for m, z in poly.items():
            if z[k] > 0:
                flow.edge(pos[m], flow.target, z[k])
            elif z[k] < 0:
                flow.edge(flow.source, pos[m], -z[k])
                total -= z[k]
                for w in target[m]:
                    if poly[w][k] > 0:
                        flow.edge(pos[m], pos[w], -z[k])
        if flow.maximum() != total:
            raise ArithmeticError((n, k))
        deficits.append(total)
    print(n, len(poly), sum(deficits), deficits)


if __name__ == "__main__":
    for size in range(2, 7):
        verify(size)
