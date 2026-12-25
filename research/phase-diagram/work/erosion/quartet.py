"""quartet.md 的有理数证书。运行 uv run --no-project python -B quartet.py。"""

from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import factorial

from star import add_charge, canonical


zero = (0,) * 6
single = (-1, 0, 0, 0, 0, 1)
shared = (-2, 0, 0, 0, 1, 1)
separate = (-1, -1, 0, 0, 1, 1)
double = (-2, 0, 0, 0, 0, 2)


@lru_cache(None)
def pair_count(word):
    if not any(word):
        return 1
    costs = []
    for sign in (1, -1):
        p = tuple(sign * x for x in word)
        for i, u in enumerate(p):
            if u >= 0:
                continue
            count = 0
            for j, v in enumerate(p):
                if v <= 0:
                    continue
                nex = list(p)
                nex[i] += 1
                nex[j] -= 1
                count += pair_count(canonical(tuple(sorted(nex))))
            costs.append(count)
    return min(costs)


def upper_polynomial(coeff, tail, d_min, d, u_max):
    # h, v are the average moments on three and four distinct labels.
    c = F(1, 2) + F(2, 3) * ((1+d)*u_max)**2
    p = 1 + F(2, 3)*d**2 + F(16, 3)*d**3 + F(11, 3)*d**4
    q = 1 + 14*d**2 - 18*d**3 + F(26, 3)*d**4
    loss = F(28, 3)*p + F(16, 3)*c*q
    out = defaultdict(F)
    out[0] = coeff[zero] + tail
    out[1] = coeff[single]
    out[2] = coeff[double]*c*(1+4*d*d) + coeff[separate]*(2+F(4, 3)*d*d)
    factor = 4*(1-F(2, 3)*d)
    assert coeff[shared] >= factor*u_max*coeff[separate]
    out[2] += coeff[shared]*(1-d_min*d_min)
    out[3] = -factor*coeff[separate]*(1-d_min*d_min)
    out[4] = loss*coeff[separate]
    for word, weight in coeff.items():
        n = sum(j for j in word if j > 0)
        if n >= 3:
            out[n] += weight*pair_count(word)*(1+4*d*d)*(1+d)**(n-2)
    return out


def maximum(poly, a, b):
    return sum(t*(b if t > 0 else a)**i for i, t in poly.items())


def verify(p, q, lo, hi, depth=0):
    best = min(maximum(p, lo, hi), maximum(q, lo, hi))
    if best < -F('.00001'):
        return
    assert depth < 24
    mid = (lo+hi)/2
    verify(p, q, lo, mid, depth+1)
    verify(p, q, mid, hi, depth+1)


def certificate():
    beta, g = F('.4669'), F('.3406')
    assert 1-1/(3*F('.5055')) < g
    x = (beta/2)**2
    a, b = defaultdict(F), defaultdict(F)
    words = {zero: 1}
    for n in range(11):
        t = x**n / factorial(n)**2
        assert sum(words.values()) == 36**n
        for word, m in words.items():
            a[canonical(word)] += t*(n-3*beta*g)*m
            b[canonical(word)] += t*(n*n-3*beta*n)*m
        words = add_charge(add_charge(words, 1), -1)
    tail = 11**2 * (36*x)**11 / factorial(11)**2 / (1-36*x/11**2)
    assert all(a[w] > 0 for w in a if w != zero)
    assert a[zero] + a[single]*F('.13') > 0
    diff = {k: b[k]-a[k] for k in b}
    assert all(b[w] > 0 and diff[w] > 0 for w in b if w not in (zero, single))
    for lower, upper, d_max in [
        ('0', '.09', '.25'), ('.09', '.11', '.155'), ('.11', '.13', '.14')
    ]:
        lo, hi, d = F(lower), F(upper), F(d_max)
        assert 4*(1+d)**2*lo >= (1-4*d)*(1+(3-2*d)*lo)
        cuts = [F(0), d] if lo < F('.11') else [F('.01')*i for i in range(15)]
        assert cuts[-1] == d
        for left, right in zip(cuts, cuts[1:]):
            p = upper_polynomial(b, tail, left, right, hi)
            q = upper_polynomial(diff, tail, left, right, hi)
            verify(p, q, lo, hi)
    print('verified')


if __name__ == '__main__':
    certificate()
