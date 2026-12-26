# 三、四分量的两条同窗桥与确定权的远距响应

研究推导，待复核。三维最近邻零场，$N=3,4$，$m_*(\beta)=0$。用[未改场的初始表](origin.md)及[高水平集合](marked.md#局部磁窗中的高水平集合)。设 $R\to\infty$，
$$
             X_R\le R^{9/8+o(1)},\qquad d_b\ge R^{-o(1)}.            \tag{1}
$$
固定半径后仍在充分大的偶周期盒上测量。写 $z=X+\mathrm iY$，帽号为给定平面平方半径表 $a$ 后的**零场**条件均值，$\lambda_0$ 为表的原律。记
$$
       L_i=\widehat{z_i\bar z_b},\qquad
       H_i=\widehat{z_i^2\bar z_b^2},\qquad K_a(i,j)=\widehat{z_i^2\bar z_j^2}.
$$
则有 $I=Q_{R^{1+o(1)}}$，$\mathcal P$ 为 $I$ 内距离大于 $R^{1-o(1)}$ 的有序点对，满足
$$
 \boxed{\begin{aligned}
       \sum_{i\in I}\lambda_0(H_i^2)&\ge R^{3/8-o(1)},\\
       R^{-15/8}\sum_{(i,j)\in\mathcal P}
                         \lambda_0\big(K_a(i,j)L_i L_j\big)
                                        &\ge R^{-o(1)}.
       \end{aligned}}                                                \tag{2}
$$
第一行除以四即给定同表后两条独立未归一普通复角桥 $b\to b$ 的公共占用 $\sum_{i\in I}T_i(P)T_i(Q)$，再对初始表的平均，由[普通桥的一访 (5)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)得到。$T_i$ 是实际停留时间。第二行是[远距响应](../../../ising-to-o-n/work/non-gaussianity/fock/level.md#饱和条件)中的确定权下界，容许距离和窗尺度相差任意小幂。在该页条件外不主张有它的上界。若[实窗 (1)](window.md)的常数固定，则 $I$ 可用固定倍盒，间距可取固定倍 $R$。

## 去掉正交补标记

取 $u=R^{-3/16},\ M=u^5$。[两块格条件](../disorder/charge.md#两个平面比较)适用，因为余块只是一维符号或二维圆周。关于 $a$ 逐点增大，$x_i(a)$ 和 $L_a(i,j)$ 不减，故 $E_i,E_{ij}$ 都是递增事件。正交补的 $k_i$ 及 $\widehat{Z_l Z_j Z_b^2}$ 均不增，一维由 Griffiths，二维由展开成各个符号的角荷并用 Ginibre，外端长度也同向。因此在[实际接回的两项 (3)](marked.md#局部磁窗中的高水平集合)的零场版中，可以在第一项分开 $W_i$ 与事件，在第二项先将 $D_{lj}$ 放大到全部四点，再分开。

在 $I$ 及其邻点，$\lambda_0 k_l=T_0(l,b)\le R^{o(1)}M$。距离不小于 $R^{1-o(1)}$ 时，
$$
                 \pi(Z_l Z_j Z_b^2)\le R^{o(1)} M^2 .
$$
确实三种实配对各可由平衡的两正两负标签的复角读数上估，按[逐项配对](../../../ising-to-o-n/work/phase-diagram/wick.md)得到
$C[T_0(l,j)T_0(b,b)+T_0(l,b)T_0(j,b)]$。远距二点用[轴值与盒平均](../../../ising-to-o-n/work/large-charge/tensorhardy.md)及固定尺度盒和，缩小到 $R^{1-o(1)}$ 只多付 $R^{o(1)}$。$b_i\lesssim R^{o(1)}M$，故
$$
       \sum_{i\in I}\lambda_0(E_i)\ge u^{-10} R^{-o(1)},\qquad
       \sum_{(i,j)\in\mathcal P}\lambda_0(E_{ij})
                                 \ge u^{-20} R^{-o(1)}.             \tag{3}
$$
这里按[局部磁窗的传极限](finite.md)可把 $\pi$ 的上界用于各个固定 $R$ 充分大的周期盒。

## 同一张角表上的高荷

给定 $a$，在圆周图上重新加 $t X_b$ 场。令 $c_{i,k}(t)$ 为此时的 $z_i^k$ 期望。由[同号角导数](../disorder/average.md#角模型的局部导数)，$c_{i,k}(t)/t^k$ 对正 $t$ 不增，故
$$
        L_i/2\ge x_i(a),\qquad H_i/8\ge c_{i,2}(1)\ge x_i(a)^4.
$$
最后一步用[整数荷的二次幂下界](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)，乘回半径只会放宽不等式。同理 $K_a(i,j)\ge L_a(i,j)^4$。于是在 $E_i$ 上 $H_i^2\ge u^8 R^{-o(1)}$，在 $E_{ij}$ 上 $K_a(i,j)L_i L_j\ge u^{10} R^{-o(1)}$。与 (3) 合并，$u^{-2}=R^{3/8}$，$u^{10}=R^{-15/8}$，这就证明 (2)。

这个推论只用实际角图的单调性和两个实配对权的还原。对更高分量，[正交补标记 (3)](marked.md#局部磁窗中的高水平集合)仍然保留，尚未分开权与事件。
