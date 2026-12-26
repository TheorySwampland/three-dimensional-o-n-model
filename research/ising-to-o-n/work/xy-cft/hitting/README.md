# 普通桥的停后时间

三维最近邻自由 XY 在 $\beta_\chi$，零外场。W 指[非零全格距磁极限](../normalization.md)。以下为研究推导，待复核。全格轴值用 $g_s=G_\infty(0,se_1)$ 和真二荷二点平方根 $b_s$。

| 编号 | 结论 | 依赖与范围 |
| --- | --- | --- |
| Ht1 | [单面相对高矩](plane.md)。两枚任意弱外端的单面时间，以 $s^2 b_s$ 归一后，所有固定阶 $p\ge1$ 的矩及两枚同号面窗均由一访控制 | W、[面窗到单点](../arm/plane.md)、[双窗合并](../fractal/diagonal.md)、[两条弱链](../../non-gaussianity/fourarm/pair.md) |
| Ht2 | [前缀损伤](history.md)。从弱外端至完整内窗的任何已读前缀，尺度 $s/K$ 上二点受损格块的期望数至多 $C_\epsilon K^{3-D_2+\epsilon}$，另有单面上的局部二荷及单行版 | Ht1、[全表损失](../row/loss.md)、[双弱端上矩](../wire/pair.md)及同图换序 |
| Ht3 | [停后返回](return.md)。在进入终端邻域前的任一到达步，给定高概率前缀，预定侧面上大多数点的停后一访至少为 $c b_s$。允许已越过该面 | Ht2、[好行传递](../amplitude/point.md)、[完整管换腿](../arm/onepanel.md)及[折线选取](../report/pipe.md) |
| Ht4 | [局部损失的阶乘矩](budget.md)。以扩大后的同一终端表控制所有余图的一级损失，$d$ 维网格上 $K^{-\theta}$ 加权的全级损失有全部指数矩，$d=2,3$，$\theta>d-2\Delta$ | Ht2 中的带标记换序、[上占据](../amplitude/occupation.md)、[时间中切开](../arm/pause.md)。另见[场压强损失排序](../aperture/factorial.md) |
| Ht5 | [变宽的管](tube.md)。Ht3 的停后条件均值在单面自然单位有截断后的全部逆矩，给任意概率分数 $u$ 的已读事件以 $c_\epsilon u^{1+\epsilon}$ 的成功质量 | Ht3、Ht4、二进分割。截断为 $e^{-s^\xi}$，某个固定 $\xi>0$ |

[完整窗的无零原子检验](../pruning/window.md)仍须控制整条普通桥在指定分隔带上的短时间。Ht5 控制的是给定前缀的均值，计入所有后来的返回。即使到达带的内侧才停，Ht3 仍成立，故不能直接逐层作为首次穿越的成功率相乘。
