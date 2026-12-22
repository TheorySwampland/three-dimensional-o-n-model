# 横向平方比较的有限积和式

**研究推导，待复核。** 接[大纵场方差问题](variance.md#一个有限图判据)。下文把常数一的版本化成一个非中心高斯矩关于位移 Gram 矩阵的对数曲率问题。对一般阶数只给出条件和等价表达，不宣称所需符号成立。这里的位移导数与[两键的高斯矩比较](../../continuity/permanent.md)所用主子阵不同。

## 每个圈至多换一条边

令 $\kappa=N/2$，$N\ge3$。取有限个槽 $I$、实半正定阵 $A$ 和实对称阵 $B$，定义
$$
   F_A(B)=\sum_{\pi\in\mathfrak S_I}\prod_{C\text{ 为 }\pi\text{ 的圈}}
        \left(\kappa\prod_{ij\in C}A_{ij}
           +\sum_{ij\in C}B_{ij}
                       \prod_{kl\in C,\ kl\ne ij}A_{kl}\right).
                                                                    \tag{1}
$$
在圈中按有向边计，允许一阶圈。二阶圈替换边有两个选择。若 $B_{ij}=y_i\cdot y_j/2$，$y_i\in\mathbb R^N$，则对每列独立、单列协方差为 $A$ 的中心高斯向量组 $\xi_i\in\mathbb R^N$，
$$
             F_A(B)=\mathbb E\prod_{i\in I}\tfrac12|\xi_i+y_i|^2 .
$$
确实设 $S$ 为形式对角阵。对右侧各模平方的一半先作矩母函数，得
$$
 \det(I-AS)^{-\kappa}
       \exp\!\left(\operatorname{tr}\big(B S (I-AS)^{-1}\big)\right).
$$
从对数的两项取不重槽的有向圈及有序路径，再按集合分拆取一次多线性系数，分别给出 (1) 各圈中未替换和已替换的项。用形式多项式 (1) 定义任意 $B$，实际辨认二阶方向导数时，三个实颜色已足够。

## 方向只需非负对角阵

取一个可逆的有限协方差阵 $A^0$，槽 $i$ 至原顶点的映射为 $\iota$，$A_{ij}=A^0_{\iota(i),\iota(j)}$。记将原阵的行列按槽重复为 $[\cdot]_I$，向量同理。取 $b$ 为原顶点实列。将原高斯的纵轴均值平移到 $\sqrt2 b$，按 $\prod_i(|\xi_{\iota(i)}|^2/2)$ 重权，$\xi$ 此处表示已经平移的实际变量。假设 $F_A([bb^{\mathsf T}]_I)>0$。令 $Y,Z$ 为两个未移位横轴。则对任意原点列 $u,v$，
$$
 \boxed{\quad
     \partial_{[uu^{\mathsf T}]_I}\partial_{[vv^{\mathsf T}]_I}
                 \log F_A([bb^{\mathsf T}]_I)
       =\operatorname{Cov}\left(Y_{(A^0)^{-1}u}^{\,2},
                                 Z_{(A^0)^{-1}v}^{\,2}\right).
          \quad}                                                     \tag{2}
$$
从重权测度出发再加
$\sqrt{2s}\,Y_{(A^0)^{-1}u}+\sqrt{2t}\,Z_{(A^0)^{-1}v}$。
每轴的翻号对称使对数配分在原点的 $st$ 系数为所写协方差。完成平方给出的显式指数只有 $s,t$ 一次项，位移的 Gram 阵中多出
$s[uu^{\mathsf T}]_I+t[vv^{\mathsf T}]_I$，即证。

具体地固定铁磁图 $J$、零对角，每点平方半径 $q_i>0$，纵场为 $\sqrt2 X_h$，$h\ge0$。对充分大正整数 $m$，每个顶点取 $m$ 个槽，置
$$
  P_m=\operatorname{diag}(2m/q_i),\qquad
  A^0=(P_m-J)^{-1},\quad b=P_m^{-1}h,\quad
  D=[P_m^{-1}\operatorname{diag}(w)P_m^{-1}]_I,\quad w\ge0 .
$$
则[两横轴平方和](cloud.md#含场的试验)在原球面图上的协方差满足
$$
 \boxed{\qquad
   \operatorname{Cov}_h(A_{\rm spin},B_{\rm spin})
       =\lim_{m\to\infty}\partial_D^2\log F_A([bb^{\mathsf T}]_I).
          \qquad}                                                     \tag{3}
$$
注意 $D$ 是把**原顶点上的对角阵**重复，非同顶点两槽的方向为零。用 (2)，$w_i$ 对应的横向线性读数在第 $i$ 点为
$Y_i-\sum_j J_{ji}Y_j q_i/(2m)$，另一轴同样。完成纵向平方给物理场 $\sqrt2 X_{h-JP_m^{-1}h}$。在保留非对角 $J$ 与该场为重权时，各点模平方的独立参考律是 $\operatorname{Gamma}(m+N/2,\,m/q_i)$，第二参数为率。故半径平方趋于 $q$，任意固定次数多项式与这些二次、一次指数同时一致可积，因固定图的有限系数可以用各点平方和的常数倍吸收。得到 (3)。这一步通过近似调整场和读数，让位移曲率只需一个按顶点分组的方向。

所以若沿这些矩阵有 $\limsup_m\partial_D^2\log F_A([bb^{\mathsf T}]_I)\le0$，则[同一闭圈比较 (3)](cloud.md#闭圈二访的规范)成立。若只在临界点应用，允许误差为同一闭圈二访的常数倍。该归约不要求对两个不同方向的混合偏导有符号。

## 在置换律上计算

若 $A$ 每项严格正、$b\ge0$，按 (1) 的各置换权归一，记
$$
        R_C=\frac{\sum_{ij\in C}D_{ij}/A_{ij}}
                     {\kappa+\sum_{ij\in C}B_{ij}/A_{ij}},
                  \qquad B=[bb^{\mathsf T}]_I .
$$
条件于置换时，每个圈因子沿 $B+tD$ 只有一次，故
$$
       \partial_D^2\log F_A(B)
           =\operatorname{Var}\bigg(\sum_C R_C\bigg)
                       -\mathbb E\sum_C R_C^2 .                     \tag{4}
$$
非连通图可先加小正边。这里的圈是有限置换的圈，和[球面图的闭圈](cloud.md#闭圈二访的规范)无须逐条对应。

例如两个槽时 $x_i=\kappa A_{ii}+b_i^2$，
$$
        F=x_1x_2+\kappa A_{12}^2+2A_{12}b_1 b_2\le2x_1x_2.
$$
最后一步因 $A_{12}^2\le A_{11}A_{22}$ 和 $\kappa\ge1$。当 $A,B,D$ 逐项非负时，
$F'\ge D_{11}x_2+D_{22}x_1,\ F''=2D_{11}D_{22}$，于是 $(F')^2\ge FF''$。该检验只说明最低非平凡阶数的符号，并不足以传到重复槽极限。
