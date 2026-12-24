# 只删一条盒内前缀的精确比较

**研究推导，待复核。** 采用[完整盒缝的新增普通桥](../plateau/glean.md)的有限零场铁磁球面，固定有限 $N\ge2$。取连通内盒 $\Lambda$，$P,Q$ 为盒内格点概率，$U$ 是盒外的非负端窗。$z=s^1+\mathrm i s^2$。以下比较不要求一访时间或磁振幅有下界。

## 从实际时间定义的密度

给定平面以外的自旋 $u$ 后写 $a_i=1-|u_i|^2$，按平方半径 $a$ 的圆周律和[完整盒缝记录](../plateau/glean.md#平面半径与完整记录)，读两条指定桥及缝记录 $\lambda$。以 $\Pi_{P,Q}$ 表第一条从 $Q$ 到 $U$、第二条从 $P$ 到 $U$ 的未归一测度，只取一个端点双射。于是 $\lambda$ 边缘为
$$
                  \tfrac12 A_\lambda(P,Q)B_\lambda(U,U)\,d\omega .
$$
在 $\Pi_{P,P}$ 中，$x_t$ 是第一条沿 $P\to U$ 方向读取的当前格点，$\tau$ 为首次走出 $\Lambda$ 的时刻。在 $0<t<\tau$ 处，写
$$
                  b(t)=a-T^{(1)}_{[t,\mathrm{末}]}-T^{(2)} .
$$
$T$ 是实际停留时间表。因此 $b(t)$ 只扣第一条的后段和第二条的全程；在跨过切口的同一次停留中只扣较晚的一段。给平方半径 $b$，以 $V_b^\Lambda(P,x)$ 表自由盒圆周图的二点，含两根实际半径。定义
$$
                  \mathcal A_Q=
                     \int_0^\tau
                             \frac{Q(x_t)}{V_{b(t)}^\Lambda(P,x_t)}
                                                     \,dt .
$$
在有限连通正边盒和非零根下，所用分母几乎处处为正。则
$$
        \boxed{\qquad
           \int h(\lambda)\mathcal A_Q\,d\Pi_{P,P}
                           \le \int h(\lambda)\,d\Pi_{P,Q}
                                  \qquad(h\ge0).
                \qquad}                                             \tag{1}
$$
分母也可换为全图圆周二点，因 Ginibre 增边使之更大。这里保留的是给定 $u$ 的二点，不将它改成给定原球面路径、再对横向振幅积分后的二点。

按[实际时间切口 (4)–(5)](../traceaxis/active.md#普通链的绝对时间)拆开 $t$ 所在的一次停留。两份时间坐标的 Jacobian 为一，且第一条的两段连同第二条的全部使用时间相加不变，不损失终端停留。保留第一条的后段 $x\to U$ 和第二条，从 $P\to x$ 的前段就是同一余图上新增的一条不出盒桥。两份权 $Q(x)$ 和旧起点权 $P$ 分别给新的第一条起点和新增桥的起点。两段接合处都取实际时间，没有额外格步。因被删段不经过缝，全部有向缝数及横场也不变。由此若记 $D_\lambda(P,x)$ 为[给定剩余两条及缝记录新增这条桥的条件质量](../plateau/glean.md#新增普通桥的条件质量)，有
$$
       \int h(\lambda)\mathcal A_Q\,d\Pi_{P,P}
          =\int h(\lambda)
                  \frac{D_\lambda(P,x)}{V_b^\Lambda(P,x)}
                                           \,d\Pi_{P,Q},
$$
右侧 $x$ 为第一条的起点，$b$ 扣掉所保留的两条。$D_\lambda(P,x)$ 的记号省略了对 $u$ 及这两条的依赖。逐份应用该文 (1)，得到所求不等式。分母换成 $D_\lambda(P,x)$ 时在正分母的记录上是等式。

## 内盒尾部的充分条件

对 $K\ge1$，由 (1) 及两种双射给出
$$
 \boxed{\quad
        e_K(P,Q;r)
         =\int(A(P,P)-K A(P,Q))_+ B(U,U)\,d\omega
             \le 2\int(1-K\mathcal A_Q)_+\,d\Pi_{P,P}.
       \quad}                                                       \tag{2}
$$
这里 $U=v_r$ 时采用[多尺度参考窗](move.md#允许随段长放大的比较系数)的记号。只需对 $0\le h\le1$ 在 (1) 中取差再取上确界。因为 $\mathcal A_Q$ 对 $Q$ 线性，任意非负概率混合 $Q=\sum_i \alpha_i q_i$ 可在 (2) 中直接使用一条桥上的同一份时间表和同一份 $b(t)$。

例如若能取[多尺度条件 (4)](move.md#允许随段长放大的比较系数)中的 $Q,K$，使
$$
                \Pi_{P,P}\!\left\{\sum_i\alpha_i\mathcal A_{q_i}
                                           <1/K\right\}
                                    \lesssim L_*^{-3},               \tag{3}
$$
则满足该条件的剩余一项。热力学极限应用时只需对有限偶周期逼近取 (2) 右侧的上极限，因左侧可按[盒缝记录](../arrival/weight.md#测度及热力学极限)逐份取限再用 Fatou。无需先在全格构造 $\mathcal A_Q$ 本身。

## 改用一阶时间和大响应截断

设 $q$ 是其中任一概率窗，$c>0$，写
$$
       L_q=\int_0^\tau q(x_t)\,dt,\qquad
       Z_q(c)=\int_0^\tau q(x_t)
                     \mathbf1_{\{V_{b(t)}^\Lambda(P,x_t)>c\}}\,dt .
$$
则 $\mathcal A_q\ge (L_q-Z_q(c))/c$，且
$$
       \int Z_q(c)\,d\Pi_{P,P}
             \le\int V_b^\Lambda(P,x)
                   \mathbf1_{\{V_b^\Lambda(P,x)>c\}}\,d\Pi_{P,q}.
                                                                    \tag{4}
$$
仍是同一切口后将条件新增桥的质量上控。若对某一组 $c_i$ 在 $\Pi_{P,P}$ 下同时有 $\sum_i\alpha_i L_{q_i}/c_i\ge2/K$，以及 $\sum_i\alpha_i Z_{q_i}(c_i)/c_i\le1/K$，则排除了 (3) 的坏事件。当前缺口是 (3) 的下尾，或这一替代判据所需的实际停留时间下界及 (4) 的一致尾部。仅有未带切口的剩余二点均值上界还不能推出 (4) 在放大阈值下有定量衰减。
