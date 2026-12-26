"""有限磁化率的球形模型上界的证书，见 mass.md。"""
from collections import Counter
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import sys

from phase import check
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'xy'))
from memory import canonical, next_step


def count():
    paths = {(): 1}
    for n in range(10):
        assert 500*25**n*sum(paths.values()) <= 739*119**n
        if n < 9:
            new = Counter()
            for p, w in paths.items():
                for s in next_step(p):
                    new[canonical(p+(s,))] += w
            paths = new
    idx = {p: i for i, p in enumerate(paths)}
    rows = [[idx[canonical(p[1:]+(s,))] for s in next_step(p)]
            for p in paths]
    counts = [1]*len(paths)
    for n in range(10, 40):
        old = counts
        counts = [sum(old[i] for i in row) for row in rows]
        total = sum(w*v for w, v in zip(paths.values(), counts))
        assert 500*25**n*total <= 739*119**n
    assert all(25*x < 119*y for x, y in zip(counts, old))


def response(x):
    # f(x)=(exp(2x)+1)/(exp(2x)-1)-1/x 的下界和上界。
    e = sum((2*x)**j/factorial(j) for j in range(25))
    u = e + 2*(2*x)**25/factorial(25)
    assert 0 < x <= 4
    return (u+1)/(u-1)-1/x, (e+1)/(e-1)-1/x



def estimate(left, right, root, upper, lower):
    left, right, s, upper, lower = map(F, (left, right, root, upper, lower))
    chi = F('1.478') / (1-F('4.76')*response(right)[1])
    i = F('.25275') - s/F('12.58') + s*s/F('61.9')
    assert chi > 0 and i > 0 and s*s*chi*i <= 1
    bound = 1 - (1/i-s*s)/6
    print(float(right), float(chi), float(bound))
    assert bound < upper and lower-upper > 1/(6*left)


if __name__ == '__main__':
    assert 4*F(22,7) < F('12.58') and 2*F('3.14')**3 > F('61.9')
    check('.544', '.563', '1.37251', 0, '.14232', beta=F('.618'))
    check('.563', '.575', '1.41725', 0, '.15917', beta=F('.626'))
    check('.575', '.584', '1.45184', 0, '.14957', beta=F('.640'))
    estimate('.618', '.626', '.305', '.291', '.563')
    estimate('.626', '.640', '.178', '.3084', '.575')
    estimate('.640', '.6453', '.097', '.322', '.584')
    count()
    print("通过")
