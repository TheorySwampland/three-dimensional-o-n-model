# 连续角的全部谐波与原格共同差商

**研究推导，待复核。** 取[原格共同差商](grid.md)的三维自由 XY、$\beta_\chi$、$a$、$b_a$、$K$、$L$ 和根 $F_a$。只用单盒的二点平方界，未用标度律或标准柱曲率。以下 $\theta_z$ 指格点 $z\in a\mathbb Z^3$ 上的原始角度。

## 结论

对 $\mathbf j\in(\mathbb Z\setminus\{0\})^n$，置
$$
   f_{n,\mathbf j}(\mathbf p)=\mathbf1_{\{p_i\text{ 互异}\}}\,
                  b_a^n E\!\left[F_a e^{\mathrm i\sum_i j_i\theta_{p_i}}\right].
$$
在 $D_L=\{1/2\le|p|_\infty\le L\}$ 上，以 $\nabla$ 表所有位置共同平移一格再除以 $a$ 的差商，有
$$
   \boxed{\quad
       \left(\sum_{\mathbf j}\|\nabla^\alpha f_{n,\mathbf j}
                                       \|_{L^2(D_L^n)}^2\right)^{1/2}
             \le\big(C(1+K)L(n+k+1)\big)^{C(n+k+1)},
                              \qquad k=|\alpha|.
   \quad}                                                          \tag{1}
$$
颜色换为每点的全部非零整数谐波，不须先截断 Fourier 频率。允许各格差分方向正负混合。格点积分每槽仍付 $a^3$。

## 一张真角表的小保留概率

记 $p_0=a^3 b_a^2$。对边长 $O(L)$ 的盒内有限点集 $E$，各点以概率 $r=t p_0$ 独立保留，报告掩膜和全部保留点真角。参考为同一掩膜加独立 Haar 角，记为 $\gamma_r$。可不作条件化，也可让 $E$ 全在一张整格面 $\Pi$ 的一侧，距该面至少 $\delta\ge a$，$0<\delta\le1$，给定面上及另一侧的一切真角。用 $f$ 记报告密度或相应的条件密度。取
$$
               t=\frac{c\,\delta^2}{(1+K)L^3}
$$
其中 $c$ 足够小，不作条件化时令 $\delta=1$。则
$$
                    E\int f^2\,d\gamma_r\le C .                     \tag{2}
$$
由重合格点在二点平方积分中的贡献，$p_0\le C K a^{3/2}$，故可令 $r\le1$。

在分隔面条件下按[镜像两点的报告密度](../channel/half.md#两个相同的报告位置)，左侧等于
$$
               E\prod_{z\in E}
                 \left[1+r\big(\delta_0(\theta_z-
                                \theta_{\vartheta z})-1\big)\right]
                \le E\exp\left(C r\sum_{z\in E}
                                      s_z\cdot s_{\vartheta z}\right)
                                                                    \tag{3}
$$
其中 $\delta_0$ 对 Haar 归一，$\vartheta$ 为关于 $\Pi$ 的反射。无条件版本使用两份独立副本，镜像点改为第二份中同一位置。该处的逐点替换是有限铁磁图结论。其它对已合并或加正边时，当前点的邻强仍有界，故该对方向平均 $m$ 满足 $m\le1-c'$。[同号矩比较](../../large-charge/ghost.md)把该对的第 $l$ 谐波压到 $m^{|l|}$，非零谐波和至多 $C m$，可被 $e^{Cr s_z\cdot s_{\vartheta z}}-1$ 的期望上盖。各点逐一替换即可。无限自由态可先在有限镜面对称盒中计算，固定角表的密度用有限能量取极限。

右端用[逐分量 Wick](../../os/cluster.md#分量不等式)上盖，所得为 $\det(1-C t B J)^{-1}$，其中 $B$ 为两份位置上 $a^{3/2}\phi_a^1$ 的协方差，$J$ 交换两份位置。由[反射向量估计的二点界](grid.md#反射向量的整体界)，
$$
                \|B\|_{\rm HS}\le C K L^3,\qquad
                    \operatorname{Tr}(BJ)\le C K L^3\delta^{-3/2}.
$$
无条件时该迹为零。取上述 $t$，对数行列式的一阶项和余下二阶以上之和均一致有界，证明 (2)。

## 条件 Parseval 直接给端向量

记 $\mathcal A$ 为上述已知半空间，或平凡事件域。$V$ 为与 $E$ 同侧的任意读数，$|V|\le1$。对加权密度 $N(V)=f E[V\mid\mathcal A,\text{报告}]$，有 $|N(V)|\le f$。在每个固定掩膜上对 $N(V)$ 用 Parseval。支撑恰为给定点集的 Fourier 系数与其余保留位置无关。故
$$
 \begin{aligned}
 C\ \ge E\int |N(V)|^2\,d\gamma_r
   =\sum_{l\ge0}\frac{t^l}{l!}
        \int_{E^l}\mathbf1_{\{\mathbf p\text{ 互异}\}}b_a^{2l}
              \sum_{\mathbf j\in(\mathbb Z\setminus\{0\})^l}
                   E\left|E[V e^{\mathrm i\sum_i j_i\theta_{p_i}}
                                    \mid\mathcal A]\right|^2d\mathbf p .
 \end{aligned}                                                       \tag{4}
$$
分隔面条件下，内层条件期望的二阶范数正是相应反射向量范数，由[整面分隔](../../ising-ii/plane.md)即得。于是允许任意有界同侧乘子的端向量平方积分加全部谐波求和，至多
$$
                  C l!\big(C(1+K)L^3\delta^{-2}\big)^l.             \tag{5}
$$
这一办法避开了对 $\delta_0(\theta_z-\theta_{\vartheta z})-1$ 逐点取绝对值。无条件时 (4) 直接给零阶界，不限制 $V$ 的位置。

## 按固定标签分组

现在重复[单切口与离散交集](grid.md#一条切口上的纯差分)的论证，说明互异限制和无穷多谐波的处理。对任一轴向切口，两端在正负侧各留出 $\delta$ 的余量，所移动的同侧全组中各格点间的互异关系保持不变，另一侧亦然。当 $(m+1)a\le c\delta$，作 $m$ 次差分的全段不可能使两侧不同标签重合。故互异指示精确分为两个端向量内各自的指示。中间同一个转移差商的算子范数至多 $(C m/\delta)^m$，对各谐波成立。平方后对两端分别用 (5)，即有[该文 (5)](grid.md#一条切口上的纯差分)的统一界，现在取值空间为全部 $\mathbf j$ 的 $\ell^2$。在 $(m+1)a>c\delta$ 时直接对每项用无条件零阶估计。

分区截止与[离散交集平移](intersect.md)对 Hilbert 空间值的函数不变。不需要在外推中保持任意两枚标签互异，因为对重合构形已把原函数定义为零。只在上段真正使用转移时才按切口分开各侧的指示。由此得 (1)。
