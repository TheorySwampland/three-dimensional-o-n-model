"""一般角权的方差与梯度比较的整系数证书。"""

import sympy as s


D, G, E, Z = s.symbols("d g e z")


def by_variable(poly, index, power, transform):
    """抽取幂次相同的项，再改变其单项式。"""
    return s.Poly.from_dict(
        {transform(*ijk): coefficient
         for ijk, coefficient in poly.terms() if ijk[index] == power},
        D, G, E,
    )


def certify(poly, upper, offset):
    d, g, e = [s.Poly(b, D, G, E) for b in (D, G, E)]
    factor = min(i for (i, j, k), c in poly.terms())
    assert factor == 2
    degree = poly.degree(E)
    u, l = d + 2, 2 * d
    if not upper:
        # e = g/(1+r)，随后 g = u s/[l (1+s)]
        X = sum(
            by_variable(poly, 2, a, lambda i,j,k: (i-factor, j+k, 0))
            * (1+e)**(degree-a)
            for a in range(degree+1)
        )
        M = max(j+k for (i, j, k), c in poly.terms())
        Y = sum(
            by_variable(X, 1, a, lambda i,j,k: (i, j, k))
            * l**(M-a) * u**a * (1+g)**(M-a)
            for a in range(M+1)
        )
    else:
        # e = u/[l (1+r)]，随后 g = (u+l s)/[l (1+s)]
        X = sum(
            by_variable(poly, 2, a, lambda i,j,k: (i-factor, j, 0))
            * (1+e)**(degree-a) * l**(degree-a) * u**a
            for a in range(degree+1)
        )
        M = poly.degree(G)
        Y = sum(
            by_variable(X, 1, a, lambda i,j,k: (i, 0, k))
            * l**(M-a) * (1+g)**(M-a) * (u+l*g)**a
            for a in range(M+1)
        )
    result = sum(
        by_variable(Y, 0, a, lambda i,j,k: (0, j, k)) * (d+offset)**a
        for a in range(Y.degree(D)+1)
    )
    print(result.degree_list(), len(result.terms()), min(result.coeffs()))
    assert min(result.coeffs()) > 0
    base = result.eval(D, 0).eval(E, 0)
    assert not base.is_zero
    if upper:
        assert base.eval(G, 0) > 0


def check(multiplier, offset, c, j):
    d, g, e, z = [s.Poly(b, D, G, E, Z) for b in (D, G, E, Z)]
    m, n = 1+g, 1-g
    W, t = m*n, d*(1-n*e)+n
    k, q = 1-e, g+multiplier*z
    V = n*W
    H = t*z*(1+(multiplier-1)*k)-n*(d*(1+e*g)-2*g*k)
    R = multiplier*z*H-k*V
    B = d*g*t*z-d*d*W*(1-n*e)
    P = (
        (1-q*q)*(H*H+k*k*V*t)*z*n*t
        + (-(d-2)*q*z*n*t+d*(1-q*q)*n*t+B*(1-q))*H*R
        + ((d-1)*z*n*t+d*(g+q)*n*t+B)*R*R
    ).exquo(n)
    assert P.degree(Z) == 3
    Pz = [
        by_variable(P, 3, a, lambda i,j,k,l: (i, j, k))
        for a in range(4)
    ]
    d, g, e = [s.Poly(b, D, G, E) for b in (D, G, E)]
    m, n = 1+g, 1-g
    W, t = m*n, d*(1-n*e)+n
    if multiplier == 1:
        assert Pz[3] == e*W*(d+2*n-n*e)*t*t
    else:
        assert Pz[3] == e*W*((2-e)*d*(1+n*e)+n*(4-3*e))*t*t
    assert Pz[0] == d*d*e*(1-e)*n**5*m*m*(2-n*e)
    for w, h in [
        (d*W*(1-n*e), g*t),
        (d*n*(j+c*n*e)*(d*(1-n*e)+2), j*e*(d+2*n)*t),
    ]:
        poly = -sum(Pz[i]*w**i*h**(3-i) for i in range(4))
        for upper in (False, True):
            certify(poly, upper, offset)


if __name__ == "__main__":
    check(1, 6, 1, 1)
    check(2, 4, 5, 4)
