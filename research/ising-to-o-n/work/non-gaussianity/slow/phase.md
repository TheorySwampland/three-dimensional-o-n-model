# 小一访时的两个角谐波与下一枚端窗

**研究推导，待复核。** 沿用[小一访下的独立性](../replica/orthogonal.md)及[非线性映射](circuit.md#非线性映射)。考虑任意有限零场铁磁 XY 图的序列，实际平方振幅可不等。$z_i=\sqrt{a_i}\,e^{\mathrm i\theta_i}$，$X_i=\sqrt2\Re z_i$，$Y_i=\sqrt2\Im z_i$。给定非负的速率表 $v$，记
$$
    Q=\sum_i v_i z_i^2,\qquad C=\Re Q,\qquad
    B_v(f,h)=\tfrac12\langle Q\bar z_f\bar z_h\rangle,\qquad
    V(f,h)=\langle z_f\bar z_h\rangle .
$$
$B_v(f,h)$ 就是普通桥的实际时间 $w=vT^\gamma$ 的积分。对非负窗 $F$，置
$$
      g_i=(T_v F)_i=
         \frac{v_i\langle z_i^2\bar z_F^2\rangle}{2 V(i,F)} .
$$
零分母处置零。点态核上符号给
$$
             B_v(F,F)=V(g,F),\qquad
                       2 B_v(g,F)\ge V(g,g).                       \tag{1}
$$

## 结论

假设 $V(F,F)=\langle |Q|^2\rangle=1$。则
$$
    \boxed{\qquad
        B_v(g,g)\to0
        \quad\Longrightarrow\quad
        \limsup \frac{|\langle Q\bar z_F^2\rangle|^2}
                            {\langle |z_F|^4\rangle}
                                 \le\frac{343}{500}.
         \qquad}                                                   \tag{2}
$$
不要求 $F$ 或 $g$ 的四阶亏损小。换言之，只要 $Q$ 在 $z_F^2$ 上的平方投影比例超过此门槛一个固定正数，下一枚端窗 $T_v F$ 的一访也有固定正下界。这还没有给任意次迭代的统一下界。

若 (2) 失败，取子列使 $B_v(F,F)$ 有固定正下界。由 (1) 及[磁范数界 (3)](circuit.md#非线性映射)，$l=\sqrt{V(g,g)}$ 有固定正下界和上界。记
$$
            h=g/l,\qquad U=z_h,\qquad W=z_F .
$$
取 $(Q,U,W)$ 的联合弱极限，以下同名。由磁窗高斯矩上界，$U,W$ 的全部固定磁矩均收敛，与一枚 $Q$ 混合时也收敛，用 Cauchy 及磁窗更高矩即可。故在极限中
$$
        \mathbb E|Q|^2\le1,\quad \mathbb E|U|^2=\mathbb E|W|^2=1.
$$
记 $\rho=\mathbb E W\bar U,\ t=\mathbb E\bar Q W U$。两者均实且非负，由 (1)，
$$
       0\le \mathbb E Q\bar W^2\le 2\rho t .                       \tag{3}
$$

## 两个角谐波

本节只用 $B_v(h,h)\to0$、各二阶上界和两磁窗非负。极限中的 $Q,U$ 是**独立**的旋转不变复随机变量。写
$$
                 U=s e^{\mathrm i\alpha},\qquad
                 Q=r e^{\mathrm i\theta}.
$$
在幅值为零时用额外独立的均匀方向。则有实函数 $a(s,r),b(s,r)$ 使
$$
       \boxed{\qquad \mathbb E[W\mid U,Q]
               =a(s,r)e^{\mathrm i\alpha}
                           +b(s,r)e^{\mathrm i(\theta-\alpha)} .
          \qquad}                                                  \tag{4}
$$
幅值 $s=0$ 时两系数可取零，$r=0$ 时第二个系数可取零。

取任意有界 Lipschitz 函数 $\phi(C)$ 和实数 $p,q$。在格点上给 $2k$ 枚 $pX_h+qY_h$ 作配对，每一对在两实轴中选一个颜色。由[共同染色 (2)](../traceaxis/color.md#一份公共的底层测度)，该项中 $C$ 的值是余图读数加上 $\sum_{j=1}^k\sigma_j w_j$，其中各指定桥的 $\sigma_j$ 在第一轴为正一，第二轴为负一。其余配分按同图的指定配对真实时间积分，轴权分别为 $p^2,q^2$。在 $\phi$ 中去掉全部 $w_j$ 的误差趋零，因每条可先读，积分费用至多 $B_v(h,h)$，其余桥的质量均由原图二点上控。这一步用 XY 降低半径时真实两点不增。因而
$$
     \mathbb E\big[\phi(C)(p X_h+q Y_h)^{2k}\big]
        =(p^2+q^2)^k\,\mathbb E[\phi(C) X_h^{2k}]
$$
在联合极限中成立。奇阶恒为零。[单轴的独立性](../replica/orthogonal.md#振幅和任意斜率有界的测试)使右端分开。磁窗有全部实指数矩，故 $C$ 和 $U$ 独立。转动两轴，$Q$ 的任一实投影也和 $U$ 独立，特征函数给出二者的独立性。

在上面的配对中改用一枚 $X_F$ 和 $2k+1$ 枚 $pX_h+qY_h$。仍可去掉所有 $h,h$ 桥的时间，只保留 $F,h$ 桥的那次位移，因为该桥在任何余图上总质量至多一。它的颜色必须是第一轴，故
$$
 \begin{aligned}
      \mathbb E[\phi(C) X_F(pX_h+qY_h)^{2k+1}]
                         &=p(p^2+q^2)^k c_k^+(\phi),\\
      \mathbb E[\phi(C) Y_F(pX_h+qY_h)^{2k+1}]
                         &=q(p^2+q^2)^k c_k^-(\phi).
 \end{aligned}                                                       \tag{5}
$$
第二行用相反颜色。偶次数时两式左边均为零。在右边的系数只需分别读 $(1,0),(0,1)$ 即可。这里的 $X_F,Y_F,X_h,Y_h$ 在极限中照常表示相应复变量的实部、虚部乘 $\sqrt2$。

对任一奇数 $d=2k+1$，左边令 $p=\cos\psi,q=\sin\psi$，取 $\psi$ 的 Fourier 系数。因 $\cos^d(\psi-\alpha)$ 中 $|j|\le d$ 且与 $d$ 同奇偶的谐波均有非零系数，(5) 排除 $\mathbb E[\phi(C) W s^d e^{\mathrm i j\alpha}]$ 中 $j\ne\pm1$ 的项。对偶数 $d$ 同理。将两轴共同转动，$\phi(C)$ 可换为 $Q$ 的任一实投影的有界 Lipschitz 函数。对 $Q$ 用特征函数，对 $s$ 用带 $s^{|j|}$ 权的偶矩及磁窗实指数矩，即得在给定 $s,Q$ 后，关于 $\alpha$ 的条件均值只剩两个谐波。在 $s=0$ 处用旋转 $\pi$，$W$ 变号而 $Q$ 不动。最后由 $(W,U,Q)$ 同时乘 $(e^{\mathrm i u},e^{\mathrm i u},e^{2\mathrm i u})$ 的不变性及复共轭不变性，得到 (4)。

## 负投影上一项非负的读数

由 (4) 及两角独立均匀，
$$
       \rho=\mathbb E s a,\qquad t=\mathbb E s r b,\qquad
       \mathbb E|W|^4\ge\mathbb E(a^4+4a^2 b^2+b^4).              \tag{6}
$$
最后一式先用条件 Jensen，再作角平均。另有
$$
             \mathbb E[X_F X_h\,\mathbf1_{\{C<-1\}}]\ge0 .
$$
在有限图先给定各点两实分量的绝对值。$C$ 已知，第一轴的符号是铁磁 Ising，非负窗下两点非负。极限可用有界 Lipschitz 非负权先取极限，再单调逼近指示。给定 $s,r,\theta$，$X_F X_h$ 的条件均值为 $s(a+b\cos\theta)$。置
$$
       u(r)=
       \begin{cases}
            0& 0\le r\le1,\\
            \arccos(1/r)&r>1.
       \end{cases}
$$
只对 $\cos\theta<-1/r$ 积分，得到
$$
                 \mathbb E\big[s(a\,u(r)-b\sin u(r))\big]\ge0 .
$$
于是用算术几何平均及此项的四分之一，有
$$
 \begin{aligned}
         2\sqrt{\rho t}
           &\le \tfrac{19}{20}\rho+\tfrac{20}{19}t
                \le \mathbb E[s(Aa+Bb)],\\
         A&=\tfrac{19}{20}+\tfrac14 u(r),\qquad
         B=\tfrac{20}{19}r-\tfrac14\sin u(r).
 \end{aligned}                                                       \tag{7}
$$
两系数均非负。下面的数值引理对任意实 $a,b$ 及 $r\ge0$ 成立，
$$
          |Aa+Bb|^4\le
            \left(\tfrac{47}{50}+\tfrac{23}{50}r^2\right)^3
                                   (a^4+4a^2 b^2+b^4).             \tag{8}
$$
由 $s,r$ 独立及两者二阶矩均至多一，Hölder 给
$$
       4\rho^2 t^2
             \le\frac14\left[\mathbb E\,s^{4/3}
                    \left(\tfrac{47}{50}+\tfrac{23}{50}r^2\right)\right]^3
                                          \mathbb E |W|^4
             \le\frac{343}{500}\,\mathbb E |W|^4 .
$$
代回 (3) 得到 (2)。

## 数值引理的有理数验证

将 $a,b$ 换成绝对值，按齐次性取 $a=1$，$b=y\ge0$，零点由连续性补齐。$r\le1$ 时令 $x=r$。$r\ge1$ 时令 $x=\tan(u(r)/2)$，则
$$
       r=\frac{1+x^2}{1-x^2},\qquad
       A\le\tfrac{19}{20}+\frac{x}{2},\qquad
       B=\tfrac{20}{19}r-\frac{x}{2(1+x^2)} .
$$
两种情形把 (8) 右边减左边，第二种先放大 $A$，再清去正分母。所得多项式的 $x$ 次数分别为 $6,24$，$y$ 次数为四。对 $y>1$，将关于 $y$ 的系数倒序，等价于改用 $1/y$ 并乘相应四次幂。只需验证两个变量均在 $[0,1]$ 的情形。

第一种情形取 $L=4$，第二种取 $L=3$。各自对 $x,y$ 代入下式，独立遍历 $0\le j<L$，
$$
             x=\frac{j+(j+1)u}{L(1+u)}\qquad(0\le u<\infty).
$$
乘回分母的相应次幂后，每个所得多项式的全部系数均非负，说明各闭小区间上满足 (8)。以下给出用整数与有理数直接复现的程序。矩阵行号为输出幂次，列号为输入幂次。

```python
from sympy import Poly, Rational as Q, cancel, fraction, symbols
from math import comb

x, y = symbols("x y")
def matrix(j, n, L):
    return [[sum(comb(a,k)*comb(n-a,b-k)*j**(a-k)*(j+1)**k*L**(n-a)
                 for k in range(a+1) if 0 <= b-k <= n-a)
             for a in range(n+1)] for b in range(n+1)]

for r, A, B, L in [
    (x, Q(19,20), 20*x/19, 4),
    ((1+x**2)/(1-x**2), Q(19,20)+x/2,
     20*(1+x**2)/(19*(1-x**2))-x/(2*(1+x**2)), 3)
]:
    P = (Q(47,50)+Q(23,50)*r**2)**3*(1+4*y**2+y**4)-(A+B*y)**4
    p = Poly(fraction(cancel(P))[0],x,y).clear_denoms()[1]
    d = p.degree(x)
    for i in range(L):
        for u in matrix(i,d,L):
            c = [sum(u[a]*p.nth(a,b) for a in range(d+1)) for b in range(5)]
            for j in range(L):
                for v in matrix(j,4,L):
                    for z in (c, c[::-1]):
                        assert sum(a*b for a,b in zip(v,z)) >= 0
```
