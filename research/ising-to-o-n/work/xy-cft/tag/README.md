# 在微观正权的粗化中保留字母

**研究推导，待复核。** 目标是[固定数量层的局部输入](../frontier/bottom.md#足够的字母输入)。已有[磁窗的正试验](../realization/positive.md)和[目标场的稀疏事件积](../sixshell/array.md)，两项结论需要在同一次试验上使用。以下让微观正权只读真实基点的一层子字母。随升层保留每格字母，允许逐格稍改输出核。改动在细处以上按层数指数衰减，待取极限的任何固定层都仍用原通道。

## 思路

每个位置有一张无改动时的字母图 $U_t$。把所有位置的字母同时求和，必须准确回到[零场配分的更新](../realization/step.md)。其余的改动有一项危险的一次来源，一只子格的标记乘以许多相邻子格的主磁响应。借输出核的一点局部自由度，把给定位置的两色首磁投影校回原值。此后每只孤立单格的改动有严格下降，允许吸收到同一个迭代里。互离盒不必在同一层被读出，只在一份给定的[递归清单](../frontier/list.md)上保留早先结束的输入。最后才在实际基点用[有限树的概率幂](../leaf/power.md)。

## 结果

| 编号 | 结论 | 直接依赖 |
|---|---|---|
| Tg1 | [球面的直角域和小支撑取代](grid.md) | [零场取代](../realization/replace.md)、[球面](../massive/template.md)、[严格内支](../leaf/report.md) |
| Tg2 | [保留全层字母仍可消去相同的真空因子](lift.md) | Tg1、[零场变换](../realization/step.md) |
| Tg3 | **[首磁矩阵的调节及有字母方向的严格收缩](single.md)** | Tg2、[局部替换](../leaf/slot.md) |
| Tg4 | [只读下一层子字母的微观权](start.md)张满全部反号偶低带 | Tg1、[实权菜单](../realization/input.md)、[局部响应](../massive/local.md) |
| Tg5 | **[同一份正概率的无字母及有字母活动按层下降](decay.md)**，所有固定宏观层收敛到目标律 | Tg2–4、[右逆](../realization/right.md)和[双端调节](../realization/solve.md) |
| Tg6 | [进入别的待测胞的次数](branch.md)及[各层分别停止](stop.md) | Tg2、Tg5、[辅助图权](../leaf/attach.md) |
| Tg7 | **[任意停止反链的概率幂](probability.md)**。最细待测层增大时与目标律的差有额外下降 | Tg6、[末端配对](../leaf/terminal.md)及[实际共同尺度](../leaf/zoom.md) |
| Tg8 | **[驻定弧的整圈分隔](local.md)**。允许两端任意细记录 | Tg7、[深组](../leaf/under.md)、[微层以下](../frontier/bottom.md)、[原格试验](../interior/ladder.md) |
| Tg9 | **[完整带允许球面、长方体、下闭预读和变尺度网](wall.md)**，驻定弧有球面及长方体 Markov 性 | Tg8、[切面](../analytic/openring.md)、[共同预读](../analytic/graded.md)、[变尺度网](../sixshell/net.md) |
| Tg10 | [逐层常数分摊和局部极限](translation.md#直角域上的常数分摊)，[微观各阶系数有指数精度](rate.md) | Tg4–7、[双端式](../realization/solve.md) |
| Tg11 | **[正试验自微观尺度起逐层平移不变](translation.md#消除来自远端分块的相位)**，固定柱在共同小球全纯 | Tg9–10、[基点任意阶差分](../channel/spacing.md) |
| Tg12 | **[每一层的格面反射正性](face.md)** | Tg10–11、[对称的校准](../realization/reflection.md) |
| Tg13 | [在更高谱隙上选双端层权，无字母活动有任意预定的下降幂](accelerate.md) | Tg4、Tg10、[重选高度](../analytic/highcut.md)、[双端式](../realization/solve.md) |
| Tg14 | [一层子位在中间尺度上读回全低带](menu.md) | Tg4、Tg13、[换位](../realization/replace.md) |
| Tg15 | **[合并每批活动子位后在下一个空隙前消去低带](gap.md)**。改动仅依赖子表，整组一次项保留高带幂 | Tg3、Tg14、[最近距离和](../leaf/slot.md) |
| Tg16 | **[正试验从微观格起按任意预定幂收敛到目标驻定律](fast.md)**，保留平移不变、格面反射正和整带分隔 | Tg2、Tg5–15。先定幂，再定倍率。此处读数布局固定 |
| Tg17 | [一个多球事件积条件及它给出的普通矩](sparse.md) | [真实单磁点](../leaf/legmoment.md)、Tg9。仍要证明对实驻定律有共同的正幂 |
| Tg18 | **[两套模板在最外一批切口处更换，只在全外图上插值一次](double.md)**。任意支数及任意链长在一球中恢复全标记代价 | Tg17、[球面反射](../leaf/ball.md)、[重选磁截止](../analytic/highcut.md) |
| Tg19 | **[条件式的任意布局上盖，费用只按位置数线性增长](volume.md)** | Tg16–18、Tg6–7。多球事件积用两次，分别在最内层的磁点和各最外球 |
| Tg20 | [条件乘积以外的失配量可在同一样本上反复保留](portion.md) | Tg9。定义 (1) 和一次预算 (2) 不依赖乘积上盖 |
| Tg21 | **[在嵌套链上逐空档追踪，控制任意多个外球的带图读数](forest.md)** | Tg20、[多球磁腿](../leaf/flag.md)、[真实二阶](../leaf/ball.md)及[单球高矩](../extended/superpose.md)。条件为 Tg20 (3) 的嵌套环联合上盖，由此可直接使用 Tg19 的末端求和 |
| Tg22 | **[嵌套环联合上盖已由径向报告取得](../analytic/portion.md)**，故 Tg21 给出 Tg19 (1)–(3)，并可用于[共同驻定势](../analytic/triallimit.md) | [径向字串](../analytic/radialnest.md)、[径向穿越](../sixshell/radial.md)、[双壁替换](../analytic/ringmark.md)、Tg16、Tg20–21。没有使用 Tg17 的一般事件条件 |
