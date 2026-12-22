# 两根到面端与不读符号的观察

**研究推导，待复核。** 用[面密度](../reservoir/defect.md)的 W 与牛顿核。$D$ 是开坐标半空间，$S$ 是镜面，$U$ 是开对侧。固定支于 $D$ 的非负光滑紧支窗 $g$，取两端均为 $g$。记
$$
                V=G(g,g),\quad H=G(g,\theta g),\quad C=V-H .
$$
在零场有限周期图给定两张镜面的全部真实自旋 $\xi$。记 $A_R(\xi)$ 为普通桥从 $g$ 回 $g$ 且严格留在 $D_R$ 的条件质量。$Y$ 为任一实色，按磁窗单位读。置
$$
     M_{R,Y}=\mathbb E[Y_g\mid \xi],\qquad
     B_{R,Y}=\mathbb E[Y_g^2\mid \xi]-A_R(\xi).
$$

## 有限图的非负性

取 $\mathcal J_{R,Y}$ 为两镜面和整个对侧每点的全部 $Y$ 正交分量。它也给出各点的 $Y$ 绝对值。则
$$
           \boxed{\qquad \mathbb E[B_{R,Y}\mid\mathcal J_{R,Y}]
                                                   \ge0 .\qquad}     \tag{1}
$$
可以在积分中另放对侧或面的实外场，只要求它的 $Y$ 分量同号，正交分量任意。

具体地，给定 $\xi$，在 $D_R$ 侧配对 $Y_g,Y_g$。两腿相接即 $A_R$，剩下的两腿各到一次面，标出各自首次到面以前的步列和时间。设两到达点为 $x,y$，允许相同。到达的最后一步含边权，不在面点扣时间。因而
$$
       B_{R,Y}=\sum_{x,y\in S_R} Y_xY_y
             \int dW_{xy}(\gamma_1,\gamma_2)
                            \frac{Z_{D_R}^{\,q}(\xi)}{Z_{D_R}(\xi)} .
