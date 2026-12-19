# 弱副本耦合的一阶响应与首次跨层路径

本节给出 XY 的独立格点命题。[最低磁层的重叠证明](vector.md)用到重叠量本身的平方可积性。在此改为考察归一化的正扰动及它与有限磁窗的配对。结论只需要二点核的局部一阶可积幂界，允许平方泡发散。这里不声称已在这个更宽范围内完成径向正锥的闭合。

## 设置与命题

在同一自由有限图上取两个独立的平面单位自旋 $s,t$，图为立方格的有限子图，边耦合非负，允许为零。固定紧集 $K$，所有测试和耦合窗口都在其中，记 $d\mu_a(x)=a^3$ 为每个格点的质量，物理坐标写作 $x$。取任意正的自旋单位 $z=z(a)$。设

$$
g_0(x,y)=z^2 E_0[s_x^1 s_y^1]\le C k(x,y),\qquad
k(x,y)=(a+|x-y|)^{-p},\quad 0<p<3
\tag{1}
$$

在 $K$ 中一致成立。角标 $0$ 表示未耦合。无限体积自由态可先用其二点上界控制有限子图，再取极限。若已给全格距共形磁矩极限且 $\Delta<3/2$，按[二点比较](vector.md#从全格距二点极限取得平方收敛)末节的相同推导，任取 $2\Delta<p<3$ 即给 (1)。

取非负有界窗口 $f$，设 $w_x=a^3 z^2 f(x)$，引入

$$
Q_a=\sum_x w_x s_x\cdot t_x,\qquad
E_\lambda H=\frac{E_0[H e^{\lambda Q_a}]}{E_0 e^{\lambda Q_a}}.
$$

令 $F(s),G(t)$ 分别是固定有限个归一磁窗 $\sum_x a^3 z f_i(x)\cdot s_x$ 的多项式，各窗上确界一致有界，允许支撑重叠，允许复系数。存在仅依赖 $K,f$ 与 (1) 的 $\lambda_0>0$，使 $|\lambda|<\lambda_0$ 时

$$
E_\lambda[F(s)G(t)]
=E_0 F\,E_0 G+
 \lambda\sum_x w_x E_0[F s_x]\cdot E_0[G t_x]
 +O_{F,G}(|\lambda|^{3/2}).
\tag{2}
$$

常数与格距及自由盒体积无关。两个多项式各自偶时误差 $O(\lambda^2)$。乘积总奇时两边恒为零。即使 $\operatorname{Var}_0 Q_a$ 发散，仍可对这些测试交换 $\lambda\to0$ 和格距极限中的一阶差商，只要式 (2) 的前两项有相应极限。若 $\lambda<0$，整体翻转第二层，化为 $\lambda>0$，故以下只考虑后一种情形。

## 初步界

在耦合双层图中，记 $g_{ij}(x,y)$ 为第 $i,j$ 层的第一自旋坐标二点乘以 $z^2$。对任意削弱层内或层间边权的图，仍有

$$
g_{11},g_{22}\le C' k,\qquad
g_{12},g_{21}\le C'\lambda k,\qquad
0\le g_{ii}^\lambda-g_{ii}^0\le C'\lambda^2 k .
\tag{3}
$$

最后的零耦合是同样削弱层内边之后的基准。事实上 $\int_K k(x,u)k(u,y)d\mu_a(u)\le C_K k(x,y)$，因至少一段长度达到 $|x-y|/2$，另一段用 $p<3$ 的行和上界。逐边微分二点，套用[跨组配对界](../os/cluster.md)于两条外腿与两条层间键腿。每个保留配对都有两条跨组腿，得

$$
|\partial_\lambda g_{ij}(x,y)|
\le C\int_K f(u)
 [g_{i1}(x,u)g_{2j}(u,y)+g_{i2}(x,u)g_{1j}(u,y)]d\mu_a(u).
$$

以 $\max g_{ij}/k$ 作比较，先得充分小区间的一致界，再先后积分非对角和对角导数得 (3)。削弱的基准二点受 (1) 控制，因 XY 两点对铁磁耦合单调。

令 $\chi_\sigma(s_x)=e^{i\sigma\theta_x}$，$\sigma=\pm1$。一个字 $A$ 是带位置及符号的有限标签组，每个标签出现一次，位置可重复。写 $M_J(A)=\langle\prod_{i\in A}\chi_{\sigma_i}(s_{x_i})\rangle_J$，在双层图时位置包含层。全局角旋转使不平衡字的期望为零。平衡字的期望为实数，非负且随边耦合递增，均由 Fourier 展开和 Ginibre 余弦比较给出。

若 $A_1,A_2$ 各在一层且标签数分别为偶，$m=|A_1|+|A_2|$，则

$$
\big|M_{J,\lambda}(A_1,A_2)-M_{J_1}(A_1)M_{J_2}(A_2)\big|
\le C_m\lambda^2 z^{-m}
 \sum_{\pi}\prod_{ij\in\pi} k(x_i,x_j).
\tag{4}
$$

在字上微分，展开复坐标后使用同一跨组配对界。附加两条层间键标签必须分别配向原字，两端所经的 $k$ 在积分后可合并。原来每层标签数为偶，附加标签后各层为奇，故至少一对跨层，按 (3) 多一因子 $\lambda$。这给 (4) 的积分前导数界。若各层为奇，同样有 $O(\lambda)$ 界，也可直接对整个字用 Wick 及 (3)。估计对各层的任意边削弱都成立。式 (4) 允许某一层没有标签。

## 第一条跨层边

本节把[带标记的首次越界](../infrared/scale.md#首次越界与临界下界)推广到多端头。定义未归一的 $\mathcal Z_J(A)=Z(J)M_J(A)$。取一个当前标签 $i$ 位于 $x$，$l_x$ 计该处所有标签。对入射于 $x$ 的边权同时乘 $\sqrt s$ 记 $J[x,s]$。记 $A_{i\to y}$ 将 $i$ 移到 $y$ 并保留其符号。有恒等式

$$
\begin{aligned}
\mathcal Z_J(A)
={}&\sum_{j:\ x_j=x,\ \sigma_j=-\sigma_i}
 \int_0^1 s^{(l_x-2)/2}\mathcal Z_{J[x,s]}(A\setminus\{i,j\})\,ds\\
&+\sum_{y\sim x}\frac{J_{xy}}2
 \int_0^1 s^{(l_x-1)/2}\mathcal Z_{J[x,s]}(A_{i\to y})\,ds.
\end{aligned}
\tag{5}
$$

展开有向箭头，局部箭头端与外部端头总数为 $2d$，两符号各 $d$ 个。将当前端头同任一相反端头等概率配对。遇到另一外端就删去该对，遇到边端就删掉该条箭头并移动当前标签。箭头选择的重数消除相应阶乘，留下 $J_{xy}/2$。余下的原地端头总数为 $2d-2$，故 $1/d=\int_0^1s^{d-1}ds$ 恰由余边与余标签的因子分摊。每个固定级数项有限终止，非负性允许求和。反向标签使用同一公式。

令 $A,B$ 分别在第一、二层，各有奇数标签。固定第一层原始标签的顺序，取未删除的首标签，用 (5) 连续移动它，直到配到另一个第一层标签或首次使用一条跨层边。若在第一层配完一对，照顺序取下一条。第一层标签数是奇数，必有第一条跨层边，之前可能已有 $l$ 对同层标签被消去。若该次跨边在 $x$，当前符号为 $\sigma$，则第二层新添一个 $\sigma$ 标签，第一层剩余的 $A'$ 为偶数。将所有此前路径、配对和 $s$ 标记合记为 $P$。提出跨边权 $\lambda w_x/2$ 后，路径的系数为

$$
R_\lambda(P)=b(P)\,\frac{Z(J_1^P,J_2,\lambda w^P)}{Z(J_1,J_2,\lambda w)}\le
R_0(P)=b(P)\frac{Z(J_1^P)}{Z(J_1)}.
\tag{6}
$$

$b(P)$ 包含所有步的边因子及标记，包括此前在 $x$ 的标记对跨边权造成的削弱。各边 $J_1^P\le J_1,\ w^P\le w$，第二层尚未走动。对配分比取对数并沿 $\lambda$ 求导，各项为削弱后的跨边权乘二点减原跨边权乘二点，按单调性非正。这就证明 (6)。

将剩余字的非负期望前的系数换成 $R_0(P)$，再用 (4) 分离剩余字。主项有精确恢复式

$$
\sum_{P:\ \text{首次跨边 }x,\sigma} R_0(P)M_{J_1^P}(A')
=M_{J_1}(A\cup\{(x,-\sigma)\}).
\tag{7}
$$

右侧用 (5) 走相同顺序，额外端头始终只作目标，直到被配到。额外端头在此前每次经过 $x$ 时多出 $\sqrt s$，逐个抵消此前在左侧 $b(P)$ 中的跨边削弱。最后一步左侧提出跨边权后只移除一个原地外端头，右侧移去两端头却原有一个额外端头，故最后的 $s$ 幂次也相等。此处必须保留 $A'$ 的削弱图，粗放到未削弱图会丢失精确系数。

把字的各原始标签分别乘 $a^3 z$ 和任一有界非负窗，并对它们的位置求和，记所得两层变量为 $F$ 和 $G$。由 (6)、(7) 得

$$
E_\lambda[F(s)G(t)]
\le \lambda\sum_x w_x E_0[F s_x]\cdot E_0[G t_x]+C_{F,G}\lambda^3 .
\tag{8}
$$

此式用于单个复符号字配非负窗，双方均为实数。前因子来自 $\frac12\sum_{\sigma=\pm1}\chi_{-\sigma}(s)\chi_\sigma(t)=s\cdot t$。

核对余项。给定已配完的 $l$ 对标签及正在走的端点 $i$，$\sum_P R_0(P)$ 至多为这 $l$ 对普通单层点积二点及 $i$ 到 $x$ 点积二点的乘积。逐段逆序求和，去掉当前路径以外的余标签产生的 $s^{1/2}\le1$，保留本段指定目标端头的标记，得到当前削弱图的两点，由单调性可上界为原两点。零长度段也成立。于是前段损失 $z^{-2(l+1)}$，(4) 的余字有 $m=|A|+|B|-2l$ 条腿，给 $z^{-m}$。与原测试的 $z^{|A|+|B|}$ 及跨边的 $z^2$ 正好相消。只有跨边位置 $x$ 同时出现在两条 $k$ 中，其他每个原始标签只在一条边中出现。先积分各个原始标签，用 $p<3$ 的行和，再积分 $x$。不需要 $\int k^2$。这证明 (8) 的统一余项。

## 用共同高斯场逼近奇字

设 $\gamma$ 为各点独立的标准二维高斯场 $H$ 的律。令

$$
L(s,H)=\exp\left\{\sqrt\lambda\sum_x\sqrt{w_x}H_x\cdot s_x
              -\tfrac\lambda2\sum_x w_x\right\},\quad
Z_H=E_0 L(s,H),\qquad
d\pi_\lambda=\frac{Z_H^2}{E_0 e^{\lambda Q_a}}d\gamma .
$$

由于 $|s_x|=1$，先取 $H\sim\pi_\lambda$ 再给两副本独立地乘 $L/Z_H$，正给耦合律。反过来给定两层，$H_x$ 为均值 $\sqrt{\lambda w_x}(s_x+t_x)$ 的独立单位协方差高斯。写

$$
m_F(H)=E_0[F(s)L(s,H)]/Z_H,\qquad
A_F(H)=\sum_x\sqrt{w_x} H_x\cdot E_0[F s_x].
$$

对上一节的奇字，令 $G=\overline F$。由 (8)，

$$
\|m_F\|_{L^2(\pi_\lambda)}^2\le
\lambda\|A_F\|_{L^2(\gamma)}^2+C_F\lambda^3 .
$$

另一方面，给定两层后取高斯平均，用 (3)、(4) 及奇奇版的 $O(\lambda)$ 界可得

$$
\begin{aligned}
E_{\pi_\lambda} [m_F\overline{A_G}]
 &=\sqrt\lambda\sum_x w_x E_\lambda[F(s)(s_x+t_x)]
                         \cdot\overline{E_0[G s_x]}\\
 &=\sqrt\lambda E_\gamma[A_F\overline{A_G}]+O(\lambda^{3/2}),\\
E_{\pi_\lambda}[A_F\overline{A_G}]
 &=E_\gamma[A_F\overline{A_G}]+O(\lambda).
\end{aligned}
$$

具体地，$zE_0[F s_x]$ 在 $K$ 上有统一上界，因为除 $x$ 外均已涂抹。第二式的额外均值给的是相同形式的涂抹磁窗二点乘 $\lambda$。所以

$$
\|m_F-\sqrt\lambda A_F\|_{L^2(\pi_\lambda)}\le C_F\lambda .
\tag{9}
$$

任意有限线性组合由三角不等式延拓，允许将变号窗拆成非负部分，再按复坐标分解。两奇多项式的配对 $E_{\pi_\lambda}[m_F m_G]$ 用 (9) 即得 (2)。两偶多项式直接用 (4)，完成证明。

## 适用边界

(2) 控制有限磁窗的响应。由于 $e^{\lambda Q_a}$ 对折叠模长是正权，保留[一次折叠](vector.md#一次折叠的正性)的单项式定号，且不需先估计 $E_0 Q_a^2$。若要据此处理不满足平方可积的径向锥，尚需证明对已收缩的磁态、若干分离的耦合权和相应分离极限的方向微分可同时使用。不能直接把 (9) 当作所有外测的总变差或后验屏蔽。

## 奇奇响应的三次误差

式 (2) 还能加强。设 $F,G$ 均为奇多项式，则误差为 $O(|\lambda|^3)$，并有

$$
\|m_F-\sqrt\lambda A_F\|_{L^2(\pi_\lambda)}=O_F(\lambda^{3/2}) .
\tag{10}
$$

写双线性量 $B(F,G)=E_\gamma A_F A_G$ 并引入单磁窗

$$
T_G(s)=\sum_x w_x E_0[G s_x]\cdot s_x.
$$

其窗系数 $f(x)z E_0[G s_x]$ 一致有界。记 $C(F,G)=E_0[T_F T_G]$。则 $E_0[F T_G]=B(F,G)$ 且 $B(F,T_G)=C(F,G)$。下面均用双线性记号，计算范数时置 $G=\overline F$。

先令 $R_F=m_F-\sqrt\lambda A_F$，由 (9) 得

$$
E_\lambda[F(s)T_G(t)]
=\sqrt\lambda E_{\pi_\lambda}[A_F m_{T_G}]
 +E_{\pi_\lambda}[R_F m_{T_G}]
=\lambda C(F,G)+O(\lambda^2+\lambda^{1/2}\|R_F\|_2).
$$

第一项用给定两层后的高斯均值，第二项用 $\|m_{T_G}\|_2=O(\sqrt\lambda)$。再由 (4) 及高斯条件律，

$$
\begin{aligned}
E_{\pi_\lambda}[m_F A_G]
 &=\sqrt\lambda E_\lambda[F(s)(T_G(s)+T_G(t))]\\
 &=\sqrt\lambda B(F,G)+\lambda^{3/2} C(F,G)
   +O(\lambda^{5/2}+\lambda\|R_F\|_2),\\
E_{\pi_\lambda}[A_F A_G]
 &=B(F,G)+2\lambda C(F,G)+O(\lambda^2).
\end{aligned}
$$

取 $F$ 为非负窗的单个奇符号字，$G=\overline F$。展开 $\|R_F\|_2^2$，用 (8) 控制 $\|m_F\|_2^2$，一次、二次项同时消去，余下

$$
\|R_F\|_2^2\le C(\lambda^3+\lambda^{3/2}\|R_F\|_2).
$$

这证明 (10)，再线性推广至任意奇多项式。最后用上述两个等式展开

$$
E_\lambda[F(s)G(t)]
=E_{\pi_\lambda}[R_F R_G]+\sqrt\lambda E_{\pi_\lambda}[m_F A_G+m_G A_F]
  -\lambda E_{\pi_\lambda}[A_F A_G]
$$

得到所称三次误差。全部界对固定阶、固定紧支内有统一上确界界的格点窗一致，包括计算中随 $a$ 改变的 $T_G$。
