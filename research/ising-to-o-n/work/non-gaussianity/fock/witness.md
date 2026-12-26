# 可见符号对割内振幅和的限制

**研究推导，待复核。** 使用[短桥和振幅](annulus.md)与[割内振幅](../onset/radius.md)的三维零场最近邻球面、周期磁化率端点 $\beta_*$、周期热力学极限、$m=N-2$ 和 $3/2<\rho<2$ 的宽二荷纪录。全篇不用 W。以下省略割的下标 $A$。记 $d=\max\{l:i+Q_l\subset S\}$，先取 $d\ge1$。各次矩的常数允许依赖固定的次数。

## 保留三根腿

写 $\epsilon_N=\mathbf1_{\{N=3\}}/2000$。有
$$
 \boxed{\begin{aligned}
   \mathbb E|h_i|&\lesssim d^{-1/2000},\\
   \mathbb E(|h_i|^r T_i^s)
      &\lesssim d^{-\epsilon_N}
       \begin{cases}
           \sqrt{g_R},&s=1,\\
           b_R^{n/2},&s=n^2,\ n\ge2,
       \end{cases}
                     && r\ge1,\\
   \mathbb E|B_i h_i T_i|
      &\lesssim \sqrt{\log(2+d)}\,
             b(d)^{15/16} b_R^{1/8} d^{-\epsilon_N/16}\\
      &\lesssim \sqrt{\log(2+d)}\,
             b(d)\, b_R^{1/16} d^{-\epsilon_N/16}.
 \end{aligned}}                                                       \tag{1}
$$
$n$ 为整数。即使只知 $b_R\lesssim R^{-1}$，相对于一次短桥 $b(d)$，最后一式在所有 $1\le d\le R$ 都有幂次增益。$d$ 很小时还可用 $C\sqrt{g_R\log(2+R)}\,d^{-\epsilon_N}$。只在这些式子中取 $d=1$ 也覆盖 $d=0$。

对任一非负确定表 $w_i$，只看 $w$ 支撑上的和，故有
$$
 \mathbb E\sum_{i\in S}w_i |B_i h_i T_i|
  \lesssim \sqrt{\log(2+R)}
     \sum_{i\in S}w_i\min\{\sqrt{g_R}\,d^{-\epsilon_N},
                                    b(d)b_R^{1/16}d^{-\epsilon_N/16}\}.
