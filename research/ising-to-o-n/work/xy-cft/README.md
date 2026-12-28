# 三维自由 XY 的唯一性与共形性

**[全格距唯一性 W 的候选证明](uniqueness.md)已写出，待独立复核。** 限于三维最近邻铁磁 XY 在磁化率端点 $\beta_\chi$ 的零外场自由态。归一化固定一只非零实探针的第一分量方差，所得极限非零、非高斯且磁核共形协变。任何其它确定性正标量给出的非零弱子列极限仅差正常数。

**[XY 形式化路线图](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/main/research/xy-cft/formalization.md)** 标出原格输入、逐聚点共形、全格距选择及应力构造的顺序，附[可复用的 Lean 定理](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/main/research/xy-cft/formalization.md#已有证明)、[Ising 证明对照](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/main/research/xy-cft/formalization.md#从-ising-复用的入口)与[分工建议](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/main/research/xy-cft/formalization.md#首批分工)。

1. [变温行列的连续轨道](reheat/README.md)与[红外再放大](infrared/README.md)使正剂量的缩放质量有正下界。无质量时同一对内外磁偶极的协方差同时有 $S^{-11/4-\epsilon}$ 下盖和 $S^{-3+\epsilon}$ 上盖，见[同温响应](heated/local.md)。
2. [临界单荷不能被有限热表激活](dose/wall.md)。若有能量三的额外正底，[中带热环](temperature/window.md)会给所有有限剂量同一个缩放质量上界，与第一步的变尺度推论矛盾。
3. [单点选择 X1304](arrival/select.md)允许磁能量三的任意重数，至此推出 W。依赖图见[主证明末节](uniqueness.md#依赖次序)。

[指数推论](temperature/exponent.md)给出磁、热两种临界维数与高温侧相关长度、磁化率、李杨边和临界等温线的关系。包含两种相关长度之比的严格界，不作为唯一性的前提。


[证明路线](route.md)分开说明全格距选择和给定唯一性后的共形证明。[结果与依赖清单](result.md)按上游结论、推导入口和外加条件排列。

**[从 Ising 到 XY 的选择证明图](rigidity/README.md)** 记录同一证明思路在两类自旋上如何实现。借助全部磁聚点的不动性，[交替求和](rigidity/sum.md)和[角势亏损](rigidity/dissipation.md)将无非磁三次正底时的缺口集中到一类极慢步。

## 分路线记录

以下保留各路线提出时的边界和当时的缺口。全局进展以上述主证明为准。

固定最近邻模型的磁化率端点 $\beta_\chi$，以一只真实磁窗的方差为一确定单位。$K$ 是所有晚期聚点，$F$ 是其中按归一伸缩不动的场。现有推导给
$$
       K=F,\qquad m(P)=-\mathcal F(P)=m_\infty\quad(P\in K),\qquad
                         \int_{t_0}^\infty H_\nu(t)^2dt<\infty .
$$
$t$ 为对数格长，$H_\nu$ 为真实应力散度的[自由壁包络](equator/step.md)，$\nu>0$ 任取。证明用[整圈取值](equator/loop.md)、[原格有号二次增量](equator/step.md)和[峰宽分摊](equator/peak.md)。每份固定互离磁矩的格长导数也平方可积。平方可积仍允许沿同一水平无限缓慢移动。当前局部选择见[可达秩判据](witness/choice.md)和[可达平面的限制](occupation/active.md)。

[一个聚点的局部检验](packing/depart.md)用到**全部物理**内部及立方不变三次态 $E$。若某个聚点 $\dim E=3$ 且其三点三次式在复射影平面光滑，则 W 成立。若 $\dim E=2$ 且三点式为非零立方，非唯一性迫使其核方向上的四点球孔常数项也为零。三点式全零时，定号且无重根的四次式同样给 W。这用[小于二阶的变差](packing/README.md)控制穿行，允许相邻场的三次根分裂。这些条件中的 $E$ [还可换成可达层](extended/reduce.md)，法向三点非零时有更强检验。尚不知道是否存在满足这些充分条件之一的聚点。

**[一个聚点的秩一判据](renewal/rank.md)**。设 $r$ 是内部及立方对称的磁三次层实维数，$h$ 是非磁三次正底态的实对称轨道数。若有任一聚点满足 $r\le1,h=0$，就有 W。这里允许非磁的三次激发以及底能低于三的荷，无须另检验磁方向上的自三点或四点数。

**[二重磁中心的单点检验](transport/patch.md)**。若有一份 $r=2,h=0$ 的聚点，则 W 失败迫使过此点有一张二参数的解析磁矩图，三次带的能量减三矩阵 $D_*$ 在图上恒零。沿任一[常控制](transport/order.md#显式的有限阶判别)验出该矩阵的任一非零系数就足以证明 W。这个检验只用一点。

**[任意重数的驻定解析集合](transport/README.md)**。由[逐弧首项](transport/order.md)和[收敛法向方程](transport/inverse.md)，中心形式方程的[根式有收敛生成元](transport/reduced.md)，全部磁矩和字母柱在[同一张约化图](transport/graph.md)上解析。若 W 失败，从任何开片都可再取一份非空开片，使其中[每个连通聚点集](transport/restrict.md)都落在一张光滑解析图上，允许额外荷。尚未证明图中所有实参数给正概率，也未排除实际格距以比到图上各固定点的任意幂更小的速度反复经过同一片。

[整闭包](transport/valuation.md)使形式漂移和配对有[相对任意阶的解析替代](transport/force.md)。在无非磁三次正底的片内，可用[相邻一步的实际磁柱](analytic/measured.md)校准速度。两次实际访问的[所有固定阶柱系数](analytic/whitney.md)还满足带端点误差的平移公式。若实际步长比柱位移的每个固定幂都小，解析替代中的绝对余项仍可能盖过步长。为处理这种情形，[分批补读](adaptive/README.md)在压缩过的报告树上直接比较实际律和带号解析参照。

[同外圈的补角试验](trial/README.md)将整盒的概率比归入局部费用与远外圈，允许整盒比值任意大。局部稀有事件有两种处理。一种以[同心报告壳](renewal/README.md)反复给出下一层的小概率事件，另一种按[镜像两处](extended/reflection.md)同时出现的概率改善自由壁上盖。两种方法都排除了原有的[秩一解析弧](analytic/selection.md)非退化穿越。

若 W 失败，**每个**聚点均须有 $r\ge2$ 或 $h\ge1$。在[同窗的可达层选择](occupation/active.md)所给的非退化集合中，还须 $r+h\ge2$。若 $r+h=2$，三点张量在可达平面上的三次式须为实一次式的立方，含零式。更高维仍有[方向分布限制](occupation/physical.md)。

[完整物理速度](extended/matrix.md)和[混合配对的单射](witness/injective.md)使实际速度的磁及非磁部分可分别用固定有限表检出。即使还有底能低于三的其它物理荷，仅有一条非磁可达线也已排除。[有限绝对长度的极限曲线](equator/ascent.md)上角势不减，等势不动端之间全段不动。跨势值的有序下降已由[全局结论](equator/global.md)排除。例外集至多可数即足以推出 W，其大小仍未知。

本路线不依赖[与体磁化阈值相等的候选证明](../../../phase-diagram/work/scalar/threshold.md)。相关入口还有[非高斯重构](../non-gaussianity/README.md#当前结论)、[共形不动场与长窗](comparison/fixed.md)、[全尺度增长](result.md#全尺度增长与原格正场压强)及[逐聚点的应力](result.md#任一磁聚点的应力接触与迹)。磁维数满足 $1/2<\Delta<3/4$。

| 方向 | 已有推导 | 决定下一步的缺口 |
|---|---|---|
| 实际格距的选择 | [连续角势](secant/continuity.md)可由[三个固定回路](secant/readout.md)一致逼近。[两类局部排除](selection/level.md#轴迹判据后的简化)足以给 W | 排除高磁重数或含非磁三次正底的同势值连通片 |
| 实际速度 | [真实无迹应力的散度](copy/peak.md)给[有限维方程](copy/history.md)。在一维情形，[同段磁坐标](comparison/variation.md)控制总变差，[原格四点变分](copy/correct.md)控制端差 | 排除[多重速度的抵消](occupation/physical.md)与非磁三次正底的持续作用 |
| 局部尺度步 | 无非磁三次正底时已得[真实柱任意固定阶](taylor/center.md)及[整张表到约化图的距离](analytic/proximity.md)。同窗的不动场之间允许任意额外荷 | 控制[带号参照](leaf/rectangle.md)与实际样本的相对误差，排除无限阶平坦运动 |
| 不动场的可辨认性 | [首根有限表](comparison/centroid.md)能辨认全部磁维三方向。[微小整轨](pairball/peak.md)上按应力迹归一不损失物理范数，可由[固定正窗](screening/dyadic.md)读出磁投影 | 排除迹方向全落在额外物理荷的三次层。排除[单远盒删键后出现的稀有质量](twoleg/space.md)已足够，现有[面对角半侧比较](comparison/tube.md) |

**只读一份实正场的原格判据。** 在边长 $2^n$ 的立方体内按[预定的一列图](hitting/bias.md)选一半格点。施加沿第一分量的同强正场，强度取所选点总磁化在零场下的第一分量标准差的倒数。在图外比较指定点与一条线段上各点的第一分量磁化，记低于指定点的比例为名次。**W 等价于每个充分晚的固定探针的名次随 $n$ 收敛**，也等价于它在一切等长连续段上的平均之差随段长一致趋零。这里没有使用未知的磁维数。还可检验[同体积首根的次序](comparison/order.md)或[一格换位](hitting/sequence.md)。各判据仍缺实际跨尺度比较。

还可在整张原格上[一次性指定平方可和的非负场](hitting/schedule.md)，它的布置和强度都不需要零场标定。只读轴上各 $2^n e_1$ 处的普通第一分量磁化，可分组作交错和。更简单的读法是取[一份固定场的相邻磁化比值](hitting/odometer.md)。W 等价于如下重现性质。给定长度和正误差，任意两段足够晚、足够长的比值序列中，各能找出一段给定长度的读数，二者逐项相差小于该误差。还可改为[只问一列比值有哪些聚点](hitting/countable.md)。选取指定的衰减场和 $n^{20}e_1$ 处的读数，W 成立时比值的聚点集可数，唯一积聚点为一。否则在一的两侧任意小邻域都含区间。

**零场的键判据。** 取同一方向的最近邻自旋点积减去零场均值。只在互离的二进有理位置读偶数个这样的键，将乘积期望除以轴距 $2^n$ 的两键协方差的相应次幂。[W 等价于这些实数各自收敛](comparison/bond.md)。这里用到每份磁聚点的[内在热方向](comparison/thermal.md)，以及在不动场上[一枚标量的全部分离点矩确定磁场](pairsector/double.md)。尚未证这些键读数收敛。

**一张平面上的磁信息。** 在[任意磁聚点](surplus/trace.md)上，每个平面开片内的两色等时线性迹生成该片磁角。整面给定这些值就能分隔两侧。[随位置转动的单一投影](surplus/slice.md) $\cos(\lvert x\rvert^2)M^1+\sin(\lvert x\rvert^2)M^2$ 的平面律已能辨认任意两份聚点，甚至可限制到指定的零面积载体。若只比较共形不动场，[一色平面磁矩](operator/plane.md)已足够，同一批磁矩还[检测维三标量方向](operator/axisplane.md)。这里仍允许完整物理空间有额外荷。

**主问题。** 在同一自由态上证明非零全格距弱极限 W，并证明其分离磁核共形。W 已蕴含[任意确定性正单位下的非零子列分类](normalization.md)，见[形式化的全列推论](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/cf436bd15eca3e73e0bbd03d654d2a7dcf32284d/ONModel3D/QuantumFieldTheory/SpinField/Planar/Scaling/Result.lean#L24)。[局域首零点收敛](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/cf436bd15eca3e73e0bbd03d654d2a7dcf32284d/ONModel3D/QuantumFieldTheory/SpinField/Planar/Scaling/FirstZero/Result.lean#L19)和[两个独立格距的单侧反演比较](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/cf436bd15eca3e73e0bbd03d654d2a7dcf32284d/ONModel3D/QuantumFieldTheory/SpinField/Planar/Scaling/FirstZero/Ball/Result.lean#L50)分别给出判据，尚缺原格比较。另一条路线是沿 [Ising II 的平面选择](../ising-ii/README.md)找伸缩不变律，再用[局部观测](entropy/README.md)和[极限律的孤立性](isolation/README.md)。

**无条件的原格估计。** 记 $X,Y$ 为一荷、二荷的零场二点盒和。由[首越区间](aperture/height.md)、[近纪录增长](aperture/record.md)及[同盒亏损修正](aperture/drift.md)，在 $1\le r\le R$ 有
$$
    (R/r)^{3/2+c}\lesssim X_R/X_r\lesssim (R/r)^{2-c},
           \qquad Y_R/Y_r\gtrsim(R/r)^\gamma
$$
其中 $c,\gamma>0$。上幂见[一步的普通盒和](screening/step.md)，二荷见[任意区间的首次入口](aperture/interval.md)。[三尺度时间](twoleg/time.md)和[此前的最大值](twoleg/complete.md)给单根一致上界的另一证明。由此排除全部高斯聚点，得到[柱曲率 H 和自由环 U](operator/uniform.md)、[周期压强余项 $\Pi_n\asymp1$](cofinal/charge.md)。这些推导不假定已有伸缩协变极限。

**每份磁聚点上的共同结论。** 给定任意一条磁场收敛列，可用[联合重构](companion.md)和[内在二荷](drift/intrinsic.md)的历史条件。[正场局部限律及压强](operator/field.md)由同一份零场磁律决定。[单盒磁恢复 (P)](aperture/cube.md)、[多盒强投影及开区 Markov 分隔](aperture/local.md)均无需 W。对两只充分远的真盒，[二阶预测](multiplication/uniform.md)还可用不依赖格距的有限秩逼近。[局部平移荷及双锥时间片](pairsector/motion.md)也可在任一聚点上构造。这里用[无散运动的局部插入](pairsector/sensor.md)。任意[有界局部面芽乘子](comparison/germ.md)都属于原磁网相应的实时间邻域。极限之间的识别仍待证明。

**逐聚点的应力与角流。** [五点公式](pairsector/chain.md)提取[无散速度所见的对称无迹部分](pairsector/shear.md)。[空间平均](pulse/disk.md)和[标量原函数](pulse/trace.md)给出对称守恒、与磁场类空交换的应力候选，具有三次能量界。[球面代表](pairsector/primitive.md)与[双侧真空换序](pulse/domain.md)给涂抹闭包的同区从属。[单应力 Ward 式](pulse/contact.md)含全部磁碰撞，[迹二点](pairsector/orbit.md#迹的单个正数)恰在共形不动场上消失。对共形不动场，[全部实时间测试张量的一次能量界](pairsector/linear.md)已给出同时作用于所有物理荷的局部酉运动。多应力接触仍待处理。另有[内在的真角流](oddgain/current.md)及[四次幂比较](oddgain/spectrum.md)。

**从 W 接到应力。** 给定 W，[小盒命中](twoleg/grid.md)与[柱纪录排除](comparison/entry.md)给出[标准柱曲率界 H](../os/vector/twist.md)，再推得正场检验 U，进而有[单盒磁恢复 (P)](tilt/iterate.md)、[非零带迹应力及完整单插入 Ward](separated/sensor-ward.md)。由[实时间应力](pairsector/wightman.md)及[环带耗散](pairsector/damping.md)还得到有限双锥的局部时间片。由[真实轴窗上界](surplus/rigid.md)可得共形，因而有 $B>0$、[固定格步应力](stress/singlebox.md)、[真角流唯一性](stress/onlycurrent.md)及[所有整数荷的全格距极限](harmonic.md)。[任意带荷内盒](fused.md)均有一维主项，给[完整真角律的全变差展开](record.md)。

## 从原格比较接两项目标

**全列选择。** [上半壳振幅](guard/amplitude.md)与[带保护的四项切分](guard/strip.md)在每个固定方向恢复完整条带率。[方环开缝](guard/ring.md)及[局部费用求和](selection/bootstrap.md)给各档几何费用和方环闭口信息的一致上盖，[扣周长圆盘熵](secant/exponential.md)有指数矩。原来的两处链式方向问题见[结果清单](result.md)。[多孔对称](comparison/symmetry.md)和[斜矩形开缝](comparison/tilted.md)使每个聚点上的原格条带率一致趋于该场的磁率，覆盖全部方向。[任意长窗](selection/near.md)已有平均下界。[直臂及其端点](selection/contact.md)已由同一磁聚点决定，[任一伸缩不动场](surplus/balance.md)有直臂初斜率等于磁条带率。[真实运动表](armmotion/end.md)给[全格距直臂下界](screening/gap.md)及[内在角势](secant/potential.md)。[分层选择](selection/level.md)和[有序样本](secant/visit.md)把缺口放到共形不动场族的局部访问中。

**从 W 推共形。** 在任一伸缩不动场上，[匀速运动的两翼](armmotion/end.md)和[射线等式](surplus/ray.md)给[双锥的角排序](fixed/height.md)。[一次和全词的同一轴窗](surplus/rigid.md)依次给出严格单调量和全磁矩共形性。W 时场必不动。

**其它充分条件。** 以下是可独立使用的条件推导。在光面上令 $P_u$ 为平移，$\mathcal R$ 为反向曲率。给出 $\mathcal R\ge(\Delta-1/2)P_u$ 可沿[正振子](copy/harmonic.md)推共形。给出 $\mathcal R\le P_u$ 也可由[单向等距半群](weakform/onto.md)和[横向切分](copy/row.md)推共形，压强输入已有[原格推导](cofinal/bound.md)。单一输入可用[短时的模共轭比](modulus/short.md)。在[完整齐次白报告](sampling/continuum.md)上，也可检验后验协方差前四特征值和的时间积分，在一列中间尺度证明一次严格超过一的上尾指数。尚未取得这些比较。另一条路线用[整面生成元](membrane/generator.md)，[二阶及更高阶的端点差](membrane/triple.md)为 $o(s)$，[一阶差除以间距后的极限](membrane/crossing.md)只依赖中面上的乘积。还未证明这一极限消失或生成元为零。

[比较及依赖 X1–X110](result.md#磁场唯一性与共形性的原格比较)、[普通桥与正场 X111–X119](result.md#普通桥的命中与正场检验)和[真实报告 X120–X125](result.md#从同一份报告到共形响应)把已取得的估计与条件检验分开。

**W 后的正场比较。** [齐次场的一荷与二荷磁化](surplus/selection.md)和[到全部正场的命中上界](twoleg/grid.md)都只用 W。若柱曲率有无界纪录 $T=J^3$，在半径 $R$ 的硬环中取 $s=\lfloor R/J^{1+\epsilon}\rfloor$，$0<\epsilon<1/2$。到场路在中间带的[总命中上界](comparison/entry.md)与每条贯穿至少走过 $cR/s$ 座小盒矛盾。于是有
$$
   \mathrm W\quad\Longrightarrow\quad
   \mathrm H,\quad \mathrm U,\quad
   \sup_r\Lambda_L(r)<\infty,\quad\text{单盒恢复 (P)} .
$$
$\Lambda_L(r)$ 比较普通桥的命中质量和十倍盒内按二荷单位归一的平均停留时间。[逐层加场](screening/layer.md)与[单根检验](screening/single.md)还给出横向质量及硬壳比较。见[完整依赖](result.md#从磁场全列收敛到正场比较)。这条条件证明待复核。

[Ising 的条件共形证明](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/ObservationBoundPath.lean#L49)从一条伸缩协变子列和分离磁矩表示出发。[两种步向的局部替换](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/ObservationBoundReduction.lean#L26)用到[带上费用的负幂](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Lattice/ExternalField/BandPower.lean#L28)。XY 的对应目标是在实际观测后控制远处对局部预测的影响。这里的 W 比给一条伸缩子列强。在同一有限图上把任意钉扎下的横向协方差与无场二点逐一比较，XY 有[反例](../ising-ii/background.md)，下列两种做法分别使用磁窗的镜奇估计和原格真角的条件分隔。

* **局部反射与求和。** 在 W 下，[偏移镜面的单色估计](fold/offset.md)给 $s^{2\Delta+1-\epsilon}$ 镜奇增益，允许小端有任意固定强度，外侧双色测试覆盖小端。[分区单色的求和](gradient/color.md)把共形性归到两种确定次序下的[双根条件](gradient/ward.md)。不需柱曲率和单盒恢复。实际前缀上的充分高幂衰减尚未证明。
* **从真角到磁观测。** W、H 经 U 得[格距无关的精度与单盒恢复 (P)](tilt/iterate.md)及[多段分隔](transmission/ramp.md)。在后一结论中，预先给定的长方体真角和各点带噪读数都可贯穿两端，独立微调各段强度后，平均条件互信息小于强度的任意指定负幂。
* **从分隔到共形。** [独立参数](isolation/mark.md)可用于[三扇区证明](isolation/sector.md)。W、U 下，[有限自由盒](transmission/finite.md)给同一真样本上不同半径互离盒的误差乘积。[平稳精度表](paths/height.md)给[整区增读得分的局部化](paths/increment.md)及[恒定表上的 Fisher 信息体积上界](gradient/uniform.md)。还须控制[局部试验门槛](isolation/full.md)随胞宽的变化，或消去[第一轮得分](gradient/latent.md)。
* **单点检验。** 若一条磁子列有无接触纯幂二点，$1/2<\Delta<1$，只需证明[一枚正欧氏时间点的两次实投影上界](coboundary/heat.md)即可得到这条子列的共形性。尚缺该上界。

* **沿磁观测法的条件推导。** [严格维数和碰撞](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/cf436bd15eca3e73e0bbd03d654d2a7dcf32284d/ONModel3D/QuantumFieldTheory/SpinField/Planar/Scaling/Collision/Result.lean#L18)已从 W 给出伸缩律及 $1/2<\Delta<3/4$。沿 [Ising 的条件证明](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Conformal/ObservationBoundPath.lean#L49)，先在一层内用[命中转体积](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Erasure/Contact.lean#L38)和噪声平均取得[严格负幂](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/ExternalField/BandPower.lean#L28)，再逐层放大，才能把特殊共形响应局域化。XY 尚缺相应的屏蔽估计。[有号背景](../ising-ii/background.md)阻止直接套用逐背景比较。另有 [H 下的镜奇估计](smoothing/visible.md)、[单盒方向试验](entropy/compass.md)和[自然半径内的后验预测](witten/reveal.md)。
* **屏蔽的原格输入。** 给定 W，[全正边界单臂](crown.md)及[两个格距的条件似然正负矩](witten/mesh.md)可直接使用。仍须区分一次给定真角的几何分隔和多时刻分别补全报告的联合估计。
* **伸缩律的用途。** W 和 H 下可把[任意有界中圈插入](replica/space.md)放入同一个可见空间。用[两圈专门选择的磁报告](replica/filter.md)，每种输出都能将预选的有限谱压成秩一，给任意预定幂的内外条件总变差。此处各圈之间必须留空，尚未取得平坦观测表上的同类结论。
* **转动与反演。** [任意固定阶的复旋转拼接](coboundary/vertical.md)在每个格长给出盒单位下分离磁矩的幂次旋转误差，无需 W。[远腿的球谐](atlas/sphere.md)用它将实际反演响应压到球平均与一次球谐。

* [确定真号表](coboundary/grid.md)在每个体积约为 $X_R$ 的胞内读两位。按事先选定的位置，双镜整移和三次抽腿使体积特征函数及固定阶导数的误差至多 $C R^{-1/6}$。[单步反演响应](coboundary/summation.md)趋零就给各聚点共形，二进可和再给全格距唯一和竞争单位分类。另可只在[普通增长纪录](coboundary/record.md)上作[一格移动](coboundary/motion.md)。尚缺实际响应的消失和可和性。
* 对[自由相对单位的两张原格](kelvin/blind.md)，若没有 W，[真实磁报告的重合](kelvin/superlinear.md)会在一批格距对上按严格超一次的指数下降。已有严格维数的伸缩协变场时，非共形会导致[一次指数的重合上界](kelvin/bilateral.md)。反向估计只对额外加噪的表成立。另有[实际四点有号累加](coboundary/offset.md)的共同平移差恒等式，尚缺对平移不变部分的控制。

* 全格距选择需要控制长区间的增长和等式情形。[真余图行和](endpoint/uniform.md)将一致非高斯及普通超三半增长归到首越和两次换端，其中迟返可用[遍历段上的实际估计](row/return.md)处理。全尺度增长已由[首越与亏损修正](aperture/drift.md)取得。沿 Ising II 的角熵方法已有[平带起步](action/start.md)、[圆角变分](modular/fillet.md)、[角输运](modular/angle.md)与[多边形估计](action/polygon.md)。它们按真实压强计费。在[维三响应秩至多一等条件](isolation/criterion.md)下可由[单场试验](isolation/weak.md)闭合晚期访问。[角势比较](secant/potential.md)已有，仍需所列局部条件。
* 在正下密度的[二荷纪录尺度](winding/prefix.md)，[面上带噪磁报告](winding/layer.md)与整张真半空间之间的预测谱可随磁场列收敛，不要求标准柱曲率。[无噪声的逐点函数和](winding/additive.md)及[任意互离点对的二次词](winding/square.md)可用全部半径。任意真层函数的恢复仍待证明。
* 给定伸缩协变场，可用[满表匹配](entropy/full.md)或[稀疏曲面](coboundary/cantor.md)检验共形，给定 H 后还可只问[一只自由盒的匹配样本](entropy/free.md)，仍缺实际小量。在 W、H、单盒 (P) 下，[平面三扇区](separated/sensor-cycle.md)把去迹降到[一个外微分谱隙](hodge/cycle.md)。也可只用[每格一位的固定表](hodge/bit.md)，按[真实后验方差](hodge/posterior.md)检验。

## 先取条件共形场

见[一条解析曲线上的翻号概率](coboundary/binary.md)和[两个固定小窗的一轴平移](locality/signal.md)。只在一只小球内测[反演差乘总磁化的符号](coboundary/imbalance.md)，一向平均判据已可在经验支撑上逐份给出全阶共形。另由[二进环倒序相对熵](arrow.md)次线性可取非高斯共形子列，不预设指数。另见[两层正耦合的一阶响应](coboundary/coupling.md)，可同时问全列。

[两项平均四点检验](coboundary/filter.md)可从一份二进前缀极限同时取出非高斯共形子列和非零格点应力。只用近正四面体的一向换边与三个相邻倍率的剪切读数，不先定维数。两项格点检验尚缺。

[四点共形与非零自旋二信号](mirror/scalar.md)已足以推出全阶共形和单应力 Ward。复返场中可只验[四阶一张平衡荷表的单腿展开](mirror/charge.md)与该信号。也可在[伸缩遍历律](ergodic.md)中只验平均四点，降到[近正四面体的一次换边](coboundary/tetrahedron.md)。在共同纯幂二点下可从[非遍历平均](coboundary/vanish.md)选出带应力样本。

[每阶只展开一枚远磁腿](mirror/annulus.md)即可由长复环带得到全部共形，见[两段射线上的交替和](surface/gap.md)。在复返场上还可[逐阶平均对数尺度](mirror/logarithm.md)，不先取伸缩律。

* **不先取尺度律。** [双倍阶的有号平均](average.md)允许每个磁阶取不同的二进格距前缀。平均的 $4m$ 点核反演协变使每份组成场分别协变至 $2m$ 阶，并可选[严格维数与同号点裂](prefix.md)同时成立的非高斯子列。也可用[单枚切向频率](surface/recurrent.md)、[角帽曲率与真格平面迹范数](virial/lattice.md)、[远推进副本](recurrent/mean.md)或[一枚轴窗的实投影](modular/causal.md)。[原格磁楔](action/half.md)不用热迹假设。
* **已有尺度律。** 任一[固定球外小窗](fractional.md)上以[预测算子绝对值](coboundary/polar.md)作内积，伸缩导数的反对称部分有界恰等价于共形。用[嵌套预测](prediction.md)、[同步有限层](layer.md)和[短步放大](virial/threshold.md)，无需真场 Markov。另见[两倍磁阶的有限矩阵](surface/matrix.md)、[径向单键](mirror/radial.md)、[实空间导数](coboundary/README.md)。
* **从格点同时取应力。** 在尺度律上加标准柱曲率的删边比较和[匹配单环检验](separated/symbol.md)，每格一枚四值报告即得[非零带迹应力](separated/tensor.md)、[可见三阶系数中的唯一性](separated/unique.md)、[多槽分离核](stress/trace.md)与[重叠磁窗的单应力 Ward 等式](stress/affine.md)。共形缺损是[迹的一阶矩](separated/moment.md)，全磁共形等价于[一个非负镜像读数](stress/scalar.md) $A=0$。另可用[两份真实样本的单环条件](screen/README.md)同时给共形及应力非零。

## 全格距与竞争单位

[平面选择与等式场 X126–X131](result.md#全格距选择的几何与等式场)沿 Ising II 分成三步。[同高延伸与圆角](secant/round.md)把短臂在极限中的损失精确定位到[零角质量](secant/limit.md)。[自适应开角](selection/transport.md)把压强波动放进开角，得到[单一物理试验](selection/endpoint.md)的选择条件。现由[直臂下界](screening/gap.md)、[整轨取等](pairsector/flat.md)与[连续角势](secant/continuity.md)处理这些端点。在等式族上，[相对配对](relative/README.md)允许有限维的连续驻定族，尚需建立原格访问所需的局部坐标和配对。

沿[平静窗口的取等与访问 X150–X155](result.md#平静窗口的取等与访问)，平均割线的差可分解为[方环闭口和近展开角](secant/ring.md)两项。已有[三档半径的单侧反演](fixed/kernel.md)及[等式场邻域的实际更新](relative/step.md)。两项均有额外输入，尚未给出全列选择。

对[高斯备选 X132–X135](result.md#高斯备选与完整面)，若极限二点局部平方可积且普通历史有某一正幂，[整个盒外](current/outer-local.md)的有号磁预测误差控制盒内非负测试的自由方差。允许预测窗越过多张面。排除非单质量还缺[普通桥首次出盒时的两窗比较](current/outer-gap.md)。

[条件唯一共形极限](transfer.md)按 Ising II 的量词分类所有正竞争单位。[非零全格距弱极限](normalization.md)已给伸缩律、实解析分离核、单层原格磁迹。结合盒和严格上极限得 **$1/2<\Delta<3/4$** 及二点局部平方收敛。另有[互补高荷端证明](endpoint/strict.md)。[原格半径对合](coboundary/bare.md)的两格距充要判据。仅有一个非高斯伸缩协变子列时，[单块微扰](kelvin/one.md)已使全部高荷同号点裂消失，不需原列增长率。

全格距收敛还给[真二荷指数](pole/exponent.md) $2\Delta<D_2<3/2$。严格上界由[独立桥相遇](endpoint/coincidence.md)得到，无需共形或柱曲率。另有[两团独立宽度的四点融合](exact.md)、[单格真二荷正规变化](pole/harmonic.md)和[二荷局部平方](integrated.md)。加共形即有[三荷严格谱隙](endpoint/gap.md)。再加标准柱曲率界可用[前三荷全正边界](crown.md)。在附加条件下还可用[匹配环](third.md)、[正场混合压强](wall.md)或[局限桥同步](endpoint/packet.md)控制三荷。全荷识别另有[中间正场证明](surface/all.md)。唯一性等价于[两个非负荷源的首根逐窗收敛](pole/direct.md)，可用[一份聚点的单侧平方](affine.md)识别。也可只读[一只球内的绝对磁化比](coboundary/zonoid.md)。加[反演比较](pole/inversion.md)等价于全部共形。可合成[单球内的单侧比较](pole/ball.md)、[固定有限点的一次因子](kelvin/marked.md)或[零点计数](zeros.md)。另见[首出与进入](exit/README.md)、[等式场的尺度漂移](isolation/README.md)。只问二点可用[一枚真层预测方差](axis/plane.md)或[无权正和](axis/trace.md)。

## 格点缺口与模板

* [柱曲率](charge/README.md)、[周期热迹](winding/read.md)、[条带及圆盘熵](entropy/README.md)的早期条件已分别由[全尺度上盖](operator/uniform.md)、[周期压强](cofinal/charge.md)和[逐档费用](selection/bootstrap.md)推进。其它读数包括[柱曲率次线性幂界](intersect/stiff.md)与[低能带磁窗界](charge/band.md)，另有[真平面单位速度](action/unit.md)。[真实局部酉群](modular/flow.md)、[带压强代价的正能量](modular/clip.md)和[逐边熵](action/edge.md)不需一致热迹界。在热迹条件下有[横向核性](action/rank.md)、[局部时间平移](energy/flow.md)和[两份正能量](energy/split.md)。
* [匹配单环](smoothing/mask.md)可压到固定门槛。[白噪声报告的体积熵](concentration/dyadic.md)在严格维数的伸缩极限中已无需柱曲率。另见[逐点删减的非负能量](risk/energy.md)、[符号表的正负矩](channel/erasure.md)及[等概率事件](shell.md)。[交替分色的负相关](risk/opposition.md)限制了直接迁移 Ising 正关联的范围。
* 磁场共形且四磁腿读数 $B>0$ 时，[六对面对角自旋](stress/diagonal.md)给 $C_T=9\Delta^2/(64\pi^2B)$，允许格步半径增长。此时各荷谱底都由[唯一](surface/simple.md)的[标量初级态](surface/atom.md)实现。同一条件已给[每荷严格凸及余谱隙](surface/single.md)。全格距共形、$B>0$、标准柱曲率和匹配单环下，[固定有限格步模板](stress/ratio.md)付一份慢变定标即给全部分离核和重叠磁窗单应力 Ward。若指定最近邻一圈，在全格距共形、$B>0$ 和标准柱曲率下，[单镜到六面](screen/crossbox.md)使固定一圈只须再验[反射取等](stress/gate.md)。另见[径向谱计数](screen/trace.md)和[真实局部角的整带估计](charge/chiral.md)。见[应力索引](stress/README.md)、[固定格步的两项检验](stress/trim.md)与[小洞删边](stress/hole.md)。
