# 纯荷标记与双层脉冲

三维临界自由 XY 的原格探索推导，均待复核。W 指[非零全格距磁极限](../normalization.md)。取齐次场 $m=M(h)\asymp a_s,\ m\le\epsilon_0a_s$，$U=\langle z_0^2\rangle_h\asymp b_s,\ q=hms^3$。目标是在正场斜率有正下界时排除 $q\to0$。

* P1 [纯荷匹配](matching.md)把同号一荷、二荷的任意剂量化为单顶点权及匹配边权。和层与差层的端色改动给每条交替圈一个二阶矩阵乘积的迹。依赖[交点的补配](../conductance/contact.md)及[交替圈](../antibubble/cycle.md)。任意有限铁磁图。
* P2 [纵向中心化](center.md)将[横向增压](../antibubble/exponential.md)的平方和界推广至两份中心化自旋的任意双线性耦合，使用[折叠正性](../arm/axis.md)。P1 给出单迹权 $1+u(D-2)$ 的补偿压强。平方和小量条件下结论成立，包含 W 且 $q\to0$ 的情形。
* P3 [真实交点的两条交替弧](arc.md)在 W 且 $q\to0$ 时都趋于长弧，允许另一层采用重数给定后的任意独立完全匹配。依赖[同盒平方和](../conductance/block.md)和[各分支时间下尾](../conductance/branch.md)。结合 P1 得未改权图上的端色系数极限。
* P4 [铁磁竖边的同点二荷](vertical.md)在 W 且 $q\to0$ 时横向解耦，允许 $w\chi$ 在 $[0,1)$ 的任意紧区间。依赖[单层两腿](../arm/pairing.md)、[三点远端](../../large-charge/onefar.md)、[逐段撤竖边](../../dimer-hit/bulk.md)及[二荷普通腿的平方和](../conductance/excess.md)。其中两根指定横腿的平方小量还对单层任意振幅削弱成立。

## 横向二荷的行和

在 W、$q\le1$ 和上述磁化半径条件下，下列各项不需要柱曲率或共形。只对正场取周期盒极限。

