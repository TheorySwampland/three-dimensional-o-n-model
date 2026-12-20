# 在正交实轴上隔出一段场

考虑[单个裸端](relay.md)的 $A_t$，沿柱依次为负端 $L$、近带 $U$ 和远带 $V$。截面积 $S\asymp n^2$，$D=S/n$。在 $U$ 内选一段 $I$，在其两侧还留有与 $n$ 同阶的宽度。另选一段 $J$，严格位于 $I$ 和 $V$ 之间，宽度、距两侧的距离都与 $n$ 同阶。令 $N\ge4$，除 $z=T+\mathrm i Z$ 所在平面外取两根实正交轴 $X,Y$，记
$$
      P_h(t)=P(A_t+hX_J),\qquad X_J=\sum_{x\in J}X_x ,
                            \quad h\ge0 .
$$
这里 $A_t$ 的指数中只有 $a\bar z_L+z_U+t z_V$ 三种荷源。下文给出只用**真实剩余球面模型**横向核的上界。该核是在条件半径下计算，不能直接以原球面图的无条件二点取代。

## 角变量与剩余分量

以 $\rho_i=|z_i|$ 为条件，令 $\nu_{t,h}$ 为全图积分给出的半径边缘概率。确实给定半径，平面角积分为非负荷源的圆周配分，严格正。另外 $N-2$ 维相互作用也是实权，这两张条件图独立。写
$$
 m_i(\rho,t)=\langle z_i\mid\rho\rangle_{t,h},\qquad
 K^\rho_h(j,V)=\langle Y_jY_V\mid\rho\rangle_{t,h}.
$$
第一个读数与 $h$ 无关，第二个与 $t$ 无关。$K^\rho_h$ 的自旋长度为 $\sqrt{1-\rho_i^2}$，$m_i$ 的长度为 $\rho_i$。不再另外乘这些半径。两个读数均非负，前者由角展开，后者由在给定绝对值后 $Y$ 的符号仍为无场铁磁 Ising。

令 $f$ 在 $L$ 一侧为零，在 $V$ 一侧为一，只在 $I$ 内逐层线性上升。则
$$
 \boxed{\qquad
 P_h'(t)=
    \sum_{i,j}\beta(f_j-f_i)\,
           \mathbb E_{\nu_{t,h}}\big[m_i(\rho,t) K^\rho_h(j,V)\big].
 \qquad}                                                           \tag{1}
$$
求和遍历每条最近邻边的两种定向。由[复线性转动](../null.md#单侧转动)，令 $D_i Y_i=z_i,D_i z_i=0,D_i\bar z_i=-2Y_i$，其它轴不动。对 $\sum_i f_iD_i$ 在测试函数 $Y_V$ 上分部。源项的导数全为零，特别是 $X_J$ 始终不动。边项的导数是 $\sum_{ij}\beta(f_i-f_j)z_iY_j$。条件化即得 (1)。这种插入只保留一根自由实轴，因此不需要在 $V$ 上给另一复平面加源，也没有后一种源使反号读数上升的问题。

## 总量与压力

一致于半径表和 $0\le t\le1$，
$$
                       \sum_{i\in I} m_i(\rho,t)\le C D\log(2n).
                                                                     \tag{2}
$$
为此保留 $I$ 左侧的一段 $U_0\subset U$，厚度及到 $I$ 的距离均与 $n$ 同阶。将 $U_0\cup I$ 外的所有正源移去。由[同号比较](../../center-plane/charge.md#全图的二阶符号)，各 $m_i$ 只增不减。在条件圆周图上对近带 $U_0$、远带 $I$ 用[转接不等式 (1)](relay.md#单个裸端的远带荷数与辅助图)，远带强度为一，便得 (2)。

记 $E_I$ 为 $I$ 中从左层到右层的纵边，每边只取这一个方向。设 $d\asymp n$ 是 $I$ 内截面数。任取 $h\ge0$，
$$
 \begin{split}
   P_0(1)-P_0(0)
    &\le P_h(0)-P_0(0)
       +\frac{\beta}{d}\int_0^1
          \mathbb E_{\nu_{t,h}}\sum_{(i,j)\in E_I}
                         m_i(\rho,t) K^\rho_h(j,V)\,dt ,\\
   0&\le P_h(0)-P_0(0)\le h|J| .                                   \tag{3}
 \end{split}
$$
确实在 $t=0,1$ 时，按零实场图的真实剩余坐标积分，$\mathbb E e^{hX_J}\ge1$，又不超过 $e^{h|J|}$。使用 $P_0(1)\le P_h(1)$，对 (1) 积分并丢掉负向边即可。在 (3) 第二行还可保留
$$
            P_h(0)-P_0(0)=\int_0^h
                   \mathbb E_{\nu_{0,u}}\langle X_J\mid\rho\rangle_u\,du .
$$

## 尚需的估计

若 $n^2h=o(\log n)$，又有
$$
 \int_0^1
    \mathbb E_{\nu_{t,h}}
        \sum_{(i,j)\in E_I}m_i(\rho,t) K^\rho_h(j,V)\,dt
                          =o(nD\log n),                              \tag{4}
$$
则 $P_0(1)-P_0(0)=o(D\log n)$。由 (2) 可知，(4) 只须 $K^\rho_h(j,V)=o(n)$ 在这个带权平均的意义下成立。例如
$$
       \int_0^1\mathbb E_{\nu_{t,h}}
                 \max_{j\in I}K^\rho_h(j,V)\,dt=o(n)
$$
是更强的充分条件。实际使用时还可保留 (1) 的两种方向相消。本文未证明 (4)，也未要求每张条件图处在原模型的同一相。
