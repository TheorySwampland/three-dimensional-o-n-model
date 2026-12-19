# 从退火方差到三分量模型的磁化连续性

三维最近邻、单位球面自旋、零外场，取 $N=3$。本文给出如下论证。

**定理。** 在每个固定 $0<\beta<\infty$，所有平移遍历 Gibbs 态的磁化长度相同。记此长度为 $m_*(\beta)$。

* 若 $m_*=0$，平移不变 Gibbs 态唯一。若 $m_*>0$，所有平移不变 Gibbs 态恰为给定磁化方向的最大磁化态的混合。$m_*(\beta)$ 在正温区连续。
* 在[周期磁化率端点](endpoint.md) $\beta_*$ 有 $m_*=0$。固定在 $\beta_*$，普通零场自由盒在任意离边界趋于无穷的根点收敛，与偶周期盒、高温侧极限相同。特别地，非零 OS 与 Wightman 重构子列适用于这个自由态。

这里不主张 $\beta_*$ 以上立即出现磁化，也未得到非高斯性。证明有两种稀疏随机模型。对退火模型只在场强相对稀疏强度足够大时使用反射。将结论传至淬火压强后，才能使用三分量的复场无零点定理。

## 一阶退火压强

固定 $\beta$，沿轴 $e$ 写 $X=e\cdot s$。设 $\eta$ 是有最大磁化 $m_*e$ 的[唯一平移不变态](face.md)。给定[有限改动](../embedding/defect.md)的权比 $W$，所有旧边保持严格正，允许两段路径与一条新边。按[淬火延拓](../embedding/quenched.md)的记号，取固定充分大整数 $L$，在 $0<x_1<x_2<x_3<L$ 的开腔中放置一个平移的 $W$，经带符号坐标置换和 $2L$ 周期平移得到全部 $W_a$。设
$$
 l=2L,\qquad \rho=48/l^3,\qquad c=\eta(W).
$$
在原图加场 $h=s\lambda$，同时乘 $\prod_a(1+sW_a)$，单位原格点压强记为 $A_s(\lambda)$，$\beta$ 的原零场压强记为 $p_0$。我们要证，存在 $\lambda_0(W,L)<\infty$，对每个固定 $\lambda>\lambda_0$，
$$
 \boxed{\qquad
 \lim_{s\downarrow0}\frac{A_s(\lambda)-p_0}{s}=\lambda m_*+\rho c .
 \qquad}                                                           \tag{1}
