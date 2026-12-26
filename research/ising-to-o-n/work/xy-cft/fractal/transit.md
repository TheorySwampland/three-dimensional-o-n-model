# 不带时间标记的普通桥穿过厚壳

**原格推导，待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)和[标准柱曲率界 H](../../os/vector/twist.md)。由[真二荷指数](../endpoint/coincidence.md)，
$$
         \Gamma_s=s^3\sqrt{\langle z_0^2\bar z_{s e_1}^2\rangle_\infty}
                   =s^{\tau+o(1)},\qquad \tau=3-D_2>3/2 .
$$
单份普通桥的起止点都可在所计区域外。不要求先在中间选取访问点，也不对穿越路附加任何取样权。

## 结论

在有限自由子图上允许逐边删弱和平方振幅 $0\le q_i\le1$，作用与读数按[保护估计](protect.md)取振幅。要求在厚壳
$$
                   A=Q_{4R}\setminus Q_R
$$
内保留全部顶点、内部格边和单位振幅，$R$ 为正整数。$x\in Q_R$，$y\notin Q_{4R}$。用 $\mu_{xy}$ 表总质量为当前复二点的普通桥，$T_E$ 为这条桥在 $E$ 内的实际时间之和，$N_E$ 为不同访问点数。对任意固定 $\epsilon>0$，存在 $c,\theta>0$ 使
$$
 \boxed{\begin{aligned}
       \int e^{-R^{-\tau+\epsilon} T_A}\,d\mu_{xy}
                                       &\le C e^{-cR^\theta},\\
       \mu_{xy}\{N_A\le R^{\tau-\epsilon}\}
            \le \mu_{xy}\{T_A\le R^{\tau-\epsilon}\}
                                       &\le C e^{-cR^\theta}.
 \end{aligned}}                                                     \tag{1}
