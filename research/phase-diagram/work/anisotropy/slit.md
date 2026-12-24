# 单点易轴的虚场补偿与零场切面

**研究推导，待复核。** 三维最近邻，任意有限 $N\ge2$，增加齐次项 $u X_i^2$。以 $S_L(u)$ 记偶环面纵向二点的行和，$\rho_L(u)$ 为 $Z(-\mathrm i r\mathbf1)$ 在纵轴上的首个正频率。若 $\beta\in\mathcal D_N$，取任意 $S_L(0)\to\infty$ 的偶边长列。对每个 $0<u\le1/2$，沿这条列有
$$
 \boxed{\qquad
       \limsup_L \rho_L(u)\le C u^{5/4},\qquad
       \liminf_L S_L(u)\ge c u^{-5/8} .
       \qquad}                                                       \tag{1}
$$
常数只依赖 $N$ 及给定的正紧逆温区间。如果该 $u$ 已有纵向有序，两式左端分别为零与无穷。故新信息在尚未证明有序的 $N\ge5$。估计同时给出任意有限图的单点易轴比较，以及只余一根强轴的有限尺度判据。

## 只补受改动点的虚场

有限图取
$$
      \sum_{i<j}\big(J^X_{ij}X_iX_j+J^Y_{ij}V_i\cdot V_j\big)
                  +\sum_i u_i X_i^2,\qquad
         J^X_{ij}\ge J^Y_{ij}\ge0,\quad u_i\ge0,\quad s_i=(X_i,V_i).
$$
$Y$ 是 $V$ 中的一根坐标。记
$$
      A_j=\langle X_j^2-Y_j^2\rangle_0\ge0
$$
为当前图的**零场**读数。用[实锥特征线](row.md)的 $Z$、$m_i$ 和 $B$，取非负纵向频率表 $x$，仍在从零出发的无零区域，以下只用 $[0,x]$ 上无零。记
$$
       G_{ij}=B_{e_i e_j},\qquad
       Q_j=B_{a_j a_j},\qquad a_j=(1,e_Y)\text{ 在 }j .
$$
横向反射和单位长度给出
$$
 Q_j=m_j^2+\langle X_j^2-Y_j^2\rangle_x,\qquad
 \langle X_j^2\rangle_x=\frac1N+\frac{N-1}{N}(Q_j-m_j^2).
