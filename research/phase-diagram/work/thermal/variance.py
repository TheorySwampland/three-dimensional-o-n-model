"""Check the rational bounds on the one-site quantile estimate."""

from fractions import Fraction


def verify() -> None:
    c = Fraction(38, 25)
    kappa = Fraction(999, 1000)
    scale = 10_000
    for n in range(80):
        target = (n + 2) * scale ** (n + 1)
        low, high = scale, 3 * scale
        while high - low > 1:
            mid = (low + high) // 2
            if mid ** (n + 1) <= target:
                low = mid
            else:
                high = mid
        y = Fraction(low * (n + 2), scale * (n + 1))
        if 192 * max(c - kappa * y, 0) ** 2 + 5 * c >= kappa * y * (n + 2):
            raise ArithmeticError(("quadratic", n))
        if 54 * c >= kappa * y * (n + 51):
            raise ArithmeticError(("small", n))
    print(80)


if __name__ == "__main__":
    verify()
