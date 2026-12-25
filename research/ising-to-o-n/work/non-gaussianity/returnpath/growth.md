# 由两条角桥的首交排除普通盒和的线性上指数

**研究推导，待复核。** 三维最近邻铁磁单位球面，任意固定有限整数 $N\ge3$，零场。取[偶周期磁化率端点](../../continuity/endpoint.md)
$$
  \beta_*=\inf\{\beta>0:\sup_{L\ge4,\ L\ {\rm even}}
                   \sum_j\langle s_0\cdot s_j\rangle_{L,\beta}=\infty\}
$$
和此温度的[周期极限态](../../continuity/sphere.md)。记 $z_i=s_i^1+\mathrm i s_i^2$，
$G(i,j)=\langle z_i\bar z_j\rangle$，$X_R=\sum_{j\in Q_R}G(0,j)$，$x=\limsup_{R\to\infty}\log_R X_R$。本文给出
$$
                  \boxed{\qquad x\ge 1+e>1 .\qquad}                \tag{1}
$$
$e$ 是下面选取的一个很小的绝对常数。结论是关于上极限的，未证明全部半径的同阶下界。证明不用四点 Wick 反设 W，不辨认有序阈值。普通盒和的增益没有直接给出二荷时间的同样增益，也没有给出自身方差单位下的四点严格亏损。

