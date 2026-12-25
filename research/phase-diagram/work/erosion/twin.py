"""Exact certificate for twin.md. Use uv run --no-project python -B twin.py."""
from collections import defaultdict
from fractions import Fraction as F
from math import factorial

from star import add_charge, remove_positive, canonical


def poly_add(a, b):
    return [sum(items) for items in zip(a+[0]*max(len(b)-len(a),0),
                                        b+[0]*max(len(a)-len(b),0))]


def poly_times(a, b):
    r = [0]*(len(a)+len(b)-1)
    for j, v in enumerate(a):
        for k, w in enumerate(b):
            r[j+k] += v*w
    return r


def positive(poly, lower, upper, depth=0):
    # Lower bound on [lower,upper] by endpoint powers and subdivision.
    val = sum(a*(lower if a >= 0 else upper)**k for k, a in enumerate(poly))
    if val > 0:
        return
    assert depth < 30
    mid = (lower+upper)/2
    positive(poly, lower, mid, depth+1)
    positive(poly, mid, upper, depth+1)


def certify():
    beta, mu, g = F('.47'), F('.256'), F('.3406')
    h = F('.341')
    assert 1-1/(3*F('.5055')) < g < h
    assert F(1, 2)+2*h**2/3 < F('.58')
    assert (F(1, 2)-2*h**2/3)/(1+h) > F('.31')
    assert 4*F('1.17')**2*F('.07') > F('.32')*(1+F('2.66')*F('.07'))
    x = (beta/2)**2
    nmax = 9
    zero = (0,)*6
    one = (-1, 0, 0, 0, 0, 1)
    pair = (-1, -1, 0, 0, 1, 1)
    shared = (-2, 0, 0, 0, 1, 1)
    triple = (-1, 0, 0, 0, 1, 1)
    double = (-1, 0, 0, 0, 0, 2)
    coeff = defaultdict(F)
    A = {zero: 1}
    d = e = F(0)
    for n in range(nmax+1):
        words = add_charge(A, 1)
        B = remove_positive(words)
        t = x**n / factorial(n)**2
        cost = mu*t*(1-3*beta/(n+1))
        d += cost*words[double]
        e += cost*words[triple]
        for word, count in A.items():
            coeff[canonical(word)] += t*(n-3*beta*g)*count - cost*B[word]
        A = add_charge(words, -1)

    tail = 36*(36*x)**(nmax+1)/factorial(nmax+1)**2/(1-36*x/(nmax+2)**2)
    assert min(d, e, coeff[pair], coeff[shared]) > 0
    loss = F(0)
    for word, a in coeff.items():
        if a < 0 and word != one:
            assert word == (-word[-1], 0, 0, 0, 0, word[-1]) and word[-1] >= 2
            loss -= a*F('.58')*F(5, 4)
    base = [coeff[zero] - mu*tail - F('.0004'), coeff[one]+d, coeff[pair]-loss]
    for L, lo, hi in [(F(5, 4), F(0), F('.07')), (F('1.17'), F('.07'), h)]:
        # Endpoints of 0 <= a <= u-.31u^2, and two possible lower bounds.
        positive(base, lo, hi)
        for b, denom in [(e,[1]), (e+coeff[shared], [1, 2*L])]:
            gain = poly_add([-d*t for t in denom], [0, (5-L)*b/2])
            p = poly_add(poly_times(base,denom), poly_times([0, 1, -F('.31')], gain))
            positive(p, lo, hi)
    print('positive')


if __name__ == '__main__':
    certify()
