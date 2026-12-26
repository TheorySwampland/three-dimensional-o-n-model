# 开窗后的横簇接收体积

三维最近邻自由 XY 在 $\beta_\chi$。以下为研究推导，待复核。W 指[非零全格距磁极限](../normalization.md)，H 指[标准柱曲率界](../../os/vector/twist.md#把三维环带压到一个标准柱体)。比较目标是 [Ising II 的局部一阶命中界](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Erasure/Contact.lean)。

| 编号 | 结果 | 上游 | 条件和限度 |
|---|---|---|---|
| E1 | [单轴正场换端](positive.md)。允许盒外只剩公平符号点、横轴更强的边和正二次单点权。对任意弱外端，硬钉扎的响应由全偶格普通二点和控制 | [实色抽路](../arm/vacuum.md)、[一次换端](../winding/replace.md) | 普通自由盒的一次正场压强输入。W 与 H 给[次幂费用](../smoothing/graded.md)，固定费用仍需固定剂量输入 |
| E2 | [带号外场下横簇命中转体积](contact.md)。可给定任意外部同轴实场、全部外部该坐标及另一色开闭。在命中偏置下保护内窗，闭出口代价写成正二次权的混合 | E1、[两色比较](../risk/axis.md)、[小接线](../smoothing/pin.md) | 同 E1 并加 H。测的是一份物理表的横色 FK，未处理向量双后验换号 |
| E3 | [接收团质量的高矩](mass.md)及给定外记录的单臂上界。由 E2 在局部正负矩条件下传递一次实际重权 | [通场标签](../entropy/taper.md)、E2 的保护比较 | W、H。单份先验的错配重权需两种条件密度的高矩。次幂费用尚不能在固定物理窗传至连续极限 |
