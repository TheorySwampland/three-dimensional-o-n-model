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

## 在实际温度上继续微分

| 节点 | 结论 | 依赖 |
|---|---|---|
| Do7 | [按团直径截断真空累积量，得两侧温窗的周期压力和前缀柱上盖](period.md#同一份反项在周期与体压强间消失) | Do1–2、Do4、[T47](../../../../particle-vortex-duality/work/crossover/local.md)、[周期压力](../../continuity/winding.md) |
| Do8 | **[实际齐次温度上的局部再展开](repeat.md#结论)**。任意有号局部热表在升温背景中的共同极限，含磁流及任意固定阶热微分 | Do5、Do7、[八胞比较](../../../../particle-vortex-duality/work/crossover/repeat.md) |
| Do9 | **[当温中心化的热单键预测、互离热磁流核及其伸缩律](actual.md#结论)** | Do7–8、[单镜至整壳](../screen/crossbox.md)、[位置解析](../../ward/flux/chart.md) |
| Do10 | [磁增压、热真空和李杨边](pressure.md#先取体积和先取格距)。$M_Q>0$ 等价于单位剂量磁化率有限或极限李杨边严格正 | Do5–6、Do9、[端点检测](../../../../particle-vortex-duality/work/mass/packing.md) |
| Do11 | [正质量紧段的原格单侧斜率和体积上盖](slope.md#体积估计) | Do6–8、[T48 两窗法](../../../../particle-vortex-duality/work/crossover/slope.md)。斜率结论仅在 $M_Q>0$ 时 |

无质量分支的三半次幂下盖接[有限阶温窗的径向应用](../heated/README.md)。它用的是上述单聚点温度律及原格响应。上表中没有把热真空的联立减除理解成可积随机变量的逐点指数。
