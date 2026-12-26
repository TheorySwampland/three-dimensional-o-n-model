# 多个共同方向上的同时删步

**研究推导，待复核。** 用[矩阵加权方差](../continuation/ising/gram.md#一个矩阵加权的方差界)处理几列可以重叠的新增作用。对真空全部保留，只在开路上禁用这些步。对[单一方向](../fock/arm.md)的零场端点，这里给出多方向版本，以及在维数有余量时的一份定量节省。

## 有限图

取整数 $N\ge3$，若干互不连边的有限铁磁图 $D_j$，零场单位球面。在每个 $D_j$ 中给一列非负权 $u_j$，用零延拓。另取 $v_j\in\mathbb R^k$，各对内积非负，$1\le k\le N-1$。用 $U=\sum_j u_j v_j^\top$，$A=UU^\top$，在原作用上加
$$
          \sum_{i,l} A_{il} s_i\cdot s_l .
$$
和按有序对，允许自步。写 $X_i=\sqrt2s_i^1$，$V=\mathbb E XX^\top$ 用新增以后的图。普通桥用 $V$ 单位，每一步在底图部分付原边强的一半，新步付 $A_{il}$。用 $K$ 表只保留**没有新步**的开路核。包括新自步也不准用，但开路扣去实际时间后计算配分比时分子分母都保留完整新增作用。换言之，使用[共同方向的真空约定](../fock/arm.md#有限图和桥)。

有实对称矩阵序
$$
           \boxed{\qquad K\succeq (V^{-1}+A)^{-1}. \qquad}           \tag{1}
$$
块数和每块点数均不限，$v_j$ 可以任意重复。当每块只有一个点，允许任意这些点上的 $U$，只需其行向量两两内积非负。

## 共同报告

给出 $k$ 行 $N$ 列实矩阵 $Y$，以独立标准高斯为参考，和旧图自旋一起乘
$$
      \exp\left(\sqrt2\sum_j (v_j^\top Y)\cdot s_{u_j}\right)
$$
并归一。自旋边缘正是所取新增图，且 $Y^1$ 即第一列在给定自旋后是 $U^\top X$ 加独立标准噪声。因此对于任意实 $f$，
$$
         f^\top (V^{-1}+A)^{-1}f
            =\min_b \mathbb E (X_f-b^\top Y^1)^2 .                  \tag{2}
$$
给定 $Y$ 后各块条件独立。置
$$
     Q=YY^\top/2,\qquad x_j=v_j^\top Q v_j,\qquad
     P_j(x,h)=\mathbb E_j^0\exp(x z_{u_j}+\bar z_{u_j}+h z_{f_j}),
$$
其中 $f_j$ 是 $f$ 在 $D_j$ 上的限制，$z=s^1+\mathrm i s^2$，期望只用第 $j$ 块的底图。在 $x=x_j,h=0$ 处记
$$
      r_j=\partial_h\log P_j,\qquad a_j=-\partial_x^2\log P_j,\qquad
      d_j=-\partial_h^2\log P_j,\qquad r'_j=\partial_x\partial_h\log P_j .
$$
由[单侧的有号变化](../continuation/ising/rank.md#带符号的内部方向)，
$$
         a_j,d_j\ge0,\qquad (r'_j)^2\le a_j d_j .
$$
若 $v_j$ 或 $u_j$ 为零，可将该块单独拿掉，(1) 在该块是等号。

令 $K_j^\circ(f_j,f_j)$ 为这份条件图中两根 $\sqrt2 s^1$ 端直接接通的质量，路径不接场腿。按[实场配对](../../continuity/real-wick.md#被标记的一条路)有
$$
 \begin{aligned}
   \mathbb E[X_{f_j}\mid Y]&=r_j v_j^\top Y^1,\\
   \operatorname{Var}(X_{f_j}\mid Y)
         &= K_j^\circ(f_j,f_j)-d_j(v_j^\top Y^1)^2,\\
   \sum_j\mathbb E K_j^\circ(f_j,f_j)&=K(f,f).
 \end{aligned}                                                       \tag{3}
$$
确实，每条场至场的链只用场向量的平方 $4x_j$，与两荷源 $x_j z+\bar z$ 的系数向量平方相同。测试腿到场腿的内积在两荷源中是二，在实场中是 $2v_j^\top Y^1$。两根荷测试腿彼此相接则内积为零，所以实场二阶矩还要加上直接项。减去均值平方得到第二行。对直接项按 $Y$ 平均，条件配分分母抵消，未读部分的场在实际半径上恢复为全部新增作用，直达步只在底图中，得到第三行。

记 $m(Q)=\sum_j r_j v_j$。给定 $Q$ 有 $\mathbb E[Y^1(Y^1)^\top\mid Q]=2Q/N$，因报告的边缘相对于高斯的密度正比于 $\prod_j P_j(x_j,0)$。由 (2)–(3)，
$$
   K(f,f)- f^\top(V^{-1}+A)^{-1}f
    =\frac2N\left(\mathbb E\sum_j d_j x_j
        -\min_b\mathbb E\,|m(Q)-b|_Q^2\right),\qquad |v|_Q^2=v^\top Qv .
                                                                     \tag{4}
$$
这一步不需要 $k<N$。

## Gram 矩阵与节省

在 $k\le N-1$ 时，$Q$ 在正定锥上的密度为
$$
        e^{-L(Q)}=\mathrm{const}\,
           e^{-\operatorname{tr} Q}\det(Q)^\nu\prod_j P_j(x_j,0),
                \qquad \nu=(N-k-1)/2\ge0 .
$$
这是实高斯 Gram 密度，也可逐行积分，前 $l$ 行张成空间内的坐标变成内积付前一主子式的负二分之一次幂，余下平方长度给 Schur 补的 $(N-l-2)/2$ 次幂，逐层相消。对实对称方向 $D$，
$$
       L''(Q)[D,D]=\nu\|Q^{-1/2}D Q^{-1/2}\|_{\rm HS}^2
                       +\sum_j a_j(v_j^\top D v_j)^2 .
$$
把 $Q$ 的线性坐标取为迹内积下的正交坐标，令 $B$ 的第 $j$ 行是线性型 $\sqrt{a_j}v_j^\top D v_j$。由 Cauchy，
$$
       \|BD\|^2\le T(Q)\|Q^{-1/2}D Q^{-1/2}\|_{\rm HS}^2,\qquad
       T(Q)=\sum_j a_j x_j^2 .
$$
因而对于 $H_L=L''+\epsilon I$，$\epsilon>0$，有
$$
       B H_L^{-1} B^\top \preceq\frac{T}{T+\nu}\,I ,
$$
$T=0$ 时右边取零。将 $Q^{1/2}m'$ 写成 $C B$，第 $j$ 列 $C_j=Q^{1/2}v_j r'_j/\sqrt{a_j}$，$a_j=0$ 时填零。于是
$$
    \operatorname{tr}(Q m'H_L^{-1}(m')^\top)
           \le \frac{T}{T+\nu}\sum_j d_j x_j .
$$

用[矩阵加权方差式 (2)](../continuation/ising/gram.md#一个矩阵加权的方差界)，在正定锥内光滑凸紧子域上先加 $\epsilon\operatorname{tr}(Q^2)/2$ 到 $L$。取 $\epsilon\downarrow0$，再以 $\operatorname{tr}Q+\operatorname{tr}Q^{-1}$ 的子水平穷竭。各项均可取极限，最优列由正定的 $\mathbb E Q$ 与 $\mathbb E Qm$ 给出，$P_j$ 的所用导数由有限图的场展开以 $C e^{C\sqrt{x_j}}$ 控制（在 $x_j\le1$ 用整函数性），分母 $P_j(x_j,0)\ge1$。故
$$
      \min_b\mathbb E |m-b|_Q^2
             \le \mathbb E\left[\frac{T}{T+\nu}\sum_j d_j x_j\right].
$$
这与 (4) 给出 (1)。当 $N\ge k+2$ 时还有
$$
  \boxed{\quad
   K(f,f)- f^\top(V^{-1}+A)^{-1}f
        \ge \frac2N\mathbb E\left[\frac{\nu}{T+\nu}\sum_j d_j x_j\right].
        \quad}                                                      \tag{5}
$$

这里新增作用的不同方向可以同时包含同一块，但每块上必须只读同一根 $s_{u_j}$。一般镜面用逐边实报告时这两项限制都不满足。特别是 $k>N$ 时 (4) 的 $Q$ 集中在奇异矩阵上，不能直接对其作上述凸域方差估计。
