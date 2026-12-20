"""Check the finite polynomial cases in channel.md with integer coefficients."""

from math import comb


def check(n, u, right):
    D = n * n
    c = [0] * (D + 1)
    for i in range(n):
        a = comb(n - 1, i) * (n - 2) ** i * (n + 2) ** (n - 1 - i)
        c[n * i] += a
        c[n * i + n] += (n - 1) * a
        c[n * i + n - 1] += u * n * a
    for i in range(n + 1):
        e = -1 if u == -1 and right else 1
        c[(n - 1) * i] -= e**n * u**i * comb(n, i) * (n + 2) ** (n - 1)
    out = [0] * (D + 1)
    for i, z in enumerate(c):
        if z == 0:
            continue
        off = 0 if right else i
        b = i if right else D - i
        for j in range(b + 1):
            out[off + j] += z
            z = z * (b - j) // (j + 1)
    return out


if __name__ == "__main__":
    for n in range(3, 64):
        for u in (-1, 1):
            for right in (False, True):
                a = check(n, u, right)
                count = 0
                while min(a) < 0 and count < 50:
                    a = [x + y for x, y in zip([0] + a, a + [0])]
                    count += 1
                assert min(a) >= 0, (n, u, right)
                if count:
                    print(n, u, right, count, flush=True)
    print("passed")
