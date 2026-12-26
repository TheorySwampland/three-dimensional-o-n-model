"""整数展开核对 chain.md 中有一个指定因子的协方差。"""

from collections import Counter
from itertools import permutations, product

from moment import MomentPolynomial, expand, use_gap


def terms_by_degree():
    raw = [MomentPolynomial({(): 1})]
    raw += [MomentPolynomial({(j,): 1}) for j in range(1, 5)]
    _, m, m2, m3, m4 = raw
    skew = -m3 + 3 * m * m2 - 2 * m**3
    covariance = m4 - 2 * m * m3 + 2 * m**2 * m2 - m2**2
    result = [Counter() for _ in range(5)]
    for order, polynomial in enumerate((skew, -covariance)):
        for indices, weight in polynomial.items():
            if not weight:
                continue
            assert len(indices) <= 3 and sum(indices) == 3 + order
            padded = (0,) * (3 - len(indices)) + indices
            for shift in product((0, 1), repeat=3):
                new_indices = tuple(j + d for j, d in zip(padded, shift))
                degree = sum(shift)
                for perm in permutations(new_indices):
                    result[degree + order][perm] += weight * 2**degree
    return result


if __name__ == "__main__":
    for power, terms in enumerate(terms_by_degree()):
        polynomial = expand(terms, 3)
        for index in (2, 1):
            polynomial = use_gap(polynomial, index)
        coefficients = list(polynomial.values())
        assert min(coefficients) >= 0
        positive = [v for v in coefficients if v > 0]
        print(power, len(positive), min(positive))
