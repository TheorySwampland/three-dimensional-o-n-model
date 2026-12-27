# 三维临界球面模型的研究结果与依赖

**目标待解。** 清单覆盖本轮推导及其直接用到的早期接口。各项为研究证明，尚待独立复核。编号供交叉引用。每行给出直接前提，沿编号向前查可还原依赖。并列前提同时使用，择一处明确标出“或”。每节的共同假设自动加到本节各行。末节只列未完成的蕴含，不把猜想列作上游输入。

## 模型和判据

除注明的有限图命题外，取三维最近邻铁磁单位球面，零场，固定有限整数 $N\ge3$。$z=s^1+\mathrm i s^2$。轴向磁二点记为 $g_R$，二荷二点为 $b_R^2$，普通盒和为 $X_R$。记 $x=\limsup\log_R X_R$、$p=\limsup\log_R(R^3b_R)$。二荷纪录的条件是 $b_l\le C b_R(R/l)^\rho$ 对全部 $1\le l\le R$ 成立。称 $1<\rho<3/2$ 的纪录可积。

| 编号 | 直接前提 | 结论与证明 |
| --- | --- | --- |
| A1 | [偶周期端点](../continuity/endpoint.md)、[选态](../continuity/sphere.md) | 以偶周期点积磁化率不一致有界的下端点为 $\beta_*$。先在该温度取偶周期热力学极限，再取格距极限。不预设自发磁化阈值相同 |
| A2 | A1、[紧性与重构](continuation/README.md#阈值态与单位) | 自身盒方差单位下有非零公共极限。记 W 为每条标度子列极限的所有磁四点均取 Wick 值 |
| A3 | A2、[单窗比较](continuation/decay/one.md)、[四点与重构](continuation/README.md#必须再证什么) | 对预定非零非负光滑体窗，方差单位四阶亏损 $d_R$ 的正上极限等价于 $\neg\mathrm W$，可给同一子列上非零 Wightman 截断四点 |
| A4 | A3、[磁腿交错](traceaxis/tilt.md) | [块二次倾斜](onset/block.md)把目标等价为临界剂量下单轴方差或配分比有有限下极限 |
| A5 | A1、[全分量衰减](summable/vanish.md) | $R g_R\to0$，按 $L^{-5}$ 计的盒方差趋零。[不同场单位的适用范围](onset/block.md)说明为何条件高斯自由场定理未判定 A3 |
| A6 | A1、[正交亏损](traceaxis/exchange.md) | [相邻频谱相对平坦](newton/slice.md)给一条牛顿高斯子列，允许红外振幅趋零 |
| A7 | A1、[快纪录亏损](positive/active.md)、[跨尺度比较](summable/strict.md) | $N=3,4$ 有 $p\le x<2$，不能靠假定 $p=2$ 获取任意快的纪录 |
| A8 | A3、[角图停留](continuation/decay/color.md)、[联合估计](continuation/decay/joint.md) | $\neg\mathrm W$ 必有 $\limsup (R^3b_R)^{11}/(R^9 X_R^3)>0$，特别 $p\ge9/8$ |
| A9 | A7 中的[离散远端行](slow/far.md)、[删槽逐时界](slow/cap.md)、[低阶插入](positive/insert.md) | [离散末步](onset/jump.md)只按选列后的七与八次范数因子支付末步，允许保留信号有大跳。这里修正离散接口，不是 A7 的新前提 |
| A10 | A9 的宽二阶矩、[低阶区间](positive/pinch.md) | [整面末轮](onset/last.md)在逐点截止的估计外，以一次换测度补回本面已结束槽，无须改变保留事件 |
| A11 | A1、[实场面积项](../../../phase-diagram/work/response/stripe.md)、[对偶上界](../../../phase-diagram/work/rootwave/upper.md)、[零刚度](../uniform-phase-diagram/ordering/stiffness.md)、[纪录增长](twoplane/regular.md) | [磁根尾](onset/chemical.md)在宽二荷纪录上给 $d_R R^3 g(C/R)\ge c$，$R d_R\to\infty$，$g$ 为化学势体增压。若左侧有界且 $d_R\to0$，极点剖面必含严格四次指数项 |
| A12 | A11、[转移谱锥](../../../phase-diagram/work/erosion/cone.md)、[有限频率](../uniform-phase-diagram/center/frequency.md) | [二荷频带](nullcone/band.md)在 $p<3/2$ 时给某 $\eta>0$ 使 $g(t)\lesssim t^{2+\eta}$，纪录上的 $d_R\gtrsim R^{-1+\eta}$。$N\ge5$ 时另见[不需指数条件的对数速度](../../../phase-diagram/work/centerstep/rate.md) |
| A13 | A1、A12 的化学势、[局部荷根](nullcone/shear.md) | [有向实偏移](nullcone/directed.md)与[三轴半径](nullcone/field.md)把化学势正幂改进转到给定三轴投影半径表的条件刚度 |
| A14 | A12、A13 | [真实场漂移](nullcone/drift.md)、[复缩放](nullcone/rescale.md)给稀疏角源的大根门槛。[双簇](nullcone/duo.md)及[按半径删边](nullcone/filter.md)提供零场刚度上界 |
| A15 | A11、[高斯与混合割](nullcone/kinetic.md)、[定荷熵](nullcone/bias.md) | [局部旋转](nullcone/local.md)、[隐轴奇偶](nullcone/parity.md)和[整数荷态](nullcone/walsh.md)把能量与熵界传给有限出口。[逐计数旋转](flux/stein.md)给[局部条件判据](nullcone/electrode.md) |
| A16 | A15、[横边计数](nullcone/hop.md) | [邻接整数差](nullcone/step.md)、[改权尾](nullcone/tailcount.md)、[两份出口](flux/form.md)和[逐表费用](flux/cost.md)控制局部反对称式 |
| A17 | A16、[正偏移](flux/positive.md) | [外界力矩](flux/torque.md)与[幂尺度判据](flux/boundary.md)需要条件均值估计。另有[旋转速度](nullcone/speed.md)、[任意分组](nullcone/group.md)和[组内方差](nullcone/refine.md) |
| A18 | A16、A17 | [端角方程](flux/polar.md)、[有场两根](flux/arms.md)、[零场定端](flux/pair.md)和[四端互换](flux/duel.md)控制角流的方向平方。另见[逆读](flux/reverse.md)、[径向读数](flux/radial.md) |
| A19 | A17 的增压判据、[中间割](flux/tube.md) | [双侧似然](flux/double.md)把整段条件流写成梯度的反对称积。[薄柱](flux/slim.md)只需其一次矩，仍有侧壁费用 |
| A20 | A15、A19 | [真实长侧壁](flux/wall.md)及[旋转余项](flux/speed.md)只付端面熵。[低熵预测](flux/probe.md)与[自适应精度](nullcone/adaptive.md)在局部割上同时控制后验协方差和角度信息 |
| A21 | A17、[双报告](flux/extra.md) | [小方](flux/block.md)和[小旋度条件](flux/curl.md)给化学势的幂改进判据。[角度热流](flux/heat.md)和[三轴交换子](flux/commute.md)用于估计旋转费用 |
| A22 | A21、[分方光滑](flux/smooth.md) | [正则输运](flux/convex.md)、[高斯化](flux/map.md)及[相对熵](flux/relative.md)控制角误差。另见[隐藏符号](flux/green.md)、[交叉截取](flux/clip.md)和[散度抵消](flux/cancel.md) |
| A23 | A21、[逐环预测](flux/annular.md) | [自适应分组](flux/sector.md)给出[不用组内谱隙的幂判据](flux/phase.md) |
| A24 | A22、[单位向量变分](flux/unit.md) | [常向量预解式](flux/resolve.md)对投影给四次界。[隐藏振幅](flux/response.md)把交叉项归到条件协方差 |
| A25 | A1、[振幅格条件](../os/vector/cluster.md)、[同侧两端](discovery/front.md)、[原图生成树](cascade/tree.md) | $N=3,4$、可积纪录上，[有限阶真外圈预测](flux/appell.md)经[真实边缘扣除](flux/tree.md)足以给磁四阶亏损 |
| A26 | A25 的分盒、[高斯一次投影](symmetric/projection.md) | [每点一次符号](onset/binary.md)及[单条分支](onset/comb.md)改用弱报告前缀，条件矩只涉及 $O(\log\log R)$ 枚标记。A25、A26 的预测条件均待证 |
| A27 | A1、[两窗实对称表示](continuation/response/ising.md) | [磁根前缀和](blocktilt/fan.md)对正窗分解有 Ky Fan 型超可加性。在最近根倒数相对 $R^\Lambda$ 的向下纪录上，非空可见根表的倒数不属于 $\ell^{3/\Lambda}$ |
| A28 | A25、有限区 Gibbs 性 | [逐层高斯切口](flux/rim.md)将给定整圈后的矩下降换成相邻两层函数的梯度预算。若有同文 (2) 的二阶平移连续性，[近簇平移](flux/slide.md)给出 A25 的全部预测界 |
| A29 | A25、A28 的有限阶判据 | [相反半空间](flux/facing.md)、[外圈分面](flux/facet.md)给最小坏阶的可见性和条件信息限制。[半面截断](flux/wedge.md)先扣掉一张已知半面的似然 |
| A30 | A25 的跨因子收缩、[两块投影](symmetric/projection.md)、[周期棋盘](cascade/visible.md) | 在三四分量的可积纪录上，[每盒固定次数的零场矩](frame/board.md)经[带噪声密度的逐盒合并](frame/contraction.md)足以给出严格亏损。$\rho<15/14$ 可只查七至十二阶，仍需对同时使用的格盒数一致 |
| A31 | A30 | [逐层截断](frame/clip.md)容许删除固定低频读数极大的样本。[逐腿消矩](frame/high.md)只查全部腿都正交于指定多项式的部分，代价是允许一个确定相位并保留后代截断 |
| A32 | [同温选态](../continuity/sphere.md)、[跨尺度费用](summable/triangle.md)、[常数跨越](reconnect/backward.md)、[四荷接触](summable/third.md) | [零磁化集合上的一致消失](summable/uniform.md)把 A5 的红外消失推广至任意固定有限 $N\ge3$、任意正温紧区间内的全部零磁化点。先取各自的周期热力学极限 |

## 增长与首达

下表用 A1，不假定 W。

| 编号 | 直接前提 | 结论与证明 |
| --- | --- | --- |
| B1 | [共用一张角图](continuation/hidden/arrival.md)、[公共接触](continuation/link/arrival.md) | [五条角桥](returnpath/cell.md)在普通增长慢时排除公共点的短步长链 |
| B2 | B1、[最长游程](returnpath/growth.md) | 有绝对常数 $e>0$ 使 $x\ge1+e$，这里只控制上指数 |
| B3 | [分离多点](twoplane/envelope.md)、[树上净荷](returnpath/transit.md) | 在 $p$ 接近一的反设下控制[远点到整迹](returnpath/row.md)和[近端长游程](returnpath/loop.md)，不要求 $x$ 接近一 |
| B4 | [两外段](stair/outer.md)、[四壳矩](splice/excursion.md) | 在二点幂二的假设下，任意分量的二荷加权游程给 $1/6$ 的衰减幂。$N=3,4$ 得 $x>1+13/2000$ |
| B5 | B4、[相邻高度](splice/neighbor.md) | [多次首达的共同余表](splice/common.md)给 $N=3,4$ 的 $x>1+9/500$ |
| B6 | [时段末图](stair/terminal.md)、[任意时段的真点](overlap/interval.md) | [非平面首越](overlap/cut.md)在大距离档节省一项幂。对数密度的异点导数比较仍有分量限制 |
| B7 | [双平面](arrival/planes.md) | $N\ge4$ 的[内窗条件亏损](newton/defect.md)在 $\rho<12/5$ 可用。$N\ge5$ 的[振幅读数](newton/reveal.md)把跨距损失传到两种臂染色后的分布 |
| B8 | B3、[同终点两桥](returnpath/window.md) | [整迹与首达前缀的两处首交](returnpath/power.md)给 $p\ge1+e$，$e>0$ 为绝对常数。故可选 $3/2<\rho<2$ 的无穷纪录，C7 不需另假设这类纪录存在 |
| B9 | [公共短步链](returnpath/shell.md)、[同图多段](returnpath/tree.md)、[邻高层](splice/neighbor.md) | [显式普通盒和增益](returnpath/quantitative.md)给 $x\ge51/50$，适用于全部固定有限分量 |
| B10 | [首交三荷](newton/growth.md)、[轴向比较](newton/axis.md) | [同时比较两种荷](newton/third.md)给 $11x\le22p-6$，特别 $x=2$ 时 $p\ge14/11$ |
| B11 | B6、[长折返](overlap/return.md) | [首越后段不按幂放大](overlap/front.md)在 $N=3,4$ 的 $x=1$ 反设下成立。这一反设已被排除，未延伸到 B9 的实际范围 |
| B12 | B3 的真迹行、[带权变差](arrival/frontcost.md) | [十六阶行矩](splice/variation.md)在慢增长时去掉真首达前历史最高层的间隙，仍有权。另有[高分量的变表比较](splice/ambient.md) |
| B13 | B3、[标记穿越的七表](splice/seven.md)、[长游程](splice/travel.md)、[同终点估计](returnpath/terminal.md) | [逐段调号](splice/row.md)给 $x\ge51/47$，再经[余表五阶](splice/five.md)和[双出现字](returnpath/order.md)得 $x\ge85/76$ |
| B14 | B3、[高荷分离](newton/charge.md)、[两根弱端](overlap/metric.md)的标签选择 | [任意指定配对](returnpath/pair.md)逐边付普通磁权、逐处付额外荷权，至多损失任意小幂。另有[两个中心](returnpath/triangle.md)、[错开位置](returnpath/offset.md)及[所有配对的和](splice/density.md) |
| B15 | B10 的轴比较、[二荷纪录比例](newton/count.md)、[同表短步链](overlap/contact.md) | 在磁上指数二、$p\le3/2$ 时，[指定列的公共点](newton/contact.md)有更强覆盖限制。另有[多处融合](newton/fusion.md)、[同入格盒](overlap/cover.md)及[两次卷积](newton/convolution.md) |
| B16 | B8、B14、[余表两胞核和](returnpath/rectangle.md) | [显式二荷时间](returnpath/clock.md)给 $p\ge 1+10^{-9}$ |
| B17 | B14、[同表角图](stair/terminal.md) | [双角插值](newton/operator.md)改善任意指定时段的末图算子上界。另有[首越两段染色](overlap/color.md) |
| B18 | [反向实场](plateau/current.md)、B14、[二荷纪录比例](newton/count.md) | [事后选择探针](newton/response.md)给宽纪录上 $d_R\gtrsim b_R$ 等。$x=2$ 的平坦纪录上[余图最大相对能量](newton/energy.md)以正概率至少为 $c_\xi d_R^{-\xi}$，任意 $0<\xi<3/19$ |
| B19 | B13、[加权游程割](splice/cut.md) | 普通上增长 $x\ge47/42$。继续按[净位移](returnpath/compact.md)、[双序选取](splice/select.md)、[跨割计数](splice/span.md)、[门槛积分](returnpath/profile.md)及[长游程尾](splice/tail.md)压缩冲突费用 |
| B20 | [同图角桥](continuation/budget/slow.md)、B14 | [标记邻域](newton/neighborhood.md)和[删去一侧终窗](newton/filter.md)在 $x=2$ 时将沿桥读数的远端损失控制到二荷平方的尾和。另有任意两张铁磁 XY 图[不同侧的二点差](newton/duhamel.md) |
| B21 | B19 的选段、[多角表调号](splice/harmonic.md) | 取一、二荷同时接近最大的一种取号在[四端反例](returnpath/signature.md)中失败，较弱的最大值乘积条件仍待证 |
| B22 | B20、B10 的首交及轴比较 | [正向两种角荷](newton/forward.md)及[起点读数截断](newton/cap.md)给 $25p\ge9+12x$。$x=2$ 时 $p\ge33/25$。另有[空盒检验](newton/void.md)、[对数下降](returnpath/logarithm.md)和[末图算子](newton/volterra.md) |
| B23 | B22、[有直径的簇](newton/edge.md)、[两侧角图](newton/second.md) | $x=2$ 时[初图在去重真迹上的算子](newton/trace.md)要有幂增长。用[真迹初图上界](returnpath/initial.md)和[角荷符号字](splice/word.md)得 $p\ge 4/3$。另有[大游程数](returnpath/finite.md)和[初末混合](returnpath/mixed.md) |
| B24 | B14、B23 的初图、[不等端点](returnpath/asymmetric.md)、[慢二荷比较](returnpath/slow.md) | [树的逐层计费](returnpath/balance.md)、[游程门槛](splice/chain.md)给 $p\ge213/200$。另有[初图算子的指数范围](splice/power.md) |
| B25 | B24、B19、[混合端窗](newton/mixed.md)、[第二次比较](newton/twice.md) | [两标记距离](newton/reach.md)与[两种门槛](returnpath/peak.md)给 $p\ge13/12$，从而每个 $23/12<\rho<2$ 可用 |
| B26 | B25、[钉点比较](newton/pin.md)、[同时加辅助腿](splice/anchor.md) | [三腿近点对](returnpath/triad.md)与[树上门槛](returnpath/gap.md)给 **$p>12/11$**，特别 $\rho=21/11$ 的二荷纪录可用。另有[两对同号腿](splice/parallel.md)、[同点代表](newton/companion.md) |
| B27 | A5、B26、[割上观测](../../../phase-diagram/work/xy/slice.md)、[旋转分部积分](curvature/rotation.md) | [格边布朗桥](onset/seam.md)使两割上的预测梯度同时可积。对两道割上的宏观分离真端，删去普通桥以后重抽的两份割报告，其平均卡方散度至少为 $c/(R g_R)^2$ |
| B28 | B26、[初末批预读](returnpath/escape.md)、[两腿保留](newton/explicit.md) | [受限尺度](splice/interval.md)和[近点对再接回](returnpath/triple.md)给 $p>1.1$ |
| B29 | B28 的混合迹、[全长树](newton/arm.md) | [合并初图算子](splice/reserve.md)与[真磁边计费](newton/tenth.md)得 **$p>1.112$**，特别可取 $\rho=1.888$ |
| B30 | B27、[噪声分隔](../continuity/noisy-path.md) | [两片薄壳](onset/shell.md)允许按点稀疏和删去两端小球。只测至多 $N-2$ 轴时有[反射上界](fock/turn.md) |
| B31 | B27、B30 的空轴比较、[单轴投影](../../../phase-diagram/work/contraction/projection.md) | [单侧振幅响应](onset/radius.md)分离可见内盒磁化和未见二点，误差 $O((R^3g_R b_R)^{1/6})$。另有[内点高矩](fock/annulus.md) |
| B32 | [两荷锥](../continuity/cone-source.md)、[穿边计数](../continuity/charge-cycle.md)、[分块染色](traceaxis/color.md) | [半图定向界](onset/charge.md)以两种方向的几何平均支配可见协方差，穿边后验之差的平方给出指定配对之差。[六边形](schur/diamond.md)排除逐表以避开割的路支配 |
| B33 | B29 的两胞估计、[真迹初图界](newton/separate.md)、[跨距](returnpath/toggle.md) | [双出现字的打包割](returnpath/packing.md)给 $x>1.12$，[保住跨距](returnpath/switch.md)和[三分之二调号](newton/twelfth.md)给 **$p>1.12$**。另有[两边比较](newton/exchange.md)和[加权式](newton/extra.md) |
| B34 | B31 的可见投影、[两圈平方和](splice/loop.md)、[可见旋转流](fock/current.md) | [旋转与调号](fock/border.md)给 **$N=3,4$ 时 $p\ge9/8$**，一般分量只需其中 (2)。另见[一端散度](fock/divergence.md)。此处与 B33 均不假定 W |
| B35 | B32 的穿边表、[真实停留](traceaxis/active.md)、[边报告](../continuity/noisy-path.md) | [首穿因子分解](onset/landing.md)用只穿一次的桥控制裸首段平方和。[高斯产生算子](onset/create.md)保留两端的真实首穿前缀，给出向对侧预测转移的积分误差 |
| B36 | B33、B34 的旋转流 | [三角首碰](duplicate/encounter.md)与[同一热项的插值](duplicate/lower.md)给 $p\ge102/91$。另由[两圈壳和](newton/cycle.md)、[调号](newton/walsh.md)及[第四次](newton/fourth.md)得 $x=2$ 时 $p>85/63$ |
| B37 | B34 的 (2)、[正交平面](duplicate/orthogonal.md)、[无根圈末表](duplicate/root.md)、[两圈壳和](newton/cycle.md) | [同一配法](splice/network.md)保留条件二荷平方和，接[初末混合迹](returnpath/midpoint.md)，**所有固定有限 $N\ge3$ 有 $p\ge9/8$**，另见[末表根两腿](fock/root.md) |
| B38 | B37 的初图算子、B36 的调号 | [带远磁纪录的下界](newton/limit.md)给 **$x=2\Rightarrow p\ge15/11$**。B36 至 B38 均不假设 W |
| B39 | B31、[逐点留一](splice/ramp.md) | 给内部振幅同一份坐标梯度预算。另有[分开的两近端](newton/twopoint.md)的初图磁核加权截断 |
| B40 | B37 的去重迹、[游程位移](fock/jump.md) | [逐档跨盒](returnpath/cost.md)从初图二范数给壳上元素和。[临界位移](returnpath/critical.md)和[和差角矩](newton/half.md)改善两类游程数。[两根转移](fock/transfer.md)在无根圈初图另有算子界时给 $p\ge13/11$ |
| B41 | [钉点时间](reconnect/pin.md)、[两块卷积](traceaxis/color.md)、[首越覆盖](armmass/record.md) | [未来点变差](onset/future.md)及[首越分档](onset/front.md)把早段费用放在原路的初图角核。[三或四轴投影](onset/subspace.md)在任意分量保留换窗比，[选择比例](returnpath/fraction.md)保持首达点数。在 B40 的条件下有幂节省 |
| B42 | B37 的换臂、[逐边权](returnpath/pair.md) | [成组标记](newton/group.md)与[磁腿最后一次换臂](fock/last.md)保留部分跨距二荷，排除一类宏观接触 |
| B43 | [一访壳](twoplane/regular.md)、[两次标记的角矩](onset/planes.md#两枚近点只付一半的闭圈费用) | [同图逐项积](newton/width.md)、[保留外距](newton/outer.md)及[实轴与圆周](newton/cross.md)给内端 $\rho<2$ 纪录、外端 $X_s\lesssim s^3g_s$ 时 $b_s\gtrsim_\epsilon b_r(g_s/g_r)^{2+\epsilon}$。不用 W |
| B44 | A1、[内部角熵](splice/entropy.md)所用的整盒耦合、[内外压强](../uniform-phase-diagram/center/shell.md) | [任意局部方向](splice/direct.md)、[坏点比例](splice/bulk.md)与[一批小窗](splice/packet.md)和[多对匹配](splice/match.md)限制未动盒内的响应损失，不保证特定格点有正底 |
| B45 | B37、B40 的游程 | [两条游程](fock/cross.md)按合并净荷计费。[远距临界幂](fock/level.md)与[高响应点](fock/batch.md)给出 $x=9/8$ 时远距热项取等的必要条件 |
| B46 | [空轴比较](../continuity/last-axis.md)、[实锥三阶判别式](slow/array.md) | 任意有限零场球面图上，[单轴两层](onset/average.md)之后用**[逐点停报](onset/clock.md)** 去掉平方和代价。$A=G_{EE},r=G_{Ew},l=G_{Ey}$，任意非负对角 $D$ 有 $G(w,y)\gtrsim(r^\top D l)^2/(r^\top D A D l)$ |
| B47 | [留侧前缀](slow/half.md)、[小盘](slow/array.md)、[点差](../ward/flux/chart.md) | [三次对数间隙](onset/distance.md)和[双点平滑](onset/pixel.md)同时恢复多项式批量的真前缀后点对。接 B46 给所有宽纪录的内盒反平均值，外端任意弱 |
| B48 | B44、[首达后收尾](splice/closure.md)、[多端](splice/many.md) | [平行线](splice/column.md)、[包围层](splice/closed.md)、[反射立方体](splice/cube.md)给三四分量的幂下界。任意分量由[消去](splice/cancel.md)、[法向外推](splice/blaschke.md)得[未动侧全点对](splice/depth.md)下界 $\exp(-C\log^5 R)$ |
| B49 | B32、B44 | [固定割点](schur/ladder.md)、[有向角核](splice/charged.md)、[单侧法向外推](splice/inward.md)及[单根抽取](schur/diagonal.md)把响应下界传到首层 |
| B50 | [高荷递推](continuation/budget/response.md)、[反向实场](plateau/current.md) | [不留侧的全程磁衰减](nullcone/kernel.md)及[任意后选点集](nullcone/sparse.md)给 $V_t(S,S)\lesssim R^\epsilon(\#S)^{35/18}$，用宽纪录，不用 W |
| B51 | B32、B46 的自适应停报 | [固定有荷表](schur/report.md)在局部换单位后给有向版本，分母只用正向核。[列消去](schur/occupation.md)、[自选单位](schur/scale.md)及[多档](schur/tier.md)限制割上的响应 |
| B52 | B46、[横向实场](schur/triangle.md) | [逐层二点](nullcone/orbit.md)、[近共线子窗](nullcone/balance.md)及[圆周图](fock/circle.md)给任意弱双端普通桥末图上第三窗自配期望的双边比较及全程上尾 |
| B53 | B52、[指定接法](traceaxis/active.md) | [换端变化](nullcone/change.md)、[负矩和变差截断](fock/reserve.md)以及[四次分部](nullcone/fourth.md)在暂留总变差时保住另一真端的正幂响应 |
| B54 | B45、B53、[双角](slow/angle.md) | 三四分量的[局部删桥](fock/erase.md)、[总变差](fock/variation.md)和[双弱端卷积](fock/weak.md)。[按二荷时间](fock/range.md)在 $p=9/8$ 给任意幂分离内盒的全程自配恢复，真端距取磁纪录 |
| B55 | B46 至 B49、B52 的第三窗上尾 | [包围层](splice/remez.md)和[整块比较](newton/patch.md)控制留侧桥的逐点下界。另有[有荷层](schur/enclosure.md)、[法向分位数](schur/median.md)与[斜向插值](schur/oblique.md) |
| B56 | B44、B46 | [转场](splice/angle.md)、[逐对缩放](splice/gauge.md)和[响应分档](splice/level.md)限制未动侧上同时出现许多分裂 |
| B57 | B43 的内外尺度、B46、B52 | [末图两起点](newton/terminal.md)及[弱端转移](newton/transport.md)把两尺度比较转为抽样律的重叠。[一访位置](newton/locate.md)、[振幅辨色](newton/sector.md)给传递失败时的检验 |
| B58 | B34 的旋转流、B37、[磁系数](returnpath/pair.md) | [磁历史纪录与稍后取窗](fock/scale.md)给 $p=9/8\Rightarrow x<21/16$ 且普通下指数至多 $(59-\sqrt{409})/32$ |
| B59 | B37 的角矩计价、B40 的游程 | [两组各三荷](fock/third.md)在 $x=9/8$ 将游程计数的距离比指数降至 $15/16$。[单个磁盒](fock/single.md)在 $p=9/8$、$X_R\le R^{9/8+o(1)}$ 时强迫跨盒接触列含端距至少 $R^{1-o(1)}$ 的游程 |
| B60 | B43、B46、B57 | [按起点筛选](newton/selection.md)及[保留受控点对](newton/truncation.md)给 $2\le\rho<12/5$ 时 $b_s/g_s^2\gtrsim Y^{6/\rho-2}/[1+\log(2+Y/u)]^C$，其中 $Y=b_r/g_r^2,\ u=g_s/g_r$，外端要求 $X_s\lesssim s^3 g_s$ |
| B61 | B52、B57、[带背景的四标签比较](../large-charge/labelexchange.md) | [三桥](overlap/triangle.md)、[交错分辨](overlap/affinity.md)及[指定两枚真终点](overlap/negative.md)在 $v=b_s/b_r=o(u^2)$ 时给出忘掉原桥后的终点乘积与给出原桥后的分辨，去掉三荷与对数要求 |
| B62 | B57、[单圈时间](insert/sample.md)、[根触面](../continuity/real-wick.md) | [真实桥直径](overlap/escape.md)在 $2\le\rho<3$ 控制外端响应加权后的长桥。[树例](overlap/tree.md)排除用此项与同号四点亏损在一般有限图上控制磁预测 |
| B63 | B51、B55 | [中值取样](schur/forest.md)、[一批表](schur/catalog.md)和[首层幂下界](schur/relative.md)用于任意平衡角表和真实留侧桥。要求普通盒和可比于轴值乘体积，且轴值跨距有相对严格幂 |
| B64 | B51、[弱腿逐配对](unmarked/extra/weak.md)、[两窗半正定](../../../phase-diagram/work/doubling/twin.md) | [有向四点核](newton/directed.md)将固定远窗下的二荷比例在两个普通尺度间传递。长步损失距离比平方，短步有小亏损时只损一个与步长上界无关的常数 |
| B65 | B51 的平衡角表、[两荷源](../continuity/cone-source.md) | [Laguerre 多项式](schur/laguerre.md)以各窗自身亏损及窗间有向总量控制任意阶消去 |
| B66 | B51、B43 的厚壳、[一访弱腿](twoplane/weak.md) | [合并同号磁腿](onset/fuse.md)在任何固定远锚把单点二荷传到每个近点，再用反向核从近团合回去。任意分量，不用 W |
| B67 | B66、[单端替换](../xy-cft/endpoint/two.md) | [两团逐点界](onset/pin.md)在三处合格半径 $r,s\le R$ 给任意朝向的同号四点 $\asymp b_R^2/(d_rd_s)$，这里 $d_t=b_t t^3/X_t$。一团合点时删掉相应分母 |
| B68 | B66、[同窗三次比较](returnpath/cube.md) | **[无损跨距](onset/ratio.md)** 在 $3/2<\rho<3$ 的内端纪录、普通盒和与轴值乘体积可比的外端给 $b_s/g_s^2\gtrsim b_r/g_r^2$。无需 W，排除 B57、B61 传递失败的相应分支 |
| B69 | B67、[两路切口](../xy-cft/endpoint/two.md)、[普通桥分格](twoplane/average.md) | [真桥小盒](onset/visit.md)保留指定两端的一访费用。按小盒占时加权后，在合格尺度 $t$，占时的各阶矩由 $t^3b_t$ 的相应幂上盖 |
| B70 | B64、[谱量下降](newton/slice.md) | [远窗逐层传递](newton/relay.md)无须 W 有 **$x=2\Rightarrow p=2$**。在 W 下还有 $b_s/b_r\gtrsim_\epsilon (s/r)^{1-\epsilon}(g_s/g_r)^2$ |
| B71 | B70、B8 | [磁纪录](newton/magnetic.md)在 W 下给 $p\ge2x-2$，且磁指数 $\alpha>1$ 的纪录给任意 $5-2\alpha<\nu<3$ 的二荷纪录。[回归选择](newton/tangent.md)用上指数 $x$ 取磁链 |
| B72 | B71、[镜像预测](onset/gap.md) | [半空间预测](newton/plane.md)只要求普通磁幂小于二，保留多质量下的严格项。[预测误差的推论](newton/iteration.md)在误差足够小时给全尺度可积纪录 |
| B73 | B63、B65、[稀疏取样](schur/remainder.md)、[经验窗](schur/sample.md) | 在 W 且普通盒和与轴值乘体积全尺度可比时，[首层下界](schur/refine.md)对有荷割及真桥未动侧允许牛顿次，给出幂门槛以下的对数落差指数尾 |
| B74 | B45、B58 | $p=9/8$ 时，[一行角桥](fock/row.md)在三、四分量给 $X_R=R^{9/8+o(1)}$ 与三阶内纯角荷的等幂，并迫使同窗两角桥重合时间至少为 $R^{3/8-o(1)}$ |
| B75 | B37、B45 的游程、下界另用 B74 | [真迹五次方](fock/five.md)对任意分量给边长 $D$ 内初图角核迹限制的 Hilbert–Schmidt 范数 $\lesssim_\epsilon R^\epsilon D^{(6p-3)/5}$。在 $p=9/8$ 时三四分量的算子范数也必须达到 $3/4$ 幂 |
| B76 | B73、[实源次数](schur/order.md)、[格步平均](schur/interior.md) | [真实留侧图的任意负矩](schur/inverse.md)可支付[首穿权](schur/return.md)上任意固定数目的额外角对，适用于全分量。另见[有荷表的首根条件](schur/resonance.md)，条件待证 |
| B77 | B45、B74 的磁窗、[游程总位移](fock/third.md) | [高响应公共点](fock/marked.md)和[大跳后](fock/after.md)在 $x=9/8$ 且初始振幅饱和时，给两个有大公共时间的点团及两条各自的大跳。只扣开段时两端仍高响应，扣到终窗后三四分量的高响应公共时间仅有零次上幂 |
| B78 | B58、B74 的未乘正交权部分、[真桥染色](traceaxis/color.md) | [按真实余表重抽](onset/repaint.md)把高分量 $p=9/8$ 且磁增长偏离此幂的情形归到一个有余量的求和检验。若 $r$ 为内距，允许重抽损失 $(R/r)^{5/16}$，已知三、四分量损失至多一 |
| B79 | B70、B71、[角 Gram](../xy-cft/endpoint/angle.md) | 三、四分量的[行列式与单键响应](newton/minor.md)给 W 下 $p\ge3x/2-1$。全分量的[接触频率](newton/gap.md)把差额 $x-p$ 归到达到上指数的序列中纯接触所占的频率 |
| B80 | B76、B79 的普通区间 | 在尺度的一段内有普通比较即有[区间留侧下界](newton/corridor.md)，条件是两端距割够深，未到首层 |
| B81 | B36、B58、B78 | 不用 W，[首碰后保留窗内距离](fock/collision.md)给 $p=9/8$ 时 $153/140<\liminf\log_R X_R\le x<183/160$。若首碰估计再省 $1/40$ 幂，则上下指数同为 $9/8$ |
| B82 | B81、[实际时间](traceaxis/active.md) | [平行臂占时](fock/ratio.md)把 B81 所缺改进归到 $F^5V_2\lesssim_*V_3$，树上成立。[带标记矩阵](onset/harmonic.md)在一般角图给出含相消项的精确界。若所需比较有幂损失，一臂、二臂的归一占时均值之比必须趋一 |
| B83 | B82、[双图初访](continuation/shift/angle.md)、[指定配对的单边重数](reconnect/edgecount.md) | [多处阻尼](fock/laplace.md)及[接纳点的访问次数](fock/retune.md)在比例相消时强制三角形扣量后的荷比下降、两份试验都出现对数多个公共点。单批的访问与余量矩适用全部分量 |
| B84 | B34、[相图组的高点截断](../../../phase-diagram/work/fieldpower/cut.md)、[磁化比的分部](../../../phase-diagram/work/percolation/picone.md) | [旋转流的分列截断](fock/column.md)在取正部后保留凸性余项，用负项支付发出端切幅，给接收点的一次微分估计。低响应一端的剩余通量待控 |
| B85 | [开链染色](traceaxis/color.md)、[二次场的角比较](traceaxis/field.md) | [四分量两种分面](frame/sectorpair.md)把单色偶矩在相反平面势下的偶部变化量控制为剂量平方乘开链二访矩，奇部有精确一阶项 |
| B86 | B67、B85、[短表](../../../phase-diagram/work/targetclock/chart.md)、[实际时间分格](../../../phase-diagram/work/targetclock/reserve.md)、[两根远腿](../../../phase-diagram/work/targetclock/distant.md) | [站点势窗口](frame/sector.md)在四分量给两平面的真实小剂量 Taylor 余项。远盒宽度 $r$ 上给 $t/m_r$ 的相反势时，磁二点相对响应除以 $t$ 与 $b_R^2/(b_s b_r)$ 可比，不用 W |
| B87 | B85、B86 的本地短表、[站点分格](../../../phase-diagram/work/targetclock/reserve.md) | [二荷偶部](frame/even.md)在四分量和势远离两端时有一致的二次误差。用一条带奇数枚标记的闭迹支付异势平面里同号腿互接的开销。奇部的一访仍是正剂量的平均 |
| B88 | B85、[两块的合并图](../../../phase-diagram/work/doubling/merged.md)、[无序对](discovery/gap.md) | [和报告的系数](frame/coefficient.md)在四分量把两份振幅和上任意标记的每个矩控为同一组真桥的一访加余图矩。两种标记之差只保留奇次，至少两访 |
| B89 | [多层物理矩递推](../large-charge/mergepair.md)、B3 的逐腿上界、[层内谱锥](../../../phase-diagram/work/targetclock/projection.md) | [真面二荷预测](frame/layer.md)在 $1<\rho<2$ 纪录上有 $C_p b_R$ 的全部固定阶矩，无需 W |
| B90 | B85、B86 | [反侧二次势](frame/dose.md)在四分量给归一权传至真面的 $O(t^{3/2})$ 误差。B87 的奇部可用零剂量导数，不要求二荷局部平方可积 |
| B91 | B88、[两块合并图](../../../phase-diagram/work/doubling/merged.md) | [相邻边的正分部](duplicate/incidence.md)为四分量的任意非负和报告测试给出共用的无色边缘。[合并图的半边选择](duplicate/halfedge.md)把每个格点的一次测试换为两个整数及合并半度的函数 |
| B92 | B91、[两组外腿的合并](duplicate/gate.md)、[删失位](reconnect/bit.md) | [相对定向](duplicate/relative.md)在四分量将正交亏损化为有界单位流的预测二阶矩。[秩一增边](duplicate/coupled.md)使两个流平方在同一个报告试验中可判别 |
| B93 | [实锥](../continuity/cone-source.md)、B3 的逐腿上界 | [多仿射消去近对](fock/resolvent.md)与[匹配累积量](fock/cumulant.md)在全部分量宽纪录给 $k\ge3$ 的磁累积量及 Wick 张量 Hilbert–Schmidt 范数界，W 下趋零 |
| B94 | B93 的锥展开、[两块根谱](fock/pencil.md)、[整盒熵的回填](matched/entropy.md) | [全阶反射薄层](fock/layer.md)和[创新矩](matched/moment.md)只要 $G_{ij}/g_R\lesssim(R/(1+d(i,j)))^\rho,\ \rho<2$，给全部固定有限分量磁单位下任意固定精度报告相对匹配高斯的对数似然全部固定阶矩，无需 W |
| B95 | B92 | [换份圈集](duplicate/reroute.md)把同图双源与两份独立源之间的差写成保留原定向的换份计数差 |
| B96 | B94 的反射薄层 | [内部迹](harmonic/contraction.md)及[双层配分](harmonic/overlap.md)对独立或互为镜像的两层，在全部固定有限分量保持精确的二次迹主项。W 下固定正距和小剂量可换同格距联合高斯 |
| B97 | [逐腿权](twoplane/envelope.md)、[辅助偶极](../large-charge/tensorhardy.md)、[大圈高次和](nullcone/wide.md) | [两团同号](blocktilt/cluster.md)逐处省半幂。在 $\rho<2$ 的宽纪录，分离多圈各阶矩和权的连续性不需 $b_R/g_R$ 下界。加 W 即可用 D102 的反射复制下界 |
| B98 | B94 | [匹配似然的幂](harmonic/renyi.md)在全分量宽纪录给任意固定磁精度的正矩及小逆矩，允许先给真面，不需 W |
| B99 | B95、[独立桥交叠](symmetric/shell.md) | [实际激活](duplicate/star.md)、[直线段](duplicate/corridor.md)及[分管手术](duplicate/bundle.md)在四分量可积纪录上给直到对数长度的同时激活交叠。W 要求大量线段能被同一次换份移走。[盒外判据](duplicate/outside.md)与[自选分隔集](duplicate/separator.md)控制交点周围删除后两块同时断开的质量 |
| B100 | B85、B86、[无色染色](coloring/limit.md) | [四分量的真实二次势](fock/pressure.md)在宽纪录给中心化单圈二次和去对角、无色圈换权及扣去二次项的配分极限，不用 W |
| B101 | B94、B98 | [分层精度](harmonic/intensity.md)将匹配 Rényi 积分上界的指数增量放到 $c/T$。[高精度条件矩](harmonic/high.md)允许随实际停止精度计费，未给任意增长速度的收敛 |
| B102 | B89、[相向测试](flux/facing.md) | [两侧之间的一枚二荷](flux/bridge.md)允许两侧任意指数倒数和小于一。一枚中间点在真面预测上的乘法因此可反复使用 |
| B103 | B97、B100 的圈分格、[正间隙](../continuity/prediction.md) | [按距离分档](blocktilt/shell.md)在所有固定分量、$3/2<\rho<7/4$ 下给无色圈二次和的中心化近对方差界，不用 W |
| B104 | B97、B100、[两平面染色](traceaxis/color.md) | [两份圈表的差](blocktilt/fair.md)在四分量宽纪录给中心化二次和的全部固定矩及近对消去，可在固定批同窗磁桥后使用 |
| B105 | [自适应观察](../continuity/noisy-path.md)、[端点因子](cascade/extreme.md) | [最后一次负二次项](flux/penalty.md)可在终局除去，同时保留磁平方预测。增量精度条件需放宽 |
| B106 | B105、[平移平方](../continuity/cone-source.md) | [去掉未知色的指数边](flux/factor.md)、[逐因子的等号](flux/incidence.md)允许同时测未报告两轴的内积。所得边因子有固定的归一式 |
| B107 | [宽纪录上的普通核](twoplane/regular.md)、[磁红外消失](summable/vanish.md) | [真边交换子](overlap/commutator.md)迫使两外端反对称连通四点的逆磁核范数按 $R g_R$ 的负幂增长，不使用 W |
| B108 | [实际中段](armmass/middle.md)、[异号外臂的旧界](armmass/seventh.md)、[单边重数](../switch/visit/mark.md)、[带窗高荷](slow/quartic.md) | [两头共用磁场](armmass/paired.md)在所有分量按三、四荷的几何平均控制中段二荷积分。三四分量保留四荷的 $1/5$ 次幂，同尺度费用至多 $C R^6 b_R^{22/5} g_R^{-6/5}$，不加小幂 |
| B109 | B89、B102 | [延长条件链](frame/fold.md)对任意可逆链给两端相隔多走 $2l$ 步后的联合概率下界。在 $1<\rho<2$ 纪录上，真面中间二荷插入保留两端联合概率任意接近一次的幂，角频率层与单轴 Walsh 层可在横向平均后使用 |
| B110 | [实场交错](traceaxis/tilt.md)、[两枚正平方](largefield/boost.md) | [冻结横向振幅](axispair/freeze.md)以两份斜率比较两律亲和度。[仅一枚正根](axispair/spike.md)给两窗常数十六。[首根分裂](axispair/pencil.md)用两类源对同一张表作比较。[两窗模型](axispair/example.md)及其[角系数](axispair/test.md)、[整张单位球表](axispair/array.md)说明只用列出的锥与角条件仍允许反向斜率，例子的相互作用不同于原图 |
| B111 | B67、[普通背景](larger/ordinary.md)、[投影](larger/spectral.md) | [远近两种背景](frame/repeat.md)在四分量给两真点同时重复的归一行和，无需二荷比正底。要求磁二点向外幂超过 $(3+\sqrt5)/4$，并有向内二荷纪录 |
| B112 | B111、[移动镜面](larger/wall.md) | [双带移动](frame/rear.md)在四分量控制预选真点的一访上偏差。[整胞下偏差](frame/grid.md)允许看过路径再挑真点。两项均用未动开侧，无 W |
| B113 | B110 | [小末图亏损](axispair/small.md)与[第一根以外的尾](axispair/tail.md)给有限图两处斜率乘积的带误差界。[虚点](axispair/ghost.md)和[反向实场](axispair/reverse.md)从两窗增量下估各阶角响应 |
| B114 | B110 | [一枚桥后的行](axispair/density.md)有逆密度弱三次矩。[一根集中的质量](axispair/atom.md)、[共同终窗](axispair/many.md)、[多枚实际起点](axispair/label.md)保留任意固定数目的旧桥，指数依枚数而变 |
| B115 | B112、[监测](arrival/monitor.md) | [多对数空带](fock/slide.md)可改成[固定空带](fock/hinge.md)。在当前界面反射后只展开一份条件均值，三四分量的普通上偏差可看过旧路再选全胞任一真点。四分量另有任意弱端的一访下界 |
| B116 | B111、[两种剥取](larger/ordinary.md) | [小偶极的一批背景](frame/dipole.md)和[补入同一枚窗](frame/multi.md)给四分量任意固定多枚分离二荷的带内算子界。[随机方向](fock/random.md)、[实轴背景](fock/sector.md)、[三分量版本](fock/orbit.md)给同一上界。小盒 $d\le s$ 不必是纪录 |
| B117 | B115、B116、[弱腿分格](replica/continuation.md) | [交换后只保留一枚位置](frame/stay.md)在固定比例空带与两种增长条件下给三四分量的任意弱端续桥高矩，四分量另有定时概率。允许看过旧路选择端点及读取时刻，无 W |
| B118 | B116、B117 | [任意短带](frame/thin.md)的整层空间可放非中性词。[分别选位置](frame/gap.md)与[接近同高时求和](frame/adjacent.md)给三四分量续桥的任意小集幂界，四分量还有弱端的同级换胞及小集响应 |
| B119 | [色配对](../os/vector/cluster.md)、[纵轴](insert/phase.md) | [无迹二次词](flux/twinword.md)与[任意阶球谐](flux/twinrank.md)按删掉自身方块的普通磁核积和式计费。另得[矩阵场预解式](flux/twindet.md)和[圈表访问](flux/twincircle.md)，全分量，无 W |
| B120 | B115、B116 | 三分量的[实参数](fock/julia.md)、[随机方向逐对读取](fock/reveal.md)和[同层移动](fock/smear.md)给[同窗中心化](fock/cyclecenter.md)。[真点一访](fock/dwell.md)将 B117、B118 的换胞及定时概率在 $\rho<2$ 时扩至三分量 |
| B121 | B116、[有限图角荷稳定性](../continuity/cone-source.md) | [分组压强](frame/pressure.md)及[带内中心化](frame/center.md)使普通腿的插入在任意两张远层之间趋于原图均值乘整层转移，全部固定分量。三分量的[实锥插入](fock/pairpressure.md)、[随机角压强](fock/group.md)、[多仿式取根](fock/release.md)、[真点调制](fock/carrier.md)和[薄层积分](fock/ribbon.md)还允许法向分离的二荷。各自有向外幂条件 |
| B122 | B116、B121 | [先剥普通端口](fock/pursuit.md)令所有所需行可取任意 $0<\delta<1$。[真二荷各设一个可删伙伴](fock/freecenter.md)给三四分量的整层中心化，无 W。另有[面对角的成组位移](fock/slant.md)和[多尺度平滑](fock/steer.md)给空间分离真点的各阶格差 |
| B123 | B115、[空背景实根式](larger/spectral.md) | [多模板一起取二阶范数](frame/array.md)在三四分量给旧桥以后磁行误差的统一平方和，不要求原图行本身平方可积 |
| B124 | B122、B123 | [从带到空间](fock/spatial.md)准许真点在任意方向分离。[盒外预测](fock/exterior.md)对三四分量预定的普通磁窗给失效尺度数的幂次尾界，指数依赖失效比例 |
| B125 | B124 | [含一枚圈的出盒费用](fock/boxclock.md)与[盒内位置表](fock/boxtable.md)给只留完整盒时四分量一正多负二荷与普通腿、三分量普通表等的联合位置比较。可用归一光滑旧端或未归一真点，误差依完整倍率按幂次下降 |
| B126 | [有场真桥](../continuity/real-wick.md)、[振幅格条件](../os/vector/cluster.md) | [同时固定一组自旋](harmonic/forced.md)在有限图给定向响应的上界。三四分量还可控制在该集合上任意删弱长度后的磁二点 |
| B127 | B125、[单轴实场](fock/ghost.md) | [三分量完整盒](fock/singlebox.md)保留一枚真二荷及任意固定数目普通端。按真二荷位置取绝对值，普通腿联合位置权事先给定 |
| B128 | B126、[两块边强](plateau/radial.md) | [改动集两侧](harmonic/sandwich.md)给定半径表减弱后，磁二点的任一方向变化可由两端全正边界磁化的乘积控制。三四分量另有混合图的两种行积 |
| B129 | [折返费用](overlap/return.md)、[共同交换](../xy-cft/endpoint/groups.md)、B37 | [以另一根作时间标记](harmonic/returnmark.md)在三四分量把远行项中的磁增长换成二荷时间增长。首越结论只在局部增长够慢时使用 |
| B130 | [双角](reconnect/cluster.md)、[分离词上界](twoplane/envelope.md) | [分组的正交符号](fock/hadamard.md)给全分量条件圆周桥出盒质量的高矩，带 $1+R^2 B_R$ 因子。增长倍率不足时仍有损失 |
| B131 | [两窗实场](largefield/gauss.md)、[同号矩阵](summable/average.md) | [最近磁根](forecast/first.md)在全分量给同号亏损的跨窗上界。在[首根以内](forecast/allroot.md)还控制任意颜色的混合累积量 |
| B132 | B130、[两团真二荷](fock/opposite.md)、B125 | [触壁根圈](fock/spread.md)、[角表高矩](fock/higher.md)、[完整大盒](fock/tower.md)与[新桥时间矩](fock/envelope.md)。三四分量在全部旧前缀上取得出盒费用的高矩，四分量可同时保留任意固定多枚互离真二荷 |
| B133 | [普通桥首达](continuation/response/all.md)、[单点亏损](../../../phase-diagram/work/fieldpower/pole.md) | [三次矩](harmonic/frontmoment.md)和[保留当前窗亏损](harmonic/frontloss.md)给全分量普通桥在首越点的响应上界。三四分量在 W 下另有相对小量。[相对起点的面](harmonic/fixedheight.md)可逐张指定 |
| B134 | B131、[反向场](axispair/angle.md) | [复场的行和](forecast/cone.md)与[两窗零点的幂界](forecast/pairlaw.md)。[逐档计数](forecast/binwise.md)进一步将两窗同号亏损的六次幂控制在两份单腿亏损乘积的单位内 |
| B135 | B134、[两窗单腿](harmonic/bilateral.md) | [谱带运输](forecast/transport.md)将倒根质量在对数坐标送到有界密度。[全色复小场](forecast/color.md)、[全实轴](forecast/arc.md)给两种最近磁根控制 |
| B136 | [两窗与场腿](../../../phase-diagram/work/fieldpower/coefficient.md)、[两块](../center-plane/twoblock.md) | [保留一侧](fock/outlet.md)、[保留两侧](fock/twoside.md)和[变转角](fock/rotate.md)估计任意编号的通场腿。两侧估计允许任意固定 $N\ge3$ |
| B137 | B136、[内尺度](replica/collar.md)、[横向弱端](twoplane/weak.md) | [同向外壁](fock/squeeze.md)、[平移](fock/pivot.md)和[分支重排](fock/harvest.md)给三四分量完整盒的确定性夹逼。单锚点的异号二荷平均误差只付外壁磁化平方除普通盒均值 |
| B138 | [同一位置的球面条件](traceaxis/slope.md)、B133 | [钉点后第一刀](harmonic/gate.md)给任意有限分量真到达时的全部同号插入，以及任意候选集的加权三次矩 |
| B139 | B124、B125、B130、B138、[同点切口](twoplane/cut.md) | [失效尺度的二点下降](frame/drop.md)与[真实终点和切口](frame/ticket.md)在三四分量完整盒上控制普通磁表的位置误差。以真实切口为中心，保留首越量级的筛选，若两个增长幂均趋 $9/8$ 则有效尺度至少保留 $11/24-o(1)$ 倍总层数的对数下降。未转成筛选代价 |
| B140 | B122、B132、B139 | [一批窄带](frame/stack.md)对三四分量的条件角表给跨尺度任意固定次的乘积界。[首越筛选](frame/stripprice.md)在四分量完整盒中允许任意固定多枚带号二荷与普通腿，按高度分组，保留 B139 的真切口费用。用二荷时仍需向外幂 |
| B141 | B137、[同向投影](../../../phase-diagram/work/oneaxis/signed.md) | [同向壁费用](fock/price.md)给三四分量外壁磁化平方上界 $\min\{R a_R,R^{-2\gamma}\}$，$\gamma<7/71$。可把 C224 用于任意旧图及一批幂小尺度 |
| B142 | B122、B140、[触壁根圈](fock/ghost.md) | [按各自邻距](fock/sizes.md)、[实轴换色](fock/axle.md)及[合并方向](fock/balance.md)在三分量可积纪录给整盒切口的二荷下降费用，允许任意预设的联合权，绝对值在位置和外 |
| B143 | B138、[角荷几何平均](../../../phase-diagram/work/fieldpower/ribbon.md)、[半径导数](traceaxis/slope.md) | [沿桥变差](harmonic/variation.md)及[真二荷](harmonic/priced.md)控制三四分量对固定起点的磁响应。反读时[先合并全部入口](harmonic/passage.md)将一面首达代价转为带附加臂的根闭迹 |
| B144 | [两侧实配对](../continuity/real-wick.md) | [带同号臂的触面费用](harmonic/screen.md)及[两侧过割](harmonic/rowgap.md)在全分量有限反射图给有重数的半正定余量和逐位置的二次矩 |
| B145 | [指定链的换色](traceaxis/color.md)、[宽纪录的圈矩](nullcone/wide.md)、[同轴四刀](duplicate/scalarpair.md) | [分离标记和中段](fock/mixed.md)及[三实轴重接](fock/braid.md)在原图上给所有有限 $N\ge3$ 的一访绝对连续性。报告后自选点集，主桥余时四阶矩受末图同终窗新桥在该集时间均值加格距的正幂控制。无需 W |
| B146 | B138、B143 | [全程的活动响应](harmonic/ceiling.md)及[真首越最后一段](harmonic/spacing.md)在 $p=x=9/8$ 时，将三四分量首越的响应放大限于最后 $R^{11/16+\epsilon}$ 步 |
| B147 | B146、[同迹游程](fock/jump.md) | [单向角矩阵](harmonic/chainrow.md)、[大跨度](harmonic/shortrange.md)和[逆序释放](harmonic/release.md)在全分量把首越响应上界归到一条普通桥的迹上，按两种次序分别去掉部分跨度。尚未控制所需的算子范数 |
| B148 | [两份定向](../../../phase-diagram/work/neutrality/euler.md) | [异星混合导数](harmonic/arcpair.md)在固定圆周图将一荷的二次响应控制为增添一对二荷的费用 |
| B149 | B147、B148 | [两次切开](harmonic/stretch.md)在 $p=x=9/8$ 时将实际首越后的大放大限于先近后远的一支带二荷的角表，适用全分量 |
| B150 | B138、B139、B146、[整数凸性](../../../phase-diagram/work/fieldpower/ribbon.md) | [活动响应](rise/integer.md)在全分量给真实对数时间下所有整数 $m\ge2$ 的 $m^2-1$ 次矩。三四分量 B139 也允许所有这些整数 |
| B151 | B146、B150、[末图两胞](arrival/rectangle.md)、[真点平均](arrival/frontcost.md) | [按最高层抽取](rise/layer.md)对真首达以前的响应变差给无权估计。三四分量 $p=x=9/8$ 且本列同幂时只余 $R^{19/32+\epsilon}$ 步，末段的响应放大待排除 |
| B152 | B115、B117、[报告监测](arrival/monitor.md) | [同面旧端](flux/slice.md)、[移动镜面](flux/advance.md)和[入盒换端](flux/relay.md)给三四分量实际终点的指定高度费用。最后一项仍要求已读路径的全局高度约束 |
| B153 | [联合小亏损](slow/sample.md)、[条件角图](amplitude/tilt.md) | [成对磁窗](flux/duo.md)在普通图给许多条件交叉二点同时偏小的任意幂代价，允许每对相关趋一 |
| B154 | [同窗变差](continuation/energy/window.md)、[五次合并](splice/five.md)、[半径导数](traceaxis/slope.md) | 三四分量在[沿桥读另两根磁腿](rise/variation.md)时用共同角点得到实际核总变差，不计两根探针的自配方差，起端可以任意弱 |
| B155 | B154、[后验熵](traceaxis/charge.md)、[向内增长](twoplane/regular.md) | [末图磁核的逐对熵](rise/spatial.md)对原图普通桥及任意分离真点成立，费用 $1+(X_s/s^{9/8})^{8/5}$，不需 W |
| B156 | [一访三角](traceaxis/active.md)、[行列式](newton/minor.md)、[同轴四槽](blocktilt/diamond.md) | [一条指定直连](rise/six.md)在三四分量有限图保留另外两个伙伴的各自费用，无两伙伴之间的短边。假设有两枚满足对角优势的辅助窗 |
| B157 | B156 的两次换端、[同纵轴截断](armmass/commonthird.md)、[批量换端](../xy-cft/endpoint/groups.md) | [唯一内边与一次割](rise/inner.md)在三四分量有限图上按每次重复付一份二荷比，指定内边逐条支付，可用最大生成树的平方和 |
| B158 | B157、B118、[带内平移](frame/gap.md)、[动整行](frame/array.md) | [有效空带的多点费用](rise/cell.md)给同胞的逐行平方和及一枚任意弱外腿的价格。该页 (1) 另用 W 和 B79 |
| B159 | B154 的合并、[三荷与旧点](harmonic/priced.md)、[半径导数](traceaxis/slope.md) | [旧点的低响应变差](axispair/aged.md)与[对数变化](axispair/temper.md)控制三四分量桥途中对先前真实位置的磁行，起端任意弱 |
| B160 | [相邻荷商](blocktilt/derivative.md)、[同纵轴实稳定](blocktilt/diamond.md) | 有限图上按[真实三荷的增量](harmonic/increment.md)保留带臂时间的正项。[两根极点](harmonic/nativepair.md)把混合三荷系数和三条共表臂的一访联系起来，全部有限分量 |
| B161 | [普通和二荷逐腿权](armmass/commonthird.md)、[六面传播](../continuity/prediction.md) | [镜像分母](axispair/wedge.md)配合[反射转向](axispair/turn.md)给[混色三荷](axispair/exterior.md)的真单位上界。所有固定有限分量，不用 W，内档可用任一固定正指数的二荷纪录 |
| B162 | B160、B161、[两团比较](onset/pin.md)、[三色检验](blocktilt/testcharge.md)的代数 | [不借 W 的投影](axispair/positive.md)与[两次冻结近腿](axispair/ratio.md)给[三荷下指数小于六的选择](axispair/selection.md)，经 B161 适用全部有限分量 |
| B163 | B74、B162、[余图两色分格](axispair/visibility.md)、[单标签交换](../xy-cft/endpoint/groups.md) | [一近一远的实际桥](rise/transit.md)和[合并内档](rise/range.md#任意固定阶数共用一张表)把共同二荷指数降至任意 $\rho>\max(3/2,\sigma/3)$，使用真三荷乘二荷比包络的下指数小于 $\sigma<6$。三四分量 $p=9/8$ 时有正对数下密度，可取 $\rho<19/10$ |
| B164 | B161–B163、[双胞分格](fock/bottleneck.md)、[六面传播](../continuity/prediction.md) | [两座小盒的轴向分离](rise/arch.md)、[单点三荷的伙伴](rise/line.md)给严格向外幂下一列带中逐腿可和的上界。[共同方向伙伴的内边商](rise/first.md)不增，两枚真三荷只有一根互配时也能保留其余四份普通伙伴费用，全部有限分量 |
| B165 | [两团](onset/pin.md)、[普通桥的绝对时间](traceaxis/active.md) | [相隔两条独立原图桥](axispair/barrier.md)在 $p<3/2$ 且 $d_R/d_r\to0$ 时通常相距幂长，共表压制须来自沿迹削弱半径的配分有负混合导数，全部有限分量 |
| B166 | B164、[活动时间的绝对密度](traceaxis/active.md) | [预报三次积分](axispair/budget.md)由真三荷控制。[独立前缀的径向混合](axispair/preheat.md)在三四分量给单档 $e^l R^6 k_R g_R^{1/5}$，最小增长下达到临界幂 |
| B167 | B164、[角方向和两块格条件](../os/vector/cluster.md) | [一至三荷混用的内边价格](rise/port.md)及[按各带差额连通](rise/debt.md)控制四分量整列的二阶槽，要求单带子表正底，单真点无 W 即可 |
| B168 | B167、[实锥分组](fock/pairpressure.md)、[局部取根](fock/release.md) | [整层上任意真三荷的中心化](rise/slab.md)，四分量带两端用全部向量，不要求点的高度分离，单带子表正底如 B167 |
| B169 | [逐枚交换](../xy-cft/endpoint/groups.md) | [两份稳定分布的同集重叠](axispair/common.md)给任意有限分量移动 $m$ 枚的平方根和，只付 $e^m$ |
| B170 | [普通断口](fock/pursuit.md)、[同时取根](fock/release.md)、[转向](fock/steer.md) | 三分量在严格向外幂下，[任意固定次数](harmonic/repetition.md)及[空间转向](harmonic/turning.md)给整层中心化，每枚真点的 $h$ 荷用 $g_s^{h/2}(b_s/g_s)^{h-1}$ |
| B171 | [二荷整层](fock/freecenter.md)、[矩阵切口](tensor/cut.md)、[单色 Wick](../os/vector/cluster.md) | [交替加长](harmonic/shelter.md)与[真实空轴占时](harmonic/axialtime.md)给保留旧有角表及新增桥的空位时间界。三分量 |
| B172 | B164、B171、[实际切口](traceaxis/active.md) | [一条共同终窗的行和](axispair/row.md)将三分量真三荷费用归到一行几何平均。给出删空处的时间与导数两种读法，未得所需价格 |
| B173 | B74、[真实时间](traceaxis/active.md)、[末图插值](slow/angle.md) | [命中真点前的磁响应变差](rise/terminal.md)在到点单臂保留事件概率，按离点距离及剩余高度分档。三四分量 $p=9/8$ |
| B174 | [两块格条件](../center-plane/twoblock.md)、[两根空轴](../os/vector/cluster.md) | [钉集的单点半径导数](rise/pin.md)在三四分量可按原图二荷的钉壁边缘和收费，[极点法](../../../phase-diagram/work/turn/pin.md)又去尽对数 |
| B175 | B74、[末图平方和](harmonic/chainrow.md)、[正交块](duplicate/orthogonal.md)、[半径导数](traceaxis/slope.md) | [活动点平方权的远处变差](rise/reverse.md)在三四分量 $p=9/8$ 给终时二次矩 $R^{-1/8+o(1)}$ 和任一正幂以远的相对幂省 |
| B176 | B174、B175 | [增长钉集](rise/wall.md)在 B175 条件下若活动权超过末值一个幂，迫使任意小幂以内、某一正幂以外的中档至少有正比于 $\log R$ 的相对下降 |
| B177 | B81、[两组换色](fock/relay.md) | [两次抽取首碰位置](fock/quadruple.md)及[保留盒和单调](fock/narrow.md)将 $p=9/8$ 时所有分量的必要范围收至 $45/41\le\liminf\log_R X_R\le x<1827/1600$ |
| B178 | B177、[同档插值](fock/splitnorm.md) | [交换两臂的尾段](fock/twinarm.md)和[同臂的一段](fock/gaparm.md)将一次矩超额逼到避开另一臂的同一段，等幂互离的损失降到 $3/200$。[磁增长](fock/narrow.md)上端改进为 $x<2283/2000$ |
| B179 | B37 的游程、[两种合并](fock/third.md) | [在每个互离段调一次号](forecast/jet.md)给全分量 $x=9/8$ 下任意游程的计数界 $s^{1/40}(D/s)^{5/8}$，加上步数条件可去前因子 |
| B180 | B179、[开段扣完后](fock/after.md)、[整数表凹性](fock/batch.md) | [端点两侧](forecast/elbow.md)、[跨过大跳切口](forecast/hinge.md)与[多个环带](forecast/nest.md)强制同一外臂在多档上跨越，并给出扣完各跨段的共同余图角荷指数。全分量，$x=9/8$ 与相应饱和 |
| B181 | B174、B175、[末图矩形](returnpath/rectangle.md) | [真迹到任一点的一列](rise/vector.md)先平方求和再选点。三四分量 $p=9/8$ 得离迹距离的 $-3/2$ 幂及任意点远段的幂省 |
| B182 | B151、B181、[概率鞅](stair/adaptive.md) | [事后选定各真实高度的位置](rise/pilot.md)后全部远距的总变差在高度平方和中只付活动二次矩乘一个小幂，含贴面远横距 |
| B183 | [两块格条件](../center-plane/twoblock.md) | [补场或恢复余部](flux/collar.md)在三四分量给两张半径图的横向全角词单侧比较。[两群钉点转角](flux/crosspin.md)控制任意同向磁场的对数配分随另一批半径的变化 |
| B184 | B180 | [穿环中段](forecast/cuff.md)与[两端继续取游程](forecast/fork.md)给 $x=9/8$ 下真角桥接点两侧跨越的迭代 |
| B185 | B175、B181、B183 | [正交场的似然](flux/drain.md)与[有限场的对数损失](flux/dry.md)将三四分量 $p=9/8$ 的大响应限于比任意固定幂还近的区域 |
| B186 | B185 | [局部过密分支](flux/island.md)、[两图展开](flux/duhamel.md)及[有限多段扣量](forecast/patch.md)给远处核费用。逐项选择不同的扣量仍待控制 |
| B187 | B186、B181 | [改变续路终窗的最大核](flux/maximal.md)、[两端局部平方](forecast/scatter.md)、[球间往返与散布](forecast/parcel.md)及[同段活动读数](flux/localrow.md)把远距变差转为同一活动段的局部平方和费用 |
| B188 | B185、B187 | [首出小盒](flux/exitmass.md)与[最低值后的新损失](flux/trough.md)限制大活动响应需要的局部变差。[单点微分](rise/pin.md#无误差版本)另可去对数及加性误差 |
| B189 | B185、B187、B188 | [随机钉壁宽度](forecast/rim.md)对中档变差的近点部分给小量，需排除同阶段局部平方权的放大 |
| B190 | B180、B184 | [高响应切口的真分枝](forecast/palm.md)及[单条角桥的分枝计数](forecast/breadth.md)把 $9/8$ 饱和化为两侧的磁核和下界 |
| B191 | [多仿实根](reconnect/exchange.md)、[原轴与面对角](fock/slant.md)、[真面插值](rise/entry.md) | [分块共同中心化](duplicate/blockzero.md)与[真面普通磁行](duplicate/entrance.md)给全分量幂次空带上逐位置核的相对幂精度及整行平方和。按裸前缀略去任意逆幂质量，不用 W |
| B192 | B191、[成组交换](../xy-cft/endpoint/groups.md)、[实际换色](traceaxis/color.md) | [可删偶极](duplicate/dualcell.md)、[径向矩](duplicate/radial.md)和[幂次空带的分离词](duplicate/clearance.md)把真面前缀以后的真一、二荷及普通腿联合绝对误差推广至全部固定有限分量，仍需幂次间隔 |
| B193 | B192、[普通标记](traceaxis/active.md) | [幂次空带的任意单弱端](duplicate/gatehouse.md)在全部有限分量给换胞、正时间和任意阶小集界。$\rho<3$ 宽二荷纪录，无须 W 或严格向外幂 |
| B194 | B193、[条件源交错](traceaxis/exchange.md) | [两份保留指定腿的比较](duplicate/deduct.md)及[双弱端与另一根桥](duplicate/carriage.md)在全分量真面幂次空带给 $M+A$ 单位下的全部固定阶时间矩和小集界。未将单位换成 $A$ |
| B195 | B125、[实根访问数](fock/polynomial.md) | [多窗共同偏差](fock/panel.md)在三四分量给任意高阶同号角矩读数。一张面或有限点外部可付任意次幂，整盒还需同时触壁 |

## 桥、圈和磁链

| 编号 | 直接前提 | 结论与证明 |
| --- | --- | --- |
| C1 | [平面荷源](../continuity/cone-source.md)、[实际时间](traceaxis/active.md) | 有限图上[三组零方向](nullcone/triangle.md)和[直达线](nullcone/direct.md)控制带外臂的任意荷响应 |
| C2 | [同图盒平均](continuation/scales/ordinary.md)、平面荷源 | [电阻选角](nullcone/forest.md)给两桥相遇的两阶乘界。可积纪录上另有[任意位移的二阶矩](nullcone/offset.md)，用 $b_R^3g_R$ 单位，不用 W |
| C3 | A2、W、[宽二荷纪录](twoplane/current.md) | [磁链](tensor/apply.md)给共同分离极限 $G,K$ 及 $2\alpha^2G^2\le K\le4\alpha^2G^2$。这里 $G$ 已按 $g_R$ 除过，$K$ 按 $b_R^2$ 除过 |
| C4 | C3、辅助虚磁源、实根倒数平方和 | [逐图估计](nullcone/diagram.md#高次项)修复高次代价。在可积纪录的牛顿情形，[单圈柱矩](nullcone/weight.md#单圈的柱矩)合计次序后至多 $B^{k+1}(k!)^2$。先固定层及矩阶 $k$ |
| C5 | C4 的实根计算、[行缩放](nullcone/scale.md) | [生成树求和](nullcone/tree.md)可在可积纪录下降至一个阶乘。另有[宽纪录的逐边距离界](duplicate/mixed.md)和分离混色磁链 |
| C6 | C3、[真实前缀换端](replica/witness.md)、[衰减读数](saturation/zero.md) | [近场上界](continuation/first.md)为 $O(r/\sqrt{\Phi(r)})$。无限谱总质量时趋零。该文连续对照也满足此上界 |
| C7 | C3、B8 可选的 $\rho<2$、[反射拼接](continuation/predict/mirror.md) | [首达入步与真实面终点](overlap/prefix.md)给标记二阶界。[面终点](overlap/face.md)撤去标记后，相对独立面面积有幂尾 |
| C8 | C3、可积纪录、[混色磁链](polar/all.md) | [余张量](frequency/residual.md)给 $D_T=\alpha{:X^\top T X:}/2+E_T$，整族 $E_T$ 与磁场 $X$ 概率独立 |
| C9 | C5、[分离高荷](armmass/commonthird.md) | [高次和](nullcone/wide.md)在宽纪录上保留无原子真空圈表。[接地电势](nullcone/ground.md)、[同号反射](nullcone/fold.md)给 W 下跨窗余圈和开路的指数估计 |
| C10 | A1、[全格定量旋转](../../../phase-diagram/work/neutrality/rotation.md)、[分离标签](twoplane/envelope.md) | [保留磁分母](onset/radial.md)给任意距离上 $K_{ij}/G_{ij}\lesssim Y_r/X_r$ 和混合一访，其中 $Y_r$ 为二荷盒和。不需 W 或纪录 |
| C11 | [两点硬命中](continuation/ising/pair.md)、[叶子实现](fock/leaf.md) | 全有限图的整体分隔集比较与时间衰减比较等价，逐点套用可失败。[强边收缩](schur/contraction.md)可把障碍带到加权三维格图 |
| C12 | C11、[高斯槽](../continuity/real-wick.md) | [矩阵路径和](onset/slot.md)给整体比较的充分条件及起点切线。[大剂量](schur/dose.md)在临界大环面上要求各点剂量都有足够大的下界 |
| C13 | C3、B8、[二荷旋转](../../../phase-diagram/work/neutrality/record.md) | [回归纪录](onset/recurrent.md)可在同一极限令两端 $G(t)=t^{\beta-3+o(1)}$，$p\le\beta\le2$。$\beta=2$ 给牛顿，$\beta<2$ 给 C6 的严格幂上界与[有限扭角](continuation/link/flux.md)的无限谱条件 |
| C14 | C3、C9、[逐表追加](nullcone/append.md)、[新增桥计数](nullcone/count.md) | [全部分量投影](nullcone/full.md)给[真前缀末标记](nullcone/prefix.md)及未动侧[全部占用预解式](nullcone/entrance.md)。[扫掠核](nullcone/landing.md)给常数一的势序 |
| C15 | C14、C7 的平面条件 | [真面时钟](nullcone/face.md)给首达条件指数律。[六腿二次型](nullcone/negative.md)到[自选终点压缩](nullcone/compress.md)，给定首达报告的整行可由细胞平均按总变差恢复 |
| C16 | C11、C12 | [秩一新边](fock/arm.md)的任意多条同端桥可共同削弱，含[对数凹单点权](fock/axis.md)。[两处剂量](fock/two.md)满足整体比较。[带场平均逆阵](schur/precision.md)的逐步加强不成立 |
| C17 | C3、[薄磁端](replica/roughend.md)、[单层预测](continuation/ising/plane.md)、[相对增长](continuation/ising/growth.md)、[无接触传递](continuation/scales/interval.md) | [一对镜像窗](onset/gap.md)在 $\rho<2$ 的纪录上有 $H\ge L-o(B)$。若全尺度另有 $B-H\ge(1+\epsilon)(B-L)-o(B)$，则 W 强迫所有磁极限牛顿且 $p=x=2$，与 A7 在三、四分量冲突 |
| C18 | C3、C17 的薄磁端与平面谱、[同号预测](../continuity/predict-ward.md) | [跨面矩比](fock/clock.md)在 $\rho<2$、固定正体窗时给 $\inf_{v\ge0}\mathbb E L_v^2/(\mathbb E L_v)^2\to 2\mathcal B/\mathcal L$，可用逐点变化的面权 |
| C19 | C14、C15 | [附加固定条桥](nullcone/stack.md)及[整组面终点](nullcone/vector.md)推广细胞平均后的总变差收敛。[联合条件公式](nullcone/conditional.md)还可保留未动侧任意固定次占用及非负势 |
| C20 | C13 的磁谱、[有角斜板](flux/board.md)、[角流谱](../../../phase-diagram/work/neutrality/edge.md) | 在任何磁四点 Wick 子列上，[电荷计数](flux/charge.md)给有界质量段的支撑点数上界。若有界段内无限，则 $R c(1/R)\to\infty$，[四面体分割](flux/tetrahedron.md)的净流逃出任意有界集，可[删去局部圈](flux/mask.md)。包括 C13 的 $\beta<2$ |
| C21 | C15、C19 | [两桥](nullcone/two.md)、[给定真实点端](nullcone/named.md)、[三桥](nullcone/turnpair.md)和[指定标签](nullcone/label.md)给两条指定桥首达报告后的联合面端压缩。[未动侧实访](nullcone/visit.md)允许保留访问次序和停留 |
| C22 | C17、C18、[首访闭迹移植](fock/splice.md) | [最优非负面钟](fock/optimal.md)在标记前后有独立指数极限。[短时尾判据](fock/palm.md)仍需一致可积性 |
| C23 | C13、C17、[单切频](schur/frequency.md) | [两层间距](schur/layer.md)在 $\beta<2$ 时将反驳 W 所需的混合余量下界系数降至任意正常数 |
| C24 | C11 的分隔集、[首越染色](overlap/color.md) | [互补振幅预测](overlap/predict.md)把 $H-L$ 写成两种系数的混合协方差。[单轴分部积分](overlap/stein.md)对多点剂量成立。另有[两处首越接入短路](overlap/hide.md) |
| C25 | C11、实锥、[两种复零方向](fock/polynomial.md) | 任一格点上，同端多桥访问条数的加权多项式实根，访问时间的正半轴密度对数凹。另有[自由树的任意割](schur/tree.md) |
| C26 | C17、C23 的逐频表示、[真面 Markov 性](../ising-ii/plane.md) | [薄带线性投影](schur/strip.md)允许 $o(R)$ 层全部有号权。真实弱剂量已产生非线性差。[删圈跳差](schur/depletion.md)给等价积分中的损失项，[固定选点](schur/pivot.md)可失败 |
| C27 | C26、[真前缀投影](overlap/project.md)、[换根](overlap/root.md) | $N=3,4$ 时由[补偿鞅](overlap/control.md)给[初图角行](schur/angular.md)的七阶增长检验 |
| C28 | C26、[带噪声的实路](../continuity/noisy-path.md)、[单面条件高斯](positive/mirror.md) | [薄带复原](onset/noisy.md)给越来越弱的逐点报告，误差和任意阶总梯度的平方同时可控。多质量时存在带内近乎正交于全部磁坐标的非退化高斯方向 |
| C29 | C28、[多项式回归](positive/regression.md) | [后验四阶积分](onset/pulse.md)在任意确定报告次序下都收敛到非线性预测收益，镜像两端的积分平方差趋零。可无逆矩阵作单侧检验 |
| C30 | C20 的有角板、[两次斜反射](flux/corner.md)、[局部弦](flux/chord.md) | [窄缝横移](flux/slit.md)在有界段内无限磁质量时迫使任意固定比例格盒的过环次数平方和的任意大于一次的矩发散。另有[双外域质量算子](flux/exterior.md) |
| C31 | C21、[三色标记](nullcone/mark.md)、[余圈](nullcone/tag.md) | [任意多枚外桥标记](nullcone/outside.md)和[同桥局部平均](nullcone/palmhat.md)给[所属桥](nullcone/owned.md)的联合式。[同桥与外桥](nullcone/couple.md)、[三色三枚](nullcone/triple.md)给[泊松观测](nullcone/poisson.md)保留真实访问点的条件面端压缩。全样本结论限 $N\ge4$ |
| C32 | C28、C29 的后验微分 | [预定窗](overlap/filter.md)和[带外窗](overlap/outside.md)使无限磁谱支撑迫使三阶及四阶响应的加权平方积分有正底。对任意固定 $0<\epsilon<1$ 可用宽 $R^{1-\epsilon}$ 的薄带，窗与带相距至少 $R/2$ |
| C33 | C32、[未接场桥](overlap/shield.md) | [自适应停读](overlap/pass.md)在真实观测律下给异常点组成的长连通段。另有 C27 的[行矩改进](overlap/row.md) |
| C34 | C31、[插入次序](nullcone/shuffle.md) | $N$ 枚真实标记的任意次序可分。另有[三色四枚](nullcone/four.md)和[分段](nullcone/interval.md)，后者在 $N\ge2d+1$ 时保留 $d-1$ 个分割点及全部泊松标记所属的段 |
| C35 | C20、[两侧横移](flux/count.md)、[实时间消接触](frequency/projection.md) | [稀疏磁质量](flux/spectrum.md)在幂历史指数小于一时给每个质量在连续角流谱中的份额。[紧化流谱](flux/profile.md)另给对数矩条件 |
| C36 | C11、C24 的首达、C25 的零方向 | [沿桥改变预测](schur/entrance.md)给真实前缀下的径向积分。独立地，[每桥一个断口](fock/break.md)给多变量稳定性 |
| C37 | C28、[按预测偏差换测度](fock/line.md) | 自适应漏去一条方向以保持平衡，恢复该方向的任意等长时段须能辨明终局两种配置 |
| C38 | C34、[余圈的颜色](nullcone/more.md) | $N\ge5$ 时在真实定序标记上可超过 $N$ 枚，允许的数目见该文门槛 |
| C39 | C33、[自选分隔面](overlap/flow.md)、[真实占时](overlap/current.md) | [穿带历史](overlap/history.md)、[二阶回归](overlap/regression.md)、[附加独立高斯](overlap/ridge.md)将多质量要求的三阶或四阶后验响应传给同一条穿带桥的真首达点 |
| C40 | C32、C37、[块最大相关](../continuity/maximal.md) | [精确面窗](onset/project.md)给任意多固定数目的全分量有权总变差收敛，窗可有任意小光滑扰动。[转动](fock/frame.md)另有不扰动的有限组 |
| C41 | C40、[只余一枚标量](fock/one.md) | [小实场差](fock/mode.md)在多质量时可避开全部宏观低模，仍有大响应 |
| C42 | [实场协方差](../continuity/real-wick.md)、C36 的一访 | [留一根空轴的三点界](schur/triangle.md)及[有号子式](schur/gram.md)控制未接场核的梯度。[两枚高斯探针](schur/quadratic.md)可用满秩实场 |
| C43 | C30、C9 的跨窗界 | [同尺度四臂检验](flux/four.md)给双对数尺度范围内的低尾发散。另有[两腿共同推进](flux/boost.md)和[轨道](flux/orbit.md) |
| C44 | C42、[真实协方差比较](../continuity/real-wick.md) | 全色报告下的[积分三角](schur/entropy.md)可[只留实际协方差](schur/symmetric.md)。[共形 Killing 方程](schur/killing.md)及[球面单点式](schur/local.md)用无迹部分控制其余导数 |
| C45 | C39、[自选割的三阶漂移](overlap/cheap.md) | [反馈](overlap/feedback.md)和[剩余剂量](overlap/reserve.md)把弱二点和强三阶集中在同一份终时真桥的首达集合，另有[四阶](overlap/survivor.md) |
| C46 | C43、[同侧壳](flux/cone.md)、[两根相向的推进](flux/opposite.md) | [一流的全质量结论](flux/diagonal.md)与[全部磁词](flux/fock.md)免除磁谱尾条件。[二次过环](flux/window.md)和[样条截断](flux/slow.md)只需二次矩及任意缓慢扩张的尺度范围 |
| C47 | C43、C46 | [四臂对数门槛](flux/seven.md)和[电流响应](flux/spread.md)进一步加强必要条件 |
| C48 | C13、C46、[弦流极限](flux/limit.md)、[反射谱](flux/shell.md)、[远端](flux/long.md) | 回归幂小于二时，[单尺度二次过环](flux/single.md)发散。[局部守恒净流](flux/law.md)先按固定阈值截二次矩，格距极限后再去截断，仍然无界 |
| C49 | C44、C45 | [同点三输入](schur/triple.md)及[三色散度](schur/curl.md)去掉反对称误差。[六阶](schur/sixth.md)和[各阶](overlap/hierarchy.md)允许保留真实终时首达位置 |
| C50 | C44 的实场比较、[槽上转向损失](overlap/turn.md) | [单轴周期报告](overlap/scalar.md)可复原真面全色预测。[顺应响应的报告](overlap/axis.md)、[方向变分](overlap/tangent.md)和[留直线](overlap/line.md)给单桥转向代价 |
| C51 | B32、C3 | 穿边后验差的均方极限为[两窗的镜像 Gram 行列式](onset/charge.md#两种方向都包含避开割的普通桥)的两倍 |
| C52 | C48、[移动镜位](flux/stripe.md) | [一次过环](flux/mean.md)和[前段平均](flux/prefix.md)将排除非牛顿回归的充分条件降为[相邻端单桥的首达步数](flux/return.md)倒数乘半径立方的平均有界 |
| C53 | C14、C19、[两侧扫掠](overlap/sweep.md) | [半空间入口](overlap/inside.md)和[直角盒](overlap/corner.md)、[两面入口](overlap/box.md)给任意 Yukawa 混合的入口密度。[越面超额](overlap/excess.md)在谱总质量无穷时给真实越面后折回且越面段定标时间为零的正质量 |
| C54 | C53、[后段指定切口](overlap/slice.md) | [末标记以前](overlap/suffix.md)允许时钟重访前缀。[单侧换窗](blocktilt/side.md)在停前另有一枚靠面旧时间时给两臂的生存幂。另见[逐格选窗](overlap/window.md)和[两端保留短段](blocktilt/edge.md) |
| C55 | C3、B35、[末图中心矩](saturation/center.md) | [首穿的粒子数](schur/particle.md)控制任意筛选向量在磁空间的投影。[共同经验核](schur/empirical.md)给逐份收缩，真面上另有[迹的费用](schur/trace.md) |
| C56 | C3、C17 的面条件、C28 的高斯刚性、C55 的末图中心矩 | [真面逐点加荷](onset/translate.md)在磁窗抽样下保持可见磁预测，尚非首达抽样。[真实游程旋转](schur/rotation.md)和[单步移荷](schur/hop.md)给同总荷位移的导数和费用 |
| C57 | C45、C49、C50 | [两段报告](schur/phase.md)把三阶检验降至重复色。[纯符号复原](overlap/sign.md)和[单星模拟](overlap/star.md)只需每点一枚过原点的符号 |
| C58 | C12、C26 | [按时间独立分槽](onset/ban.md)将硬命中或稀疏衰减化为一套边权上的整组开路禁用。[分块公式](onset/bundle.md)给等价的矩阵加权式及跨块秩一的证明 |
| C59 | C16、[加权方差](continuation/ising/gram.md) | [共同高斯报告](onset/mode.md)一次删去少于 $N$ 个重叠方向的新步，每块只用一根窗。[高斯回归](onset/score.md)给去掉秩条件的一条未证逆阵判据 |
| C60 | B35、C56 | [高斯割极角](schur/polar.md)和[变指标收缩](schur/shift.md)控稀疏位置的旋转导数。[局部箭头](schur/count.md)和[直接面边](schur/bond.md)允许远处移荷。[逐移位差](schur/metric.md)给任意点对的可见预测变化 |
| C61 | C53、C54 | [双侧时钟](overlap/shift.md)和[全空间续接](overlap/land.md)保留真实前缀、首次可见出盒的入口及此前全部占用。[嵌套盒](overlap/nest.md)及[旧侧时间](overlap/past.md)还给条件返回 |
| C62 | C55、[三分量经验收缩](largefield/collar.md) | [共同极限入口](largefield/entrance.md)及[空带全秩迹界](largefield/invisible.md)允许分开停止面与反射面 |
| C63 | C14、C53、[双活动点](replica/jointarm.md) | [双桥独立势](largefield/joint.md)、[两枚末标记](largefield/twin.md)和[解析双入口](largefield/double.md)保留双桥联合真前缀 |
| C64 | C63、C15 | [双桥逐格平均](largefield/pixel.md)和[联合首钟](largefield/clock.md)保留指定编号。[任意多桥](largefield/mesh.md)允许任意固定条数同时每条选一个格点 |
| C65 | C56、C60 | [移位对齐](schur/align.md)、[首达对的两荷](schur/palm.md)、[共用磁预测](schur/common.md)把真面移荷误差放在锥条带内。[开侧加腿](schur/stripfield.md)、[正仿射](schur/affine.md)和[有向三角](schur/directed.md)进一步控制局部协方差 |
| C66 | C58、C59 | 共同报告逆阵判据在[割点](nullcone/articulation.md)、[树形](nullcone/heat.md)、[受私人项控制](harmonic/hessian.md)时成立。[整对角](nullcone/diagonal.md)与[逐向热流](harmonic/simultaneous.md)的加强可失败。[半径导数](harmonic/radialgap.md)及[带边界方差](harmonic/parabola.md)处理若干源项 |
| C67 | C61、C63 | [联合一刀](overlap/across.md)、[两刀](overlap/paircut.md)、[共用辅助桥](overlap/cauchy.md)到[多桥](overlap/multiple.md)给各自终窗的入口，含[辅助桥完整报告](overlap/observer.md)和旧侧时间矩，可同时[返回](overlap/twobox.md) |
| C68 | C64、C67 | [逐份编号](largefield/label.md)、[三分量入口剂量](largefield/dose.md)及[任意多枚同桥标记](largefield/cube.md)。在 $\rho<2$ 的真面终窗试验中三分量也可交出[全部泊松观测](largefield/observeall.md)，不保证全部先后 |
| C69 | [弱腿](unmarked/extra/weak.md)、[首根方向](spur/direction.md)、[双臂](spur/barrier.md) | [物理导数](returnpath/drift.md)、[双臂亲和度](overlap/neighborhood.md)、[终点整列对齐](returnpath/align.md)和[预报冻结](returnpath/freeze.md)给同窗亏损趋零时额外首根的必要条件。无需二荷纪录 |
| C70 | C53、C69 的首根方向 | [首达能量](onset/atom.md)给上冲 $d>0$ 时 $\mathcal E_G(\nu)\le2/(Nd)$。在可积纪录的牛顿平台再用[全程律](saturation/zero.md)排除全部额外首根，含[真点起步](overlap/level.md)及确定性盒列 |
| C71 | C14、C61 的改场、[切口两段奇异](polar/jordan.md) | [分块矩阵切口](onset/switch.md)在未动域切一次，前后可在全空间分别用 $d,e$ 色的对称矩阵势，$d+e=N$，不要求两者迹相抵 |
| C72 | C70 的可积牛顿情形、C71、[矩阵识别](../uniform-phase-diagram/ordering/channel.md) | [条件布朗续路](onset/restart.md)给定微观首达前缀后恢复整条后段，允许换到全空间终窗及真点起步。对分母的绝对大小仍无结论 |
| C73 | C14 的两刀、C6 的全程占用 | [时空占用](onset/visible.md)给 $\rho<3$ 的可见轨迹、单跳强度和两段独立占用，不预设跳跃处真点 |
| C74 | C3、C73、[末图集中](saturation/center.md)、[分离上界](offdiagonal/window.md)、[时间矩](offdiagonal/separate.md) | [符号轴](duplicate/cut.md)在可积纪录、[两张平面](onset/planes.md)在 $N\ge5$ 的 $\rho<2$ 纪录、[同一带场圆周](duplicate/angle.md)在**全部分量的 $3/2<\rho<2$ 纪录**恢复任意微观前缀切口。由[停时续路](duplicate/visible.md)得到整条可见过程及任意真停时的右点条件律，两端无瞬时远游 |
| C75 | C74、跳核非零 | [穿层时的球平均](onset/slab.md)在固定正质量桥上同时控制全部前缀和空间中心。两级正差的弱一次费用仅为中心集加厚的体积。余图近场和后段时钟的归一损失在多数高度至多 $C r\log^5(1/r)$ |
| C76 | C69、C70 | [三次比较](returnpath/cube.md)、[两枚正平方](largefield/boost.md)给上冲时入口势的逐点界。[两角](returnpath/phase.md)、[三枚标签](returnpath/label.md)用在有限图上。[一侧首根交错](overlap/heat.md)和[有号二次型](overlap/bilinear.md)控制真前缀当前图另开桥的一访 |
| C77 | C74、C76 | [实际时钟](largefield/visible.md)所取前缀的首根消失。任意真停法的[额外首根限于可见跳跃](largefield/jump.md)，给定前缀后跳后位置无原子。单一质量时所有前缀的首根一致消失 |
| C78 | C69、[反向实场](plateau/current.md) | [末图整行](overlap/relative.md)按任意探针权有相对平方误差。给定主桥真前缀[再读完整辅助桥](largefield/ratio.md)，上冲与活动响应同倍改变，预报不变 |
| C79 | C72、C74、C76、C78 的反向实场 | 在可积纪录上[保留辅助桥](overlap/guest.md)得到 C74。加牛顿核由[每个真前缀](overlap/instant.md)、[另开桥](overlap/reopen.md)及[按次序停下](overlap/sequence.md)恢复多桥前缀和只扣旧时间的新图，误差为总变差小量 |
| C80 | C60、C65、B44 | [真实首穿](splice/raise.md)、[中性配对](splice/balanced.md)、[添腿](splice/incident.md)和[跨割转移](splice/carry.md)给[相邻边](splice/adjacent.md)、[短路](splice/walk.md)、[任意固定倍数](splice/route.md)及[超对数](splice/passage.md)距离内的旋转消失 |
| C81 | C56 的单步移荷、C58 的实高斯槽 | [左右平移](duplicate/reverse.md)和[计数协方差](schur/planeop.md)控制面上移荷。[配对副本](schur/dual.md)、[奇次项](schur/twin.md)及[圈方向方差](schur/polarization.md)保留真实耦合时尚有方向均值 |
| C82 | C16、C59、C66 | [树上计数](nullcone/prune.md)、[实场增边](harmonic/affine.md)、[每次一根方向](harmonic/direction.md)和[周期全格删步](harmonic/lattice.md)给更广的比较。薄带同时删除尚未覆盖 |
| C83 | C79 的可积牛顿情形、C69 | [交错停法](overlap/interlace.md)控制多个活动端共表的首根，允许一枚真起点 |
| C84 | C74、C78 的末图 | [整批辅助桥](onset/guest.md)和[两次随机切口的反读](onset/restore.md)在**任意单一质量**的宽纪录上给真实连续轨迹收敛与所有微观停时的条件布朗续路，C79、C83 的牛顿情形可去掉可积要求 |
| C85 | C74、C77、C84 的辅助桥 | [可见着陆](largefield/landing.md)、[事后择时](largefield/uniform.md)和[真整段](largefield/fulltime.md)使辅助桥不改主桥的可见预报，允许跳跃。另见[未动侧解析密度](duplicate/unswept.md) |
| C86 | C85、[两向停读](duplicate/segment.md) | [重选终刀](duplicate/latest.md)、[格点终窗](duplicate/sample.md)与[整份可见预报](duplicate/suffix.md)只需一段紧邻的旧历史。[格点前补回](duplicate/repaint.md)保留同一角图早段。[换端](blocktilt/exit.md)控制真点出盒前的误差 |
| C87 | C83、C84 的牛顿情形 | [交错相遇](overlap/meeting.md)给活动续接质量相乘，允许[完成部分桥](overlap/subtable.md)、[逐桥选终窗](overlap/label.md)与[另开整批桥](overlap/fresh.md) |
| C88 | C87、[一访加法](overlap/marker.md) | [反向辐角](overlap/argument.md)、[第三实轴](overlap/transverse.md)将一次时间传至所有子表。[各自零方向](overlap/direction.md)保留[指定两端直接相连的一次时间](overlap/join.md) |
| C89 | C69、C77、C87 的有限图换接 | [双活动端](largefield/two.md)、[秩界](largefield/rank.md)及[指定子表](largefield/subset.md)使每根额外根都有一枚指定的活动端。[大实场](largefield/posterior.md)恢复完整辅助表 |
| C90 | C78、C85、C89 | [倒响应比](returnpath/density.md)、[辅助桥前段](returnpath/two.md)、[末段](returnpath/tip.md)及[上冲区间](returnpath/interval.md)限制两桥相遇。[两切口](returnpath/compare.md)给[倒根的振荡](largefield/oscillation.md)及[全值域模数](largefield/modulus.md) |
| C91 | C69、C89、[格点二荷](returnpath/point.md) | [逐点时间的终窗比](returnpath/pole.md)和[单格直接桥](duplicate/polar.md)分离高根切口的一访余量 |
| C92 | C77、[附加局部场](nullcone/probe.md) | [返回真点](nullcone/return.md)、[整段返程](nullcone/revisit.md)、[短段预报](nullcone/still.md)及[格点终窗](nullcone/target.md)限制方差变化。由[真实时长](nullcone/duration.md)、[回避](nullcone/avoid.md)、[格距](nullcone/distance.md)及 B50 可排除再访问已选的 $o(R^{2/77})$ 枚旧点 |
| C93 | B32、C3、[条件预测](onset/charge.md) | [穿边计数的指数项](onset/type.md)对两个荷窗是非负双线性型，偏离原核受镜像二次型支配 |
| C94 | C80、[两向角矩](schur/wall.md) | [三四分量的幂距离](splice/polynomial.md)与[首穿权](schur/carrier.md)把局部旋转消失推至任意 $\delta<1/118$ 的幂距离，局部估计本身不需 W |
| C95 | C66、C82 | [非共线场](harmonic/background.md)、[低秩块](harmonic/graph.md)及[同时钉点](harmonic/augmented.md)。[等强星](harmonic/ray.md)、[不等强星](harmonic/star.md)、[树上方差](harmonic/count.md)和[余量](harmonic/balance.md)给[树的常数一比较](harmonic/tree.md) |
| C96 | C95 | [剂量覆盖](harmonic/cover.md)、[独立接入](harmonic/reserve.md)、[小耦合](harmonic/perturb.md)及[森林增边](harmonic/forest.md)给[体积一致的扰动结果](harmonic/uniform.md) |
| C97 | C95 的有限图消元 | [旧报告](harmonic/partialgram.md)、[逐块接入](harmonic/support.md)、[报告间耦合](harmonic/markov.md)允许秩不限的特定支撑。[两角度](harmonic/angle.md)与[两点分隔](harmonic/series.md)处理树宽二 |
| C98 | C96 的单星余量、A1 | [谱总权](harmonic/transfer.md)、[交错频率](harmonic/chord.md)、[逆磁余量](harmonic/margin.md)和[多枚稀疏点](harmonic/sparse.md)给严格压缩 |
| C99 | C87 至 C89、C91 的一访插入 | [临界实根](overlap/critical.md)、[一枚实轴](overlap/coordinate.md)和[直接接合](overlap/matching.md)可保留多对接法。[两臂各一访](overlap/erase.md)的损失界允许[追加普通桥](overlap/ordinary.md) |
| C100 | C85、C90、C91 | [未动域](returnpath/open.md)、[当前磁行](largefield/exterior.md)及[直接桥](largefield/enclosed.md)确定格点一访密度。另见[局部场](duplicate/sourced.md)和[倒读末段](duplicate/reorder.md)对奇异点的限制 |
| C101 | C90 的倒响应、B52 的有限图比较 | [多次辅助扣桥](nullcone/reciprocal.md)以同一时钟控制倒根变化，[奇异部分](nullcone/singular.md)按倒根漂移计费 |
| C102 | C100 的改序、C85、C91 | [同号两插入](duplicate/separation.md)排除直接中段在两侧均未到达的开半空间占时。[异号两插入](duplicate/predecessor.md)使一访奇异性沿真实时间逆传，不要求正的额外首根 |
| C103 | C100、C102、[条件端点行](newton/row.md) | $N\ge4$ 时[中段转移](duplicate/transfer.md)在可积二荷纪录上消去一访奇异部分，宽纪录还须其 (5) |
| C104 | C103 的中段、[双壳](duplicate/shellpair.md) | [两内刀](duplicate/interior.md)、[单轴共用](duplicate/scalarpair.md)及[三角圈](duplicate/trianglepair.md)在 $N\ge5$、$3/2<\rho<2$ 给任意真实停法下一访绝对连续与正额外根处的逐格等号。尚未排除额外根 |
| C105 | B57、C3 的切口 | [末图二荷高矩](overlap/remnant.md)和[同路连续两刀](overlap/double.md)保留真桥末图与壳分辨。其应用中 $v=o(u^{2+\eta})$ 的分支已由 B68 排除 |
| C106 | C104、C85、[直接桥余量](duplicate/sourced.md) | [正根处的末图响应](duplicate/site.md)与[整批格点终端分离](duplicate/terminal.md)给出按一访强度的极限。五分量起的绝对连续性可允许真点起步和另一终窗 |
| C107 | C106、C76、[低分量首根缺口](spur/lock.md) | [逐点后选子窗](duplicate/selected.md)在全部分量给一访等号。[整批后选](duplicate/table.md)允许在任意固定批新增桥每条报告一格点后，共同选择余下的磁窗。仅控制时间加权部分 |
| C108 | C1 的删圈生成元、[正交亏损](traceaxis/exchange.md)、[空轴比较](schur/gram.md) | [根闭迹亏损漂移](duplicate/drift.md)对所有分量以半径与增键响应的异号项控制全程补偿鞅。XY 无需异号项。宽纪录和 W 下，若正剂量磁二点不集中，必有一张余图上增加某条铁磁键会降低所测方差。另有[原图取时中段](duplicate/drift.md#原图上两次取时的真实响应)的键响应极限 |
| C109 | C3、[真面条件磁律](positive/mirror.md) | [带内磁创新](frame/strip.md)对任意正 Yukawa 混合同时逼近两端预测。第二面可测的有号权若满足磁矩的反射内积公式，则给定第一面后可把带内磁窗按高斯积分消去 |
| C110 | B89、C109、[分离磁链](duplicate/mixed.md)、[真面触达](positive/gain.md) | [余张量的条件二阶矩](frame/predict.md)对 $3/2<\rho<2$ 的宽纪录成立。给定全部磁预测，二荷预测去掉磁平方预测后的协方差恰为余核反射值。在 D93 的饱和情形，真根触面上界可扣去严格正数 |
| C111 | B93、B94、C3 的宽纪录 | [匹配高斯](matched/channel.md)及[自适应试验](matched/adaptive.md)在 W、全部分量 $3/2<\rho<2$ 纪录给整盒报告总变差与相对熵趋零，均值、协方差及中心化高阶张量按全部格点的平方和恢复。格点精度单位为 $1/(R^3g_R)$ |
| C112 | B94、C111、[真面高斯](positive/mirror.md) | [给定全部真面](matched/plane.md)后，距面固定正距的任意有限磁精度整盒报告在总变差和熵下恢复高斯条件律，允许多质量磁谱 |
| C113 | C110、C112、C111 的自适应试验 | [反侧二荷](matched/remote.md)在任意这类报告下的预测由高斯磁预测的二次型给出，余项预测全部消失 |
| C114 | C109、C110、[微小近场](blocktilt/probe.md)、[噪声积分](../continuity/noisy-path.md) | [任意强度的逐点报告](matched/probe.md)含精确读出。在宽纪录上根闭迹软命中除以 $b_R$ 后不超过实际磁预测单轴二次矩的 $N\alpha/2$ 倍，可另扣横向不等的代价 |
| C115 | C3、[实稳定平移](blocktilt/translate.md)、[两块根谱](fock/pencil.md) | [分离二次势](fock/tensor.md)先分离取限再扣二点积分，在标量和反射二阶空间内均有正收敛半径。未识别格点接触项 |
| C116 | B96、B98、C111 | [带二次权的条件矩](harmonic/weighted.md)与[两份后验耦合](harmonic/coupled.md)允许随机小耦合及匹配高斯行列式归一 |
| C117 | C111、C112、[整层预测](positive/mirror.md) | [多面条件高斯](matched/sector.md)给任意有限张平行真面预测和体积磁窗的条件矩。允许报告伸到分面、横跨各面并在两侧扩展 |
| C118 | C117、[真面谱表示](frame/strip.md) | [时间消元](matched/hidden.md)在至少两种磁质量时给与全部格点磁坐标精确正交、与任意固定磁精度报告渐近独立的标准高斯极限变量 |
| C119 | C118、A28、[避开方片](../continuity/predict-ward.md) | [相邻壳的有限盒逼近](matched/box.md)保留近正交，总梯度平方及全阶导数和为 $O(R^{-2})$，还可在加固定强度白噪声后的读数上检验 |
| C120 | B93、B98、C116 | [多层矩阵](harmonic/matrix.md)、[重叠白噪声](harmonic/white.md)与[三阶正则行列式](harmonic/det.md)允许平方迹发散。[平滑增边](harmonic/envelope.md)给严格低于磁极点的整个区间 |
| C121 | C115、B93、[普通区间增长](continuation/scales/interval.md) | [扣除两对](blocktilt/cancel.md)和[同时扣二点](blocktilt/dimer.md)在无纯接触子列的 W 下给全部固定有限分量、各固定阶真实二荷的标量及反射级数去对角 |
| C122 | B100、C3、[多桥时间](nullcone/full.md) | [三阶](fock/cubic.md)与[四阶](fock/quartic.md)在四分量 W 下使真实正负对称二次势对磁矩的这两阶响应取高斯值 |
| C123 | B94、B98、B102、C109 至 C112 | [四个象限](flux/quadrant.md)、[同侧报告](flux/wing.md)和[夹在真面与报告之间](flux/across.md)给 W 下任意固定有限分量的真面和磁报告联合预测，可保留一枚二荷的余项 |
| C124 | C121、C3 | [一般混合系数](blocktilt/joint.md)在区间增长条件下允许全分量扣二点后仍带固定批磁腿 |
| C125 | B104、C115、C3 | [随机分格](blocktilt/partition.md)及[两份独立符号](blocktilt/product.md)在四分量去掉 C124 的区间增长假设，真实小剂量两平面势下磁矩恰为预解式高斯值。[变方向](blocktilt/ordered.md)允许二阶对称无迹阵张量积单位阵，另有全矩阵势逐项式 |
| C126 | B100、B104、C115、C125、B102 | [真面解析逼近](frame/analytic.md)给四分量真实小剂量的真面归一似然及各阶系数的平方一致可积，还有势下中心二次和的高矩 |
| C127 | B100、C3、[零势追加](saturation/loop/carry.md) | [分离平面荷表](fock/carry.md)给三、四分量宽纪录上普通桥后的追加式，四分量另给二次和中心差。[真实势下界](fock/lower.md)先给 C125 的非负窗单向式 |
| C128 | C125、C127、[单色长边](unmarked/extra/join.md) | 四分量下[带势再加一条桥](blocktilt/return.md)、[固定批占用](blocktilt/path.md)及[撤势的追加式](blocktilt/martingale.md)允许保留旧桥全部格步，分开真实余图配分比、重整系数和单圈四访 |
| C129 | B97、[分离永久式](frequency/permanent.md) | [分格抽取不同圈](forecast/batch.md)在 W 下给宽纪录上全部分量无色圈的 $\sum_\gamma\min(\ell_\gamma^4,\ell_\gamma)$ 具有小正指数矩 |
| C130 | [有序指数](flux/README.md)、[振幅报告](symmetric/projection.md) | [创新导数](flux/innovation.md)在三四分量 W 和可积纪录下要求真实振幅协方差的有序指数以二阶矩放大 |
| C131 | C130、[振幅树](cascade/tree.md) | [有限有序积](flux/product.md)及[高谱门槛](flux/threshold.md)在三四分量可积纪录上把亏损趋零化为后验协方差高谱 $3/2$ 次和的时间积分发散 |
| C132 | B100、[两块投影](symmetric/projection.md) | [无色圈交叠](flux/color.md)、[按表匹配](flux/pairing.md)及[逐份换号](flux/sign.md)在四分量 $1<\rho<9/8$ 给同圈四访和两份条件余项的费用。两个条件均值的配对尚需估计 |
| C133 | C125、C126、C129、[三类短表](../../../phase-diagram/work/targetclock/chart.md) | 四分量[小圈中心量](forecast/score.md)及[受控区间](forecast/interval.md)给[一致解析邻域](forecast/radius.md)。[固定端交换](fock/pin.md)与[真实开桥](fock/barrier.md)排除短表先触顶，从而[延拓磁链](forecast/branch.md)至正磁极点之前 |
| C134 | C133 | [去二点压强](forecast/pressure.md)在四分量以距离磁极点的相对差 $\delta$ 计，配分至多 $C\delta^{-2}$，对称非零窗至少 $c\delta^{-1}$ |
| C135 | C131、C132 的换号、[两份复制](duplicate/relative.md) | 三四分量可积纪录上，[留空盒](flux/hole.md)、[短程](flux/range.md)、[传递](flux/propagate.md)与[删去一组报告](flux/remove.md)把剩余高谱归到[逐对分离的协方差回路](flux/separated.md)，每一端都可保留空盒 |
| C136 | C131、C135 | [扣掉本胞](flux/subtract.md)、[近处条件矩](flux/local.md)、[有限胞读数](flux/dictionary.md)与[跨胞净信息](flux/entropy.md)在三四分量 $1<\rho<9/8$ 扣除真实边缘和局部熵。[反向下界](flux/inverse.md)要求净信息按亏损倒数增长 |
| C137 | B89、B94、B98、C3、C111、[相向测试](flux/bridge.md) | [整盒分离张量的回归](blocktilt/projector.md)给全分量的实报告后验。[附加变量的行积分](frame/marginal.md)和[交错的空带](frame/interleave.md)允许各测试点两侧同时放置固定精度报告 |
| C138 | B93、B94 的[块谱界](fock/pencil.md) | [换测度](forecast/weight.md)使稳定矩的全阶 Wick 界容许任意有界的 Hilbert–Schmidt 协方差误差。[一步 Hermite 等式](forecast/signal.md)在不定双线性型下逐段重新居中，允许外点插入 |
| C139 | C137 的单侧系数、C138、[逐点实锥](blocktilt/boost.md#实锥) | [逐点虚角的有号回归](forecast/complex.md)在报告协方差有统一正底时给出匹配实高斯律下的依概率收敛，不要求有号配分是概率密度。所有外点在同一反侧 |
| C140 | C3、C137 | [中垂面报告](blocktilt/bisect.md)用实根卫星多项式控制二荷余核，适用于实方向报告 |
| C141 | C3、C139、C140 的卫星 | [虚角的两行判别式](blocktilt/boost.md)与[单侧多层小球](frame/fan.md)给所有宽纪录 $K=G^2,\ \alpha=1/\sqrt2$。每层只取小精度，层间的双线性协方差改变量趋近秩一 |
| C142 | C141、C110、[混色磁链](duplicate/mixed.md) | [分离二荷与真面预测](frame/rigid.md)在所有固定有限分量、W、$3/2<\rho<2$ 的宽纪录上给任意分离混色词的 Wick 式和单侧词的条件 Wick 式。$b_{tR}/g_{tR}$ 相对 $b_R/g_R$ 在固定紧倍率段一致趋于一，仍不判定体积分布的接触项 |
| C143 | C142、C115、C133、C134 | [扣二点的行列式](frame/determinant.md)给任意有限分量的分离级数。四分量同向实势压强在极点的配分发散阶精确为一，[逐点变平面](frame/orbit.md)也可用到同向极点之前 |
| C144 | C142、C117、[偶词的正核](fock/even.md) | [单轴 Walsh 平方尾](frame/tail.md)和[任意偶词](frame/word.md)给真面另一侧的纵轴偶词在真空测度下的二阶一致可积性及各阶极限矩公式 |
| C145 | C142、C112 | [在两份记录之间合点](flux/germ.md)及[一端任意信道](flux/joint.md)给两枚近磁腿替代二荷的 $O(h^2)$ 误差 |
| C146 | C3、C139、[实稳定平移](blocktilt/translate.md) | [微观纯荷的最高磁阶](blocktilt/degree.md)及[复场报告](blocktilt/cubic.md)将各次投影的形状化为同一条磁行的幂。对 [按真实响应归一](blocktilt/reach.md)的微弱信号仍可用[有号的最高系数](blocktilt/leading.md) |
| C147 | C146 | [轴盒最低响应](blocktilt/carrier.md)、[不对称报告](blocktilt/unbalanced.md)给全分量每个固定荷在任意大固定倍率下的传递下界，常数独立于倍率上限 |
| C148 | C142、C146、[两端小球](arrival/together.md) | [弱二荷最高项](blocktilt/survival.md)、[远端只读内盒常数](blocktilt/horizon.md)允许远两腿合点或彼此靠近，回归内核不要求牛顿，常数尚不定 |
| C149 | C138、C139、[纵向场](harmonic/extend.md) | 可积纪录极点量级纵向实场的[分离读数](forecast/separate.md)、[卫星](forecast/satellite.md)、[选取未定系数](forecast/select.md)和[横向二点](forecast/transverse.md)在至少五分量恢复两枚横向二荷 |
| C150 | C149 | [两荷的磁腿展开](forecast/expand.md)、[单端切断](forecast/screen.md)、[保留平均值](forecast/track.md)、[第三标号](forecast/top.md)给至少五分量[全词](forecast/word.md)。[一枚二荷](forecast/few.md)和[正负等行报告](forecast/aligned.md)再给[所有分量](forecast/axis.md)同横平面任意固定磁腿与二荷，范围 $t^4 d\le C$ |
| C151 | C148、C139 | [任意弱远腿和固定内点](blocktilt/crown.md)、[同号切片的迹范数](blocktilt/traceclass.md)给全分量一根及两根弱远腿的内盒全阶 Wick 张量的相对 Hilbert–Schmidt 收敛 |
| C152 | C151、[角 Gram](../xy-cft/endpoint/angle.md) | 三四分量、可积回归内端和宽纪录外端，[第一导数](blocktilt/derivative.md)、[合点平衡](blocktilt/balance.md)及[第二导数](blocktilt/curvature.md)给[真二荷与两根分裂腿的精确换算](blocktilt/precision.md)。允许两远端重合 |
| C153 | C147、C151、C152 | [整批远腿](blocktilt/distant.md)及[无界倍率传递](blocktilt/span.md)在 $d_s/d_r\to1$ 时保留每个固定荷的最低响应，不需要中间全部尺度都是纪录 |
| C154 | C138、C150 的实场估计 | [混色实场](forecast/palette.md)与[一维交错](forecast/interlace.md)给[高阶初值](forecast/tint.md)，在可积纪录上可[按磁亏损的精度回传有号报告](forecast/return.md)。标记和报告共用至多 $N-1$ 维 |
| C155 | C154、[实锥](blocktilt/boost.md) | 宽纪录的[分离自由磁腿](forecast/spaced.md)与[二点的两份实平方](forecast/factor.md)保留磁亏损的幂。[交错四阶切片](forecast/crossed.md)给高秩情况下的整张平方和控制，三四分量还有额外幂 |
| C156 | C111、C116、[去主模报告](skew/report.md) | [任意颜色方差下的磁极点](harmonic/quench.md)给可积纪录全分量的典型实场配分和阈值。阈值移到四点亏损平方根量级时有[精确剖面](harmonic/profile.md)和[未接场多桥的径向公式](harmonic/virtual.md) |
| C157 | C150、[实场中心量](harmonic/half.md) | [实场的可用宽度](harmonic/width.md)在磁配分仍有相对高斯首项时，给中心化无迹张量的一阶涨落公式 |
| C158 | C151、C142 | [单根弱腿](blocktilt/single.md)及[真二荷回归](blocktilt/stiff.md)给[两根弱腿的系数](blocktilt/residue.md)。[改在内侧选窗](blocktilt/inside.md)后，任意分量宽纪录的 $d_R=b_R/g_R$ 有[共同极限](blocktilt/floor.md)，若为正则每个固定荷都有正响应 |
| C159 | C146、C142 | [切断的常数项](blocktilt/sever.md)、[同平面幂](blocktilt/monomial.md)再到[所有球谐](blocktilt/sphere.md)给分离词及真面预测的 Wick 公式，允许高次系数在选定单位中为零 |
| C160 | [同向交错](traceaxis/tilt.md)、[实场横轴](harmonic/half.md) | [有限图实场定向](frame/orient.md)从一份局部四点差控制所有固定阶同号配对。[两尺度](frame/span.md)无需 W 也给磁亏损下界，W 下给 $d_s/d_r$ 的充分条件 |
| C161 | C160、C155 | [按行和排序](frame/rowmass.md)给全部分量四阶双自由腿的平方和额外幂。[任意固定荷](forecast/erase.md)另可逐点或作格胞切片 |
| C162 | C154、C155、C161 | [密集标记](forecast/dense.md)、[多点](forecast/many.md)、[碰撞项](forecast/collision.md)、[保留四阶切片](forecast/curvature.md)给[宽纪录的有号传递](forecast/bent.md)。四阶迹修正在全部有限分量消失 |
| C163 | C157、C155 | [收尾两色](harmonic/plane.md)、[全色复场](harmonic/wide.md)、[可积纪录的小复盘](forecast/strip.md)给有号报告的协方差估计。[小盒放大](harmonic/sieve.md)后[粗糙标记](harmonic/rough.md)在宽纪录有 $j$ 个自由指标的全色平方和额外幂，常数至多指数乘 $\sqrt{j!}$。可作[逐格有号报告](harmonic/report.md) |
| C164 | C162 | [整个函数的各个无零管](forecast/divisor.md)、[单腿交错](forecast/residue.md)、[凸化](forecast/hull.md)给实根的方向导数及[正势包络](forecast/majorant.md)。[逐点内积](frame/dual.md)判定可实现的方向，进而允许[改号的实窗](frame/scalar.md) |
| C165 | C164、[两对正性](summable/average.md) | [可见根的四次和](forecast/visible.md)及[各槽](forecast/slot.md)给每腿势界。[两份报告](forecast/four.md)对含全部剩余四阶的同号四点差也给三份势乘一份体积，不要求有可见根 |
| C166 | C157、C156 | [伸缩实场](harmonic/dilation.md)、[二次补偿](harmonic/compensation.md)与[逐点换势](harmonic/spatial.md)将中心化张量读数换为纵磁涨落。[稀疏横轴](harmonic/sample.md)和[一枚带噪签](harmonic/bit.md)在所列精度下可预测该涨落 |
| C167 | C158、C159、[三层相乘](duplicate/cocycle.md) | [未放大系数的细分](duplicate/interpolate.md)给可细分的 $d_s/d_r$ 上各荷响应为二项式幂。[微观高荷收缩](blocktilt/jump.md)、[逐阶弱信号](duplicate/weakpower.md)、[两层弱响应](duplicate/doubleweak.md)在三四分量先给小量下的传递 |
| C168 | C167、[二荷响应](frame/zero.md)、[初始二次项](blocktilt/residue.md) | 由[第三色](duplicate/extra.md)、[终点壳的抵消](duplicate/compensate.md)得[全分量的双弱系数](duplicate/boundary.md)。若 $d_R\to0$，则所有宽纪录上 $p\ge3$ 次单处荷在 $g_R^{p/2}d_R^{p-1}$ 单位都趋零。[两尺度混合窗](duplicate/mixture.md)给[同单位的三尺度相乘](duplicate/scaled.md) |
| C169 | C146、C147 | [选取报告权](blocktilt/adaptive.md)和[对一批内壳同时传递](blocktilt/finefan.md)在真实响应的单位下给[三荷的形状](blocktilt/native.md)。三根中剩一根的边缘待定 |
| C170 | [实场单腿](../../../phase-diagram/work/fieldpower/pole.md)、C160、C167 的不重复概率 | [同号斜率](frame/slope.md)和[大窗实场的增量](frame/response.md)给全分量 $2/3$ 次幂及根表尾部关系。[高荷下界](blocktilt/dilution.md)允许相对亏损大，[加入二荷](blocktilt/rung.md)可以加强。[两窗乘积](frame/product.md)对三四分量还可保留内窗自身的磁亏损 |
| C171 | C170、C167、C158 | [大窗磁根](frame/escape.md)限制二荷比下降时的实场响应。内尺度只要极限普通核[总积分无穷](frame/shell.md)，允许没有幂次下界 |
| C172 | C163、C155 | [多腿同时插值](harmonic/crowd.md)经[平滑逼近](harmonic/smooth.md)、[自适应报告](harmonic/adaptive.md)和[升高精度](harmonic/power.md)，把匹配实高斯报告的误差控制推到磁亏损的小负幂，真实记录的例外概率指数小 |
| C173 | C172、C165 | [横轴补偿](forecast/pump.md)、[极限紧性](forecast/compact.md)及[实图传递](forecast/tile.md)控制局部支撑的有号腿。[磁谱密度](harmonic/symbol.md)、[单腿消矩](harmonic/mesh.md)给[任意固定高阶](harmonic/packet.md)的格点幂次误差 |
| C174 | C165、C173 的两横轴 | [零方向变分](forecast/sharp.md)给完整归一四阶式在变号磁窗上的带负平方上界 |
| C175 | C170、[同场角界](../../../phase-diagram/work/rootwave/phasefield.md) | [反向实角](axispair/angle.md)在任意有限分量取得两窗根判据。[两增量行列式](harmonic/aperture.md)及[角零点](harmonic/resonance.md)给幂界，归一同号亏损至多 $C E^{2/11}$。[尺度间比较](axispair/scale.md)用 $E=\Delta_s\sqrt{\Delta_r}g_r/g_s$，W 下 $E\to0$ 迫使 $d_s/d_r\to1$。另有留三空轴的[两窗反向场](harmonic/opposite.md)横核上界 |
| C176 | C168、[三组低次](duplicate/tripod.md) | [两枚反向的全色磁回归](duplicate/rainbow.md)与[多处真点](duplicate/chord.md)在全分量计入二荷比退化，含真桥有序二访的系数。用[远端参照](duplicate/anchor.md)允许内外磁窗重叠 |
| C177 | C176、C171 的斜率、C167 | [多阶响应与磁谱](duplicate/slope.md)允许 $\theta=d_s/d_r\to0$，在 $\theta^2g_s/g_r$ 的根表尺度上，以各阶相对传递系数的增长率控制大窗实场斜率除以 $\theta$ |
| C178 | C169、C168、[逐步有号报告](forecast/signal.md) | [反号均值消元](blocktilt/invert.md)、[共同回归](blocktilt/fixedroot.md)给[真实三荷](blocktilt/transport.md)下界，且可让[二荷比趋零](blocktilt/vanishing.md)。外窗换轴盒见[真实尺度](blocktilt/absolute.md)。需内核向外正则及第三阶相对响应有正底 |
| C179 | C178、[双臂分格](../xy-cft/endpoint/two.md) | [三条弱臂](blocktilt/thirdarm.md)与[反号窗](blocktilt/opposite.md)在真实三臂质量下控制真二荷，给出第三阶相对响应趋零时仍可用的多项式 |
| C180 | C172、C173 | [单点行](harmonic/row.md)、[多阶混合](harmonic/mixed.md)、[后验](harmonic/after.md)及[整函数系数](harmonic/entire.md)允许[后取标记](harmonic/choice.md)。由[倒根部分和](harmonic/kyfan.md)得含重根分支的高频响应界 |
| C181 | C164、C165、C173 | [归一四阶的奇异值](forecast/frequency.md)给同对或补偿后的频率界。[可见根二次和](forecast/square.md)有限时小窗可见四阶获得严格小量 |
| C182 | C175、C164 | [双荷双窗的三角结构](forecast/diagonal.md)刻画大窗三次内窗一次的亏损趋零时的次数限制，次数相等部分由两个单向配分确定 |
| C183 | C142、C144、[实锥](../continuity/cone-source.md)、[指数项](onset/type.md) | [单个角平面](frame/circle.md)、[层间不变](frame/stationary.md)及[失去二阶矩时的最低次项分离](frame/arc.md)在全部宽纪录给真层角指标的稳定整函数及完整磁反射等距。给定平行层间不变的指数项，普通磁整函数仍有原均值 |
| C184 | C183、C143，或 C183、[可积纪录](blocktilt/vanish.md) | [对侧真实磁平方](frame/absorber.md)在可积纪录给指数项的吸收上界和面窗恒等。用[单段真实势](frame/cone.md)及[分段拼接](frame/glue.md)在四分量可去掉可积性 |
| C185 | C179、C168 | [三次对二次](duplicate/prism.md)经[两枝](duplicate/branch.md)、[同一臂上的标记](duplicate/strand.md)与[指定终点](duplicate/thirdshell.md)给真实三臂单位下的余项恰为零，允许三阶相对响应趋零 |
| C186 | C185、C178、C168 | [逐点比较](blocktilt/compare.md)、[原点下界](blocktilt/corner.md)、[三层乘积](blocktilt/middle.md)、[旁观臂](blocktilt/bystander.md)和[判别式](blocktilt/discriminant.md)在全分量给三荷真实单位的尺度传递。二荷比 $q$ 趋零时内外三荷比上限为 $(3/4+o(1))q^2$，假设两层内核各有向外正则半径 |
| C187 | C185、C179、C168 | [固定数目弱臂](blocktilt/armbound.md)、[单处真点](blocktilt/armresponse.md)及[多枚真二荷](blocktilt/armend.md)将宽纪录的真实单位传递扩展到任意固定阶，全分量，内核有向外正则半径。[三次原点](duplicate/residue.md)给指定云的相对递增系数 |
| C188 | C164、C165、C181 | [分开可见磁谱](forecast/projection.md)、[逐阈值比较](forecast/spectrum.md)及[两份内外窗](forecast/double.md)控制自由磁腿。[三层壳](forecast/shell.md)给[近场消失](forecast/contact.md)，由[实横向报告](forecast/union.md)与[同时取上界](forecast/cascade.md)得到连续宽纪录上的幂界 |
| C189 | C173、C175 | [两份三比一亏损](harmonic/bilateral.md)给相对主根与二次和上界。[频带](harmonic/phase.md)和[高阶同号腿](harmonic/charge.md)给小损失时的增长区间，作用于有限图 |
| C190 | C173、C168 | [一根弱腿](harmonic/weak.md)与[报告以后](harmonic/weakpost.md)保留极限磁整函数。[同心壳](harmonic/halo.md)和[外部消去](harmonic/outside.md)给单远腿的四阶节省，从而得[弱外腿整函数分离](harmonic/decouple.md) |
| C191 | C187、C186、C168 | [增加一枚真腿](blocktilt/liftslot.md)、[两次传递](blocktilt/successive.md)、[内弱臂](blocktilt/innerarm.md)和[逐层归一](blocktilt/hierarchy.md)保留高阶实际权。[根表乘积](blocktilt/rootproduct.md)按二荷比约束逐阶下降 |
| C192 | C191、C185、C187 | [三臂的整张磁表](duplicate/unity.md)经[横轴](duplicate/transverse.md)和[分开三臂](duplicate/armsplit.md)得到[指定配对数](duplicate/paircount.md)的前两项。三四分量还有[去掉配对次序](duplicate/unsort.md)的条件极限。[相邻阶](duplicate/atom.md)和[标记](duplicate/mark.md)在指定云的根表上读出第三次响应 |
| C193 | C179、C142、[偶背景](replica/crossweak.md) | [同桥两访的末图](blocktilt/diamond.md)给三荷比较多一份距离比。[三荷的磁投影](blocktilt/testcharge.md)在有向内增长控制的共同宽纪录上成立 |
| C194 | C188、C13 | [四阶小窗增益](forecast/gain.md)、[格点下界](forecast/grain.md)和[磁亏损的双向增长](forecast/drift.md)给出四阶表的两种回归分量。漂移为零时只剩纯四次项，正漂移时近场比值趋零 |
| C195 | C189、C190、C142 | [外层增量](harmonic/nest.md)、[实段传递](harmonic/pass.md)、[经过中层](harmonic/relay.md)把极远单腿的整函数响应换到中间宽纪录，需内窗四阶相对中层两份磁读数足够大 |
| C196 | C195、[空间旋转](../../../phase-diagram/work/neutrality/rotation.md) | [远点的局部有号测度](harmonic/infinity.md)按任意方向和距离趋于同一极限。[普通桥到无穷远](harmonic/infinite.md)给非爆炸的真实步列。用[回访上界](harmonic/late.md)可对有限区域内的全部访问取极限，回访上界本身不要求 W |
| C197 | B79、B111 | [向外增长与向内纪录](frame/outward.md)在四分量、W、$p\le3/2$ 时可沿达到上指数的列同时取得 |
| C198 | C193、B67 | [内层不借 W](blocktilt/interiorpower.md)改进三荷回路的两访幂。[坏尺度计数](blocktilt/payment.md)在 W 及三荷衰减下指数小于 $7/2$ 时给正上密度的宽纪录有真实三荷的可比磁投影 |
| C199 | C194 | 零漂移时[缩去一对](forecast/touch.md)及[第二次缩窗](forecast/second.md)给近场幂。[秩一](forecast/rank.md)及[取均值](forecast/mean.md)识别外部两腿均为根处的磁势。[内窗换形](forecast/origin.md)另得一根外腿下的三次式 |
| C200 | C196、C142、[首达核](fock/spike.md) | [无限桥的增长盒](harmonic/growing.md)给有序时间和命中之间的转换。由[远腿截尾](harmonic/censor.md)、[活动端](harmonic/intercept.md)、[单向投影](harmonic/project.md)得[到增长盒首出的全变差](harmonic/shell.md)。无死亡时还有[开侧的常数](harmonic/outward.md)与[无限桥的可见过程](harmonic/process.md) |
| C201 | B118、B120、B122、C142 | [未动侧的分离角词](frame/chamber.md)在三四分量两种增长条件下允许读过旧路再选真点和普通磁窗。可对所有普通腿的联合位置取绝对误差。在和原图的比较中无需 W |
| C202 | C199、[异轴符号](frame/product.md) | [外腿的强极限](forecast/end.md)及[移动样本](forecast/joint.md)给零漂移的无穷远外腿。[连续能量例](forecast/energy.md)符合三比一检验，[异轴符号](forecast/sign.md)与[共同谱表](forecast/filter.md)在非牛顿零漂移下排除这类表示 |
| C203 | C200、[首达磁阵](fock/spike.md)、[真点有号报告](fock/packet.md) | [去振荡](harmonic/oscillation.md)和[分开接法](harmonic/separate.md)给[首达后的远磁行](harmonic/adjoin.md)。[随机实根](harmonic/roottest.md)接[逐格占时](harmonic/arrival.md)，首达前全部资料与开侧一次时间标记的联合律按总变差还原到磁桥，不要求无死亡 |
| C204 | C201、B123、[误差球估计](forecast/weight.md) | [只加一类荷的实源](frame/baseline.md)上逐枚插入，恢复任意旧路后普通磁场与一枚真二荷各阶 Wick 系数的平方和。三四分量，$\rho<2$ 宽纪录另有严格向外幂 |
| C205 | C204、C203 的实根测试、B118、[弱桥的极点比较](saturation/weak/pair.md) | [单根与双根](frame/intercept.md)给任意弱端在当前图上的逐位下界。[终点壳取等](frame/restart.md)在三四分量恢复全部一访、有序二访及物理终点附近的正时间。另一端为未动侧体积窗，仍需 C204 的条件 |
| C206 | C203 | [分享一根弱腿](harmonic/sharing.md)与[整张平方和](harmonic/twolabel.md)给活动端和无穷远端同号时的二次磁表。由[真点的方向值](harmonic/samepoint.md)、[二荷的强回归](harmonic/doubleroot.md)接[多枚分离点](harmonic/manyroot.md)，适用于全分量 |
| C207 | C202 | [一根有号窗](forecast/eight.md)令 Dirichlet 候选的异轴式与对应四阶型之比至多 $-8+o(1)$，覆盖牛顿核。尚缺来自格点的相反界，[圆周短图](forecast/cycle.md)排除一条更强的有限图符号 |
| C208 | C205、[初始图终点锥](saturation/weak/cone.md) | [沿壳二阶取和](frame/narrow.md)控制旧桥以后真实终点的全部法向。连续 $k$ 层上时间势小于小常数乘 $k$ 的权重至多 $C/k$ |
| C209 | C206、C203 | [异号首达与远端](harmonic/crossed.md)、[加二荷](harmonic/crossmark.md)及[任意实轴](harmonic/allaxis.md)恢复全色强回归。[有序标记](harmonic/ranktime.md)在至多 $N-1$ 处给到无穷桥与首达报告的联合总变差。另有[矩阵差](harmonic/mobile.md)只读经过标记的主路 |
| C210 | C209、[当前磁表](fock/cap.md) | [只有一枚远端](overlap/remote.md)用[两份判别式回拉](overlap/pullback.md)和[多项式次数](overlap/intercept.md)给[全色分离表](overlap/allaxis.md)。首根有正底时[一访的联合密度](overlap/rowwise.md)可去掉截区并保留真实两格点 |
| C211 | C202、[四阶报告](forecast/four.md) | 三四分量的[一处自由端](forecast/capacity.md)由另三处的磁势上界控制。正漂移时[任意形状的三窗](forecast/spread.md)有可积性幂次增益 |
| C212 | C205、[给出其它桥的切口](onset/guest.md)、[两块振幅](../os/vector/cluster.md) | [旧路后再读整条弱桥](frame/fresh.md)在三四分量给新增普通桥的历史切口与全部有序时间矩。闭圈与弱桥只在零场二访里一起收费，故允许 $\rho<2$ 宽纪录 |
| C213 | C212、[首根缺口](spur/lock.md)、[单侧二次源](overlap/heat.md) | [每个真实停时的一访方向](frame/column.md)按格点总变差恢复新增普通桥的两端。弱桥余段一访的误差只能落在相对于该桥读数奇异的点集上。排除这项可得弱桥的全部有序时间矩 |
| C214 | C209、[可积末图](arrival/integral.md) | [有死亡时的开侧时间](harmonic/clocked.md)恢复到无穷远桥上的开侧占用律，允许零时间部分。在一般宽纪录[入口的零容量部分](harmonic/polarset.md)可用真实时间检测。[给定较小的前缀](harmonic/conevisit.md)得无穷桥几乎处处进入各开锥无穷多次 |
| C215 | C210、[逐处交换](overlap/balance.md) | [分离位置的联合密度](overlap/marked.md)及[无穷远端的裸桥高矩](overlap/high.md)在真首达后保留至多 $N-1$ 个指定次序的格点，不限首根大小。更高阶只给紧性 |
| C216 | C211、[格点报告](forecast/tile.md) | [逐格保留一根](forecast/site.md)、[球质量窗](forecast/thin.md)和[平移副本](forecast/pack.md)给全分量的单窗亏损上界。三四分量[逐点的四阶式](forecast/pinpoint.md)允许另三根都只付球质量，球指数需超过 $3\rho/2$ |
| C217 | C213、[两枚反号插入](duplicate/predecessor.md) | [停下后的两份时间](frame/partial.md)在三四分量的有效尺度把常规时间和能再读到常规时间的终点相配。按前一枚时间抽停法，剩余奇异部分与完全没有常规时间的终点也满足同样的一阶式 |
| C218 | C212、[反号比较](overlap/meeting.md) | [以弱端的横响应加权](overlap/weighted.md)控制带场条件角表在扣量前后的能量差。另开桥不占时的位置可在原表上测试 |
| C219 | C218、[三阶三角](schur/triangle.md) | [一次切口的尾](overlap/taper.md)给弱桥在任意历史后识别两刀的充分条件，尚缺带场横响应的相对尾界 |
| C220 | B132、[截断一访](fock/clamp.md) | [较早的入盒历史](fock/ancestor.md)保留单根弱端对内窗的普通磁读数，四分量还控制一访下偏差。须有足够大的完整倍率和两次筛选间有界的质量损失 |
| C221 | C165、[正交配对亏损](forecast/pump.md) | [补偿后的两枚振荡腿](forecast/frequency.md)给四阶型的频率衰减，有部分不对称的补偿 |
| C222 | C205、B118、[带编号分格](nullcone/wide.md)、[终点判别](arrival/order.md) | [可积纪录上的末图矩](frame/inside.md)与[弱桥全阶无序时间](frame/propagate.md)给三四分量避锥的平方根上界，容许任意小的幂损失。仍要有效尺度、未动半空间和 $\rho_0<3/2$ |
| C223 | C222、[任意颜色的磁链](duplicate/mixed.md) | [实源最高项](overlap/leading.md)及[矩阵乘积](overlap/projection.md)推广至全色无迹阵。[分段占时](overlap/channel.md)恢复至多 $2N-1$ 枚的指定次序和至多 $N-1$ 刀的逐段占时律，假设仍同 C222 |
| C224 | B137、C205 | [完整盒](fock/solid.md)与[普通二点校准](fock/minimum.md)在三四分量完整 $R$ 盒内给 $s$ 尺度的确定性弱端一访、二访及终点附近正时间，要求外壁磁化平方为 $o(g_s)$ |
| C225 | B135、[分离磁点](forecast/spaced.md)、[中心化](harmonic/strong.md) | [增大的实场段](forecast/deep.md)在可积纪录上让中心化全磁矩的平方和逼近达到最近根且 $t^2D\le D^\epsilon$ 的范围 |
| C226 | C225、B135、[分离位置](harmonic/chart.md) | [盘内增长阶数](forecast/rise.md)把整轴盘系数的有效次数提高到小幂，适用于内区的分离真点 |
| C227 | C103 的两刀、C104 的两组平均、C106 的末图终端 | [再用带场平面](duplicate/recycle.md)在 $N\ge4$ 宽纪录排除真实普通桥信号下一访相对新增桥的奇异部分。可用真点起步、不同终窗，未要求三角圈的可积性，尚未转给任意弱端 |
| C228 | C224、C212、C223 | [每个前缀](fock/future.md)的时间高矩及[另开普通桥](fock/subsequent.md)的有序时间在同向外壁磁化足够小时成立。在[可积两点边缘](fock/fiber.md)条件下恢复任意弱桥的分段占时 |
| C229 | C205、C228、B141 | 真实早段与终点的[空盒](overlap/vacant.md)、[细格胞](overlap/mesh.md)、[真实终点](overlap/fine.md)、[倒读](overlap/reverse.md)和[多层独立](overlap/tower.md)。由[更早的首入](overlap/door.md)去掉两种尺度间的额外限制。弱端、实际终点和此前整份步列可留在同一读数 |
| C230 | [可见续路](duplicate/visible.md)、[普通桥整盒命中](transport/box.md) | [迟时空隙](overlap/late.md)与[固定比例监测](overlap/monitor.md)在全分量原图普通桥上，先取固定比例再送零，控制后段时间及终点相对于早段格点轨迹的距离和多胞报警费用 |
| C231 | [局部桥](overlap/localpair.md) | [两条路的无序资料](overlap/route.md)允许在指定点的两条路径访问中保留合并的箭头和时间，推迟局部配对的选择 |
| C232 | B138、B143、C200 | [反向命中](harmonic/backhit.md)给到无穷桥的命中响应。三四分量的[环带变差](harmonic/drift.md)在无死亡时将 $39p-7x<36$ 的幂增益传到首达以前的固定旧点 |
| C233 | C225、C226 | [增长场](forecast/beyond.md)、[近对及外带](forecast/collar.md)、[高模矩](forecast/band.md)、[严格阶乘估计](forecast/remainder.md)将全分量可积纪录上的磁场比较延伸到四阶单位以外 |
| C234 | C233、[相反频率](forecast/fourier.md) | [两类斜率](forecast/slope.md)、[非负矩阵比较](forecast/sparse.md)和[增长次数](forecast/extent.md)将可积纪录的协方差平方和逼近推至实场 $D^{-3/8+\epsilon}$，主场 $O(D^{-1/3})$ 的余模矩达 $D^{-1+\epsilon}$ 阶 |
| C235 | C233、[两种打乱](harmonic/erase.md) | [指定整数](forecast/integer.md)、[分色端点](forecast/table.md)、[加场报告](forecast/carry.md)、[追加代价](forecast/loss.md)及[停止估计](forecast/reserve.md)控制超过四阶单位的实际桥表 |
| C236 | C234、C235 | 由[重新选取实场](forecast/profile.md)及[打乱旧表](forecast/shuffle.md)给 $m\asymp D^{-2/3}$ 时的显式正态位移，旧端两种似然之比由一维和决定 |
| C237 | C236、[回归](onset/recurrent.md) | [双向重访](forecast/radial.md)排除开集内亏损与方差平方一致可比。[加倍检验](forecast/detect.md)、[两段根谱](forecast/outer.md)和[上界](forecast/criterion.md)联系可积纪录上端点总变差及倒根平方质量在零位的原子。尚缺真实两律的正重叠 |
| C238 | B145、C106 | 将[不同端窗和真点起步](duplicate/terminal.md)的一访绝对连续性在 W 下推广到全分量。原图上的普通桥起步，未要求可积 |
| C239 | C212、C227、B145、C228 | 四分量的[余图中段](overlap/middle.md)及[活动端](overlap/relay.md)，三分量的[异距求和](fock/nested.md)及[重接](fock/rematch.md)。合格表上已读一条弱桥及固定批普通桥，另开普通主桥仍有一访绝对连续性 |
| C240 | C205、C223 的删腿比较 | [横源消去](overlap/broad.md)给三四分量宽纪录的多方向弱腿最高项，四分量另得[真实时间以后保留末图词](overlap/right.md)和[任意指定的三访](overlap/chain.md) |
| C241 | C142、C201、B140 的分组矩、C240 的条件角矩估计 | [双平面转移](frame/tandem.md)在四分量有效空带恢复任意一批互离高度的一、二荷词，允许置于两个正交平面，含四次单位根所需的矩阵 |
| C242 | C240、C241、[逐点的短带算子](fock/nested.md) | [圈时间幂和](fock/stock.md)、[等高和小圈](fock/height.md)恢复[弱首行和闭圈的完整递推](overlap/total.md)。[单位根矩母式](fock/unity.md)在四分量有到磁极点的开盘，三分量保留初表真空系数，有[两区交叉项](fock/bicolor.md) |
| C243 | C242、C208、[首铃公式](growth/cone.md) | [壳算子和首铃](frame/ring.md)给出四分量[旧桥后任意弱起点的避锥幂](frame/lamp.md)。有效空带的宽纪录上，四次单位根使每枚圈的负轴因子至少为一，先固定层数再送格距，不要求二荷可积。指数尚未达到 C222 |
| C244 | C240、C242、C243 的壳算子 | [极化磁源](fock/majorant.md)与[按分量求和](fock/shellsum.md)给扣去二点后的混色真空级数统一正半径。另有[次高项](overlap/penultimate.md)、[孤立强边](overlap/quota.md)及[同向求和](overlap/ring.md)给三分量同向单位根的上界 |
| C245 | C242 至 C244 | [实轴鞍点](forecast/saddle.md)、[共轭薄层](forecast/stripe.md)及[两种真空的比对](forecast/mixed.md)给三分量[两侧偏差及避锥幂](forecast/bell.md)。同样无需二荷可积，不预设旧路后混合高阶真空的值 |
| C246 | C205、C240、[单中心切断](forecast/screen.md)、[有号更新](fock/shifted.md) | [两处全色试验](fock/prism.md)与[多处删腿](fock/palette.md)恢复合格初表的全部混色分离 Wick 词及有间隙的磁槽平方和。C242 的行列式形式也涵盖三分量 |
| C247 | C224、C242、C246 | [筛掉真二荷的异常位置对](fock/corridor.md)，把混色词、[全部弱首行](fock/hall.md)及 C243、C245 的避锥幂推广到完整盒。外壁同向磁化平方须为 $o(g_s)$ |
| C248 | C242、C246 或 C247 | [三色辨别](harmonic/detector.md)及[零对角行列式](harmonic/rankword.md)给出标记数小于 $N$ 的每种主路及闭圈次序。第 $N$ 阶只有一份公共有号误差 |
| C249 | C248 | [逐段误差](harmonic/tally.md)、[按序的共同质量](harmonic/carrier.md)及[可数稀疏壳](harmonic/tailorder.md)在相邻半径比可和时给出几乎处处严格有序且有正归一时间的壳子列 |
| C250 | C243、C245、C246 | [参考线性方差](forecast/variance.md)、[实际正态涨落](forecast/normal.md)及[四分量中偏差](forecast/moderate.md)。三分量由[相同二次费用](forecast/rate.md)、[大圈尾](forecast/window.md)和[定平方和](forecast/slant.md)给部分精确区间及较远下尾的常数比，偏差率另要求终点质量正底和方差下界 |
| C251 | C243、C246、C250 的参考方差 | [交替转动](overlap/twist.md)降低四分量的真空费用，[负轴反向界](overlap/lower.md)在 $nt^5\to0$ 时仍保留相对于参考式的三阶精度 |
| C252 | C248、C242 的跨区二访 | [同圈壳平均](fock/wake.md)证明跨区二访没有不可见余项。[从位置读时间](fock/clockmap.md)与[六次交替](fock/timed.md)在弱桥和每个可见圈上给两向几乎处处唯一性，不排除跳跃 |
| C253 | C252、C243、C245、C246 | [三轴的补偿](fock/sectorprice.md)和[两侧锥壳](fock/arcclock.md)在真实内标两侧给指数尾。合用六访得到[时间平移正幂](fock/modulus.md)，先取格距极限再变时间差 |
| C254 | C243 或 C247、[无源盒比较](slow/ball.md) | [对数圆柱](mellin/cylinder.md)、[半球角权](mellin/estimate.md)和[区间计算](mellin/estimate.py)经[相对扰动](mellin/perturb.md)给四分量[避锥指数 $0.126$](mellin/cone.md)。另需极限磁核在零点附近的所有二倍区间上接近 $r^{-15/8}$ 的比值，未要求严格齐次 |
| C255 | C252、C253 | [短时跨区](fock/brief.md)和[局部维数](fock/localdim.md)给各侧时间与空间的进一步比较。磁核有内端指数 $\lambda$ 时几乎处处局部维数为 $3-\lambda$ |
| C256 | C242、C245、C246、C253 | [四分量双侧正态](fock/twins.md)及[三分量两侧方差](fock/tangent.md)在内标前后给出同时涨落。四分量两侧极限独立，三分量仍有一份二次补偿 |
| C257 | C248、C252 | [分量数阶的近对](harmonic/fusion.md)及[再添一阶的边权](harmonic/wordedge.md)把第 $N$ 阶误差 $\delta$ 归到弱桥末图二荷的壳平均 |
| C258 | C257 | [两个壳](harmonic/twoshell.md)给真实闭圈壳量的离对角协方差 $2NU^2$，极限核平方局部可积时有二次均值极限。四分量另有[两平面差额](harmonic/twoblock.md) |
| C259 | C217、C252 | [常规时间的末段](duplicate/lastclock.md)和[可预测时间集](duplicate/subclock.md)将任意弱桥一访绝对连续性归到排除终点前一整段奇异占时 |
| C260 | C248、C259 | [只计常规时间的尾](duplicate/retime.md)用参考过程的一段表示缺失项。[末枚奇异时间](duplicate/finalmark.md)将 $N$ 阶共同误差同坏终点和最后一枚时间联系起来 |
| C261 | C244、C246、C247 | [正圈权的真实收敛边界](mellin/ray.md)在三分量把开路和闭圈的联合期望延拓至最大正实根所许的全部剂量，允许其余两根的模越过 Taylor 半径 |
| C262 | C261、C254 的圆柱估计 | [三分量两剂量](mellin/third.md)及[区间计算](mellin/third.py)在同一近幂律条件下得避锥指数 $0.063$，已超过 $1/16$。仍为单臂 |
| C263 | B153、[薄窗](replica/roughend.md)、[振幅监测](arrival/monitor.md) | 三四分量在[不留空带](flux/join.md)时有磁面窗及邻接体胞交叉正底，可保留另一整臂。[同向共表桥](flux/repeat.md)允许两端另取平均 |
| C264 | C205、[实根测试](harmonic/roottest.md) | [整张三次表](flux/triple.md)、[有界外窗](flux/anchor.md)及[双端换胞](flux/visit.md)在有效盒上给双外端真二荷的同窗极限，先要求一端有界方差 |
| C265 | C264、[有界核](frame/zoom.md) | [缩近球表](flux/apex.md)、[两端距离](flux/dust.md)、[混合一访](flux/parallel.md)及[远胞报告](flux/remote.md)允许两外腿任意弱。同号双臂有向内的归一正底就有直连桥绝对杀死量正底 |
| C266 | C205、C212、[两根同向外腿](blocktilt/diamond.md)、[两横对](overlap/weighted.md) | [两刀之间的弦](axispair/chord.md)、[终窗能量](axispair/occupation.md)和[有界方差探针](axispair/dual.md)将奇异余时化为末图真实三次式或两枚条件终点的上界。两种充分估计均未得 |
| C267 | C213、C266、[同表染色](traceaxis/color.md) | 若奇异末段有正质量，在[先到点](axispair/peak.md)和[只加回中段的分块图](axispair/segment.md)上都须有两点响应上冲。三四分量，宽纪录上的有效空带 |
| C268 | C267、[共同负窗](traceaxis/exchange.md) | 在[同一份报告图](rise/common.md)上，奇异位置之前任选固定多枚时间，全部位置对的真实二点都须远超 $b_s^2/g_s$。在末图只加回相应中段也成立 |
| C269 | C205、C264 | [一枚弱时间的经验平均](flux/empirical.md)允许用该时间所在格点挑选额外窗。[有序二访的联合总变差](flux/rowwise.md)适用于任意弱端和固定光滑终窗 |
| C270 | C265、C269 | [同一条直连桥的两处占时](flux/retouch.md)在两弱端三份双臂有任一正底时成立，不限直连桥总质量 |
| C271 | C269、[批量标签交换](../xy-cft/endpoint/groups.md) | 保留[任意固定批标记和终点](flux/batch.md)后，可按这些位置选额外普通桥的联合位置测试。[奇异时间的信息](flux/compress.md)仍须发散 |
| C272 | C267 | [独立重抽的公共点](axispair/mutual.md)及[两份停留的交叠](axispair/dose.md)在奇异中段发散，适用于每张单轴或圆周分块 |
| C273 | C267、[半径导数](traceaxis/slope.md) | [独立拆段](axispair/heat.md)和[一刀两侧](axispair/seam.md)的真实配分比迫使跨时刻二荷大。[去余表分母](axispair/raw.md)与[近距两头](axispair/near.md)保留中段，尚缺独立二荷的控制 |
| C274 | C267、C268 | [先积掉整段](rise/buffer.md)用两份带标记的真实桥比较。两刀以外的条件配分比除以 $d$ 必须发散，不用 $d$ 的正底。反过来在 $d$ 有正底时只须约束两头间带两腿的混合导数 |
| C275 | C239、C273、C274、[磁行相对误差](overlap/relative.md) | [保留中段](rise/hold.md)在 $d$ 有正底时只付跨过整个中段的真空二荷及单个左端响应。普通桥另得报告后按格胞体积的小集界 |
| C276 | C273、C274、[两腿导数](traceaxis/slope.md) | [在中间加一刀](rise/between.md)，只留跨间段的真空二荷及两份单臂一访。在 $d$ 有正底时三笔费用必须至少有一项不紧 |
| C277 | B155、C205、[前缀缺口](spur/lock.md) | [普通二点位置表](rise/spatial.md)在 $X_s=O(s^{9/8})$ 时，原图普通桥的每个报告上可依报告选小体积的位置对。有效图任意弱主桥也有内盒变差界 |
| C278 | C193、C142、[高荷费用](armmass/commonthird.md) | 任意有限分量在共同宽纪录上[多处三荷混色](axispair/triple.md)可用真三荷二点的平方根。由[高矩分格](axispair/visibility.md)将 C193 的向内指数放宽到六以下，仍须控制每个内档 |
| C279 | C266、C267 | [换一条续臂](fock/graft.md)使奇异时间以前的三臂接点须有很大的近档能量，[整段响应](fock/pulse.md)在卸下的一臂上也须发散 |
| C280 | C266、C279、[普通行](frame/array.md) | [两路间的弦](fock/prong.md)、[树上合并](fock/bottleneck.md)、[双臂互换](fock/quench.md)和[不截断的时间积分](fock/shroud.md)给三四分量正二荷比时，奇异标记以前整段的末图响应消失 |
| C281 | C212、C239、C280 | [四次换臂](fock/quartet.md)把末图响应的时间原子转给普通桥，[终端原子](fock/tip.md)在普通桥无瞬时远游时消失。另有[普通桥的整段初始预报](fock/opening.md) |
| C282 | C158、C159、C205、C246、[协方差的切断](forecast/screen.md) | 三四分量在正二荷比时，[有效图的三色磁槽](harmonic/triad.md)及[按弱行切断](harmonic/screenrow.md)允许任意次数的互离真点及一根弱腿 |
| C283 | C280、C282、C252、C213 | [三臂的空间等式](harmonic/clockrow.md)及[每份报告的时间等式](harmonic/shellclock.md)排除全部奇异余时，恢复任意弱端到普通终窗的所有有序占时。三四分量、正二荷比、宽纪录及有效空带 |
| C284 | C283、C222 的连续计算 | [单臂避锥](rise/horn.md)在 C283 条件下给磁盒和比的平方根费用，容许任意小幂损失，不需二荷可积 |
| C285 | B79、B158、C280 的换臂 | [保留两次二荷比的树界](rise/string.md)给三四分量 $\rho<19/10$ 时 C280 的全部高矩及奇异时间以前的消失，允许 $b_s/g_s\to0$。该情形由 C168 可见 C283 的正系数另须改换单位 |
| C286 | C281、C285 | [最初整段的预报](fock/opening.md)与[带弦的瞬时末段](fock/dispatch.md)去掉 C281 的附加条件，弱桥末端无响应原子 |
| C287 | B158、B160、C205 | [实际三条臂的分离高矩](harmonic/nativecell.md)及[小集幂](harmonic/nativearea.md)在三四分量的有效空带给真三荷终点及时间的相对界，不要求二荷比正底 |
| C288 | C287、[第三根的实际单位](blocktilt/native.md) | [三臂终点联合位置](harmonic/nativerow.md)为两份普通行和一份增量行的对称积，允许保留一至两枚任意弱腿。[一枚二荷](harmonic/nativemark.md)给增量行的强一次收敛 |
| C289 | C288、[终点壳](duplicate/thirdshell.md) | [线性回拉](harmonic/linearpull.md)、[多处标记](harmonic/nativelist.md)与[实际终点](harmonic/nativeend.md)消去单个真实三荷与分离二荷之间的修正，仍允许第三根行变化 |
| C290 | B163、B79、C197 的移峰、[固定倍率](blocktilt/carrier.md)、[幂下界](reconnect/polynomial.md) | [共同三荷纪录的向外幂](rise/range.md#向外幂)在三四分量、$x<2$ 下为 B163 的无穷多个尺度补上严格向外幂。若只剩稀疏列，则有磁核极限在零点附近平方可积 |
| C291 | C289、[同点磁槽](fock/prism.md) | [三荷与二荷的全部磁阶](harmonic/nativegrid.md)及[两枚真实三荷](harmonic/nativeboth.md)在有效图上把未知项缩为两条增量行及一根互配，三四分量 |
| C292 | C142、B161–B163、[固定倍率](blocktilt/carrier.md) | 原图上[共同纪录除去稀疏半径](axispair/flat.md)，三枚磁腿同形。[单中心](axispair/projection.md)与[三臂壳钟](axispair/clock.md)将真实三荷放入磁 Wick 投影，不要求 $d>0$，全部有限分量 |
| C293 | C292、[五条真路径](axispair/join.md)、[双极点](harmonic/nativepair.md) | [实偶源的两侧比较](harmonic/nativeside.md)、[反射消去余项](harmonic/nativemirror.md)给[真三荷取等](harmonic/nativejoin.md)，进而有[任意多处分离词](axispair/fullword.md)及整面预测。原图，全部有限分量，三荷二点以 $k_s$ 归一 |
| C294 | C205、假设余图上已知 C293 的至多两处高荷的纯平面分离点版本 | [当前图三色磁槽](harmonic/nativeseed.md)从点表恢复，无需在接触处积分三荷。假设的余图输入仍需证明 |
| C295 | C294、[一访相对方向](traceaxis/active.md) | [真三荷加一枚弱腿](harmonic/nativeweak.md)只在三次的位置改变一个收缩系数。[实际改价的抵消](harmonic/nativeclock.md)在带权响应有平方一致可积及同高小量 M 时给出空间等式 |
| C296 | C295、[小壳钟](fock/clockmap.md) | [带权时间恢复](harmonic/nativestop.md#空间等式确定带权时间的位置)消去钟的位置歧义。另有[换臂的一侧](axispair/branch.md)。若再有两桥弦的一致可积性则得到任意报告选集的一访绝对连续性 |
| C297 | C296 的时间恢复、[真实终点壳](frame/restart.md) | [两终窗交换](axispair/terminal.md)对固定连续位置测试允许任意真实报告，足够给全阶有序矩与终点，不要求两桥弦的一致可积性 |
| C298 | B168、C293、[空带位置监测](frame/chamber.md) | [短带与整胞位移](rise/short.md)在四分量的共同纪录、严格向外幂上把真三荷传入有效图，给 C294 的 H |
| C299 | B164、B167、[磁纪录转换](newton/minor.md) | [补常数腿](harmonic/innerprice.md)与[全部内档](harmonic/innerband.md)在四分量以二荷作分母，真三荷每处只付 $\sqrt{k_s}(s/d)^{\sigma/2}$，含[净荷的附窗](rise/cost.md) |
| C300 | C298、C299、[两槽实参数](fock/julia.md)、[一次平方和](frame/array.md) | [近窗中心化速度](rise/near.md)同时保留各内档二荷正底与跨窗小量，[一次位移费用](rise/locus.md)在有效图只损一次二阶行和 |
| C301 | C300、[最大生成树](fock/bottleneck.md) | [允许奇圈的指定配对](rise/knot.md)与[带权响应 (1)](rise/read.md#响应的同高质量)给 C295 所需的 M |
| C302 | C297、C298、C301、[单臂费用](rise/horn.md) | [四分量共同纪录上的任意弱桥 (3)](rise/read.md#最后一枚时间和终点)给全阶真实次序和一段避锥费用，不需二荷比正底。多段的几何与总长度仍待处理 |
| C303 | C302、C297、[实际入步](harmonic/infinite.md) | [首越入步前换终窗](forecast/entrance.md)与[按入口选段](forecast/greed.md)给有条件的多段费用，$p=x=9/8$ 时若能使用 $11/24$ 的下降并控制后段代价即可跨过 $1/8$ |
| C304 | C303 | [首越横向预报](forecast/compass.md)及[信息不等式](forecast/information.md)联合下界后段磁响应和横向条件熵，尚须在合格段外付费 |
| C305 | B173、C304、[前方换窗](rise/layer.md) | [近远窗的上冲](forecast/uptick.md)在横向预报费用充分小时把首越的必要增加限在 $R^{109/160+\epsilon}$ 以内 |
| C306 | C300、C301 的选角、C201 | [固定的同号点合为一个树根](rise/roots.md)使四分量有效图上分离的单荷、二荷表可固定任意多枚同号位置，保留其余位置的积分价格 |
| C307 | C306、B169、[内档普通分母](frame/stay.md) | [同窗双臂的真实质量 $M$ 和直连桥的定标一访 $A$](rise/tandem.md)之和给两臂及直连的每个固定正整数阶时间矩和薄层折扣。四分量，无弱行截断 |
| C308 | C307、C205、[一侧热源的两根](overlap/pole.md) | [双臂各标一次的乘积积分为 $o(A)$](rise/concentration.md)时，直连一访几乎全部来自体积分数趋零的位置。若 $M=O(A)$ 则直连高矩为 $o(A)$ |
| C309 | C205、[单弱三次表](flux/triple.md)、[实根报告](harmonic/roottest.md) | [第一根按自身定标、第二根使用 $M$](rise/pair.md)的磁多项式及[同点的两次根测试](rise/bulk.md)。若一访密度除 $M$ 依格胞测度趋零，则同窗双臂的两枚终点不能同时在有界边缘密度处。三四分量，不用真三荷 |
| C310 | C307、C309、B169 | [保留一枚共同负腿](rise/price.md)排除 $A\ll M$，故四分量共同纪录有效图的两弱端有 $M\lesssim A$，按直连一访选取真实切口后，直连桥的全部正时间矩一致有界 |
| C311 | C309、B169 | [恰有一枚终点落入小集](rise/singular.md)时的总变差分解。相对一访依格胞测度消失，必有此分解，两根单臂的归一磁行也趋于一致 |
| C312 | C307、C310、C311、C308 | [局部高矩](rise/subset.md)只用标记集的一访。[近窗](rise/cap.md)使一访在终点上界中的系数任意小，$M\asymp A$ 因而给两臂同时正时间 |
| C313 | C312、C205 | [一根外腿选择的大集合](rise/clean.md)上，直连一访的反向比较对所有另一端成立 |
| C314 | B117、C309、[有场角表](harmonic/pricefield.md) | [普通分母的树](harmonic/graft.md)与[整张低阶表](harmonic/companions.md)给三分量 $M\lesssim A$ 及全部固定高矩，无真三荷 |
| C315 | C314、C308 的交错 | [真实第三轴场](harmonic/residuefield.md)给三分量的一访集中。三四分量均有[只按所在集合计费](harmonic/fieldclock.md)与[自由分量根的小集幂](harmonic/layerspread.md) |
| C316 | C312 的近窗、C315、B169 | [两次三角](rise/joint.md)逐点用双臂时间控制直连一访与双臂终点，例外只在单臂一访行过高处 |
| C317 | [真面拼接](slow/march.md)、[谱锥](../ward/flux/cone.md)、C310、C315 | [真面入口](rise/entry.md)至候选胞留出幂次间隔时，给定完整格步与停留的切口密度为有界次多项式加小误差，例外可按切口权付任意逆幂。三四分量 W 的有效图因而有 $M\asymp A$ |
| C318 | C316、C315、C269、[同向引理](frame/ray.md)、[三处接线](frame/tiling.md) | [同一条直连桥的二访](rise/double.md)是 $o(A)$ 当且仅当 $M=o(A)$。在 C317 的有效入口，按实际切口取样后同桥有固定概率正时间。三四分量，宽二荷纪录与严格向外幂，无真三荷 |
| C319 | C309、C318 的读数、C315 | [双臂的一枚实际时间](harmonic/facing.md)等于通常主项加非负行。[终点核的两槽](harmonic/contact.md)有联合一次强收敛。按双臂质量自身归一且 $A=O(M)$ |
| C320 | C319、C205、[磁槽回拉](harmonic/linearpull.md) | [单弱端的三色强式](harmonic/escort.md)及[同向双弱端](harmonic/concert.md)给任意多枚分离真标签。双端要连续极限等条件，仍可在每处二荷多出一条修正 |
| C321 | C317、C318 | [真面前缀与两枚终点的共同平移](rise/plain.md)给三种有界次多项式，联合终点核在一根弱行的核上半负 |
| C322 | C321、C319、C205 | [单臂密度恒为一](rise/flat.md)只需无死亡。若同一份报告另有无界倍率的统一有效宽纪录，则直连一访密度也为一，双臂终点核只读差 |
| C323 | C322、C319 | [同一读数的两次标度](rise/constant.md)消去双臂终点核的非零频率，余一个常数 |
| C324 | C323、C320、C315 | [实终点壳统一高矩](rise/mobile.md)只缩一枚终点。[同臂远近壳](rise/equal.md)消去二荷修正，$M/A\to\sqrt2$，两枚真实终点的对称联合律在总变差下趋于独立均匀。真面幂次间隔及 C322 的外档 |
| C325 | C319、C320、C324 的壳估计 | 在[可测行](rise/measurable.md)上保留两种有序二访的上界。[按终点极大函数截取](rise/regional.md)消去任意有效图 $A=O(M)$ 时指定臂的附加项，实际一访在格胞测度下趋于 $\alpha$ 乘终点核的局部平均对角 |
| C326 | C325、C320 | [三色 Gram 消元](rise/gram.md)给同一臂两次实际时间的三个上界，在同壳可避开不可积平方核，跨壳可保留精确主项 |
| C327 | C317、C321、C322 的单臂、C326 | [远壳的加权二阶矩](rise/outside.md)在无死亡时取得 C324，**无需另外一列更大的有效纪录**。仍需真面幂次间隔 |
| C328 | C324 或 C327、C320、C282 | [双外腿同向的任意同点次数](harmonic/recycle.md)在正二荷比时恢复分离词 |
| C329 | C320、C328 的高次部分、C246 | [两对独立的正负荷源](rise/four.md)在四分量保留全部四色，真一、二荷不要求二荷比正底 |
| C330 | C327、C320 | [直连两刀的两侧壳](harmonic/twohalf.md)在三四分量给三枚居中次序的共同误差和小总时长的消失 |
| C331 | C329、C330 | [四组独立内积](rise/middle.md)消去四分量三次访问的共同误差，保留指定臂二访的两枚终点及一刀后的末图平面词 |
| C332 | C328、C330 | [随点终窗](harmonic/valve.md)、[直连小壳](harmonic/outlet.md)和[实际钟序](harmonic/dualclock.md)在三四分量正二荷比下给任意真实停法后的带权换窗 |
| C333 | C329、C330、[双臂末图](frame/rare.md) | [双臂同窗](harmonic/pairedclock.md)、[保留另一臂的整份记录](harmonic/pairedstop.md)和[所有次序](harmonic/pairedorder.md)在四分量正二荷比给实际双臂及两终点的乘积律，先等概率编号 |
| C334 | C332 | [双刀和一根弦](harmonic/middlelink.md)在三四分量把直连切口所在路的两端换到同表两臂，保留中间段及其权，固定壳半径有全阶矩 |
| C335 | C325、C326、C327 的壳求和 | [只需一份多项式](rise/one.md)用反向 Cauchy 代替单臂的多项式输入，推出无死亡时两端各自的常数行及两臂质量比 |
| C336 | C317、C318、C335 | [对数幂间隔](rise/polylog.md)在同一条路的一枚实际切口上仅删任意小比例档。全分量恢复直连一访的有界次多项式，三四分量有效图无死亡时仍有精确常数。两份单端行只用强一次误差 |
| C337 | B194、[单强度回归](rise/bulk.md) | [允许未知一次强度](duplicate/wideroot.md)把全分量的 $M\lesssim A$ 归到三次表强式，后续见 C344 |
| C338 | C333、C334 | [典型切口的整个过去](harmonic/past.md)在四分量长空带、正二荷比、无死亡时对独立增量的有序钟绝对连续，倒向亦然 |
| C339 | C338 | [泊松抽点](harmonic/poisson.md)与[沿路换根](harmonic/steady.md)在空间平均后给直连桥切口两侧的全部次序及独立性 |
| C340 | C339 | [在平移中带着环境](rise/environment.md)给每个单位测试胞先取绝对误差再平均，极限为零 |
| C341 | C340 | [随真实时间单调的筛选](rise/select.md)可依赖整条步列。用同一份权时逐胞恢复仍成立 |
| C342 | C341、[首铃比较](growth/cone.md) | [典型切口的单侧和双侧避锥](rise/palm.md)分别付磁盒和比的平方根和一次幂，允许任意小幂损失。误差按无筛选切口的质量计 |
| C343 | B192、B193、[相邻商](duplicate/translate.md) | [纯荷最高项](rise/pure.md)在全分量真面幂次空带允许看过所有真点再选密度。删一枚普通标签的误差为半正定二次型，按互异极点相加后用共同小集排除 |
| C344 | C337、C343、[奇式压缩](fock/cap.md)、[三个磁槽](flux/triple.md)的方向界与近对部分 | [三次表及双臂上界](rise/tensor.md)在全分量给逐阶平方和收敛和 $M\lesssim A$，不需一访系数精确或二荷比正底。W、严格向外幂及真面幂次间隔 |

## 极点尺度与双层压力

下表按各行所列假设使用。极点尺度的推论取外场强度 $t\asymp d_R^{-1/4}$，其中 $d_R$ 用主磁窗。可积纪录上的联合律见 C8。有限图恒等式本身不需要 W。

| 编号 | 直接前提 | 结论与证明 |
| --- | --- | --- |
| D1 | [实向量协方差](../continuity/real-wick.md)、[真面条件律](positive/mirror.md)、[点预测](positive/gain.md) | [单侧预测](onset/reflection.md)排除 $E_{aa}-E_{nn}$ 在一对分离窗上成为另一份 Wick 平方差。在磁核局部平方收敛时可再次伸缩 |
| D2 | D1 | [反演与尺度平均](duplicate/energy.md)在 $G$ 的短距上指数至多 $6/5$ 时已排除小窗二点上界饱和 |
| D3 | [磁根幂和](blocktilt/pole.md) | 主窗的极点尺度预测推广到全部分量。[支撑外推广](blocktilt/shift.md)另用混合亏损 $o(\sqrt{d_R})$，$p>3/2$ 时可选共同子列满足 |
| D4 | [旧场路余图](largefield/remainder.md)、[预定子窗](largefield/subwindow.md) | 极点尺度的典型余图磁方差与四阶亏损可控。配合[实虚横源](largefield/mixed.md)允许两种不同磁窗 |
| D5 | D3、D4、[分块论证](continuation/link/copies.md) | [任一预定窗与一条自选腿](largefield/row.md)给每块复制同一磁核，分成 $m$ 块需要至少 $m$ 份 Wick 平方方差 |
| D6 | A3 的有限图比较、[带场核](continuation/shift/field.md) | [横向磁核](harmonic/strong.md)在平方范数下回到初图。控制的是平均二点。[三根空轴](duplicate/field.md)另给固定场下的余图平均荷多项式稳定性 |
| D7 | [一访行](continuation/link/response.md)、[横向矩](continuation/weight/pole.md)、C6 的衰减输入 | $N=3,4$ 的[端点对密度](overlap/density.md)相对自身边缘紧。[初图边缘](overlap/margin.md)可在一端覆盖全部分量。另有[混合行比较](newton/row.md) |
| D8 | D5、$N=3,4$、[角振幅耦合](continuation/link/density.md)、[最大相关](../continuity/maximal.md) | [两块瓶颈的投影迁移](harmonic/lift.md)迫使小窗再定标后初图律为两份独立 Wick 平方之和。或用[余图矩下界](duplicate/window.md)与[匹配平方](duplicate/square.md)取得该结论 |
| D9 | D1、D8 | [排除两块](harmonic/lift.md#排除两块与全耦合压力)，包括依赖全部旧桥和时间的分割 |
| D10 | D7、D9、[双层判据](continuation/hidden/mix.md)、[平方尾](continuation/space/read.md) | $N=3,4$ 的[全耦合精确压力](harmonic/lift.md#排除两块与全耦合压力)只有秩一项，排除[末批](continuation/link/README.md)余下的秩二分支 |
| D11 | D4、[旧端的密度尾](overlap/margin.md) | [给定旧桥追加任意固定对数](largefield/append.md)及[推迟揭示](largefield/delay.md)将一般分量的标签换位化为行重叠的分割检验 |
| D12 | D6、[平移一根腿](duplicate/shift.md)、[分离差分](symmetric/chart.md)或 C10 | [异常点对](onset/exception.md)在 $N\ge4$ 时不需无纯接触。其余点对见 D15 |
| D13 | C5、C8、[全轴报告](blocktilt/soft.md) | [分层等势盒](blocktilt/screen.md)在 $\liminf b_R/g_R>0$ 时给 $E=0$、$\alpha=1/\sqrt2$，允许磁核为任意正 Yukawa 混合 |
| D14 | D1、[近场实源](blocktilt/probe.md)、[逐质量能量](blocktilt/energy.md) | [薄柱误差](blocktilt/defect.md)结合[带权预测](blocktilt/weighted.md)在[磁谱总质量有限](blocktilt/finite.md)时给 $E=0$，不要求 $b_R/g_R$ 有正下界 |
| D15 | D4、D6、D12、[局部双访能量](harmonic/energy.md) | [单访与双访](harmonic/sharp.md)及[三腿谱估计](duplicate/spectral.md)给全部分量强场余图的平均二荷锐上界，D7 中的端点密度紧性也[推广到全部分量](largefield/README.md) |
| D16 | D15、[内区插值](harmonic/chart.md)、[分离磁核](harmonic/point.md) | [直接在极点场反射](harmonic/mirror.md)取 $N\ge4$，排除无筛选的两窗横向双副本律 |
| D17 | D5、D15、[一双访与任意单访](largefield/star.md) | [有界点对](largefield/bound.md)与[条件角截取](largefield/cut.md)排除三块。[只留一窗不截边缘](largefield/spare.md)给[两块事件上的小窗经验律](largefield/saturate.md)。另有[带时间的多窗投影](largefield/decorate.md) |
| D18 | D6、D15、D17 的同号补齐 | [两个分离小窗上的逐表分解](duplicate/factor.md)在依测度意义下成立 |
| D19 | D18、[分离核阶乘](duplicate/radius.md)、[单胞两位置](duplicate/cell.md) | [分离中心的联合律](duplicate/law.md)在再定标后相互独立。另有[全距离界](harmonic/near.md)和[任意固定阶混合矩](harmonic/hybrid.md) |
| D20 | D9、D11、D15、D16、D17、D19 | [撤去事件](onset/mixing.md)得到全部固定有限分量的两块排除、平均总变差混合及剂量积分下的实际标签交换 |
| D21 | D6、[中心重叠](largefield/center.md)、[主模剖面](continuation/response/ising.md) | [真实竖边的双层压力](largefield/pressure.md)在非主空间系数 $0\le q<1$ 时对全部分量成立，含主模临界窗口 |
| D22 | D14、短距二次均值收敛 | [有限质量切线](blocktilt/tangent.md)上消去余张量，磁幅次幂零时可取密度一 |
| D23 | D1、C5、[整场旋转](blocktilt/rotation.md) | [随机球冠](blocktilt/cap.md)给任意磁谱 $\|E_T(f)\|_k=O((k^3\log k)^{\rho/(3+\rho)})=o(k)$，固定紧支有界窗。另有[余因子的复零点](blocktilt/zero.md) |
| D24 | D21、[极点宽度的主模](continuation/response/ising.md) | [首次超额水平](largefield/level.md)下两层的放大重叠矩阵极限支配主模外积。若 $1-q\gg\sqrt{d_R}$，[正弱窗](largefield/pin.md)将其钉在这个外积上。另有[高斯窗混合累积量](largefield/gauss.md) |
| D25 | D24、[补偿实场](duplicate/approach.md)、[中心余核](harmonic/center.md) | 在 $1-q\gg\sqrt{d_R}$ 的分支，[单横轴四阶判据](duplicate/cycle.md)把压力超额缩到一项有号求和 |
| D26 | D4、D15、D16 | $N\ge4$ 的[极点场整份磁链](harmonic/transverse.md)分离横向余张量与纵向中心场。另有[多桥亲和度](harmonic/many.md) |
| D27 | D23、[球面块换场](blocktilt/dose.md) | 给定振幅表，[任意支撑横轴](blocktilt/full.md)在正算子域内有确定的高斯极限。[同桥两块](blocktilt/cross.md)和[单轴](blocktilt/axis.md)允许两场任意相对速度，先格距再大场 |
| D28 | D24、D25 | [补偿图剖面](largefield/profile.md)、[重合标签](duplicate/paired.md)、[第二层后预测](harmonic/predict.md)、[掩去一轴符号](harmonic/mask.md)给近极点的余核控制。另有[共同报告](harmonic/posterior.md) |
| D29 | D28、[逐胞扣除](harmonic/cell.md) | 全部分量的双层压强公式可推到 $1-q\ge\tau^\omega$，某充分小的固定 $\omega>0$，$\tau=\sqrt{d_R}$。更窄窗口可用[双层符号簇](largefield/cluster.md) |
| D30 | D28、D29 的小簇、[高阶极化](harmonic/aggregate.md) | [内部区间](harmonic/interior.md)给 $(1-q)/\tau\to\infty$ 的全部分量精确压强 |
| D31 | D24、D30、[单层有号场](continuation/response/ising.md)、[两窗实场](duplicate/compact.md) | [低模熵界](onset/entropy.md)与[大簇小簇](duplicate/end.md)、[高模余迹](harmonic/terminal.md)在剩余宽度消去首次超额。**全部固定有限分量**的 $q=1$ 精确双层压力成立，无须先证标签密度平方尾 |
| D32 | D31、[共同报告](harmonic/posterior.md) | [极点报告](onset/report.md)的整份归一密度依平方均值收敛。另有[竖边计数](largefield/flux.md)、[全部端点表](largefield/list.md)及[读一层振幅](largefield/observe.md) |
| D33 | D31、[反正切正差商](onset/arctan.md) | [非主重叠尾](onset/tail.md)在主模系数绝对值小于一时给各阶导数，并有[非主模报告](onset/sobolev.md)的各阶梯度平方收敛 |
| D34 | D30、D31 的方法、[多层补偿](harmonic/layer.md) | [连通层网络](harmonic/network.md)允许任意固定层数及逐边非负、双向保持主模的空间收缩 |
| D35 | D23、D27、[给定占用](blocktilt/history.md) | [给定振幅的横轴](blocktilt/field.md)及[撤场方向](blocktilt/profile.md)允许任意磁谱和非零余张量，含单根符号 |
| D36 | D31、D33 | [任意收缩的层网络](harmonic/fock.md)和[临界精度报告](harmonic/replica.md)给固定高阶推广。[混合主余模](harmonic/blend.md)计算最高发散阶 |
| D37 | D36、[径向积分](harmonic/radial.md) | [部分临界方向](harmonic/partial.md)、[严格收缩](harmonic/subspace.md)、[空轴高模](harmonic/axis.md)、[层间旋转](harmonic/turn.md)和[单一共同轴](harmonic/scalar.md)给不同秩的压强 |
| D38 | D3、[横向条件压强](duplicate/profile.md)、[涨落](duplicate/response.md) | [改纵窗](duplicate/lock.md)得到任意正纵窗的精确横向预解式。[四次跳跃项](duplicate/jump.md)及[实虚角](duplicate/hyperbolic.md)控制首阶误差，另有[端点表涨落](duplicate/empirical.md) |
| D39 | D27、D35 | [角度倍增](blocktilt/winding.md)给逆核跳跃的熵损耗。[单符号弯折](blocktilt/bend.md)和[两方向](blocktilt/orient.md)给越过横向极点的纵场涨落 |
| D40 | D27、D35、[最大簇](blocktilt/giant.md) | [真外点簇](blocktilt/ghost.md)及[簇号](blocktilt/coin.md)在普通桥放回时给磁量和交量的平移。[余图二阶](blocktilt/rear.md)保留非共同特征轴 |
| D41 | D23、D35 的条件矩 | [整批末图](blocktilt/post.md)在任意固定批普通桥的筛选后分出磁场，[追加公式](blocktilt/append.md)保留不对易矩阵和全部占用 |
| D42 | D23、C8、[符号分解](reconnect/sign.md) | [小簇幂界](onset/dust.md)对任意磁谱给零场 FK 小簇的磁平方和消失，允许余张量非零 |
| D43 | D42、C40、[二点平方尾](continuation/space/read.md) | [联合报告](onset/whole.md)以一层截断同时读取精确薄带坐标及任意固定强度的全盒高斯报告 |
| D44 | D21、[弱腿末图](unmarked/extra/weak.md) | [单弱腿三处位置](largefield/remote.md)给[全阶平方和](largefield/all.md)，[严格次临界报告](largefield/predict.md)以实际弱端二点列为单位，有统一相对线性预测 |
| D45 | D44、[保留一轴的中心矩](largefield/spareaxis.md)、[整盒后验](replica/noise.md) | [留空轴迭代](largefield/iterate.md)和[共同停止](largefield/stop.md)取任意固定剂量时可用一次与弱腿无关的停时 |
| D46 | [整盒报告](replica/noise.md)、[间隔薄条](curvature/renyi.md) | [正似然矩](fock/renyi.md)给固定精度大于一次的矩。[全阶比较](fock/series.md)控制任意固定强度报告后所有磁矩的加权二范数，不含任意弱腿的相对误差 |
| D47 | C40、D46、[精确报告分层](fock/strip.md) | [密度延拓](fock/continue.md)和[联合后验](fock/joint.md)允许精确读取固定批全色薄带磁窗和任意固定剂量全盒报告 |
| D48 | D44、D46、[带内真实端点](largefield/local.md) | 全分量固定精度报告对固定倍扩张内的真点有相对均方。任意远端另有[稀疏层](largefield/sparse.md)及[红外单位](largefield/far.md)的误差，红外振幅可比时给相对均方 |
| D49 | D45、D46、C34 的首达 | [真实首达与终点](largefield/prefix.md)同时保留，未动侧距面 $cR$ 以外的全色固定精度末图报告有联合总变差收敛。未给出首达之后的整份路 |
| D50 | D42、[线磁四阶](duplicate/line.md)、[固定贯穿线](duplicate/wire.md) | 回归核短距 $G(r)=r^{-a+o(1)}$，$a<3/2$ 时，[簇质量](duplicate/dust.md)的临界矩阶为 $6/(6-a)$，未定等号。[旧桥上自选贯穿线](duplicate/tube.md)与余图磁块的极限支撑有交，尚非格点真交 |
| D51 | D35、D40 | [单桥交量](blocktilt/response.md)、[场轴删除](blocktilt/erase.md)、[横色全簇表](blocktilt/aggregate.md)给真实簇交量在端点或时间抽样下的平均 |
| D52 | D34、D36、D37 | [单边旋转](harmonic/edge.md)、[逐点收缩](harmonic/seam.md)、[任意权环](harmonic/orbit.md)、[闭路](harmonic/circuit.md)、[悬枝](harmonic/branch.md)给更多层图的临界秩压力 |
| D53 | D49、[末图反推](largefield/column.md) | [首达当前图](largefield/defect.md)只剩一列方向的二次修正。[全色报告密度](largefield/shape.md)和[活动腿](largefield/history.md)允许留一根空轴作后验比较 |
| D54 | D31、D32、[固定端点表](harmonic/catalog.md)、[经验磁窗](harmonic/slice.md) | [起点](harmonic/start.md)有平方密度误差，[乱序端点](harmonic/erase.md)先按旧桥数平均，再由[整数极限](harmonic/integer.md)、[分组](harmonic/blockcount.md)和[鞍点](harmonic/saddle.md)得[逐块指定条数](harmonic/multi.md) |
| D55 | D51、[逐条保留率](blocktilt/palette.md) | [不同色两桥接入](blocktilt/pair.md)、[横向小簇](blocktilt/local.md)和[占用权](blocktilt/near.md)控制真接入点。[复转角](blocktilt/angle.md)给[远窗局部比较](blocktilt/window.md) |
| D56 | D51、[角曲率差](duplicate/ray.md) | [双端测度](duplicate/edge.md)、[非共线场](duplicate/length.md)和[向量涨落](duplicate/vector.md)给磁化方向上的预解式及两横轴二次型 |
| D57 | D54、[有号实场](duplicate/hardy.md)、[特征函数](duplicate/character.md) | [全部轴总次数](harmonic/full.md)和[分色](harmonic/color.md)给[整数与实磁联合定位](harmonic/joint.md)及[追加后的矩张量](harmonic/append.md)。另有[同独立桥位置比较](harmonic/independent.md) |
| D58 | D53、C53 | [活动腿到报告](largefield/transfer.md)、[同号桥和实探针](largefield/paired.md)给任意固定强度的报告及前缀测试。[逐份收缩](largefield/face.md)经[空带换面](largefield/collar.md)适用于三分量的任意磁谱 |
| D59 | D55、[小盒一次预测](blocktilt/first.md)、[逐质量传播](blocktilt/mass.md) | [多枚磁腿](blocktilt/many.md)、[转接](blocktilt/relay.md)和[高次矩](blocktilt/high.md)控制小盒上远窗预测 |
| D60 | C8、D41、[混色磁链](polar/all.md) | [双变量稳定性](blocktilt/translate.md)及[带号二荷迁移](blocktilt/transfer.md)给余张量的实稳定性约束 |
| D61 | D31、D52、[任意方向实场](harmonic/residual.md) | [纵轴高阶](harmonic/longitudinal.md)接[余空间指数尾](harmonic/tilt.md)，得[任意层间收缩的临界压力](harmonic/general.md)及各固定阶响应，允许主、余模式混合 |
| D62 | D32、D61 | [逐次余张量](harmonic/degree.md)和[报告的各阶导数](harmonic/derivative.md)以幂次精度恢复条件四阶累积量的主项 |
| D63 | D61、D62 | [短窗](harmonic/short.md)、[精度](harmonic/precision.md)和[自适应报告](harmonic/observe.md)恢复条件累积量首项，允许[有号体窗](harmonic/window.md)及[格点磁腿](harmonic/extend.md) |
| D64 | C8、D41、D60 | [局部密度](blocktilt/read.md)、[磁腿](blocktilt/arm.md)、[分色](blocktilt/fiber.md)、[分离相位](blocktilt/phase.md)给[相容张量](blocktilt/tensor.md)。[旋转](blocktilt/ward.md)、[余方差判据](blocktilt/split.md)与[补块可读](blocktilt/cool.md)用于分离磁平方 |
| D65 | D64 的局部选择、[逐层加势](blocktilt/layer.md) | [同圈密度](blocktilt/bound.md)在任意正磁谱给 $0\le F\le1$，无须假设余方差判据 |
| D66 | D65、C8、$N\ge4$ | [局部下界](blocktilt/lower.md)使同圈局部密度等于一，允许任意正磁谱 |
| D67 | D64 的余张量、[两份真二荷](blocktilt/mirror.md)、$N\ge4$ | [反向判别式](blocktilt/reverse.md)及[任意剂量](blocktilt/visible.md)限制余张量。若整核 $K=4\alpha^2G^2$，则[条件二点和三点](blocktilt/saturate.md)同单份磁平方 |
| D68 | C8、D64、D67 | [单色未去迹](blocktilt/trace.md)、[矩阵检验](blocktilt/matrix.md)、[单侧触面](blocktilt/hit.md)及[压力](blocktilt/pressure.md)排除五分量起的整核饱和。[单轴](blocktilt/solo.md)和[全阶条件](blocktilt/slice.md)推进到[四分量](blocktilt/four.md) |
| D69 | C8、D64 的磁平方、[反侧判别式](blocktilt/satellite.md) | **[全部固定有限分量](blocktilt/short.md)** 在 W 和可积纪录上都有 $K\not\equiv4\alpha^2G^2$，不要求单质量。[一致缺口](blocktilt/gap.md)含相应的合格切线 |
| D70 | C8、[球冠增长](blocktilt/cap.md)、D69 的反侧判别式、C6 的单侧杀死 | [局部高阶恢复](blocktilt/recover.md)和[反侧压低磁平方](blocktilt/vanish.md)对**全部固定有限分量、任意正磁谱**给 $E=0,\ K=2\alpha^2G^2$。不要求可积纪录以外的增长或根谱条件 |
| D71 | D70、[磁极点前的预测](blocktilt/pole.md) | [中场](blocktilt/medium.md)、[实轴上界](blocktilt/axisbound.md)在三、四分量覆盖整个极点尺度，高分量另由[前段根表](blocktilt/root.md)给出可用场强 |
| D72 | A27、D70 | [根幂和的 Pick 性](blocktilt/pick.md)与[极点和纪录同步](blocktilt/synchronize.md)在 $p>17/9$ 时提供可积纪录，其极点尺度或无可见根，或根倒数前缀和至少有幂增长 |
| D73 | D70、D71 的极点尺度、[纵向高频](harmonic/longitudinal.md) | [带场报告](blocktilt/report.md)、[软命中](blocktilt/incline.md)、[随机小盒](blocktilt/jitter.md)与[圈表](blocktilt/table.md)在 $\liminf b_R/g_R>0$ 时将[极点横向余项消失](blocktilt/transverse.md)推进到 $N\ge5$，要求场强乘亏损四次方根留在正紧区间 |
| D74 | D70、D71、D73 的电阻界 | [极点全段](blocktilt/interval.md)在 $N\ge4$、场强乘亏损四次方根有界时给磁平方加独立横向余张量，$N\ge5$ 且 $\liminf b_R/g_R>0$ 时余项消失 |
| D75 | A2、[两份端点行列式](../../../phase-diagram/work/inequality/frame.md)、D70 | [二阶端点矩阵测度](frame/contact.md)在 W 和宽纪录给两条独立连线的对称化及条件方向的均方差。可积纪录下同一个样本的格点行列式给非零的接触测度，等于平滑后取行列式的二阶极限 |
| D76 | D75 的有限图表示、[同点切口](tensor/cut.md)、[四点矩阵](../continuity/cut.md) | [端点行与真桥](frame/row.md)在任意分量给真实占时留取位及两个逐项正核。小盒偏置后同一行的两个条件独立样本，按总变差恢复普通磁桥的两端。无须 W |
| D77 | D75 的有限图表示、[共同压缩](../../../phase-diagram/work/inequality/compress.md)、[混色切口](tensor/cut.md) | [三阶有序公式](frame/ordered.md)把指定方向的二访及扣掉该桥后的二荷核写在同一份三阶四元数矩阵上。无须 W |
| D78 | D77、[真实时间](traceaxis/active.md) | [末图二荷](duplicate/capacity.md)给有号钟的二次型上界、真实首达概率下界和磁列的半正定限制。[最后返程](duplicate/backward.md)把从首步到末次离开起点的真实占时均值化成同一末图读数 |
| D79 | D77、[逐边多荷](returnpath/pair.md) | [有序三访](overlap/cubic.md)、[有序词](overlap/word.md)在至多 $\min(3,N-1)$ 处读任意重数的实际时间。[分离真点](overlap/repetition.md)的连续重复按独立 Beta 时间降阶 |
| D80 | A2 的 W、[磁腿正交拼接](arrival/orthogonal.md)、[指定配对](arrival/linear.md) | [两根弱外腿](frame/rare.md)以真实双臂质量归一，若分开的内窗响应趋于体积乘积，接入后剩余的内窗磁矩在任意固定阶均值恢复。允许两臂质量比两份单臂质量之积小任意倍 |
| D81 | B67、B69、C3、D80 | [放大小盒](frame/zoom.md)在 $\rho<2$ 内端纪录上实现 D80 的假设。若 B69 中的一次加权桥占时趋零，较小盒中仍然如此 |
| D82 | B67、[带窗分格](offdiagonal/window.md) | [两臂的高阶时间](overlap/limb.md)允许另加任意固定条普通内桥，直连外桥带一次标记时亦可。无须 W |
| D83 | D80 至 D82、[真实横场](../continuity/cone-source.md) | [直连外桥](frame/direct.md)按一访取样，逐点条件平均后的磁矩在格点一次均值中恢复。没有给出整桥以后取绝对值 |
| D84 | C3、D81、D83 | [双向取零](blocktilt/rank.md)给两条接入臂之一的实际一访在平滑磁端上的秩一响应，系数有正底 |
| D85 | D81、D82、[单侧热源](overlap/heat.md)、[普通桥追加](nullcone/full.md) | [一格点的极点](overlap/pole.md)给双臂各一访与直连桥末图新开内桥一访的增量之和有严格正底 |
| D86 | D81、D83、[活动腿三项式](overlap/marker.md) | [精确调零](frame/zero.md)在任意双臂质量上给 $C_i\ge B_i+\alpha A_i/B_i-o(1)$，另有逐格判别式 |
| D87 | D81 至 D83、D85 的单侧热源 | [固定真标记](overlap/pinned.md)、[第三色格点导数](overlap/azimuth.md)在直连桥稀疏时给[直连末图的新桥一访](overlap/passive.md)，消去 D85 的增量。另有[分臂读数](overlap/discriminant.md)的终点秩一式及两标记正底 |
| D88 | C3、[单弱腿平面表](arrival/passive.md)、[单弱腿末图](arrival/linear.md)、D81 的单弱端 | [有号格点终窗](frame/filter.md)给一根弱腿经过两枚真标记后的格点终端形状，余圈按三个位置的一次绝对误差恢复。未要求直连桥稀疏 |
| D89 | B51 的停报、D81、D84、D86、D87 的一次导数、D88 | [逐格同向](frame/ray.md)和[三位置相容性](frame/tiling.md)在稀疏反设下给 $C_i\simeq A_i$ 和真点的有序二访系数 $K/G$。用末图二点的正定性去掉两个比值之差 |
| D90 | D86 至 D88、[普通桥追加](nullcone/full.md) | [双臂末图的圈与有序内桥](overlap/ordered.md)、[同臂二访](overlap/center.md)和[终点壳](overlap/shell.md)在稀疏反设下给局部平均 $C\le4\alpha$ |
| D91 | B69、D81、D89、D90，可积时另用 D69 | [真桥小盒二访](frame/saturation.md)在 W 及内端可积纪录上给定时概率与各阶矩的双边比较。只需宽纪录时，若二访趋零则放大后 $K=4\alpha^2G^2$ 且 $\alpha=1/2$ |
| D92 | B67、B69、[真面标记路](../continuity/real-wick.md#反射图和二阶球谐) | [实际入盒](frame/scale.md)在 $t\asymp R$ 给触盒和定时概率双边，允许合根，不用 W 或可积纪录 |
| D93 | C3、C5、C9、[真面根闭迹](positive/gain.md#结论) | [半空间能量](frame/half.md)在 $\rho<2$ 下证明，若整核饱和则至少一组三点的单圈值严格超过磁场 Wick 平方的三点值 |
| D94 | D93 的设定、[分离磁矩](duplicate/mixed.md)、[两份 Wick 平方](duplicate/square.md) | [同向多点判据](overlap/parallel.md)给任两枚以外同向时的磁源实根充要条件。[四个转角](overlap/square.md)联合约束四个三点值和三种平面四点亏损。正四面体的三点常数小于 $28$，仍未达到 D93 所需的 $8$ |
| D95 | D87、D90、D91 | [二访取等](overlap/factorize.md)在直连稀疏下确定两臂各一访和同臂有序二访的逐格点平均绝对误差。[秩一限制](overlap/matrix.md)及[任意内磁平移](overlap/translate.md)恢复各实轴独立选窗时的同一个完全平方 |
| D96 | D89、D95 | [逐格乘积检验](overlap/grain.md)、[删腿消去振荡](overlap/rough.md)和[按真点选窗](overlap/adapt.md)允许两臂和两枚真二荷的磁响应中各轴各腿使用不同的格点权 |
| D97 | D96、D90 的终点壳 | [迭代粗窗](overlap/many.md)和[两层终点壳](overlap/joint.md)允许任意固定数分开的普通磁点按联合绝对误差积分。两枚真磁终端亦给联合绝对误差，尚未将其余磁腿合并为第三枚真二荷 |
| D98 | D97、[八次代数](overlap/quartet.md)、D93 的三点 | [三枚真二荷与双弱腿](overlap/eight.md)的磁平移在典型三元组上化为 $F^2+\lambda F-hX_0^2-c$，$h$ 为三点值乘角系数，$c\ge0$ |
| D99 | D98、D97 | [普通桥的终壳](overlap/collar.md)、[四角色表](overlap/stereo.md)及[终壳消元](overlap/reduce.md)在角表逐系数和位置弱星意义下给 $\lambda=0$ |
| D100 | B90、C3、[反侧近点](blocktilt/satellite.md)、D93 的三点 | [重根的正方向导数](frame/bound.md)在四分量、宽纪录整核饱和时给单圈三点至多两份 Wick 值。仍需缩小常数或加强下界 |
| D101 | D98、D99 | [八次式的三份删腿商](overlap/envelope.md)给出三个末图二荷比与单圈三点的联合判据。三比全一时容许三点达四份 Wick 值 |
| D102 | C110、C111、[分离多圈](blocktilt/anchor.md) | [两点软命中](blocktilt/receiver.md)及[分离核的反射复制](blocktilt/replicate.md)在 W、所有 $N\ge3$、$3/2<\rho<2$ 二荷纪录且 $\liminf b_R/g_R>0$ 时给 $K=2\alpha^2G^2,\ \alpha=1/\sqrt2$。因此 D91 的直连稀疏须在放大的内端有 $b_r/g_r\to0$ |
| D103 | D97 至 D99 | [分臂的第三个时间](overlap/trident.md)和直连末图新开桥二访取磁链值，三份删腿商的符号本身还不能消去稀疏性 |
| D104 | D103、[双臂矩](overlap/limb.md) | [双臂末图的真实三点](overlap/circuit.md)在四分量起恢复原图三点。三分量还有与第三次占时共同的误差 |
| D105 | D98、D99、D103、D104 | [分臂系数](overlap/fiber.md)、[末图同窗新桥](overlap/shadow.md)和[真实终端](overlap/terminaltriple.md)保留三位置修正。在[四分量](overlap/passivepair.md)可逐格消去，[一般分量](overlap/marginal.md)可平均任一处再消去 |
| D106 | C3、C110，另有 D105 的带双弱腿情形 | [反对称靠拢](overlap/antisymmetric.md)给余核的一处检验。无双弱腿时，全部分量只须将一枚磁腿靠拢同侧真二荷并控制一个混合矩 |
| D107 | C110、C114 | [双根触面](forecast/pair.md)给全分量整核饱和时一次量与两圈质量间的行列式限制。加强到全空间压缩尚要在近场下给两圈上界 |
| D108 | D100、C126、[条件卫星](blocktilt/satellite.md)、[两正两负](duplicate/square.md) | [反号倾斜的局部判别式](frame/compress.md)在四分量宽纪录、整核饱和时给三点的融合值 $H(x,y,z)/G(x-y)\to16\alpha^3 G(x-z)^2$，是两份 Wick 值 |
| D109 | C3、[条件卫星](blocktilt/satellite.md)、[两正两负](duplicate/square.md)，四分量另用[真面剂量](frame/dose.md) | [单轴条件四次式](blocktilt/last.md)在任意有限分量的整核饱和下给合点上界，结合真实剂量排除四分量饱和。另有[各色开边](blocktilt/bond.md)的预测约束 |
| D110 | D109 的四次式、B89、[单副本换基](../large-charge/oddchannel.md) | [单轴 Walsh](fock/walsh.md)在偶指标逐份保持实根性与对角二荷反射内积。W、全部有限 $N\ge3$、$3/2<\rho<2$ 宽二荷纪录上 $K\not\equiv4\alpha^2G^2$ |
| D111 | D91 的必要条件、D110 | [普通真桥小盒二访](frame/saturation.md)在 W 下去掉内端可积条件，$s,t,R$ 均为宽纪录时，定时概率及归一各阶矩均为 $b_R^2/(b_sb_t)$ 量级，可用合点根 |
| D112 | D109、D110 的换基 | [近对反射](blocktilt/offset.md)与[偏离上界的尺度](blocktilt/surplus.md)量化非饱和性。[留轴矩阵鞅](blocktilt/reservoir.md)和[恢复误差](blocktilt/obscure.md)给非零余核的限制，该分支已由 C141 排除 |
| D113 | D110 的换基、C3 | [偶磁表](fock/even.md)、[奇指标](fock/odd.md)、[双相判别式](fock/phase.md)及[内部协方差扣除](fock/subtract.md)给变换后的磁预测及二荷插入的正性约束 |
| D114 | D113 | [强平移](forecast/displace.md)及[余项不变](forecast/constant.md)允许非零余核。[两次翻转](forecast/flip.md)、[真实纵场](forecast/move.md)及[逐阶换权](forecast/ladder.md)在面窗与远点退耦时恢复远二荷预测 |
| D115 | C6、C74、[换端](replica/witness.md) | [真首达的整球](overlap/whole.md)和[正距离](overlap/distance.md)在磁谱总质量无限时将真首达点与完整可见轨迹分开。[局部擦环](overlap/localpair.md)及[合并后的无序资料](overlap/absorb.md)仍给相交费用 |
| D116 | D115、C74 | [真点辅助桥](overlap/needle.md)和[反对称判据](overlap/spectral.md)显示，至少有两种磁质量时，真首达的反对称量从未动侧靠近与先取格点重合的值不同 |
| D117 | D115、D113 的换基 | [同胞面端](frame/face.md)和[近面起窗](fock/shore.md)给整面相同格胞的首达质量上界。[有号面窗](fock/trace.md)、[整个未动侧](fock/sweep.md)及[深度分层](fock/depth.md)给首达向量在磁空间的投影上界 |
| D118 | C8、[磁极点](arrival/polemode.md)、B92 | [三份正核](duplicate/polegram.md)、[双活轴主类](duplicate/poleclass.md)和[松开端口](duplicate/unpair.md)给全分量极点上的主字符。三四分量另有[一块换份](duplicate/flip.md)的整批定向耦合 |
| D119 | [振幅格条件](../os/vector/cluster.md)、[无序对正性](discovery/gap.md) | [高偶荷投影](duplicate/harmonic.md)在 $N=2,3,4$ 有限图上按磁亏损乘对数控制全部单点 $2k$ 荷线性空间对磁 $2k$ 次幂的投影平方，$k\ge2$ |
| D120 | [磁极点](arrival/polemode.md)、[方差比较](arrival/bochner.md)、[取点](cascade/alarm.md) | [反对称颜色余量](harmonic/skew.md)及[允许不同圈重叠](harmonic/mark.md)给磁极点上的方差、删量约束 |
| D121 | C74、D115、[同侧触面](../continuity/real-wick.md) | [两刀排除横向偏移](overlap/excursion.md)证明，真首达时若可见右点恰在面上，则为可见首次越面且两种位置相同 |
| D122 | D119、[激活边](duplicate/flip.md) | [无序对中继](duplicate/relay.md)、[两点的纯四荷](duplicate/sew.md)在三四分量允许两点分开，代价随中继长度指数增长。[完整定向](duplicate/twist.md)允许保留实际合并有向流，得到共同扭转后的亏损界 |
| D123 | C111、D120 的极点、[去主模](skew/report.md) | [未接场路径](harmonic/unseen.md)、[实场方向压强差](harmonic/anisotropy.md)达到阈值后必须增长。[固定精度](harmonic/refill.md)给逆磁亏损的对数下界，要求平方谱和受控 |
| D124 | D115、D117 | [真首达各行](fock/parcel.md)、[逐路终窗](fock/register.md)、[无穷谱](fock/stratum.md)在未动侧给投影上界。[一次投影](fock/linear.md)后其余各磁阶消失 |
| D125 | D124、C111 | [给定首达前缀](fock/report.md)的末图横向磁报告恢复高斯，允许包含终窗。[贴面层](fock/aperture.md)、[给定格路的薄盒](fock/noise.md)给近平面部分误差界 |
| D126 | D115、D121 | [右端的法向关系](overlap/normal.md)、[有限总谱](overlap/creep.md)给首达近场同单位下界。[两次标记](overlap/strip.md)、[位置概率](overlap/tether.md)在无穷谱仍给含尺度损失的下界 |
| D127 | C142、[同侧一流](flux/fock.md) | [三色反对称](overlap/wedge.md)及[闭壳通量](overlap/laplacian.md)区分真近邻和先取极限再合点的面投影，闭壳式不需格点流的振幅界 |
| D128 | D125、D124 | [到面的二点](fock/boundary.md)及[高阶贴面矩](fock/forest.md)把末图报告的平方和控制推进到接触真面 |
| D129 | D124、[单首根](spur/single.md) | [当前图的二点差](fock/spike.md)在未动开侧是至多秩一的强平方和修正。[高阶磁张量](fock/lock.md)给留两根空轴等情形，[一个方向的收缩](fock/null.md)给全部颜色。[首根消失时](fock/entire.md)全色整张表恢复 Wick |
| D130 | D129、D117 | [反射能量](overlap/likelihood.md)用首达正反两向同点的条件代价把当前修正的限幅换成镜像能量 |
| D131 | D127、C142 | [两色剩余协方差](overlap/remainder.md)上的真边散度在多质量时不消失，逼出[两端加逆磁核后的发散](overlap/inverse.md) |
| D132 | C8、B105、B106、[磁极点](arrival/polemode.md) | [无横轴的辅助点](flux/cutcost.md)给可积纪录上全分量的有限图条件，跨边传递的总信息必须无界 |
| D133 | C142、[角 Gram](../xy-cft/endpoint/angle.md)、[批量交换](../xy-cft/endpoint/groups.md) | 三四分量有[两枚分离二荷](duplicate/fourspread.md)的四腿跨距下界。[按外窗亏损定实场](duplicate/charged.md)在 $\sqrt\Delta b_r\le\epsilon b_s$ 时不用 W。[任意阶中介](duplicate/layer.md)在普通磁盒和可比的尺度段上传递同号磁表 |
| D134 | D129、D125 | [一枚零方向](fock/cap.md)给当前图的全部固定阶磁张量，故[只作实场报告](fock/prior.md)也仅余二阶改权。[首根与续路](fock/front.md)在尖峰上有不同的贴面概率 |
| D135 | D130、C111 | [两侧条件律的定量界](overlap/hardy.md)及[预选子空间的一致估计](overlap/uniform.md)允许面后挑选逐渐增加的实轴磁方向。[单次翻转](overlap/ellipse.md)与[两侧各一根腿](overlap/parity.md)给首根的奇偶加权表 |
| D136 | D133、C151、[角 Gram](../xy-cft/endpoint/angle.md) | [不规则段的传递代价](duplicate/cost.md)、[共同位移](duplicate/translate.md)、[按各阶归一的弱远腿](duplicate/farword.md)、[报告的最高项](duplicate/persist.md)接[占位多项式](duplicate/slots.md)、[局部角矩阵](duplicate/neargram.md)后，三四分量在可积且向外正则的内尺度有[任意阶弱远腿与多枚真二荷](duplicate/lineage.md)的公式，无需相对响应下界。全分量另有绝对单位的[同号幂回归](duplicate/cloud.md)、[三尺度相乘](duplicate/cocycle.md)和[真单点荷](blocktilt/pairwise.md)的传递关系 |
| D137 | A30、[符号比较](../embedding/association/sandwich.md) | [给出绝对值](flux/signcell.md)后用[单色符号图](flux/signsum.md)控制整圈前三阶。[实色单项式](flux/portface.md)、[局部差分](flux/portgrad.md)、[多项式](flux/portpoly.md)给[整圈次数的预测](flux/portsum.md)及[有界直径局部函数和的下界](flux/portpatch.md)。用[每色偶次](flux/portmoment.md)后可作[分离小片](flux/portgap.md)上的[任意函数](flux/portspace.md) |
| D138 | D134、C159 | 由[活动端](fock/active.md)、[单处球谐](fock/charge.md)、[分离词](fock/packet.md)、[共同位移](fock/shifted.md)、[逐次去残余](fock/remove.md)和[各位置积分](fock/distribute.md)，首达当前图中混色分离词只在 Wick 式中多一次替边。由此得[另一桥有序标记](fock/extra.md)的一次接合公式 |
| D139 | D134、D138、[有号比较](arrival/linear.md) | [不乘续走权](overlap/persistent.md)及[所有整桥子表](overlap/vanish.md)恢复同一首根。[强场系数](overlap/background.md)、[单个真点](overlap/distant.md)、[两个真点](overlap/couple.md)给共同随机倍率。原图上[分离真点逐桥读取](overlap/separate.md)与共表律总变差趋零 |
| D140 | D137 | [二次次数](flux/porttwo.md)去掉最小间距，尚差求和。[整圈资料的剩余部分](flux/porttail.md)说明只用固定分离小片空间会丢失内盒平均的主要响应 |
| D141 | D138、D139、[交换性](fock/exchange.md) | [首达后小胞](fock/cell.md)与[裸辅助表](fock/drift.md)的一访下界经[反号直连腿](fock/residue.md)，得到[一访的精确替换](fock/contact.md)。在正首根分支扣除任意固定批裸桥，保留共同续走倍率。[五分量二访](fock/gram.md)亦有相应下界 |
| D142 | D139、[有号探针](arrival/linear.md) | [任意多枚真点](overlap/forest.md)允许保留原桥续走权。[多点消去](overlap/orthogonal.md)对裸表上的[第三点](overlap/third.md)给例外方向平方和界 |
| D143 | [逐列减速](discovery/column.md)、[向量估计](flux/stripvector.md) | [同一份逐面时钟](flux/stripprice.md)、[稀疏方向](flux/striprare.md)、[系数分档](flux/stripband.md)及[分离格柱](flux/stripcross.md)将三四分量 $\rho=1+\eta$ 的判据归到[一张薄层上](flux/stripmass.md)相对协方差的高于一次的矩，需 $\eta$ 对应该矩阶充分小 |
| D144 | D141、D134、B110 | [首根的前缀条件](axispair/prefix.md)和[横向报告](axispair/report.md)把真实两窗斜率约束带回首达前缀 |
| D145 | D141、D139、[可积纪录的二荷](blocktilt/vanish.md) | [在当前图合并](overlap/merge.md)及[前缀换端](overlap/stitch.md)把[裸表后的时间律](overlap/trace.md)确定为参考桥加一次拼接。全分量可积纪录，保留此前固定批裸桥的格点资料 |
| D146 | D145、B110 | [负平方势](overlap/tilt.md)将极点余量换为[开侧跳率](overlap/levy.md)上的逐对界，给[入口密度的指数矩](overlap/poisson.md)和[途中记忆](overlap/markov.md) |
| D147 | D141、D139 | [奇数枚磁腿](fock/cluster.md)、[磁窗穿过内盒](fock/open.md)、[有号场](fock/signed.md)及[同向比较](fock/align.md)在至少五分量给宽纪录零倍率的换端。加上[任意内势](fock/killed.md)，真桥的二点改变量仍只有一行 |
| D148 | D143 | [同向实场](flux/stripfield.md)和[双份同一时钟](flux/twinscan.md)、[远对尾部](flux/twintail.md)、[两份标记](flux/twinmark.md)把三四分量快纪录的反设传到[稀疏位](flux/twinbit.md)或[分离小盒](flux/twincell.md)的无自适应实验。可积纪录另有[单次位标号](flux/twinmargin.md)和[邻点传递](flux/twinlocal.md) |
| D149 | D147、D141 | [四枚二荷](fock/crowd.md)和[零倍率上的换端](fock/fade.md)在至少五分量宽纪录给任意旧表上的新增桥公式。用[偏离均值](fock/outlier.md)和[两条偏离](fock/quadratic.md)后，[可见律](fock/trigger.md)实际至多一条需作替换 |
| D150 | D147、D145 的记号 | [新桥上的真实标记](overlap/palm.md)及[两根活动腿](overlap/hot.md)给至少五分量正首根分支的三种接法。[保留前缀](overlap/gate.md)另列所需的局部条件 |
| D151 | D148 | [混色旋转](flux/twinedge.md)、[未来振幅](flux/twincap.md)、[远对](flux/twinfar.md)及[相对倍率](flux/twinratio.md)把三四分量快纪录反设转为大相对协方差。[后方两点](flux/twinpast.md)与[前方](flux/twinforward.md)给[零场版本](flux/twinplain.md)。[两阶段](flux/twinthin.md)和[两端挖孔](flux/twinsparse.md)给稀疏点表，[多项式平方](flux/twinpoly.md)及[决策树](flux/twintree.md)仍遗漏一次质量 |
| D152 | B114、D134 | [每条桥的一枚真实起点](axispair/hidden.md)在首根有正底时可预测续走倍率的条件均值，尚未控制给出整条路径的倍率 |
| D153 | D151、B119 | [指定多枚符号](flux/twinleaf.md)、[逐步查询](flux/twinsearch.md)、[分离点表](flux/twingrid.md)排除相应深度的决策树及其叶上定次多项式 |
| D154 | D149、D150 | [外端优化](overlap/outer.md)给杀死系数和时间余项界。[移动实标记](overlap/displace.md)和[后段补偿](overlap/compensate.md)限制首根消耗概率。另在至少五分量给[矩阵势](overlap/thermal.md)及[两层实角](overlap/layer.md)的额外核上界 |
| D155 | D154 | [任意水位](overlap/perimeter.md)在参考桥少去的开侧区域控制旧表筛选后的额外系数，并把势送至无穷，得到入口投影与迹跳率的不等式。至少五分量 |
| D156 | D150、[首达表](fock/active.md) | [回到原入点](overlap/retrace.md)在至少五分量正首根分支给同一真点起讫时开侧的一访为零 |
| D157 | D156 | [两根入点的同号排除](overlap/neutral.md)将返回一次的零读数推广到任意分离的平面荷表。至少五分量、首根有正底 |

## 尚缺的蕴含

* C317、C318 已在三四分量的真面幂次间隔有效入口排除一访集中，C336 将间隔降到对数幂，C342 在四分量正二荷比已付真实直连典型切口的避锥代价。仍须处理固定倍率或非平面入口，及此前只留下小比例的筛选。

* C283、C284 已处理三四分量正二荷比时的单臂。要接到[逐段预算](twoplane/budget.md)与[第一次过面](twoplane/cut.md)，须保留另一条臂、旧势和下一段实际未动的区域。四分量的 C302 已能在共同纪录去掉比值正底，三分量在真三荷单位下仍缺带内控制。高分量还需两块比较的替代品。

* A25 或 A26 到三、四分量可积纪录的亏损。要控制一圈真自旋或一份符号报告前缀下的联合条件矩。
* B37、B70、B71 到可积纪录。一般 $p\ge9/8$，$x=2$ 时 $p=2$。可积纪录由 $p>3/2$ 保证，在 W 下只需 $x>7/4$，三四分量由 B79 降到 $x>5/3$。B74、B75、B77 的等幂情形待排除，高分量可尝试 B78 的重抽上界或 B81、B82 的带标记比较。[无纯接触时](continuation/scales/interval.md) W 给 $p=x$，还要解决指数范围。
* B6、C15、C21、C34、C53 至 C56、C60 至 C65、C67 至 C81、C84 至 C94、B41、B44 至 B57、C99 至 C107、B69、B73、B76 到反驳 C6。需要首达后同一单位的近场正底，或者能代替此下界的真路径估计。即使有正底，还要处理有限谱总质量。
* C13 的非牛顿回归须同时满足 C20、C29、C30、C32、C39、C41、C43、C45、C46、C48、C49、C52、C57、C118、C119。任取一路给相反的有界性或消失估计，即可排除此分支，仍要处理牛顿回归。
* D111 给的是指定桥在远处小盒内的占时。对手中已读至首次触面的前缀作相同的估计仍有缺口。首达点周围的终窗依赖落点，余图还取决于整个前缀。
* D75 至 D79 到反驳 W。两条独立随机测度组成对角矩阵也能实现对称化与接触极限，仍须用逐点压缩或真桥的空间限制。
* A11、D31 至 D74 到反驳 W。全部分量的精确压力是 Wick 反设下在可积纪录上的必要条件。最终只要任一路径得到 A3 的正上极限即可。
