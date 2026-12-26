# 局部角流与磁质量

**研究推导，待复核。** 三维最近邻零场，固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的热力学极限。本节假定一份自身方差定标的磁场极限满足四点 Wick，$\mu$ 表其分离二点的质量测度。下列结果以必要条件为主，尚未证明目标四点亏损。

| 编号 | 直接依赖 | 结论 |
|---|---|---|
| F1 | [四点刚性](../../dimer-hit/rigidity.md)、[分离差分](../continuation/next/ward.md)、[有限角](../continuation/link/flux.md) | [斜板](board.md)可保留两份磁腿与镜像，对任意实角作质量投影与横向延拓 |
| F2 | F1、[角流质量表示](../../../../phase-diagram/work/neutrality/edge.md) | [电荷](charge.md)给出任意有界磁质量段的支撑点数上界，段内无限时 $Rc(1/R)\to\infty$ |
| F3 | F1、F2 的重权多项式 | [四面体](tetrahedron.md)给两组扭角中真实净流的反集中，不限于二次矩 |
| F4 | F3、[真空圈](../insert/sample.md) | [局部删圈](mask.md)给任意局部配对测试的整板收缩，并在反集中中同时删去镜面外小圈 |
| F5 | F1、F4 的局部测试 | [两张斜镜](corner.md)只用分离真空二、四点检验一根磁腿上的线性读数 |
| F6 | F5、[局部选点](../angular/cell.md) | [一级弦](chord.md)保留真实源，去掉包括过镜面在内的全部小圈，只需同一尺度的完整过环 |
| F7 | F4、F6 的选点、[联合谱锥](../../ward/flux/cone.md) | [短横移](slit.md)给任意固定比例单胞中所有大于二的过环矩发散 |
| F8 | F1、F4 | [双外域](exterior.md)把有界局部测试的两腿质量核延为紧算子。没有零质量原子时，反演奇读数对两根远腿的响应有严格小量 |
| F9 | F8、F6 的选点、[两端回归](../onset/recurrent.md) | [格胞净流](mesh.md)在回归幂小于二时以普通正磁源检测，整层一单位净流只能来自单胞大值尾 |
| F10 | F2、F7 的两侧短横移 | [渐宽角窗](count.md)给近线性质量计数 |
| F11 | F10、[正时间谱](../frequency/mass.md)、[跨层实时间脉冲](../continuation/next/ward.md)、[消去接触](../frequency/projection.md) | [逐质量谱下界](spectrum.md)在历史指数小于一时无需磁谱尾部假设，先有倒数可和时允许历史指数小于二 |
| F12 | F10、F11 | [紧化角流极限](profile.md)中一份无二次接触且有规定对数矩即可逐质量投影 |
| F13 | F7、[跨窗两访](../nullcone/fold.md)、[初段反射](../angular/test.md) | [四臂低尾](four.md)在宽二荷纪录上只需双对数半径范围，直接用固定八倍的两根试验 |
| F14 | F1 的磁密度、[角流位移公式](../../../../phase-diagram/work/neutrality/edge.md)、[单腿推进](../angular/shell.md)的变换 | [两腿共同推进](boost.md)只用角流外侧的反射正性，允许发散的角流单位和连续磁谱 |
| F15 | F14 | [共同轨道](orbit.md)把一流响应压到每个质量对的单个标量函数，控制其连续能量积分 |
| F16 | F14 的同侧壳核、[全联合谱锥](../../../../phase-diagram/work/erosion/cone.md)、[半步边界](../frequency/pulse.md) | [整个光锥外](cone.md)的奇偶性适用于任意固定差分的同层磁词 |
| F17 | F16、F14 的有限次数 | [两腿相反推进](opposite.md)保留总能量和两质量变量，恢复单腿推进 |
| F18 | F17、[壳一次式](../angular/linear.md)、[跨层脉冲](../continuation/next/ward.md)、[正时间谱](../frequency/mass.md) | [全质量结论](diagonal.md)去掉 F11、F12 的磁谱和对数矩条件。角流发散时按自身振幅定标的同侧响应趋零 |
| F19 | F16、F17、F18 | [每根磁腿独立取方向](fock.md)给任意固定磁词的同侧一流公式，只需推进不变量取回所有动量 |
| F20 | F4、F6、[局部多边形](../angular/cell.md)、[反射奇偶性](../../ward/gap-parity.md) | [一段尺度的二次费用](ring.md)给增长支撑角流的正深度范数，不读更小半径 |
| F21 | F16、F17、F20 | [细带拼接](sew.md)允许支撑半径 $o(R/\log\log R)$，由[轴上真实源](window.md)强迫双对数尺度范围内的加权二次过环发散 |
| F22 | F21 | [样条网格的自选门槛](trim.md)只在普通正源传递截断后的 Ward，故[任意慢扩大的尺度范围](slow.md)都足以逼出加权二次过环发散 |
| F23 | F13 的时间标记、F22、[预留间隙的预测界](../../continuity/prediction.md) | [四臂的七次对数门槛](seven.md)只需对数尺度比，固定八倍端距 |
| F24 | F18、[全联合谱锥](../../../../phase-diagram/work/erosion/cone.md) | [同号圆盘](disk.md)、[反射平方的两列插值](column.md)把一流两磁腿推进到[全部互离构形](spread.md)，含电流夹在两腿之间 |
| F25 | F4、F6、[间隙奇偶](../../ward/gap-parity.md)、[复旋转](../../infrared/stiffness.md) | [单位格盒的弦流](limit.md)在单盒二次矩有界时有连续局部极限，远距反射谱可集中到光锥 |
| F26 | F8、F24 的同号圆盘、F25 | [双外域的一批质量窗](shell.md)把光锥集中化成两磁腿平方和的严格增益，允许随半径快速放大截断 |
| F27 | F8、F25、F26、[典型回归](../onset/recurrent.md) | [同一截断保留远磁源](long.md)与双外域增益冲突，故回归幂小于二时[单个尺度的真实二次过环](single.md)发散 |
| F28 | F9 的格胞守恒、F25 至 F27 | [只检查一个格胞的极限分布](law.md)仍有无穷二阶矩，且允许先在同圈上抵消反向净流 |
| F29 | F3、F4、[相邻层的闭折线](../angular/cell.md)、[正间隙奇偶](../../ward/gap-parity.md) | [各层镜面薄带](stripe.md)及[镜位分部积分](mean.md)把加权过环检验降到任意高于一次的矩，允许弱矩 |
| F30 | F29、[平稳极限](../onset/recurrent.md) | [二进前缀只用一次矩](prefix.md)，若平均有界则带纪录的典型遍历分量只余牛顿核 |
| F31 | F30、[断边](return.md#只从一端走)、[根闭迹](../../continuity/real-wick.md#反射图和二阶球谐) | [相邻端普通桥](return.md)只需单向首达步数的倒数，或同桥两端同时快的近一次低尾 |
| F32 | [正交板](../../xy-cft/energy/plane.md)、[反射对接](../../xy-cft/energy/slab.md)、[两层热迹](../../continuity/heat-cost.md)、F1 | [斜板内一张格层上的量子插入](tilted.md)在全格上只付算子范数，允许实角、多个切口，不需要尺度一致的热迹假设 |
| F33 | F3、F32 | [两张镜面各自切开两块](erase.md)后，任意独立量子收缩仍不能恢复角重叠，单片可取迹范数 |
| F34 | [割面梯度](../nullcone/kinetic.md)、[普通裸路](../twoplane/tilt.md) | [混合割的旋转分部](stein.md)在每份隐藏轴计数上精确消去内项。裸路用完整割，逐表界只在割边数上付指数 |
| F35 | F34、[真实水平移位](../nullcone/hop.md) | [裸路也消耗过割次数](form.md)给实坐标与计数坐标的两次散度，额外项只含两种一阶梯度的乘积或显式出口 |
| F36 | F35、[逐条系数](../nullcone/step.md)、[计数尾](../nullcone/tailcount.md)、[整数割耦合](../nullcone/walsh.md) | [把奇计数移回可行格路](hop.md)及[局部能量截断](cost.md)把含两份出口的体增压判据推进到对数边长 |
| F37 | [割面梯度](../nullcone/kinetic.md)、[计数移位](../nullcone/hop.md)、[整色耦合](../nullcone/local.md) | [隐轴正偏移](positive.md)给真自旋上的独立 Poisson 记录，逐点计数加一与高斯梯度共同受定荷能量控制 |
| F38 | F35 的两次散度、F37 | [真实旋转](torque.md)对所有记录产生有界二次项。[幂尺度局部判据](boundary.md)只余真实边界力矩与割面信号乘积的条件期望 |
| F39 | [端角变分](../../longitudinal-zero/variational.md) | [一阶系统](radial.md)逐点消去非局部项，幂系数是固定度数删边走法的终点权。[正向收缩的伴随](reverse.md)是互补半径下的有场普通路 |
| F40 | F39、[条件横核](../../longitudinal-zero/vector-height.md) | [两份试验极化](polar.md)同时消去散度误差与非局部项，只用一枚条件径向导数和给定振幅后的符号二点 |
| F41 | F40 的两种半径、[径向传递](../../infrared/radius.md)、[有场四腿](../../continuity/charge-mass.md) | [两枚有场标记](arms.md)方向差的整行平方等式。固定第一枚标记的振幅后可去掉对角线上额外的半径平方 |
| F42 | F41、[实际时间](../traceaxis/active.md)、[双块染色](../traceaxis/color.md) | [零场配对的整行等式](pair.md)和[四端任选的逐步读取](duel.md)以同一份平方代价跟随真实角流的两个可能方向 |
| F43 | [整步梯度](../nullcone/kinetic.md)、[热迹](../../continuity/heat-cost.md)、[全分量联合律](../../ising-ii/prism/joint.md) | [中段似然熵](tube.md)把两侧对数梯度平方压到 $O(L^2 d^{-1}\log^2 d+Ld)$，自由侧平稳柱没有末项 |
| F44 | F43、[普通路旋转](../onset/seam.md)、[整根耦合](../../uniform-phase-diagram/center/hamming.md) | [整面流乘积](double.md)以两份梯度和一份实路矩阵读出条件流。[薄方柱压强判据](slim.md)只需中间一段条件流的一次绝对矩 |
| F45 | F43、[隔离面交比](../../ising-ii/center.md) | [真实长侧壁](wall.md)下两张端面的额外似然梯度平方总成本 $O((L^2/d+L\log d)\log^2 d)$，去掉原 $Ld$ |
| F46 | F44、F45、[条件角得分](../nullcone/speed.md) | [单侧旋转延拓](speed.md)只付 $O(L\log L)$ 平方费用。矩阵判据可分别按两张端面条件 Fisher 矩阵估价 |
| F47 | [整根耦合](../../uniform-phase-diagram/center/hamming.md)、[条件角得分](../nullcone/speed.md) | [低熵标签](probe.md)逐点预测平方有幂下降。用[强度鞅](heat.md)只在真信号条件协方差与测试梯度的条件协方差间计价 |
| F48 | F45、F47、[整步梯度](../nullcone/kinetic.md) | [双报告与二进位随机精度](extra.md)由互信息的二阶公式压低任意不同小方间的后验协方差平方。速度判据可删去相距 $L^\alpha$ 以上的矩阵块 |
| F49 | F48、F45 | [小方真空](block.md)把给定外界及全报告后的协方差换成仅给各块自身观测的真空边缘协方差，平方误差有幂节省 |
| F50 | F49、[条件分组](../nullcone/group.md)、[低 Fisher 分解](../nullcone/refine.md) | [允许微小旋度](curl.md)时，真空小方替换后的收缩有任意幂节省即给体增压严格幂上界 |
| F51 | F48、F50、F46 | [三轴交换子](commute.md)只留整个信号强度的后验协方差与均值乘积，另两项向量误差均付 $O(L\log L)$。乘积的普通平方有体积下界，线性部分可显式扣除 |
| F52 | F49、F51 | [收缩流](ode.md)把整色角向量拉回高斯，均方误差 $O(L\log^2 L)$，真空分块可近似轨道和沿实际轨道的逆矩阵。正向输回仅剩大伸长的奇异方向 |
| F53 | F52 的角得分界 | [正则输运](convex.md)的两份回归均为凸梯度。两向角误差用相应逆导数计价可省近半幂，正向伸长超过 $M$ 的方向数期望至多 $CA/M$ |
| F54 | F53 的正则回归 | [对称收缩的相对界](map.md)用输入相对熵同时控制位移与导数误差，后者带原逆矩阵的一次权 |
| F55 | F54、F45 的隔离层、F53 | [分方高斯化](relative.md)在同一真实记录上替换各小方映射及其导数只付 $O(A\log^3 r/r)$。角误差及其两侧加逆权的导数平方至多角 Fisher 信息 |
| F56 | F47、F50、F46 | [单点交换子](annular.md)把小旋度检验只放到任一小幂环上，速度未降时每圈预测梯度的平方增量至少为速度除以半径 |
| F57 | [梯度投影](../nullcone/speed.md)、[严格磁幂](../summable/strict.md) | [取分量绝对值](green.md)用给定各色振幅后的 Ising 正关联把速度压至角 Fisher 信息加投影场对振幅的条件方差，可只留有号未抵消项 |
| F58 | F57、[低 Fisher 分解](../nullcone/refine.md) | [光滑组](smooth.md)同时保留多项式 Poincaré 常数和对数密度的二阶平均精度。[散度比较](cancel.md)精确扣除异号混合导数平方并接回严格幂尺度 |
| F59 | F58、F57 | [混合散度](clip.md)中至少一份投影有坐标截取，可将全部二阶系数换回未分组的真实报告协方差。剩下两份有号差的上界 |
| F60 | [角速度](../nullcone/speed.md)、[逐次分解](../nullcone/refine.md)、[条件分组](../nullcone/group.md) | [按投影增量付费](sector.md)使每组余场有反对称双线性界。以局部相位作两份测试，[转入幂尺度](phase.md)无需组内谱隙或投影高尾估计 |
| F61 | F60 | [单位向量磁变分](unit.md)可只看一个可分目标上的极值。其电流有指定散度、旋度一次界及逐测试的稳定性 |
| F62 | F57、F58 | [常向量预解式](resolve.md)有与组内谱隙无关的四次界，可消去 F59 的大投影尾项，保留真实协方差的异号损失和预解式的负部 |
| F63 | F62、F57 | [给定振幅的常向量方程](response.md)有非负解，换回真空后只剩三份条件协方差，其中与混合导数配对的一份只用异号方向 |
| F64 | [振幅累积量](../cascade/tree.md)、[同侧双磁端](../discovery/front.md)、[一次投影](../symmetric/projection.md) | [外圈判据](appell.md)将 $N=3,4$、任意 $1<\rho<3/2$ 的磁亏损归到固定有限阶的外圈 Appell 张量预测一次矩。[二叉树合并](tree.md)按总次数消去低次核，用真实边缘及分层余量支付其导数 |

F2 至 F7、F13、F21 至 F23、F29 的发散结论用某有界区间内有无穷多个磁质量。回归幂小于二时这项自动满足。F27、F28 使用典型回归的正比例条件。当前可用的充分条件包括下列任一项。

* 在回归幂小于二的典型样本上，[一枚格胞边净流](law.md)有某一份二阶可积的弱极限。
* 某有界段内有无穷磁质量时，[全部二进尺度](mean.md)的 $Y_s$ 有一致弱 $L^p$ 费用，$p>1$。
* 某一固定比例尺度的[同圈完整过环](slit.md#代入实际过环)有一致弱 $L^p$ 费用，$p>2$。
* [远磁源大值尾](mesh.md#任何固定截断都读不到净流)在所示两次尺度极限后，其有号总和不能达到一。
