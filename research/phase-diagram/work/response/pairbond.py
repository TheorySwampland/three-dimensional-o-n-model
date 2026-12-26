"""任意弱化邻边的出口证书。另需运行 pair.py 和 pair.cpp。"""
from collections import Counter
from fractions import Fraction as F
from math import prod
from pathlib import Path
import runpy
from pair import lower_bound


def exit_counts():
    moves = (1, -1, 100, -100, 10000, -10000)
    returns, fees = Counter(), Counter()

    def visit(p):
        if p[-1] in moves and len(p) >= 4:
            l = len(p)
            returns[l] += 1
            for t in range(1, l//2+1):
                e = p[t-1], p[t]
                if 0 in e:
                    continue
                h = min(p.index(x) for x in e)
                v = e[1] if p[h] == e[0] else e[0]
                for a in range(h):
                    rest = (*p[a+1:h+1], v)
                    if p[a] in rest:
                        continue
                    if l == 4 and p[1] in rest and p[-1] in rest:
                        continue
                    path = []
                    for y in p[a:h+1]:
                        if y in path:
                            path = path[:path.index(y)+1]
                        else:
                            path.append(y)
                    path.append(v)
                    key = tuple(y-x for x, y in zip(path, path[1:]))
                    assert 2 <= len(key) <= 4
                    fees[l, key] += 2
        if len(p) < 8:
            for d in moves:
                if y := p[-1]+d:
                    visit(p+[y])

    visit([0])
    assert returns == {4: 54, 6: 996, 8: 22734}
    return returns, fees


def check():
    j = F(".654")
    assert 1-2/(5+(6*j)**2/7) < F(".723")
    assert F(".448")*F(".231") < F(".322")**2
    assert F("5.723")+20*F(".448")+10*F(".322") < F("17.91")
    for b, x in ((3, F(".432")), (5, F(".218"))):
        assert x*((b-2*x/(1+x))/(1-x))**2 > j*j*F("17.91")
    assert F(".432")*F(".218") < F(".307")**2
    assert F("5.446")+12*F(".432")+16*F(".307")+2*F(".218") < 16
    z, q, w = F(".21701"), F(".410"), F(".455")
    assert lower_bound(3, 16*j*j) > w
    directory = Path(__file__).resolve().parents[1]
    loops = runpy.run_path(str(directory / "inequality/return.py"))["returns"]()
    p = sum(z**l * q**(l-1) * count /
            prod(1 + 2*q*j/3 for t in ts for j in range(1, t))
            for (l, ts), count in loops.items()) + (w-q)*z*z
    a = z*z*w + z**4 * q**3 * (2 + 5/(1 + 2*q/3))
    lam, s = F("4.7165"), F(".021")
    assert a >= s*(1+p) and lam*z < 1+p
    hazard = lam*(1+4*s)
    budget = [F(".940"), F(".045"), F(".013"), F(".002")]
    assert sum(budget) == 1
    t, delta = F(".33"), F(".94")
    returns, fees = exit_counts()
    cost = {l: z**l*q**(l-1) for l in (4, 6, 8)}
    direct = 2*z*z*w + sum(cost[l]*l*n/3 for l, n in returns.items())
    assert direct < F(".057")
    assert direct*hazard < delta*t*budget[0]
    for key in {key for _, key in fees}:
        d = len(key)
        loss = sum(fees[l, key]*cost[l] for l in cost)
        assert loss*hazard**d < delta*t*budget[d-1]
    print("任意弱化的返回与出口检验通过")


if __name__ == "__main__":
    check()
