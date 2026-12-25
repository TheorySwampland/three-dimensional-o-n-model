# 阶梯平移与全方向条带率

沿用[直角条件互信息](corner.md)的前提。$\mathscr S$ 表示同一微观平移下计算再平均的熵，$\sigma_v(w)$ 表示沿单位方向 $v$ 的宽 $w$ 无限长条的单位长度熵，$\sigma_v=\sup_w \sigma_v(w)$。$\bar\sigma(w)$ 和 $\bar\sigma$ 表示方向平均。定义及条带率极限见[剪切矩形](../../ising-ii/angle.md)。

## 结论

在[热迹条件](../../ising-ii/thermal.md)下，

$$
 \boxed{\quad
 \sum_{j=0}^{n-1}\ \,\sup_{|v|=1,\ 2^j\le w\le2^{j+1}}
             w[\sigma_v-\sigma_v(w)]\le C n .
 \quad} \tag{1}
$$

特别地，逐点上界可取 $C(1+\log w)/w$，方向上确界下的对数时间平均没有对数损失。由[圆周扫掠](../../ising-ii/sweep.md)可将直线接触的积分从 $O(1+\log^3 R)$ 降为

$$
 \boxed{\quad
 0\le \int_1^R \big[D'(r)/\pi-\bar\sigma(2r)\big]dr
     \le C(1+\log R),\qquad D(r)=\mathscr S(D_r).
 \quad} \tag{2}
$$

这给出 [Ising II 的直线信号累计界](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Loop/Time.lean) 的对应物。用到的条件在三维临界 XY 尚未证实。结论 (1) 允许个别尺度有峰值。

## 一段阶梯的精确抵消

先设 $m,k$ 为正整数。令

$$
 F(a,b;d,e)=S(X\cup Q\cup Y)
 =S(a+d,b)+S(a,b+e)-S(a,b)-J(a,b;d,e)
$$

表示[前页](corner.md)的 L 形熵。宽 $m$、高 $km$ 的直段左边欲再增宽 $m$，下方已有多伸出 $2m$ 的一块。取

$$
 U=[-m,0)\times[0,km),\qquad
 V=([0,m)\times[0,km))\cup([-2m,m)\times[-m,0)).
$$

取格点后，平移 $U\cup V$ 恰得另一个 L 形，

$$
 \begin{aligned}
 S(U\cup V)-S(V)
 &=F(2m,m;m,km)-F(m,m;2m,km)\\
 &=S(2m,(k+1)m)-S(m,(k+1)m)\\
 &\quad -S(2m,m)+S(m,m)\\
 &\quad +J(m,m;2m,km)-J(2m,m;m,km).
 \end{aligned} \tag{3}
$$

由前页 (4)，第一行矩形差至多 $m s_*+C(k+1)B_m$。被减去的矩形差至少为 $m s(m)\ge m s_*-C$。对 $J$ 的差，只用前页 (5) 中加宽一步，差值至多 $A_k(m)+C B_m$。于是用同一个满足前页 (8) 的 $D_m$ 有

$$
 S(U\cup V)-S(V)\le C k D_m. \tag{4}
$$

允许在已知的 $V$ 上再加任意与 $U$ 不交的点，只会降低左端。这一步用完整下方延长段吸收两个端点的代价。直接按整段熵上界估计，右端会多出线性项。

## 在斜边对面放阶梯

由镜像与坐标交换，只须考虑 $0<t\le1$。轴向直接用[条带率界](../../ising-ii/area.md)。记

$$
 P_t(a,b)=\{0\le y<b,\ \ ty\le x<ty+a\},\qquad
 s_t(a)=\lim_{b\to\infty}\mathscr S(P_t(a,b))/b .
$$

固定 $m$ 和整数 $N$。在 $0\le y<Nm$ 置

$$
 \ell(y)=m\lfloor t\lfloor y/m\rfloor\rfloor,\qquad
 P=\{0\le y<Nm,\ \ell(y)\le x<ty+2m\}.
$$

相邻非等值直段的左端横坐标相差恰好 $m$。每段高度是 $km$，$k$ 为正整数，且 $k\le\lceil1/t\rceil$。将 $P$ 的左边界整条向左移动 $m$ 得 $P_-$。从下到上依次添加各段。共同平移后各阶梯边界仍相差整数，半开区间使对应格点块尺寸不变。

设当前段左端为 $x_0$，底边为 $y_0$。除首段外，已填区域都含有平移到 $(x_0,y_0)$ 的 $V$。的确，前一段的左边已到 $x_0-2m$，且 $y_0-m\le y<y_0$ 时 $ty+2m\ge x_0+m$。当前段内右边更远。因此 (4) 适用。首段至多按单点熵付 $O_t(m^2)$，故

$$
 \mathscr S(P_-)-\mathscr S(P)\le C N D_m+O_t(m^2).
$$

将 $P_-$ 向右平移 $m$，所得恰为 $P$ 右侧添加斜带 $U'=\{0\le y<Nm,\ ty+2m\le x<ty+3m\}$。又因 $0\le ty-\ell(y)<2m$，$P$ 包含于 $P_t(4m,Nm)$ 左移 $2m$ 所得的区域。对这个更大的区域添加同一 $U'$，用次模性得

$$
 \mathscr S(P_t(5m,Nm))-\mathscr S(P_t(4m,Nm))
 \le C N D_m+O_t(m^2).
$$

这里用的是新增带的条件熵比较，未要求一般区域的熵随包含关系单调。除以 $Nm$，固定 $m,t$ 令 $N\to\infty$，得到

$$
 0\le s_t(5m)-s_t(4m)\le C D_m/m . \tag{5}
$$

首段代价已消失，剩下的常数与 $t$ 无关。

## 宽度求和与圆盘

由 $s_t$ 凹性，$s_t(8m)-s_t(4m)\le4[s_t(5m)-s_t(4m)]$。令 $m=2^j$，用 (5) 及[前页 (8)](corner.md)，有

$$
 \begin{aligned}
 m\sup_{0<t\le1}\big[s_t(\infty)-s_t(4m)\big]
 &\le C \sum_{l\ge0}2^{-l}D_{2^l m},\\
 \sum_{j=0}^{n-1}\sum_{l\ge0}2^{-l}D_{2^{l+j}}
 &\le C\sum_{l\ge0}2^{-l}(n+l)\le C'n.
 \end{aligned}
$$

对 $v=(t,1)/\lambda$，$\lambda=\sqrt{1+t^2}$，有 $\sigma_v(w)=s_t(\lambda w)/\lambda$。于是 $4m\le w\le8m$ 时可直接用 $s_t(4m)$ 作为下界再除以 $\lambda$，有限小宽度用条带率有界性补入，得 (1)。

令 $H(r)=D(r)-\pi\bar\sigma r$。由[圆周扫掠 (1)](../../ising-ii/sweep.md)，$H(R)\le C(1+\log R)$，同时被积的接触项非负。由 (1)

$$
 \begin{aligned}
 \pi\int_1^R[D'(r)/\pi-\bar\sigma(2r)]dr
 &= H(R)-H(1)+\pi\int_1^R[\bar\sigma-\bar\sigma(2r)]dr\\
 &\le C(1+\log R).
 \end{aligned}
$$

即得 (2)，也给出 $H(R)\ge-C(1+\log R)$。以 $u=\log r$ 表示对数时间，则 $u\mapsto H(e^u)$ 在 $[0,T]$ 上的总变差至多 $C(1+T)$。并且

$$
 \int_0^T\!\left|e^uD'(e^u)-D(e^u)+H(e^u)\right|du\le C(1+T).
$$

这是因为该绝对值正是 $H(e^u)$ 对 $u$ 的导数绝对值。这里未从总变差界推断逐点有界性。
