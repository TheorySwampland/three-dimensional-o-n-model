# 变向实场下的有序估计

三维最近邻单位球面，有限整数 $N\ge2$，$J$ 为有序集中的紧区间。令 $e,f$ 为两个正交单位向量，在边长为二次幂 $L$ 的周期立方体取场
$$
           H_i=h(e+g_i),\qquad L^{-2}\le h\le h_0,\qquad
       g_i\in\operatorname{span}(e,f),\quad \max_i|g_i|\le\epsilon .
$$
$h_0,\epsilon>0$ 充分小，均只依赖 $N,J$。不要求实向量表 $g$ 有任何空间正则性。以下为依赖原单元的研究推导，待复核。

## 结论

记 $\mu_g$ 为实际律，$a_i=\mu_gs_i$，$[\ ]_g$ 表示中心化。对边长 $l\le L$ 的任一立方块 $C$、模至多一的任意确定实表 $u_i$、任意固定 $q\ge2$，有
$$
        \left\|\sum_{i\in C}u_i(s_i-a_i)\right\|_q\le C_q l^{5/2}.
                                                                  \tag{1}
$$
若 $U_i$ 为固定窗内共同正交不变读数，二阶光滑范数一致有界，则
$$
       \operatorname{Var}_{\mu_g}\sum_i u_i U_i
                                    \le C\sum_i |u_i|^2 .            \tag{2}
$$
特别是**真实能量在变向实场下仍有体积阶方差**。下面的[频带应用](modulate.md)还要在支撑增大的块上对中心化平方作分部。

## 保留一根正场轴

在 $e,f$ 平面取两根正交单位坐标 $T,X$，使 $e=\sqrt{1-v^2}\,T+v X$，这里同一个字母也用于对应自旋分量。$v>0$ 先选为充分小的常数，再令 $\epsilon<v/2$。要隐去的是 $T$ 的符号。证明局部坏事件的代价时，保留 $X$ 的正场。

使用[实场标记路 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)。若各边为实对角作用，$X$ 方向强度 $J_{ij}$ 非负且支配其它各方向强度的绝对值，无额外单点二次项，$X$ 分量的实场 $H^X_i\ge hv/2$，则
$$
     \|\operatorname{Cov}(s_i,s_j)\|_{\rm op}\le K^\circ_{ij},\qquad
           \sum_j K^\circ_{ij} H^X_j=\langle X_i\rangle\le1 .
                                                                  \tag{3}
$$
第二式从 $X_i$ 测试腿走到一枚场腿，用对角性沿途只读 $X$。系数逐项绝对收敛，不需其它颜色的场非负。故在满足这些条件的任一固定边模型中，叠加同一额外场后比较 $g$ 与 $0$，只要插值中 $X$ 场下界不变，每点自旋期望之差至多 $2\epsilon/v$。特别地，对原模型有
$$
           |a_i-a_{i+b}|\le (2/v)\sup_j|g_j-g_{j+b}|              \tag{4}
$$
对任意平移 $b$ 成立。

在相同边模型中还有
$$
   |\langle T_i T_j\rangle_g-\langle T_i T_j\rangle_0|
   +|\langle X_i X_j\rangle_g-\langle X_i X_j\rangle_0|
                                      \le C\sqrt{\epsilon/v}.      \tag{5}
$$
对第一项在 $j$ 处加 $\lambda T_j$，比较 $T_i$ 的均值，然后取 $\lambda=0,\sqrt{\epsilon/v}$ 的差商。均值的二阶导数由有界性控制，得到该协方差的差界，加回均值乘积即可。第二项用非负的 $\lambda X_j$，保留 (3)。

## 两种指数界

