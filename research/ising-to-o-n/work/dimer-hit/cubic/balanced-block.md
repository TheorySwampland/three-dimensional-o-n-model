# 等强连接的层次块与任意有符号测试

## 定理

取 $N=d+1\ge5$，固定两点 $p,q$。在两点间放任意零场有限铁磁网络，再放任意多个互不相交的[层次块](hierarchy.md#构造与结论)，各块带有各自指定的非负窗口 $U_i$。第 $i$ 块与其余部分的全部作用为
$$
                           (s_p+s_q)\cdot S_{U_i}.
$$
可将各块的强度分别吸收到 $U_i$ 内。块与初始两端网络仅共用两端。令
$$
       C=s_p\cdot s_q,\quad g=\mathbb E C,\qquad
                     V_\pm=(s_p\pm s_q)/\sqrt2 .
$$
对支撑在两端及所有层次块内部的任意实列 $v$，置 $S=\sum_i v_i s_i$，则
$$
  \boxed{\quad
     \operatorname{Cov}(C,|S|^2)
       \le\frac{1-g}{N+g}(\mathbb E S\cdot V_+)^2
              -\frac{1+g}{N-g}(\mathbb E S\cdot V_-)^2.
   \quad}                                                             \tag{1}
$$
此处对块内的测试列完全任意，不要求与 $U_i$ 成比例。式 (1) 对应[增广矩阵](cycle-matrix.md#端点修正)。普通 $2/N$ 上界在两端强度不同时也有[条件方差证明](../../infrared/sharpness/hierarchy-test.md)。

## 化为角度函数

被测试的全部层次块可先作独立直和，指定窗口合并为 $U$。先假定 $U$ 非零且各坐标正，极限情形由连续性处理。置
$$
   x=1+C,\quad m=1+g,\quad
    W_0(x)=x(2-x),\qquad d\nu(x)=\mathrm{const}\cdot
                W_0(x)^{d/2-1} K(x)\,dx .
$$
这里 $\nu$ 是实际角律，$K$ 是全部角权，记 $H=(\log K)'$。只看层次块的角权 $K_1$，记 $h=(\log K_1)'$。于是 $0<h\le H$，二者均为正单极和的极限。$h$ 具体有
$$
                   h(x)=\sum_j\frac1{x+r_j},\qquad
                 r_j\ge\epsilon>0,\quad \sum_j r_j^{-1}<\infty,
$$
见[层次块的单极展开](hierarchy.md#以整块为中间读数)。$H$ 也不增，见[两端角权](shift.md#外端角权)。

先取仅在块内的测试列。给定两端时写条件均值为 $f(x)(s_p+s_q)$，条件方差的迹为 $R(x)$。因场向量 $y=s_p+s_q$ 满足 $|y|^2/2=x$，故[迹方差比较](hierarchy.md#构造与结论)正好给出
$$
                         -R'(x)\ge d\, f'(x)^2/(-h'(x)).
$$
以 $W(x)=\int_{a<x<b}(b-a)\,d\nu(a)d\nu(b)$ 为协方差的积分权。使用[条件方差公式 (3)](balance.md#条件方差的一般准则)，已对原测试的两端系数取下确界，故只需证明
$$
           d\int_0^2 W(x)\frac{f'(x)^2}{-h'(x)}\,dx\ge 2m D(f,f).      \tag{2}
$$
其中按[和通道的定义](slope.md#积分不等式)，置
$$
  d\rho=x\,d\nu/m,\quad \mu=\mathbb E_\rho x,\quad
  L=\frac{m(d+2)}{d+m},\qquad
  D(f,f)=\mathbb E_\rho[(x-m) f^2]
                    +\frac{(\mathbb E_\rho x f)^2}{L-\mu}
$$
最后一式要求 $\mathbb E_\rho f=0$，可通过减常数实现，且 $L>\mu$。


## 差商比较

在 $L^2(\rho)$ 的常数正交补上，有
$$
   \int W f'^2/(-h')\ge\frac{m^2}{S_*}\mathbb E_\rho f^2,\qquad
   S_*=\sum_j\left(\mathbb E_\rho\frac{x}{x+r_j}\right)
                                                \frac2{2+r_j}.         \tag{3}
$$
这是[外积压缩](angular-matrix.md#一个外积压缩)换参考测度后仅用谱上端的版本。直接地，置
$M(a,b)=(h(a)-h(b))/(b-a)=\sum_j[(a+r_j)(b+r_j)]^{-1}$。
在 $a,b$ 之间对 $f'$ 用带权 Cauchy 不等式，得
$$
 \int W f'^2/(-h')\ge
       \frac{m^2}2\int\frac{(f(a)-f(b))^2}{ab M(a,b)}
                                           \,d\rho(a)d\rho(b).
$$
另一方面，置 $w_j(x)=x/(x+r_j)$，则
$$
 \frac12\int (f(a)-f(b))^2 ab M(a,b)\,d\rho(a)d\rho(b)
 =\sum_j\left[\mathbb E_\rho w_j\ \mathbb E_\rho(w_j f^2)
                              -(\mathbb E_\rho w_j f)^2\right]
 \le S_*\,\mathbb E_\rho f^2 .
$$
两式用 Cauchy 不等式合并得 (3)。

因此若找到 $Q>2$ 满足
$$
             Q\le m+\frac{dm}{2S_*},\qquad
                         \mathbb E_\nu\frac{x}{Q-x}\le\frac m{Q-L},   \tag{4}
$$
则 (2) 成立。因为在 $\rho$ 下 $f$ 均值为零，
$$
 \frac{(\mathbb E_\rho x f)^2}{\mathbb E_\rho[(Q-x)f^2]}
     \le\inf_b\mathbb E_\rho\frac{(x-b)^2}{Q-x}
     =Q-\mu-\frac1{\mathbb E_\rho[1/(Q-x)]}
     \le L-\mu .
$$
将 (2) 中的 $D$ 展开并用 (3) 即得。

## 角权斜率

下式对层次块成立，且此步实际只用 $S_U$ 的先验分布旋转不变、有界和 $h$ 的严格正性，
$$
             -h'(x)\le\frac{2 h(x)^2}{d+4xh(x)} .
                                                                         \tag{5}
$$
它等价于 $x h(x)^2+d h(x)/2$ 不减。另有 $\sqrt x\,h(x)$ 不减，因为它正比于沿场均值。

先固定 $S_U$ 的长度 $a>0$。置 $y=a\sqrt{2x}$，记球面单点在强度 $y$ 下的均值为 $M(y)$。此时 $h_a(x)=a^2 M(y)/y$。记 $u=y M'(y)/M(y)$，其值在 $(0,1)$ 内。由单点方程 $M'=1-M^2-dM/y$，
$$
         y u'=(1-u)(d+u)-2yM u .
$$
有 $u'<0$。零点右侧由单点级数成立，而在 $u'=0$ 处求导会得到
$y u''=-2(M+yM')u<0$，排除首次达到零。故
$2yM u\ge d(1-u)$。用 $-2x h_a'/h_a=1-u$ 代入即得 (5)。

长度随机时，按长度先验乘上相应单点配分并归一化取期望 $E$。则 $h=E h_a$，且
$$
       h'+h^2=E[h_a'+h_a^2]=\frac{E a^2-Nh}{2x}.
$$
固定 $x>0$，$a^2\mapsto h_a(x)$ 严格递增且凹，由[单点的极点展开](balance.md#单点的极点展开)可见。取 $a_*$ 使 $h_{a_*}(x)=h(x)$，由 Jensen 有 $a_*^2\le E a^2$，于是 $h'(x)\ge h_{a_*}'(x)$，这里右边求导时保持 $a_*$ 不变。这证明 (5)。


## 用实际角均值控制 $S_*$

置
$$
  v=\operatorname{Var}_\nu x,\qquad
      J=\frac{dg}{\mathbb E_\nu W_0}=\frac{dg}{m(2-m)-v}.
$$
本节 $J$ 为由矩确定的辅助数。分部积分给 $\mathbb E_\nu W_0 H=d g$。按 $W_0$ 重权使 $x$ 的均值不增，理由同[单点与角度](star-bundle.md#单点与角度)中 (5) 后的符号平均。由于 $h$ 凸、递减且不大于 $H$，有
$$
                              h(\mu)\le J .
$$
确实 $\mu\ge m$，而按 $W_0$ 重权后可对 $h$ 用 Jensen 不等式。再对 $x/(x+r_j)$ 的凹性使用 Jensen 得
$$
        S_*\le 2\mu\,\frac{h(\mu)-h(2)}{2-\mu}.
$$
由 (5) 和 $\sqrt{x}\,h(x)$ 不减，
$$
 \begin{aligned}
 (h(\mu)-h(2))\,\big[d/2+2(h(\mu)+h(2))\big]&\le(2-\mu)h(\mu)^2,\\
 S_* &\le \frac{4\mu J^2}{d+4(1+\sqrt{\mu/2})J}.
 \end{aligned}
$$
因 $1\le\mu\le2$，有 $\sqrt{\mu/2}\ge (3\mu+4)/10$。可取
$$
         Q=m+\frac{d m(14+3\mu)}{20\mu J}
                         +\frac{d^2m}{8\mu J^2}.                    \tag{6}
$$
它满足 (4) 的第一条。

## 第二条的标量条件

记 $Z=\mathbb E_\nu[x/(Q-x)]$。先假设 $Q>2$。对 $\phi(x)=1/(Q-x)$ 分部积分得
$$
 0=\mathbb E_\nu\big[W_0\phi'+d(1-x)\phi+W_0 H\phi\big].
$$
按 $W_0$ 重权后 $H,\phi$ 反向单调，故
$\mathbb E_\nu W_0 H\phi\le J\mathbb E_\nu W_0\phi$。又
$\mathbb E_\nu[x/(Q-x)^2]\ge Z^2/m$。代入得
$$
 0\le \frac{2-Q}{m} Z^2+
                [1-d+d/Q+J(2-Q)]Z+d/Q+Jm .
$$
右边的二次式只有一个正根。因此只要把 $Z=m/(Q-L)$ 代入后非正，就得到了 (4) 第二条。约去正因子，该条件为
$$
       \left(\frac{g(d+m)}{m(2-m)}-J\right)
                            \frac{Q(Q-L)}{L}\ge1 .                    \tag{7}
$$
由[同均值的方差上界 (2)](../../infrared/sharpness/stein-angle.md#同均值的方差上界)，
$$
     v\le v_*=\frac{(1-g^2)^2}
                 {(d+1)[1+(d-3)g^2/(d+3)]}.
$$
固定 $g,d$，将 $v$ 增加到 $v_*$ 时，$J,\mu=m+v/m$ 均增加，$Q$ 减小。故只需在 $v_*$ 处验证 $Q>2$ 及 (7)，该处 (7) 也保证括号严格正。


## 整数系数核验

在 $v=v_*$ 处，置
$$
 \begin{aligned}
   w&=1-g,\quad W=m w,\quad
   U=(d+1)(d+3+(d-3)g^2),\qquad b=d+3+(d-1)g^2,\\
   C&=U+w^2(d+3),\quad
   P=40 C g^2 U,\qquad
   T=2d(14U+3mC)b g+5d^2W b^2 .
 \end{aligned}
$$
于是 $J=gU/(W b),\ \mu=m C/U,\ Q=m(P+wT)/P$。$Q>2$ 和 (7) 分别等价于
$$
        m T-P>0,\qquad
        g^2[b+2(d+1)g](P+wT)((d+m)T-P)-b P^2(d+2)\ge0 .
$$
两个整系数多项式关于 $(g,d)$ 的次数分别为 $(7,4)$ 和 $(18,10)$。将 $d=4+z$，对 $i=0,1,2,3$ 代入
$g=(i+(i+1)t)/(4(1+t))$，并乘以 $(4(1+t))^{\deg_g}$ 后，每个系数都非负，第一个多项式的常数项在四个区间都严格正。以下代码用整数运算逐项得到该证书。

```python
import sympy as s
from sympy import Poly
g,d=s.symbols('g d')
G,D=(Poly(v,g,d)for v in (g,d))
N=D+1;m=1+G;w=1-G;W=w*m
U=N*(D+3+(D-3)*G**2);b=D+3+(D-1)*G**2
C=U+w*w*(D+3)
P=40*C*G**2*U
T=2*D*(14*U+3*m*C)*b*G+5*D**2*W*b**2
F=G**2*(b+2*N*G)*(P+w*T)*((D+m)*T-P)-b*P**2*(D+2)
from math import comb
def check(P,k,start=4):
 n=P.degree(g);q=P.degree(d)
 a=[[0]*(q+1) for _ in range(n+1)]
 for (h,i),c in P.terms():
  for j in range(i+1):a[h][j]+=int(c)*comb(i,j)*start**(i-j)

 for i in range(k):
  for u in range(n+1):
   B=[0]*(q+1)
   for h in range(n+1):
    v=k**(n-h)*sum(comb(h,l)*i**(h-l)*(i+1)**l*comb(n-h,u-l)
                   for l in range(max(u+h-n,0),min(h,u)+1))
    for j in range(q+1): B[j]+=v*a[h][j]
   assert min(B)>=0
   if u==0 and P.degree(g)==7: assert B[0]>0
check(m*T-P,4)
check(F,4)
print('ok')
```

这证明 (4) 两条，因而 (2) 及 (1) 均成立。此处的系数核验从 $d=4$ 开始。$N=3,4$ 时需要保留更多的角度信息。
