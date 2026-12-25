# 锁定一块后沿真实图求径向导数

**有限图推导，待复核。** 有限零场铁磁球面，$N=3,4$，正边强 $J_{ij}$ 在固定正紧区间，度数有界。平方半径 $0<q_i\le1$，自旋为 $\sqrt{q_i}$ 乘单位方向。各取一根不同实轴 $X,Y,Z$，这里都含实际半径且不乘 $\sqrt2$。写
$$
    z=Y+\mathrm i Z,\quad V_q(i,W)=\langle z_i\bar z_W\rangle_q,
          \qquad B_i^q(j,W)=\tfrac12
                      \langle z_i^2\bar z_j\bar z_W\rangle_q .
$$
下标为非负权 $W$ 时按该权线性求和。

## 结论

令 $D$ 为任意顶点集，$U$ 为补集，$E\subset U$ 为 $D$ 的外邻。$W$ 支在 $U$ 中。定义
$$
      h_j=\sum_{u\in D} J_{uj}\quad(j\in U),\qquad
      m_D(q,W)=\langle X_W\rangle_{U,h},\qquad
      \langle\cdot\rangle_{U,h}
          =\frac{\langle\cdot\, e^{X_h}\rangle_{U,q}}
                      {\langle e^{X_h}\rangle_{U,q}} .
