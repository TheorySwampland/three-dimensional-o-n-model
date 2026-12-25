"""Compute the quadratic coefficient from the twelve-site cycle."""
from functools import cache
from math import comb, factorial

order = 144
scale = 2**order * factorial(order)
coeff = [0] * (order + 8)
for power in range(order + 1):
    common = (scale // (2**power * factorial(power))) * 9**power
    for k in range(power // 2 + 1):
        coeff[power - 2*k] += common * comb(power, k)


@cache
def per_distance(r, d):
    return sum(
        coeff[abs(t)]**(11-r) * coeff[abs(t+1)]**r * coeff[abs(t+d)]
        for t in range(-order-4, order+5)
    )


def moment(i, j, d=0):
    """Unnormalized moment of source i-j plus d times the closing bond."""
    return per_distance(j-i, d)


v = [-20, 21] + [0] * 8 + [21, -20]
z = moment(0, 0)
a = sum(v[i]*moment(0, i) for i in range(12))
b = sum(v[i]*moment(i, 11) for i in range(12))
c = moment(0, 11)
pairs = [(i, j, v[i]*v[j]*(1+(i < j))) for i in range(12) for j in range(i, 12)
         if v[i] and v[j]]
d = sum(t*moment(i, j) for i, j, t in pairs)
r = sum(t*(moment(i, j, 1)+moment(i, j, -1)) for i, j, t in pairs)
q = (a+b)**2 + 2*c*d - z*r
print(10**8*q//z**2)
assert -2371266*z**2 < 10**8*q < -2371265*z**2
assert 24*3**99*9**(order+1)*10**50 < factorial(order+1)
