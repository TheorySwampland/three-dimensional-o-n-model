# 强坐标的观测核与 Ising 的线性分类

**局部推导，待复核。** 本页区分[根规格本身](chart.md)、另加坐标的紧更新、以及驻定代数上更高阶的相对互易。这里的虚频指对数长度下不衰减的旋转分量。固定倍率下相应的是单位圆上的非一特征值。

## Ising 中消除虚频的步骤

查 Ising II 的形式化时，零阶的谱分裂可从[强谱定理][strong]向前读。

* [局部层和观测商][spectrum]把一阶更新分成一串有指数尾的局部势。改变一格仪器本身的方向在观测商里被消去，在原方向中另用真实仪器的微分收缩。这里同时需要这两项。仅有商上的分类不能排除未观测方向的振荡。
* [球面值][functional]和[加权局部层][estimate]把观测到的迭代换成周期小格上的物理插入。小球至多碰一格报告，把插入换成球芽时，所碰一格的修正落在仪器方向。
* [周期块展开][block]和[带权求和][weighted]给出有限个正实幂加趋零余项。[逐层取幂][resolve]和[拼装分裂][assemble]利用紧性及观测核衰减，把结论拉回完整坐标。[中心单射][center]再把中心方向接到真实球面能量。
* [驻定弧][stationary]、[逐阶相对恒等式][induction]和[过渡][passage]另管高阶相容。它们不替代以上一阶观测和实际局部层构造。

[strong]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/unique-cft-lean/output/UniqueCFT/Model/Report/StrongSpectrum.lean#L29
[spectrum]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/unique-cft-lean/output/UniqueCFT/Model/Report/Projection/Spectrum.lean#L30
[functional]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/unique-cft-lean/output/UniqueCFT/Model/Report/Projection/Functional.lean#L47
[estimate]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/unique-cft-lean/output/UniqueCFT/Model/Report/Projection/Estimate.lean#L71
[block]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/unique-cft-lean/output/UniqueCFT/Conformal/Radial/BlockSplit.lean#L30
[weighted]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/unique-cft-lean/output/UniqueCFT/Conformal/Radial/Weighted.lean#L42
[resolve]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/unique-cft-lean/output/UniqueCFT/Analysis/Scaling/Resolution.lean#L88
[assemble]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/unique-cft-lean/output/UniqueCFT/Analysis/Scaling/Assemble.lean#L106
[center]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/unique-cft-lean/output/UniqueCFT/Model/Report/Projection/CenterInjective.lean#L54
[stationary]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/unique-cft-lean/output/UniqueCFT/Model/Report/Spatial/ArcStationary.lean#L52
[induction]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/unique-cft-lean/output/UniqueCFT/Model/Report/Spatial/ArcInduction.lean#L37
[passage]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ba3d01dd8aefd43ad/research/unique-cft-lean/output/UniqueCFT/Model/Report/Spatial/ArcPassage.lean#L69

## 在 XY 上可用的替换

[整格势谱 (1)](packet.md#结论)先对真实的有限群不变测试取 $J_{\le3}$。在它的核上投到每个移动小球，各项均已具有大于三的幂。把剩余的单格修正沿下一层继续递推即可，这样不用把非零低能系数对整个周期积分。退回到未取根梯度的势时，低能读数本身有满射和右逆。在[根条件比](letter.md)上，$q$ 满支撑使连续根方向到真实读数的映射单射。故[强图的一阶条件](chart.md#一阶判据)直接给相同的缓增列结论。它们均以基准聚点共形、字母空间上的实际后验和有限群等变性为前提，没有用应力张量的离散实现。

有些坐标只在一步更新后落到这些根读数中。设 $D$ 是某 Banach 空间 $X$ 上的线性更新，存在 $l$ 使 $D^l$ 到紧算子的距离小于一。给出观测 $Q:X\to L^2(q)$，允许另设固定正整数 $m$，满足
$$
       QD^m x=\partial F_x,\qquad
       QD^{m+k}x=\partial\mathcal P^k F_x\quad(k\ge0),
         \qquad F_x\in\mathcal S^B.                                 \tag{1}
$$
只需在 $D$ 的模至少一的广义特征空间上验证。也可把右侧的 $\partial$ 全部删去而观测势本身。假设在这些空间上 $QD^m$ 的核没有非零特征向量。则所有模至少一的特征值为正实数且半单，单位特征空间线性嵌入 $\mathcal E_3$。

确实，紧扰动假设保证这些谱点均孤立且广义特征空间有限维，可按[有限维谱约化](../exit/linear.md#只需有限多条方程)处理。给定任一特征向量，(1) 的左侧是它的非零观测乘一个几何序列，右侧只有有限正实幂和衰减余项。同模的有限幂不能取出非恒定相位，故特征值只能是 $\gamma_\lambda$ 之一。长度二的 Jordan 链会在所测特征向量上出现非零一次项，仍与幂展开矛盾。最后对固定向量，观测只剩能量三的项，$QD^m$ 已单射。若还含反向方程 $p_j=Cg_j+M p_{j+1}$，在只看双向缓增解时，假如齐次方程没有非零缓增解，则由 $g_j$ 常值可令 $p_{j+1}-p_j$ 满足齐次方程，故也为常列。额外有限偏移约束只能缩小该空间。

## 为什么需要真实微分

只验证一个固定点上的共形核和真实守恒应力，即使给出一个解析紧的局部参数化，也没有指定一阶如何作用。具体地，若一个参数化只要求在实际状态集上表示更新，给参数再添一个实际状态上恒为零的二维坐标，在线性化里让这两个坐标按任意角旋转。紧性、解析性、所有实际核与应力均保持，虚方向上却多出单位圆谱。同理可添长度二的 Jordan 块。这个例子只说明抽象参数化的条件不足，未产生任何有振荡的 XY 轨道。若只在真实归一割线极限上验证[逐列条件](chart.md#一阶判据)，则这种附加坐标本来就在割线上消失。

因此对访问阶段可分开核对三件事。基准后验给出的线性算子已具有实谱分裂。强坐标是否忠实并以同一个后验微分传递，要对原格的实际访问或所用强图另证。即使这一步成立，驻定截断代数上仍有高阶相对互易问题。
