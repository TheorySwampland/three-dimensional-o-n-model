# 物理荷与微小整轨

研究推导，待复核。全局结论和符号跟随[研究清单](../result.md)。本目录目前追踪非磁物理荷在微小整轨的临界维数三是否能出现。下列箭头按使用方向，跨目录的输入列在所用结果旁。

## 有源球柱

* [两枚正切口与正场间隙](gap.md)由[零场正底](../fixed/cone.md)、[逐核非负制备](../fixed/bright.md)、[有源热步](../fixed/tilt.md)和[真壁全正比较](../../ising-ii/annulus/twist.md)给出任意两份非负柱源的相对增量比较。在每个物理荷上，$p_0(t)-p_\chi(t)$ 单调不减且至少为 $d_\chi$。
* [分荷热迹](heat.md)接[正球壳测试](shell.md)、[正场壳混合](../screening/wall.md)及[磁层热迹](../hitting/heat.md)，得任意物理荷集合上的统一热迹上界与分段正场的迹范数估计。

## 完整物理层与真壁

| 节点 | 内容 | 依赖与范围 |
| --- | --- | --- |
| X722 | [非磁物理荷的下界](charge.md) | 固定共形场，$d_\chi\ge 2\Delta_2>2$ |
| X723 | [双曲跳过程](levy.md) | [双曲卷积](../pulserow/hyperbolic.md)给抽象正模型，只说明体积等式不足 |
| X730 | [完整物理相对迹](physical.md) → [整轨峰](peak.md) | X722、[磁层响应](../pulse/direction.md)、[小异宿](../secant/rise.md)；无范数损失，仍可能全在非磁层 |
| X751 | [原格远点转移](exterior.md) | [正底点制备](../fixed/bright.md)及十向局部 Ward |
| X781 | [局部原格反射向量](purify.md) → [径向展开](radial.md)；[两端真壁](wall.md) → [两壁混合](mix.md) | X751 及局部自由壁一阶估计；$d_\chi<3$ 时向内振幅必须增长 |
| X794、X799 | [磁点词到达性](reach.md) → [逐行标记](marker.md) → [整行中位数](median.md) | X730、X781；在趋于同一不动场的微小整轨上，所见非磁荷的底能必须恰为三 |
| X800、X849 | [无穷远探针的严格外部控制](faithful.md) → [真壁反向振幅](reverse.md) | X799、[临界体积](../pulse/cube.md)和[长方体检验](../pulse/shape.md) |

## 三次底层的热调和余量

* X850 的[振幅余量](excess.md)接 [X849 的整面分档](../fixed/test.md)，在真格附加参数 $r>0$ 上给 $W(1/r-1)$ 的热过度性。再接[真实区间](../fixed/interval.md)，[完整热步](lifetime.md)给扩大的序理想、最大热调和余量 $U_\infty$ 及无限占据的精确质量。
* 若 $U_\infty$ 的正底矩有限且严格正，投到物理角后归一为 $h$。亦可从任意满足同样条件的热调和、水平平移不变的 $h$ 出发。[子球公式](affine.md)给全部球心的正核入口律，$h_a=a^{-3}L_{1/a}h,\ \xi_a=64e^{-C}h_a,\ F_a=\xi_a/v$。每个 $F_a v^2q$ 是概率。
* [子球公式](affine.md) + [两只磁窗的分离](../pulse/separate.md) → [全部重叠消失](vanish.md)。$F_a$ 在 $v^2q$ 下随 $a\to\infty$ 依概率趋零，随 $a\downarrow0$ 一阶趋一。配[磁点锥上界](../fixed/dominate.md)另得[背面磁词的两端极限](rear.md)。
* [全部重叠消失](vanish.md) + 径向热紧性 → [入口路径增长](growth.md)。$\log F_a/\log a$ 在自身概率下趋于正无穷，沿固定等比尺度链几乎处处成立。由[平面与球面两链](chain.md)接[后验上鞅](../pulse/posterior.md)，真实平面一直占据同一档时，终端标记的后验必比任何时间负幂衰减得更快。
* 尚未排除这种逃逸，也未对无穷正底矩给出路径归一。即使无限占据为零，[实际区间](../fixed/interval.md)另有失档和有限时无标记退出两个问题。