[整迹首交](../continuation/weight/arrival.md)在 $x$ 接近一时要求许多条件角桥的第一次相遇远离指定点。[分别留下余段](../continuation/hidden/arrival.md)和[共同续路的接触数](../continuation/link/arrival.md)进一步约束了这两条路。以下不按接触总数支付代价。对所有接触的相邻间隔，选定有限多个位移最大的开段。这些开段完全不碰另一条路，能与它合用一张时间表。其间未选的全部路段可先在给定的角图上积分。若短步相连的接触点横跨大距离，就用[五条路的共同小胞](cell.md#结论)排除。

## 慢增长假设下的抽样

固定
$$
 \alpha=1/80,\qquad \delta=\alpha/20,\qquad
 n=\lceil10/\delta\rceil,\quad \sigma=\delta/(2n),\quad
 M=\lceil8/\sigma\rceil,\quad \chi=\delta/(100(M+1)),\quad e=\chi/1000 .
$$
反设 $x<1+e$，置
$$
      \lambda=2-e,\qquad m=2\lambda-2=2-2e,\qquad
      \kappa=3-m=1+2e,\qquad A=R^{-\lambda/2},\qquad
      d(i,j)=1+|i-j|_\infty .
$$
所有参数先固定再取 $R$ 大，次数可以依赖它们。沿[宽二荷纪录](../twoplane/current.md#结论)的无穷二进子列，取[两窗与留盒事件](../continuation/shift/angle.md#一张角图上从首达到平方)。具体地，$w,f$ 是分别在 $-Re_1,Re_1$ 附近边长为小固定倍 $R$ 的体积概率窗，各除以 $\sqrt{X_R/R^3}$。$\mathcal C$ 限制整条路留在 $Q_{C R}$，$C$ 充分大固定，$\mathcal D$ 为其中 $|y_1|\le R/4$ 的目标带。先在充分大偶周期图上计算。由反设及轴值比较，在大盒里有
$$
            G(i,j)\lesssim d(i,j)^{-\lambda},\qquad
                 G(i,w)+G(i,f)\lesssim A.
$$
这些都是对固定 $R$ 先用热力学极限的界，再取周期足够大。极限图保持周期态选取，不把条件角图当作平移不变模型。

按第一平面平方振幅 $a$ 的原图边缘抽样，给定 $a$ 后独立取

* $P$ 按 $\mu^a_{wf}$，留盒，首次达到 $y_1$ 层的落点为 $y$；
* $Q$ 按 $\mu^a_{wy}$，留盒，最后一步才首次达到 $y_1$ 层。

此处是未归一桥，分别记质量为 $B_y,b_y$，乘积记作 $d\Xi_y^a(P,Q)$。沿 $Q$ 从 $w$ 出发，取第一次碰到 $\operatorname{Tr}P$ 的位置 $k$，存在性由共同点 $y$ 保证。置 $L=d(k,y)$。

以下是[近处首交估计 (2)–(6)](../continuation/weight/arrival.md#去掉少数穿越桥和少数振幅表)在[一般分量的修订](../continuation/hidden/arrival.md#恢复原抽样及两份余表的修订)中的用途。对每个充分大 $R$ 及充分大周期，在概率至少 $c>0$ 的一批振幅上，
$$
   \boxed{\qquad
      \sum_{y\in\mathcal D}\int \mathbf1_{\{L\ge R^\alpha\}}\,d\Xi_y^a
                        \gtrsim R^{-e/2}.
             \qquad}                                               \tag{2}
$$
确实该文可先删去少数穿越桥，保留 $\widehat B_y\le B_y$，在同一批振幅上有
$$
    \sum_y\widehat B_y\gtrsim R,\qquad
    \widehat B_y\lesssim b_y t_y,\qquad
    \sum_y t_y\lesssim R^{2+e/2},\qquad t_y=g_a(y,f)/a_y .
$$
由 Cauchy，$\sum_y b_y\widehat B_y\gtrsim R^{-e/2}$。其中 $L<R^\alpha$ 的部分至多 $C_\zeta R^{-1/80+\zeta}$，取 $\zeta$ 充分小即可。这里只用了近处的估计，没有使用两枚固定点的异常概率去估计事后选择的点。

## 两项例外与长连接段

首先可要求 $a$ 满足
$$
       g_a(i,j)\le R^{-\sigma}
       \quad(i,j\in Q_{C R},\ d(i,j)\ge R^\delta).                  \tag{3}
$$
此项振幅例外概率为 $o(1)$。事实上[同一角图的平方数阶递推 (3)](../continuation/budget/response.md#同一张角图上的递推)取一个点端及一根点腿，再对 $a$ 平均，得
$$
       \mathbb E_a g_a(i,j)^{n^2}
            \lesssim_n \langle z_i^n\bar z_j^n\rangle
                         \lesssim_n G(i,j)^n .
$$
第一步中多出的 $|z_j|$ 的偶次幂由条件角矩非负及 $|z_j|\le1$ 去掉，第二步用[逐对抽取](../reconnect/exchange.md#结论)。故联合例外概率至多 $C_n R^{6+\sigma n^2-\lambda\delta n}=o(1)$。这是关于初始整张振幅表的界，所有后续应用都只用 XY 图自身的单调性。

其次可在 (2) 的积分里不计[异常短步链](cell.md#结论)。具体地，异常部分平均总质量由[两角桥估计 (1)](cell.md#结论)，为 $O_D(R^{-D})$，$D$ 可任取，因为窗总权、目标点数均至多多项式。故只需在 (3) 和两路不异常的条件下，对 (2) 左侧的振幅平均取得 $o(R^{-e/2})$。

## 只取固定多个游程

在 $L\ge R^\alpha$ 时，顺次列出 $Q$ 在 $\operatorname{Tr}P$ 上的所有访问，从 $k$ 到 $y$，相同格点的多次访问互相区分。每两次相邻访问之间称为一个游程，长度指标取两端的 $d$，不按步数计。将所有指标至少 $R^{2\delta}$ 的游程按指标从大到小排列，平局依原次序，保留最前的 $r\le M$ 个，有不足则全取。记其指标降序为 $l_1,\ldots,l_r$。由[公共点的距离 (2)](cell.md#结论)，有
$$
                r\ge1,\qquad l_1\ge c L R^{-\chi}.                 \tag{4}
$$
令 $s$ 为 $R^{2\delta}$ 与未保留游程最大指标的较大者，没有未保留游程时取 $R^{2\delta}$。保留游程在原路次序下把 $Q$ 从 $k$ 到 $y$ 的部分分出 $r+1$ 个连接段，含各连接段的首末访问。记这些段的端距 $d$ 为 $c_0,\ldots,c_r$，允许一段只有一次访问。每段上的接触序列只由未保留的游程连接。再用一次公共点距离界，得
$$
                       c_j\lesssim R^\chi s .                       \tag{5}
$$
在 (5) 中不限制连接段中间走到多远。

删去 $Q$ 入 $k$ 的一步，若没有这一步，起窗付 $w_k\lesssim A$。删去各保留游程的首步、末步，保留其余停留。因 $l_j$ 大，每个游程留下一个非空开段，两端距 $\asymp l_j$。开段内点和两端都不在 $\operatorname{Tr}P$。$Q$ 此时分解为入 $k$ 前的前缀、保留游程的开段及所有连接段。删掉的步只付常数，删步的两边各自留下访问的整份停留。两个保留游程可以紧接，此时公共端访问的停留只算在中间的单点连接段一次。

固定 $k,y$，给定全部所选位置及其顺序。可先在同一角图中读完 $Q$ 的前缀和开段，再从它们的余表读连接段。放开连接段的限制，依次积分，每次的起始平方振幅逐项不超过 $a$，故由 XY 角度 Ginibre，质量乘积上界为
$$
          \prod_{j=0}^r b(c_j),\qquad
          b(c)=\begin{cases}1&c<R^\delta,\\ R^{-\sigma}&c\ge R^\delta.\end{cases}       \tag{6}
$$
用的正是 (3)。在放开以前，步列及所选删步唯一决定分割，给出各段和已删步也可以按编号接回，不必另数访问次数。

剩下的 $Q$ 前缀和各开段共用一次扣量，支撑之并与 $P$ 不交。于是由[不交时的角图配分比](../continuation/shift/angle.md#两条独立角桥在首次公共点以前)可把它们与 $P$ 的独立密度放大到共同扣量密度。此处无需各开段彼此不交。在这一步以后才能把 (3) 和不交及选段条件放开。平均 $a$，由[两块卷积](../traceaxis/color.md#一份公共的底层测度)成为同表的物理桥组。

## 穿越桥上的位置求和

一条给定的 $P$ 经过 $k,y$ 和所有保留游程的端点。把相同格点的要求合并，只标出互异点在 $P$ 上的首次访问，计入其沿 $P$ 的顺序。每个标点删去它的入步，若某标点就在第一步之前的起点，直接付起窗单点权 $\lesssim A$。其余首末两段各有一条窗腿。以 $\mathcal E$ 表沿 $P$ 依次连接所有互异标点的边集，使用[同表指定桥界 (2)](../continuation/hidden/arrival.md#固定数量的同表指定桥)，在 (6) 以外，给定位置的费用为
$$
         C_M A^3 \prod_{a=1}^r l_a^{-m}
                 \prod_{ij\in\mathcal E} d(i,j)^{-m}.               \tag{7}
$$
$A^3$ 分别来自 $P$ 的两窗和 $Q$ 的起窗。所有被删步的邻点选择均为有界数目，点距加一使每项允许端点移动一格。标点也允许是 $P$ 的最后一次访问，因为此时末端接窗段可只有一次停留。这里用任意固定条数的指定桥估计，避免了高分量中的额外反序假设。

固定保留游程的顺序、各端点的相等关系及 $\mathcal E$ 的顺序，条数均只依赖 $M$。将所有距离放进二进档，以下记号仍用其实际值或同档代表。去掉 $\mathcal E$ 从 $k$ 至 $y$ 的子路上的一条最长边，此边至少为 $c_M L$，费用至多 $C_M L^{-m}$。其余边以 $k,y$ 为根定向，每个非根位置只需在父点旁付出该边距离 $d_b$ 的三次幂。因此非根位置表的数目至多为 $C_M\prod_b d_b^3$。

还有一个同时成立的计数界。按 $Q$ 的顺序把 $k$、各保留游程的两个端点和 $y$ 依次连起来。只在这份计数中将重复位置按不同编号放开。从这条链中去掉指标为 $l_1$ 的游程，余下也是两棵分别从 $k,y$ 出发的树。故位置表的数目又至多为
$$
                       C_M\left(\prod_{a=2}^r l_a
                                      \prod_{j=0}^r c_j\right)^3 .
$$
将第一种计数取 $m/3$ 次幂，第二种取 $1-m/3$ 次幂相乘，恰能消去 (7) 中剩余边的所有 $d_b^{-m}$。从而固定 $k,y$，给定各档的费用由 (6)、(7) 上控为
$$
         C_M A^3 L^{-m} l_1^{-m}
              \prod_{a=2}^r l_a^{\kappa-m}
              \prod_{j=0}^r \big(c_j^\kappa b(c_j)\big) .           \tag{8}
$$
在 $R^\delta$ 处再将一档分成两份，使 (6) 在各档不变。直到这里，连接段的长度估计都只用于第二种计数，不曾把 $P$ 的标点次序当成 $Q$ 的次序。

## 两种长度范围

若 $s=R^{2\delta}$，对 (8) 只用 $b\le1$、(4)、(5) 及 $l_a\ge R^{2\delta}$。因 $\kappa-m<0$，总费用至多
$$
      C_M A^3 L^{-2m}
          R^{m\chi+(2\delta+\chi)(r+1)\kappa+2\delta(r-1)(\kappa-m)}
                   \le C_M A^3 L^{-2m} R^{5\delta}.                 \tag{9}
$$
后一步用 $2\kappa-m=6e$、$r\le M$ 和常数选择。这里即使只有一条保留游程，也有足够余量。

若 $s> R^{2\delta}$，则 $r=M$、每个 $l_a\ge s$。各连接段若 $c_j\ge R^\delta$，由 (5)、(6) 有 $c_j^\kappa b(c_j)\lesssim(R^\chi s)^\kappa R^{-\sigma}$。若 $c_j<R^\delta$，由 $s\ge R^{2\delta}$ 也有同一上界。代入 (8) 得
$$
   C_M A^3 L^{-m}
          R^{(\kappa\chi-\sigma)(M+1)} s^{M(2\kappa-m)}
                \le C_M A^3 L^{-m} R^{-4}.                          \tag{10}
$$
确实 $s\lesssim R$，$\kappa\chi+6e\le\sigma/2$ 且 $M\sigma\ge8$。这里未要求这 $M$ 条游程在空间上彼此分离。

所有顺序、重复位置的分组及距离档的总数至多为 $C_M(1+\log R)^{C_M}\lesssim R^e$。对 $L\asymp l$ 至多有 $C R^3 l^3$ 对 $k,y$。由 $R^3 A^3=R^{3e/2}$，(9) 在每档至多付 $C R^{5e/2+5\delta}l^{-1+4e}$，而 $l\gtrsim R^\alpha$，$\alpha=20\delta$。(10) 在每档至多付 $C R^{5e/2-4}l^{3-m}$。故二进和为 $o(R^{-e/2})$，同样包括此前去掉的异常短步链。此与 (2) 在 (3) 成立的一批正概率振幅上的下界矛盾。由此得到 (1)。

本论证排除了[同一次抽样须有多处接触](../continuation/link/arrival.md#联合必要条件)所讨论的 $x=1$ 分支。对更快增长，(3) 在现有使用中给出的节省很小，且 (8) 的空间代价会增大。没有用连续首达的换端式推出近场时间正底，[保留整条布朗曲线的连续对照](../continuation/first.md#连续对照保留换时以前的布朗曲线)已经说明后一个推断还需要格点信息。
