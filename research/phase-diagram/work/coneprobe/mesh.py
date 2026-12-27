"""Check the four Rayleigh coefficients by integer path and cycle enumeration."""

from functools import cache

EDGES = [(i, (i + 1) % 6) for i in range(6)] + [
    (1, 6), (6, 7), (7, 8), (8, 9), (9, 0), (9, 2)
]
ADJ = [set() for _ in range(10)]
for u, v in EDGES:
    ADJ[u].add(v)
    ADJ[v].add(u)


def diagram(a, b, scale=1, diagonal=0):
    x = [v * scale for v in (5, 3, 2, 3, 2, 3, 0, 2, -2)] + [a]
    y = [v * scale for v in (2, -5, 6, 2, 2, 4, -3, 4, 1)] + [b]
    k = [v * scale for v in (-3, -1, -1, 0, 0, 7, 2, -1, 1, 1)]
    c = 4 * scale**2

    @cache
    def visit(vertices):
        if not vertices:
            return 1
        root = min(vertices)

        def path(start, end, remaining):
            result = 0
            if root not in remaining:
                term = k[start] * k[end] - x[start] * y[end]
                if start == end:
                    term += diagonal
                result += term * visit(remaining)
            if start == root and start in ADJ[end]:
                result += c * visit(remaining)
            for w in ADJ[end] & remaining:
                result += c * path(start, w, remaining - {w})
            return result

        return sum(path(i, i, vertices - {i}) for i in vertices)

    return visit(frozenset(range(10)))


def rayleigh(scale, diagonal):
    d = diagram(0, 0, scale, diagonal)
    u = diagram(1, 0, scale, diagonal) - d
    v = diagram(0, 1, scale, diagonal) - d
    w = diagram(1, 1, scale, diagonal) - u - v - d
    return d, u, v, w, u * v - w * d


if __name__ == "__main__":
    data = rayleigh(1, 0)
    assert data == (6311360, 967424, -80709120, -10315712, -12973767618560)
    print(data)
    for scale in range(1, 101):
        data = rayleigh(scale, 1)
        if data[-1] < 0:
            print(scale, data)
            break
