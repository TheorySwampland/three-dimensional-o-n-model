"""核对 row.md 中各次一元或二元多项式展开，使用有理数。"""

from sympy import Poly, cancel, diff, fraction, symbols

n, d, e, w, j, t = symbols("n d e w j t")
c = 2 * n + 1
base = d + (c - 2) * ((1 - d) ** 2 - w) / c - c * (1 - w) / ((c + 2) * (1 + e))
f1 = base + w * e / ((1 + e) * (1 + 2 * e))
f2 = base + w * e / (1 + e) - (e - d)
dm = e - 2 * w * e**2 / ((1 + e) * (1 + 2 * e))
d0 = (1 - w * (1 + n * e / (1 + e))) / (n + 1)
wm = (1 + e) * (1 + 2 * e) * (1 - (n + 1) * e) / (1 + (n + 3) * e)
wu = 1 / (1 + c * e)
dc = (c - 4) / (2 * (c - 2))
fm = cancel(f1.subs(d, dm))
g = cancel(f2.subs(d, d0))


def positive(expr, lower, change):
    """同时检查展开后分子、分母的全部系数和常数项。"""
    value = cancel(expr.subs(e, change).subs(n, j + lower))
    for p in fraction(value):
        polynomial = Poly(p, j, t)
        assert min(polynomial.coeffs()) >= 0 and polynomial.TC() > 0


assert cancel(fm - f2.subs(d, dm)) == 0
assert cancel(g.subs(w, wm) - fm.subs(w, wm)) == 0
positive(-diff(g, w).subs(w, wm), 1, t)
positive(diff(fm, w).subs(w, 0), 1, 1 / (n + 1 + t))
positive(fm.subs(w, 0), 1, (1 + t) / (n + 1))
positive(((1 + c * e) * fm + diff(fm, w)).subs(w, 0), 1, (1 + t) / (n + 1))
for endpoint in (0, wu):
    positive(f1.subs(d, dc).subs(w, endpoint), 3, dc + t)
print("6 polynomial comparisons verified")
