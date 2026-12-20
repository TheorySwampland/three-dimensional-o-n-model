"""Certified single-site Bessel bounds for the projected XY current."""
from math import factorial

from flint import arb, ctx

ctx.prec = 110
max_t = arb(3042) / 1000
coeff = {m: [arb(1) / (factorial(k) * factorial(k + m)) for k in range(21)]
         for m in (0, 1, 2, 3, 5, 7)}
limit = {3: arb(482) / 10000, 5: arb(46) / 10000, 7: arb(24) / 100000}


def bessel_series(m, z):
    """I_m(t)/(t/2)^m on z=t^2/4, including the truncation error."""
    v = arb(0)
    for a in reversed(coeff[m]):
        v = v * z + a
    return v + arb(0, "1e-29")


def verify(t):
    z = t*t/4
    a = {m: bessel_series(m, z) for m in coeff}
    at = a[1]/(2*a[0])
    a2 = t*t*at*at
    floor = arb(71)/1000
    assert at > floor and 1 - a2 - at > floor
    assert a2 < (367 + 35*t*t)/1000
    assert z*a[2]/a[0] < arb(48)/100
    for m in limit:
        x = t**(m-1) * a[m] / (2**m * a[0])
        assert x*x < limit[m]**2 * (1 + (t/max_t)**(2*m-2))


if __name__ == "__main__":
    assert 2*(arb(232)/100)**21 / factorial(21)**2 < arb("1e-29")
    for i in range(30420):
        verify(arb(2*i+1, 1)/20000)
    print("All 30420 intervals passed.")
