"""半圆转移链上同色条件负关联的区间计算。"""
from math import comb, factorial
from flint import arb, arb_mat, ctx, fmpz_poly

ctx.prec = 512
M, N, m = 72, 128, 15
n = 2 * m + 2
a, b = arb(1) / 3, arb(13) / 25
delta = 4 * (b / 2)**(M + 1) / factorial(M + 1)
err = 4 * n * 2**(2 * n - 1) * delta
assert b.exp() + delta < 2
assert err < arb("1e-115")

def sinc(k):
    if k == 0:
        return arb(1)
    return (0, 2, 0, -2)[k % 4] / (k * arb.pi())

A = arb_mat([[((sinc(i-j)+sinc(i+j))/2 if i <= M and j <= M else
              (sinc(i-j)-sinc(i+j-2*M))/2 if i > M and j > M else
              arb(0)) for j in range(2*M+1)] for i in range(2*M+1)])
J = [1]*(M+1) + [-1]*M

def determinant(beta):
    H = arb_mat(2*M+1, 2*M+1)
    H[0,0] = beta.bessel_i(0)
    for k in range(1,M+1):
        t = 2 * (-1)**(k//2) * beta.bessel_i(k)
        if k % 2:
            H[k,M+k] = H[M+k,k] = t
        else:
            H[k,k] = t
            H[M+k,M+k] = -t
    D = H*A
    X = arb_mat([[D[i,0],J[i]*D[i,0]] for i in range(2*M+1)])
    for _ in range(m):
        X = D*X
    Y = arb_mat([[J[i]*X[i,j] for j in range(2)] for i in range(2*M+1)])
    return (X.transpose()*A*Y).det() + arb(0,"1e-115")

values = [determinant(a+(b-a)*j/N) for j in range(N+1)]
P = fmpz_poly([1])
for j in range(N+1):
    P *= fmpz_poly([-j,N-j])
B = [arb(0) for _ in range(N+1)]
for j,t in enumerate(values):
    Q = P // fmpz_poly([-j,N-j])
    weight = t * (-1)**(N-j) / (factorial(j)*factorial(N-j))
    for i in range(N+1):
        B[i] += weight * Q[i]
B = [x/comb(N,i) for i,x in enumerate(B)]
R = 2 * (2*n*b).exp() * (2*n*(b-a))**(N+1) / factorial(N+1)
assert R < arb("2e-64")
assert all(x < -arb("2e-35") for x in B)
print('R', R.str(7))
print('max', max(B).str(9))
print('min', min(B).str(9))
print('left', values[0].str(9))
print('right', values[-1].str(9))
