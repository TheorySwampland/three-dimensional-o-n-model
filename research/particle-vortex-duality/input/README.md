# 从已有结果接续

## XY 内部旋转流

* 从[单键旋转流](../../ising-to-o-n/work/ising-iii/current.md)式 (2)–(3) 入手。原稿在磁矩收敛列内再抽子列，给出一份可与重叠磁窗配对的流插入。两个分离磁窗有非零协方差时，局部转角的 Ward 恒等式排除零插入。多次插入与局域流的构造仍需额外论证。
* 对照[壳预测与局域场](../../ising-to-o-n/work/ising-iii/current-shell.md)、[四磁腿检验](../../ising-to-o-n/work/ising-iii/internal.md)及[法向角流下界](../../ising-to-o-n/work/ward/lower.md)。局域代表、径向输入与尺度估计要分别跟踪。带次幂损失的格点下界本身不能给出严格正的连续二点系数。
* [XY 临界场](../../ising-to-o-n/work/xy-cft/README.md)和[相图](../../phase-diagram/README.md)分别记录共形条件与临界阈值。内部旋转流和空间平移的应力张量对应不同的对称性。

## 自旋侧的 Lean 输入

在同一[证明版本](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/tree/7da6bd95514d8f4206adebd4193debe6481a6946/ONModel3D)中可从以下入口提取准确假设。

* [非高斯子列](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/7da6bd95514d8f4206adebd4193debe6481a6946/ONModel3D/QuantumFieldTheory/SpinField/NonGaussian/Result.lean)与[临界自由态](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/7da6bd95514d8f4206adebd4193debe6481a6946/ONModel3D/QuantumFieldTheory/SpinField/NonGaussian/Threshold/State.lean)。
* [局部转角变分](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/7da6bd95514d8f4206adebd4193debe6481a6946/ONModel3D/StatisticalMechanics/PhaseDiagram/Infrared/WardVariation.lean)与[切面 Ward 等式](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/7da6bd95514d8f4206adebd4193debe6481a6946/ONModel3D/QuantumFieldTheory/SpinField/Critical/CutWard.lean)。比较[刚度定义](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/7da6bd95514d8f4206adebd4193debe6481a6946/ONModel3D/Definition/SpinSpectrum.lean)时留意流中是否已含 $\beta$，扭转响应还含同键接触项。
* [带接触项的散度恒等式](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/7da6bd95514d8f4206adebd4193debe6481a6946/ONModel3D/StatisticalMechanics/Stiffness/Ward/Divergence.lean)与[格点流下界](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/7da6bd95514d8f4206adebd4193debe6481a6946/ONModel3D/StatisticalMechanics/PhaseDiagram/Decay/Current/Result.lean)。

## Ising 质量形变

下列材料是可迁移的方法和候选推导，逐项辨认哪些步骤依赖二值自旋。

* 从[温度形变](https://github.com/TheorySwampland/research-atlas-cache/blob/dc8761a63bb01d48126b29ed0339e6cfc98ef2c3/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/volume.md)与[整空间升温](https://github.com/TheorySwampland/research-atlas-cache/blob/dc8761a63bb01d48126b29ed0339e6cfc98ef2c3/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/hot.md)看如何在原磁场子列上处理扰动，再比较[相关长度](https://github.com/TheorySwampland/research-atlas-cache/blob/dc8761a63bb01d48126b29ed0339e6cfc98ef2c3/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/mass.md)、[同列质量与磁化率](https://github.com/TheorySwampland/research-atlas-cache/blob/dc8761a63bb01d48126b29ed0339e6cfc98ef2c3/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/limit.md)和[升温后的场](https://github.com/TheorySwampland/research-atlas-cache/blob/dc8761a63bb01d48126b29ed0339e6cfc98ef2c3/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/field.md)。
* [热哈密顿量](https://github.com/TheorySwampland/research-atlas-cache/blob/dc8761a63bb01d48126b29ed0339e6cfc98ef2c3/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/evolution.md)与[时间零温度型](https://github.com/TheorySwampland/research-atlas-cache/blob/dc8761a63bb01d48126b29ed0339e6cfc98ef2c3/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/form.md)处理同一空间中的演化和型域。[热交叉研究](https://github.com/TheorySwampland/ising-model-cache/blob/31b825f3c061eb374ea3b762f292f8fa2b4be764/research/critical-3d-ising-thermal-crossover/STATUS.md)另列原格估计的适用范围。

## 标量 QED₃

* 重点读 Goldstein 与 Guevara 的[主定理及定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperKappa.lean#L39-L55)和[证明范围](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/README.md)。在其深 Higgs 参数窗内，先选择反项与各格距的热力学极限，再对这族的连续聚点给出反射正、质量隙、非平凡性和场强四点结论。须另证与自旋侧形变极限的匹配，尤其是参数范围、观测量和子列的一致性。
* [另一组量词](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRthree.lean#L1182-L1190)处理所选反项下的任意一族层极限。使用场强四点结论时，回到前一主定理指定的族。[闭面场和分部求和](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNtDer.lean#L193-L225)提供格点守恒。比较时逐项换算面场的电荷因子、面心求和的尺度和时间轴。
* 较早的 [HiggsOS](https://github.com/marikgoldstein/scalar-qed-existence/blob/c044af76283dea1c25e73384d60150d367a8a832/Lean-proof-code/README.md) 从给定的周期聚点出发。紧支测试上的主定理与扩展声明要分开使用。两份工程的来源和假设以各自固定版本为准。
* 另可对照 [Balaban 重整化群证明库](https://github.com/scottnarmstrong/balaban-lean/tree/493e9eb97292ebf6070c1c217a09bcf1adc23857)和 [Gubinelli 与 Meyer 的三维 Abelian Higgs 构造](https://github.com/stochfields/stochfieldsopedia/blob/70573c6ec36b401a03479668a4a96067794c5ed0/abelian-higgs-3d.tm)。

## 外部参考

* [格点转角 Ward 恒等式](https://math.caltech.edu/SimonPapers/128.pdf#page=2)式 (2.4) 和[连续流的归一化](https://arxiv.org/pdf/1911.05747v1#page=10)式 (11)–(16) 可用于比较电荷和二点函数约定。后者以流的存在为前提。
* [固定温度的指数去关联](https://arxiv.org/pdf/2603.28734v2#page=8)定理 2.13 可用于指定边界极限的有界局部观测。趋临界调温时需要跟踪常数对温度的依赖。
* [Villain 模型的对应](https://arxiv.org/pdf/cond-mat/0205523v2#page=5)式 (15)、(32) 和[连续理论的物理预言](https://arxiv.org/pdf/1606.01989v2#page=3)可用来核对接触项和磁通单位。还要说明如何把前者的格点模型与本题的余弦 XY 及所选规范模型联系起来。
