"""三维自避路的九步记忆计数。只用整数运算。"""


def canonical(path):
    table = {}
    result = []
    for step in path:
        if step not in table:
            number = len(table) // 2 + 1
            table[step], table[-step] = number, -number
        result.append(table[step])
    return tuple(result)


def next_step(path):
    blocked = set()
    vector = [0] * 4
    for step in reversed(path):
        vector[abs(step)] += 1 if step > 0 else -1
        if sum(map(abs, vector)) == 1:
            axis = next(i for i in (1, 2, 3) if vector[i])
            blocked.add(-axis * vector[axis])
    for step in (-1, 1, -2, 2, -3, 3):
        if step not in blocked:
            yield step


def check():
    paths = {()}
    for _ in range(9):
        paths = {
            canonical(p + (s,)) for p in paths for s in next_step(p)
        }
    assert len(paths) == 39640
    indices = {p: i for i, p in enumerate(paths)}
    neighbours = [
        [indices[canonical(p[1:] + (s,))] for s in next_step(p)]
        for p in paths
    ]
    counts = [1] * len(paths)
    for _ in range(30):
        old = counts
        counts = [sum(old[i] for i in row) for row in neighbours]
    assert min(old) > 0
    assert all(25 * x < 119 * y for x, y in zip(counts, old))
    print("九步记忆计数上界成立，状态数", len(paths))


if __name__ == "__main__":
    check()