$$
这里锁定 $D$ 的自旋为第一轴单位向量，外部仍按 $q$。故 $m_D$ 不依赖 $D$ 内的任何半径和内部边。对另一张图 $q'$，允许在 $D$ 以内任改半径和内部边，仍有 $0<q'_i\le1$。对 $y\in D$，有
$$
 \boxed{\quad
        V_{q'}(y,W)
          \le 2\sqrt{q'_y}\, m_D(q,W)
          \le \sqrt{q'_y}\sum_{j\in E}h_j V_q(j,W).
       \quad}                                                       \tag{1}
$$
对 $i\in U$，若 $W_i=0$，则有
$$
 \boxed{\quad
       |\partial_{q_i}m_D(q,W)|
           \le \frac C{q_i^2}\sum_{j\in E}h_j B_i^q(j,W).
       \quad}                                                       \tag{2}
$$
右侧均使用给定的整张图 $q$，包括 $D$ 内部。不计 $D$ 的点数、形状、内部行程或剩余量下界。特别允许 $i$ 本身是外邻。若 $W_i>0$，只须在右端另加 $W_i/(2\sqrt{q_i})$。

因此沿从 $w$ 到 $W$ 的普通桥，若 $D$ 已选定，$q_t$ 是当前已读时间的实际余图，$I_t$ 为活动点，则在读到 $W$ 支撑以前有逐路径上界
$$
    V_{q_\tau}(y,W)
       \le \sum_{j\in E} h_j\left[
           V_{\mathbf1}(j,W)+
             C\int_0^\tau \frac{\mathbf1_{\{I_t\notin D\}}}
                                      {q_t(I_t)^2}
                            B_{I_t}^{q_t}(j,W)\,dt\right].           \tag{3}
$$
这里 $y\in D$，$D,y,\tau$ 可读完后再定。证明只需逐停留积分，跃步不改 $q_t$。若在出发前已改过图，应把 $\mathbf1$ 换成该初图。

## 两块与正向锁定

对任一同轴场 $a\ge0$，把 $X$ 与 $Y$ 放在不同块。两块分别至多二维。给定振幅的角度正关联及振幅 FKG 给出
[有序测试](../../center-plane/twoblock.md#两个有序测试)。同一块的角度余弦非负组合乘上本块半径的非负幂，任意两份这类读数的协方差非负。不同块的两份协方差非正。特别是 $X$ 坐标的任意非负系数单项式和，均值随 $a$ 逐点不减。用 $Y,Z$ 两轴作一整块时，另一块含 $X$，横向平面中非负系数的角度余弦组合均值随 $a$ 不增。

对 $q'$ 图在 $D$ 沿 $X$ 加场至无穷，$2\langle X_y X_W\rangle$ 不降，极限为 $2\sqrt{q'_y}\langle X_W\rangle_{U,h(q')}$，其中
$$
                   h_j(p)=\sum_{u\in D}J_{uj}\sqrt{p_u}\le h_j .
$$
由单调性得 (1) 首式。再在 $U$ 由共同转动得到 $m_D=\langle Y_W Y_h\rangle_{U,h}$。在右侧只将背景场从 $h$ 降为 $h(q)$，保留读数 $Y_h$ 中的权 $h$，横向读数不减。后者是在完整 $q$ 图上于 $D$ 加实场至无穷的值，故还可从无穷降至零，得到 (1) 末式。用同一论证，任一横向平面电荷余弦乘实际半径在 $U,h$ 的均值都不超过全图零场值。

## 带场纵向导数

先在任一有限铁磁球面图上用非负纵场 $a$，场约定为 $X_a$，本节省略背景下标。令
$$
       T_{ik}=\langle Y_W(Y_i X_k+X_iY_k)\rangle .
$$
对 $Y_W X_i X_k$ 和 $Y_W Y_i Y_k$ 作共同转动 $\dot X=Y,\dot Y=-X$。结合 $\langle X_W\rangle=\langle Y_W Y_a\rangle$ 及两块比较，有
$$
 \begin{aligned}
  0\le \operatorname{Cov}(X_W,X_iX_k)
       &= T_{ik}+\operatorname{Cov}(Y_WY_a,X_iX_k)\le T_{ik},\\
  0\ge \operatorname{Cov}(X_W,Y_iY_k)
       &=-T_{ik}+\operatorname{Cov}(Y_WY_a,Y_iY_k)\ge-T_{ik}.
 \end{aligned}
$$
场下各横轴等价，故点积协方差绝对值至多 $N T_{ik}$。同样转动 $Y_W X_i$ 得
$$
        0\le\operatorname{Cov}(X_W,X_i)
             =\langle Y_WY_i\rangle+
                       \operatorname{Cov}(Y_WY_a,X_i)
             \le\langle Y_WY_i\rangle .
$$

现在要求 $a$ 逐点有一致上界。对正边 $ik$，用[实标签移动](../slow/variation.md#径向导数)把 $T_{ik}$ 的 $k$ 位置移到 $i$，得到
$$
             T_{ik}\lesssim q_i^{-1}\langle Y_WY_iX_i\rangle .
$$
具体地，给定各坐标绝对值，在移位轴上对符号用带正场 Ising 的 Griffiths，移动后符号矩至少是原符号矩乘 $\tanh(J_{ik}|S_i||S_k|)$，其中 $S$ 是要移动的实坐标。再把显式振幅 $|S_k|$ 换成 $|S_i|$，得到因子 $c|S_i|^2$。按坐标幂展开，给定各次数后 $|S_i|^2$ 平均至少为 $q_i/(N+d_i)$。
$d_i$ 含边次数、场次数和固定标签次数，在非负展开下一阶矩有界。确实给定绝对值和各边、各点各轴次数的奇偶后，每项是有界参数的 Poisson 数条件于指定奇偶。对 $1/(N+d_i)$ 用 Jensen 即得。

最后只转动 $X,Z$ 平面，对 $Y_WY_i Z_i$ 作一次微分，得到精确等式
$$
         \langle Y_WY_i X_i\rangle
               =\langle Y_WY_i Z_i Z_a\rangle .                     \tag{4}
$$

## 还原整图

在 $U$ 上置 $a=h$ 并对 $q_i$ 微分，$S$ 在此表示实际自旋向量，
$$
     \partial_{q_i}m_D
       =\frac{W_i}{2q_i}\langle X_i\rangle+
         \frac1{2q_i}\left[
          h_i\operatorname{Cov}(X_W,X_i)
          +\sum_{k\in U} J_{ik}
                       \operatorname{Cov}(X_W,S_i\cdot S_k)\right] .
$$
场 $h$ 的各项一致有界。内部边项用上述带场导数界及 (4)。由横向平面的旋转对称，
$$
               \langle Y_WY_i Z_i Z_j\rangle_{U,h}
                 =\tfrac18\langle z_i^2\bar z_W\bar z_j\rangle_{U,h}
                 \le \tfrac14 B_i^q(j,W).
$$
第一式可将 $Y_W Z_j$ 对称化，再把 $Y_i Z_i$ 及对称化后的乘积写成二荷的虚部。第二步正是 (1) 所用的两次降场。

场导数项只在 $i\in E$ 出现，其协方差同理至多为 $V_q(i,W)/2$。在零场整图上转动不变性及定长给
$$
                    B_i^q(i,W)=\frac{2q_i}{N+2} V_q(i,W).
$$
因此场项包括在 (2) 中，显式磁腿的微分至多为 $W_i/(2\sqrt{q_i})$，证毕。

(3) 消除了 $D$ 内的全部径向变动，但无论 $D$ 内是否改过图，外邻 $E$ 的求和都须保留。对随机首达点选择 $D$ 时还需控制真实路径上这些外邻的代价，不能先把 $B_i^{q_t}$ 换成初图量。
