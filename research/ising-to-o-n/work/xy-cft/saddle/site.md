# 单点任意多出口与只取部分邻点

**有限图定理，研究推导待复核。** 使用[正源跨割](branch.md)中的有限零场自由铁磁 XY，$T_{ij}=J_{ij}/2$。固定一个点 $x$，令
$$
 B_x=\sum_j T_{xj}\delta_j,\qquad m=G(x,B_x),\qquad
 d(m)=\max\left\{m+\tfrac12,\ \frac m{1-e^{-m}}\right\}
$$
且 $d(0)=1$。对任意不含 $x$ 的非负表 $g$，
$$
 \boxed{\qquad
     G(x,g)\le G(B_x/d(m),g)\le
             \frac{1+m}{d(m)}G(x,g)\le\frac97 G(x,g).
       \qquad}                                                       \tag{1}
$$
这里用真实图中每条邻边的二点。单点的所有邻点可以任意接合。后面证明只在一部分邻点上放置补偿的版本，允许有源分量同时有内边和任意秩的出口。

## 两个局部比较

先取 $g$ 为点 $y\ne x$。对角 $\theta_x$ 分部积分，
$$
       G_{xy}=\sum_j T_{xj}(G_{jy}-H_{jy}),\qquad
       H_{jy}=\mathbb E[z_j z_y\bar z_x^2].
$$
由 Ginibre 及[同汇点次乘性](../../switch/visit/bridge.md#软二矩)，
$$
     2G_{xj}G_{xy}-G_{jy}\le H_{jy}\le G_{xj}G_{xy}.
$$
所以 $G_{jy}\ge G_{xj}G_{xy}$，并有
$$
         (m+\tfrac12)G(x,g)\le G(B_x,g)\le (m+1)G(x,g).             \tag{2}
$$
这也可与[单点场响应比](../../non-gaussianity/extension/ratio.md#全图的两个局部精度)的 Bethe 边系数比较。下面补上小 $m$ 时的精度。

去掉 $x$，用剩余自由图期望 $E$。令 $V=Z_{B_x}$，$m_n=E|V|^{2n}$。由单点 Haar 积分，恢复 $x$ 时配分函数乘以 $\sum_n m_n/(n!)^2$。用这些项归一化为 $N$ 的概率 $p_n$。将入射边一起乘 $\sqrt q$，配分函数之比即 $\mathbb E q^N$，在一处对 $q$ 求导得 $\mathbb E N=m$。

在[首达测度 (4)](../../large-charge/firstsurface.md#证明与精确余项)把保留集取为 $\{x\}$。唯一内段为零步，时间积分正是 $\int_0^1\mathbb E q^N\,dq$，故
$$
          G(x,g)\le\mathbb E[(N+1)^{-1}]\,G(B_x,g).                \tag{3}
$$
若 $B_x=0$ 则 (1) 平凡。否则 $p_n>0$，由[外侧矩比较](branch.md#去掉一枚径向因子)，
$$
        (n+1)p_{n+1}/p_n=\frac{m_{n+1}}{(n+1)m_n}
$$
随 $n$ 不增。因此在 $0<q<1$ 用 $q^N$ 重称时，该比值的均值至少为 $m$。即 $\partial_q\log\mathbb E q^N\ge m$，从 $q$ 积至一给
$$
 \mathbb E q^N\le e^{-m(1-q)},\qquad
           \mathbb E[(N+1)^{-1}]\le(1-e^{-m})/m.
$$
这与 (2) 给出 (1) 前两式。

当 $m\ge5/4$ 用 $d(m)\ge m+1/2$ 即得末式。当 $0\le m\le5/4$ 用
$$
                 e^m\le\frac{7(1+m)}{7-2m}.
$$
事实上右侧对数减 $m$ 的导数与 $(2m-1)(m-2)$ 同号，最小值在区间端点。右端只需 $e^{5/4}<7/2$，指数级数取至五次，余下由六次项除以 $1-5/28$ 上控即可。

## 把补偿限于指定面

仍固定 $x$，指定 $F$ 不包含 $x$。令 $b_x=B_x|_F$，并写
$$
     n=G(x,b_x),\quad \delta=d(m)-m,\qquad
     \eta=\sum_{j\notin F,\ T_{xj}>0}T_{xj}(1/G_{xj}-G_{xj}).
$$
不含 $x$ 的任意 $g\ge0$ 都满足
$$
      \boxed{\quad
      (n+\delta-\eta)\,G(x,g)\le G(b_x,g)\le(1+n)\,G(x,g).
        \quad}                                                       \tag{4}
$$
由 (2) 前的三点界及其交换 $x,j$ 的版本，
$$
        G_{xj}G(x,g)\le G(j,g)\le G(x,g)/G_{xj}.
$$
在 (1) 的两侧去掉不在 $F$ 的邻点即得 (4)。此外 $\eta$ 至多为 $x$ 在 $F$ 外的正边度数。确实 Ginibre 给 $G_{xj}\ge I_1(J_{xj})/I_0(J_{xj})=:r$，而 $T_{xj}(1/r-r)=(1+Q(J_{xj}))/2\le1$，见[单点纵横比](../../non-gaussianity/extension/ratio.md#一维方差)。

取 $L,F,R$ 如[正源跨割](branch.md)。如果 $u$ 支撑上逐点 $n\ge2\eta$，则 $\delta\ge1/2$ 给出
$$
     G(u,g)\le G(w,g)\le2G(u,g),\qquad
     w=\sum_{x\in\operatorname{supp}u}\frac{u_x b_x}{n_x+\delta_x-\eta_x}
$$
对 $F\cup R$ 上所有非负 $g$ 成立，下标表示在该点读取 (4) 的量。因此得到正二次响应。比如每个源点在 $F$ 外至多有 $k$ 条边，再各自用一条足够强的边连接 $F$ 上不同的点即可，允许 $L$ 本身为大连通图，内部边强任意。

若逐点 $n\ge3\eta+1/2$，同一比较的常数至多 $3/2$。此时可先把源从更深的分量[经两出口](acute.md)送至这些点，再用 (4) 送至 $F$。具体地，允许每个原有源分量只在一对这样的中间点处接入余图，两点可随分量变化。计算 $\eta$ 时要包含这些分量接到中间点的边。先后两次都只须检验 $F\cup R$ 上的 $g$，总常数仍至多为二。所用均为全图的真实二点，无须把第一批分量积分后得到的作用当作普通铁磁边。
