# 正场的反泡估计

三维最近邻铁磁 XY 固定零场自由态的磁化率端点 $\beta_\chi$，不预设有序阈值相等。以下均为研究推导，待复核。目标是全正边界的单臂上界 $W_R\lesssim a_R$，其中 $a_R^2=X_R/R^3$，$X_R$ 为自由点积二点盒和。

| 编号 | 结论 | 上游 | 条件与缺口 |
|---|---|---|---|
| B1 | [异强正场的交替圈](cycle.md)以两份横向核的逐项积控制同一对端点重复配对后的时间方差。两层的长圈不能抵消长度二圈 | [同场配偶](../../lee/partner.md)、[有符号环](../../loop/conditional.md)、[同迹时间](../amplitude/share.md) | 任意有限铁磁 XY 图。改权随两场强之比而变 |
| B2 | [响应区段与两幂估计](scale.md)将齐次场过强转成正比例重复配对在任意预定分区上的时间差平方小量。所取两场强之比固定 | B1、[齐次场幂次](../../large-charge/pinnedcharge.md)、[滑动红外](../../infrared/scale.md) | 式 (5) 无 W。远端结论可用增长纪录或 W。要得 (7) 尚缺条件方差下界，接单臂还需分隔估计 |
| B3 | [正场横向核的极大值](maximum.md)将一枚探针支撑上的上界传至任意弱磁化活动端，代价只涉及横向核，无点积二点的磁化乘积项 | [一枚场端的份额](../conductance/partner.md)、[同号实路](../amplitude/source.md) | 任意有限图及振幅削弱。式 (4) 的近距项仍需控制 |
| B4 | [齐次场的远端横向二荷](remote.md)在磁化半径外按距离倒数衰减。同一实色场路在两个遥远盒中各有自然时间的质量趋零 | [六面反射范数](../../continuity/prediction.md)、[弱磁化平面](../amplitude/layer.md)、[一枚访问点](../arm/pairing.md) | 用 W。平方和 (4) 另需横向二荷的行和估计 |
| B5 | [二荷与普通标记的正交乘积](tensor.md)以带一条普通横腿的行和及轴向反射给出交点外再放一枚标记时的远端平方小量 | B4、[真实场腿时间](../amplitude/planar.md)、[局部净荷](../pressure/net.md) | W 且 $M\asymp a_s,\ hMs^3\to0$。处理了物理自旋上的差，路径展开中尚有符号 |
| B6 | [普通横腿与额外纵腿](extra.md)把 B5 推到固定数目的额外纵腿，含两处有向普通标记的差 | B5、[短偶极](../amplitude/external.md) | 条件同 B5。四处接合式 (4) 有访问次序的符号 |
| B7 | [四条分支与删圈记录](affinity.md)把交点四臂计时的负指数估计化到两个二荷背景的 Hellinger 亲和度，补配后的续段只付磁化平方 | [不同开迹](../../large-charge/ghost.md)、[双份删圈](../separated/erasure.md) | 有限图。W 用于末节。尚缺反号背景的区分及第二长分支 |
| B8 | [整层同号二点的双向比较](split.md)给出 $H(x,y)\asymp U/d_r$，保留实际同点值。背景为一荷的场端开迹在环带有自然一阶与二阶时间 | [净荷](../pressure/net.md)、[小目标占据](../pressure/visit.md)、[背景开迹](../../switch/background.md) | W，弱磁化整层或齐次场。未得[三条与一条](../conductance/contrast.md)的时间差下界 |
| B9 | [同号二荷与普通腿的分离平均](mixed.md)在磁化半径的任意固定间隙内有 $Um$ 级下界，允许任意横向偏移 | B4、[整层定标](../arm/calibrate.md)、反射正性 | W，齐次场 $m\asymp a_s$。未得间隙缩小时的速率 |
| B10 | [实际交点的四分支在各内环带的时间](annulus.md)逐点与普通二点同阶，各环带内有自然时间的一致正概率。同一分支先远后近另有幂降 | B7、B8、[相邻荷比较](../conductance/contrast.md)、[根圈不对称](../conductance/asymmetry.md)、[任意背景两访](../../switch/background.md) | W，齐次场 $m\asymp a_s$。尚缺总时间的下尾及第二长分支 |
| B11 | [一侧稳定的删圈比较](clock.md)只须一个初始背景的有向核在已用时钟下保留，另一背景只用一条反向初值上界 | B7、[根圈不对称](../conductance/asymmetry.md)、[双份删圈](../separated/erasure.md) | 任意有限连通铁磁图，任意中性整数荷。下降需 (1)–(3) |
| B12 | [两壳间的差向偶极](shift.md)把一个方向的中间尺度核改为可求和的上界。当内外两点的重叠相关有下界时，移荷后的四迹有一致下尾 | B8、B10、B11、[带背景配对](../endpoint/insert.md) | W，齐次场 $m\asymp a_s$。改的是差方向，和方向保持四枚同号外腿 |
| B13 | [齐次场内的二荷中介](mediator.md)给点积端向量的有界同壳范数及分离两壳内积。固定倍率的中性局部表在内半径可撤场 | B8、[真中介](../pole/interval.md)、[中间宽度](../pole/mesoscopic.md)、[小目标占据](../pressure/visit.md) | W，齐次场 $m\asymp a_s$。撤场式 (7) 对一枚真二荷的位置用有界密度平均 |
| B14 | [正场内半径的重叠](interior.md)在交点来源的两份二荷中读到与零场无穷远二荷相同的全部固定重叠矩 | B10、B12、B13、[远二荷](../endpoint/tail.md)、[重叠混合](../endpoint/order.md) | W，齐次场 $m\asymp a_s$，内半径 $r\to\infty,\ r/s\to0$ |
| B15 | [实际交点的四条分支有统一总时间下尾](tail.md)，给出[交替相遇的条件 (L)](../conductance/alternate.md) | B7、B8、B10–B14、[重叠二择一](../endpoint/order.md) | W，齐次场 $m\asymp a_s$，不预设 $hms^3$ 下界。未指定哪一条分支，未得两条分支的下尾 |
| B16 | [场端开迹的指数时间律](exponential.md)给出按条数取样的 $\ell/\chi\Rightarrow\mathrm{Exp}(1)$。磁化对数斜率有正下界时，重复标号的时间质量也有正下界 | B1、[两层弱耦合](../arm/vacuum.md)、[两次独立配对](../../lee/partner.md)、[一阶投影](../conductance/variance.md) | 式 (1) 的平方和小量，含 W 且 $q\to0$ 的情形。尚需从一条开迹的时间转到真实交点 |
| B17 | [同一标号出发的两条时间之差](difference.md)在相同配偶下趋零，在不同配偶下为标准双边指数 | B16、[配偶概率矩](../../lee/partner.md)、[交替圈](cycle.md) | 同 B16，另取磁化斜率的聚点。不确定两条时间的联合分布 |
