# Ising 结果与证明入口

以下链接固定到公开仓库的具体版本。[lean-find](https://github.com/TheorySwampland/three-dimensional-ising--lean-index) 可按模块、名称和跨行声明检索。精确量词与依赖以对应版本的定义和证明为准。例如用 `lean-find IsingI Every NonGaussian` 定位一般归一化版，注意区分同名的方差归一化版。

## I · 非高斯场论

* [磁化场的六条命题](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/Comparator/MagnetizationField.lean#L42)分别处理极限存在、不同测试函数共用一列，以及任意非零弱子列极限的性质。后一种结论本身不给出非零极限的存在。
* [三条格点估计](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/Comparator/StatisticalMechanics.lean#L17)涉及平方泡图、四点比较和四阶累积量下界。推广时写清外腿的自旋分量、投影或求和方式。

## II · 唯一共形极限

* [主定理](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Comparator/Unique.lean#L13)给出全格距收敛。固定同一临界自由态，改用任意确定性的正归一化后，若沿某子列得到非零弱极限，它必为参考场的正倍数，且倍数唯一。见[精确定义](https://github.com/TheoryLandscape/three-dimensional-ising-model/blob/0ba07c4ef6e8796826458b18cc4a89f8ba87ed48/QFTModel/Ising3D/QuantumFieldTheory/ScaleAndConformalCovariance/Definition.lean#L23)和[证明入口](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Model/UniqueLimit.lean#L29)。
* 比较时分别考察标度维数、格点二点函数的尺度比值，以及纯幂律是否有有限非零的渐近振幅。

## III · 应力张量

* [格点实现](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Comparator/Lattice.lean#L14)以磁场共形极限为前提，给出应力插入、Ward 恒等式和分离混合关联函数。唯一性限于固定格点模板中两个正定标常数。
* [磁场维数](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Measurement/Axis.lean#L61)可由二自旋读数得到。[应力二点系数](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/stress-tensor-lean/output/StressTensor/Comparator/Measurement.lean#L16)的读数还用到同一格点应力实现。
