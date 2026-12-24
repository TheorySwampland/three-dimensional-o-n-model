# 正场下的混合二次读数

**研究推导，待复核。** 在有限球面铁磁图，任意 $N\ge3$，非负场表 $h$ 沿 $X$。$Y,W$ 为两根横轴。记 $K_{ij}=\langle Y_iY_j\rangle$，$M_i=\langle X_i\rangle$，$A_i=\langle X_i^2-Y_i^2\rangle$。则
$$
 \boxed{\begin{aligned}
   0&\le \langle X_i Y_i X_j Y_j\rangle
          \le K_{ij}^2+C K_{ij}(M_i M_j)^{2/3},\\
   \big\langle (X_i^2-W_i^2)Y_iY_j\big\rangle
          &\le C M_i^2 K_{ij}.
 \end{aligned}}                                                       \tag{1}
$$
还可在第二式用 $C A_i K_{ij}$ 代替右端。两点可以重合。以下单点分母计算和荷比较对确定半径不超过一的图也适用。

## 先走一条路

若 $K_{ij}=0$，两项均为零，此时条件于绝对值后用 $Y$ 符号即可。下设 $K_{ij}>0$。按[普通路的分母分解](projection.md#任意少量坐标记录下的矩)的同一计算，把 $Y_i,Y_j$ 两腿沿配对和普通边相连。此时直接使用全部 $N$ 个颜色。记所走步列为 $\omega$，给定它后，按剩余真空配分给各点收缩半径加权取样。若访问 $x$ 共 $v_x$ 次，半径乘子平方先验为 $\operatorname{Beta}(N/2,v_x)$，$v_x=0$ 时为一。这是因为删去这条路后，$x$ 处剩余 $b$ 对的分母修正为 $(N/2)_b/(N/2+v_x)_b$。记 $\mathbb E_\omega$ 为用 $K_{ij}$ 归一的路径和剩余半径平均，带星号为剩余图上的实际带半径读数。余图中 $X$ 场仍为 $h$，整个图仍各向同性。只用 $X,W$ 的任意多项式 $L$ 有
$$
                 \langle L Y_iY_j\rangle
                            = K_{ij}\,\mathbb E_\omega\langle L\rangle_* .
                                                                    \tag{2}
$$
可在[实场的配对路](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)中直接逐项删路验证。$L$ 没有 $Y$ 腿，所抽的这条路不会接到 $L$ 上。

由[横向二路的比较](../../../ising-to-o-n/work/uniform-phase-diagram/arm/conditional.md#结论)，
$$
       K_{ij}\mathbb E_\omega K^*_{ij}
                     =\langle W_i W_j Y_i Y_j\rangle\le K_{ij}^2 .
$$
由[场腿和横向二点的比较 (4)](virtual.md#结论)，
$$
       K_{ij}\mathbb E_\omega M_i^*
        =\langle X_iY_iY_j\rangle\le 2 M_i K_{ij}.
$$
第三种插入是 $A_i^*$。令 $z=Y+\mathrm i W$，$z_h=\sum_x h_x z_x$。则
$$
          48 K_{ij}\mathbb E_\omega A_i^*
                 =\langle z_i^3 \bar z_j\bar z_h^2\rangle.           \tag{3}
$$
确实，(2) 左侧中取 $L=X_i^2-W_i^2$，两枚 $X_i$ 彼此相连的部分与 $W_i^2$ 项抵消。各自走向 $X$ 场的部分，把两条末腿显式标在 $h$ 上即可。由此得到带三对标签的一种指定连接，三条路的出发点都在 $i$。在 (3) 右侧，三枚同号标签不可互连，也不接 $X$ 场。可选的 $3!$ 种连接权相等，每条路收缩给二，故因子为 $3!\,2^3$。

按[单侧荷的上界](../../../ising-to-o-n/work/phase-diagram/charge.md)，(3) 右边至多 $C K_{ij}M_i^2$，因 $\langle z_i\bar z_h\rangle=2M_i$。更直接地，固定三枚正腿的位置，先用非负方向导数插入 $\bar z_h^2$。由[两独立源的稳定逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)，固定严格正的正源后，负源多项式对负源坐标有非正混合对数导数。故在正源仅取 $\lambda e_i$、负源取零的点上，由连续性，
$$
  \left\langle e^{\lambda z_i}\bar z_h^2 \bar z_j\right\rangle
       \le\left\langle e^{\lambda z_i}\bar z_h^2\right\rangle
                              \left\langle e^{\lambda z_i}\bar z_j\right\rangle .
$$
这里指先在原多项式及其一次 $\bar z_h$ 导数上分别使用对数导数比较。旋转对称性给 $\langle e^{\lambda z_i}\rangle=1$。取平衡项，再把左边的三对标签按 (3) 读回，右侧的双对标签同样读回 $A_i$，即得
$$
                     \mathbb E_\omega A_i^*\le A_i\le M_i^2 .
$$

## 一次与四次插值

[圆周整数荷比较](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)给每份余图 $A_i^*\ge(M_i^*)^4$。由上面两种插入，
$$
        \mathbb E_\omega(M_i^*)^2
           \le(\mathbb E_\omega M_i^*)^{2/3}
                 (\mathbb E_\omega (M_i^*)^4)^{1/3}
           \le C M_i^{2/3} A_i^{1/3}.
$$
按[实场纵横比较](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)，
$\langle X_i X_j\rangle_*\le K^*_{ij}+M_i^* M_j^*$。用 (2)、Cauchy 及对 $j$ 的同一估计，得到更精确的
$$
      \langle X_iY_i X_jY_j\rangle
        \le K_{ij}^2+C K_{ij}(M_i M_j)^{1/3}(A_i A_j)^{1/6}.         \tag{4}
$$
用 $A_i\le M_i^2$ 即为 (1) 第一式。非负性来自给定绝对值后的两组符号。

## 斜轴的块方差

在三维偶环面和齐次 $h>0$ 下，取 $T=(X-Y)/\sqrt2$，$\beta$ 在正紧区间，$M=M_i,A=A_i$。记 $L=T^2-W^2$，立方块 $B$ 边长 $R$。固定场与 $R$ 先送体积极限，有
$$
 \boxed{\quad
  \limsup_{\Lambda}
       \operatorname{Var}\left(\frac1{|B|}\sum_{i\in B} L_i\right)
              \le C\left[\frac1{R^2}+\frac{M^{2/3} A^{1/3}}{R}\right].
        \quad}                                                       \tag{5}
$$
右端读体磁化和同点谐波。在复数轴 $X+\mathrm iY$ 上，同号二次单项式的协方差非正，按 (3) 用的同号导数比较即可。这给
$$
 \operatorname{Cov}(X_i^2-Y_i^2,X_j^2-Y_j^2)
                         \le4\langle X_iY_i X_jY_j\rangle .
$$
另外 $\langle(Y_i^2-W_i^2)(Y_j^2-W_j^2)\rangle=4\langle Y_iW_i Y_jW_j\rangle$，由横向转动对称性。把
$L=(X^2-Y^2)/2+(Y^2-W^2)-XY$ 分开取方差平方根，再用 (4) 及[横向二点的全温区上界](../../../ising-to-o-n/work/continuity/maximal.md) $K_{ij}\le C/(1+|i-j|)$，即得 (5)。也可直接在周期图用角向反射把 $K_{ij}$ 逐点上估为轴向二点，再用非零频高斯支配及常数列 $M/(hV)$，得到在正场紧区间及有界 $R$ 上一致消失的误差。