## 入口的尺度读数

* [入口路径增长](growth.md)和[保球群平均](../pulse/orbit.md)给[一次角记录的对数半径估计](decoder.md)。由[固定低频段的调制平均](phase.md)，任意子球都要求同一份相位差，半径为 $r$ 时有因子 $r^{-i\omega}$。
* [不变角估计量](../fixed/clock.md)及[子球确定相位](phase.md)接[随机分割](regular.md)，可同时要求相位读数在保球群下有共同连续模。进而[两份角权的重合](overlap.md)只可能在位置后验退化的部分对正体积的变换保持正质量。该文 (6) 将群运动的上确界放到积分内，接[两类后验](../pulse/counterpart.md)得到二择一。尚未排除正底点后验或调和读数的保球位置集中到单点。

* [位置后验的集中代价](concentration.md)给固定参考形状概率下的指数小量。还没有对大尺度变化的形状律得到一致的集中上界。

## 驻定选择与无穷正底矩

* X781 的展开配合[物理角乘子](../armmotion/masa.md)，由[薄球壳检验](shell.md)给出非负原格读数的径向坐标非负。对正底点的任一真壁子事件，其归一径向坐标逐角不超过正底向量。
* 结合[单位加倍](../fixed/station.md)、[统一低阶矩](../fixed/power.md)得到[无穷质量的入口路径](infinite.md)。大尺度的对数密度超过任意固定线性增长，负向则在驻定选择下以固定速率增长。可用平方积分投影判别尾部是否含有限正质量的事件。尚未由此选出相容于任意球心的概率入口。

## 光面与场族

X688 由[光线积分](cluster.md)和[相反零向旋转](opposite.md)到[推进平均](gaussian.md)、[物理自旋](spin.md)、[磁标量的读数](scalar.md)。[抛物线窗口](quadratic.md)、[法向正则性](bandwidth.md)可用于[热磁点](thermal.md)。在 W 下另有[一次标准份额](support.md)。

X689 由[质量预解向量](resolvent.md) → [尺度连续性](scale.md) → [相对迹的质量曲率](relative.md) → [近共形漂移](drift.md) → [两端维数差](orbitcost.md)。X690 [有限维响应曲线](passage.md)另要求所有峰有磁检测。X730 识别哪一部分可能逃过这种检测。

## 早期四点路线

以下各项的精确条件见原文及[主清单](../result.md)。多数另用磁四点共形；涉及 $B_{\rm mag}=0$ 的支线给必要条件。不可在非固定场上直接调用整组。

* X217、X219、X255–256 的[余弦传播](wave.md)、[平面 Gram](plane.md)、[通量](flux.md)接[螺旋度](helicity.md)及[步长](mesh.md)，再取[旋度核](curl.md)和[线段常值](period.md)。
* X302–303 的[反足点](packet.md)、[全自旋带界](belt.md)、[垂直后裔](reduction.md)接[大圆估计](arc.md)、[旋度势的首项](polar.md)。X347–348 的[轴端](axis.md)、[双余弦](diamond.md)、[相邻自旋权](beta.md)取出一份有号谱和。
* X393–394 的[光面应力](null.md)、[紧支高矩](moment.md)、[推进荷](boost.md)与[角帽](cap.md)、[逐自旋权](ladder.md)、[螺旋度配平](balance.md)、[无补项等式](joint.md)分两支。X434 用[迹公式](trace.md)、[磁点中点](midpoint.md)、[两支的联系](bridge.md)。
* X480、X518–519 的[完整剖面](profile.md)、[自旋二积分](abel.md)、[有限自旋](finite.md)、[远端上盖](tail.md)、[最低扭率](minimum.md)接[方向核](direction.md)、[远窗高矩](soft.md)。[有限原子形状](shape.md)只构造静态例。
* X554、X589 用[实时提升](lift.md)及[边缘幂界](rim.md)，再由[两条切线](tangent.md)加强。[可见初级的局域实现](field.md)给二磁点所见的实际局域场。
