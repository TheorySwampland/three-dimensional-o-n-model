# 正场中两副本的开链接触

取[弱场开链](chain.md)的模型和记号。这里两个副本都加同一个正场，在合图上做异号部分匹配。下面的有限图恒等式保留开链端点，既给场导数，又给温度导数。应用中，若开链的典型总长度不足以产生直接相遇，则需从有限闭环间的接触传递反号。这里研究这个传递距离，不使用闭环长度尾率。

## 一　给定接触后的副本号

先在一个偶周期立方体上工作，体积 $V$，所有读数先用有限图，略去边长下标。独立抽取两份同参数的正场配对图，参考[场腿和开链的权](../phase-diagram/infinite.md#一加场再撤场)。在各边和各点的场腿上分别将两份标号均匀打乱成一列。每条开链或闭环有共同的副本号 $\tau=\pm1$。令
$$
 D_N(j)=2^j(N/2)_j,\qquad \alpha=N/2
$$
用上升阶乘。在一个顶点合计 $r$ 个访问，即 $r$ 对半边，其中 $k$ 个属于正号副本。由[异号接触恒等式 (1)](../dimer-hit/contact.md#接触的精确系数)，
$$
 \frac1{D_N(k)D_N(r-k)}
  =\frac1{D_N(r)}\sum_{\mathcal M}
        \frac1{(\alpha)_{|\mathcal M|}}
        \prod_{ab\in\mathcal M}\mathbf1_{\tau_a\ne\tau_b}.
                                                                    \tag{1}
$$
$\mathcal M$ 为这 $r$ 个访问的所有部分匹配。这是正权形式，不将最后的指标展开成有符号项。条件于两份配对图，每点独立按 (1) 抽一次匹配。普通边副本与场腿在合并标号后都用合计的阶乘作分母，因为原来两个阶乘再乘标号打乱的二项式分母即给该阶乘。每个闭环因子 $N$，每条开链因子一，均不依赖副本号。

将每条开链、每个闭环视为一个顶点，每对匹配作一条接触边。给定合并、忘号的配对及匹配，该图必二分，且每个连通分量的两种正负标法独立等概率。确实 (1) 之外没有副本号权，配对已经要求同一条路径上副本号相同。开链不需要固定副本号，因为两份都有场。

## 二　分量失衡的两个公式

对接触图的每个分量 $C$，固定其一种二分标法 $\varepsilon(P)$，定义
$$
 n_C=\#\{P\in C:P\text{ 是开链}\},\qquad
 q_C=\sum_{P\in C\text{ 开}}\varepsilon(P),\qquad
 k_C=\sum_{P\in C}\varepsilon(P)\ell(P),
$$
$\ell$ 只数普通边。$q_C^2$ 与 $q_Ck_C$ 不依赖标法。设 $J$ 为单份场腿数，$K_{\rm tot}$ 为单份普通副本数，$M$ 为单份磁化。则
$$
 \boxed{\quad
 \begin{aligned}
 \mathbb E\sum_C n_C &= Vh M,\\
 \mathbb E\sum_C q_C^2 &=\tfrac12 VhM(1+h\partial_h\log M),\\
 \mathbb E\sum_C q_C k_C &= VhM\,\beta\partial_\beta\log M .
 \end{aligned}
 \quad}                                                            \tag{2}
$$
两份开链总数均值等于单份场腿均值。给定忘号图，用每个分量独立的公平符号 $\xi_C$，两份场腿数之差为 $2\sum\xi_C q_C$，两份普通副本数之差为 $\sum\xi_C k_C$。取二阶矩并用两副本独立，得后两行的左侧为 $\operatorname{Var}(J)/2$ 与 $\operatorname{Cov}(J,K_{\rm tot})$。最后对 $\mathbb E J=V h M$ 取相应的对数参数导数。

现在按两副本的开链总数乘权，再在这些开链中均匀取一条 $P_*$，记概率为 $\mathbb P^\star$。这等价于选一份副本按场腿数乘权再选一枚均匀场腿，另一份副本仍独立取普通律，最后按 (1) 补匹配。若 $I$ 为 $P_*$ 所在接触分量含有另一副本的开链这一事件，则
$$
 \boxed{\qquad \mathbb P^\star(I)\ge
                            \tfrac12(1-h\partial_h\log M).\qquad}   \tag{3}
$$
因为所有开链同号时 $n_C-q_C^2\le0$，异号时该差至多为 $n_C$，故由 (2) 相减即证。也可直接写成
$$
 \begin{aligned}
 \mathbb E^\star\sum_{P\in C(P_*)\text{ 开}}\tau(P_*)\tau(P)
    &=\tfrac12(1+h\partial_h\log M),\\
 \mathbb E^\star\sum_{P\in C(P_*)}\tau(P_*)\tau(P)\ell(P)
    &=\beta\partial_\beta\log M .
 \end{aligned}                                                       \tag{4}
$$
特别是 (4) 的第二个和含 $P_*$ 自己的全长，负项只能来自另一份副本的路径。若开链与闭环都不分号地取绝对值，便会丢掉此项的抵消。

## 三　到独立副本任一开链的距离

记 $z=hM$，$\mathcal L=\mathbb E^\star\ell(P_*)$。以最短周期最大范数计距离。对整数 $r\ge1$，
$$
 \mathbb P^\star\big(
      \operatorname{dist}(P_*,\text{另一副本全部开链})\le r\big)
                    \le C z r(r+\mathcal L)^2.                      \tag{5}
$$
常数绝对。先固定 $P_*$，按每走 $r$ 步取一点，得到至多 $1+\ell(P_*)/r$ 个点。若所测距离至多 $r$，另一份图中有开链到过某个选点的 $2r$ 盒子。这条开链或者有一枚场腿在相应的 $3r$ 盒内，或者有至少 $r$ 条普通副本在该盒内，沿路径走向任一端点即可。场腿每点平均数是 $z$，普通开链副本每点平均数是 $z\mathcal L/2$，由[开链长度式 (3)](chain.md#正比例的远端和开链长度)。因此每个选点的概率至多 $C(r^3 z+r^2 z\mathcal L)$，对选点求和再平均即得 (5)。这里先用两张独立图，补匹配不改变所测事件。

## 四　阈值若分开

取[弱场温度选择 (2)](chain.md#两种必要的温度选择)的一列参数，此处 $z,\mathcal L$ 均指热力学极限。对每对参数先令偶周期边长趋于无穷，有
$$
 \liminf_L\mathbb P^\star(I)\ge1/6,\qquad
 \mathcal L\ge c z^{-1/3},\qquad
 \mathcal L\le C M/h.
$$
最后一步由 $B(e_1)\le M^2$ 及开链长度式。并且 (4) 第二行的右端极限为正，至多 $C\log(1/h)$。因此与自身平均长度相比，这个有符号和趋于相对零。

若沿子列 $z\mathcal L^2\to0$，令
$$
 r=\left\lfloor\frac{c_1}{z\mathcal L^2}\right\rfloor .
$$
固定 $c_1>0$ 充分小，由 $\mathcal L\ge c z^{-1/3}$ 有 $r\le\mathcal L$。代入 (5) 后上极限至多为 $1/12$。故对每个充分靠后的参数，先取大盒极限，有
$$
 \boxed{\quad
 \liminf_L\mathbb P^\star\big(I,\,
       \operatorname{dist}(P_*,\text{另一副本全部开链})>r\big)
                                     \ge 1/12 .
 \quad}                                                            \tag{6}
$$
特别若 $M^3/h\to0$，则 $z\mathcal L^2\le C M^3/h\to0$ 且 $r\ge c h/M^3$。这与已知的 $M/\sqrt h\to\infty$ 可以并存。

在 (6) 事件中，选一条从 $P_*$ 到另一副本开链的最短接触路径。沿途接触边数为奇数且至少三。到第一次碰到另一条开链以前，中间顶点均为闭环。若第一次碰到同副本开链，之后仍须接到另一副本；也可能经多段传递。首个另一副本开链距 $P_*$ 至少为 $r$，整条接触路径经过的空间点集有至少这样的直径。这不要求由某个单独的大环完成传递。

式 (3)–(6) 没有排除长距离的间接接触，也没有排除 $z\mathcal L^2$ 有正下界。若沿所选列能排除 (6) 的传递而 $\mathcal L\le C M/h$ 不变，就能把场下界加强到 $M^3\ge c h$。单靠这一加强仍不足以排除两阈值分开。