$$
这里 $S_R$ 含两面，$Y_x$ 是含 $\sqrt2$ 的格点色，$W_{xy}$ 为非负裸首段权，含两枚 $g$ 的磁窗单位、逐步的 $J_{ij}/2$、各次停留时间和两段合用后的径向幂。$q$ 在 $D_R$ 内扣去两段的时间。该展开与[单条前缀 (2)](../reservoir/prefix.md#面上的向量)相同，只是固定两枚编号腿并保留共同余图。它不是两份单前缀条件均值的乘积。

乘任意非负 $\mathcal J_{R,Y}$ 读数，按真镜面边缘积分，分母被 $D_R$ 一侧原配分消去。在每对固定前缀后的全图中，再给定所有点的正交分量，$Y$ 符号是铁磁 Ising 图，边强乘各自的实际 $Y$ 绝对值。读数所涉及的半径全部未改。此时 $Y_xY_y$ 的均值非负，允许同号场，故 (1) 成立。去零半径或直接忽略相应符号均可。这里正交分量只在固定前缀以后才向整图扩张，(1) 中的观察不进入 $D_R$。

## 旋转以后的必要条件

取固定正交基的全部色，写
$$
  \overline C_R=\frac1N\sum_{j=1}^N
                        \operatorname{Var}(Y_{j,g}\mid\xi),\qquad
               \Delta_R=A_R-\overline C_R,\qquad
               M_R=(M_{R,Y_j})_{j=1}^N .
$$
则 $\Delta_R\ge0$，对同时旋转镜面自旋不变，且二阶矩有界。确实[条件实场比较](../../continuity/real-wick.md#被标记的一条路)给逐轴方差上界，而 $A_R$ 的二阶矩由[留侧反射](../longitudinal/shadow.md#允许筛选步列的反射界)控制。由[面上磁预测](../polar/box.md#一个半空间)，$\overline C_R$ 及任一单轴条件方差在 $L^1$ 趋于 $C$，$M_R$ 趋于协方差 $H I_N$ 的中心高斯向量。故对任意格距相关的 $0\le F_R\le1$、$F_R$ 为 $\mathcal J_{R,Y}$ 可测，
$$
          \mathbb E[\Delta_R F_R]\le
                       \mathbb E[M_{R,Y}^2 F_R]+o_R(1).             \tag{2}
$$
误差对这些观察一致。

例如若能对每个 $\epsilon>0$ 通过这份观察以任意小的平均绝对误差逼近
$\mathbf 1_{\{|M_{R,Y}|\le\epsilon\}}$，则零场硬命中饱和。确实取 $0\le F_R\le1$，由二阶矩界可把 (2) 两处 $F_R$ 换回指标。于是
$$
     \limsup_R\mathbb E\left[\Delta_R
                   \mathbf1_{\{|M_{R,Y}|\le\epsilon\}}\right]
                                      \le O_H(\epsilon^3).
$$
用旋转不变性对 $Y$ 方向平均。当 $|M_R|\le L$ 时，满足小投影的球面份额至少为 $c_N\min(1,\epsilon/L)$。先令 $\epsilon\downarrow0$，再由二阶矩界及 $M_R$ 紧性去掉 $L$ 截断，即得 $\mathbb E\Delta_R\to0$，从而 $\mu^0_{gg}(\text{触面})\to H$。同理只需在某列 $\epsilon\downarrow0$ 使两处替换误差之和为 $o(\epsilon)$。若对所有 $g$ 成立可用极化恢复不同端窗。

这个判据本身没有给出小投影的逼近。特别是把[大纵场下振幅的预测](../longitudinal/learn.md)用到 $Y$ 这一轴时，若要用投影为零的实场使对侧边缘不动，所取非零场必有变号，(1) 的条件符号论证不能直接保留。


## 只需两根轴的绝对值

取 $Y,Z$ 正交，$\mathcal I_R$ 在两面和对侧保留这两根轴的绝对值及其余分量。它同时属于两根轴可用的观察。写
$$
          J_R=\mathbb E[M_{R,Y}^2-M_{R,Z}^2\mid\mathcal I_R].
$$
对各向同性全图有
$$
  \boxed{\qquad
     \mu^0_{gg}(\mathrm{触面})
                   \ge \tfrac12\mathbb E|J_R|+o_R(1).
          \qquad}                                                   \tag{3}
$$
确实在 $J_R\le0$ 上用 $Y$ 的 (2)，其余用 $Z$，得 $\mathbb E\Delta_R$ 至多是两条件二阶均值的最小值的均值加 $o_R(1)$。多轴时同理可在所有相应的条件均值中取最小值。

在[可积纪录](cone.md)上，这份条件差有非退化投影。令 $v$ 非负、非零、光滑紧支于 $U$，$T=D_{YY^{\mathsf T}-ZZ^{\mathsf T}}(v)$，这里矩阵里的 $Y,Z$ 表相应单位轴。则
$$
       \lim_R\mathbb E[J_R T]=2\alpha\int v(x)(G*g)(x)^2\,dx .
$$
事实上 $T$ 属于 $\mathcal I_R$，且 $\mathbb E[Y_g^2-Z_g^2\mid \xi]$ 与 $M_{R,Y}^2-M_{R,Z}^2$ 的差在二阶范数趋零，条件平方的高矩用磁矩界插值即可。由两侧条件独立换回 $Y_g^2-Z_g^2$，再用[一枚张量的磁链](../tensor/apply.md#结论)。$T$ 的任意固定阶范数有界，故 $\mathbb E|J_R|$ 有严格正的下极限。

## 零场失配时的观察误差

有一条不需要构造小投影指标的定量形式。令 $d_R=\mathbb E\Delta_R$，若一列有 $d_R\ge d>0$，则沿该列
$$
  \liminf_R\inf_{V_R\in L^1(\mathcal J_{R,Y})}
              \mathbb E|M_{R,Y}^2-V_R|>0 .                         \tag{4}
$$
更强地，任意 $\mathcal J_{R,Y}$ 可测的 $V_R$，在该列上关于 $M_{R,Y}^2$ 的依概率估计也不能相合。事实上先取 $L$ 大，利用 $\Delta_R$ 二阶有界和 $M_R$ 紧性使 $|M_R|>L$ 上的 $\Delta_R$ 质量小于 $d/2$。于是
$$
 \mathbb E[\Delta_R\mathbf1_{\{|M_{R,Y}|\le\epsilon\}}]
                                        \ge c_N d\epsilon/L
                  \qquad(0<\epsilon<L).
$$
取 $F_R=\mathbf1_{\{V_R\le 2\epsilon^2\}}$。在 $|M_{R,Y}^2-V_R|\le\epsilon^2$ 时，该测试在左侧的小投影区域恒为一，且只在 $|M_{R,Y}|\le\sqrt3\epsilon$ 时可能非零。由 (2) 和 Cauchy，
$$
      c_Nd\epsilon/L
          \le C_H\epsilon^3+
               C_g\Pr\{|M_{R,Y}^2-V_R|>\epsilon^2\}^{1/2}+o_R(1).
$$
对小的固定 $\epsilon$ 即得正的概率下界。它适用于任意非线性处理的全对侧振幅和横向自旋；并未证明这些资料足够重构投影的平方。
