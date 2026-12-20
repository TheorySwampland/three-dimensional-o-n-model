"""检查两个单项式替换在七阶的限制，运行 uv run python shortfall.py。"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import permutations, product

from minor import Flow, coefficients, reachable


def representative(n, a, edges):
    """以 {0,1} 逐点固定的置换群给出单项式的标准代表。"""

    @lru_cache(maxsize=4096)
    def mappings(tag):
        groups = [tuple(k + 2 for k, u in enumerate(tag) if u == t)
                  for t in sorted(set(tag))]
        out = []
        for perm in product(*(permutations(s) for s in groups)):
            order = [0, 1] + [i for g in perm for i in g]
            f = [order.index(i) for i in range(n)]
            out.append(tuple(a[f[i], f[j]] for i, j in edges))
        return out

    def canonical(m):
        marks = [(k, (m >> (3 * k)) & 7) for k in range(len(edges))
                 if (m >> (3 * k)) & 7]
        tag = [0] * n
        for k, exponent in marks:
            i, j = edges[k]
            if i == j:
                tag[i] += exponent << 9
            elif i == 0:
                tag[j] += exponent << 6
            elif i == 1:
                tag[j] += exponent << 3
            tag[i] += exponent
            tag[j] += exponent
        return min(sum(p[k] * e for k, e in marks) for p in mappings(tuple(tag[2:])))

    return canonical


def witness():
    n = 7
    a, edges, terms = coefficients(n, reduce_product=True)
    canonical = representative(n, a, edges)
    poly = Counter()
    index = {}
    for (m, c), coeff in terms.items():
        if not coeff:
            continue
        if m not in index:
            index[m] = canonical(m)
        # 取 α=5/2，再乘 2^12 清分母。
        poly[index[m]] += coeff * 5**c * 2**(12-c)
    nodes = {m: i for i, m in enumerate(poly)}
    queue = [m for m, v in poly.items() if v < 0]
    visited = set(queue)
    arcs = set()
    for m in queue:
        for t in reachable(n, m, a, edges, steps=1):
            v = canonical(t)
            if v not in nodes:
                nodes[v] = len(nodes)
            arcs.add((nodes[m], nodes[v]))
            if v not in visited:
                visited.add(v)
                queue.append(v)

    flow = Flow(len(nodes) + 2)
    total = 0
    for m, value in poly.items():
        if value > 0:
            flow.edge(nodes[m], flow.target, value)
        elif value < 0:
            flow.edge(flow.source, nodes[m], -value)
            total -= value
    for x, y in arcs:
        flow.edge(x, y, total + 1)
    flow.maximum()
    # 直接验证闭性和符号，负结论不依赖最大流算法的最优性。
    cut = {m for m, i in nodes.items() if flow.level[i] >= 0}
    for m in cut:
        for other in reachable(n, m, a, edges, steps=1):
            if canonical(other) not in cut:
                raise ArithmeticError("子集未闭合")
    weight = sum(poly[m] for m in cut)
    if weight >= 0:
        raise ArithmeticError("未找到负总和")
    print(len(cut), weight)


if __name__ == "__main__":
    witness()
