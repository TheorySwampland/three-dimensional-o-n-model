# 任意弱的全分量高斯记录仍能读出隔离信号

**研究推导，待复核。** 三维最近邻，$N\ge3$，有限零场偶周期，周期足够容纳所用点集及其邻域。$\beta$ 有界，不要求无磁化。用[噪声记录的条件互信息](../../../ising-to-o-n/work/continuity/noisy-path.md)、[隐一个符号的投影平方公式](../../../ising-to-o-n/work/uniform-phase-diagram/center/sign.md)与[两种符号的 Hardy 估计](../polarlog/axis.md#对一个坐标配对)。

令 $S$ 为 $n$ 个位置，$S_r$ 为最大范数 $r$ 邻域。$f$ 只读 $S$ 上固定平面的对数长度 $\ell_i=\log|\Pi_Ps_i|$，$0\le f\le1$，Lipschitz，$f_i=\partial_{\ell_i} f$。给任意整数 $l\ge2$，在 $S_{4l}$ 上作独立标准高斯记录
$$
               Y_i=\sqrt t\,s_i+\zeta_i,\quad 0<t\le1.
$$
有
$$
 \boxed{\quad E\operatorname{Var}(f\mid Y)
             \le C l^3\sum_{i\in S}E f_i^2+
                              C n^2 l^3 e^{-c t l} .
         \quad}                                                     \tag{1}
$$
可只在普通自由图的完全内区 $S_{4l}$ 要求最近邻结构；本文证周期足够大的版本。也可把记录扩到更多位置。

## 给定空间外投影时的粗方差

先令 $D$ 是有限点集。隐去目标平面外的任一实轴 $T$，其余列记 $z$。则
$$
       E\operatorname{Var}(f\mid z_{D^c})
                  \le C |S\cap D|\sum_{i\in S\cap D}E f_i^2 .
                                                                    \tag{2}
$$
在固定外投影后，$D$ 外的输入替换为确定值。可先以单点势 $-M|z_j-z_j^*|^2$ 钉住 $D^c$ 再送 $M\to\infty$，只需外投影的内点值，几乎处处满足。凹单点势在[平方公式 (5)](../../../ising-to-o-n/work/uniform-phase-diagram/center/sign.md#三平方恒等式及方差)中给非负项。

具体记 $m=|S\cap D|$，$m=0$ 平凡。取该公式的确定权 $a_i=1$ 于 $S\cap D$，其余取趋零的正常数使 $\sum a_i\le2m$。记 $u_i=|T_i|$，$m_i=(Ka)_i$，$M_{ij}$ 为该文的四腿项。由[隐轴两枚标号 (2)](../center/metric.md#隐轴的两枚标号)给每点实场 $\lambda a_i$ 再取首个非零阶系数，在 $i\in S\cap D$ 有
$$
     m_i\asymp u_i^2 b_i,\qquad M_{ii}\ge c u_i^4 b_i,
                  \qquad 1\le b_i\le C m .
$$
其中 $b_i$ 为删点后场和邻点条件均值的一阶系数，不读本点 $z_i$，上界也可直接用 $m_i\le C m u_i^2$。取 $w_i=\partial_i\psi$。在本点的一个平面轴 $v=z_i^j$ 上给定绝对值和其它投影，令 $V$ 为 $\operatorname{sgn}(v)w_i^j$ 的条件均值。按上引 Hardy 步骤，在 $i\in S\cap D$ 有
$$
        E[m_i^2 V^2/v^2]\le
             C m\, E[m_i|w_i|^2+M_{ii}\|\partial_i w_i\|^2].
$$
确实原证明中用 $h_i m_i$ 控制 $m_i^2$ 的部分改用 $C m m_i$，用 $M_{ii}$ 控制 $u_i^4 b_i^2$ 的部分改用 $C m M_{ii}$。本点没有钉势，符号配对和单点密度常数不受外场 $M$ 影响。对 $f$ 的导数写为先取 $\ell_i$ 导数，再乘 $v^2/|\Pi_Ps_i|^2$ 和 $1/v$。中间的因子在零到一之间，两种符号相同。两轴求和、用 Cauchy 及平方公式的像稠密性，即得钉住前的一致界。先对光滑截断取外钉极限，再在对数坐标作有界 Lipschitz 逼近并积分外投影，得到 (2)。这里始终保留外部的隐藏符号，未给任意固定的外自旋后直接声称 (2)。

## 两个分离子集

设 $U$ 是一个局部区域，$A,B\subset U$ 两两不交，间距至少 $l$。写 $\mathcal H=(Y,s_{U^c})$。在 $L^2$ 中取
$g=f-E[f\mid\mathcal H]$，$g_A=E[g\mid\mathcal H,s_A]$，$g_B$ 同理。由 $\|g-g_A-g_B\|_2^2\ge0$，
$$
  E\operatorname{Var}(f\mid \mathcal H)
     \le E\operatorname{Var}(f\mid\mathcal H,s_A)
        +E\operatorname{Var}(f\mid\mathcal H,s_B)
        +2|E[g_Ag_B]|.
$$
末项由 $|g_A|,|g_B|\le1$ 和条件 Pinsker，不超过
$C I(s_A;s_B\mid\mathcal H)^{1/2}$。若 $U\subset S_{4l}$，给定 $U^c$ 后，只须考虑在 $U$ 内到达另一侧的路。按[任意精确给定点的标记路 (2)](../../../ising-to-o-n/work/continuity/noisy-path.md#一条带削弱参数的路)及其条件互信息证明，
$$
               I(s_A;s_B\mid\mathcal H)
                 \le C |A||B| e^{-c t l}.
$$
这里先缩小 $c$ 吸收靠近两端的固定步数。所用互信息已经平均了外部精确数据，因而可以把 $U^c$ 中的路线全部剔除。

## 有界重叠的分解

将格点分成边长 $l$ 的不交立方格。取碰到 $S$ 的格为根部的核心格族，$U$ 为其并集加厚 $l$ 的邻域，故 $S_l\subset U\subset S_{2l}$。先以 $s_{U^c}$ 为额外条件。由 Markov 性，只需比较 $S$ 与 $U$ 的直接外邻层给定 $Y$ 后的互信息，仍以 $C n^2l^3 e^{-ctl}$ 上盖。事实上从 $S$ 向外必先走过 $S_l$ 的有记录区。Pinsker 及有界性给
$$
        E\operatorname{Var}(f\mid Y)
                 \le E\operatorname{Var}(f\mid Y,s_{U^c})
                                +C n^2 l^3 e^{-ct l}.
$$

先将所有核心格补成外接长方体。按格面递归切分长方体至各座单格。对每个子长方体，都取它加厚 $l$ 后**与根部 $U$ 的交集**为子区域。各次切分的两个子区域 $U_1,U_2$ 仍并成其父区域 $U'$，而 $A=U'\setminus U_1$ 与 $B=U'\setminus U_2$ 隔着至少 $l$，因在切分方向上分别距分割面至少 $l$。不含原核心格的子长方体若仍碰到根部 $U$，也保留相应的交集。最终至多有 $C n$ 个非空叶格，因为每座原核心格只碰固定数量的加厚叶格。仅有一个非空子区域时它就是整个父区域，无须计费。

因此总计至多 $Cn$ 次有效切分，每次用上一节，$|A|,|B|\le C n l^3$。末端每个区域有至多 $C l^3$ 点，且每点最多被固定数目的叶区域覆盖。末端去掉记录并仅保留区域外的可见投影，方差只增大。逐块用 (2)，求和就得到 (1)。更准确可将首项的 $l^3$ 换成 $\max_x |S\cap(x+Q_{3l})|$。

## 随机稀疏的精确自旋

也可不使用高斯记录，而在 $S_{4l}$ 上以概率 $t$ 独立抽取每个点，读出抽取位置及这些点的精确自旋。(1) 及上一段的局部点数改进仍成立。只须核对互信息的平均上界。按同一[标记路 (2)](../../../ising-to-o-n/work/continuity/noisy-path.md#一条带削弱参数的路)，额外给出的精确点直接使访问它的路无贡献。两个端点若已给出则相应互信息为零。其它情况下，按随机抽取平均，每条路经过记录区中 $h$ 个不同的中间点时只留因子 $(1-t)^h$。对两个集合逐点取互信息链式时，额外给定的点仍然可以在路的上界中去掉。沿用确定条件的证明即可。

## 记录本身的梯度

在 $S_{4l}$ 上用高斯记录，写 $F_u(y)=E[f\mid Y^{(u)}=y]$，$Y^{(u)}=\sqrt u\,s+\zeta$。对 $0<t\le1/2$，有 $u\in[t,2t]$ 满足
$$
        E|\nabla_y F_u(Y^{(u)})|^2
                   \le 2 E\operatorname{Var}(f\mid Y^{(t)}).
$$
确实按[连续高斯观测](../resample/noise.md#证明)，条件方差的平均下降率是
$\sum_i E|\operatorname{Cov}(f,s_i\mid Y^{(u)})|^2$，只在被观测点求和，记录梯度平方期望恰为此数乘 $u$。积分即得。这给出很弱的记录中一份同样有小梯度的近似信号，但该记录的律仍是高维高斯混合。

## 隔离信号的必要条件

若 $\|\nabla_\ell f\|_\infty\le b/R$、$\|\nabla_\ell f\|_1\le b/\delta$，写 $p$ 为导数支撑的概率，则首项至多 $C l^3 b^2 p/(R\delta)$。例如对[隔离信号的平滑层](star.md#同时限制导数的总量和单点大小)，用[有向距离](hinge.md#反向事件同时发生)可取 $b$ 为层数的固定倍。若两事件概率至少 $e^{-D}$，$D=n^{o(1)}$，$\delta>0$ 固定，$R=n^\kappa$，选择 $b\asymp n^{\kappa/10}$，$l\asymp n^{\kappa/5}$，$t=n^{-\kappa/10}$。于是在 $S_{4l}$ 的全分量微弱记录上，就有一个事件与所取单调事件 $E$ 的对称差至多 $C\mu(E)n^{-\kappa/11}$。具体取条件均值的 $1/2$ 水平集即可，平滑层内误差是 $O(\mu(E)D/b)$，(1) 的第二项比 $e^{-D}$ 小任意固定幂次因子。没有由记录可读性直接断言噪声记录本身具有体积一致的谱隙。
