# 两端反号、逐带扭角与四阶亏损

**研究推导，待复核。** 这里从原仓提交 `55a8da6633c29d04398f16fcf10cbaf8fbcadbae` 的 `research/ising-to-o-n/work/xy-cft/channel/sign.md` 出发。我们需要任意第一轴两端读数的**事件概率比**。关键是固定每端的相对符号后，仍让两端各自的整体符号自由，再比较带内振幅分布。对 $N=3,4$ 能再去掉平面振幅，保留原模型的固定边界配分比。对所有分量还可用单边与回路给出较弱的确定性比较。对所有有限 $N\ge3$ 得到高斯子列所要求的同时大扭角概率。未得足以排除该概率的估计。

## 有限图的两种结论

取有限铁磁单位球面图，密度正比于 $\exp(\sum_e J_e s_i\cdot s_k)$，$e=ik,\ J_e\ge0$，积均匀先验，零场。取两端点集 $A,B$，中间有 $m\ge1$ 个互不相交的分隔带 $C_j$。具体地，图依次分块为
$$
 F_0,C_1,F_1,\ldots,C_m,F_m,\qquad A\subset F_0,\quad B\subset F_m.
$$
只允许块内和相邻块间的边。$C_j$ 仅经其中的 $U_j,V_j$ 分别与前后相接，$U_j,V_j$ 互不相交，记 $I_j=C_j\setminus(U_j\cup V_j)$。下述带内配分函数均取诱导子图，保留直接连接两边界的边。

记 $a_i=(s_i^1)^2+(s_i^2)^2$。给定 $a$，平面角的条件测度 $\mathbb P_a$ 为零场 XY，边强 $K_e=J_e\sqrt{a_i a_k}$。在此 XY 图的 $C_j$ 中，把 $U_j$ 钉在零角，$V_j$ 钉在 $\phi$，记配分函数为 $Z_{a,j}(\phi)$，置
$$
 q_j(a)=\frac{Z_{a,j}(\pi)}{Z_{a,j}(0)},\qquad
 r_j^*(a)=\frac{1-q_j(a)}{1+q_j(a)},\qquad
 \Theta(a)=2\operatorname{atanh}\prod_{j=1}^m r_j^*(a).
$$
各 $q_j\in(0,1]$，由角 Fourier 展开可见。对两端第一轴自旋的任一事件 $E$，令 $E^-$ 表示把 $B$ 读数全部变号后判定同一事件。则
$$
 \boxed{\quad \mathbb P_a(E^-)\ge e^{-\Theta(a)}\mathbb P_a(E),
 \qquad
 e^{-\Theta(a)}=\tanh\left(\sum_j\operatorname{atanh} q_j(a)\right).\quad} \tag{1}
$$
取 $\operatorname{atanh}1=+\infty$。这里事件还可以读 $a$ 和各 $I_j$ 外第一轴的绝对值。

再设 $Q_j$ 是**原 $N$ 分量模型**在 $C_j$ 中钉 $U_j$ 为 $e_1$，钉 $V_j$ 为 $-e_1$ 与 $e_1$ 的配分比。若 $N=3,4$ 且 $E$ 只读两端第一轴，则
$$
 \boxed{\qquad \mathbb P(E^-)\ \ge\
      \left[1-\prod_j(1-Q_j)\right]\mathbb P(E).\qquad} \tag{2}
$$
对两式都可交换 $E,E^-$，也可逐层积分换成非负函数。下文把 (2) 用于任意强度的实场。

## 固定相对符号的估计

给定 $a$，写 $d_i=\cos^2\theta_i$。其先验为独立 $\operatorname{Beta}(1/2,1/2)$。给定 $d$，两轴符号独立，各为零场 Ising，边强分别为
$$
 L_e=K_e\sqrt{d_i d_k},\qquad L'_e=K_e\sqrt{(1-d_i)(1-d_k)} .
$$
在 $A,B$ 分别固定第一轴符号的相对构形 $\alpha,\beta$，即符号为 $S\alpha,T\beta$，两枚整体符号 $S,T$ 留作变量。记这个条件为 $\mathcal D$。设 $r_j(d)$ 是 $C_j$ 中边强 $L$ 的 Ising 将 $U_j,V_j$ 各自接为一点后的两点函数。先证
$$
 |\mathbb E_a[ST\mid d,\mathcal D]|\le\prod_j r_j(d).                \tag{3}
