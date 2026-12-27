# 以实驻定集作短路的起点

**研究推导，待复核。** 取无三次非磁正底的一个磁聚点 $Q$。从[任意磁秩的解析替代](../transport/force.md)到真实一步，必须考虑步长比到 $Q$ 的距离的一切幂都小。这里让起点取在同一份解析厚化图的实零集。沿一条只走固定幂长度的路，先估整张磁表，再估一步漂移。

| 编号 | 结论 | 直接依赖 |
|---|---|---|
| Ar1 | **[到实零层的短路及沿弧微分缺陷的积分](resolve.md)** | [实解析理想的主化](https://arxiv.org/pdf/alg-geom/9508005#page=7) |
| Ar2 | [在任一有限驻定弧上辨认实际移动表的极限](contact.md) | [固定位置极限](../analytic/shift.md)、[末环撤除](../analytic/wedge.md)、[厚化图](../transport/thick.md)、[第一磁腿](../leaf/slot.md) |
| Ar3 | **[沿同一短路，解析表的误差为漂移量级，漂移的误差为相对小量](residue.md)** | Ar1–2、[解析替代](../transport/force.md)、[两条移动约束](../analytic/coordinate.md) |
| Ar4 | [若移动 Taylor 多项式能在所选起点达到高阶精度，则实际步与解析替代相对一致](path.md) | Ar3、[控制误差](../analytic/control.md)。所需的次数由主化后的单项式决定 |
| Ar5 | [零集各实点共用正驻定参照和固定的报告](reference.md) | Ar1、[实际磁场](../realization/positive.md)、[多球上盖](../tag/forest.md)、[共同势](../joining/order.md) |
| Ar6 | [实驻定律代入实际展开，含任意对数多项式数量的跨层记录](mixed.md) | Ar5、[强比较](../joining/compare.md)、[实际代入](../analytic/jets.md)、[跨层高阶公式](../analytic/thread.md) |
| Ar7 | [驻定端的末环预测保留任意多标记的子积界](marker.md) | Ar5、[逐段失配量](../analytic/portion.md)、[多球磁点](../leaf/flag.md)、[奇谱隙](../leaf/actual.md) |
| Ar8 | **[整张修正磁表和漂移在实驻定点有任意高阶的相遇](meet.md)** | Ar6–7、[实际磁词](../analytic/wordjet.md)、[整图换基](../analytic/armjet.md) |
| Ar9 | **[有一个聚点没有底能恰为三的非磁荷就足以保证 W](select.md)** | Ar4、Ar8、[解析相对配对](../transport/force.md)、[弱原函数](../isolation/weighted.md)、[平方速度可积](../equator/global.md)。磁三次重数任意 |
