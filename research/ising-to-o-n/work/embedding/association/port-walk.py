"""Exact short-walk bounds used in port-walk.md.  Standard library only."""
from fractions import Fraction as F
from itertools import product
from math import factorial

AXIS = ((1, 0, 0), (0, 1, 0), (0, 0, 1),
        (-1, 0, 0), (0, -1, 0), (0, 0, -1))
ZERO = (0, 0, 0)
C = F(423, 2000)
G_LOW, G_HIGH = F(2068, 10000), F(207, 1000)


def count_fixed_first(step_count):
    # For paths of length at most 12, offsets in radix 32 are injective.
    moves = (1, -1, 32, -32, 1024, -1024)
    counts = [0] * (step_count + 1)
    used = {0}

    def visit(location, step):
        counts[step] += 1
        if step == step_count:
            return
        used.add(location)
        for move in moves:
            target = location + move
            if target not in used:
                visit(target, step + 1)
        used.remove(location)

    visit(1, 1)
    return counts[1:]


def bessel_interval(order, terms=8):
    total = sum(C ** (2*k + order) / (factorial(k) * factorial(k+order))
                for k in range(terms))
    extra = C ** (2*terms + order) / (factorial(terms)*factorial(terms+order))
    return total, total + extra/(1-C*C)


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def walk_table(allowed, cycle):
    # The incoming direction p points from the current site to its predecessor.
    table = {(ZERO, p): 1 for p in allowed}
    counts = []
    for k in range(1, 13):
        fresh = {}
        for point in product(range(-k, k+1), repeat=3):
            distance = sum(abs(x) for x in point)
            if distance > k or (distance-k) % 2:
                continue
            choices = []
            for p in range(6):
                neighbor = add(point, AXIS[p])
                term = table.get((neighbor, (p+3) % 6), 0)
                if point == ZERO and p not in allowed:
                    term = 0
                choices.append(term)
            if point == ZERO:
                if k % 2 == 0:
                    counts.append(sum(choices))
                if not cycle:
                    for p in allowed:
                        fresh[(ZERO, p)] = sum(choices)
                continue
            for p in range(6):
                others = choices[:p] + choices[p+1:]
                upper = sum(others) - min(others)
                if not cycle:
                    upper += choices[p]
                fresh[(point, p)] = upper
        table = fresh

    maximum = max(table.values())
    d = len(allowed)
    if cycle:
        counts[0] = 0
        counts[1] = d*(d-1) - sum((p+3) % 6 in allowed for p in allowed)
    weight, branching, scale = ((G_HIGH, 4, F(1)) if cycle
                                else (F(1, 6), 5, F(1, 6)))
    tail = d*maximum*branching * weight**14/(1-(branching*weight)**2)
    bound = scale * (int(not cycle) + sum(count * weight**(2*i+2)
                         for i, count in enumerate(counts)) + tail)
    return counts, maximum, bound

def main():
    b0, b1 = bessel_interval(0), bessel_interval(1)
    assert G_LOW < b1[0]/b0[1] and b1[1]/b0[0] < G_HIGH
    counts = count_fixed_first(12)
    print("Fixed first step", counts, flush=True)
    assert counts[-1] == 33140457 and counts[-1] * G_HIGH**11 < 1

    radius = {5: F(2067, 10000), 4: F(1961, 10000)}
    touch = {5: F(691, 10000), 4: F(451, 10000)}
    for directions in [(0, 1, 2, 3, 4), (0, 1, 2, 3), (0, 1, 3, 4)]:
        for cycle in (False, True):
            values, maximum, bound = walk_table(directions, cycle)
            print(directions, "cycle" if cycle else "return",
                  values, maximum, bound, flush=True)
            assert bound < (touch if cycle else radius)[len(directions)]

    assert radius[5] < C
    assert radius[5]*radius[4]/C < (1-touch[5])*G_LOW
    assert radius[4] < (1-touch[4])*G_LOW
    assert 6*C-1 > 6*G_HIGH**2/(1-G_HIGH**2)
    assert C < G_LOW/(1-G_LOW**2)


if __name__ == "__main__":
    main()
