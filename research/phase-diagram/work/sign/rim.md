# 全分量喷洒中实际已达集外邻形成的硬壁

**研究推导，待复核。** 取有限自由格图或偶周期图，任意固定有限 $N\ge2$，$\beta>0$，零场。边强只取普通最近邻 $\beta$。沿 $X$ 轴抽实际符号开边，再在每条边独立按速率 $r_i r_j$ 喷洒，$r_i=|X_i|$。从预选起点集 $B$ 出发，在时刻 $t$ 记可达集为 $A_t$。以 $A^+$ 表示 $A$ 和所有外邻的并。对于任意 $L$，令 $m_x[L]$ 为在**原整张图**将 $L$ 内点全钉为 $X+$ 时的 $X_x$ 均值，含 $m_x[L]=1$ 当 $x\in L$。

## 结论

对 $q_x(t)=\Pr(x\in A_t)$ 以及 $0\le t\le1$，
$$
         \boxed{\qquad
              q'_x(t)\ge c\,\mathbb E[
                    \mathbf1_{\{x\notin A_t\}} m_x[A_t^+]] .
                \qquad}                                            \tag{1}
$$
还允许先给定从同一组起点 $B$ 出发在若干早期时刻的可达集，再变动严格晚于这些时刻的 $t$。不需要平面长度表或补空间上的格条件。对 $N=2,3$ 可与[单次喷洒的磁窗比较](../resample/spray.md)对照。本页没有在一般 $N$ 将右边硬钉集合缩回到 $B$，也没有证明对任意非负同向场加新的硬钉点时根磁化单调。

## 固定已达集

给定 $A=A_t$，记 $S=A^c$，$Q=A^+\setminus A$，$U=(A^+)^c$。穿 $A,S$ 的割边都关至 $t$，$S$ 内仍保持给定半径的原自由 FK 和独立喷洒。在 $x\notin A$ 时，进入 $A$ 的当前时钟速率给出
$$
 q'_x(t)=\mathbb E\left[
          \mathbf1_{\{x\notin A\}}
             \sum_{ij:\ i\in Q, j\in A}r_i r_j\,
                \mathbf1_{\{x\leftrightarrow i\text{ 于 }S
                                               \text{，时刻 }t\}}
                    \right].
$$
和只取格边。在右边只留时刻零的连通。即使给定所需时刻的全部开闭，单点 $r_i\ge1/2$ 的条件概率仍有统一正下界。原开边给非降因子乘有界作用，时钟在给定时间段第一次开通也如此，见[开闭下的单点积分](distance.md#只在有限簇所占的中段改动)。因此
$$
        q'_x(t)\ge c\,\mathbb E\left[\mathbf1_{\{x\notin A\}}
                   \sum_{i\in Q}\mathbf1_{\{x\leftrightarrow i
                                  \text{ 于 }S\text{ 的原图}\}}\right]. \tag{2}
$$
$x\in Q$ 时和式至少为一。

## 保留一层辅助号

设 $x\in U$。按已达集及其外邻 $Q$ 的全部垂直投影给定，不给 $Q$ 的号。$S$ 一侧的作用及割边关闭要求在 $Q$ 上只多出垂直场和绝对值项，给定这些投影后均为常数。$Q$ 的内部号相互作用是铁磁 Ising，不带纵向场。因此可用[辅助号有理变换 (1)](terminal.md#结论)得到
$$
     m_x[A^+]\le 2\beta
                    \sum_{ui:\ u\in U,\ i\in Q,\ u\sim i}
                          \mathbb E[X_x X_u\mid A]
                    +\sum_{i\in Q}\mathbb E[X_x\sigma_i\mid A].
                                                                    \tag{3}
$$
这里已经把外邻投影再平均了。硬钉图在 $U$ 上的边界恰是 $Q$ 全长同向。

在 $S$ 中给定各处垂直投影，符号二点就是自由 FK 连通概率。第二和直接由 (2) 中的对应连通概率上估。对第一和，给定半径下的符号二点 $G^r$ 满足
$$
             G^r(x,i)\ge\tanh(\beta r_i r_u)G^r(x,u)
                           \ge c r_i r_u G^r(x,u).
$$
乘 $r_x$ 并求期望。给定 $A$ 及其余半径，$r_i$ 的条件均值有统一正下界；$G^r(x,u)$ 随 $r_i$ 不减。因此一维正关联给
$$
           \mathbb E[X_x X_u\mid A]\le C
                    \Pr(x\leftrightarrow i\text{ 于 }S
                                         \text{ 的原图}\mid A).
$$
这一步要在 (3) 撤掉紧邻一层的给定后才用。用度数界合并 (2)–(3) 得 (1)。早期同源可达集的要求只在 $A$ 内和现有割边上读，论证不变。

由[强场的相对比较](limit.md)，(1) 中的硬钉也可换为在同一集合 $A_t^+$ 上各施加至少一的有限正场，常数可以改变。仍须是同一批场点。

此外，[固定厚度的扩大](limit.md#固定厚度的扩大)允许将 (1) 换成
$$
                  q'_x(t)\ge c\,\mathbb E[
                   \mathbf1_{\{x\notin A_t\}}m_x[A_t]] .
$$
这里仍保留实际已达集，允许 $x\in A_t^+\setminus A_t$。
