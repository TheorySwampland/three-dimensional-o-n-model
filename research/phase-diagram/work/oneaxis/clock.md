# 观测隐藏边的点积，积分控制内区的似然梯度

**研究推导，待复核。** 用[四维共同内区下界 (3)](../centerstep/anchor.md#完整四维自旋)。除原有投影以外，再用高斯通道观测隐藏角图的边点积。由球面几何，端标签对数似然关于原投影的梯度，逐点由高斯通道的两份预测之差控制。对观察时间的全部积分只付共同下界的负对数。可用每份投影记录各自的参考律，也可用两张真实图的联合亲和度权。下文梯度都在固定附加记录时取。

## 记录及条件律

取两张有限零场铁磁球面图 $P,Q$，$N\ge5$，共同部分为 $D$，最大度数有界，边强至多 $\beta$。两图对 $D$ 的外接只触及 $B\subset D$。选 $C\subset C'\subset D\setminus B$ 及 $B'$ 如[四维共同下界](../centerstep/anchor.md#完整四维自旋)，令
$$
      K=\pi\kappa_D(B,C')+\frac{\pi^2}{8}\kappa_{C'}(B',C).
$$
在普通柱内带中，若 $D$ 宽 $R$，截面有 $S$ 点，$C$ 及两侧两段缓冲各占固定比例，则 $K\le C_\beta S/R$。在 $D$ 的每点写
$$
         s_i=(z_i,r_i\omega_i),\qquad
         z_i\in\mathbb R^{N-4},\quad r_i=\sqrt{1-|z_i|^2},
                       \quad \omega_i\in S^3 .
$$
先读 $z=(z_i)_{i\in D}$。给定全图相应投影后，余下四维图是边强 $J_{ij}r_i r_j$ 的零场铁磁。由于共同部分上的边强已经固定，且不超过原值，再按外部投影积分，两图给定 $z$ 后 $\omega_C$ 的概率 $P^z,Q^z$ 满足
$$
                     P^z,Q^z\ \ge e^{-K}\,\gamma^z .                \tag{1}
$$
$\gamma^z$ 为只依赖共同部分和 $z$ 的同一概率，可直接用所引证明的两个条件核构造。

对 $C$ 内部的各边 $e=ij$ 加独立的实标准布朗运动 $B_e(u)$，读出
$$
          H_e=\omega_i\cdot\omega_j,\qquad
          Y_e(u)=u H_e+B_e(u),\qquad u\ge0 .
$$
这里额外读的是 $Y(u)$，未直接给出 $H$。取 $C_0$ 为 $C$ 中全体近邻也在 $C$ 的点。对时间 $u>0$，记 $p_u,q_u$ 为 $(z,Y(u))$ 在 $P,Q$ 下的密度，用投影先验和协方差 $uI$ 的中心高斯作参考；$u=0$ 时只用 $z$。置
$$
 \begin{aligned}
   \ell_u&=\log(p_u/q_u),&
   b_{P,e}&=\mathbb E_P[H_e\mid z,Y(u)],&
   b_{Q,e}&=\mathbb E_Q[H_e\mid z,Y(u)],\\
   A_i&=I-z_i z_i^{\mathsf T},&
   \mathcal I_u&=\sum_{i\in C_0}
                    \partial_{z_i}\ell_u\cdot A_i\partial_{z_i}\ell_u .
 \end{aligned}
$$
$A_i$ 给原球面切向梯度的模平方。对各份概率的期望，后文省去自变量 $(z,Y(u))$。

## 三种积分

第一，固定任意内部投影 $z$，给定 $z$ 用 $\gamma^z$ 抽隐藏角再走相同通道，所得期望记作 $\mathbb E_{\gamma^z}$。有
$$
    \boxed{\quad
      \int_0^\infty\mathbb E_{\gamma^z}\mathcal I_u\,du
                 \le C_\beta K,\qquad
      \sup_{u\ge0}\mathbb E_{\gamma^z}|\ell_u-\ell_0|
                 \le 2K+4/e .
      \quad}                                                        \tag{2}
$$
特别可以任意指定 $z$ 的分布后再平均，仍只用右端常数。

第二，记两份真实联合记录的亲和度和归一化几何平均律为
$$
          a_u=\int\sqrt{p_u q_u},\qquad
                        d\lambda_u=a_u^{-1}\sqrt{p_u q_u}
$$
其中积分及密度都用上述相应参考律。则
$$
   \boxed{\quad
      0\le\log(a_0/a_u)\le K,\qquad
         \int_0^\infty\lambda_u\mathcal I_u\,du\le C_\beta K .
     \quad}                                                         \tag{3}
$$
这里是对联合记录归一化，没有把 $Y$ 的条件亲和度损失乘两次。

第三，任意先验在 $P,Q$ 间抽标签 $A$，记混合期望为 $\mathbb E$，
$\pi_u=\Pr(A=P\mid z,Y(u))$。以 $\mathsf H$ 表按自然对数的条件熵，有
$$
    \boxed{\quad
      \int_0^\infty
           \mathbb E\big[\pi_u(1-\pi_u)\mathcal I_u\big]\,du
              \le C_\beta \mathsf H(A\mid z).
       \quad}                                                       \tag{4}
$$
例如等概率抽标签时，$\mathsf H(A\mid z)\le C a_0$，由二元熵函数至多为 $C\sqrt{x(1-x)}$ 得到。此时若 $P,Q$ 是[两端同标签的两图](../centerstep/visible.md#逐份记录的交比)，则 $a_0\le\exp(-q/2+C_\beta S/R)$。式 (4) 本身无需 (1)。

## 固定附加读数的球面梯度

条件于隐藏角，通道的密度为 $\exp(Y\cdot H-u|H|^2/2)$，与 $z$ 无关。固定原投影后，原可见边作用在两份似然中完全相同。故在 $r_i>0$，$i\in C_0$，
$$
       \partial_{z_i}\ell_u
        =-\frac{z_i}{r_i}
              \sum_{j\sim i}J_{ij}r_j(b_{P,ij}-b_{Q,ij}).
$$
只需对共同部分原耦合求导，固定 $\omega$ 时隐藏边作用为 $J_{ij}r_i r_j H_{ij}$。有 $z_i\cdot A_i z_i=r_i^2 |z_i|^2$，所以逐记录成立
$$
        \mathcal I_u\le C_\beta |b_P-b_Q|^2,\qquad
                    \partial_Y\ell_u=b_P-b_Q .                      \tag{5}
$$
小半径没有额外费用。这里无需观测后的角图仍为铁磁。若把 $Y(u)/\sqrt u$ 当作单位噪声读数，关于这份归一读数的梯度模平方为 $u|b_P-b_Q|^2$，在任一有界时间段上也可用于上述三个积分。

## 高斯通道的三个恒等式

固定 $z$ 和任一隐藏角先验 $M$，写
$$
       L_M(u,y)=\int e^{y\cdot H-u|H|^2/2}\,dM,\qquad
          b_M=\nabla_y\log L_M .
$$
$L_M$ 对时间的导数等于 $-\Delta_y L_M/2$。故在 $M$ 的通道下，任意另一份先验 $N$ 满足
$$
   \frac{d}{du}D(M_{Y(u)}\Vert N_{Y(u)})
              =\tfrac12\mathbb E_M|b_M-b_N|^2 .                    \tag{6}
$$
确实在 $Y(u)=uH+B(u)$ 上对 $\log L_M-\log L_N$ 用 Itô 公式，取期望时把 $H$ 换成给定 $Y(u)$ 的 $b_M$ 即得。$H$ 有界，固定有限图和有限时间段时各步均可积。以 $M=\gamma^z$ 分别对 $P^z,Q^z$ 用 (6)，由 (1) 两个熵都至多 $K$，积分并用 (5) 得 (2) 首式。又在 $\gamma^z$ 的输出律下，各对数比的负部期望至多 $1/e$，由 $-x\log x\le1/e$。把 $\ell_u-\ell_0$ 写为这两个对数比之差，得 (2) 次式。

对 (3)，给定 $z$ 后 (1) 的共同下界在任意通道后仍成立，故条件亲和度至少为 $e^{-K}$。再按投影的几何平均权积分，得到 $a_u\ge e^{-K}a_0$。另一方面，关于协方差 $uI$ 的高斯律求平均时，导数对应于 $\partial_u+\Delta_y/2$。它作用于 $\sqrt{L_{P^z}L_{Q^z}}$ 给原函数乘 $-|b_P-b_Q|^2/8$。于是
$$
            -\partial_u\log a_u
                    =\tfrac18\lambda_u |b_P-b_Q|^2 .
$$
积分并用 (5) 即得 (3)。

最后给定 $z$，将 (6) 的 $M$ 逐一取两个标签的角律，$N$ 取它们按给定 $z$ 的标签概率所作混合。按这些概率相加并平均 $z$，左端为条件互信息 $I(A;Y(u)\mid z)$ 的导数，右端恰为
$\tfrac12\mathbb E[\pi_u(1-\pi_u)|b_P-b_Q|^2]$。由互信息至多为条件熵，得到 (4)。以上有限时间估计对时间上界一致，故可送到无穷。

(2) 中的 $\gamma^z$ 随 $z$ 而变。若要把 $\ell_u$ 按该律积分成只读 $z$ 的平滑函数，再对 $z$ 求导，还会遇到参考律的导数。(3)、(4) 用的是附加记录未删前的梯度，也不能直接当作 $u=0$ 的估计。
