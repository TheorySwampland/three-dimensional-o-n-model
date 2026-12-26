# 横向 FK 簇上的纵场权

**条件推导，待复核。** 取三维最近邻自由 XY 的 $\beta_\chi$，先假设[标准柱曲率](../../os/vector/twist.md#把三维环带压到一个标准柱体)一致有界。考虑任意有限子图，允许逐边削弱，逐点振幅 $0\le p_i\le1$ 同时乘入读数、边端与场。设
$$
 X_i=p_i\cos\theta_i,\qquad Y_i=p_i\sin\theta_i,\qquad
 r_i=|Y_i|,\qquad K_h(i,j)=\langle Y_iY_j\rangle_h
$$
其中外场作用为 $\sum_i h_i X_i$，$0\le h_i\le h_0$。给定各 $r_i$ 后取第二色符号的零场 Ising FK 表，簇记作 $C$，$C_x$ 为 $x$ 所在簇。对一座边长 $R$ 的立方格盒 $B$，置
$$
          U_C(B)=\sum_{i\in C\cap B}h_i r_i,\qquad
          M_x(B)=K_h(x,h\mathbf1_B)=E[r_x U_{C_x}(B)] .
$$
每个固定奇数 $k\ge3$ 有
$$
 \boxed{\quad
    E\big[r_x U_{C_x}(B)^k\big]\le L_k(R)\, M_x(B),
    \qquad L_k(R)=\exp\big(C_k\sqrt{\log(2+R)}\big).
       \quad}                                                       \tag{1}
$$
常数与 $x$ 和图的大小无关。不要求 $x$ 在盒外，也不要求 $M_x(B)$ 有下界。也可在 $U_C(B),M_x(B)$ 中把计权用的 $h$ 换成任一 $0\le u\le h$，实际场保持 $h$。若 $\operatorname{supp} h\subset B$，则 $M_x(B)=m_x=\langle X_x\rangle_h$。由 Cauchy 及簇号独立，(1) 给
$$
 E[r_x\mathbf1_{\{C_x\cap B\cap\operatorname{supp}h\ne\varnothing\}}]
     \ge \frac{M_x(B)}{\sqrt{L_3(R)}}.                              \tag{2}
$$
确实 $E[r_x U_{C_x}^2]\le\sqrt{M_x(B)E[r_x U_{C_x}^3]}$。权有非零值必有实际接触。另有
$$
       E\sum_C U_C(B)^{k+1}
          \le L_k(R)\sum_{x\in B} h_x m_x \le C R^3 L_k(R),          \tag{3}
$$
故最大簇权超过 $R^\eta$ 的概率比任意固定逆幂小，$\eta>0$ 固定。

## 分离的场标签

若 $A,D$ 是同样大小且不相邻的子格盒，令 $u=h\mathbf1_A,\ v=h\mathbf1_D$。在**每一张**振幅表上有
$$
                        K_h(u,v)\le C .                             \tag{4}
$$
先撤掉其余的非负纵场，横向核只增。然后用[两标签相位曲率](../../lee/phase/rayleigh.md#标签相位与重定向)写 $K_{u+v}(u,v)$，放大两端场至硬钉扎，补满全部格边及振幅，由[曲率分片](../../lee/series.md#串联与分片)和标准柱比较即得。不相邻指闭格块的格位编号在最大范数下相差至少二。若子盒大小有界也可直接用场界。这里无需在改变振幅时逐项比较带场的横向二点。

固定互不相邻的 $k$ 座子盒 $B_j$，$u_j=h\mathbf1_{B_j}$。独立簇号和[实色开路](../arm/vacuum.md#记号与抽路)给
$$
 \begin{aligned}
 E\left[r_x\prod_{j=1}^k U_{C_x}(B_j)\right]
     &\le\left\langle Y_x\prod_{j=1}^k Y_{u_j}\right\rangle_h \\
     &\le C_k'\sum_j M_x(B_j).                                    \tag{5}
 \end{aligned}
$$
第一步只保留全部标签同簇。第二步先按 $x$ 的实际配偶取走一条横向路，付 $M_x(B_j)$。其余标签每取走一条路都只使当前振幅表进一步削弱。对每一对剩余子盒用 (4) 并对配偶求和即可。这里没有用原场核的逐对 Wick 上界。

## 以一阶接触权归一的分格

取整数 $N\ge2$，先令 $R=N^n$，将母盒 $B$ 分成 $N^3$ 座小盒。用[单簇分格](../channel/line.md#分开的标签与一小段内的聚集)，对任意一簇有
$$
 U_C(B)^k\le
        2^k\sum_{j_1,\ldots,j_k}'\prod_{\nu=1}^k U_C(B_{j_\nu})
          +(54k)^k\sum_j U_C(B_j)^k .
$$
撇号是有序互不相邻的格位。如果没有单盒占至少 $1/(54k)$ 的质量，每次选下一个标签时保留的质量都不少于一半。反之只须末项。乘 $r_x$ 并在 $C=C_x$ 求平均，设 $A_n$ 是 (1) 左边与 $M_x(B)$ 之比的上确界，零分母对应的项取零。利用 $M_x(B)=\sum_j M_x(B_j)$，由 (5) 得
$$
       A_n\le C_k'' N^{3(k-1)}+(54k)^k A_{n-1},\qquad
       A_0\le h_0^{k-1}.
$$
一般 $R$ 外放至最近的 $N^n$，只在簇权中将 $B$ 以外的场权记零，实际场不变。(4)、(5) 对限制过的标签同样成立。取 $N=\lceil\exp\sqrt{\log(2+R)}\rceil$，便有 (1)。若所用半径上的标准柱曲率只知不超过 $T$，(4) 可付 $C(1+T)$，因而 (1) 右边只多 $(1+T)^{(k-1)/2}$，不随层数相乘。

## 给定一条已抽路径后的接通

再假设[非零全格距极限](../normalization.md)，记 $a_s^2=G_\infty(0,s e_1)$，$G_\infty$ 是全格零场单分量二点。下面有 $L(s)=\exp(C\sqrt{\log(2+s)})$，每处可增大常数。给定原图一条已抽出的横向路及余振幅，记路的支撑为 $S$，原横向 FK 表中含路的簇为 $A$，原绝对值仍记 $r_i$。采用[原图与余图的联合取样](../arm/attach.md#路径给定后的补开)。取 $z$，若 $S\cap Q_{C_0s}(z)$ 在某一坐标投影上包含连续 $s$ 层，且 $z+Q_{\lceil C_1s\rceil}$ 及其邻边在抽路前完整、单位振幅、无场，则对 $C_1$ 充分大有
$$
           \boxed{\qquad
              E[r_z\mathbf1_{\{z\in A\}}\mid\text{路与余振幅}]
                          \ \ge\ a_s/L(s).
                \qquad}                                            \tag{6}
$$
这里 $Q_l(z)=z+Q_l$ 是最大范数球，$C_1$ 可依赖 $C_0$。用到的连接只需在该盒中接上 $S$，允许进一步给出[外记录](../arm/box.md#有外部条件的局部开通)，在最外一层内退一步使用本结论。

先设 $z\notin S$。取 $l=\lceil C_1s\rceil-2$，在 $\Omega=Q_l(z)\setminus S$ 上把孔和外部全钉第一轴正向。记其在 $\Omega$ 产生的纵场为 $h=u+v$，$u$ 来自盒内孔点，$v$ 来自盒外。由[线场 Ward 下界 (5)](../channel/filament.md#内端有线段时的-ward-下界)，
$$
              K_h(z,u)\ge c_{C_0}a_s-W_l\ge c'_{C_0}a_s .
$$
最后一步用[一荷全正上界](../crown.md) $W_l\le C a_l$ 和正规变化，取 $C_1$ 固定充分大，$s$ 充分大。应用 (2) 时只给 $u$ 计权，实际场仍为 $h$。因此在这张硬钉扎图中，
$$
              E[r_z\mathbf1_{\{z\leftrightarrow\operatorname{supp}u\}}]
                            \ge a_s/L(s).                           \tag{7}
$$
若孔包含整个盒内边界，$v$ 可为零。若同一内点兼受 $u,v$，保留 $u$ 的份额即可。

由[外记录下的横向比较](../channel/ward.md#余图的局部条件)，放回路径上的任意余振幅，余图内只读 $\Omega$ 中的开边和绝对值，对 (7) 的递增读数仍有该下界。最后从已经到达的首个邻孔点 $j$ 接入一枚指定相邻孔点 $w$。给定 $\Omega$ 中的绝对值和内部开边，按固定次序选择 $j,w$。需要 $r_j$ 不太小。为免选点偏置，可先不读 $r_j$，只按内部开边选择 $j,w$。给定内部开边，$j$ 处单位绝对正弦至少 $1/2$ 仍有统一正概率，允许同时要求 $w$ 处单位绝对正弦至少 $1/2$。确实给定其余角幅，纵色配分比受单点总边强控制，横色已读边的闭边因子有统一正下界，开边因子 $2\sinh(J r_i' r_k')$ 随端幅递增，未读边的横色符号配分亦递增。此处 $r'$ 表余图的实际绝对值，末边尚未读取。若 $z=j$，在该限制下 $r_z\ge1/2$，否则可保留 $r_z$。余振幅至少 $1/4$ 的 $w$ 用余图末边的有限能量开率。其余 $w$ 用[额外独立补开](../arm/tunnel.md#余图到原图的独立补开)，因为 $r_w-r'_w$ 有固定正下界。故 (7) 只损失常数而得 (6)。若 $z\in S$，它本来就在 $A$ 中，且原 $r_z=\sqrt{1-p_z^2+(r'_z)^2}$ 的均值有统一正下界，仍由有界场下的单点比较。有限多个小 $s$ 可直接用有限能量。
