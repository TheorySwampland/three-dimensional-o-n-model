# 保留真空圈的分隔集比较与矩阵路径和

**研究推导，待复核。** 把[两点硬命中 (2)](../continuation/ising/pair.md#结论)向任意大分隔集推广时，有一个只涉及实矩阵的充分条件。以下把已知的单点消元和旧方向方差放进同一条路径和。另给出两套边权相等时的切线不等式。

## 两种开路权

给定 $\alpha=N/2$，$N\ge2$ 为整数。取实正定矩阵 $G$，其逆阵非对角元均非正。有限编号集为 $I$。令
$$
 P(J)=\sum_{\pi\in\mathfrak S(J)}
       \alpha^{\#\mathrm{cyc}(\pi)}\prod_{i\in J}G_{i,\pi(i)},
          \quad J\subset I,\quad P(\varnothing)=1 .
$$
对同阶实对称矩阵 $C$ 定义
$$
    H(C)_{ij}=\frac1{P(I)}
      \sum_{\gamma:i\leadsto j}\left(\prod_{ab\in\gamma} C_{ab}\right)
                                      P(I\setminus V\gamma) .         \tag{1}
$$
只走顶点互异的有向路，$i=j$ 时只许零步，删集包含两端。特别所有 $H(C)$ 的对角元相同。真空圈始终用 $G$。

取非负对角阵 $T$，$F=(G^{-1}+T)^{-1}$，$A=G-F$。考虑矩阵序猜想
$$
           H(F)\ \succeq\
                 H(G)\big(I+A H(G)\big)^{-1}.                       \tag{2}
$$
对 $G$ 重复指标时，先取 $F$ 再同样重复即可。在 (2) 中这由正定情形取极限得到，见下文。$I$ 在矩阵式中也表单位阵。

给定任意有限图上的零场单位球面铁磁模型，记 $V_{ij}=\mathbb E z_i\bar z_j$，$z=s^1+\mathrm i s^2$。以 $\mu_{ij}$ 表[实际时间](../traceaxis/active.md#普通链的绝对时间)的普通桥，质量 $V_{ij}$，$L_k$ 为其在 $k$ 处的实际时间。若 (2) 对该 $\alpha$ 的全部矩阵与 $T$ 成立，则
$$
 \boxed{\quad
      V_t:=\left(\int e^{-\sum_k t_kL_k}d\mu_{ij}\right)_{ij}
                 \succeq(V^{-1}+\operatorname{diag}t)^{-1}
                      \qquad(t\ge0).
         \quad}                                                      \tag{3}
$$
特别令 $S$ 上的 $t_k$ 同时趋于无穷、其余为零，左侧是原图真空中的避开核 $K^S$，右侧是 $V-V_{\cdot S}V_{SS}^{-1}V_{S\cdot}$。两端同乘 $\alpha$ 就得到点积单位的硬命中比较。推论及其与最优预测的关系见[两点硬命中](../continuation/ising/pair.md)。这里只给充分条件。

## 一套高斯槽同时读两份二点

令 $J$ 为耦合阵，$J_{ii}=0$。取充分大整数 $m$，设
$$
      D=mI-J/2,\qquad B=D^{-1},\qquad
          C_t=(D+\operatorname{diag}t)^{-1}.
$$
每个物理顶点放 $m$ 个带编号的槽。令 $E$ 为槽对顶点的关联矩阵，每行只有一个一，$G=EBE^\top$，$F=EC_t E^\top$。重复指标的 (2) 事实上只用正定版本。取 $G_\epsilon=G+\epsilon I$，逆阵非对角非正由
$$
 G_\epsilon^{-1}
    =\epsilon^{-1} I-\epsilon^{-2} E(D+\epsilon^{-1}E^\top E)^{-1}E^\top
$$
可见。把 $t_i$ 均分给顶点 $i$ 的各槽，得到 $T$。则 $(I+G_\epsilon T)^{-1}G_\epsilon\to F$。

令各点平方半径 $q_i$ 先独立服从形状 $m+\alpha$、率 $m$ 的 Gamma 律，另乘带这些半径的球面配分后归一。以真实半径计算带衰减的桥，再对此律平均，记结果为 $V_{m,t}$。有
$$
              V_{m,t}=C_t+C_t E^\top H(F)E C_t .                   \tag{4}
$$
为证，记未归一径向密度为 $\mathcal H(q)=Z(q)\prod q_i^{\alpha-1}$。按[普通链的绝对时间](../traceaxis/active.md#普通链的绝对时间)，带衰减桥乘 $\mathcal H(q)$ 后对 $q$ 作 Laplace 变换。率为 $\operatorname{diag} D$ 时，未读部分给出 $\mathrm{const}\,\det(D)^{-\alpha}$。选中路径的各次停留给 $(m+t_i)^{-1}$，每一步给 $J_{ij}/2$，故求和得到额外因子 $C_t$。这里只把 $t$ 加到开路上。

令 $U$ 为槽对角阵，各对角变量独立。将 $D$ 换成 $D-E^\top U E$，取全部槽各一次的系数即可插入 $\prod q_i^m$。真空因子去掉常数后为 $\det(I-GU)^{-\alpha}$。由[圈的展开](../../continuity/permanent.md#从键到半径再到矩)，任一平方自由项的系数是相应的 $P(J)$。开路因子为
$$
    C_t+C_tE^\top U(I-FU)^{-1} E C_t .
$$
把开路取过的槽从真空系数中删去就给 (4)。

这里 $H(G)$ 半正定。确实取实高斯阵列 $X$，各列独立，协方差 $G/2$，共 $N$ 列。则 $\mathbb E\prod_i |X_i|^2=P(I)$。只给前两列加复平移 $a$，即将其平方和写作 $|X_i^1+\mathrm i X_i^2+a_i|^2$。相对常数项，取一次 $a$ 与一次 $\bar a$ 的系数矩阵恰是 $H(G)$。这可以照上述开路展开，或把两平移间的复高斯缩并沿路读出。将每个平方拆为前两列和余列两部分后，每项都是余列的非负矩乘一份全纯乘积的二阶范数平方。因而所取系数是 Gram 矩阵。由此 (2) 的右边等于
$$
    H(G)^{1/2}(I+H(G)^{1/2} A H(G)^{1/2})^{-1}H(G)^{1/2}
$$
且在上述极限中连续。

记 $K=E^\top H(G)E$。因 $V_{m,0}=B+B K B$，直接相乘有
$$
 \begin{aligned}
 (V_{m,0}^{-1}+\operatorname{diag}t)^{-1}
   &= C_t+C_t K[I+(B-C_t)K]^{-1}C_t\\
   &= C_t+C_t E^\top H(G)[I+A H(G)]^{-1} E C_t .
 \end{aligned}
$$
用 (2) 和 (4) 即得 (3) 的随机半径版。最后在固定图上送 $m\to\infty$。各 $q_i$ 依概率趋一，真空和带衰减开路在半径正紧区上由绝对展开连续。后者未归一权由 $\sqrt{q_i q_j}\,Z(q)$ 控制，至多再付常数。$Z(q)$ 由 $\exp(C_J\sum q_i)$ 上控，Gamma 律下有一致二阶界。故得到 (3)。

## 起点的切线

对任意逐项非负列 $v$，有
$$
     \boxed{\qquad
     D H(G)[vv^\top]\preceq H(G)vv^\top H(G).
                \qquad}                                             \tag{5}
$$
导数只动 (1) 中的开路权。特别，这是沿 $C=G-\epsilon vv^\top$ 的 (2) 的一阶形式。$C$ 不必恰由对角加势给出。实际对角加势的一阶减量是 $G T G$，拆成非负列外积求和即可。

仍用上述高斯阵列，置 $Z_i=X_i^1+\mathrm i X_i^2$，引入独立变量
$$
  P(x,y)=\mathbb E\prod_{i\in I}
     \left[(Z_i+x_i)(\bar Z_i+y_i)+
                                      \sum_{a=3}^N (X_i^a)^2\right].
$$
在 $\Re x_i,\Re y_i>0$ 时此式无零。确实，$G$ 有逐项非负平方根，由 $G^{-1}=cI-L$、$L\ge0$ 逐项且谱半径小于 $c$ 时的开方级数得到。把第一实色的平移写成 $-\mathrm i z_{i0}$，其余色平移写成 $z_i'$。未作高斯平均时，每点为 $-z_{i0}^2+(z_i')^\top z_i'$，乘积沿各点的 Lorentz 锥双曲。平均时对平方根的每一列施加[波算子闭包](../../continuity/cone-heat.md#陈述)，时间及各空间导数使用同一非负列，满足该处 (1)，系数为 $1/4$。最后取 $z_{i0}=\mathrm i(x_i+y_i)/2$，第二色平移 $(x_i-y_i)/(2\mathrm i)$，其余平移为零，正好落在锥管中。

按平面荷平衡，$P(x,v)=P(-\mathrm i x,\mathrm i v)$，故对 $v\ge0$，$P(x,v)$ 是非负系数实稳定多项式。用边界特化及正的常数项排除恒零。因而在 $x=0$ 有 $\nabla_x^2\log P\preceq0$，见[一访的矩阵](../traceaxis/active.md#一访的矩阵)中齐次化的论证。

对零点的一阶导除以 $P(I)$ 得 $H(G)v$。二阶导除以 $P(I)$ 得 $D H(G)[vv^\top]$。具体地，二阶导有从 $i,j$ 起步的两条互不相交的开路，终点各乘 $v$。把第二条倒读，在两个终点间添一条指定边，权为两个 $v$ 的积，就得到从 $i$ 到 $j$ 且指定一条边的简单路。此操作可逆，允许任一开路只有单个槽。$i=j$ 时两边均为零。余下槽的真空系数相同。由对数 Hessian 即得 (5)。

(5) 只在路径和真空的边权相同时成立于上述证明。[弱叶的等价与障碍](../fock/leaf.md)说明 (3) 在全部有限图上等价于不截断的整体硬命中比较，但若在保留真空、先删一批点后再作相同的单点消元，矩阵方向可以失败。因此不能直接从切线积分到 (2)。仍需利用此前累积的正余量，或只对特定格图与观测窗证明终点比较。