先看符号尾所需的点集 $U$，即[共享投影的两份符号](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#三共享投影的两份符号)中固定半径 $r$ 的分散盒族或任一子族的并。记 $S=\sum_U T_i$，$d=|U|$，$m=m_*(\beta)$。由 (3) 对共同额外场 $tS$ 使用均值比较，再沿 $t$ 积分，
$$
       |\log\mu_g e^{t S}-\log\mu_0 e^{t S}|
                                    \le (2\epsilon/v)|t|d .
$$
所以原文 (8) 在 $\mu_g$ 中仍成立，取 $a=m\sqrt{1-v^2}$，把其中的精度 $\delta$ 增加 $2\epsilon/v$ 即可。精度先选得有余量，$\epsilon$ 再充分小。给定全部 $z_i=s_i-T_i T$，剩余符号是铁磁 Ising，非负场 $H^T_i r_i$，其中 $r_i=|T_i|$。原文在 (8) 后使用的共享环境指数矩、配对连通和局部条件概率只要求这个场非负有界，各点可不同。故其条件符号截断二点满足
$$
       0\le \mu_g C^\sigma_{ij}
                             \le C e^{-c\operatorname{dist}(i,j)^{1/4}}.
                                                                  \tag{6}
$$

再看[两枚条件腿的起点](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/resistance.md#一一个块中有正比例的起点)。取 $B$ 为边长 $l\le\sqrt L$ 的立方体，$d$ 为固定正格步，令
$$
     Q_i=T_iT_{i+d}-X_i X_{i+d},\qquad Q_B=\sum_{i\in B}Q_i .
$$
$Q_i$ 与用 $e$ 作第一轴、同平面垂直轴作第二轴的读数逐点相差至多 $C v$。由[齐次场块集中 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md)，近邻二阶球谐沿 $J$ 严格离开零，先选足够小的 $v$，再取 $c_0>0$ 充分小、$u=c_0/l^2$，有
$$
                    \mu_0 e^{-u Q_B}\le C e^{-c_1 u |B|}.
$$
共同叠加 $-\tau Q_B$，$0\le\tau\le u$，相关边的 $X$ 强度变为 $\beta+\tau$，$T$ 强度变为 $\beta-\tau$，故 (5) 全程适用。沿 $\tau$ 积分，选 $\epsilon$ 充分小得
$$
                   \mu_g e^{-u Q_B}\le C e^{-c_1 u|B|/2}.           \tag{7}
$$

## 两枚场腿与代表

记 $m_i=\mu_g(T_i\mid z)$，$M_{ij}$ 为给定 $z$ 时两枚 $T$ 腿分别接到场的权。说明[不读本点的代表 (1)、(2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/representative.md#结论)仍成立，电阻中的点质量可用 $h m_i$。只需处理两个场颜色及非齐次处。

* 设 $E$ 为 $Q_B$ 读的格边。在[开链副本计数 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/anchor.md#一开链上的边副本)中，只数 $T$ 色开链在 $E$ 上的副本 $O_E$。给定 $z$ 后期望仍是 $\beta\sum_E M_{ij}$。积掉 $z$ 后可作全图正展开，因为 $T,X$ 场非负。给定图和所有开链颜色，闭圈仍独立均匀染色，交换闭圈的 $T,X$ 两色，两个总副本数之差 $n_T-n_X$ 关于 $O_E-O_E^X$ 对称。因 $O_E^X\ge0$，
$$
         \Pr(O_E\le b_1 |B|)
                        \le2\Pr(n_T-n_X\le b_1|B|).
$$
  右侧用 $t=u/\beta$ 的 Chernoff 界，指数矩恰为把 $E$ 上两色边强分别乘以 $e^{-t},e^t$ 的配分比。其自旋指数变化至多 $-u Q_B+C u^2 |B|$。缩小 $c_0,b_1$，按 (7) 得 $Ce^{-cl}$。由条件 Markov 和[移动端头](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/anchor.md#二把两个端头移回所求的边)得到原文的单边小值尾，同样有
$$
          \mu_g\{\#\{i\in B:M_{ii}\ge c\}<c |B|\}\le C e^{-cl}.
$$
* 在[抽掉一条场路](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/depletion.md)中，路径终点的 $h$ 换成该处的 $H_i^T$。剩余半径的 Beta 后验不变，参数仍由剩余的 $T$ 色对数和全部对数确定，最小场下界用 $H_i^T\ge c h$。第二节的有限闭圈经验平均只需要无场腿的固定窗，此时每个窗去掉场的因子为 $\exp(-\sum H_i\cdot s_i)$，一致趋于一。极限更新核仍是零场核，固定长闭圈仍独立均匀染色。用于下界的参考律 $\pi^{[k]}$ 及 $k\to\infty$ 时的横向自由距离仍从原来的**齐次**正场极限识别，不需识别变向实场中的无限路径颜色。局部副本的指数矩与抽路后对数尾只需要正展开和有界局部作用。因此原文 (3) 及[把指数代价限制到固定邻域 (5)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/resistance.md#二把指数代价限制到固定邻域)都保留。若 $h$ 不趋零，则该论证中的 $s\le10\log(1/h)$ 本就有界。
* [带质量的电阻](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/weighted.md#一到达壳或付出点质量)中，内部简单路以场为终点时只需 $H_i^T\le C h$，反向时两场腿的直接下界用 $H_i^T\ge c h$。故同一固定壳构造、令本点半径为零的比较和六条射线证明全部适用。条件矩阵序本已允许各点不同的非负场。各常数在 $J$ 上统一的理由同[有序紧集的一致性](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/invariant.md#三体极限和温度的一致性)。

## 分部与应用

在[单符号的平方恒等式](../../../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md#有实际场的单符号投影)中取 $H_i^T$ 为真实场，$z$ 的线性场为 $H_i^z$。因 $H_i^T\ge c h$，恒等式右边控制的电阻能量只改常数，像稠密性仍成立。于是[带权分部 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/weighted.md#结论)适用。

对 (1) 的 $z$ 分量，直接将线性和代入带权分部。对 $T$，先代入条件均值和，其逐点梯度的任一固定阶范数至多 $C_q e^{-c_q\operatorname{dist}(i,C)^{1/4}}$，由 (6) 和[在一个点先求和](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/force.md#一在一个点先求和)可得。条件中心化和的各阶范数至多 $C_q l^{3/2}$，用[条件累积量的分组](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/window.md#一任意源的块和)和 (6)。梯度项在分散到尺度 $j\le l$ 时至多付 $C j l^{3/2}$，用各子块 Cauchy 和逐点范数的平方和；$j>l$ 时用全部范数和，至多付 $C j^{-1/2} l^3$。顶层用 $hV\ge L$，$V=L^3$。相加给出 (1)。

对 (2) 使用[不变量分部 (2)–(6)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/invariant.md)。局部条件估计只用 (6)。完整旋转分部中的 $g_i(w)$ 新增 $H_i^z\cdot w_i$，令 $b_i=\operatorname{Cov}(\sum_j u_j U_j,T_i\mid z)$，$p_i$ 为代表，则多出的项至多
$$
   \left|\mu_g\sum_i b_i H_i^z\cdot w_{p_i}\right|
      \le C\sqrt h\left(\sum_i\mu_g[b_i^2/m_{p_i}]\right)^{1/2}
                \left(\mu_g\sum_j h m_j|w_j|^2\right)^{1/2}.
$$
用固定重叠、代表的任意固定阶逆矩及条件协方差的衰减，第一括号开根后至多 $C\|u\|_2$。其余边差与散度估计不变，证明 (2)。

本页保持了一个有序紧区间。正场扇形的张角可随该区间缩小，尤其 (7) 中二阶球谐趋零时没有给出相同的常数。
