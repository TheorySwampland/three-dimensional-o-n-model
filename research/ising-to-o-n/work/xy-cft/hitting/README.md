# 普通桥的停后时间与同号配偶

三维最近邻自由 XY 在 $\beta_\chi$。Ht1 至 Ht5 在零外场，Ht6 至 Ht8 及 Ht10、Ht11 允许非负纵场，Ht9 单独是有限零场图比较，Ht12、Ht13 讨论保留端响应的诱导图。W 指[非零全格距磁极限](../normalization.md)，H 指[标准柱曲率界](../../os/vector/twist.md)。以下为研究推导，待复核。全格轴值用 $g_s=a_s^2=G_\infty(0,se_1)$ 和真二荷二点平方根 $b_s$。

| 编号 | 结论 | 依赖与范围 |
| --- | --- | --- |
| Ht1 | [单面相对高矩](plane.md)。两枚任意弱外端的单面时间，以 $s^2 b_s$ 归一后，所有固定阶 $p\ge1$ 的矩及两枚同号面窗均由一访控制 | W、[面窗到单点](../arm/plane.md)、[双窗合并](../fractal/diagonal.md)、[两条弱链](../../non-gaussianity/fourarm/pair.md) |
| Ht2 | [前缀损伤](history.md)。从弱外端至完整内窗的任何已读前缀，尺度 $s/K$ 上二点受损格块的期望数至多 $C_\epsilon K^{3-D_2+\epsilon}$，另有单面上的局部二荷及单行版 | Ht1、[全表损失](../row/loss.md)、[双弱端上矩](../wire/pair.md)及同图换序 |
| Ht3 | [停后返回](return.md)。在进入终端邻域前的任一到达步，给定高概率前缀，预定侧面上大多数点的停后一访至少为 $c b_s$。允许已越过该面 | Ht2、[好行传递](../amplitude/point.md)、[完整管换腿](../arm/onepanel.md)及[折线选取](../report/pipe.md) |
| Ht4 | [局部损失的阶乘矩](budget.md)。以扩大后的同一终端表控制所有余图的一级损失，$d$ 维网格上 $K^{-\theta}$ 加权的全级损失有全部指数矩，$d=2,3$，$\theta>d-2\Delta$ | Ht2 中的带标记换序、[上占据](../amplitude/occupation.md)、[时间中切开](../arm/pause.md)。另见[场压强损失排序](../aperture/factorial.md) |
| Ht5 | [变宽的管](tube.md)。Ht3 的停后条件均值在单面自然单位有截断后的全部逆矩，给任意概率分数 $u$ 的已读事件以 $c_\epsilon u^{1+\epsilon}$ 的成功质量 | Ht3、Ht4、二进分割。截断为 $e^{-s^\xi}$，某个固定 $\xi>0$ |
| Ht6 | [按距离选管](ray.md)。从一枚未受损的小盒，将同一余图的真实横向核送到固定外窗。按距离分档后，一条场路的障碍计数有任意指数矩，代价至多为尺度比的固定幂 | W、H、Ht5 的分割、[同一条路的阶乘界](../aperture/factorial.md)、[横向核下界](../amplitude/point.md) |
| Ht7 | [近端时间标记](mark.md)。保留 $k$ 条真实配偶，若场矩 $F_k$ 在权 $(Y/a_s)^k$ 下高于两邻阶，则换端路的总质量 $\mathcal B_{k+1}(1)\lesssim_{k,\epsilon} M^\epsilon Y^{-c(k+1)} X F_k$。$U$ 可为整片指定区域内的任意概率表 | Ht6、[近端单侧下尾](../interior/cone.md)、[同号配偶的一访](../aperture/visit.md)。$M$ 为一荷根费用上包络，$X$ 为弱端的零场平均响应，$s\ge C Y$ |
| Ht8 | [短时间路的小盒](quiet.md)。在整带时间的零原子部分，所有小盒的中性磁矩相对各自磁单位一并接近全格值 | W、H、[全表损失](../row/loss.md)、[保护后截断](../fractal/protect.md)、[双弱端高矩](../wire/pair.md)。先固定图列取时间极限律，随后缩盒 |
| Ht9 | [任意图的中位数传递](median.md)。在一座中介窗中，用两段同号团磁矩的中位数下界整段真实磁矩。允许另外两端任意弱 | [任意整数背景](../winding/quorum.md)、[同号团交换](../winding/template.md)、[中介窗内积](../multiplication/lower.md)。中介窗只需二点下界与行和上界 |
| Ht10 | [短时余图的多尺度磁矩](chain.md)。$s\ge K^{1+\xi}$、$A_0>3-D_2$，在整带时间低于 $K^{-A_0}$ 与某个内点两窗的 $j$ 荷矩低于 $K^{-p_j-\epsilon}$ 同时成立时，原概率为 $o(1)$ | Ht8、Ht9 及[伸缩场同号团主幂](../multiplication/lower.md)。内点可在路后选择，磁矩读撤场的真实余图，均以自然单位归一 |
| Ht11 | [到真实纵场的一条路](maximum.md)。用弱根的撤场体窗响应除以 $a_s$ 作单位，半径 $s/K$ 的小盒归一时间最大值的一阶矩至多 $C_\epsilon K^{-(3-D_2)+\epsilon}$，整带短时间部分的一阶矩至多 $C_\epsilon u^{1-\epsilon}$ | Ht8 至 Ht10、[保留真实到场路的一访](../wire/field.md)、[单镜到壳](../twoleg/shell.md)。先固定 $K,u$，再送 $s$ |
| Ht12 | [内部覆盖与预定分散表](content.md)。两端角曲率有正下界时，传递子图在分隔带上支撑任意低于二维指数的分散表。若正场检验失效，预定表给出的绝大部分质量仍可在下一次分区时避开 | H、[体积净流界](../smoothing/volume.md)。次段另用 W、[双端余图](../pruning/bilateral.md)、[有号源分区](../kelvin/bond.md) |
| Ht13 | [逐径首达](radial.md)。同一支持在每个指定层有任意 $\sigma<\lambda_2$ 的正分散指数，整带有 $1+\sigma$，可严格大于二。整带点数至少为 $cl/b_l$ | W、H、[实际触及](../winding/replace.md#实际触及)、[二荷预测](../crown.md)。[连通子弧](../interior/content.md#保有正曲率的诱导环)还可把整带额外的一次幂提高 |

[完整窗的无零原子检验](../pruning/window.md)仍须控制整条普通桥在指定分隔带上的短时间。Ht5 控制的是给定前缀的均值，计入所有后来的返回。即使到达带的内侧才停，Ht3 仍成立，故不能直接逐层作为首次穿越的成功率相乘。

Ht7 在实际终点周围取随 $Y$ 逼近该端的时间标记，未把标记限定在与终点保持固定正距离的带中。其幂降对任意已给定的有限阶集可一致，尚未对所有阶给出统一增益。

Ht11 的右侧不含另一端纵场的响应。不能通过把该场取弱再除以场强，就得到[任意两枚弱端的相对最大值](../kelvin/budget-hit.md)。

Ht12 的分区须先给出概率表，再选保留端响应的子图。Ht13 给出的表依赖所选子图，尚未把二者合成对所有子图同时有效的一份测试。