$$
这里 $d$ 逐点取且下截一。在 $w_i=1$ 时尚不足以消去[振幅总和](../onset/radius.md#结论)。下面给出两个保留环境的界，供合并其它估计。

## 先保留一色的开簇

在充分大偶环面上令 $X_j=s_j^1$，$x_j=|X_j|$，$W_j=(s_j^2,\ldots,s_j^{N-2})$，$q_j=1-x_j^2-|W_j|^2$。给出整张 $(q,W)$ 后，符号 $\operatorname{sgn}(X_j)$ 是零场 Ising，边强 $\beta_* x_jx_l$。写 $P_x$ 为这张图上簇权二的随机簇律。用 $E_d$ 表 $i$ 连至 $i+\partial Q_d$，只需盒内的边。对任意整张 $q$ 的非负测试 $F$，
$$
     \boxed{\qquad
       \mathbb E[|h_i| F(q)]
           \le \mathbb E[x_i P_x(E_d) F(q)].
       \qquad}                                                      \tag{2}
$$
事实上在给出割记录 $\mathcal F_A$ 后再给出整张 $q$，$X_i$ 的条件均值仍是 $h_i$。这是[割上分解](../onset/radius.md#边上分解与平方变差)的内可见方向独立性。因此左边等于 $\mathbb E[\operatorname{sgn}(h_i)X_i F(q)]$。再抽第一色开边，给定自旋时独立，开启率为 $1-e^{-2\beta_*[X_jX_l]_+}$。在 $E_d^c$ 上，含 $i$ 的开簇与所有割边端点不交。给出 $(q,W)$ 和开闭边以后，每簇独立公平给号。翻转该簇不改变 $q$、内振幅或割报告，故此部分为零。剩余项取绝对值即得 (2)。

用 $F=1$ 及[无外场 Wolff 簇的一臂估计](../../uniform-phase-diagram/arm/cluster.md#定理)，热力学极限给出 (1) 第一式。该估计适用于 $\beta_*$ 的零磁化平移不变态。未要求固定振幅后的每个符号图都满足这条幂律。

另有平方版本。任取 $j_1,\ldots,j_k$ 依次排出 $i+\partial Q_d$ 上的点。$S_{ij_l}^{(l)}(x)$ 表删去 $j_1,\dots,j_{l-1}$ 后的诱导符号图的零场二点，无端点振幅。则
$$
    \boxed{\qquad
      \mathbb E[h_i^2 F(q)]\le
           \mathbb E\left[x_i^2 F(q)
                   \min\left\{1,\sum_{l=1}^k S_{ij_l}^{(l)}(x)^2\right\}\right].
    \qquad}                                                         \tag{3}
$$
在 $\mathcal F_A,q$ 之上再给出 $W$ 和所列全部边界符号。此时 $i$ 的条件符号均值只需 $(q,W)$ 和这些符号，因所有割边端点都在小盒内部以外。取条件 Jensen，故只需在固定 $(q,W)$ 的零场符号图控制逐个读到边界后的预测平方。按[逐次符号检验](../elliptic/forecast/cut.md#逐次检验)，第 $l$ 个预测鞅差的条件二阶矩至多 $S_{ij_l}^{(l)}(x)^2$。确实给 $j_l$ 正、负两种符号后所预测的 $\sigma_i$ 均值差的一半，按 [Ding、Song、Sun 定理 1.1](https://arxiv.org/pdf/2107.09243#page=2) 在去掉前缀符号带来的实场时最大。平方后还乘 $\sigma_{j_l}$ 的条件方差，至多一。求和得 (3)。此论证适用于任意固定有限 $N$，实场比较仅在一维符号图使用。代价是 $(q,W)$ 同时确定了全部 $x$，不能把右侧换成只给 $q$ 时的可见向量二点平方。

## 三分量时可保留递增权

$N=3$ 时 $W$ 为空，$x_i=\sqrt{1-q_i}$。对非负且逐点递增的 $F(q)$，(2) 右侧至多为
$$
                         \mathbb E P_x(E_d)\ \mathbb E F(q).         \tag{4}
$$
一方面 $P_x(E_d)$ 随 $q$ 递减。给定其它边，单边条件开启率在两端已通时为 $p$，否则为 $p/(2-p)$，其中 $p=1-e^{-2\beta_* x_jx_l}$。用共同均匀变量更新再取平衡即可。另一方面 $q$ 满足[两块振幅格条件](../../os/vector/cluster.md#振幅单调差与正链权)，用的是 [Qiu，§7.1](https://arxiv.org/pdf/2612.26587v1#page=25) 的 $(2,1)$ 分解，条件配分来自零场 XY 和 Ising。两个方向相反即得 (4)。$N=4$ 虽有 $(2,2)$ 格条件，固定 $q$ 仍有第二根可见轴，以上的单边比较不直接给 (4)。

按[另一根磁腿](annulus.md#另一根磁腿)，$T_i=\mathbb E[L_i\mid\mathcal F_A]/2$，$L_i=\widehat{z_i\bar z_w}\ge0$ 为给定 $q$ 后的 XY 二点，$w$ 是面窗连同磁归一。因端点和边强度都随 $q$ 递增，Ginibre 给 $F=L_i^s$ 递增。先用 Jensen 把 $T_i^s$ 换成 $2^{-s} L_i^s$ 放在期望内，再用 $|h_i|^r\le |h_i|$。三分量适用 (4)，其余分量用 $|h_i|\le1$。最后 $\mathbb E L_i\lesssim \sqrt{g_R}$ 来自[轴距比较](../twoplane/regular.md#结论)，$\mathbb E L_i^{n^2}\lesssim b_R^{n/2}$ 用[角图递推](annulus.md#另一根磁腿)。得到 (1) 第二式。

同样地，$N=3$ 时对任意固定正整数 $k$ 有
$$
      \mathbb E[|h_i|\,\Delta_i^k]
             \lesssim_k d^{-1/2000}d^{2k}b(d)^{k+\nu_k}.            \tag{5}
$$
这里 $\Delta_i$ 是[短桥差](annulus.md#一次短桥改用二荷)。为用 (4)，先按[分环的证明](annulus.md#多点及更高次)把 $\Delta_i^k$ 放大。每个选出的邻点 $l$ 和各环位置 $y_1,\ldots,y_k$ 付 $C_k d^{-k}$，再乘
$$
                  \prod_{j=1}^k C_{q'}(i+l-2y_j),
$$
其中 $q'$ 将全部指定点的半径升至一。这样已吸收倒半径因子。每个乘积随原 $q$ 递增，故在对其余振幅平均前可用 (4)。余下正是所引稿的和差比较和移标签，得 (5)。小 $d$ 用常数界即可。这里没有使用 $\Delta_i$ 本身的单调性，特别不据此在 $\mathbb E\Delta_i\lesssim b(d)$ 中附加 (4) 的增益。

## 取乘积

用[短桥差公式 (3)](annulus.md#一次短桥改用二荷)的 $0\le\Delta_i\le C$ 和 $\mathbb E\Delta_i\lesssim b(d)$，在 $C'\sqrt{\log(2+d)}$ 截去 $|U^1-H|$ 后，由条件 Jensen 有
$$
                 \mathbb E|B_i|^{16/15}
                    \lesssim \log^{8/15}(2+d)\,b(d).
$$
余项由一致小平方指数矩及 $b(d)\ge b_1 d^{-\rho}$ 吸收。以 $16/15,16$ 作 Hölder，取 (1) 第二式的 $n=4,r=16$ 得第三式首行。由轴向正转移，$b(d)\ge b_d\ge b_R$，得末行。若改在 $C'\sqrt{\log(2+R)}$ 截去 $|U^1-H|$，以 $\Delta_i\le C$ 和第二式的 $s=1$ 即得小 $d$ 所列另一界，尾部可由 $s=4$ 吸收。边上 $d=0$ 时只用 $|h_i|\le1$，对 $B_i$ 用[单星有界对数导数](../onset/radius.md#边上分解与平方变差)，同样成立。
