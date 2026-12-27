# 三次中心的真实渐近展开与驻定弧

**研究推导，待复核。** 三维临界自由 XY。在无非磁三次正底的聚点附近使用共同规则。每个结论以预先固定的任意阶为准。这里没有把形式级数一致求和。

| 编号 | 结论 | 直接上游和限制 |
|---|---|---|
| T1 | [联合表上的准确更新及高矩小势](local.md)，以三个普通平移差为等价 | [增长盒相对精度](../precision/ratio.md)、[鞅差抵消](../equator/balance.md)、[高矩谱尾](../relative/variation.md) |
| T2 | [前缀条件对数在平移差下的原函数](prefix.md) | [分阶混合算子](../relative/graded.md)、[相邻档分隔](../interior/ladder.md)。无需驻定 |
| T3 | [实际前缀和条件预测的有限阶 Taylor 公式](posterior.md) | T1–2、[单律整表对数](../equator/columnpair.md)。仅在两份真实律上截去例外 |
| T4 | [势和反向概率的两份真实递推](update.md) | T1–3。只承诺有限列表的半范数误差 |
| T5 | **[有限维漂移与全部柱概率的任意阶逼近](center.md)** | T4、[势谱](../relative/variation.md)、[反向谱](../relative/graded.md)。根据次数选不同的窗口长度，系数共同 |
| T6 | [在同一驻定商上交织中心和标记](metric.md)，得正定配对及有限阶反对称上盖 | T5、[单轴互易](../weakform/reciprocity.md)、[复弧与截断](../relative/finite.md)。从头保留未读中央字母 |
| T7 | [附近不动场与极小速度的实际步](chart.md) | T5、[时间余量](../precision/depth.md)、[实际一步检测](../precision/speed.md) |
| T8 | **[非唯一性迫使形式方向的某个连通分量包含对径点](direction.md)**。磁重数恰为二的开片必须在稠密多点出现全部阶漂移消失 | T6–7、[慢峰方向](../relative/direction.md)、[实形式弧](../relative/arc.md)。尚缺排除高维形式驻定族及无限阶平坦运动 |
