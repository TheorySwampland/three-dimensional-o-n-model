# 三条腿第一次触及同一镜面

**研究推导，待复核。** 取有限零场铁磁 XY 图，单位圆独立 Haar 先验，边作用 $2T_{ij}\operatorname{Re}(z_i\bar z_j)$。$S$ 是经过顶点的镜面，两侧 $L,R$ 条件于 $S$ 独立且互为镜像，没有 $L,R$ 之间的直边。记反射为 $\theta$，$x,a\in L$，$b\in R$。所有字期望取全图，除非另有说明。

在单份普通有向流中给两枚正腿 $x,x$ 和两枚负腿 $a,b$，逐点均匀配对。取通往 $a$ 的开迹必触及 $S$ 的质量，除以真空配分，记为 $F$。因另一条开迹必触面，该筛选等价于三枚左腿都走到镜面，未在左半内部互配。由[实际时间的单次标记](../speed/residence.md#确定半径的比较)，它的一半是普通 $a\to b$ 桥在首次触面后的 $x$ 处实际时间积分。两根 $x$ 腿须分别编号。

## 两侧自由读数的条件

写
$$
   H=G_{SS},\quad H_0=G^S,\quad B=G^L,\quad
   T=(T_{is}:i\in L,s\in S),\qquad
   \mathfrak m=\operatorname{tr}(H_0 T^{\mathsf T} B T).
$$
$G$ 为全图点积，两个上标核为自由诱导子图点积。特别 $\mathfrak m$ 只计左边界一次。令
$$
        M_3=\mathbb E[z_x^2 z_a\bar z_{\theta x}^2\bar z_{\theta a}].
$$
则
$$
  \boxed{\qquad
  2\mathfrak m<1\quad\Longrightarrow\quad
  F\le\frac{3\sqrt6\,e^3}{(1-2\mathfrak m)^2}
                        \sqrt{G_{b,\theta b}\,M_3}.
  \qquad}                                                        \tag{1}
$$
这允许任意多的出口和任意两侧内部图。下文另给对所有强度都成立的 (5)，其代价是同号三腿在**自由左半**的读数。没有把 (1) 推广到三维临界实心盒的一般割。

## 首达展开

对三枚同号左腿 $x,x,a$，从每个端头起沿普通配对前进，第一次到达 $S$ 时停止，不在该点配对。用
$$
   Q_i(y)=\sum_{s\in S}T_{is} y_s,\qquad
   P(y)=\frac1{3!}\mathbb E_L\left[z_x^2 z_a
                     \left(\sum_{i\in L}\bar z_i Q_i(y)\right)^3\right].
                                                                    \tag{2}
$$
$P$ 是非负系数实稳定齐次三次式或零。确实，用指数代替立方除以 $3!$ 不改结果，继而与[圆周极化](cubic.md#两次配对)同样清分母、抽系数。此处把 $z_i$ 取在开上半平面，$Q_i(y)/z_i$ 不能为负实数。系数非负来自有向流。

记一组三条首段为 $\gamma$，末点依次为 $i,j,k\in S$，最后一条从 $a$ 出发。$p_v\in[0,1]$ 为首段后左侧的剩余半径，另一侧和 $S$ 的半径均为一。存在非负测度 $d\omega(\gamma)$ 使
$$
     P(y)=\int y_i y_j y_k\,d\omega(\gamma).
$$
具体在自由左半中将每根首段最后一条割边改成在其出发点的额外负标签，取三根自由路径的配对权，乘三条割边的 $T$。在 (2) 中遍历有编号终点，再按起点匹配重新排序，$3!$ 恰消去。每点披露 $l$ 个接合、余下 $n$ 个时使用
$$
     \frac1{(n+l)!}=\frac1{n!}
          \int_0^1 t^n\frac{(1-t)^{l-1}}{(l-1)!}\,dt
          \quad(l>0),
$$
$l=0$ 时取 $t=1$，$p_v=\sqrt t$。在 (2) 的自由配对中余下的是削弱左半的真空配分；最后一步的割边因子可按[首达测度](../../large-charge/firstsurface.md#证明与精确余项)核对。将 $a$ 所在首段反向时，同时改变其外腿符号和它在 $S$ 留下的符号。接合数、边权及余真空都不变。因而
$$
       Q(y):=\int y_i y_j\bar y_k\,d\omega(\gamma)
          =\sum_{ijk}q_{ijk}y_i y_j\bar y_k,\qquad
             0\le q_{ijk}\le3 p_{ijk},                             \tag{3}
$$
其中 $p_{ijk}$ 是 $P$ 的对称系数表。$q$ 已对前两个指标对称化，完全对称化后恰是 $p$，故常数为三。这一步保留了 $x$ 的两个同号标签。

## 两种镜面向量

给定 $Y=z_S$，记左侧配分为 $Z_L(Y)$，包括割边，$Z_L(Y)$ 不包括镜面内边。记自由左半配分为 $Z_L^0$，对削弱版本加上标 $\gamma$。定义
$$
   r_\gamma(Y)=\frac{Z_L^\gamma(Y)/Z_L^{0,\gamma}}{Z_L(Y)/Z_L^0},
   \qquad
   A_\pm(Y)=\int y_i y_j\, y_k^{\pm1} r_\gamma(Y)\,d\omega(\gamma).
$$
这一次剩余配分须从自由真空换成带当前镜面值的真空，故有上式中的比。特别 $A_+=\mathbb E[z_x^2 z_a\mid S]$。$A_-$ 只取三根腿先触面的部分。因右侧只有一枚腿，写 $m_b=\mathbb E[z_b\mid S]$，则
$$
          F=\mathbb E[A_-\bar m_b],\qquad
          \|m_b\|_2^2=G_{b,\theta b},\qquad \|A_+\|_2^2=M_3 .
$$
各处范数用全图镜面边缘律。三条首段的直接定义也可避免对复条件权讨论概率，先展开各腿并按面上留下的字作积分即可。

取两份首段 $\gamma,\gamma'$，将第二份反射到右侧。对任意整数电荷表 $q$ 支在 $S$，
$$
  0\le\mathbb E[Y^q r_\gamma(Y)r_{\gamma'}(Y)]
             \le \mathbb E Y^q .                                  \tag{4}
$$
事实上左端是两边各自削弱后全图的字期望，乘该图的跨割配分比与原图跨割配分比的商。全图归一化字期望随边权单调，两个跨割配分比的商至多一。后者可将割边从零加起，对两图的对数配分比求导，使用单调性，见[首达测度](../../large-charge/firstsurface.md#证明与精确余项)。不能直接将固定角度下的 $r_\gamma$ 放大到一。

由 (3)–(4) 及[圆周极化 (1)](cubic.md)，不限制割的强度即有
$$
  \boxed{\qquad
       F\le \sqrt{G_{b,\theta b}}\ \|A_-\|_2
       \le 3\sqrt6\,e^3\sqrt{G_{b,\theta b}}\ \|P(Y)\|_2 .
  \qquad}                                                         \tag{5}
$$
特别，若只检验 $\|P(Y)\|_2^2\le C M_3$，则由 (5) 已得到所求比较。这是同号的自由首段和实际首段之比。

## 支付配分和二点的变化

设 $\mathcal Z$ 为全图配分除以 $Z_L^0 Z_R^0 Z_S^0$。保留左、右各恰好三次跨割且方向与外腿相符的项，各箭头项非负，所以
$$
                       M_3\ge \mathcal Z^{-1}\mathbb E_S |P(Y)|^2,
                                                                    \tag{6}
$$
$\mathbb E_S$ 在这一式和下文表示自由镜面期望。

若 $2\mathfrak m<1$，分别对 $L\sqcup R$ 与 $S$ 用[两侧复 Wick 上界及配对比较](../extension/collective.md#逐块支付)，有
$$
 \mathcal Z\le (1-2\mathfrak m)^{-1},\qquad
 H\le H_0^{1/2}(I-2H_0^{1/2}T^{\mathsf T}B T H_0^{1/2})^{-1}
                      H_0^{1/2}\preceq H_0/(1-2\mathfrak m).
$$
中间的第一个比较是逐项的，因为 $H\le H_0+2 H_0 T^{\mathsf T}B T H$ 可迭代；末式按半正定序。用[圆周极化的系数界 (6)](cubic.md#选择指数)，这次在自由镜面取 $b\ge0$，$b^{\mathsf T}H_0 b=1$，
$$
                q_{ijk}\le 3e^3\|P(Y)\|_{L^2(\mathbb E_S)}b_i b_j b_k .
$$
若使用多项式逼近，取 $b$ 的收敛子列即可。因 $b$ 逐项非负，$b^{\mathsf T}H b\le(1-2\mathfrak m)^{-1}$。按 (4) 对两个首段的端点展开，再用全图的复 Wick 上界，得到
$$
  \|A_-\|_2^2
     \le 54e^6 \|P(Y)\|_{L^2(\mathbb E_S)}^2 (1-2\mathfrak m)^{-3}
     \le 54e^6 M_3 (1-2\mathfrak m)^{-4}.
$$
证得 (1)。若 $P$ 恒零，则首达测度为零，结论平凡。