* P5 [单弱端的标记交换](exchange.md)在任意余振幅下只转移一枚普通端，保留全场终点。自辅助腿留下真实终点附近时间。用[停时交换](../amplitude/damage.md)、[普通匹配](../amplitude/match.md)与[远三点](../../large-charge/onefar.md)。
* P6 [全场实色路总时间](path.md)由 P5、[总时间分数阶矩及二点损失](../conductance/duration.md)、[换端不等式](../amplitude/face.md)得任意固定阶矩。时间单位 $U/(hm)$，不同于折叠开迹的 $m/h$。
* P7 [两弱端的标记交换](pair.md)用 P5 的位置表估计和[两端转移](../../non-gaussianity/fourarm/pair.md)，保留同一真二荷、两条带标记场路及相邻普通终点三种余项。
* P8 [任意余图上的实桥时间](sparse.md)用 P5、P7 和[横向核极大值](../antibubble/maximum.md)。高磁点上的单端稀疏时间可取幂 $\alpha\in(2\Delta/3,1-D_2/3)$；低磁点的两端交换只需余项的小幂。
* P9 [两种停时的损失](damage.md)用[同根触面](../../continuity/real-wick.md#反射图和二阶球谐)、[点积差与同号荷](../../lee/energy.md)及[二点损失](../conductance/duration.md)，在根圈上暂留待证行和的平方根。
* P10 [横向二荷行和](bound.md)由 P6、P8、P9 得普通实桥的二阶总时间。再用于根圈的相邻终点项，吸收 P9 留下的小幂，得 $\Theta_h\lesssim1$。沿 $q\to0$ 场列的每个固定倍率场可重选半径使用。

P3 本身未将重复配偶的时间下界传给真实接合。P4 的局部解耦不控制单层行和。P10 给出的常数上界已足以进入[同层与跨层之差的响应检验](../surplus/response.md)，不要求先证明 $\Theta_h\to4$。

## 全格内区的非齐次场

取 $R\ge1000s$，$J=R/s$，$H_s=1/(s^3a_s)$。假定在全正边界有 $W_R\lesssim a_s$，在 $Q_{10R}$ 内所施加的非负纵场 $h\lesssim H_s$，外部任意。这里 $s$ 可以远小于 $R$。以下结果均待复核。

* P11 [内区局部输入](local.md)由[齐次场上界](../surplus/selection.md)、[各层估计](../amplitude/planar.md)及[内区归纳](../amplitude/interior.md)给出所有固定阶标签表和局部时间矩。普通核及磁矩的距离上截到 $s$，可对有限子图用全格上盖。
* P12 [二荷倾斜](tilt.md)给实纵场下非均匀剂量的指数矩及真实配偶时间指数矩。依赖[纯二荷交换](../../non-gaussianity/radiallaw/charge.md)与 P11 首节。实轴上的奇数标签表用一枚虚设腿补奇偶，已读纵横色分量的平方振幅分别按 Dirichlet 条件分割。这允许倾斜逐对撤去，且各对剂量可不同。由此接[双体窗远距平方和](../surplus/distance.md)和[内区响应](../surplus/window.md)。
* P13 [补场后的两次计时](row.md)用 P5、P6 与 P11。在内区有纵场下界 $h_0$ 和磁化下界 $c_0a_s$ 时，场端间真实单路的两次计时平均行和至多 $C c_0^{-C'} b_s^2/(h_0a_s)$。给全格补齐次场时，末段另用 P14 的纯齐次场估计 (2)，该估计仅依赖 P10 和齐次状态方程。
* P14 [均匀补场](budget.md)由 P10、P12、[横向二次式](../surplus/quadratic.md)、[近远分组](../surplus/window.md)与[局部斜率](../surplus/local.md)得全格二荷均方响应，允许总量 $O(J^{3-\delta})$，$\delta>0$ 任意。补入纯齐次场的三次幂点态上界只用于两条均直配的项。
* P15 [低于体积的总量](volume.md)取代 P14 的 $J^\epsilon$ 损失。依赖 P12 的非均匀倾斜与逐对撤去、P13、P14 以及[体窗远距比较](../surplus/distance.md)。对支撑可用 $O(J^3)$ 个边长 $s$ 的盒覆盖的 $0\le d\le h$，二荷均方根变化在 $b_s$ 单位至多为 $C(\sum d_xm_x(h)/J^3)^\eta$，$\eta>0$ 固定。没有该支撑条件时可在总量中以 $m_x(h)+a_s$ 代替 $m_x(h)$。仍须处理直接计入总量会很大的硬端。

## 分组硬端

* P16 [两组纵场的共同配偶数](route.md)用[两次定向的分色](../../large-charge/derivative.md)、[二分匹配表示](../../sector/matching.md)与删路鞅，将任意两组端点的重复配偶数方差上盖为两组间的横向贯穿量。接[局部方差检验](../surplus/local.md)，得两组纵向二荷导数乘积的界 (9)。纯有限图，待复核。

## 齐次二次场

* P17 [一次磁化的分盒熵](entropy.md)由[齐次一次场定标](../surplus/selection.md)、[逐点压强棋盘](../../lee/density.md)及坐标和对角面的反射正性得出。在纯 $\lambda\cos2\theta$ 全格自由态，若 $\lambda r^3 U_\lambda=o(1)$，则 $G_\lambda(l)\lesssim g_l$ 于 $l\le r$，同号磁二点及点积增量在每个固定倍率的 $r$ 上均为 $o(g_r)$。可按实际 $U_\lambda$ 选尺度。待复核。

* P18 [全部实色路的时间](alltime.md)用[纯二次场与混合场](../surplus/turn.md)、[硬端增压](../arm/coarse.md#从混合压强到一臂)和 P17。在任意不交 $s$ 盒族中，开路总时间和闭圈时间的二范数有联合 $p$ 次指数界，$2<p<3/D_2$。墙外大场付标准柱曲率，全域弱场无此项。一条指定路保留余图增压损失时得到任意支撑的指数恒等式，去掉损失时保留盒数代价。待复核。

## 固定格架的迹

* P19 [稠密表的平面配对](dense.md)用[局部有限窗的指数分隔](../sampling/window.md)重做[带迹应力](../separated/sensor-tensor.md)、[第一矩](../separated/sensor-flux.md)与[三扇区](../separated/sensor-cycle.md)的传递。对整球作分块 Stokes。沿同一无限格架截取各半径，配对向量几乎处处指数快收敛，平均极限为 $\operatorname{tr}T$。
* P20 [可改整胞的三形式](gaussian.md)用 P19 及[固定截断的局部稳定](../sampling/window.md#小的局部通道改动)。若不共形，在一份固定无限设计的每个充分大整半径 $l$ 上有非零平移配对，外微分及各固定阶导数在实际顶点附近可任改 $\epsilon l$ 枚整胞后仍有 $e^{-cl}$ 的二阶范数上界。给出相应的交错三余链。两页均待复核。

* P21 [移动交点](anchor.md)由 P19 的零行和及删根局部化比较平面和扇区位置。不同位置可用不交的独立参数计算，故三阶向量对于任意固定格架原点和定向，在参数均方中指数快收敛至 $\operatorname{tr}T$。P20 的非零配对可在几乎每份设计上使用。
* P22 [无限格架上的局部三形式](tail.md)由 P20 和 P21 得出。三形式和所有固定阶导数在实际报告的任意有限改动下局部一致收敛，半径误差指数小。公共平移配对可按支撑求和，仍须将沿有限改动的原函数变成只依赖相应本地报告的形式。待复核。

* P23 [同时改变局部势](perturb.md)由[即时揭露](../sampling/probe.md)的条件超鞅只计预定若干根的后代，再用标记乘积对局部势的对数导数延拓。给定实读资料，保护区内每胞后验可同时乘小局部权，分离多盒仍成立。按原资料平均，允许现场选择局部权。另得整层外沿向内的 $C|\partial|e^{-cL}$。
* P24 [全部内胞同时改值](tube.md)用 P19–P21、P23、[体窗压强](../comparison/source.md)，在 P20 的 $\epsilon l$ 个任意改值胞以外，半径 $40l$ 内每胞还可同时移动 $\delta A_i$，$A_i$ 可取一加实际高端读数及固定个副本的模长。保持外微分的指数上界和原迹配对。两页均待复核。

* P25 [四行高斯的单纯配对](simplex.md)以重心系数混合四份真实报告并补足方差，将 P20 直接变为[单纯谱隙](../sampling/simplex.md)的指数检验。若迹非零，[四活动行的算子](../sampling/replica.md)在无固定行的首次四链上直到指数多次迭代仍保留固定负幂质量。只需四行和五行的真实联合律。待复核。

* P26 [最低交错分量](hermite.md)在任意隐变量的高斯行上给出降级拉回的无维数损二阶同伦。升振幅 $c>\sqrt5$ 后，三余链只需保留在行平均给定下的三次交错 Hermite 系数。写出该系数的热卷积、散度及单纯微分的关系。联系 P25，待复核。

* P27 [四个减噪方向](control.md)用[连续演化](../sampling/analytic.md)的带权 $p$ 次能量，将四个投影方向的协方差积分系数降至任意接近 $5/6$。代价是移到受控扩散下作先验估计。P28 [三阶中心矩的体积检验](skew.md)由[实际分段伸长](../sampling/transfer.md)、[高频投影](../sampling/continuum.md)和[后验三阶矩](../isolation/third.md)得到。有限表不支付维数，完整白表上只需在一个所选幅度取得高于 $14+8\sqrt3$ 的三阶矩平方积分尾率。两页均待复核。

## 不用伸缩的双网

* P29 [两张平稳光滑窗表](rigid.md)由[无 W 的多段分隔](../twoleg/ramp.md)、[逐点预测](../multiplication/average.md)和[即时探测](../sampling/probe.md)得出。在任一磁聚点上，固定幅比两网允许独立刚性摆放及任意预定子表，保留一张完整网时条件互信息为 $O(e^{-cd/h})$。给出[刚性公式](../pairsector/rigid.md)所需的增删窗、外部真资料及固定阶总导数裁剪。待复核。

* P30 [增删一窗的热隙代价](heat.md)用 P29、[反向对数矩](../entropy/iterate.md)和[整面转移](../stress/sandwich.md)，把距根 $d$ 时的全格指数预测转为板范数 $O(e^{-c(d/h)^\gamma})$，并给裁剪误差的任意固定阶小盒自由矩。只在聚点上使用刚性恒等式。
* P31 [任意磁聚点上的三次能量界](critical.md)由 P29–P30、[镜奇幂](../oddgain/mirror.md)和[局部二阶插入](../pairsector/sensor.md)的换根式给出。按裁剪半径分层后，$\|B_s(Z^E)\|\le C s^{-3}$，任意网距的误差为 $C s^{-3}(h/s)^\epsilon$。得跨聚点缩放关系和有隙多插入连续性。两页均待复核。

* P32 [平面矩形旁的薄报告表](thin.md)由 P29、[多根逐棵计数](../multiplication/uniform.md#多个初始外点逐棵计数)得到。固定矩形的 $s$ 管内可用 $O(s^{-5})$ 枚确定光滑窗，使内 $s/8$ 管与 $3s/4$ 管外的全部真磁记录在给定实表后的平均条件总变差至多 $C e^{-c/s}$。待复核。
