# 触面根的局部极限在普通端点必须分成两部分

沿用[触面点的有限势](foldpotential.md)的三维最近邻 XY 记号、自由态、取极限顺序与假设 $G_{0z}\le Cg(z)$，其中 $g(z)=(1+|z|_\infty)^{-3/2}$。取该定理的 $\delta$，在触面局部时间选根的任意局部弱极限中，写
$$
 T_l=l^{-3/2}\sum_{l\le |z|_\infty<2l}\mu_z,\qquad
 U_\infty=\sum_z g(z)\mu_z .
$$
本页证明存在仅依赖模型和 $\delta$ 的 $c,C>0$，使所有整数 $l\ge1$ 有
$$
 \boxed{\qquad {\bf E}^{\rm root} T_l\ge c,\qquad
 {\bf E}^{\rm root}T_l^2\le C .\qquad}                               \tag{1}
$$
特别地，结合[有限势定理 (3)](foldpotential.md)，
$$
 \boxed{\qquad 0<c'\le{\bf P}^{\rm root}(U_\infty<\infty)
                         \le 1-c'<1 .\qquad}                        \tag{2}
$$
因此，若能证明对应触面根的任意一个局部弱极限对换根遍历，则普通二点不可能有上述全尺度上界。这里“换根遍历”只要求在所有正权点之间移动原点不变的事件均有概率零或一。没有假设原始自旋态的平移遍历性可以传给这种稀有事件下的根律。

## 下界

取 $x\ne y$ 在相同宏观深区 $E_R$，$|x-y|_\infty\le 2l$，固定 $l$ 后取 $R\gg l$。由[触面标记比较 (11)](../sector/residue/third.md)，记 $y'=\vartheta y$，
$$
 \mathbb E\Lambda_y\Lambda_x
   \ge \tfrac12\langle z_x^2\bar z_y\bar z_{y'}\rangle .
$$
此处先在有限自由盒使用点镜面反射的标记比较，再过自由体积极限。由[背景矩阵 (2)](../switch/background.md)，$1-H_{uv}(x)/(G_{xu}G_{xv})$ 是范数不超过一的向量的 Gram 矩阵。因此
$$
 H_{y,y'}(x)\ge G_{xy}G_{xy'}\left(1-\sqrt{1-K_{xy'}/G_{xy'}^2}\right)
              \ge c_1 R^{-3/2} g(x-y).
$$
末步用[有限势文 (2)](foldpotential.md)中的端点二点下界 $K\asymp G^2$。这补上了[触面三标记](../sector/residue/third.md)末段在此端点所需的跨尺度一阶下界。对于至少 $c_\delta R^3$ 个 $x$，整个 $x+Q_{2l}$ 都在 $E_R$。对 $y$ 在 $x$ 的环带内求和，再对这些 $x$ 求和，除以 $\mathbb E\sum_{E_R}\Lambda_x\asymp_\delta R^{3/2}$ 和 $l^{3/2}$ 即得 (1) 第一式。

## 上界与极限

在同一深区，设 $y,w$ 均在 $x$ 的同一环带。取 $A=l^{-3/2}, B=R^{-3/2}$。由[触面三标记 (10)](../sector/residue/third.md)，
$$
 \mathbb E\Lambda_x\Lambda_y\Lambda_w
       \le C_\delta B\left(A^2+A g(y-w)\right).
$$
这里所有跨面二点都至多 $C_\delta B$，$G_{x,\vartheta x}\ge cB$，而 $G_{xy},G_{xw}\le C A$，故所引估计适用，包括 $y=w$。若在有限盒工作，先固定全部位置，取盒足够大使下界仅缩小一半即可。对 $y,w$ 求和，用 $\sum_{Q_{4l}}g\le C l^{3/2}$，得至多 $C_\delta B l^3$。按根律归一，得到 (1) 第二式。每个固定 $l$ 的两项测试均为有界连续的有限坐标函数，故两个估计都传入任意根极限。

由 Cauchy–Schwarz，$\Pr(T_{2^j}\ge c/2)\ge c^2/(4C)$ 对所有 $j$ 成立。故以至少这个概率有无穷多个此类壳，必有 $U_\infty=\infty$。这给 (2) 的上界，下界见[有限势定理](foldpotential.md)。有限势事件在任何有限平移下不变，因为平移前后的 $g$ 逐点可比。因此 (2) 强制每个根极限均不满足前述遍历性。本文未排除这种分解，也未涉及任意无界缓变因子的情形。