$$
这里带下标 $x$ 的期望按复权归一化。$Q_j\ge0$ 来自实锥稳定，故也有 $A_j\ge0$。由[三阶比较 (5)](row.md#锥中的单调性)，
$$
             |\partial_{x_i}\sqrt{Q_j}|\le B_{e_i a_j}=G_{ij}.
$$
可在根号下先加正数。沿线段积分，$\partial_{x_i}m_j=G_{ij}$，故 $\sqrt{Q_j}\le\sqrt{A_j}+m_j$。对单点作用微分，
$$
 \boxed{\quad
       \partial_{u_j} m_i
        =\frac{N-1}{N}(2m_jG_{ij}-\partial_{x_i} Q_j)
        \ge-\frac{2(N-1)}{N}\sqrt{A_j}\,\partial_{x_j}m_i .
       \quad}                                                        \tag{2}
$$
特别在各向同性起点，增加任一单点易轴对全部虚场磁化的初始响应非负。式 (2) 适用于非均匀背景，补偿频率只加在受改动的点。

回到环面，设 $A_L(v)$ 是易轴 $v$ 下的零场同点差。与[特征线证明](row.md#改动作用)相反，现从 $v=0$ 的首根以前一点 $r_0$ 出发，沿
$$
                   r(v)=r_0+\frac{2(N-1)}N\int_0^v\sqrt{A_L(w)}\,dw
$$
移动。未遇零前每个 $m_i$ 不减。在此前整条频率线段的实锥盒中也无零，见[对角段等价性](row.md#锥中的单调性)。为避免途中遇零后再返回的问题，固定任意 $b>0$，用齐次频率中唯一满足 $m_i=b$ 的 $w_b(v)$。因 $m_i'(r)>0$，在此点作隐微分，(2) 给 $w_b'(v)\le 2(N-1)\sqrt{A_L(v)}/N$。对 $v$ 积分再让 $b\to\infty$，有
$$
   \boxed{\quad
       \rho_L(u)\le \rho_L(0)+
                \frac{2(N-1)}N\int_0^u\sqrt{A_L(v)}\,dv
          \le \rho_L(0)+2u\sqrt{A_L(u)} .
         \quad}                                                      \tag{3}
$$
$A_L(v)$ 的单调性是零场压强对 $v$ 的凸性及横向对称性。

## 一根强轴也有切面

先回到任意有限图，允许[单根强轴的开路](open.md)所列的全部非负对角铁磁耦合和单点易轴，零场。记 $K(a,i)=\langle X_a X_i\rangle$，$W(ai\mid bj)$ 为四枚第一轴腿按指定两对相连的归一权。允许重合，用有标号的腿区分。则
$$
 W(ai\mid bj)+W(aj\mid bi)
          \le 2\big(\sqrt{K(a,i)K(b,j)}
                           +\sqrt{K(a,j)K(b,i)}\big)^2.             \tag{4}
$$
确实加第一轴实场 $\epsilon (d\mathbf1_i+\mathbf1_j)$，$d>0$，取 $a,b$ 两枚插入腿都到场的权。由[开路式 (1)](open.md#结论)及其不同点推论，它至多是两处均值乘积的两倍。除以 $\epsilon^2$ 再送零，左边只留分别走到 $i,j$ 两处的部分，系数恰为 $d$。右边得
$2[dK(a,i)+K(a,j)][dK(b,i)+K(b,j)]$。除以 $d$ 优化即可。这里没有把另一根实际弱轴当作第二根强轴。

若 $a\in D,b\notin D$，在 $a$ 到 $b$ 的指定第一色路上首次出割处去掉一份普通键，保留两端为额外的外腿。自环不出割。放宽首次要求后，依[删步计数](../../../ising-to-o-n/work/continuity/cut.md#切面)，
$$
 K(a,b)\le\sum_{i\in D,j\notin D}J^X_{ij} W(ai\mid bj)
      \le 2\sum_{i\in D,j\notin D}J^X_{ij}
                   [K(a,i)+K(a,j)][K(b,i)+K(b,j)].                  \tag{5}
$$

在三维最近邻齐次图上，写 $S=\sum_x K(0,x)$。若最近邻耦合和单点易轴有一致上界，则 $S$ 有一致正下界，直接用单点条件密度即可。取 $D$ 为以 $a$ 为中心的立方盒。求和半径 $r=1,\ldots,\lceil C S\rceil$，(5) 中把 $K(b,\cdot)$ 留作末端后，所有其余系数和至多 $C_0 S$，因为每点只计有界次。故某个半径的系数和至多 $1/2$。若环面太小以致放不下这些盒，$L\le C' S$。否则对该切面反复换中心并对尾部求和，每移 $C'S$ 尾和至多减半。两种情形均有
$$
     \sum_x e^{c d(0,x)/S} K(0,x)\le C S,\qquad
                  \sum_x\sqrt{K(0,x)}\le C S^2.                    \tag{6}
$$
后一式由带权 Cauchy 得到。这里是任意有限偶环面的结论，未用唯一性或有序假设。

## 两端合并

沿第一轴齐次虚场的实无零段，记 $P_{ij}=\sqrt{G_{ij}}$，其中 $G$ 仍为虚场对数导数核。由 (5) 所用的三阶比较，逐项有
$$
                        |\partial_r P|\le P^2
$$
右边为矩阵积。按行求和并用 (6) 作初值，得在 $0\le r\le c S^{-2}$ 上行和不超过 $C S^2$。先在小于首根处积分，若更早有首根，则 $m_i$ 的和要发散，矛盾。因此
$$
                           \rho_L(u)\ge c S_L(u)^{-2}.              \tag{7}
$$
反过来 $S_L(0)\to\infty$ 时沿给定列 $\rho_L(0)\to0$。否则每点对数配分在一致大小的场圆盘解析，实部上界由自旋有界给出，Borel–Carathéodory 及 Cauchy 将使 $S_L(0)$ 有界。

若体极限在该 $u$ 无纵向磁化，则[高斯观测式 (3)](noise.md#二次易轴的推论)有 $\limsup_L A_L(u)\le C\sqrt u$。若已有磁化，则 $S_L(u)\to\infty$，因为有限体积纵轴增压至多 $h^2 S_L(u)/2$，体极限在零点有严格正右导数。此时沿同样的无零圆盘论证也有 $\rho_L(u)\to0$。故 (3)、(7) 一起给出 (1)，不要求易轴磁化关于 $u$ 单调。

在 $u\downarrow0$ 时，(1) 尚未排除逐个正 $u$ 有限的磁化率增长。式 (2) 中 $\sqrt{A_j}$ 这一项是与各向同性起点的实质差别。
