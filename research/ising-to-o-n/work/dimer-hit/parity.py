"""Exact coefficients of the two-replica spherical-spin expansion.

Usage: uv run python parity.py 8
Requires nauty's geng and multig. Polynomial variable is X = N - shift.
"""

import argparse
import collections
import functools
import subprocess


parser = argparse.ArgumentParser()
parser.add_argument("limit", type=int, help="maximum number of edges minus vertices")
parser.add_argument("--shift", type=int, default=2)
parser.add_argument("--at", type=int)
parser.add_argument("--start", type=int, default=1)
parser.add_argument("--min-vertices", type=int, default=2)
parser.add_argument("--max-vertices", type=int, default=None)
parser.add_argument("--continue-on-negative", action="store_true")
parser.add_argument("--all-characters", action="store_true")
parser.add_argument(
    "--example", action="store_true", help="evaluate the nine-vertex example"
)
args = parser.parse_args()
one = (1,)
zero = ()


def add(a, b, sign=1):
    out = [0] * max(len(a), len(b))
    for i, v in enumerate(a):
        out[i] = v
    for i, v in enumerate(b):
        out[i] += sign * v
    while out and out[-1] == 0:
        out.pop()
    return tuple(out)


def mul(a, b):
    if not a or not b:
        return zero
    if len(b) == 1:
        return tuple(x * b[0] for x in a) if b != one else a
    if len(a) == 1:
        return tuple(x * a[0] for x in b) if a != one else b
    out = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            out[i + j] += u * v
    return tuple(out)


def linear(k):
    return (args.shift + k, 1) if args.at is None else (args.at + k,)


@functools.lru_cache(None)
def circuit(edges):
    """Numerator of the bare spherical moment with all vertex factors removed."""
    if not edges:
        return one
    deg = collections.Counter(x for e in edges for x in e)
    for i, (a, b) in enumerate(edges):
        if a == b:
            return mul(linear(deg[a] - 2), circuit(edges[:i] + edges[i + 1 :]))
    x = min(deg, key=deg.get)
    assert deg[x] % 2 == 0
    incidence = [a + b - x for a, b in edges if x in (a, b)]
    rest = tuple(e for e in edges if x not in e)
    first = incidence.pop()
    result = zero
    for y, count in collections.Counter(incidence).items():
        incidence.remove(y)
        new_edges = tuple(
            sorted(
                rest
                + ((min(first, y), max(first, y)),)
                + tuple((min(x, b), max(x, b)) for b in incidence)
            )
        )
        result = add(result, mul((count,), circuit(new_edges)))
        incidence.append(y)
    return result


@functools.lru_cache(None)
def factor(d, r):
    # D_d D_floor(d/2)/(D_r D_(d-r)), with D_j = N(N+2)...(N+2j-2).
    assert r <= d - r
    value = one
    for k in range(d - r, d):
        value = mul(value, linear(2 * k))
    for k in range(r, d // 2):
        value = mul(value, linear(2 * k))
    return value


def basis(n, edges):
    # Assign one free bit to each chord of a spanning tree.
    paths = [None] * n
    paths[0] = 0
    while None in paths:
        for k, (x, y) in enumerate(edges):
            if (paths[x] is None) != (paths[y] is None):
                if paths[x] is None:
                    x, y = y, x
                paths[y] = paths[x] ^ (1 << k)
    mask = [0] * len(edges)
    dimension = 0
    for k, (x, y) in enumerate(edges):
        cycle = paths[x] ^ paths[y] ^ (1 << k)
        if cycle:
            for i in range(len(edges)):
                if (cycle >> i) & 1:
                    mask[i] |= 1 << dimension
            dimension += 1
    assert dimension == len(edges) - n + 1
    return dimension, mask


def test_graph(n, edges):
    d = [0] * n
    for a, b in edges:
        d[a] += 1
        d[b] += 1
    if any(v < 4 or v % 2 for v in d):
        return None
    r, signs = basis(n, edges)
    table = []
    circuit.cache_clear()
    for code in range(1 << r):
        red, blue = [], []
        t = [0] * n
        for (a, b), mask in zip(edges, signs):
            if (mask & code).bit_count() % 2:
                red.append((a, b))
                t[a] += 1
                t[b] += 1
            else:
                blue.append((a, b))
        weight = mul(circuit(tuple(red)), circuit(tuple(blue)))
        for total, chosen in zip(d, t):
            assert chosen % 2 == 0
            weight = mul(weight, factor(total // 2, min(chosen, total - chosen) // 2))
        table.append(weight)
    for j in range(r):
        bit = 1 << j
        for k in range(1 << r):
            if not (k & bit):
                a, b = table[k], table[k + bit]
                table[k], table[k + bit] = add(a, b), add(a, b, -1)
    loc = {}
    for i in range(len(edges)):
        for j in range(i):
            loc[signs[i] ^ signs[j]] = (i, j)
    if args.example:
        i = edges.index((0, 5))
        j = edges.index((1, 4))
        print(table[signs[i] ^ signs[j]])
        return None
    for k in range(1 << r) if args.all_characters else loc:
        if any(x < 0 for x in table[k]):
            print("negative coefficient", n, edges, loc.get(k), k, table[k], flush=True)
            if not args.continue_on_negative:
                raise SystemExit(1)
    return len(loc), sum(not table[k] for k in loc)


def graphs(n, h):
    if n == 2:
        for m in range(4, h + 3, 2):
            yield ((0, 1),) * m
        return
    max_degree = 2 * h + 4 - 2 * n
    gen = subprocess.Popen(
        ["geng", "-qC", str(n), "0:" + str(n + h)], stdout=subprocess.PIPE
    )
    multi = subprocess.Popen(
        ["multig", "-qT", "-e" + str(2 * n) + ":" + str(n + h), "-D" + str(max_degree)],
        stdin=gen.stdout,
        stdout=subprocess.PIPE,
    )
    gen.stdout.close()
    for line in multi.stdout:
        data = list(map(int, line.split()))
        assert data[0] == n and len(data) == 2 + 3 * data[1]
        yield tuple(
            sorted(
                (x, y)
                for x, y, m in zip(data[2::3], data[3::3], data[4::3])
                for _ in range(m)
            )
        )
    assert multi.wait() == 0 and gen.wait() == 0


if args.example:
    labels = "05 14 03 03 08 16 16 18 25 25 26 27 36 37 47 47 48 58".split()
    test_graph(9, tuple(sorted(tuple(map(int, e)) for e in labels)))
    raise SystemExit(0)

totals = collections.defaultdict(lambda: [0, 0, 0])
for n in range(
    max(2, args.min_vertices), min(args.limit, args.max_vertices or args.limit) + 1
):
    for graph in graphs(n, args.limit):
        h = len(graph) - n
        if h < args.start:
            continue
        counts = test_graph(n, graph)
        if counts is not None:
            for i, count in enumerate((1,) + counts):
                totals[h][i] += count
    print("completed n", n, sorted(totals.items()), flush=True)
