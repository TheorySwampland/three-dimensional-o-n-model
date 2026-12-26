"""实心 3×3×4 自由管中心键的 Ising 不等式，全部使用整数。"""

from math import factorial


def weights(a):
    # q = a/1000，每层面内 12 键，相邻层之间 9 键。
    states = range(512)
    power = [a**n * 1000 ** (33 - n) for n in range(34)]
    cut = [((v ^ (v >> 1)) & 219).bit_count()
           + ((v ^ (v >> 3)) & 63).bit_count() for v in states]
    layer = [sum(power[cut[v] + cut[w] + (v ^ w).bit_count()]
                 for w in states) for v in states]
    total = changed = 0
    for v in states:
        for w in states:
            n = (v ^ w).bit_count()
            weight = layer[v] * layer[w] * (power[n] // 1000**24)
            total += weight
            if (v ^ w) & 16:
                changed += weight
    return total, changed


def check():
    # 逆温 t/10，对 exp(t/5) 取下界。
    for t, a in ((4, 450), (6, 302)):
        factor = 5**12 * factorial(12)
        assert a * sum((factor // (5**j * factorial(j))) * t**j
                       for j in range(13)) > 1000 * factor
        z, d = weights(a)
        if t == 4:
            assert 2 * 1000 * d < 146 * z
        else:
            assert 10000 * d < 67 * 1000**75
        print(t, a, "通过")


if __name__ == "__main__":
    check()
