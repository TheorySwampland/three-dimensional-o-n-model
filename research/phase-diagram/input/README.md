# 已有结论与研究入口

两项问题的定义见[研究目标](../ENTRY.md#研究目标)。下列 Lean 链接固定在同一版解答。原单元中的数学论证按研究稿使用，引用时核对实际前提和后续修订。[相图交接](../../ising-to-o-n/work/uniform-phase-diagram/handoff.md)概括了两条主线及已经试过的估计。

## 哪些温度必须分清

* [磁化与相分类](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/PhaseDiagram/ScalarDiagram.lean#L42-L52)给出了正温度上的连续性和每个温度的平移不变态分类。它没有确定有序集连通。
* [偶周期磁化率](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/PhaseDiagram/Threshold/Definition.lean#L26-L36)取点积二点函数之和，使用[所有偶边长](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/PhaseDiagram/Threshold/Side.lean#L13)。[端点定理](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/PhaseDiagram/Threshold/Endpoint.lean#L44-L63)给出 $\min\mathcal D_N=\beta_*$，并把周期发散等价为同温度任一平移不变 Gibbs 态的点积二点不可和。[已证方向](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/PhaseDiagram/Threshold/Boundary.lean#L100-L115)是 $\beta_*\le\beta_c$。
* 在 $\beta_*$ 和有序集的每个边界点，[同一组结论](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/PhaseDiagram/Threshold/Result.lean#L55-L94)分别成立。最大磁化为零，平移不变 Gibbs 态唯一且为纯态，二点不可和。这些性质本身没有排除多个这样的逆温度。

只要证明满足 $m_*(\beta)=0$ 且 $\beta\in\mathcal D_N$ 的逆温度至多一个，即可同时解决阈值重合与排除重入。前者利用 $\beta_*$ 和 $\beta_c$ 均满足两条件。若有序集在 $\beta_c$ 右侧有缺口，就有另一个满足两条件的边界点。

## 阈值与重入

* **XY。** [自由与周期阈值](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/PhaseDiagram/Threshold/Planar.lean#L22-L41)及[有序温区](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/PhaseDiagram/PlanarDiagram.lean#L36-L60)已确定。见[自由磁化率与磁化起点](../../ising-to-o-n/work/xy-threshold/README.md)。原稿中的 $\beta_m$ 指 $\beta_c$。闭区间 $[\beta_\chi,\beta_c]$ 上成立的判据允许区间退化为一点。
* **一般分量数。** [周期阈值](../../ising-to-o-n/work/periodic-threshold/README.md)汇集 $\beta_c\le\beta_*$ 的尝试。[变温比较](../../ising-to-o-n/work/phase-diagram/README.md)针对 $N\ge3$ 的无重入。若两阈值分开，不能据此假定中间所有温度的磁化率都发散。
* **现有充分条件。** [远点的热响应积分](../../ising-to-o-n/work/uniform-phase-diagram/ordering/confinement.md)讨论有限右端的有序分支。所需单侧上界仍待证明。排除这类右端还须与磁化率问题分开验收。

## 任意临界边界

* [局部边界振幅消失](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/Boundary.lean#L173-L184)与全体临界 Gibbs 态唯一等价。现有[两个独立周期下的唯一性](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/LayerBridge/Surface/Result.lean#L64-L81)允许任意格方向，仍然要求平移周期。原稿见[表面阶估计](../../ising-to-o-n/work/os/vector/surface.md)。
* [观测与恢复](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/Directional/Result.lean#L36-L59)把问题归到未条件化记录的同律。给定记录后恢复核相同，仍可能有不同的记录分布。
* [正场判据](../../ising-to-o-n/work/uniform-phase-diagram/boundary/gap.md)和[投影判据](../../ising-to-o-n/work/uniform-phase-diagram/center/scale.md)涉及沿一根轴可逼近的态。[界面分析](../../ising-to-o-n/work/uniform-phase-diagram/boundary/interface.md)还涉及异号无穷簇共存。需要覆盖任意态。
* 自由盒固定中心的全列收敛已覆盖 [$N\le4$](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/FixedCenter/Result.lean#L60-L68) 和 [$N\ge852$](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/FixedCenter/Large/Result.lean#L25-L29)。[大分量估计](../../ising-to-o-n/work/uniform-phase-diagram/center/enlarge.md)给出后一个界。仅在典型外界下的平均控制不能替代任意确定性边界。

## 后续问题

有序相内取周期正方截面，面积为 $A$。[各荷最低能](../../ising-to-o-n/work/uniform-phase-diagram/cylinder/coefficient.md)与[全部低能级及其重数](../../ising-to-o-n/work/uniform-phase-diagram/cylinder/trace.md)是两个不同的结论。后者的研究稿覆盖 $N=2,3,4$，推广到 $N\ge5$ 留待后续。本轮不以长柱谱为目标。
