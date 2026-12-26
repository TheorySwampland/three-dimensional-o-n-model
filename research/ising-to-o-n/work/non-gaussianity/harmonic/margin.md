# 单点停留支付逆磁余量的稀疏扰动

**研究推导，待复核。** 采用[热力学极限的交错频率](chord.md)的设定和记号。以下给出三维最近邻零场、偶周期磁化率端点、每个固定有限 $N\ge3$ 上的一个严格不等式。关键是把逆余量的对角改作以磁谱为权的积分。付出的两个矩正是单星的场强和场强平方。

## 目标

仍令 $B=2bv,\ R=P-B,\ q=1-d,\ Q=q+R$。$d,\lambda$ 为 $d_L,\lambda_L$ 的极限。记 $k_L(t)$ 为[不走边的一次停留](sparse.md#一颗星的严格余量)，
$$
    \Lambda_L=\alpha-1+\lambda_L,\qquad
    e_L=k_L(0)^{-1}-\Lambda_L.
$$
则
$$
         \boxed{\qquad
             (\limsup_L e_L)\int Q^{-1}<1 .
              \qquad}                                               \tag{1}
$$
于是有 $\delta>0$ 和充分大的 $d_0,L_0$，使每个边长 $L\ge L_0$ 的偶周期图及各异点的环面最大范数间距至少 $d_0$ 的点集 $D$ 都满足
$$
         \boxed{\qquad Q_L\succeq e_L I_D+\delta I .\qquad}           \tag{2}
$$
$I_D$ 为保留 $D$ 上坐标的对角投影。确实 $0<e_L\le1$，上界见下文，下界由 $k_L(0)<1/\Lambda_L$，因单点停留密度至多 $e^{-\Lambda_L x}$ 且只在 $[0,1]$ 内。用[稀疏压缩 (2)](chord.md#稀疏子阵只需单点)与 (1)，$e_L\|I_D Q_L^{-1} I_D\|\le1-\epsilon$，故 $Q_L-e_L I_D\succeq\epsilon Q_L$，而 $Q_L\succeq q I/2$。

## 单星与两个矩

设 $H=\beta\sum_{j\sim0}s_j$，以 $\theta_j$ 记删点图上一颗星的[单点场根参数](lattice.md#单点场的根)，$\sum_j\theta_j=\lambda_L$。记 $p_L=\sum_j\theta_j^2$。[星的回归式](sparse.md#一颗星的严格余量)给
$$
    \frac14\mathbb E_L |H|^2
           =\alpha\lambda_L+\lambda_L^2-p_L,\qquad
                         0\le p_L\le\lambda_L/2 .
$$
所以 $p=\lim p_L$ 存在，且 $\lambda>0$。取 $S$ 为极限态的点积磁谱密度，$\int S=1$。由 $B=b-\widehat J/2$ 和 $\alpha/S=B+R$，
$$
  \int S B=\alpha-d,\quad
  \int S B^2=(\alpha-d)^2+\alpha\lambda-p,\quad
  \int S R=d,\quad
  \int S R B=d(\alpha-d)+p .                                       \tag{3}
$$
第二式即用 $\int S\widehat J^2=\mathbb E|H|^2$，最后用 $\int B=b$。由[交错频率 (1)](chord.md#对角反射的插值)，$rv\le R\le r$，故 $0\le d\le r$。记
$$
        m=r-d,\quad u=1/\alpha,\quad c=b/\alpha,\quad
        z=\lambda/\alpha=c-1+ud,\quad h=m/z,\quad \xi=p/\lambda .
$$

对有限图取独立 Bernoulli 和 $Z$，各参数为 $\theta_j$，方差 $\sigma^2=\lambda_L-p_L$。则 $k_L(0)=\mathbb E[(\alpha+Z)^{-1}]$。写 $A=\alpha+\lambda_L$，有
$$
 k_L(0)-1/A
    =A^{-2}\mathbb E\frac{(Z-\lambda_L)^2}{\alpha+Z}
    \ge \frac{\sigma^2}{A^2(A+1)} .
$$
这里用 Cauchy 和 $\mathbb E(Z-\lambda_L)^3=\sum_j\theta_j(1-\theta_j)(1-2\theta_j)\le\sigma^2$。反解即 $e_L\le1-\sigma^2/(A+1+\sigma^2/A)$，从而
$$
    \limsup_L e_L\le1-z F,\qquad
           F=\frac{1-\xi}{1+z+u+uz(1-\xi)/(1+z)}.                    \tag{4}
$$

## 控制交错角点的上端

令 $g_1=g(e_1),\ t_1=\mathbb E(s_0\cdot s_{e_1})^2$。有
$$
                 m\le \frac{\lambda(1+g_1)}{N-1}.                   \tag{5}
$$
先在周期图上做。设 $\Pi_i=I-s_i s_i^{\mathsf T}$，$H_i$ 为平移后的 $H$，定义
$$
                      Y_i=s_i-\Pi_i H_i/(N-1).
$$
球面分部给 $\mathbb E_L[Y_i^a f]=\mathbb E_L[(\Pi_i\nabla_i f)^a]/(N-1)$。故 $\mathbb E_L Y_i\cdot s_j=\delta_{ij}$。将 $Y$ 投影到自旋线性空间，得点积核 $(\mathbb E_L Y_i\cdot Y_j)_{ij}\succeq g_L^{-1}$。非对角元再用分部，等于
$-J_{ij}(N-2+t_{1,L})/(N-1)^2$。对角元为 $1+2\lambda_L/(N-1)$，因为 $\mathbb E_L Y_i\cdot H_i=0$。取全交错角点并乘 $\alpha$，送 $L\to\infty$ 得
$$
         2b+r\le \alpha+\frac{2\alpha\lambda}{N-1}
                   +\frac{2\alpha b(N-2+t_1)}{(N-1)^2},
\qquad
   m\le \frac{\lambda}{N-1}+\frac{b(Nt_1-1)}{(N-1)^2}.
$$
给定原点为第一轴后，在近邻用[纵向协方差支配](../../ising-ii/lorentz.md)得
$t_1-g_1^2\le (1-t_1)/(N-1)$，即 (5)。

## 参数范围

有 $1\le c\le38/25$。下界是 $\beta_*\ge N/6$，上界用 $S\le N/(\beta\ell)$ 和 $\int S=1$，再用[格点 Green 迹](../../ising-ii/random.md#三维磁化起点在严格收缩区内)的 $6\int\ell^{-1}<1.517281$。另有
$$
          d\le\min\left\{\frac{4c^2}{1+4c^2},
                          \frac{c^2}{c^2+\sqrt{u+u^2}}\right\}.       \tag{6}
$$
为说明此式，记 $f(t)=\mathbb E\exp(\mathrm i t s^1)$ 为单个均匀球面自旋的特征函数。它在 $[0,\alpha]$ 上严格正。确实在首根前 $y=-f'/f$ 满足
$$
       y'=1-(2\alpha-1)y/t+y^2,\qquad y(t)\sim t/(2\alpha).
$$
若 $y=t/\alpha$ 且 $0<t<\alpha$，右端严格小于 $1/\alpha$，故在该区间 $y$ 一直低于此直线，不能有首根在 $[0,\alpha]$。另由[球面交错](../traceaxis/tilt.md#与普通源相同的交错)，$f(t)=\prod_j(1-\nu_j t^2)$，单自旋有界排除二次指数因子。用最初两个非平凡系数 $-1/(4\alpha)$、$1/(32\alpha(\alpha+1))$，得到 $\sum_j\nu_j^2=1/(16\alpha^2(\alpha+1))$。故首根平方也至少为 $4\alpha\sqrt{\alpha+1}$。

删点场的特征函数为 $\mathbb E_0 f(t|H|)$，且 $|H|\le2b$。所以删点根 $\theta_j$ 至多为 $(2b)^2/((2b)^2+\max\{\alpha^2,4\alpha\sqrt{\alpha+1}\})$。按[单点场根转到不可和二点](lattice.md#单点场的根)，任一统一的根上界 $\rho$ 都给 $d_L\le\rho+(\alpha-\rho)/\chi_L$，得 (6)。

由 (5)，$h\le(1+z/c)/(2-u)$。代入 (6) 和 $c\le38/25$，得到两个有理盒
$$
 \begin{array}{c|c|c}
      u & d & h\\ \hline
      [1/5,\,2/3] & [0,\,83/100] & [0,\,4/3]\\
      [0,\,1/5] & [0,\,113/125] & [0,\,5/6]
 \end{array} .                                                       \tag{7}
$$

## 有权的有理上界

将目标对角写成
$$
   \int Q^{-1}
       =\frac1{1+m}\left[1+\int S(r-R)
                             \frac{B+R}{\alpha(q+R)}\right].
$$
定义
$$
  a=\max\left\{\frac{(2c+ur)r}{(4q+r)^2},\frac{ur}{1+m}\right\},
     \qquad s=\frac{8q(2c+ur)}{c(4q+r)^2}.
$$
则逐点有
$$
                    \frac{B+R}{\alpha(q+R)}\le a+s B/\alpha .
$$
确实 $B\ge q$ 时可用 $R\ge rv$，得到凹函数 $(2c+ur)v/(q+rv)$，取 $v=1/4$ 处切线即可。$B\le q$ 时可用 $R\le r$，得到 $B$ 的仿射函数。右端在 $B=0$ 由 $a$ 的第二项给够，在 $B=q$ 又已成立。由于 $r-R\ge0$，从 (3) 得
$$
      \int Q^{-1}\le1+z T,\qquad
      T=\frac{h(a-1+s(1-ud))-s\xi}{1+m}.                             \tag{8}
$$
这里精确使用了 $\int S(r-R)B=m(\alpha-d)-p$，故 $\xi$ 出现在上界内，能支付 (4) 中方差变小的损失。

最后在 (7) 的两个盒及 $1\le c\le38/25,\ 0\le\xi\le1/2$ 上均有
$$
         T\left(1+\frac z2+u+\frac{uz}{2(1+z)}\right)<1-\xi .         \tag{9}
$$
由 (4) 知 $1-z F>0$。若 $T\le0$ 即有 $(1-zF)(1+zT)<1$。若 $T>0$，因
$$
       1+z\xi+u+\frac{uz(1-\xi)}{1+z}
                    \le 1+\frac z2+u+\frac{uz}{2(1+z)},
$$
(9) 亦给 $(1-zF)(1+zT)<1$。合用 (4)、(8) 即证 (1)。

## 式 (9) 的有理证书

分别代入 $a$ 的两项和 $\xi=0,1/2$，由仿射性就够。右边减左边，先乘 $2(1+z)(1+m)c(4q+r)^2$，用 $a$ 第二项时再乘 $1+m$，得到下面的两个多项式。对任一坐标的区间 $[A,B]$，令该坐标等于 $(A+B y)/(1+y)$，再乘 $(1+y)^n$，$n$ 是该坐标的次数。四个坐标都换完后所有系数严格正，包括所有端点所需的最高次和常数项。以下是完整有理运算。

```python
from sympy import ring, QQ
from math import comb
R,u,c,d,h=ring('u,c,d,h',QQ)
q=1-d
z=c-1+u*d
m=z*h
r=d+m
A=2*c+u*r
B=c*(4*q+r)**2
L=(1+z)*(2+z+2*u)+u*z
def polys(x):
 C=2*(1+z)*(1+m)*(1-x)
 T=B*(C+L*h)-8*L*q*A*(h*(1-u*d)-x)
 return (T-L*h*c*A*r, (1+m)*T-L*h*u*r*B)
def check(P,box):
 coeff=dict(P)
 size=1
 for i,(a,b) in enumerate(box):
  n=max(k[i] for k in coeff)
  size*=n+1
  tmp={}
  U=[[sum(comb(j,k)*a**(j-k)*b**k*comb(n-j,l-k)
          for k in range(max(0,l+j-n),min(j,l)+1)) for l in range(n+1)] for j in range(n+1)]
  for k,v in coeff.items():
   for l,w in enumerate(U[k[i]]):
    if w:
     index=k[:i]+(l,)+k[i+1:]
     tmp[index]=tmp.get(index,0)+v*w
  coeff=tmp
 assert len(coeff)==size and min(coeff.values())>0
F=QQ
for x in (F(0),F(1,2)):
 for P in polys(x):
  for a,b,D,H in [(F(1,5),F(2,3),F(83,100),F(4,3)),
                  (0,F(1,5),F(113,125),F(5,6))]:
   Bx=[(a,b),(1,F(38,25)),(0,D),(0,H)]
   check(P,Bx)
```
