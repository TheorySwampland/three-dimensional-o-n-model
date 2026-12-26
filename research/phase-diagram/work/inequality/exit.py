"""给定出口的返回路计数，核查任意诱导子图上的补偿。"""

from collections import Counter
from fractions import Fraction as F


def count():
    moves = (1, -1, 100, -100, 10000, -10000)
    counts = Counter()

    def visit(p):
        if p[-1] in moves and len(p) >= 4:
            l = len(p)
            for t in range(1, l//2 + 1):
                if p[t] in p[:t]:
                    continue
                for a in range(t):
                    if p[a] in p[a+1:t+1]:
                        continue
                    if l == 4 and all(w in p[a+1:t+1] for w in (p[1], p[-1])):
                        continue
                    path = []
                    for y in p[a:t+1]:
                        if y in path:
                            path = path[:path.index(y)+1]
                        else:
                            path.append(y)
                    key = tuple(x-y for x, y in zip(path[1:], path))
                    counts[l, key] += 1 if 2*t == l else 2
        if len(p) < 8:
            for dx in moves:
                if y := p[-1] + dx:
                    visit(p + [y])

    visit([0])
    return counts


if __name__ == "__main__":
    c = count()
    b = [53, 28, 13, 6]
    hazard = F(476, 100)*(1+4*F(28, 1000))
    for key in {k for _, k in c}:
        d = len(key)
        loss = sum(c[l, key] * F(218, 1000)**l * F(559, 1000)**(l-1)
                   for l in (4, 6, 8))
        assert loss*hazard**d < F(138, 1000)*F(b[d-1], 100)
    print("出口检查通过")
