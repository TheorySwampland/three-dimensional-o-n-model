# 有限环带中整张真角的传递与稀疏真角的消失

**条件推导，待复核。** 取[有限环带](ring.md)中的任何一列图，要求结论 (1) 和 $\tau_R\ge c>0$，不使用图的生成方式。设原三维自由 XY 有非零全格距磁极限 W 及[标准柱曲率界](../../os/vector/twist.md) H。环带中实际角取单位向量 $s_i=(\cos\theta_i,\sin\theta_i)$，只改变边强。

取环带中相隔固定正比例 $R$ 的两个同心立方层 $S,T$，都距内外两端至少 $c_1R$，$S$ 在 $T$ 内。用 $P$ 表完全自由的有限环带律，记 $P_{S,T}$ 为两张真角表的联合分布。则
$$
               \|P_{S,T}-P_S\otimes P_T\|_{\rm TV}\ge c_2>0.      \tag{1}
$$
但存在 $t_R\to\infty$，有如下两种消失。取 $A$ 为任意远离两端至少 $c_1R$ 的内区，允许 $A$ 包含 $S,T$ 及其间的整个厚环。记 $V_R=R^3 g_R$。

* 读取 $A$ 中全部 $w_i=\xi_i+\sqrt{t_R/V_R}\,s_i$，噪声为独立标准二维高斯。报告律到纯噪声的 $\chi^2$ 散度趋于零。
* 按与自旋独立的计划，在 $A$ 各点以概率至多 $t_R/V_R$ **独立**选择真角。计划和所选角的联合分布，到同一计划下独立均匀角的总变差趋于零。

这两条对自由环带、给定两端任意真角、以及把两端分别接成两个自由角时都一致。也可将两个实验安排在环带的若干固定分区分别使用；下文给出同时读取两类资料的估计。总变差按事件差的上确界计。此处没有规定 $t_R$ 的增长速度。

## 两枚有界真角读数

记环带最内、最外两层为 $L,H'$。对 $D=L,H'$ 及角 $\phi$，置
$$
       B_D^\phi(U)=
       \frac{p(\theta_D\equiv\phi\mid\theta_U)}{p(\theta_D\equiv\phi)},
             \qquad U=S,\ T
