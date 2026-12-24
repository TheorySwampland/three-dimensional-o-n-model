"""star.md 的有限个有理数比较，运行 uv run --no-project python -B star.py。"""

from collections import defaultdict
from fractions import Fraction as F
from math import factorial


def add_charge(words, step):
    output = defaultdict(int)
    for word, count in words.items():
        for i in range(6):
            item = list(word)
            item[i] += step
            output[tuple(sorted(item))] += count
    return output


def remove_positive(words):
    output = defaultdict(int)
    for word, count in words.items():
        for i, q in enumerate(word):
            if q > 0:
                item = list(word)
                item[i] -= 1
                output[tuple(sorted(item))] += count
    return output


def canonical(word):
    return min(word, tuple(-value for value in reversed(word)))


def certificate():
    beta, g, mu = F(".474"), F(".3406"), F(".22675")
    assert 1 - 1 / (3 * F(".5055")) < g
    h = F(".341")
    assert (F(1, 2) - 2 * h**2 / 3) / (1 + h) > F(".31")
    assert F(15, 16)**2 > F(".87")

    x = (beta / 2)**2
    n_max = 9
    zero = (0,) * 6
    one = (-1, 0, 0, 0, 0, 1)
    pair = (-1, -1, 0, 0, 1, 1)
    shared = (-2, 0, 0, 0, 1, 1)
    coeff = defaultdict(F)
    A = {zero: 1}
    for n in range(n_max + 1):
        amplitudes = add_charge(A, 1)
        B = remove_positive(amplitudes)
        assert set(A) == set(B)
        assert sum(A.values()) == 36**n
        t = x**n / factorial(n)**2
        for word, count in A.items():
            coeff[canonical(word)] += t * (
                (n - 3 * beta * g) * count
                - mu * (1 - 3 * beta / (n + 1)) * B[word]
            )
        A = add_charge(amplitudes, -1)
    assert all(value >= 0 for word, value in coeff.items() if word != one)

    tail = (
        36 * (36 * x)**(n_max + 1) / factorial(n_max + 1)**2
        / (1 - 36 * x / (n_max + 2)**2)
    )
    gain = mu * x * (1 - 3 * beta / 2)
    a = coeff[zero] - mu * tail
    b = coeff[one]
    c = coeff[pair] + gain * 30 * F(".31")
    d = F(".87") * (coeff[shared] + 120 * gain)
    w = F(".119")
    assert c > 0 and d > 0
    assert a - 2 * w**3 * d - (b + 3 * w**2 * d)**2 / (4 * c) > F(".00029")
    print("电荷类", len(coeff), "下界通过")


if __name__ == "__main__":
    certificate()
