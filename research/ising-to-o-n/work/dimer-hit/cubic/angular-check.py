"""区间 [1/8,7] 上两种低维角积分的有理数证书。"""

from fractions import Fraction as F
from functools import lru_cache
from math import isqrt

S = 10**42
N_EXP = 80
N_POS = 180
N_NEG = 80


def updiv(a, b):
    return -((-a) // b)


def sqrtlo(x):
    return F(isqrt(x.numerator * S**2 // x.denominator), S)


def sqrthi(x):
    return sqrtlo(x) + F(1, S)


def moment_table(d):
    """对称 Beta(d/2,d/2) 的 E[y^k (1-y)^j] 乘 S 向下取整。"""
    table = []
    a = F(1)
    for k in range(N_EXP + N_POS + 3):
        b = a
        row = []
        for j in range(N_NEG):
            row.append(int(S * b))
            b *= F(d + 2*j, 2*(d+k+j))
        table.append(row)
        a *= F(d + 2*k, 2*(d+k))
    return table


def prove(d):
    tab = moment_table(d)

    @lru_cache(None)
    def data(J):
        p, q = 2 * J.numerator, J.denominator
        lo, hi = [S], [S]
        for k in range(1, N_EXP + 1):
            lo.append(lo[-1] * p // (q*k))
            hi.append(updiv(hi[-1] * p, q*k))
        # 截断余项至多为下一项的两倍。以下积分单位是 S^2。
        tail = 2 * S * updiv(hi[-1] * p, q*(N_EXP+1))
        lower = [sum(c * tab[k+j][0] for k, c in enumerate(lo))
                 for j in range(3)]
        upper = [tail + sum(c * (tab[k+j][0]+1)
                            for k, c in enumerate(hi)) for j in range(3)]
        return (lo, hi, tail, lower, upper,
                F(2*lower[1], upper[0]), F(2*upper[1], lower[0]),
                F(2*lower[2], upper[1]), F(2*upper[2], lower[1]))

    def check(left, right):
        ml, ul = data(left)[5], data(left)[7]
        lo, hi, tail, lower, upper, _, mh, _, uh = data(right)
        L = ml * (d+2) / (d+ml)
        A0 = d * ml * (1+sqrtlo(uh/2)) / (2*uh*right)
        A1 = d * mh * (1+sqrthi(ul/2)) / (2*ul*left)
        D0 = d + 2*d/(d+8*right)
        D1 = d + 2*d/(d+8*left)
        B0 = d * ml * D0 / (4*uh*right**2)
        B1 = d * mh * D1 / (4*ul*left**2)
        low = ml + A0
        high = mh + A1
        Q0 = (low + sqrtlo(low**2 + 4*B0))/2
        Q1 = (high + sqrthi(high**2 + 4*B1))/2
        if Q0 <= 2:
            return False
        eta1 = B1 / Q0
        a = Q1**2/(Q1**2+B0)

        # A_+ 的上界。先积 y/(1-z y)，z=2/Q0。
        z = F(2) / Q0
        p, q = z.numerator, z.denominator
        t = updiv(upper[1]*q, q-p)
        for j in reversed(range(N_POS)):
            t = (updiv(p*t, q) + tail
                 + sum(c*(tab[k+j+1][0]+1) for k, c in enumerate(hi)))
        X = Q0 * (1 - F(lower[1], t))

        # A_- 的下界。所有被省去的项非负。
        z = F(2) / (2+eta1)
        p, q = z.numerator, z.denominator
        t = 0
        for j in reversed(range(N_NEG)):
            t = p*t//q + sum(c*tab[k+1][j] for k, c in enumerate(lo))
        Y = (2+eta1)*F(upper[1], t) - eta1
        assert X > 0 and Y > 0
        return min(a/X + (1-a)/Y, 1/Y) > 1/L

    pending = [(F(1,8), F(7), 0)]
    accepted = []
    while pending:
        left, right, depth = pending.pop()
        assert depth < 22, (d, left, right)
        if check(left, right):
            accepted.append(depth)
        else:
            mid = (left+right)/2
            pending.extend([(left, mid, depth+1), (mid, right, depth+1)])
    print(d, len(accepted), max(accepted))


if __name__ == "__main__":
    prove(2)
    prove(3)
