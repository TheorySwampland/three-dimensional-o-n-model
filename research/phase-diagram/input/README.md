# 已有结论与研究入口

两项问题的定义见[研究目标](../ENTRY.md#研究目标)。下列 Lean 链接按结论固定到相应版本。原单元中的数学论证按研究稿使用，引用时核对实际前提和后续修订。[相图交接](../../ising-to-o-n/work/uniform-phase-diagram/handoff.md)概括了两条主线及已经试过的估计。

## 哪些温度必须分清

* [磁化与相分类](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/PhaseDiagram/ScalarDiagram.lean#L42-L52)给出了正温度上的连续性和每个温度的平移不变态分类。它没有确定有序集连通。
* [偶周期磁化率](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/PhaseDiagram/Threshold/Definition.lean#L26-L36)取点积二点函数之和，使用[所有偶边长](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/PhaseDiagram/Threshold/Side.lean#L13)。[端点定理](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/PhaseDiagram/Threshold/Endpoint.lean#L44-L63)给出 $\min\mathcal D_N=\beta_*$，并把周期发散等价为同温度任一平移不变 Gibbs 态的点积二点不可和。[已证方向](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/PhaseDiagram/Threshold/Boundary.lean#L100-L115)是 $\beta_*\le\beta_c$。
* 在 $\beta_*$ 和有序集的每个边界点，[同一组结论](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/PhaseDiagram/Threshold/Result.lean#L55-L94)分别成立。最大磁化为零，平移不变 Gibbs 态唯一且为纯态，二点不可和。这些性质本身没有排除多个这样的逆温度。

只要证明满足 $m_*(\beta)=0$ 且 $\beta\in\mathcal D_N$ 的逆温度至多一个，即可同时解决阈值重合与排除重入。前者利用 $\beta_*$ 和 $\beta_c$ 均满足两条件。若有序集在 $\beta_c$ 右侧有缺口，就有另一个满足两条件的边界点。

## 阈值与重入

[Barez 定理 1、2](https://hexagonmath.org/pdf/2612.07648v1#page=1)在原模型中取与本单元相同的计边和场归一化。可用最大磁化与压强右导数的等式、磁化连续性、平移不变态分类及有限指数子格不变推出平移不变。连续性只给有序集为开集。一般非周期态仍须单独处理。[Goel 的临界定义](https://github.com/david44hello/paper_xy_heisenberg_continuous_transition/blob/89ea0f5e6550058334c6b799cef09db5001f4281/lean/XYHeisenberg/Defs/Model.lean#L288-L299)也取磁化起点。[Graham 定理 1](https://hexagonmath.org/pdf/2612.03136v1#page=2)的 XY 阈值比较要求 $d\ge5$。[Tomar 定理 1.1–1.4](https://hexagonmath.org/pdf/2611.01234v2#page=2)的图类未覆盖三维立方格上的任意两键。

* **XY。** [自由与周期阈值](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/PhaseDiagram/Threshold/Planar.lean#L22-L41)及[有序温区](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/PhaseDiagram/PlanarDiagram.lean#L36-L60)已确定。见[自由磁化率与磁化起点](../../ising-to-o-n/work/xy-threshold/README.md)。原稿中的 $\beta_m$ 指 $\beta_c$。闭区间 $[\beta_\chi,\beta_c]$ 上成立的判据允许区间退化为一点。
* **一般分量数。** [周期阈值](../../ising-to-o-n/work/periodic-threshold/README.md)汇集 $\beta_c\le\beta_*$ 的尝试。[变温比较](../../ising-to-o-n/work/phase-diagram/README.md)针对 $N\ge3$ 的无重入。若两阈值分开，不能据此假定中间所有温度的磁化率都发散。
* **现有充分条件。** [远点的热响应积分](../../ising-to-o-n/work/uniform-phase-diagram/ordering/confinement.md)讨论有限右端的有序分支。所需单侧上界仍待证明。排除这类右端还须与磁化率问题分开验收。

## 任意临界边界

* [局部边界振幅消失](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/Boundary.lean#L173-L184)与全体临界 Gibbs 态唯一等价。现有[两个独立周期下的唯一性](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/LayerBridge/Surface/Result.lean#L64-L81)允许任意格方向，仍然要求平移周期。原稿见[表面阶估计](../../ising-to-o-n/work/os/vector/surface.md)。
* [观测与恢复](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/Directional/Result.lean#L36-L59)把问题归到未条件化记录的同律。给定记录后恢复核相同，仍可能有不同的记录分布。
* [正场判据](../../ising-to-o-n/work/uniform-phase-diagram/boundary/gap.md)和[投影判据](../../ising-to-o-n/work/uniform-phase-diagram/center/scale.md)涉及沿一根轴可逼近的态。[界面分析](../../ising-to-o-n/work/uniform-phase-diagram/boundary/interface.md)还涉及异号无穷簇共存。需要覆盖任意态。
* 自由立方盒固定中心的全列收敛已覆盖 [$N\le4$](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/6c84e6dde82dbf0b4d99fdb52ff03a3145ebd7b1/ONModel3D/StatisticalMechanics/FixedCenter/Result.lean#L60-L68) 和 [$N\ge12$](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/abce72948cc0126041ebdd641efe7f007ecd08b0/ONModel3D/StatisticalMechanics/FixedCenter/Moderate/Result.lean#L24-L45)。后者在任一零磁化温度成立。形式化覆盖外的 $5\le N\le11$ 中，[五平面的研究推导](../work/centerstep/center.md)及[四平面的加强](../work/centerstep/move.md)现给出 $8\le N\le11$，待复核。任意外自旋下的固定中心仍需另证。
* 对 $N=2,3$、$0<\beta\le\beta_c$，[Goel 定理 8.1 和 9.1](https://zenodo.org/records/25484460/files/xy_heisenberg_continuous_transition_v1.pdf#page=15)允许先检验给定绝对投影后的零场符号规格唯一，或直接检验实际自旋的开边图无异号无穷簇共存。XY 要一根轴，三分量要两根不平行轴。对任意 Gibbs 态都满足相应前提尚无结论。[定理 11.1](https://zenodo.org/records/25484460/files/xy_heisenberg_continuous_transition_v1.pdf#page=20)在三维对至少 $aR^2$ 个中心取平均，允许任意外界，未控制指定中心。[该文配套 Lean 声明](https://github.com/david44hello/paper_xy_heisenberg_continuous_transition/blob/89ea0f5e6550058334c6b799cef09db5001f4281/lean/XYHeisenberg/Paper/Statements.lean#L33-L77)中的唯一性要求平移不变，作者[明确列出](https://github.com/david44hello/paper_xy_heisenberg_continuous_transition/blob/89ea0f5e6550058334c6b799cef09db5001f4281/lean/README.md#L19-L25)上述三项延伸未收入该包。
* [Qiu 定理 1.2(ii)](https://arxiv.org/pdf/2612.26587v1#page=4)对 $2\le N\le4$ 将外自旋全部固定为同一向量。空间旋转结论也未给出不同外界下同一局部极限。

## 后续问题

有序相内取周期正方截面，面积为 $A$。[各荷最低能](../../ising-to-o-n/work/uniform-phase-diagram/cylinder/coefficient.md)与[全部低能级及其重数](../../ising-to-o-n/work/uniform-phase-diagram/cylinder/trace.md)是两个不同的结论。原稿对后者覆盖 $N=2,3,4$。研究重入时得到的[长时间谱分离](../work/doubling/filter.md)和[全部偶数横宽](../work/doubling/even.md)将其推广到每个固定有限 $N\ge2$，包括 $N\ge5$，待复核。再到能量 $O(1/L)$、$A=L^2$，由[两层亲和度](../work/doubling/affinity.md)得到[含横向振子的完整谱和重数](../work/doubling/oscillator.md)，覆盖每个固定有限 $N$，待复核。内部不变空间中首激发主项为 $4\pi/L$，横动量零的重数为二，合计十。这些谱结论还没有给出最近邻热响应的符号。