$$

把每块内部求和，得到从 $S$ 到 $T$ 的正矩阵乘积。每条带的矩阵 $M(u,v)$ 以两边界的第一轴符号为指标，内部求和，其余块及相接的边都归入带间及首尾矩阵。对任一正矩阵，记
$$
 D(M)=\max_{u,u',v,v'}\log\frac{M(u,v)M(u',v')}{M(u,v')M(u',v)},
 \qquad h(M)=\tanh(D(M)/4).
$$
若正列向量 $w(t)$ 可微，则 $\partial_t\log(Mw)$ 的振幅（最大值减最小值）至多为 $\partial_t\log w$ 振幅的 $h(M)$ 倍。事实上导数是后者按各行乘 $w$ 归一化后的平均。任两行概率的似然比取值在 $[b,B]$，$B/b\le e^{D(M)}$，且均值为一。总变差至多为 $(B-1)(1-b)/(B-b)\le h(M)$，首个不等式由正部函数的弦界，常数行比另作零处理。

带内 $\log M$ 对二元边界变量超模。直接边给出非负混合差，其余项由固定边界后内部 Ising 对实外场的两点协方差非负以及边强非负得到。因而交比至多为两端分别全正、全负的交比。确实固定 $v,v'$ 时，记 $v_+=v\vee v',v_-=v\wedge v'$，则
$$
 \log M(u,v)-\log M(u,v')
 \le [\log M(+,v)-\log M(+,v_-)]
    -[\log M(-,v')-\log M(-,v_-)] .
$$
第二行改经 $v_+$ 拆开，得
$$
 \log M(u',v')-\log M(u',v)
 \le [\log M(+,v_+)-\log M(+,v)]
     -[\log M(-,v_+)-\log M(-,v')] .
$$
相加即从 $v_-$ 到 $v_+$ 的上下行差，再放宽到常数边界。由同时反号对称，$h(M)=r_j(d)$。其余矩阵仅用 $h\le1$。在末端取 $w_T(t)=e^{tT}$，$t=0$ 时首端对数导数为 $\mathbb E_a[T\mid S,d,\mathcal D]$，两值相反，遂得 (3)。

### 平均第一轴平方振幅

下面证明
$$
 \mathbb E_a[r_j(d)\mid d_{I_j^c},\mathcal D]\le r_j^*(a).          \tag{4}
$$
固定相对构形会使带外接线带有挫折。先把 $\mathcal D$ 改成 $\mathcal D_+$，即各端内部符号全同，仍保留两枚整体符号。两种 $d$ 密度均为积先验乘第一轴接线配分函数和第二轴自由配分函数，再归一化。第一轴在 $\mathcal D$ 下接线后各边强为 $\epsilon_e L_e$，$\epsilon_e=\pm1$，在 $\mathcal D_+$ 下均为 $L_e$。前者相对于后者的密度逐坐标不增。事实上
$$
  |\langle \sigma_i\sigma_k\rangle_{\epsilon L}|
             \le\langle \sigma_i\sigma_k\rangle_L .
$$
取正边副本 $\sigma$ 和有号副本 $\tau$，令 $u=(\sigma+\tau)/2,v=(\sigma-\tau)/2$。指数逐边为 $2L_e(u_i u_k+v_i v_k)$ 或 $2L_e(u_i v_k+v_i u_k)$。两副本边自旋乘积的和与差也都有非负展开。独立先验下各单点单项式平均非负，故得比较。对配分比取 $L_e$ 导数即给所需单调性，自环也成立。

$\mathcal D_+$ 的 $d$ 测度满足 FKG 格条件。每一轴配分函数的对数对不同 $d_i,d_k$ 的混合导数非负，由两条 Griffiths 不等式及同一轴各边强的一阶导数同号、混合导数非负得到。这也适用于接线后的平行边和自环。$r_j(d)$ 递增，故由条件 FKG 换成 $\mathcal D_+$ 只增其条件均值。再由格条件把 $d_{U_j\cup V_j}$ 全升至一，取端点时只对配分权作连续延拓。最后将两边界的第一轴各自接线。此步可加入常数强度的正边趋于无穷大，权重比在内部 $d$ 上递增，因为对新边强求对数导数得到的相关函数随原边强递增。

此时带外第一轴不能连接两边界，$A,B$ 各自的接线也不会新建这种路径。带外求和对两枚边界符号均给常数。第二轴因边界振幅为零而断开。于是内层 $d$ 所平均的接线两点函数正是对边界角各取 $0,\pi$ 的 XY 整体符号相关，即 $r_j^*(a)$，证毕。

各 $r_j(d)$ 只读本带，故 (4) 能在 (3) 中迭代，给定 $\mathcal D$ 和全部带内部以外的 $d$ 仍得 $|\mathbb E_a ST|\le\prod_j r_j^*(a)$。在此条件下 $(S,T)$ 的概率表为 $(1+ST\,\mathbb E_a ST)/4$，反转 $T$ 的逐项比给出 (1)。

## 三、四分量时再平均平面振幅

这里只需 $E$ 读取两端第一轴。断言
$$
 \mathbb E[q_j(a)\mid a_{I_j^c},E]\ge Q_j .                         \tag{5}
$$
先记一条任意边界相位的比较。带内 XY 边相位为 $B_e$，边界钉零角，写 $D_e\theta$ 为角差，积分配分函数为 $Z(B)$。则 $Z(B)/Z(0)$ 关于任一 $K_e$ 不增。事实上把
$$
  Z(B)Z(0)\,\partial_{K_e}\log[Z(0)/Z(B)]
$$
写成两份 Haar 积分，用 $\theta=\alpha+\gamma,\theta'=\alpha-\gamma$。这是积 Haar 的满同态，第一份取零相位，第二份取 $B$。指数变为
$$
 2\sum_l K_l \cos(D_l\alpha+B_l/2)\cos(D_l\gamma-B_l/2).
$$
插入项为 $-2\sin(D_e\alpha+B_e/2)\sin(D_e\gamma-B_e/2)$。把 $\gamma$ 换为 $-\gamma$，再展开指数，得到一列非负系数乘实积分平方的和。边界角任意时可把它们移入 $B$。特别地 $q_j(a)$ 逐坐标不增。

给定带内以外的 $a$，取比较测度，权重为
$$
 \prod_{i\in I_j}d\operatorname{Beta}_{1,(N-2)/2}(a_i)
 \ \cdot Z_{a,j}(0)\cdot
 Z^{(N-2)}_{\rm full}\big((J_e\sqrt{(1-a_i)(1-a_k)})_e\big).
$$
末因子为全图上余下分量的自由配分函数。原条件测度再给定 $E$ 后相对这份权重的密度逐坐标不增。确实把平面外部角固定，$E$ 的指示与带外边权都不读内部 $a$，内层平面给出刚才比较的 $Z(B)/Z(0)$，再按外部角正混合即可。

若 $N=3,4$，这份比较权重在 $a$ 上满足 FKG 格条件，包括对两边界 $a$ 的混合差。第一因子以外的两份配分函数分别为同向钉扎 XY 及零场 Ising 或 XY。同向钉扎可接为单点后整体旋转。边余弦均值和协方差非负，XY 情形分别由 Fourier 展开与上述两副本展开（插入两个余弦差）得到。边强的链式法则如 (4)。因此去掉递减的密度比只减 $q_j$ 的均值，再把两边界 $a$ 升到一也只减该均值。此时余下分量断开，平面比取平均恰为 $Q_j$，得到 (5)。

对 $0\le u,v\le1$ 有 $(u+v)/(1+uv)\ge 1-(1-u)(1-v)$。所以 $e^{-\Theta}\ge 1-\prod_j(1-q_j)$。在给定 $E$ 的分布下逐带应用 (5)，结合 (1) 便得 (2)。$N\ge5$ 时上述论证没有给出余下分量所需的格条件。

### 任意分量时保留余下每条边的配分因子

对 $N\ge3$ 可用一份较弱的确定性比较。取 $M=N-2$，令
$$
 A_M(t)=\mathbb E_{\xi,\eta}\exp(t\,\xi\cdot\eta)
$$
为两枚独立均匀 $S^{M-1}$ 自旋的单边配分函数。定义 $\widetilde Q_j$ 如下。两边界置 $a=1$，内部 $a$ 取独立 $\operatorname{Beta}(1,M/2)$，记
$$
 B_j(a)=\prod_{e=ik\ \mathrm{in}\ C_j} A_M(J_e\sqrt{(1-a_i)(1-a_k)}),
 \qquad
 \widetilde Q_j=
 \frac{\int Z_{a,j}(\pi) B_j(a)\,d\mathbb P_{\rm prior}}
      {\int Z_{a,j}(0) B_j(a)\,d\mathbb P_{\rm prior}} .
$$
则 (5)、(2) 和下面的 (7) 均可对任意 $N\ge3$ 把 $Q_j$ 换成 $\widetilde Q_j$。这里仍保留余下分量在每条边上独立积分的贡献。若带内余下分量有回路，一般不能用该乘积计算真实配分函数。

所用比较是对任意零场 $O(M)$ 图
$$
    Z^{(M)}((t_e)_e)\bigg/\prod_e A_M(t_e)
    \quad\text{逐边强不减},\qquad t_e\ge0.                         \tag{5a}
$$
固定一条非自环边，把除该边两端之外的自旋积分掉。去掉该边的权重是端点内积 $z$ 的非负系数幂级数 $\sum b_k z^k$。确实先展开其余边，再对所有内部球面偶矩用配对公式。闭链给 $M$，返回同端的开链给一，异端开链给 $z$。令两端自旋相同可知 $\sum b_k<\infty$，故在 $[-1,1]$ 绝对一致收敛。加入原边 $t$ 后，每个归一化矩 $\mathbb E[z^k e^{tz}]/A_M(t)$ 均随 $t$ 不减。按 $r=|z|$ 条件化，倾斜后的 $r$ 密度相对原律乘 $\cosh(tr)$ 再归一化，随 $t$ 依单调似然比增大。条件矩在偶数阶为 $r^k$，奇数阶为 $r^k\tanh(tr)$，均随 $r,t$ 不减。这证明 (5a)，自环可直接看 $e^t/A_M(t)$。

将证明 (5) 中比较测度的余下分量改为全图单边配分函数的积。原条件测度相对新比较测度的密度仍逐坐标不增，因为 (5a) 由 $t_e=J_e\sqrt{(1-a_i)(1-a_k)}$ 代入后对 $a$ 不增。新比较测度的格条件只用 $\log A_M$ 的单调性和凸性及平面 XY 的比较。重复 (5) 的证明就得 $\widetilde Q_j$。同一论证直接用于带上同向钉扎测度给出 $\widetilde Q_j\le Q_j$。若再去掉 $B_j$，所得比只会更小，因为 $B_j$ 与 $q_j$ 均递减，而只保留 $Z_{a,j}(0)$ 时仍有格条件。

### 还可以保留每条简单回路的正项

在无自环简单图上令 $J_0=\max J_e$，$D=\max_i\sum_{e\ni i}J_e$，
$\kappa=\min_{0\le t\le J_0}(\log A_M)''(t)>0$，正性来自单边内积的方差。将 $B_j$ 换成
$$
 B_j^+(a)=B_j(a)\exp\left(
 \kappa\!\!\sum_{\gamma\subset C_j}
 M^{2-|\gamma|}e^{-D|\gamma|}\prod_{e\in\gamma}t_e
 \right),\qquad t_e=J_e\sqrt{(1-a_i)(1-a_k)} ,                      \tag{5b}
$$
每条无向简单回路计一次。所得比 $\widetilde Q_j^+$ 也可替代 (5)、(2)、(7) 中的 $Q_j$，并且
$\widetilde Q_j\le\widetilde Q_j^+\le Q_j$。

确实，沿用 (5a) 的系数 $b_k$，记 $m_k(t)=\mathbb E[z^k e^{tz}]/A_M(t)$。固定 $e$ 后，(5a) 左侧的对数导数为
$$
 \frac{\sum b_k m_k'(t_e)}{\sum b_k m_k(t_e)}
 \ge\kappa\,\frac{b_1}{\sum b_k}.
$$
逐项取导可用 $|m_k'|\le2$。对每条通过 $e$ 的简单回路 $\gamma$，在去掉 $e$ 的展开中选剩余路径各一份边拷贝，且所有别的接触该路径顶点的边均为零份。不同回路选出的项互不相交，因为从 $e$ 的一端沿唯一的链可恢复整条路径。沿路径内部积分给 $M^{2-|\gamma|}z$，其余部分为删掉回路全部顶点后的配分函数。另一方面 $\sum b_k$ 是去掉 $e$ 并把两端同向钉扎的配分函数，至多为该余图配分函数乘 $e^{D|\gamma|}$。相加即得
$$
 \frac{b_1}{\sum b_k}\ \ge\
 \sum_{\gamma\ni e} M^{2-|\gamma|} e^{-D|\gamma|}
             \prod_{l\in\gamma\setminus\{e\}}t_l .
$$
所以把 (5a) 的分母再乘 (5b) 的全图指数因子后，比值仍逐边强不减。每个回路单项式是正常数或零乘 $\prod_{i\in\gamma}(1-a_i)$，有非负混合差。格条件及升高边界振幅的论证不变，新增因子又随 $a$ 递减，故得所述比较。没有控制这份下界与真实配分比之间的尺度损失。

## 实场给出的有限图尺度

取支在 $A,B$ 的非负权第一轴线性读数 $X,Y$，归一到方差一，相关 $c>0$。令
$$
 M=\frac{X+Y}{\sqrt{2+2c}},\qquad d=1-\mathbb E M^4/3 .
$$
这里的 $d$ 为标量，区别于上节平方振幅。存在与图无关的常数 $C>0$ 使
$$
 \frac{\mathbb E e^{t(X-Y)}}{\mathbb E e^{t(X+Y)}}
       \le \exp(-2ct^2+Cdt^4),\qquad t\in\mathbb R.                 \tag{6}
$$
分子用[有号实场界](../response/ising.md#单层与实场)式 (3)。为逐字满足该页的主向量设定，写 $M=\sum_i u_i s_i^1$，仅留 $u_i>0$ 的点，$w_i=\mathbb E[s_i^1 M]>0$。置 $Y_i=\sqrt{u_i/w_i}\,s_i$，$v_i=\sqrt{u_i w_i}$，则第一轴协方差矩阵非负、有单位正特征向量 $v$ 和特征值一，故范数为一。有号源相对于 $v$ 的逐点比至多 $2|t|$，有正交空轴。分母用 Lee–Yang 乘积，下界为
$$
 \log\mathbb E e^{hM}\ge h^2/2-dh^4/8 .
$$
确实 $\log(1+x)\ge x-x^2/2$，而 $h^4$ 项系数为 $(\mathbb E M^4-3)/24$。取 $h=t\sqrt{2+2c}$ 得 (6)。非平凡有界 $M$ 的 $d>0$，由同一乘积可见。

取 $t^2=c/(Cd)$，记 $H=c^2/(Cd)$。由 (2) 有
$$
 \boxed{\quad N=3,4:\qquad
 1-\prod_j(1-Q_j)\le e^{-H},\qquad
 \sum_j Q_j\le-\log(1-e^{-H}).\quad}                               \tag{7}
$$
例如只用一带就有 $d\ge c^2/(C\log(1/Q_j))$。这要求的是理想固定边界下的原模型配分比，未使用条件振幅涨落控制。

任意 $N\ge3$ 下，把原概率乘 $e^{t(X+Y)}$ 归一化得到 $\mathbb P_t$。由 (1)、(6)，$\mathbb E_t e^{-\Theta}\le e^{-H}$。对 $0<x<H$，
$$
 \boxed{\quad
 \mathbb P\left\{\sum_j q_j(a)\le\operatorname{atanh}(e^{-x})\right\}
 \ \ge\ \mathbb P\{\Theta\ge x\}
 \ \ge\ (1-e^{x-H})^2\,e^{-8t^2}.\quad}                            \tag{8}
$$
首个包含由 (1) 的双曲函数公式。末个不等式先在倾斜测度下用 Markov，再用 Cauchy–Schwarz 与非负源的 Lee–Yang 上界 $\mathbb E e^{2t(X+Y)}\le e^{8t^2}$。

## 高斯子列需要的尾指数

临界点、周期态、$X_R,\Phi_R$ 及 W 沿用[这里的设定](../budget/README.md#设定与缺口)，不假定两个阈值相等。取非负光滑紧支两窗，第一轴归一到方差一。以充分大的偶周期图取对角列，使两窗联合律、相关及四阶矩逼近该态下相应量。考虑联合极限为标准二元高斯、相关 $0<c<1$ 的子列。W 下在各自方差有正下界、相关收敛至此类 $c$ 时即可应用，因为非负组合的四阶 Wick 式和 Lee–Yang 乘积给出高斯律，联合矩母函数在正象限的值决定联合律。分隔带可随图改变，条数也可增加。

对 $x\ge1$，令 $L=2cXY/(1-c^2)$，取 $E=\{L\ge x+\log2\}$。$L$ 是极限高斯密度相对于反号密度的对数比。于是
$$
 \lim\mathbb P(E^-)\le e^{-x}\lim\mathbb P(E)/2 .
$$
而 (1) 给 $\mathbb P(E^-)\ge e^{-x}[\mathbb P(E)-\mathbb P(\Theta\ge x)]$。在极限高斯律下，
$$
 L=\frac{c}{1-c}U^2-\frac{c}{1+c}V^2,\qquad
 U=\frac{X+Y}{\sqrt{2+2c}},\quad V=\frac{X-Y}{\sqrt{2-2c}},
$$
其中 $U,V$ 独立标准正态。只取 $|V|\le1$，再对 $U^2$ 用单自由度卡方右尾下界 $\mathbb P(U^2\ge b)\gtrsim e^{-b/2}/\sqrt{1+b}$，即得
$$
 \boxed{\quad
 \liminf \mathbb P\left\{\sum_j q_j(a)\le\operatorname{atanh}(e^{-x})\right\}
 \ \ge\ \liminf\mathbb P\{\Theta\ge x\}
 \ \ge\ \frac{C'_c}{\sqrt{1+x}}\exp\left(-\frac{1-c}{2c}x\right).\quad}    \tag{9}
$$
这是先固定 $x$ 再取图极限。设 $T_j=-\left.\partial_\phi^2\log Z_{a,j}(\phi)\right|_{\phi=0}$，由[扭转二次界](../../../walsh/finite/opposite.md#任意相位)有
$\Theta\le\min_j(-\log q_j)\le(\pi^2/2)\min_j T_j$。尾积分和 Fatou 引理给出，包括等号情形，
$$
 \liminf\mathbb E e^{\lambda\Theta}
 =\liminf\mathbb E \exp\big(\lambda(\pi^2/2)\min_j T_j\big)
 =+\infty,\qquad \lambda\ge(1-c)/(2c).
$$

### 同一分隔带上的多窗

每端再取任意固定有限多个第一轴线性读数，设联合极限为非退化中心高斯。将两端分别白化再沿交叉协方差作奇异值分解，得到典型相关系数 $c_i\in[0,1)$。则
$$
 \boxed{\quad
 \liminf\mathbb E\Theta\ge\sum_i\frac{2c_i^2}{1-c_i^2},\qquad
 \liminf\mathbb E e^{\lambda\Theta}\ge
 \prod_i\left(\frac{1-c_i^2}{1-(1+2\lambda)^2 c_i^2}\right)^{1/2}.
 \quad}                                                           \tag{10}
$$
第二式取 $\lambda>0$，若有分母不正则右侧解作无穷大。故若存在任意多窗使第一式右侧无界，连均值的统一上界也与该高斯极限冲突。

证明时在有限图选读数空间的有限分割，各格概率为 $p_l$，反号后为 $p_l^-$。由 (1) 有 $p_l^-/p_l\ge\mathbb E[e^{-\Theta}\mid l]$，略去零概率格。对递减凸函数 $F(u)=-\log u$ 及 $F(u)=u^{-\lambda}$，均有
$$
 \mathbb E F(e^{-\Theta})\ge\sum_l p_l F(p_l^-/p_l).
$$
先固定高斯连续集构成的分割取图极限，再用极限对数比 $L$ 的水平分割，宽度趋零、两端截断趋无穷。非平凡时 $L$ 是非常数二次多项式，水平集均为零测。分格平均比收敛到 $e^{-L}$，可用 Fatou（第一式取 $F(u)+u-1\ge0$，求和不变）。白化后 $L$ 为上面各独立二元对的对数比之和，未配对读数抵消。其均值和指数矩恰为 (10) 右侧。

因此对任意固定 $N$，在上述有正相关的子列上，若能控制这一端点指数矩即可排除高斯。对 $N=3,4$，由 (7) 只需找到总和 $\sum_jQ_j$ 有正下界的分隔带。即使所有 $Q_j$ 各自都趋零，总和也可能足够。任意 $N$ 可用较弱的 $\sum_j\widetilde Q_j^+$。尚未证明临界三维最近邻模型有这样的带，也没有从零场平均的扭角估计推出所需的指数矩。这里的 $T_j$ 同时依赖整带的平面振幅和全钉扎边界，不能径直代入无钉扎时的二点界。
