# 保留整片箭头的升温与删边比较

**研究推导，待复核。** 取[真二荷升温窗](warm.md)的全半径单位 $a_R,h_R,\Gamma_R$。令 $P$ 是任意固定个支在 $Q_{LR}$ 的一、二荷窗及其共轭之积，各窗按上述单位定标，窗幅至多一，$P=1$ 亦允许。下文先取非负位置系数。格边的两个有向次数分别为 $n_e^+,n_e^-$，$N_e=n_e^++n_e^-$，$I_e=n_e^+-n_e^-$。用 $[P;\cdot]_J$ 表示由 $P$ 展开成的有源箭头正测度，保留磁标签位置，除以该图的真空配分。$J$ 为零场自由图的耦合，$0\le J_e\le\beta_\chi$。

## 紧支改温不需柱假设

给 $M\ge1$。若 $J,J'$ 只在 $Q_{MR}$ 内部边不同，变动的每条边上两者都不小于 $\beta_\chi/3$，且耦合差逐边至多 $\tau$，则即使读出**全部箭头**，也有
$$
       \boxed{\quad
         \|[P;\cdot]_J-[P;\cdot]_{J'}\|_1
                        \le C_{P,L}\min(1,\tau M^2\Gamma_R).
               \quad}                                                \tag{1}
$$
这里及下文 $\|\cdot\|_1$ 是正负两部质量之和。直接传给整图的有限局部读数，也可先在有限自由图上工作后穷竭。

确实，沿两表间的直线变化，写当前切向量 $b_e$，$|b_e|\le\tau$。记 $H=\sum b_e\cos\nabla_e\theta$。对任意 $|F|\le1$，箭头积分的导数是
$$
         [P;F W],\qquad
         W=\sum_{e:J_e>0} b_e N_e/J_e-\langle H\rangle .
$$
用 Cauchy。在指数中对每份实际耦合以 $J_e e^{z b_e/J_e}$ 替代，求两次原点导数给
$$
 [P;W^2]=
   \langle P (H-\langle H\rangle)^2\rangle+
         \sum_{e:J_e>0}(b_e^2/J_e)\langle P\cos\nabla_e\theta\rangle .
$$
第二项至多 $C_P \tau^2 (MR)^3$。第一项由 Cauchy、[局部偶模板的二荷支配](../../../ising-to-o-n/work/xy-cft/channel/double.md#任意固定半径半周偶读数的全阶二荷支配)和[二荷高矩 (2)](../../../ising-to-o-n/work/large-charge/hardycharge.md#定理)至多 $C_P\tau^2 \Gamma_{\lceil MR\rceil}^2$。纯磁固定矩只需同一二荷高矩和一荷 Wick。由[盒和的外半径比较 (4)](warm.md#六面与步数)，$\Gamma_{\lceil MR\rceil}\lesssim M^2\Gamma_R$，积分即得 (1)。若改动任意 $n$ 条边，按位置使用全格 $K$ 的行和及[局部协方差](../../../ising-to-o-n/work/xy-cft/channel/quadrupole.md)，可直接估计真空的 $[1;W^2]\lesssim\tau^2 nY_{\lceil n^{1/3}\rceil}$。对带源表仍先用包含变动区域的盒子。

## 从远处删边到一张局部箭头表

令 $E$ 为任意有限观测边集，包含在 $Q_{LR}$。令 $F$ 为远处的删边集，两者互离。在图 $G$ 上删去 $F$ 得 $H$。记 $Z$ 为真空配分，设
$$
      \frac{Z_G Z_{G\setminus(E\cup F)}}
           {Z_{G\setminus E}Z_{G\setminus F}}\le e^\omega,
      \qquad
      d\mathcal L_G(\theta_{Q_{LR}})\le
                         e^\omega d\mathcal L_H(\theta_{Q_{LR}}).
                                                                    \tag{2}
$$
则对任意 $\eta\in(0,1)$，有
$$
       \boxed{\qquad
         \|[P;\cdot]_G|_E-[P;\cdot]_H|_E\|_1
                             \le C_{\eta,P,L}\,\omega^{1-\eta}.
             \qquad}                                                \tag{3}
$$
箭头限制到 $E$，全部磁标签保留。若 $P=1$ 可取 $\eta=0$。$E$ 的大小和形状不影响常数。

事实上给定原荷 $q$、在 $E$ 上的一张箭头表 $m$，公共步权以外的 $G$ 因子是
$$
      \frac{Z_{G\setminus E}}{Z_G}\,
                  \langle z^{q-\partial I(m)}\rangle_{G\setminus E}.
$$
$H$ 的同一末项不大于 $G$ 的，由 Ginibre 对任意整数荷成立。故
$$
                         [P;\cdot]_H|_E\le e^\omega[P;\cdot]_G|_E .
$$
这也解释了它和 (2) 里角边缘的两个方向。考虑 $\omega\le1$。负部已受 $C_P\omega$ 控制，所差只剩总质量 $\langle P\rangle_G-\langle P\rangle_H$。由 (2) 两角边缘的变差至多 $C\omega$，两图的 $P$ 均有任意固定阶矩上界，故总质量差至多 $C_{\eta,P,L}\omega^{1-\eta}$。这给 (3)，对一般复窗逐个磁标签先取系数模。若 (2) 的第二式能对保留区域边集的任意内部削弱使用，第一式随之成立。具体在 $G\setminus E$ 与 $G\setminus(E\cup F)$ 上应用第二式，对 $E$ 的全组正角权积分即可。

## 两处固定端输入

使用[零散柱界选择](dose.md#共同选列)。以下先固定 $M\gg L$，再取格距充分小。两张任意删弱图 $G,G'$ 在 $Q_{MR}$ 内部一致时，任给 $\eta>0$，
$$
        \limsup_R\|[P;\cdot]_G|_E-[P;\cdot]_{G'}|_E\|_1
                               \le C_{\eta,P,L} M^{-1+\eta}.         \tag{4}
$$
只需沿母尺度与远尺度各有一枚可用柱。取一枚较大固定倍的母尺度 $r_0=C_L R$，以及一处 $I_j=1$ 的外半径 $r=2^jR< MR/4$。可把 $r_0$ 改用固定分片支付。按[两端点比较 (2)](../shell/checkpoint.md#两个端点)，从 $Q_{LR}$ 到 $Q_r$ 的出边端点集合的曲率至多 $C_L (R/r)^{1/2}$。所引文外半径以 $2^{16}$ 乘实际柱半径，正是 (1) 中 $B=2^{16}$ 的约定。先取两组自由接线的点积上界，趋零时换曲率只损失常数，增边至临界即可用于任意删弱图。若 $L$ 大，内盒拆成有限多片，分片中心的外壳可直接按远壳原位置覆盖，各对仍有相同的间距。

删断 $Q_r$ 的出边，由[自由角锁定删边式](../../../ising-to-o-n/work/xy-cft/stress/hole.md#回到删边)，(2) 的第二式对所有内区任意删弱图成立，$\omega\lesssim_L R/r$。两图删后观测的角、箭头边缘相同。取 $j$ 为满足所需间隙的最后标志，因表中标志的间隔为 $o(j)$，有 $R/r=M^{-1+o(1)}$。代入 (3) 即得 (4)。在[全部尺度的柱界](../insertion/period.md)下，直接取 $r\asymp MR$，用[一次切口](../thermal/collar.md#整块与整壳的总变差)还可将 (4) 的指数换为 $-2\gamma+\eta$，其中 $\gamma>1/2$。

特别对两张耦合均在 $[\beta_\chi/3,\beta_\chi]$ 的整格表，若 $\sup_e |J_e-J'_e|\le\lambda/\Gamma_R$，则任意 $\alpha<1/3$ 都有
$$
       \limsup_R\|[P;\cdot]_J|_E-[P;\cdot]_{J'}|_E\|_1
                                  \le C_{\alpha,P,L}\lambda^\alpha
                                    \quad(0<\lambda\le1).            \tag{5}
$$
先将一图在 $Q_{MR}$ 内部改为另一图，用 (1)、(4)，取 $M=\lambda^{-1/3}$。若有足够的固定比例好步，[小接线的严格幂 (1)](../shell/checkpoint.md#结论)也适用于母尺度到所取外标志，因[选列](dose.md#共同选列)保证其间的坏步比例可预定小于 $1/4$。因此在该选列上可取某个 $\alpha>1/3$，即任一 $\alpha<\gamma/(1+\gamma)$，$\gamma>1/2$ 为该文的指数。两图有序与否无关。这里的上极限是对全部局部箭头事件一致的，不要求事件已有连续尺度解释。
