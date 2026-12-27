# 两份独立真球面副本上的同步正核

研究推导，待复核。三、四分量最近邻模型，活动分量为 $P_i=r_i e^{\mathrm i\theta_i}$，被动为 $Q_i=\sqrt{1-r_i^2}\,v_i$，$v_i$ 是一枚符号或一枚圆周角。两块的各边强度都非负。先取有限自由图或周期图，零场。取两份**独立的完整样本**，以撇区分第二份，各点作 $\theta=\alpha+\eta,\ \theta'=\alpha-\eta$ 的双角变换。

## 有限图结论

令 $U_j$ 为
$$
               \prod_i f_{ji}(r_i)\,
                          \cos\left(\sum_i p_{ji}\theta_i\right)
$$
的任意非负线性组合，$f_{ji}$ 为有界、非负、非降函数，整数荷总和为零。取 $D_j=U_j-U'_j$，两份 $U_j$ 也可同时减同一常数。令 $\mathcal U$ 为各点的无序半径对。取任意实的反号偶函数 $B(\alpha,\mathcal U)$，有界且 $B(\alpha,\mathcal U)B(\eta,\mathcal U)$ 能下降为原角函数。则
$$
       \boxed{\quad
      E\!\left[
        \left(\prod_j D_j\right)
                   B(\alpha,\mathcal U)B(\eta,\mathcal U)
                                  \ \middle|\ \mathcal U\right]\ge0 .
              \quad}                                                \tag{1}
$$
这里的反号偶指 $B(-\alpha,\mathcal U)=B(\alpha,\mathcal U)$。可用任意有限个
$$
      1+t\sum_{\mathbf x}k(\mathbf x)
             \left(\prod_{x\in\mathbf x}r_x r_x'\right)
                     \cos\!\left(2\sum_{x\in\mathbf x}
                                         \sigma_x\alpha_x\right)
                                                                    \tag{2}
$$
的乘积，$t$ 任意实数，$k$ 可变号，$\sigma_x=\pm1$，位置按标签计。需要保留两层内部不变性时，取各词平衡并在两角中取相同因子。尤其可在每个同步位置都取原格磁单位两次，无需条件表重复因子的额外常数。

按[双副本逐点展开](../anisotropy/replica.md#逐点展开)在先验下排序半径，引入独立公平号 $\epsilon_i$，使第一份活动半径取较大者时号为正。每个活动因子的两份径向积分别为 $E_f+O_f,E_f-O_f$，$E_f,O_f$ 是系数非负的偶、奇号多项式。记 $cc,ss$ 为两列新角上同频率的两个余弦或两个正弦的乘积。活动边同向和、活动插入差分别给
$$
                 E_f cc-O_f ss,\qquad O_f cc-E_f ss
$$
及公共正因子。四分量被动块用自己的双角，半径次序相反，边和给 $E_g cc+O_g ss$。总指数作 Taylor 展开，每项只有活动的 $ss$ 可能给负号。各点号积分只保留偶次，两列活动角的积分是同一实积分的平方，乘了额外的 $B$ 后仍如此。活动 $ss$ 个数为奇数时，按 $\alpha\mapsto-\alpha$ 积分为零，故没有负项。被动角的平方不变。

三分量用 $\sigma_i,\sigma'_i$ 表两份被动公平号，$\pi_i=\sigma_i\sigma'_i$。被动边和的半份为
$$
             E_g D_e^+ -O_g D_e^-,\qquad
       D_e^\pm=\tfrac12(\sigma_i\sigma_j\pm\sigma'_i\sigma'_j)
                     =\sigma_i\sigma_j\mathbf1_{\{\pi_i\pi_j=\pm1\}} .
$$
每份乘积对 $(\sigma,\pi)$ 积分非负。负号次数为奇数时由交换两列被动号知其积分为零。故同样得到 (1)。证明只要求 (2) 中的径向权不读排序号。按局部极限可在真实零场全图使用。

## 极限磁场的同步插入

取[定表磁聚点的记号](sand.md)和两份独立真样本。对两列真磁窗共同收敛的耦合，把 (2) 的 $k$ 取为有限个互离光滑小窗的乘积或它们的有界连续组合，以格胞体积及每个位置两根磁腿定标。有
$$
 \begin{aligned}
        r_x r'_x e^{2\mathrm i\alpha_x}&=P_xP'_x,\qquad
        r_x r'_x e^{2\mathrm i\eta_x}=P_x\bar P'_x .
 \end{aligned}
$$
所以极限正是两份独立磁场的同步乘积。确实[未条件化协方差核 (1)](spool.md#旋转每个格胞块的均值方向)在空间 $L^2$ 中强收敛，对每个同步积分先把两场各自在固定小网格平滑，二阶误差按重叠的平方准则趋零。逐色 Wick 及每个积分点至多两条配对边给所有固定阶矩上盖，故可处理任意固定多个乘积。也可按[同步正锥的磁场极限](../../../ising-to-o-n/work/xy-cft/oddgain/neutral.md#磁场极限的正锥)逐项处理。若使用复矩，绝对值窗后的上盖可在单张条件表配对，再按[普通二点矩](unit.md#结论)取表平均，$4\nu<3$ 使每个二点核在空间有严格超过二的可积幂。这一版本不需要全图实色每项 Wick 正性。

特别地，将 $U_1$ 换成内支撑的真实读数列 $V_n$，若它在任一固定比例球外的真实预测有强二阶极限，可在其配对中先投影到足够小的球外。其余因子只在外部，双副本分别独立，故 (1) 可与该极限一同使用。此时 $V_n$ 允许乘任意正的定标及减常数，只要它的差来自本页的锥。**没有先减去随半径表变化的条件均值**。


## 直接用于远端一次项

设 $X,Y$ 是两份上述正锥读数各自中心化，$E Y=0$。取 (2) 中单份括号，以 $G(\alpha)$、$G(\eta)$ 表其非平凡项中 $t$ 的系数。取 $H>0$，$\ell(U)=E[U Y]/H$。由 (1)，
$$
    H^{-1}E[(X-X')(Y-Y')(1+tG(\alpha))(1+tG(\eta))]\ge0
                               \qquad(t\in\mathbb R).
$$
常数项 $2\ell(X)$。对 (2) 中的每个位置表，令 $W$ 为相同位置、带一次实际半径的原角余弦，则
$$
        \prod_x(r_x r'_x)\left[\cos(2p\alpha)+\cos(2p\eta)\right]
                                    =2 W W' .
$$
所以一次项精确为
$$
          4\sum_{\mathbf x} k(\mathbf x)
              \big[E W\,\ell(XW)-E[XW]\,\ell(W)\big].
$$
若沿列 $\ell(X)\to0$ 且二次项有界，一次项趋零。这是[主作用行列式 (2)](../scalar/determinant.md#同步余弦的二次式)使用的同步正性。二次项中每份普通词的半径重数仍与其磁腿相同，故该处两独立局部参考下的固定阶矩计算用相同的配对图即可。本结论只负责正性和同步磁单位；端作用 $\ell$ 的统一有界性需另证。