$$
任意固定正比例宽度的立方壳同样成立，常数另依赖几何。时间及点数还可只计从起点到**首次到达外沿之前**。实色路加任意非负纵场后，按[逐路撤场](../arm/vacuum.md#记号与抽路)有同一未归一上界。

全格自由态中若端距和壳半径同阶，普通桥归一化后仍有同一伸缩指数界，由二点的幂下界即可。[全格上占据](../amplitude/occupation.md)又使 $A$ 内的总步数、不同点数、实际时间皆在 $\Gamma_R$ 单位上有一致的所有固定阶矩。因此三者在穿壳时的对数增长指数均为 $3-D_2$。这里下尾允许任意小的固定幂损失。

## 在一道过渡区先取得任意负幂

先取大整数 $l$，考虑
$$
        U=Q_{a+4l}\setminus Q_a,\qquad 0\le a\le l^3 .
$$
只要求 $U$ 内完整，端点 $u\in Q_a$，$v\notin Q_{a+4l}$。固定任意 $\delta>0$ 和任意 $m>0$。令
$$
           F(t)=\int e^{-t T_U}\,d\mu_{uv}.
$$
则
$$
           \boxed{\quad
             F(l^{-\tau+\delta})\le C_{m,\delta} l^{-m}G_\infty(u,v).
           \quad}                                                   \tag{2}
$$
$G_\infty$ 是全格普通复二点。这里不将右侧换成可能更小的真实质量。

取 $0<\kappa<\min(1/2,\delta/(2\tau))$，$s=\lfloor l^{1-\kappa}\rfloor$。用步长 $s$ 的格网半径 $s$ 盒 $J$ 覆盖 $Q_{a+3l}\setminus Q_{a+l}$，只取碰此带的盒。每个固定倍数的放大盒重数有界，盒数至多 $C l^9$。每条过渡路至少碰到 $c l/s$ 个不同的 $J$，因为半径坐标越过一个长 $2l$ 的区间，每盒只覆盖至多 $2s+1$ 个值。

取 $J^+=LJ$ 为[命中到时间 (2)](diagonal.md#命中与时间)所需的完整空间，约定 $L>10$。再在其外取 $J^*=L'J$，$L'/L$ 固定充分大，足以应用[远处删圈的保护 (3)](protect.md#先读一条普通桥)。对大 $l$ 有 $J^*\subset U$。记 $H_J$ 为触及 $J$。对每个 $t\ge0$，
$$
 \begin{aligned}
  \int\mathbf1_{H_J} e^{-t T_U}d\mu_{uv}
     &\le\int\mathbf1_{H_J} e^{-t T_{U\setminus J^*}}d\mu_{uv}\\
     &\le \frac{2\mathscr L(s)}{\Gamma_s}
                         \int T_{10J} e^{-t T_{U\setminus J^*}}d\mu_{uv},
                   \qquad \mathscr L(s)=\exp(C\sqrt{\log(2+s)}).
 \end{aligned}                                                       \tag{3}
$$
具体地，只在 $U\setminus J^*$ 上删圈。先保留 $J^+$ 完整，至多付因子二，接着在每一份保留图上把命中换成时间，最后放开保护事件。这样两次使用同一删圈恒等式，只有右侧丢失了 $J^*$ 上的衰减。若不先留出 $J^*$，原格中很短的被删圈也会损坏 $J^+$。

## 将保护区的时间放回

令 $t_*=l^{-\kappa/2}/\Gamma_s$。对 $0<t\le t_*$，在 $T_{J^*}\le1/t$ 时，
$$
           T_{10J}e^{-t T_{U\setminus J^*}}
                           \le e T_{10J}e^{-t T_U}.
$$
其余部分对每个固定整数 $k\ge2$ 至多付
$$
  t^{k-1}\int T_{J^*}^k d\mu_{uv}
                  \le C_{k,L'}\Gamma_s\,l^{-(k-1)\kappa/2}G_\infty(u,v).
$$
这是[实际步数上占据 (1)](../amplitude/occupation.md#允许重访)及固定倍率可比，用 $T_{J^*}$ 至多为以该处为起点的步数加一，允许外图任意削弱。选 $k$ 充分大即可支付全部盒数和任何预定负幂。对 (3) 按 $J$ 求和，左边用命中盒数下界，右边用有界覆盖重数及 $z e^{-z}\lesssim e^{-z/2}$，得到对任意 $M>0$，
$$
           F(t)\le \frac{C s\,\mathscr L(s)}{l\,t\Gamma_s}
                            F(t/2)+C_M l^{-M}G_\infty(u,v).
                                                                    \tag{4}
$$
对 $t=2^{-j}t_*$，前面系数为 $O(2^j l^{-\kappa/2+o(1)})$。先取固定 $k_0>4m/\kappa$，再令 $l$ 充分大，前 $k_0$ 步系数均至多 $l^{-\kappa/4}$。用 $F(0)\le G_\infty(u,v)$，取 $M>m$ 即得 $F(t_*)\lesssim l^{-m}G_\infty(u,v)$。最后
$$
             t_*=l^{-\tau+\kappa(\tau-1/2)+o(1)}
                              \le l^{-\tau+\delta}
$$
和单调性给 (2)。

## 只在首次到达处切开

选固定 $0<\theta<\min(1/4,\epsilon/(4\tau))$，令 $l=\lfloor R^{1-\theta}\rfloor$。在 $A$ 中选 $k\asymp R/l$ 个互离过渡区
$$
     U_j=Q_{a_j+4l}\setminus Q_{a_j},\qquad a_j=R+8l(j-1),
                 \qquad a_k+6l<4R .
$$
$a_j\le l^3$ 对大 $R$ 成立。顺着 $x\to y$ 的步列，在第一次抵达各个半径 $a_j+5l$ 的入边 $u_j\to v_j$ 处切开。第一段自 $x$ 至 $u_1$，后面各段自 $v_{j-1}$ 至 $u_j$，各过渡区的内沿在该段起点之外或与之重合，外沿在终点以内。切口以前的全部到达位置尚未进入下一过渡区，故以后各区仍完整。

以 $t=R^{-\tau+\epsilon}$ 在每段只计该段内 $U_j$ 上的时间。它们的总和不超过到达外沿以前的 $A$ 上总时间。用[切入边的时间密度](../../os/vector/suffix.md#时间密度)说明迭代的方向。每段保留所有停留时间直至其终点 $u_j$，但不读 $v_j$ 的当次停留。切开后前段是当前表上的普通桥，边付 $J_{u_jv_j}/2$，后续用扣去此前全部时间的余表。确实每段只含裸步权、停留 Lebesgue 量及余配分除以初配分，配分比相乘恰消去中间表。半径已吸入平方振幅时，切口用尚未乘振幅的 $J$，它不超过 $\beta_\chi$。这里的估计用于**未归一**质量，无须除以到原终点的条件概率。

对后续各段先取允许余图上的一致上界，余下本段就可放开首次到达限制。固定该入边后，本段由 (2) 控制，因为取 $\delta=\epsilon/4$ 时 $t\ge l^{-\tau+\delta}$，可先将 $\epsilon$ 减小到小于 $\tau/2$。每段的入边至多 $C R^2$ 种，$G_\infty\le1$。最后一段入边以后的剩余质量也至多一。因此首次到达外沿以前计权的总质量至多
$$
                         (C_m R^2 l^{-m})^k
                                     \le C e^{-c R^\theta},
$$
取 $m=8$ 即可。由 $T_A\le N_A$ 及指数 Markov 得 (1)。换成任意固定比例的壳宽时，在其中按同一间距排列 $k\asymp R/l$ 道过渡区即可。

有限图界与自由穷竭相容。对固定端和半径可用[步列紧性](../drift/image.md)及局部配分比，或先截在有限步数并用非负性传上界。该证明允许过渡区以前的任意历史，条件是所用过渡区在开始时还完整。未断言对一条此前已经访问过同一区域的路段仍有同样的条件下尾。
