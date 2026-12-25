# 端点反设下两个历史最大值之比

**研究推导，待复核。** 取三维最近邻自由 XY，零场，$\beta_\chi$。只在本文后半假设
$$
           p_+=\limsup_{R\to\infty}\log_R X_R=3/2.                 \tag{1}
$$
这里不假设二点有正规变化、磁场全格距收敛或任意子列伸缩协变。采用[二荷纪录](../../non-gaussianity/twoplane/regular.md)的
$$
   g_R=\langle z_0\bar z_{Re_1}\rangle,\qquad
   b_R=\sqrt{\langle z_0^2\bar z_{Re_1}^2\rangle},\qquad
   a_R=X_R/R^3 .
$$
$b_R$ 是真格点的二荷单位，非连续点裂常数。

## 任意前两尺度的单向界

固定 $3/2<\rho<3$。在 $R=2^j$ 记
$$
 A_j=\max_{0\le i\le j}2^{-\rho(j-i)}a_{2^i},\quad
 B_j=\max_{0\le i\le j}2^{-\rho(j-i)}b_{2^i},\quad
 Q_j=B_j/A_j.
$$
有常数 $C_\rho$ 使
$$
                       Q_j\le C_\rho Q_i\qquad(0\le i\le j).        \tag{2}
$$
若 $B_j=b_R$，在 $i$ 的 $A_i$ 中取实现最大值的 $k$，写 $s=2^k$。则 $a_s=A_k$。故 $X_l/X_s\lesssim(l/s)^{3-\rho}$ 对 $l\le s$ 成立，给 $g_s\asymp a_s$。具体可删去一个固定小比例内盒，得轴值在该比例处有下界，再由轴向对数凸传至 $s$。由[二荷纪录处的任意近尺度比较 (1)](../../non-gaussianity/twoplane/regular.md)，
$$
             Q_j\lesssim b_R/g_R\lesssim B_k/g_s
                   \lesssim B_k/a_s\le Q_i .
$$
二进最大值与全整数最大值只差固定倍数，用 $b$ 的轴向递减。若 $B_j>b_R$，则 $B_j=2^{-\rho}B_{j-1}$，而 $A_j\ge2^{-\rho}A_{j-1}$，所以 $Q_j\le Q_{j-1}$。退至 $i$ 或最近的二荷纪录就得到 (2)。

## 平移经验极限

设 (1) 成立。由[真二荷幂次](../../large-charge/foldcharge.md)以及 $b_R\le g_R\lesssim a_R$，
$$
 \log_2 a_{2^j}=-(3/2)j+o(j),\qquad
 \log_2 b_{2^j}=-(3/2)j+o(j).
$$
于是 $\log_2 Q_j=o(j)$，$\log_2(A_j/a_{2^j})=o(j)$。

将[平移取列](../../non-gaussianity/selection/return.md#用磁场律作为表中坐标)的表加入下列坐标。所有 $j$ 从一到 $N$ 等权取根，令 $N\to\infty$ 取经验极限 $\nu$。可同时对任意可数个 $\rho$ 操作。
$$
 \log_2 Q_j-\log_2 Q_{j-1},\qquad
 T_j=\log_2(A_j/a_{2^j}),\qquad D_j=\log_2(B_j/b_{2^j}).
$$
前一增量有界，因为两个最大值相邻比上下有界，$b$ 递减、$a$ 一步上升有界。后两坐标取加一点无穷的紧化。令 $x_j=\log_2 X_{2^j}$，$\lambda$ 是 $x_j-x_{j-1}$ 的不变条件均值。则

1. 几乎每一张表的所有整数位置，$Q$ 的相对值在 $[C_\rho^{-1}, C_\rho]$。这里相对值是用表里的对数增量累加再取幂，不要求 $Q_j$ 本身有正下界。
2. 在 $I=\{T_0=\infty\}$ 上有
$$
                        \int_I\lambda\,d\nu=(3-\rho)\nu(I).        \tag{3}
$$
3. 在 $\{T_0<\infty,\ \lambda>3-\rho\}$ 上几乎处处 $D_0<\infty$。在这些表上，两种历史值同时有统一上界的指标可选为双向无穷多，所选指标的密度也可取为正，上界可依赖所取表。

证明第一项，记 $m_j=\min_{0\le k\le j}Q_k$，则 $1\le Q_j/m_j\le C_\rho$。$\log_2 m_j$ 不增，且总降幅至 $N$ 是 $o(N)$。故对每个固定整数长度，在经验极限中该段降幅为零。用可数交立得。第二项用递推
$$
 T_j=\big(T_{j-1}+3-\rho-(x_j-x_{j-1})\big)_+ .
$$
原表到 $N$ 的净增量为 $o(N)$。有限值部分以截断、平移不变及增量有界消去，逃向无穷的部分即 (3)，见[历史量的均值](../../non-gaussianity/selection/power.md#三个最大值逃向无穷时的均值)。

为证第三项，若 $D_0=\infty$，向后追任意固定步则该步的 $B$ 都是上一项乘 $2^{-\rho}$，即没有新纪录。事实上更早的 $D$ 若有限，则按其统一界选择最早的近纪录，用[二荷的固定倍率比较 (6)](../../non-gaussianity/twoplane/envelope.md#二荷纪录处的普通轴值)传至当前步，矛盾。向后任意段的 $\log_2 B$ 平均增量因此为 $-\rho$。若 $T_0$ 有限，整张表的 $T$ 都有限，后向平均增量为零，因增量有界，截断后取不变条件均值为零，适用逐点遍历。故 $\log_2 A$ 的平均增量为 $\lambda-3$。第一项给两者相等，矛盾。在 $D_0,T_0$ 均有限时，根处属于某有限水平集，以双向复返取该集的正密度指标即可。

## 与非高斯选择共用

由[非高斯复返场的严格指数](../../non-gaussianity/recurrence/strict.md)，可取非高斯且 $\lambda>1$ 的表为正概率，只需将 $N$ 限在 $5/4$ 纪录。给任意趋于三的 $\rho$ 序列，(3) 给
$$
                 \nu(I\cap\{\lambda>1\})\le 3-\rho .
$$
故可在上述正测度部分选一个 $\rho<3$ 使 $T_0,D_0$ 均有限。更一般地，几乎每张 $\lambda>0$ 的表均有某个这样的 $\rho$。对所选表中同时满足 $T,D\le L$ 的任意两项，按原格距逼近读数，有
$$
 \frac{b_{2^j}/a_{2^j}}{b_{2^i}/a_{2^i}}\asymp_{L,\rho}1 .             \tag{4}
$$
此处原格点先固定指标差再取极限。所有固定指标差使用同一常数。与要求一个真实二荷在所有既往半径上都刷新纪录相比，这保留了任意正频率的合格集合。
