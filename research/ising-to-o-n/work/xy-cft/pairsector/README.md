# 应力、局部运动与单态重构

**研究推导，均待复核。** 本目录按[全局研究清单](../result.md)的 X 编号列出主要依赖。无 W 的部分从任一磁聚点出发。共形场部分只在一份或两份共形不动聚点上使用，不把逐场的可识别性当作格距收敛。

## 当前问题

[真应力或首单态标量判等](double.md)已给零阶结论。对[无权积分的两端留数](blocks.md)，[只检验真空一列](vacuum.md)的多项式增长即可判一阶刚性。另一条[低带读出](gate.md)允许双端 $\exp(C E^\alpha)$，$\alpha<2/3$。尚未由纯应力响应不动推出任一界，特别须控制高能近简并层的混合。实际磁聚点的相对迹另见[应力散度差](detect.md)。

## 共形场的局部荷及重构

| 编号 | 结果 | 直接输入及范围 |
|---|---|---|
| X697 | [第一色的局部平移](translate.md)使双盘投影在两磁端远移下不变 | X601、[首物理层](../screening/low.md)、[双盘投影](../hitting/separate.md) |
| X712 | [相反荷消相位](sector.md)、[局部酉](unitary.md)、[有限能态的热板和三球配对](ope.md) | X697、[盘内对易子](../fixed/chartgroup.md) |
| X728 | [中性标量读出应力](neutral.md)、[两盘重构](double.md)给纯应力和任一非恒定单态标量初级各自判等 | X712、[首项](../hitting/first.md)、[两盘识别](../screening/rebuild.md) |
| X742 | [实际列的应力散度及固定场的中心化一次矩](detect.md)检出可见迹 | X728、[相对迹](../pulse/direction.md) |
| X750–751 | [十方向完整物理 Ward](conformal.md)、[内部群和物理图界提升](internal.md) | X712、X728、[物理板](../fixed/board.md) |
| X865 | [零线的球谐低频](geodesic.md)、[类空图荷交换子](flux.md)、[球柱局部时间荷](weight.md) | X750、[光线积分](../pairball/cluster.md)。等时取能带间矩阵 |
| X866 | [平直低频还原](transfer.md)、[真应力全转移动量的一次能量界](linear.md) | X865、X751、[类空频率](ray.md)。任意紧支光滑实时间窗，本质自伴和真实局部运动 |

## 维三无权响应

| 编号 | 结果 | 直接输入及范围 |
|---|---|---|
| X762 | [一对磁腿的条件刚性](variation.md)、[单态拼接](sew.md) | X728、X751、[维三检测](../modulus/detect.md) |
| X780 | [算子短边](thermal.md)、[有限部的有序管](boundary.md)、[局部一阶 Ward](linearward.md)、[分裂真空的有限比例消去](split.md) | X762、X750。仍须图估计 |
| X803 | [径向图](compact.md)、[反足点](antipodal.md)、[双端留数](blocks.md)给多项式带间充分条件。[应力二点变化](coefficient.md)与[首单态和应力互换](epsilon.md)不需图估计 | X780、X728、[首单态](../oddgain/simple.md) |
| X900 | [指数加权域](exponential.md)、[局部交换](swap.md)、[双端条件放宽](fractional.md)，再用[低带全荷](band.md)与[分裂真空](gate.md)取得 $\alpha<2/3$ | X803、X865–866、[低带分析](../copy/frame.md)。条件判据 |

## 任一磁聚点

| 编号 | 结果 | 直接输入及范围 |
|---|---|---|
| X516–517 | [刚性 Hessian](rigid.md)、[向量势](sensor.md)、[同区](window.md)、[运动与时间片](motion.md)、[一枚实磁向量的见证](witness.md) | [热板](../pulse/heat.md)、[反演奇增益](../oddgain/mirror.md)、X482 抽象耗散 |
| X575–577 | [刚性外链](chain.md)、[对称无迹部分](shear.md)、[局部代表](germ.md) | X516–517、[精确三次界](../pulse/critical.md)。全应力另用[标量迹](../pulse/trace.md) |
| X599–601 | [伸缩轨道与迹](orbit.md)、[中面耗散](dissipation.md)、[尖管](cusp.md)、[迹的真实球面代表](primitive.md) | X575–577、[重叠窗](../pulse/overlap.md)。合[同域](../pulse/domain.md) |
| X624、X652 | [轴测试判平](flat.md)、[两端稀疏取等](sparse.md) | X599–601 及圆盘四角。仅小半径单侧序列尚不够 |
| X653、X679 | [薄带的两次推进](boost.md) | [局部条件信息](../secant/rim.md)等相关几何。含不等厚度和斜翼 |

## 早期条件路线

| 编号 | 结果 | 范围 |
|---|---|---|
| X218–219、X255–256 | [平面权](plane.md)、[端点](endpoint.md)、[实线段](segment.md)、[相位](phase.md)、[割线](cut.md)、[旋度通量](angle.md) | W、H、(P) 与四点共形，联用[螺旋度](../pairball/helicity.md)和[旋度](../pairball/curl.md) |
| X303、X347–349 | [拟光向](profile.md)、[Casimir](casimir.md)、[显式解](legendre.md)、[轴斜率](slope.md)、[球面波动](wave.md)、[双角原点](origin.md)、[有号例](example.md) | $B=0$ 的必要条件。形式例受[真实光面亏损](../pairball/bridge.md)额外约束 |
| X391–392、X435、X482 | [两端热板](slab.md)、[实时间场](wightman.md)、[从属](affiliation.md)、[平移荷](charge.md)、[薄板](slice.md)、[类空频率](ray.md)、[几何加长](advance.md)、[环带耗散](damping.md) | 早期 W 输入。抽象图域与耗散论证在 X517 复用 |
| X481、X519 | [两列有号谱](mixture.md)、[形状模型及修正](model.md) | 仅列出的静态约束，依[形状分解](../pairball/shape.md)修正独立性错误 |

## 双端矩阵之后

* [真空列](column.md)、[分裂四分之一幂](quarter.md)、[有限层还原](return.md)只在原场要求二阶真空矩的缩放幂界。合真空列多项式界及双端指数 $\alpha<1$ 可判一阶刚性。若给逐词条件 (A)，还可用[单段搬运](iterate.md)、[原时间轴的有限步](scheme.md)、[带指定多项式上盖 (B) 的闭图](limit.md)。[只给 (A) 的尝试](moving.md)尚缺支撑传递。
* [短谱段的反对称矩阵](matrix.md)将双端矩阵的全部小分母归入一个 $W$，其与真应力的交换子有 $\exp(C E^{2/3})$ 上盖。[图域](graph.md)保持真实运动，给[一对磁腿与外应力词的型](form.md)。联用上述四分之一幂及还原得[只需真空列](vacuum.md)，不再需要逐词向量 (A)、(B) 或双端增长。
