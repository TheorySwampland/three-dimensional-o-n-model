# Ising I 的四点论证和可迁移部分

## 源码范围

以 [Ising I 的证明仓固定版](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/tree/f339630163792719524599b8a05268244be3bf3a) 为准。通过 `lean-find IsingI Every NonGaussian` 定位一般归一化版，再读该固定提交的源码。下文相对路径均相对这份证明仓。其依赖的 [模型定义](https://github.com/TheoryLandscape/three-dimensional-ising-model/blob/b0f8f6bde4bb6f4f52c6f8f40a605cdbad8f9c8a/QFTModel/Ising3D/Definition.lean#L62) 的提交为 `b0f8f6bd`。这里做的是源码阅读，并未重新编译。所引 Lean 定理只针对 Ising 模型。

* 模型定义的 62–81 行以正边界磁化严格为正的阈值定义临界点，`CriticalState` 要求在此点按自由盒对所有有限柱集取极限。测试函数是实 Schwartz 函数，`NormalizationTest` 还需非负、非零，未要求紧支集。原始磁化带格距的三次方，所乘的 $z(a)$ 是任意确定性正量。
* [六条场论命题](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/Comparator/MagnetizationField.lean#L42) 的 A₁、B₁ 存在量化临界态、网格列、定标、极限和重构。A₁′、B₁′ 对每个固定临界自由态给同一列、同一 $z$ 和同一参考极限与重构，再对各定标测试用其极限标准差倒数 $c$ 改单位，$n$ 点 Wightman 分布乘 $c^n$。A₂、B₂ 固定以上列、任意正 $z$ 与已知非零弱极限，沿原列给混合矩收敛和重构，B 版还给非高斯边际、每个非零非负测试四元组的严格负累积量和非零截断 Wightman 四点分布。B₂ 不包含存在性或网格列唯一性。
* [三条格点命题](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/Comparator/StatisticalMechanics.lean#L17) 中，SM1 对所有正整数盒半径给 $\sum G^2\asymp(\sum G)^2/r^3$。SM2 对所有带标号四元组，包括重合点，给 $cP\le -\kappa_4/2\le P$，$P$ 是三个配对积的最小值。SM3 先固定四个归一化测试，再给依赖测试四元组的正常数，对所有充分小的正实格距，以四个标准差之积为单位给负累积量的统一下界。

## 四点证明

令 $D=-\kappa_4$，$A(x)=\prod_{i=1}^4 G_{z_i x}$，$B_{ij}(x,y)=G_{z_i x}G_{z_j y}+G_{z_i y}G_{z_j x}$。$G$ 在本节为 Ising 自旋的二点函数。有限图中的核心式是

$$
\left(\sum_{x\in S}w_x A(x)\right)^2
\le \frac{3}{4}D\sum_{x,y\in S}w_xw_y G_{xy}^2
\sum_{ij|kl} B_{ij}(x,y)B_{kl}(x,y),
\qquad w\ge0.
$$

见 [FourPoint/Finite.lean 第 201 行](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/FourPoint/Finite.lean#L201)。其 `joint` 为 $D/2$，故源码的 $3/2$ 与上式一致。将 `support/NonGaussianQFT/Current/` 下文件简称为文件名。

1. [SwitchEdge.lean](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/support/NonGaussianQFT/Current/SwitchEdge.lean#L14) 把重数压成零、奇、正偶三态，利用 $\cosh^2J-1=\sinh^2J$，在已占用边上把两份来源奇偶同时翻转而总权不变。`Switch.lean:72` 沿连接切换，`Pairing.lean:53` 把 $D/2$ 认作两个有源流的合图中四端接通的归一化质量。这一步要求二值奇偶代数。XY 的整数方向不具备同一个事件恒等式。
2. `PairingVisit.lean:52–59` 对一份 $ab$ 源流加一份真空流，取完整合图中 $a$ 的分量为访问集合，单访质量为 $G_{ax}G_{bx}$。`Visit.lean:21–75` 披露双真空中 $y$ 的分量，未删图单调性和切换给双访质量上界 $G_{xy}B_{ab}(x,y)$。
3. `CostAvoid.lean:76` 用保留图和全图的配分函数平方比较混合域，`Cost.lean:178` 将一侧单流分量击中另一侧完整双流分量的质量上界控制在 $D$。命中事件只检查第一侧有源流，而计数用两侧各自的完整双流分量。
4. `Explore.lean` 中的分层探索与 `HitSwitch.lean:56` 中避开已查边的切换一起给 [Hit.lean 第 165 行](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/support/NonGaussianQFT/Current/Hit.lean#L165)。从四条独立的 $z_i$ 到 $x$ 的臂出发，三个搭档选择中至少两个能保留一次命中且两完整分量都经过 $x$。故这三种命中带访问质量之和至少为 $2A(x)$。
5. 三个配对的测度作不交和，用命中指示函数和加权共同访问数做 Cauchy–Schwarz。由步骤 3 的总代价至多 $3D$，步骤 4 的一阶矩至少 $2\sum wA$，步骤 2 加独立性给二阶矩上界，合并即得核心式。见 `IsingI/FourPoint/Trial.lean` 及 `Finite.lean:117–215`。

## 向场论传递

`IsingI/Bubble.lean:19` 的 SM1 上界来自带标记盒子的普通和接线命中比较，另需接线层估计及接线腿控制。下界在 `SquareBubble.lean:24` 中只用 Cauchy–Schwarz。不可将 SM1 上界作为任意临界模型的自动性质。

`IsingI/FourPoint.lean:38` 允许各条腿分别有不同的上下界。若在 $|S|\asymp r^3$ 的公共窗口中腿 $i$ 与 $u_i$ 可比，则核心式给

$$
D\gtrsim \frac{|S|^2\prod_i u_i}{\sum_{x,y\in S}G_{xy}^2}.
$$

`Shape/Ordered.lean:18` 和 `Shape.lean:19` 选三个近端尺度 $r$ 与剩余端尺度 $t\ge r$，用窗口和平方泡图把下界变为最小配对的量级。上界使用接通质量至多任一配对积。重合点的 Ising 恒等式 $\sigma_x^2=1$ 见 `Shape/Permutation.lean:119`，XY 单一分量不能照搬。

SM3 在 `Window/Deficit.lean:232` 走独立的公共尺度路线。把四个非负测试的正质量小球放入一个固定物理盒子，格距 $a$ 对应 $R=\lceil a^{-1}\rceil$。所有端头可在同一外部窗口取 $u_i\asymp\chi_R/R^3$，用 SM1 得 $D\gtrsim (\chi_R/R^3)^2$。用其余项非负性把求和限制至这些小球。再由 `Window/Bound.lean:17` 的标准差积上界及 `Gap.lean:17` 得 SM3。若只追求 SM3，可以把四个测试的正质量小球进一步选成两两分离，从而只需固定形状范围的格点下界以及全局符号。

`Window/Transfer.lean:72–104` 在已知全体混合矩收敛及每个测试极限标准差严格正的前提下，把 SM3 沿原列传到极限。确定性 $z(a)^4$ 同乘两侧而抵消。`Every.lean:22–38` 先调用 A₂ 所需的场重构与矩收敛，再用此传递得 B₂。单凭弱收敛一般无法直接传递四阶矩。

## 双向检验

[XY 删环](trace.md) 用可重访开迹替代完整分量，获得同型单访以及常数为 $2$ 的双访上界。[混合耦合比较](mixed.md) 用开迹披露及正内积替代 Ising 诱导子图因子化。可把这一 Hilbert 空间证明反带回 Ising。令 $e$ 为双真空删除所有碰到固定 $W$ 的分量后所得概率空间的常函数 $1$，$u=G^{\mathrm{surv}}_{ax}$，$v=G^{\mathrm{surv}}_{bx}$，端头被删时取零。对 $x\notin W$，切换与删簇给出

$$
\langle u,e\rangle=G_{ax}-L_{ax}(W),\qquad
\langle u,v\rangle=M_{ab}(x\text{ 被访问且避开 }W),
$$

其中 $M$ 为 Ising 两源加真空的访问质量，$L$ 为触及 $W$ 的质量。第一式见 `Survival.lean`，第二式可先在 $x$ 切换而保持所见合图，再披露碰到 $W$ 的双真空分量。$0\le u\le G_{ax}$ 保证 $\|u\|\le G_{ax}$，于是 XY 的范数证明给同样的常数 $2$。Ising 更强的逐样本单调性还给 $(G_{ax}-u)(G_{bx}-v)\ge0$，直接将常数提升为 $1$。这区分了基于范数的共通步骤与 Ising 单调删簇带来的额外强化。
