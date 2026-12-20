"""Rational certificate for port-spaced.md. Uses a C++17 compiler."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
from subprocess import check_call, check_output
from tempfile import TemporaryDirectory


BETA = F("0.4305")
LOW = F("0.21041")
HIGH = F("0.21044")
C = F("0.22015")
RADIUS = {-63: F("0.21945"), -31: F("0.20680"), 31: F("0.20870"),
          15: F("0.19725"), 27: F("0.19725"), 7: F("0.191"), 11: F("0.191")}
LOSS = {-63: F("0.0796"), -31: F("0.0602"), 31: F("0.0670"),
        15: F("0.0469"), 27: F("0.0469")}


def bessel(order):
    a = BETA / 2
    terms = [a**(2*k+order)/(factorial(k)*factorial(k+order)) for k in range(9)]
    lower = sum(terms[:-1])
    return lower, lower + terms[-1]/(1-a*a)


def arithmetic():
    b0, b1 = bessel(0), bessel(1)
    assert LOW < b1[0]/b0[1] and b1[1]/b0[0] < HIGH
    assert LOW/(1-LOW**2) > C
    # Schram, Barkema and Bisseling, arXiv:1104.2184, Table I.
    assert 2941370856334701726560670 * HIGH**35 < 6
    assert F("3.163")**2 > 10
    assert 1/(1-(F("5.163")/6)**2) < F("3.86")
    assert F("1.094")**5 > F(5,4)**2
    assert 16*F("1.094")*HIGH**2 < 1


def counts():
    src = Path(__file__).with_suffix(".cpp")
    with TemporaryDirectory() as directory:
        exe = Path(directory)/"count"
        check_call(["c++", "-O3", "-std=c++17", str(src), "-o", str(exe)])
        rows = check_output([str(exe)], text=True).splitlines()
    ret, cycle, maximum = {}, {i: {} for i in LOSS}, {}
    for line in rows:
        kind, *values = line.split()
        label, *row = map(int, values)
        if kind == "ret":
            ret[label] = row
        elif kind == "cyc":
            cycle[label][row[0]] = row[1:]
        else:
            assert kind == "max"
            maximum[label], = row
    assert ret.keys() == RADIUS.keys() and maximum.keys() == LOSS.keys()

    for label, values in ret.items():
        assert len(values) == 7 and values[0] == abs(label).bit_count()
        terms = [F(v, 36**k) for k, v in enumerate(values, 1)]
        upper = (1+sum(terms)+F("2.86")*terms[-1])/6
        print("return", label, values, upper, "<", RADIUS[label])
        assert upper < RADIUS[label]
    for label, row in cycle.items():
        degree = abs(label).bit_count()
        assert set(row) == set(range(2, 23, 2)) and maximum[label] > 0
        assert all(len(v) == degree for v in row.values())
        tail = 5*maximum[label]*HIGH**24/(1-16*F("1.094")*HIGH**2)
        first = [sum(v[q]*HIGH**k for k, v in row.items())+tail
                 for q in range(degree)]
        upper = sum(first)/2 + max(first)
        print("cycle", label, maximum[label], upper, "<", LOSS[label])
        assert upper < LOSS[label]


def product():
    assert max(RADIUS.values()) < C
    low = RADIUS[15]/(LOW*(1-LOSS[15]))
    high = RADIUS[-31]/(LOW*(1-LOSS[-31]))
    ll = RADIUS[31]*RADIUS[15]/(C*LOW*(1-LOSS[31]))
    lh = RADIUS[31]*RADIUS[-31]/(C*LOW*(1-LOSS[31]))
    hh = RADIUS[-63]*RADIUS[-31]/(C*LOW*(1-LOSS[-63]))
    assert low < 1 < high
    for key, ratio in [("LL", ll), ("LHL", ll*high), ("LH", lh),
                       ("HH", hh*low**4), ("interior", high*low**4)]:
        print(key, ratio, "< 1")
        assert ratio < 1


if __name__ == "__main__":
    arithmetic()
    counts()
    product()
