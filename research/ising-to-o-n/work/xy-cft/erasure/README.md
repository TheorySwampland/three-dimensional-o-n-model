# 开窗后的横簇接收体积

三维最近邻自由 XY 在 $\beta_\chi$。以下为研究推导，待复核。W 指[非零全格距磁极限](../normalization.md)，H 指[标准柱曲率界](../../os/vector/twist.md#把三维环带压到一个标准柱体)。比较目标是 [Ising II 的局部一阶命中界](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Erasure/Contact.lean)。

| 编号 | 结果 | 上游 | 条件和限度 |
|---|---|---|---|
| E1 | [单轴正场换端](positive.md)。允许盒外只剩公平符号点、横轴更强的边和正二次单点权。对任意弱外端，硬钉扎的响应由全偶格普通二点和控制 | [实色抽路](../arm/vacuum.md)、[一次换端](../winding/replace.md) | 普通自由盒的一次正场压强输入。W 与 H 给[次幂费用](../smoothing/graded.md)，固定费用仍需固定剂量输入 |
| E2 | [带号外场下横簇命中转体积](contact.md)。可给定任意外部同轴实场、全部外部该坐标及另一色开闭。在命中偏置下保护内窗，闭出口代价写成正二次权的混合 | E1、[两色比较](../risk/axis.md)、[小接线](../smoothing/pin.md) | 同 E1 并加 H。测的是一份物理表的横色 FK，未处理向量双后验换号 |
| E3 | [接收团质量的高矩](mass.md)及给定外记录的单臂上界。由 E2 在局部正负矩条件下传递一次实际重权 | [通场标签](../entropy/taper.md)、E2 的保护比较 | W、H。单份先验的错配重权需两种条件密度的高矩。次幂费用尚不能在固定物理窗传至连续极限 |
| E4 | [未标记团的体积下尾](thin.md)。以伸展指数小的例外，每枚带内宏观穿越簇的本带体积至少为 $R^{3-\Delta-\epsilon}$ | E2、E3、[已揭簇后的上界](../risk/truncated.md) | W、H。允许给定带外全部振幅和开闭，不给号 |
| E5 | [给定两色开闭后的振幅](radius.md)有一致的指数混合 | [逆温上界](../../xy-threshold/quadrupole.md#所需的粗逆温上界)、单点比较 | 只用 $\beta_\chi<0.57$，不要求 W、H。跨带的未定符号另计 |
| E6 | [穿带标记阈值](belt.md)。两色带内开闭已知后，$R^{\Delta+\epsilon}$ 个预定交错真号给完整真端伸展指数屏蔽，$o(1/a_R)$ 个预定位置不够 | E4、E5 | W、H。无需给振幅。去掉额外的开闭仍未解决 |
| E7 | [同振幅的双后验分歧簇](common.md)。任意外部共同实场的局部一阶命中比较，去掉第二层内盒的损失至多为固定振幅下接线关联的三次方 | E1–E3、[符号交比](../channel/sign.md)、[同振幅分歧恒等式](../kelvin/frozen.md) | H 与正场输入，真实振幅平均。无场缓冲 $b s$ 有加性误差 $C b^{-\gamma}$，$\gamma>1/2$。微观根另有尺度 $R$ 原格盒时误差再乘 $a_R$ |
