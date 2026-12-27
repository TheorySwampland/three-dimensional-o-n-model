# 被动段再切一步，零场无序带按两个步数的几何平均定标

研究推导，待复核。三维最近邻，三、四分量，键强在正紧区间。先取偶立方周期，$h=0$。令 $S=\chi_0$ 为各向同性 $\kappa$ 的单实色磁化率，$L_*$ 为从 $\Sigma$ 至 $\Sigma$ 的实际单色开路的平均步数，$\Sigma$ 是全一窗。这是[带场宽度](width.md)的连续零场值。真实易面图两活动键为 $\kappa+q$，剩余键仍为 $\kappa$，活动磁化率记 $\chi_q$，$q\ge0$。则
$$
 \boxed{\quad
        0\le 1-\frac S{\chi_q}
                    \le C(q L_*+q^2 S L_*) .
          \quad}                                                   \tag{1}
$$
若 $\kappa\notin\mathcal D_N$，同温下的零场[真实活动有序边界](gate.md)因此有
$$
        \boxed{\quad Q_0(\kappa)\ge c (S L_*)^{-1/2} .\quad}         \tag{2}
$$
这里 $S,L_*$ 取零场周期极限。特别若 $S/L_*$ 发散，较只用 $1/S$ 有幂次增益。本页不用任何关于二荷包络的假设。

## 两根等强的被动轴

四分量用原易面图，三分量先用[分开两轴 (3)](splitwidth.md#先将两活动轴分开)，只把 $X$ 增加 $2q$，$\chi_q$ 至多为这张图的最强轴磁化率。把这两张图统一记为活动强度 $\gamma=\kappa+s$，活动块是一或二根最强空轴，等强被动块是两根空轴 $W,Z$。用
$$
 z=\kappa/\gamma,\quad \chi=E X_0 X_\Sigma,\quad
                      \sigma=E W_0W_\Sigma .
$$
$\mathbf E$ 按活动轴 $X$ 的两端 $\Sigma$ 的整路归一，$D$ 为总步数。记 $a$ 为活动平方半径表，尖括号表给定它以后的角均值，实号图也称作角图。定义
$$
 \begin{aligned}
  F_i &=\langle X_i X_\Sigma\rangle ,\\
  P_l &= \kappa\sum_{v\sim w\ {\rm 有向}}
                        \langle W_l W_v Z_w Z_\Sigma\rangle ,\\
  G_l &= \sum_v\langle W_l W_v Z_v Z_\Sigma\rangle .
 \end{aligned}
$$
其中 $P_l$ 是被动 $W$ 路从 $l$ 至 $\Sigma$ 的总步数质量，在指定的一步将终段转为 $Z$。$G_l$ 在角圆周是同一点两枚正标签和两枚负标签的荷矩之和乘 $1/8$，故随 $a$ 不增。$F_i$ 随 $a$ 不减，表有 FKG 格条件，两块条件独立，见[同一格条件](../stream/torque.md#带有方向的-ward-式)。

## 在被动段内再切

按[终点续路 (1)](age.md#终点真有续路时的改权)的反向，把从起点到第 $j$ 次停留的整段按弱键计价，续路第一步保留活动色。在弱段内任选一步切开。精确地，
$$
 \begin{aligned}
      \chi\mathbf E z^D &= \sigma\le S,\qquad S\le\chi ,\\
      \chi\mathbf E[D z^D]&= E P_0 ,\\
      \chi\mathbf E\sum_{j=0}^{D-1} j z^j
                       &=6\gamma E[F_0 P_{e_1}] .
 \end{aligned}                                                     \tag{3}
$$
前两行将整条 $X$ 路转为 $W$。第三行在第 $j+1$ 步删一个有向副本，起点到其前的 $j$ 步全部由 $z^j$ 转为弱色，在所指定的另一步前后分别取 $Z,W$，真起点用 $Z$。第 $j+1$ 步之后保留 $X$，真终点同色。三段各有一对该色标号，真空无场，故配对互逆。吸收两个删边的阶乘后即为右端，六方向和利用平移与立方对称。最后给定半径表只将两个独立角块写成乘积。

用[近邻实标签移动](triangle.md#沿路长度的二阶矩)，有
$$
     E P_0\asymp E G_0,\qquad
            E[F_0 P_{e_1}]\asymp E[F_0 G_{e_1}] .
$$
这两个比较在恢复实际球面后进行，六枚标签至多每色两枚，故不涉及某一根指定路上未知的点次数。由表的反向单调和增 $s$ 的表序，
$$
       E[F_0 G_{e_1}]\le \chi E G_0,\qquad
                    E G_0\le E_0 G_0\lesssim S L_* .
$$
最后一步在各向同性图反向移一格，用 (3) 第二行在 $z=1$ 的值。因而
$$
    \boxed{\quad
        \mathbf E\sum_{j<D} j z^j\lesssim S L_*,
          \qquad\mathbf E[D z^D]\lesssim L_* .
         \quad}                                                    \tag{4}
$$

恒等式
$$
     z(1-z^D)=(1-z)D z^D+(1-z)^2\sum_{j<D}j z^j
$$
与 $z$ 有正底给出 $1-\sigma/\chi\lesssim sL_*+s^2 S L_*$。用 $\sigma\le S$，三分量再用 $\chi_q\le\chi$，得到 (1)。

由[零场步数极限](../disorder/duration.md#确定一次矩)，$\kappa\notin\mathcal D_N$ 时 $S,L_*$ 都有有限正极限且 $L_*\lesssim S$。于 $q\le c(S L_*)^{-1/2}$ 取充分小的 $c$，由 (1) 得充分大周期的 $\chi_q$ 有界，按[实际活动场割线](../stream/torque.md#保留被动场和撤去被动场)得 (2)。同理若 $\alpha\in\mathcal D_N$ 满足[任意小减弱被动键后有序](gate.md)，则在它左侧每个可和点 $\kappa$ 有 $(\alpha-\kappa)^2 S(\kappa)L_*(\kappa)\gtrsim1$，常数在固定正紧段上一致。

## 有场时的精确缺口

现在只在 $Z$ 轴加 $h>0$。保留图和符号，重新按有场定义 $S,L_*$。将 $P_l,G_l$ 中的 $Z_\Sigma$ 改为常数 $1/h$，则 (3) 完全保持。确实 $W_l,W_v$ 互接，另一枚 $Z$ 读数必须连到一枚真实场腿。取走它，可用该段做任意记步。被动 $\sigma=E Z_0/h$，且 $E P_0\le S L_*$ 由[带衰减一次矩](splitwidth.md#单强轴的带衰减一次矩)及四分量相同的恒等式成立。两个实标签移动比较也保持。

若记 $\zeta=Z+\mathrm iW$，则
$$
  4hG_l=\sum_v\left[
    \langle\zeta_v^2\bar\zeta_l\rangle-
    \langle\zeta_v^2\zeta_l\rangle\right],\qquad
   \frac{h^2}{V}\sum_l G_l=\frac1V\sum_v\langle\zeta_v^2\rangle .
$$
第二式对每份表共同转动即得。两项各自随 $a$ 不增，差的单调性尚未证明。特别知道整表平均的单调性不够。若只求 $h>0$ 时首次倍增处的 (1)，充分条件为
$$
                 E[F_0 G_{e_1}]\lesssim \chi S L_* .
$$
对每份表作 $G$ 的空间求和不能用来分开与它相乘的 $F_0$。保留此处的任一因子损失 $T\ge1$ 则相界下界相应除以 $\sqrt T$。