$$
式 (1) 及下文至其证明为止也适用于 $N=4$，只需用[方差比较的末节](activation.md#只用纵轴与点积的版本)和四分量的纵向零长波。以下 $s$ 充分小，$h\le1$，$\lambda_0$ 至少为[方差比较](activation.md)中 $1/\delta$。记退火极限为 $\bar\mu_{s,h}$，周期平均的纵轴磁化为 $\bar m_{s,h}$。

## 整胞反射下的块方差

在 $l\mathbb Z^3$ 的平移和立方群下，退火极限不变。在
$$
 x_i=kL,\qquad x_i\pm x_j=kl,\qquad k\in\mathbb Z
$$
各面反射正。事实上这些面都是腔壁，没有一项改动穿过。用在该面下对称的自由盒穷竭，只纳入完整且成对的窗。给定面上自旋后，两侧条件独立且互为反射。由[公共局部极限](activation.md#公共内窗与空间极限)得到所需的全部反射。特别是面对角无需在普通周期格上证明。

以胞为平移单位，用 $Q_r=[-r,r]^3\cap\mathbb Z^3$，$\Lambda_r=[-lr,lr]^3\cap\mathbb Z^3$。取实的中心化线性自旋读数 $U$，支在 $\Lambda_r$，对以零为中心的带符号坐标置换不变。对 $D>r$ 有
$$
 \operatorname{Var}_{\bar\mu}\left(\sum_{z\in Q_D} U\circ\tau_{lz}\right)
 \le C(1+r)D^5\operatorname{Var}_{\bar\mu} U .                         \tag{2}
$$
用[滑动块红外估计](block.md)即可。其证明只需上面这些反射、胞平移和 $U$ 的自相关趋零。最后一项对每个固定 $s,h$ 由[方差比较](activation.md)式 (1)–(2) 得到。具体地，任意原点集上的纵向或单个横向线性组合都满足
$$
 \operatorname{Var}_{\bar\mu}\left(\sum_i b_i X_i\right)
 \le C h^{-1}\sum_i b_i^2,                                            \tag{3}
$$
对横向把 $X$ 换作 $Y$。这由条件图上绝对协方差行和及方差比较先在有限图证明。$U$ 的平移谱因此有有界密度，界可依赖 $U,h$，��里叶系数趋零。块红外证明中在子格上取间隔 $8(r+1)$，支撑可以越过胞边界，只要反射配对时两块都在开半空间内。(2) 的常数与 $h,s$ 无关。

设 $H_D=\sum_{i\in\Lambda_D} X_i$。取
$$
 U_r=\frac1{|\Lambda_r|}\sum_{i\in\Lambda_r}
                      (X_i-\bar\mu(X_i)).
$$
为精确处理胞边界，在每个以 $lz$ 为中心、宽 $l$ 的闭胞上取权，内部为一，每落在一张端面上乘 $1/2$，记以零为中心的权为 $w_i$。这些胞权平移和为一。令
$$
 A=\frac1{l^3}\sum_i w_i (X_i-\bar\mu(X_i)),\qquad
 B_r=|Q_r|^{-1}\sum_{z\in Q_r} A\circ\tau_{lz}.
$$
(2) 作用于 $A$ 给 $\operatorname{Var} B_r\le C/(1+r)$，横向同样成立。$B_r-U_r$ 点态至多 $C_L/(1+r)$，两种平均只相差归一化与一层边带。固定 $r$ 时，$H_D-\bar\mu H_D$ 与 $l^3\sum_{z\in Q_D} B_r\circ\tau_{lz}$ 至多相差 $C_{r,L}D^2$。因此对任一列 $s_n\downarrow0$、$h_n=s_n\lambda_n$、$\lambda_n>\lambda_0$、$h_n\to0$，若 $\bar\mu_{s_n,h_n}\to\xi$ 局部弱收敛，$D_n\to\infty$，则
$$
 \limsup_n D_n^{-5}\operatorname{Var}_{\bar\mu_{s_n,h_n}} H_{D_n}
 \le C_L(1+r)\operatorname{Var}_\xi
  \left(|Q_r|^{-1}\sum_{z\in Q_r}l^{-3}\sum_i w_i X_{i+lz}\right).        \tag{4}
$$
这里对 $B_r$ 使用 (2) 时取支撑半径 $r+1$。特别地，$\xi$ 下矢量自旋的盒平均方差为 $O_L(1/r)$。

## 回到无改动的纯态

取 (4) 中的列。$\xi$ 是原零场 Gibbs 态，因为固定窗的退火因子一致趋于一。它有胞平移不变性，由[有限指标周期消失](glue.md)可知它对所有平移不变。记 $\xi(s_0)=m e$，由条件铁磁图的场方向单点非负性，$m\ge0$。由 (4) 前的块方差界，空间磁化几乎处处为 $m e$。

还需要把 $\xi$ 分解为**非负同轴场可逼近的纯态**。选充分大的周期盒，使退火边缘沿列趋于同一个 $\xi$。先按激活集平衡律 $\pi$ 抽样，记条件态 $\mu_S$ 在原点的局部律为随机概率，用周期延拓定义任意固定窗口。沿子列设这些随机概率的分布趋于 $\mathcal Q$。则有
$$
 \xi=\int\zeta\,d\mathcal Q(\zeta).
$$
$\mathcal Q$ 在整胞平移下不变。每个固定内窗附近有改动的概率至多 $O_D(s_n)$，由 $q_a\le s_n B$ 即得。故几乎每个 $\zeta$ 都是无改动零场的 Gibbs 态，且是非负同轴场可逼近的。具体地，在每个固定球中无改动的条件下取局部律，仍有同一极限分布，对支撑内每一点用球半径递增的对角列即可。未积分的辅助自旋可保留在远处。

为见 $\zeta$ 几乎处处平移不变，应用[移动根的两副本论证](../os/vector/root.md#移动根定理)。双副本律 $\int\zeta\otimes\zeta\,d\mathcal Q$ 是无相互作用的双份 Gibbs 态，先有胞平移不变性，由[周期消失](glue.md)即有全部平移不变性。给定第一份外尾，第一份局部读数在与第二份配对时可换成其尾投影，这个投影在平移下不变。于是 $\int|\zeta(F)-\zeta(\tau_x F)|^2\,d\mathcal Q=0$。又由 $\xi$ 的确定空间磁化，每个这样的 $\zeta$ 几乎必有同一确定空间磁化 $m e$。由[轴向纯性](../os/vector/branch.md#一轴向有限图极限的纯性)，几乎每个 $\zeta$ 为纯态。

当 $m>0$，由[正磁化态纵向零长波](../embedding/association/longitudinal.md)，对几乎每个 $\zeta$，
$$
 r\,\operatorname{Var}_{\zeta}(|\Lambda_r|^{-1}\sum_{\Lambda_r} X_i)\to0 .
$$
左边由[遍历分量高斯支配](ergodic.md)一致有界。均值相同，故结论传给 $\xi$。再用胞平均与普通平均的 $O_L(1/r)$ 点态误差，(4) 右侧趋零。这证明在 $m>0$ 时，对任何 $D_n\to\infty$ 都有
$$
 \boxed{\qquad D_n^{-5}\operatorname{Var}_{\bar\mu_{s_n,h_n}} H_{D_n}
                \longrightarrow0 .\qquad}                              \tag{5}
$$
这里没有在含改动的模型上假设纵向长波定理。反射与固定盒极限把该定理的结论带到任意增长的盒。

## 温度固定时的零动量估计

令 $V$ 为周期盒体积，边长是 $l$ 的大整数倍，写 $H=\sum X_i$。条件图沿用[激活估计](activation.md)的记号，有
$$
 \frac{h^2}{V}\sum_{ij} d(i,j)^2 K_S(i,j)\le C .                         \tag{6}
$$
这不要求 $S$ 对称。对原格点的实函数 $f$，在辅助点取相邻一端的值。按相应角速度旋转 $X,Y$，外场只加在原格点。令 $D_f$ 为未积分图的对数密度沿各点该转动的一阶导数，约定 $X'=-Y$。两次分部积分给
$$
 \mathbb E_S D_f^2
   =\sum_{\{i,j\}} J_{ij}(f_i-f_j)^2\mu_S(X_iX_j+Y_iY_j)
                        +h\sum_i f_i^2\mu_S(X_i),\qquad
 \mathbb E_S D_f\sum_i f_iY_i=-\sum_i f_i^2\mu_S(X_i).
$$
键和包括辅助点，未加说明的单点和仅在原格上。对 $D_f+h\sum_i f_iY_i$ 用平方非负及 $h\sum_j K_S(i,j)=\mu_S(X_i)$，即得
$$
 \tfrac12 h^2\sum_{ij} K_S(i,j)(f_i-f_j)^2
     \le\sum_{\{i,j\}}J_{ij}(f_i-f_j)^2 .
$$
各轴取基频的正弦、余弦再相加，所有新增键长度与每点总强度有固定上界，故得 (6)。

固定 $M>1$，取 $D=\lceil M/(l\sqrt h)\rceil$。在大周期盒把原格点分成边长 $2Dl$ 的立方块，或沿边用上述胞权分摊，块中心取整胞平移，周期边长可限为 $2Dl$ 的倍数。记每块的纵向和为 $H_b$，则
$$
 \operatorname{Var}_S H\le C\sum_b \operatorname{Var}_S H_b+
                  \sum_{d(i,j)\ge Dl} K_S(i,j).
$$
事实上邻块的条件协方差用两方差平均控制，每块只遇到有界多个邻块。非邻块用[纵横支配](activation.md#条件图)及权非负、总和一。由退火方差比较的上下两侧与 (6)，
$$
 \frac hV\operatorname{Var}_{\rm ann} H
 \le \frac{C h}V\sum_b\operatorname{Var}_{\rm ann} H_b+C/M^2 .             \tag{7}
$$
在矩形划分和闭盒 $\Lambda_D$ 间至多相差 $O_L(D^2)$ 个点。固定 $s,h$ 先取体积极限，右端第一项至多为
$$
 C_L h D^{-3}\big(\operatorname{Var}_{\bar\mu} H_D+D^4\big) .
$$
沿前述趋零列且 $m>0$，由于 $h D^2=O_L(M^2)$，(5) 使它趋零，再送 $M\to\infty$。若 $m=0$，直接用激活方差上界和[条件图](activation.md#条件图)式 (2)，左端至多是 $C$ 倍的退火磁化。

对于取体积极限时的边长选择，也可在任意周期盒中从同一原点开始分块，留下宽度 $<2Dl$ 的余带。余带上的和式由 (3) 的有限图版本得方差至多为 $C/h$ 乘余带体积，对总和用方差和的两倍作上界，余项随体积极限消失。因而
$$
 \lim_{\substack{s\downarrow0,\ h\downarrow0\\ h/s>\lambda_0}}
       \limsup_{V\to\infty}
           \frac hV\operatorname{Var}_{\rm ann}H=0 ,                     \tag{8}
$$
其中内层取任意边长为 $l$ 倍数的周期立方体。上述子列论证对每一列都可用。


## 支撑斜率与延拓

任取 $\lambda_0<\lambda_1<\lambda_2<\infty$。有限周期盒的纵轴磁化之差等于
$$
 \int_{\lambda_1}^{\lambda_2}
    \frac{s\lambda}V\operatorname{Var}_{\rm ann,s\lambda} H\,
       \frac{d\lambda}{\lambda}.
$$
被积函数相对于 $d\lambda/\lambda$ 一致有界。先取体积极限，磁化趋于胞平均，用反向 Fatou 及 (8) 得
$$
 \bar m_{s,s\lambda_2}-\bar m_{s,s\lambda_1}\longrightarrow0 .             \tag{9}
$$
另一方面，在 $\eta$ 中用 Jensen，对周期盒边界付表面积误差，得
$$
 \frac{A_s(\lambda)-p_0}{s}\ge
 \lambda m_*+\rho c-O_W(s).
$$
反向在有限周期退火态中对权比的倒数用 Jensen，再取体积极限，得
$$
 \frac{A_s(\lambda)-p_0}{s}\le
 \lambda\bar m_{s,s\lambda}+\frac1{l^3}\sum_{a\text{ 在一胞内}}
                        \bar\mu_{s,s\lambda}(W_a) .                     \tag{10}
$$
故每一固定 $\lambda>\lambda_0$ 都有 $\liminf_{s\downarrow0}\bar m_{s,s\lambda}\ge m_*-C_W/\lambda$。(9) 允许在右端令 $\lambda\to\infty$ 而在左端保留任何固定 $\lambda>\lambda_0$。每个极限本来就为原平移不变 Gibbs 态，所以胞平均趋于 $m_*$，由[支撑面唯一性](face.md)局部律趋于 $\eta$。代回 (10) 即为 (1)。

现在使用[淬火压强延拓](../embedding/quenched.md)。它在强度 $s c/(1+s c)$ 的独立改动下比较两种压强。由 (1)，任意平移不变纯 Gibbs 态 $\nu$ 都满足 $\nu(W)\le\eta(W)$。对每个允许的 $W$ 分别选胞和正轴区间即可。由[有限改动分离](../embedding/defect.md)，$\nu$ 的磁化长度必为 $m_*$。这段延拓使用三分量图的 Lee–Yang 性质；退火压强本身只沿实轴估计。

## 态分类与临界极限

给定磁化长度 $m_*$ 后，方向一旦确定，纯态由[支撑面定理](face.md)唯一确定。零向量时所有平移不变态已经唯一。平移遍历分解即得所述混合分类。若 $\beta_n\to\beta>0$，在各温度取沿同一方向的最大磁化态。这些纯态在极限中仍平移混合，因为[块最大相关界](maximal.md)一致适用，且极限满足 $\beta$ 的 Gibbs 条件。因而任何聚点磁化长度都等于 $m_*(\beta)$，即证连续性。

特别在 $\beta_*$，存在[高温侧的零磁化纯态](../os/vector/fixed.md)，故 $m_*(\beta_*)=0$。由[正场收敛与去边](../ising-ii/positive.md#回到零场)，在该温度的一切普通零场自由或周期局部极限均为同一个态，无须移动中心。于是[非零重构](endpoint.md)可固定在这里的自由态。若使用固定角边界，先在全图加正场，内部磁化只增，体积极限后送场趋零亦得零。此处单调性只涉及非负同轴场，可由[两块振幅](../os/vector/cluster.md#振幅单调差与正链权)得到。
