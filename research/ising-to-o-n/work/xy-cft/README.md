# 三维自由 XY 的唯一性与共形性

固定自由磁化率阈值 $\beta_\chi$ 的零场自由态，不把它等同于磁化阈值。起点是[已证明的非高斯重构子列](../non-gaussianity/README.md#当前结论)。以下为研究推导，待复核。**全格距收敛、无条件共形及各向同性应力的非零性仍未证明。**

## 主线

[条件唯一共形极限](transfer.md)用两个非负荷源，只追踪离零最近的 Lee–Yang 根。对每对窗，首根负倒数的[全格距收敛](pole/direct.md)等价于存在非零全弱极限。此后它的[反演律](pole/inversion.md)等价于全部磁阶共形。两个格点条件都待证。收敛可只测[有限层三色图](pole/mask.md)，反演可只测[球面常源的一个邻域](kelvin/neighborhood.md)。核心输入为[两团奇词投影](stress/mass.md)及[远腿四阶亏损](pole/deficit.md)。另见[稀疏高阶判据](source.md)、[单点标记](root.md)和[有限根证明](finite.md)。

单有[正归一化唯一性](normalization.md)已经给出非高斯全极限、标度律、任意正单位的非零弱子列分类、分离核和原格单层磁迹。维数范围为 $1/2<\Delta\le3/4$。[三半端点](endpoint/fusion.md)要求[同号点裂磁平方](endpoint/square.md)非零。

## 从尺度到共形

* [逐格变形](separated/laplace.md)把 Ising II 的局部相似换元与镜奇抵消用于每格一个平滑磁窗。仍需[开环带 Markov 与宽隙偶转移紧性](mirror/transfer.md)，以及[错配填格的单环收缩](screen/laplace.md)。[匹配报告的条件总变差放大](screen/variation.md)另有用途。
* [一次磁空间投影](modular/projection.md)在纯幂二点下即可使用。已有尺度律时，只测[未来锥一枚磁窗](modular/cone.md)或[有限光线的欧氏检验](modular/lattice.md)。[四切分压缩](equality/compression.md)接[角可加性](equality/angle.md)与[一次角均值](equality/mean.md)，缩短圆盘模作用的证明。
* [局部互奇](packing.md)与[弱信号磁报告的集中](concentration/report.md)表明，若有一阶特殊共形缺损，变形报告与原报告的重合质量至多为伸缩指数小量。

## 格点和尺度选择

* [固定精度磁报告](pressure/matched.md)在全列的指数范围内有强紧性。[有号分隔](pressure/kernel.md)可改测[一项预测损失](pressure/risk.md)。[稀有事件重采](mirror/rare.md)另检验二阶转移的本质谱半径。另有[严格次二次大场增压](arm/power.md)、[有噪外部预测](arm/README.md)和[确定稀疏真角](exit/README.md)。
* [同心高斯磁窗](recurrent/heat.md)和[圆盘平衡](recurrent/balance.md)尝试从复返取得伸缩不动场。[条带、圆环及角域](entropy/README.md)只需[周期压强超额的二进平均](entropy/mean.md)，可改用[对数级单荷检验](charge/sparse.md)，仍待证明。[首出](exit/crossing.md)及[单点线性化](exit/linear.md)另处理不动场附近的慢漂移。

## 应力

[多环真空消去](stress/ring.md)、[最低磁层](stress/fusion.md)及[径向磁插入](stress/radial.md)接[六对面对角自旋](stress/diagonal.md)。取共形磁子列，若四磁腿读数 $B>0$，得到完整单应力 Ward 和 $C_T=9\Delta^2/(64\pi^2 B)$。模板格步半径可趋于无穷。[固定报告的预测增益](stress/detect.md)是非零性的一个充分条件，见[应力索引](stress/README.md)。[横向改动的转移对数](energy/patch.md)研究等向格点的局部能量。
