# 树上传递一条边的二次式

**研究推导，待复核。** 证明[多点势比较](tree.md#抽去方差以前的二次式)中的两项估计。所有边强都按 $a=J_e/2$ 计，取 $0<p=a^2/\alpha^2\le q=1/15$。

## 结论

沿用所引页 (5)–(6) 的变量和系数。对任意 $n\ge0$、任意实数 $\xi,x,z$ 有
$$
 \boxed{\qquad
 I_n\ge \left(\rho-\tfrac15\right)\frac{e^2}{\alpha+n}
                 +p w[\,Y_0Y^2-X_0 x^2-2 Z_0 (xY)_+\,] .
        \qquad}                                                     \tag{1}
$$
以下推导先用递推式和单球根，再在[文末](#有理数界)核算两份方差合计后所需的纯数不等式。

## 停留积分

用 $c=\alpha+n,\ \delta_j=b_j-b_{j+1}$。由[星形图的相邻比](star.md#计数留下的二次项)，
$$
 b_j\le\frac{a}{\alpha+j},\qquad
 \delta_j=b_j b_{j+1}(1/a-\delta_{j+1}),\qquad
 a\delta_j\le q,\qquad \delta_j/b_j\ \text{不增}.
$$
置
$$
      \Delta=h-r=D_0=b\delta_0/\alpha,\quad
      \gamma=\Delta/(r h),\quad \eta=1/g_n-1/h-n,\qquad
                          \vartheta_n=D_n/g_n .
$$
$D_0$ 表在 $n=0$ 的 $D_n$。由 $\alpha h=1-bb_1$ 和 $\alpha r=1-b^2$，
$$
 \rho\le\alpha r\le\alpha h\le1,\qquad
 \frac{\rho^3 p}{1+s}\le \gamma\alpha r=a\delta_0
           \le\frac p{1+s},\qquad \alpha^2\Delta\le\frac p{1+s}.
$$
确实 $s=1/\alpha$，且 $b_j\ge\rho a/(\alpha+j)$ 由
$1/b_j=(\alpha+j)/a+b_{j+1}$ 即得。

先证明 $0\le\eta\le p w L$，其中 $L=(1+\rho s)^{-1}$。将
$g_l=\mathbb E(\alpha+l+M)^{-1}$ 延至实数 $l\ge0$。$M$ 的概率母函数是 $F_\alpha(a^2 z)/F_\alpha(a^2)$，由[单球实根表示](ray.md#单边的负行列式)，$M$ 是独立 Bernoulli 数的和，其均值 $ab\le p\alpha$。令 $S_l=1/(\alpha+l+M)$。有
$$
     \operatorname{Var}S_l
                      \le \frac{ab}{(\alpha+l+1)^2}\mathbb E S_l^2.
$$
确实对每个 Bernoulli 数固定其余项。由零改成一时的差绝对值至多是该项为零时 $S_l$ 的值除以 $\alpha+l+1$。乘以此项成功率和失败率的积后平均平方，失败率已计入 $\mathbb E S_l^2$ 在该事件上的部分。按独立方差上界合计即可，无穷项按截断取限。

因此
$$
 0\le\frac d{dl}(1/g_l-l)
       =\frac{\operatorname{Var} S_l}{g_l^2}
       \le\frac{ab}{(\alpha+l+1)^2-ab}
       \le\frac{p\alpha}{(\alpha+l+\rho)^2}.
$$
从零到 $n$ 积分，用 $g_0=h$，得所需上界。

## 另减的二次项

下取 $n\ge1$，$u=\alpha/c,\ w=n/c,\ \kappa=\rho^2,\ d=\kappa+(1-\kappa)u,\ D=\min(1,2u)$。有
$$
       D_n/\Delta\le D (u/d)^2,\qquad
       0\le 1-\vartheta_n/\vartheta_0\le(2+3q) w .
$$
先用 $j\ge n$ 时
$$
 \frac{b_j\delta_j}{b\delta_0}
 \le \left(\frac{b_n}b\right)^2
               \min\left(1,\frac{b_{n+1}}{b_1(1-a\delta_1)}\right).
$$
一项由 $\delta_j/b_j$ 不增，另一项由 $\delta_j$ 的递推。因相邻倒数之差至少为 $\rho/a$，得 $b_n/b\le u/d$。又 $(1+s)/\rho^2<2$，故右边的最小值至多 $D$。再用 $\alpha+k\ge\alpha$ 得第一式。

第二式中 $\vartheta_n/\vartheta_0$ 是在 $p_{nk}$ 按 $b_{n+k}$ 再改权后，
$$
           \frac{\alpha}{\alpha+k}\frac{\delta_{n+k}}{\delta_0}
$$
的均值，因为 $\mathbb E_n b_{n+k}=a g_n$。该表达式至多一，且 $\delta_j/\delta_0\ge(\alpha/(\alpha+j))^2$，由 $\delta_j$ 不增和相邻倒数之差至多 $1/a$ 得到。故它与一的差至多 $2(n+k)/(\alpha+n+k)+k/\alpha\le2w+3k/\alpha$。改权后 $k$ 的均值不超过原来的 $\mathbb E_n k\le p\alpha w$，给第二式。

由 $g_n\le1/c$ 和 Jensen 的 $1/g_n\le c+ab$，还有
$$
   L_n c=(1-\vartheta_n)g_n c\ge
           \frac{1-q s/(1+s)}{1+q u}\ge\rho,\qquad
        n\vartheta_n\le p w\frac{D(1+q u)}{(1+s)d^2} .
$$
首式用 $\vartheta_0=\gamma r$ 及 $u\le1/(1+s)$，末式用 $D_n$ 的上界。

## 按读入测试分开

用 $y=x-b z=\alpha r Y$，$e=\xi-n x-\alpha Y$。由直接配方，
$$
     I_n=g_n(e+\gamma y-\eta x)^2-\eta x^2
                   +\gamma y^2-D_n(e+n x+y/r)^2 .
$$
事实上 $e+\gamma y-\eta x=\xi+a z-x/g_n$，代入[原式 (5)](tree.md#抽去方差以前的二次式)即可核对。若 $n=0$，化简为 $I_0=r e^2$，给 (1)。若 $n\ge1$，$e^2$ 的系数为 $L_n\ge\rho/c$。一次项为
$$
       2e g_n[(\gamma-\vartheta_n/r)y
                                       -(\eta+n\vartheta_n)x].
$$
按上两节，方括号内两项的系数取 $Y,x$ 为变量，绝对值分别至多 $p w S,\ p w R$，用所引页 (6) 下方的 $S,R$。以 $e^2/(5c)$ 配方，至多损失
$$
       10(pw)^2(S^2Y^2+R^2x^2)/c
                      \le p w E(S^2Y^2+R^2x^2),\qquad E=10q w u s .
$$

余下的 $x^2$ 系数至少为
$$
      -\eta-D_n n^2\ge -p w[L+D w/((1+s)d^2)] .
$$
$Y^2$ 系数为
$$
 \begin{aligned}
     (\alpha r)^2\,[\gamma+g_n\gamma^2-D_n/r^2]
       &\ge (\alpha r)^2\gamma(1-D_n/\Delta)\\
       &\ge p w\,\rho^4[1+(2\kappa-1)u]/(1+s).
 \end{aligned}
$$
第一行由 $1/r^2=\gamma/\Delta+\gamma^2 h/\Delta$ 以及
$\vartheta_n\le\vartheta_0$ 得出。第二行用
$$
   \frac{1-(u/d)^2}{1-u}
          = 1+u\frac{\kappa^2-(1-\kappa)^2 u}{d^2}
          \ge1+(2\kappa-1)u .
$$
最后，$2xY$ 的系数为
$$
         -g_n\gamma\eta\,\alpha r-D_n n\alpha,
$$
在 $[-p w Z_0,0]$ 内，因为 $1/c=u s$ 且 $D\le1$。各项合计就是 (1)。

## 有理数界

按[方差上界合计后的系数](tree.md#以输入方差支付误差)，有
$$
      \boxed{\quad
       Y_*>0,\qquad (P-q X_*)Y_*>q Z_0^2
                  \quad(0\le s\le2/3,\ 0\le u\le 1/(1+s)).
                 \quad}                                             \tag{2}
$$
实际检验还允许把 $X_*$ 增加 $1/100$ 且将 $Y_*$ 扣去 $1/100$，用于[严格余量](reserve.md)。以下为有限有理数检验。用边长 $1/72$ 的方格。对
$s\in[a,b],\ u\in[u_0,v]$ 先用 $1/(1+a)$ 截小 $v$。下面函数的 $u$ 表 $u_0$。所有因子非负，用各自的端点直接上控 $X_*,Z_0$，下控 $P,Y_*$。其中 $H_1$ 同时用 $u^3/[\rho(1-us)^2]$ 与 $1/[\rho(1+s)]$，故在程序中为两项的较小值。程序中的 $h,j$ 分别为 $H_1,H_2$ 的上界，$X,Y,Z$ 分别是 $X_*,Y_*,Z_0$ 的所述界。

```python
from fractions import Fraction as F
q=F(1,15)
m=1-q
k=m*m
r=F(5,12)
t=F(28,45)
l=F(5,4)*q
def certificate(a,b,u,v):
    v=min(v,1/(1+a))
    if v<u:
        return
    d=k+(1-k)*u
    H=1-u
    L=1/(1+m*a)
    D=min(1,2*v)
    h=min(1/(1+a),v**3/(1-b*v)**2)/m
    j=q*v**2
    P=t/((1+l)*(1+3*t+(1+l)*b))
    R=L+D*(1+q*v)/((1+a)*d**2)
    S=(2+3*q)/(1+a)
    e=10*q*H*v*b
    X=L+D*H/((1+a)*d**2)+e*R**2+r*(h*(1+q)**2+j*H)
    Y=m**4*(1+(2*k-1)*u)/(1+b)-e*S**2-r*(h+j*v)
    Z=v*(1/d**2+q*b*L)/(1+a)
    X+=F(1,100)
    Y-=F(1,100)
    assert Y>0 and (P-q*X)*Y>q*Z**2
n=72
for i in range(2*n//3):
    for j in range(n):
        certificate(F(i,n),F(i+1,n),F(j,n),F(j+1,n))
```
