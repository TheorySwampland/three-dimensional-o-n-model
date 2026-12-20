# 四点圆自旋环的整数反例

[球面梯度的强短边极限](angular-laplacian.md#球面微分)在 $N=2$ 给出四点环的有符号四阶矩阵反例。这里给出一个具体的有限参数证书，计算采用[十二点环的 Fourier 系数法](../../dimer-hit/cubic/xy-cycle.md#fourier-展开)。

顶点依次为 $0,1,2,3$，按此顺序包括回到零的边，强度和测试列取为
$$
                       J=(9,1,9,9),\qquad
                       w=(-20,21,21,-20).
$$
记 $S_w=\sum w_i\sigma_i$，$C_{ij}=\sigma_i\cdot\sigma_j$，$g_{iw}=\mathbb E[\sigma_i\cdot S_w]$。零场单位圆模型上
$$
   \boxed{\quad -0.00376<
        g_{0w}g_{3w}-\operatorname{Cov}(|S_w|^2,C_{03})<-0.00375 .
                  \quad}
$$
测键 $03$ 的强度为九。该结论只否定[允许变号的矩阵比较](variance-turn.md)，没有否定两键正关联。

## 误差界

将每条边的指数截断至 $M=96$ 次。截断的各 Fourier 系数非负，零频至少一，因而截断与精确配分都至少一。按四条边逐一替换，联合权重的一致绝对误差至多
$$
                  \delta=4\cdot 3^{27}\frac{2\cdot 9^{97}}{97!}
                         <10^{-40}.
$$
这是因为一条边的余项从 $9^{97}/97!$ 开始，逐项比小于一半，另三条边无论截断与否，乘积的绝对值至多 $e^{27}$。故任一有界读数 $f$ 的截断归一化期望与原值之差至多 $2\|f\|_\infty\delta$。截断权逐点非负，因为对实指数取偶数阶截断，负半轴上余项非正。用 $|S_w|\le82$，待测表达式的误差至多 $10\cdot82^2\delta$。

## 有限整数计算

取 $z_k=\exp(\mathrm i(\theta_k-\theta_{k+1}))$，$k+1$ 按模四。把截断的 $\exp(J_k(z_k+z_k^{-1})/2)$ 乘以 $2^M M!$，则整数表的第 $l$ 项是正负 $l$ 次共同的系数。对 $i\le j$，函数 $p(i,j,d)$ 求在乘积中插入 $\prod_{i\le k<j}z_k$ 与 $z_3^d$ 的未归一化积分，保留上述每边整数倍。确实，角积分要求每条边的总频率相等，利用系数的偶性即可用公共参数 $n$ 加上插入频率。$d=0$ 等价于插入 $C_{ij}$，$d=\pm1$ 两项相加等价于插入 $2C_{ij}C_{03}$。

以下计算可用 Python 标准库执行。最后两行只比较整数。

```python
from math import comb, factorial

M = 96
scale = 2**M * factorial(M)

def fourier(J):
    a = [0]*(M+1)
    for m in range(M+1):
        q = (scale // (2**m * factorial(m))) * J**m
        for r in range(m//2+1):
            a[m-2*r] += q * comb(m,r)
    return a + [0]*6

A = [fourier(J) for J in (9,1,9,9)]
def p(i,j,d=0):
    total = 0
    for n in range(-M-2,M+3):
        term = 1
        for k in range(4):
            term *= A[k][abs(n+(i<=k<j)+d*(k==3))]
        total += term
    return total

w = [-20,21,21,-20]
Z = p(0,0)
a = sum(w[i]*p(0,i) for i in range(4))
b = sum(w[i]*p(i,3) for i in range(4))
c = p(0,3)
L = [(i,j,w[i]*w[j]*(1+(i<j))) for i in range(4) for j in range(i,4)]
d = sum(t*p(i,j) for i,j,t in L)
e = sum(t*(p(i,j,1)+p(i,j,-1)) for i,j,t in L)
Q = 2*a*b+2*c*d-Z*e
assert -3759*2*Z**2 < 10**6 * Q < -3758*2*Z**2
assert 4 * 3**27 * 2 * 9**(M+1) * 10**40 < factorial(M+1)
```
