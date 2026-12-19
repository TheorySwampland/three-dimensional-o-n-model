# 自由盒中观测点的平移一致性

下面只选取观测点，不对边界加场，不加试验边，也不对最终的态取平移平均。固定最近邻铁磁球面自旋，在 $\mathbb Z^3$ 上取 $0<\beta<\infty$。用 $\tau_z$ 表示平移。对两律取诱导局部弱拓扑的任一有界度量 $d$，用 $\mathcal I_\beta$ 表示平移不变 Gibbs 态的紧集。

## 移动根定理

令 $\gamma_n$ 是趋向原格的有限盒上的 Gibbs 律，取一列非空有限根点集 $A_n$，满足

* $A_n$ 与盒外的最短距离趋于无穷。
* 对每个固定 $z$，$|A_n\triangle(A_n+z)|=o(|A_n|)$。

记 $\eta_{n,x}$ 是在 $x$ 观察 $\gamma_n$ 的局部律，即把 $x$ 移到原点。可在有限盒外随意延拓以便把它当作全格概率。则
$$
 \boxed{\qquad
 \frac1{|A_n|}\sum_{x\in A_n}d(\eta_{n,x},\mathcal I_\beta)
        \longrightarrow0 .
 \qquad}                                                               \tag{1}
$$
这里允许内区统一逆温度 $\beta_n\to\beta$，也允许根点集的任意固定邻域内耦合一致趋于原格，盒外条件随 $n$ 任意变化。实际只需这些邻域内的 Gibbs 条件核一致趋于相应原格条件核。若只要求在 $1-o(1)$ 比例的根点满足这些局部条件，结论亦同。

**证明。** 在全格概率律的紧空间上取经验分布
$$
 \mathcal Q_n=|A_n|^{-1}\sum_{x\in A_n}\delta_{\eta_{n,x}},
$$
取任意子列极限 $\mathcal Q$。极限几乎处处为 Gibbs 态。确实，固定有限区域及连续柱测试，局部 Gibbs 核等式两侧的差的平方对 $\mathcal Q_n$ 积分趋零，对可数稠密测试同时使用即可。由根点集的平移边界条件，$\mathcal Q$ 是平移不变的**态空间概率**。这一步单独只保证重心平移不变。

考察两份独立取样而共用同一根点的联合律
$$
 \lambda=\int \eta\otimes\eta\,d\mathcal Q(\eta).
$$
它是平移不变的两副本 Gibbs 态，副本之间没有相互作用。由[尾事件与遍历性的定理](../../continuity/glue.md#两份按尾事件对齐的自旋)，在每一边缘，尾事件域与平移不变事件域模零相同。对第一份的实连续局部函数 $F$ 和第二份的 $H$，给定大盒外第一份自旋及整份第二副本，$F$ 的条件均值只依赖第一份盒外，是单副本 Gibbs 核 $\gamma_D F$。于是
$$
 \lambda(F\otimes H)=\lambda((P F)\otimes H),
$$
其中 $P$ 是第一份边缘的尾投影。这由 $\gamma_D F\to PF$ 的反向鞅收敛得到。因 $P$ 是平移不变投影，$P\tau_z F=PF$。故联合律下任一副本单独平移也不改变两份的交叉矩。取 $H=F-\tau_z F$，得到
$$
 \int |\eta(F)-\eta(\tau_z F)|^2\,d\mathcal Q(\eta)=0 .
$$
对可数个平移、稠密可数个测试同时使用，知 $\mathcal Q$ 支在 $\mathcal I_\beta$。到紧集的距离连续，故每个子列极限对该距离积分为零，证明 (1)。

## 普通自由立方体

对半径 $L$ 的普通自由立方体，取 $A_L=Q_{r_L}$，其中 $r_L\to\infty$ 可以任意慢，且 $L-r_L\to\infty$。由 (1) 可取确定性 $x_L\in Q_{r_L}$，使在 $x_L$ 处观察的每个局部极限都平移不变。等价地，这是以 $-x_L$ 为中心，半径仍为 $L$ 的纯自由边界立方体，耦合和边界处理都未改变。可取 $r_L=o(L)$，也可选取子列使这些立方体严格嵌套。对任意固定平移 $z$，
$$
 d(\eta_{L,x_L},\eta_{L,x_L+z})\longrightarrow0 .
$$
所得结论不保证可以在开始时就指定 $x_L=0$。

因此在[周期磁化率阈值](fixed.md#固定端点温度) $\beta_*$ 本身，每个这样的极限都是平移不变、内部 $O(N)$ 不变的可逼近态，必有
$$
 \sum_x \eta(s_0\cdot s_x)=\infty,\qquad
 \sum_{x\in Q_R}\eta(s_0\cdot s_x)\ge c R .
$$
还可直接回到有限自由盒。对上述任意 $A_L$，有
$$
 \lim_{L\to\infty}\frac1{|A_L|}
   \#\left\{x\in A_L:\ \sum_{y\in Q_L}\gamma_L^0(s_x\cdot s_y)\le M\right\}=0
 \qquad (M<\infty).
$$
若有反例，则由 (1) 可在该集合中选一个离 $\mathcal I_{\beta_*}$ 的距离趋零的根点列，取极限，Fatou 给有限磁化率，矛盾。取根点为整个自由盒也成立，只须去掉宽度趋于无穷且占比趋零的边层。特别是每点平均磁化率趋于无穷。这里需要有限零场铁磁图的点积二点非负。

## 单个无磁化极限的判据

在上述经验分布的任一子列极限 $\mathcal Q$ 上，若其重心 $\bar\eta$ 满足
$$
 \lim_{R\to\infty}\bar\eta\left(
         \left||Q_R|^{-1}\sum_{i\in Q_R}s_i\right|^2\right)=0,
$$
则 $\mathcal Q$ 几乎每个 $\eta$ 都满足同一零磁化条件。这由均值遍历定理、(1) 及非负性直接得到。更弱地，若在这些 $\eta$ 中整体磁化二阶矩的本质下确界为零，则也能提取一个零磁化的平移不变极限。这里需要该量对平移不变态的连续性，不能只用上半连续性。由[遍历分量的红外支配](../../continuity/ergodic.md#一任何平移不变态的高斯支配)，对任意平移不变 Gibbs 态 $\eta$，其空间平均磁化 $M$ 满足
$$
 0\le
 \eta\left(\left||Q_R|^{-1}\sum_{i\in Q_R}s_i\right|^2\right)
       -\eta(|M|^2)
 \le C_{N,\beta}/R .
$$
第一步是 $L^2$ 正交投影，第二步先在遍历分量上用无穷格点 Green 核的 $O(1/|x|)$ 界再积分。故 $\eta\mapsto\eta(|M|^2)$ 是连续局部读数的一致极限，在紧支撑上取到最小值。$\operatorname{supp}\mathcal Q$ 中的每个点都能用确定性根点和子列取到。结合[平移不变态分类](../../continuity/sphere.md)，在 $\beta_*$ 所有这些平移不变态的空间平均磁化均为零。