$$
分别取相应较近的那层，$p$ 为 $P$ 的连续密度。各层可有内边。由[全对齐比较 (5) 和正交钉扎 (7)](../../ising-ii/annulus/twist.md#给定分隔界面)，$0<B_D^\phi\le C$。确实条件密度在 $\theta_U\equiv\phi$ 时最大，同角与相差直角的密度之比由两集合接线时的角代价控制。所有正间隔集合的这项代价在 H 下有共同上界，用[固定比例分片](../../lee/series.md#串联与分片)、[角度比较](../../lee/phase/angle.md#定理)及弱边图的扭转单调性。

由于最近邻分隔，$L,H'$ 的同角固定联合密度相对于各自同角密度之积恰为 $E_P B_L^\phi(S) B_{H'}^\psi(T)$。对 $\phi,\psi$ 分别取 Haar 概率积分，则
$$
 \begin{aligned}
   U(S)&=\int e^{\mathrm i\phi} B_L^\phi(S)\,d\phi/(2\pi),\\
   V(T)&=\int e^{\mathrm i\psi} B_{H'}^\psi(T)\,d\psi/(2\pi),\\
   E_P U(S)\overline{V(T)}
       &=\tau_R\iint E_P B_L^\phi(S) B_{H'}^\psi(T)
                                      \,d\phi\,d\psi/(2\pi)^2
        \ \ge\ \tau_R .
 \end{aligned}
$$
双重积分是两个独立自由角锁定的联合归一化权与分开归一化权之比。它至少为一，因在各组引入锁定星边，可直接用 Ginibre，见[角块比较 (5)](../stress/hole.md#一对远处的角块)。两个一次谐波分别中心化，故由有界性得到 (1)。

## 任意外角的低频表

下面 $P_\omega$ 为给定两端任意角度表后的环带律，记
$C_\omega(m)=E_\omega e^{\mathrm i\sum m_j\theta_j}$，$m\in\mathbb Z^A$。全正取 $\omega=0$。自由角或其它混合可最后用凸性传递。由[任意角与对齐 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，
$$
        |C_\omega(m)|\le C_0(m),\qquad
                   (P_0)_A\le C P_A .                              \tag{2}
$$
第二式用对全正端表条件化的密度比，正是前一节 $B$ 的有界性，这次把内外两端合为一组。

在 $A$ 上写 $G=G_R^b|_{A\times A}$。由 (1) 所用的[磁行条件](ring.md#结论)及 $1<2\Delta<3/2$ 有
$$
                        \|G\|_{\rm HS}=o(V_R).
$$
事实上由增边和二点正规变化可对任意 $2\Delta<\alpha<3/2$ 取
$G(i,j)\le C g_R(R/(1+|i-j|))^\alpha$。故在 $|i-j|\le\delta R$ 的平方和至多为 $C\delta^{3-2\alpha}V_R^2$，其余平方和至多 $C_\delta g_R\sum_{ij}G(i,j)=o_\delta(V_R^2)$。

取独立副本，令 $H=V_R^{-1}\sum_{i\in A}s_i\cdot s'_i$。对任意固定实数 $t$，由[同色 Wick 界](../../os/cluster.md#分量不等式)按两层逐项比较同协方差高斯，
$$
        1\le E_{P\otimes P}e^{tH}\le
               \det(1-t^2G^2/(4V_R^2))^{-1}=1+o(1).
$$
行列式只在 $R$ 足够大时使用。故 $e^{tH}\to1$ 于 $L^2(P\otimes P)$，由 (2) 在 $P_0\otimes P_0$ 下也有一次收敛。对固定 $t>0$ 令 $\eta=t/V_R$，利用 $I_0(2\eta)\ge1,\ I_1(2\eta)\ge\eta$，得到
$$
     \sum_{m\in\{0,\pm1\}^A}\eta^{|\operatorname{supp}m|}
              |C_\omega(m)|^2
                 \le E_{P_0\otimes P_0}e^{2tH}=1+o(1).             \tag{3}
$$

## 一次高频吸收

对任何确定 $N\subset A$，以 $D_N$ 表示 $P_\omega$ 在 $N$ 上的密度相对于积均匀角的平方积分。令 $i\in N$，
$$
    d_i=\min\left\{c_1R,\ \mathrm{dist}_\infty(i,N\setminus\{i\})\right\}.
$$
取任意充分接近 $\Delta$ 的 $d<\Delta$。按 Parseval，
$$
 \begin{aligned}
   D_N&=\sum_{\operatorname{supp}m\subset N}|C_\omega(m)|^2,\\
   \sum_{\substack{\operatorname{supp}m\subset N\\ |m_i|\ge2}}
                    |C_\omega(m)|^2
           &\le C_d (1+d_i)^{-4d} D_{N\setminus\{i\}},\\
   D_N&\le C D_{N\setminus\{i\}} .                                  \tag{4}
 \end{aligned}
$$
最后一式因给定其余全部自旋时的单点密度一致有界。第二式的左边是 $N\setminus\{i\}$ 的密度平方乘以单点条件密度的高频平方和再积分。当 $d_i$ 大，给定以 $i$ 为心、半径 $\lfloor d_i/2\rfloor$ 的整层角，单点第 $k$ 谐波的模至多为 $(C_d d_i^{-d})^{|k|}$。这由[同号谐波比较](../risk/weak.md#局部接近-haar)及[全正一荷上界](../crown.md)给出，恢复缺失耦合只在全正时使用。条件回所选角表仍成立，平方后从二次谐波起求和即得第二式。$d_i$ 有界时用末式。

现在各点以概率 $\eta$ 独立入选，$D=E_N D_N$。在 (4) 的第二行对 $i$ 求和再平均。当 $d_i\ge r=\lfloor R^{3/4}\rfloor$，先抽 $i$ 的选择位，贡献至多 $C R^3\eta r^{-4d}D$，这里 $D_N$ 随点集增加而不减。当 $d_i<r$ 时，对距离小于 $r$ 的另一枚入选点 $j$ 求并。先用 (4) 末式从 $D_{N\setminus\{i\}}$ 中移去 $j$，然后独立抽 $i,j$ 两个选择位。这一部分至多
$$
        C R^3\eta^2 D
          \sum_{0<|v|_\infty<r}(1+|v|_\infty)^{-4d}
                  \le C_d R^3\eta^2 r^{3-4d}D .
$$
两项系数均按严格幂趋零，因为令 $d\uparrow\Delta$ 后其幂分别为 $-\Delta,\ \Delta-3/4$。余下只有低频，按 (3) 有
$$
  1\le D=
   \sum_{m\in\mathbb Z^A}\eta^{|\operatorname{supp}m|}
           |C_\omega(m)|^2\le 1+o(1)+o(1)D .
$$
故稀疏真角报告与计划的联合 $\chi^2$ 散度 $D-1$ 一致趋零。改小各选择概率仍成立。

## 两种观测同时保留

允许所有点给精度 $\lambda\le t/V_R$ 的高斯报告，同一批位置还各以概率 $p_i\le t/V_R$ 独立给精确角，计划已知。对联合参考律取密度平方积分。两份独立角表在一个格点积分噪声后给核 $e^{\lambda\cos(\theta-\theta')}$，若另读精确角，就在对角积分而给 $e^\lambda$ 倍的 Haar 单位点质量。因而平均该点选择位后，第 $n$ 个 Fourier 系数为
$$
              A_{i,n}=(1-p_i) I_{|n|}(\lambda)+p_i e^\lambda .
$$
联合平方积分等于 $\sum_m |C_\omega(m)|^2\prod_i A_{i,m_i}$。这可先对所选真角用 Fejér 核逼近对角，再用有限图光滑有界密度取限。零次系数在 $[1,1+C(t/V_R)^2]$ 内，其余系数一致不超过 $C t/V_R$。因 $R^3/V_R^2=o(1)$，上一节的结论在 $Ct$ 给出联合平方积分 $1+o(1)$。故两类报告甚至可在同一位置同时保留，且均有 $\chi^2$ 收敛。最后对固定强度作对角选取，令 $t_R$ 充分慢地趋无穷即得结论。
