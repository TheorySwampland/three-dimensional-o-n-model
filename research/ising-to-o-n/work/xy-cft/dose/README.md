# 一份临界磁聚点决定的实际升温

三维最近邻自由 XY。以下均为研究推导，待复核。沿任一临界磁聚点 $Q$ 的原格列使用。热剂量按**每方向**取值，$v_R^2=X_R/R^3$，$T_R=R^3p_R$，$p_R$ 为临界平行最近邻键的分离协方差平方根。$e=e(Q)$，$y=3-e$。

| 节点 | 结论 | 依赖 |
|---|---|---|
| Do1 | [临界单态、奇流及一荷的自由壁预测](unit.md#实际热键输入)。一枚热键可在任意固定比例真壁上用两磁窗替换 | [Te1–4](../temperature/template.md)、[一荷余项](../extended/contact.md)、[异色截断穿越](../risk/bands.md) |
| Do2 | [紧支复热磁级数和实分母](table.md#紧支结论)。有限阶全格真空减除，任意固定阶局部导数 | Do1、[T44 的小团和森林](../../../../particle-vortex-duality/work/crossover/cumulant.md)、[T47 的有号表](../../../../particle-vortex-duality/work/crossover/local.md) |
| Do3 | **[中带有限剂量不激活任一临界单荷壁预测](wall.md#内外两种壁)**。先送原格极限，磁四荷下界常数与有限剂量无关 | Do1–2、[两端真壁](../pairball/wall.md)、[Fl12](../flux/weaken.md) |
| Do4 | [局部相位源的同键接触与实际角流](phase.md#结论) | Do1–2、[X573](../oddgain/current.md)、[T46](../../../../particle-vortex-duality/work/crossover/phase.md) |
| Do5 | [整空间非正热表与齐次真实升温磁律](whole.md#共同极限)。共同互离核、剂量连续、伸缩及临界处严格下降 | Do1–2、Do4、[全空间截断](../../../../particle-vortex-duality/work/thermal/background.md) |
| Do6 | **[轴向质量和可见磁谱底均为 $M_Qt^{1/y}$，两个真实流谱底均为两倍](mass.md#结论)**。零质量时有二次幂下盖 | Do2、Do5、[固定剂量环压强](../twoleg/annulus.md)、[T45 的硬端比较](../../../../particle-vortex-duality/work/crossover/wider.md)、[单磁接线](../../../../particle-vortex-duality/work/separation/wire-pole.md) |

$M_Q$ 暂允许为零。以上没有在不同 $Q$ 之间等同常数、尺度指数或磁律，也没有把固定物理剂量的极限换成与格距同步趋于无穷的剂量。
