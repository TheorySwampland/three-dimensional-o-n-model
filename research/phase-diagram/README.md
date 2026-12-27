# 相图研究进展

问题和精确定义见[入口](ENTRY.md)。已形式化的起点和原单元研究稿见[输入](input/README.md)。以下新增结果均为数学研究稿，待复核。**XY 已有[阈值重合的证明候选](work/scalar/threshold.md)，待复核。** $N\ge3$ 的阈值重合及无重入、所有分量数的任意临界 Gibbs 态唯一性仍待解决。
[结果清单](RESULT.md)按直接依赖排列各项推导。[本轮交接](HANDOFF.md)按主目标列出最短的未证步骤。固定分量数的直接尝试可先看[三维 XY 的稀疏匹配判据](work/fidelity/matching.md)和[一般分量数的真实温度导数](work/disorder/seam.md)。

**可和温区的任意边界。** 研究稿[周期磁化率有限时的唯一性](work/response/summable.md)给出任意固定有限 $N$、$\beta\notin\mathcal D_N$ 时的 Gibbs 唯一性，任意外自旋下的实际符号单臂一致指数衰减。[整个内盒](work/response/interior.md)的全变差与相对熵均一致指数小。[正场与有效尺度](work/response/reach.md)将任意边界唯一性也扩展到齐次非零场。[转动已达簇](work/sign/revolve.md)在有空轴且场沿另一轴的分量至少为 $h>0$ 时，给出任意外界的单臂和内盒全变差界 $C e^{-chR}$，起始半径为 $C h^{-1}\log(2/h)$，这里 $h\le1$。[单臂](work/sign/annulus.md)和[固定窗最坏全变差](work/sign/sharp.md)具有横向轴质量给出的精确指数率。证明先用[横向二点的平方根差](work/sign/julia.md)，再按[接到外界的壳点数](work/response/animal.md)处理异号冲突。$\beta_c$ 处磁化率发散，仍须处理临界长臂。

## 磁化率与有序

[收缩单点势段](work/enhancement/stair.md)的定量路线已有[场尺度](work/enhancement/oath.md)、[小接线](work/enhancement/narrows.md)、[真报告分隔](work/enhancement/oriel.md)及[固定开角输运](work/enhancement/sluice.md)。仍缺所有聚点共同的两端共形实现和增长支撑下的峰值反证，未得到伸展指数型的磁化下界。

[外腿各一次预测](work/screen/pair.md)和[差分任意矩](work/screen/filter.md)把一访超额的余图检验降到两枚一阶绝对预测。[冻结符号行分散](work/screen/spread.md)及[弱报告漂移](work/screen/dose.md)是两个尚缺证明的充分条件。

[普通桥的全部时间矩](work/targetclock/sequence.md)在[齐次周期](work/targetclock/volume.md)及[单强轴](work/approach/solo.md)不付体积。[真实改键](work/targetclock/operator.md)把四分量的两个温差窗口以次幂损失带到三分量。[被动场几何平均宽度](work/approach/geometric.md)在 $N=3,4$ 的整个零磁化集给出[相界下幂](work/approach/gatepower.md)。[强块加场](work/approach/align.md)另给[磁化上幂](work/approach/nearzero.md)。

[三访分档](work/targetclock/ramsey.md)用同一桥上的取样替代三分量缺失的[实号单调](work/approach/scalar.md)，只需两根最强空轴。[实际键的双向窗口](work/approach/sandwich.md)在三、四分量的可和侧给 $S L_*\gtrsim\operatorname{dist}^{-2}$，其中 $L_*$ 是真桥平均步数。[有场位移](work/approach/budget.md)另保留两个标记间的体积。

在同一收缩段反设下，[两种相对幂](work/enhancement/turn.md)和[齐次场两荷分解](work/enhancement/loft.md)已移到有限尺度。后续[加权斜率](work/enhancement/sandbar.md)允许普通与二荷的单点端因子没有统一高矩。

尝试将 H743 定量化时，[收缩段反设](work/enhancement/stair.md)是从活动发散点增键 $q$ 后的磁化可以比每个固定的 $\exp(-q^{-A})$ 都小。已取得[方向混合误差](work/enhancement/mist.md)、[两个绝对幂](work/enhancement/mantle.md)和[有限尺度的自由盒放大](work/enhancement/lantern.md)。[反对称角 Gram](work/enhancement/stride.md)给出了增大中性窗的工具。

三、四分量在首次发散点的足够小邻域，以 $S=M_0/h$、$m=\Theta(u)S$ 和参考平均步数 $L_*$，[真实正场宽度](work/approach/splitwidth.md)至少为 $c\min\{u,\log(2+m/L_*)/m\}$。三分量先把两根强轴的差额并到一根轴上，使用[一根最强轴的路长](work/approach/strong.md)。

**三、四分量在任意固定被动场的[活动相界](work/screen/graph.md)有统一的研究证明候选。** 固定 $\kappa>0,\ u,h\ge0$，在 $\gamma\ge\kappa$ 上，活动周期磁化率发散当且仅当 $\gamma\ge A_h(\kappa,u)$，而 $\gamma>A_h$ 即有活动自发磁化。任一发散点还可只增单点势、只减被动键或只减正被动场，任意小余量即有序。等强端的磁化单独读取。这个结论使用[带场的整轨反证](work/screen/orbit.md)，尚未判定活动、被动键同时等量增加时的方向。

有被动场时，[片状已钉背景的换缝](work/screen/seam.md)只付棱长和次线性热余量，[两次接线间的半径表](work/screen/wire.md)给小接线比平方根更快的幂。[整球预测](work/screen/predict.md)和[条件信息](work/screen/report.md)保留全部真坐标，后者把辅助高斯报告限制在活动平面。

在固定正被动场的单点势开段反设下，[三分组行列式](work/screen/minor.md)保留一项表协方差，利用远侧两枚磁窗的集中恢复所需的一次尺度比。[两种相对幂](work/screen/base.md)和[真实齐次场定标](work/screen/scale.md)由此给出 H965–H970 的原表前提。

[多圈穿越](work/screen/crossing.md)在固定半径下把每一圈的幂小量相乘，从而[正被动场屏蔽](work/screen/ring.md)不需要改变被钉的正交轴。结合[带场的被动层截断](work/screen/gap.md)，给出[两向熵、四种交比和同阶热迹](work/screen/density.md)的条件传递。

向正被动场推广 H743 时，[四种硬端交比](work/screen/exchange.md)可由两束活动场的真实转角统一上盖。给两组都加很强的被动场，再在原位置钉活动方向，恰好得到四个同号费用的和。[真实环带](work/screen/period.md)和[三组转角集中](work/screen/threshold.md)以原表的角环和单点估计为输入。

三、四分量上的[间隔代价](work/approach/loss.md)和[真端点限制](work/approach/reach.md)把开路二阶矩的损失收窄。若远超二荷包络所给单位的长尾仍占据一阶矩的固定比例，[按续路改权](work/approach/age.md)后必须有正比例落在终点邻居行和异常大的前缀上。已有[诱导图反例](work/approach/comb.md)排除逐历史的简单二点比较。

三、四分量在各向同性发散集合上有统一的[正场宽度上界](work/stream/quartic.md) $Q_h\le C h^{1/4}\log^{3/4}(e/h)$。对活动有序和周期发散两种相界都成立，允许各向同性发散集合有孤立点。用[未读内盒的同路权](work/stream/weak.md)把任意活动角词的被动场响应换作易面势响应。

**三、四分量的两键相界已有[全段统一斜率界](work/stream/graph.md)。** 四分量在[有序抽取半径](work/stream/inward.md)时把被测角词附近的内盒留到最后，弱轴换色使预读的总费用只随场与强弱差中较大者的倒数多项式增长。接[等强实验](work/stream/full.md)后，任意活动角词对弱块普通键的总响应绝对值与单点势响应同阶。被动减键和单点易面之间的磁化比较没有余项。主问题仍须比较斜率和一。

**前一步的四分量反向比较有[双重指数的范围](work/stream/surplus.md)。** 用[同一角图上先求行和](work/stream/row.md)和[有限搜索](work/stream/brief.md)，在 $\delta=\gamma-\kappa+u$、$\ell=1+\log(\min(V,1/h))$ 且 $\delta(1+\log\ell)^B\le1$ 时，活动点积对两块键的响应绝对值都和单点势响应同阶。[正场相界](work/stream/stroke.md)满足相同局部条件时斜率不损对数。各向同性基点减被动键 $s$ 后的磁化至多为加 $Cs$ 单点易面后的磁化加 $K\exp[-\exp(c s^{-\eta})]$。尚未判定两块响应相减的符号。

[固定投影后的纵向符号](work/approach/screen.md)给出跨边界的逐记录多项式放大界。[球谐串联](work/manyaxis/heatcount.md)另有超几何次数公式，[弱并联](work/manyaxis/harmonicjoin.md)可在任意球谐起始次数上保留热核幂界。

三、四分量在有限各向同性图上已有[整星逐色比较](work/enhancement/peel.md)及[纵向多项式版](work/enhancement/powers.md)，只用被测点的度数和总作用上界。[多处改动](work/enhancement/sleeve.md)可作相对比较，另有[任意多个远隔树的奇偶估计](work/enhancement/frond.md)。四分量的[完整边缘](work/rim/marginal.md)允许任意有界测试及任意高次外腿。这些估计控制热导数的绝对值，未给各向同性升键的正下界。

[三个非负窗的反例](work/coneprobe/three.md)排除在两根最强空轴上补形式轴后直接使用三角形的整函数稳定性。可以只检验三份窗的同一复参数，窗在每一点可以任意接近同比例。原来的真实三空轴结论保留。

[四个未来零方向](work/coneprobe/cross.md)的形式轴稳定性在定长图上也不成立，反例可置于[非齐次三维最近邻易面图](work/coneprobe/square.md)。三个方向见 H919。

H916 的[正定反例](work/coneprobe/polygon.md)已经排除 H856 中任意实表的全槽稳定性。四个正多边形组的低阶效应趋于[只留简单开路](work/coneprobe/empty.md)，高阶尾由一次固定截断消去。同点共享源时另见 H917，三个给定光锥方向见 H919，真正的球面三路不等式仍须单独判断。

四分量的[钉绝对纵坐标](work/rim/pin.md)给出本点场导数的真实二阶响应界。[已走臂](work/approach/cleared.md)之外要压的是带宏观外腿的两项超额。圆周删路若只用[剥后次数](work/enhancement/pinwheel.md)，即使在有界度的真边例子上也会有指数损失。另有[球面热时间的升维匹配](work/manyaxis/heatslot.md)和[双副本的奇重链](work/manyaxis/oddbridge.md)。

[十点图](work/coneprobe/mesh.md)给出放开正半定后的形式轴反例。删去一个位置还剩一圈就可能出现反号。正定版本另见 H916。

两根强空轴的开路步数已有[无体积项二阶矩](work/approach/extent.md)，代价比目标多 $S^\epsilon$，纯圆周可用[先删端臂](work/approach/remainder.md)。[形式轴稳定性](work/coneprobe/branch.md)对删一处可断开所有圈的二分块成立，一般槽图的反例见 H916。[零场圆周偶矩条件](work/turn/ladder.md)的部分情形见 H900–H904。

**三、四分量实际格点，齐次场方向**的[真边与单点二荷响应](work/turn/bond.md)已经得到无损双向比较，四分量在各向同性线成立。做法是[遇到近场时标出一枚腿](work/turn/tag.md)，再在两块分别查高次数。不需要 H886 的一般图条件。温度导数仍取绝对值。

圆周实场方向的[两枚同号荷合并](work/turn/sine.md)给出了固定半径的显式常数，平均后在[真实半径表](work/turn/frozen.md)下不再要求半径有正底。四分量仍有半径协方差，也可只检验[一束场的零场偶矩条件](work/turn/ladder.md)。场路二次矩另见[二阶子式的响应](work/approach/wedge.md)。

稀疏与弱精度观测可用[两份同支集](work/manyaxis/overlapaxis.md)、[删低阶](work/manyaxis/overlaprank.md)。$N\ge4$ 时零磁化原态下，删一次给任意 $\gamma<0.4851393\ldots$，删至二次给 $\gamma=1/2$。另有[固定窗同时反号后的方向熵](work/manyaxis/windowaxis.md)。自由盒异常的两种测量入口见[高斯截面漏一轴](work/rim/blind.md)及[块角重采样](work/rim/plane.md)。

三分量可将同向场的整星估计改用[实际的二阶矩变化](work/turn/mono.md)，允许从非零低场升起，去掉 H810 中的精度损失。两键符号另有[校正后的钉根读数](work/enhancement/pivot.md)及[正交两端的一阶费用](work/enhancement/nib.md)，后者还须处理中心化。

H859–H860 对三、四分量[同向场下的半径与整颗星](work/turn/pin.md)给出无截断的一访界，允许同时钉住任意多点。H856–H858 将三路转到[额外空间轴的补槽条件](work/coneprobe/rank.md)，秩二情形已得符号。

H853–H855 用[一根空轴的条件预测](work/turn/clock.md)控制只有两根强空轴时的三条指定路。在异常狭窄的实场相界旁，给活动路按时间乘权必须对[低精度报告](work/turn/length.md)有可测影响。

H838–H842 给出[热臂极值的一致条件](work/enhancement/brake.md)和四分量径向方程的[反号例](work/enhancement/forked.md)。H843–H849 将完整自旋、无向轴的[稀疏抽取](work/manyaxis/axispressure.md)推进到任意改权的熵收缩。自由定心异常另需[弱精度中带](work/rim/sieve.md)在补读幂次多个位置后仍有足量未解释信息。

H830–H837 以[一根强轴的记录矩阵](work/turn/slot.md)和[随机点增场](work/turn/sprinkle.md)给出全分量的[活动场撤去幂次](work/turn/power.md)。零被动场时在各向同性点和整个易面一致，任意间距的[定向态全变差](work/turn/array.md)只乘点数。

H821–H826 把[真实两块的条件律](work/manyaxis/characteristic.md)放在可逆单调轨线上，扩展[原表带易轴的角荷](work/manyaxis/direct.md)。H827–H829 对自由定心给出[两端分别须有高费用返回开迹](work/rim/side.md)的条件，只在高次数时计入两臂的近邻接触。

H813–H820 的[纯热时间归约](work/enhancement/coil.md)保留底图的回路数。三、四分量另有[电阻补偿后的极大图](work/enhancement/shunt.md)，在每条标记热臂上都能读到另一点积的严格负热导数。

H807–H812 在假设的退序端点给出[按定向二荷选取的温差](work/approach/scale.md)。三、四分量的单点及真边二荷在这段距离上均保持相对值，实场路的[熵费用](work/approach/far.md)允许横向行和无穷。

H800–H806 对任意有限 $N\ge3$，用[同一张条件圆周图](work/track/step.md)得到严格易面上的对数撤场速度，包括任意被动实场。活动转角平均后有[中性多点密度的幂次估计](work/track/neutral.md)，再以[稀疏远窗选择方向](work/track/choose.md)，得到完整自旋的全变差界。

H790–H797 把固定容差的[对数半径超额](work/manyaxis/early.md)推进到 $n^{7/9+o(1)}$，另给出[非线性投影的像稠密性](work/manyaxis/nonlinear.md)。H798–H799 对临界 XY 异态的必要条件用[同时选出的磁窗](work/rim/window.md)表述，共同连续统在每个开邻域都有超一次维数。

H783–H789 把弱轴实场下的窄相界条件细化到[两端的二荷包络](work/approach/double.md)、[一步切口的端点窗](work/approach/window.md)和[强轴分离方向](work/approach/direction.md)。这些检验仍允许在趋于退序时出现异常偏置。

H777–H782 给出[共同变温的方差](work/track/shared.md)及[固定活动键时的场比较](work/track/slant.md)。三、四分量在有序背景也有[严格易面撤场幂模量](work/track/rate.md)，零被动场时一致到各向同性。对[完整自旋的定向态](work/track/array.md)，任意稀疏点阵只付点数一次方。

H770–H776 给出两种检验两键正关联的有限极小图。三、四分量按回路数取极小，[标记所接的边只可能是纯热段](work/enhancement/rind.md)。按[最少高斯标记](work/inequality/pole.md)取极小适用于全分量，所有点的邻居中都须有严格正费用的非边。还未排除这两类图。

H755–H767 在任意有限分量数下给出[逐次读取整根自旋](work/manyaxis/successive.md)及[仅隐一轴时的整点输运](work/manyaxis/hamming.md)。H768–H769 对任意临界边界给出[更高的单色接线必要分位数](work/rim/budget.md)和[共享的跨环连续统](work/rim/family.md)，目前限于 XY。

H744–H750 在有序点附近同时保留场路的步数、端点和[布朗占用极限](work/approach/wave.md)，并以[两枚局部二荷](work/approach/rotate.md)控制长度矩。对角线上的真实热导数可由[钉根恒等式](work/approach/cavity.md)或[等温局部作用](work/enhancement/tide.md)继续。

**三、四分量沿固定被动键的活动方向已有完整阈值证明候选。** [H743](work/track/boundary.md) 对任意 $\gamma\ge\kappa>0,\ u\ge0$ 给出临界图 $A(\kappa,u)$。活动磁化率发散恰在 $\gamma\ge A$，严格大于 $A$ 时一定有序，$A>\kappa$ 时起点磁化为零。各向同性最近邻问题还须控制 $\kappa$ 随 $\gamma$ 一同移动的效应。

**严格易面下的分类及连续性对所有有限 $N\ge3$ 有研究证明候选。** H741 借[投影梯度的额外正项](work/track/cost.md)在活动零场确定整个被动联合律，再用平稳条件角分类，见 [H742](work/track/phase.md)。这是平移不变态结论。H739–H740 还给出[单周期可和检验及任意边界](work/track/all.md)。

四分量单点势证明中，原先用于负矩的被动边导数不能直接换成单点导数。H735–H738 通过[保留长连接](work/track/latch.md)和[共同平移步列](work/track/bypass.md)补齐了[下降事件的估计](work/track/reserve.md)，已改入 H733。

**四分量的右孤立点限制可撤。** H733–H734 通过[单点势积分](work/track/site.md)重新建立假想带输入。对三、四分量，周期发散分别等价于任意活动增键有序、任意单点易面有序和任意被动减键有序，见[四种表述](work/track/interval.md)。仍需研究各向同性方向。

**三、四分量的易面判据已有研究证明候选，待复核。** [H732](work/track/plane.md) 把 $\beta\in\mathcal D_N$ 等价为保持活动平面不变、任意弱减键其余分量即有序。H728–H731 已补齐 R、S，H702 取得整轨两端共形，合 H686 排除真实无序减量带。这仍没有给各向同性升温方向的阈值重合或排除重入。

H716–H727 给出[平面交叉抵消](work/manyaxis/cancel.md)和[实际擦除差分](work/manyaxis/difference.md)。小阈值标记或独立稀疏投影有[一致单点谱隙](work/manyaxis/gaussianrow.md)。读完整自旋时，另有[任意稀疏设计](work/manyaxis/information.md)及[独立抽样](work/manyaxis/batch.md)的熵收缩。

H703–H715 研究被动实场 $h$ 下的活动临界线。已在各向同性**有序点**取得[精确临界斜率](work/approach/slope.md)和[单点易面交换率](work/approach/site.md)。[真实场路的相对熵](work/approach/entropy.md)给扩散尺度紧性。在各向同性零磁化端还可用[统一红外消失](work/stream/slide.md)与[有限环面的能量层](work/approach/coarea.md)。

H698–H702 从[逐尺度熵界](work/flat/budget.md)及[曲边信息](work/flat/joint.md)接到[光面与抛物线](work/track/light.md)。若再有[有限臂、条带输入 R](work/track/arm.md)与[固定角输运 S](work/track/limit.md)，则每条活动磁轨道在两端只能聚到共形点，与 H686 的假想带后果冲突。

H687–H697 在三、四分量假想带的好参数上，把[预读后的条件信息](work/flat/cmi.md)、[真实白报告](work/flat/white.md)和[真量子面分离](work/flat/guard.md)传到[磁标签与有限孔](work/flat/label.md)。所得[物理局域网](work/flat/rotation.md)保留全部自旋的量子读数，只在活动磁子空间识别磁场。

H680–H686 将[两端共形条件 (T)](work/enhancement/estuary.md)接到真实球面模型。三、四分量假想带中的峰值内段用[磁差分](work/enhancement/rudder.md)，外段用[低能带](work/enhancement/hull.md)及[远端作用](work/enhancement/berth.md)。若整轨两端都只能聚到共形点，便与[两个独立副本的同步正核](work/enhancement/duet.md)冲突。

H676–H679 给假想带一条不要求标量原函数局域化的判据。先用[有宽度的应力窗](work/track/packet.md)证明[迹与共形性的等价](work/track/trace.md)，再用[迹的时间导数](work/track/axis.md)作四次权的解析试验。所需物理网输入包括实际角上界。

H669–H675 在三、四分量[假想带](work/passage/scale.md)的活动磁聚点上，先由[给定原表的双网](work/enhancement/wave.md)和[二阶速度修正](work/flat/shear.md)取得相对局域守恒张量。在另加共形的聚点上，单网足以识别[首标量](work/flat/first.md)，其能量严格低于三。此处未用全部聚点共形。

H662–H668 从[同一块活动端板](work/track/thermal.md)给周期压强与热迹。三、四分量假想无序带内，量子记录保留全部球面坐标，[单位速度](work/track/plate.md)和[正距信息](work/track/rank.md)已接到原单元的物理网路线。各结论为研究推导，尚依赖所引原稿。

另在一般有限图上，[四轴重采](work/manyaxis/observer.md)对任意平方可积函数没有统一谱隙。补对角后的谱顶可取到 $N+\epsilon$，而[谱顶至多 $N$](work/manyaxis/ceiling.md)则有统一下界。坏图上的[单调半径测试](work/manyaxis/reveal.md)仍有余量，故此反例未否定实际单调信号路线。

[四分量](work/stream/transfer.md)与[三分量](work/stream/axis.md)的实际活动平面现可传递固定温差。若 $M(\beta,\beta-q_*,0)=0$，则充分小的固定 $s>0$ 有 $M(\beta+s,\beta,0)=m_*(\beta+s)=0$，不要求 $\beta$ 在发散区。核心是将有序插入的真活动键响应压在[半径响应与原二点](work/stream/step.md)内，不再损失对数。这条方向比较还不能从各向同性开区间无序得到正减量无序。

[真实单镜传递](work/relay/mirror.md)在三、四分量的假想无序带内也有了研究证明。先用半径表熵界控制[被动钉扎的联合密度](work/relay/price.md)，再从一批套环中选一对壁。真实全自旋的[远端预测](work/relay/strong.md)及[有限矩位置差分](work/relay/power.md)可用于低于体积幂的中性记录。传递式对有界插入保留任意多项式余项。

在[零场表的有序耦合](work/shield/radial.md)上，整座内盒的两向相对熵已趋零。[定表角图的强预测](work/enhancement/sand.md)给任意磁聚点两侧共同的面芽，真实全自旋在磁柱上的投影也收敛。在[被动硬壁的环内](work/enhancement/islet.md)可改用确定的有限磁分箱，不要求环上的极限磁律与原磁聚点相同。

[一层缓慢增强的真实小场](work/shield/ring.md)已可在假想带内把同向强、弱两种外端的差同时压到任意负幂。只在被动外界的有限盒积分场响应，得到[撤场后的中心差](work/shield/volume.md)。几乎每个好参数上，半径平方和任一固定局部中性词在两种极端的期望差为 $O(R^{-3}\log^C R)$。这一步无需先证明单镜传递。

在同一假想无序带下，[真实活动小接线](work/passage/wire.md)从半径 $s$ 到 $R$ 的曲率至多 $C(s/R)^{1/2+\epsilon}$，可传回原温并带任意被动正场。处理多处硬端先要[给定厚层投影后切断被动角](work/passage/belt.md)。在原温仅有发散时，[整壳串联](work/passage/chain.md)已经给出环带曲率的一致正下界。

在三、四分量[假想的无序带](work/passage/scale.md)内，[按横向行上盖反复删点](work/rowfield/weight.md)已给出所需的一次和。带内几乎每个减量上真实齐次小场满足 $h m s^3\asymp1$，冻结角图的环带和标准柱曲率有界。对每个更小减量直到原温，**真实**活动硬端的环带曲率有界。带内好参数的真实全同向一臂还与零场二点平方根同阶。前提含 $\beta\in\mathcal D_N$ 及某个正减量上仍无序，尚未排除此带。

高分量四轴重采方面，[秩至多四](work/manyaxis/gram.md)或[弱底图加任意强度非负秩一项](work/manyaxis/background.md)均给出全函数一致谱隙。按真实五分量做逐层均场极限时，[全部确定矩阵](work/manyaxis/matrix.md)的二阶判据都有余量，不能由确定矩阵直接推断按可见列改变的 Hessian。

三分量已[取得同样的相对幂及二荷定标](work/loading/ratio.md)。对三、四分量的真实齐次场，[高密度点集上的横向二荷一次和](work/distant/criterion.md)足以给[磁化的自然尺度](work/enhancement/keel.md)。新用到[平方和权的二荷指数矩](work/distant/weight.md)，使远处异常点比例按二荷比的四次幂下降。

在四分量真减键无序带的好参数上，已得[二荷严格相对幂](work/enhancement/valve.md)和[有场磁词的逐端分解](work/enhancement/pier.md)。沿用零场的两种随机系数。按实际磁化选格距 $s$，可知二荷均值与 $b_s$ 同阶。[齐次场到标准柱](work/enhancement/beam.md)还需要 $h m s^3$ 的统一正底。

[真实场和只动圆周的场斜率](work/passage/slope.md)给出三、四分量的强比较。若减弱被动块后仍无序，几乎每个内点上，磁化和二荷均值的任意固定阶对数场微分，分别在真图、零场表和真场表上只动圆周时计算，彼此只差相应均值乘一个严格小幂。此处对数场微分是对 $\log h$ 作微分。

若 XY 在 $\beta_\chi$ 有非参考纯态，[每根方向的实际开路](work/boundarylift/ray.md)必须同时在每个多项式尺度环内有至少 $c(\log r)^{3/2}$ 条顶点不交路。另在全格自由参考中，[双流预删点](work/boundarylift/sparse.md)可按点对的磁关联总和收费。

[真实右邻上盖](work/upgrade/double.md)已加强到 $\exp[-\exp(c b^{-\epsilon})]$。假设只需要三、四分量减小被动键后仍零磁化，$b$ 为正的逆温增量。四分量的[局部次数大偏差判据](work/upgrade/cell.md)若能成立才给固定温差。

三、四分量有[冻结曲率到真实曲率的传递](work/passage/relay.md)。在某个正减量的原始无场表上，若条件圆周的固定比例环带曲率依概率紧，则每个较小减量包括原温的真实环带曲率一致有界。这个传递不预设无序。另在有限图上，[被动齐向分隔](work/passage/cut.md)给活动记录的单向密度比较，代价指数是两组活动硬端曲率的平方。

四分量若有[真实减键无序带](work/enhancement/interior.md)，几乎每个内点的磁二点满足[全部相对幂](work/enhancement/board.md) $(R/s)^{1+\epsilon}\lesssim g_s/g_R\lesssim(R/s)^{3/2-\epsilon}$。普通磁场的每个缩放聚点均非高斯，且[两任意弱端命中界](work/enhancement/harbor.md)在大概率的同一张半径表上成立。这里保留了被动块的真实配分。

在减弱互补块仍无序的假设下，三、四分量右邻的真实磁化和冻结圆周磁化现都受到[强于任意固定逆幂指数的上界](work/upgrade/scale.md)。条件中不需要原温度磁化率发散，仍没有与小场无关的固定温差。

对四分量起的稀疏周期诱导图，[重入检验](work/folded/reentry.md)可以预先固定任意充分大的逆温度，且温差任意小。若一般有限图的两键协方差有负例，则每个指定的小温差都可产生一张这样的重入图。尚不知道两键是否有物理负例；不能直接应用于实心格。

三、四分量真实减键无序带的每个正减量处，现在都有[磁二点的双侧严格幂](work/loading/height.md)。逐表冻结场和真实场的磁化指数都有严格五分之一、三分之一余量。

四分量假设真实减键无序带存在，任一正减量处已有[严格慢于三半幂的二点下界](work/enhancement/ceiling.md)。原点起算的严格下幂与两处任意格距间的相对下幂仍有差别。

[固定低温的诱导子图模拟](work/folded/model.md)已把一般图上的单列反例放入三维。$d\ge4$，固定任意足够大的边强 $B$ 后，允许读非负块平均，就能逼近任意给定有限铁磁球面图。特别是对 $d=4$ 条件图的任意实对称测试，连三维逐表的有限上界也不能统一成立。未降到临界附近，未控制坏表在整体估计中的权重。

四维单列反例的移动范围已有[固定最大度和强度的版本](work/manyaxis/degree.md)，另在一般图上可将测试限为[实际匹配的无权 Laplace 阵](work/manyaxis/match.md)。这两项限制分别使用。

[逐层均场反例](work/manyaxis/hierarchy.md)排除了 H371 在所有有限图和所有有号矩阵上的统一证明。条件维数 $d=2,3,4$ 时单列比值无界，$d=5,\ldots,9$ 时也有 $V>3W$。原格点及先在可见轴上平均的版本仍需分别处理。

三、四分量中，活动星的第一次数矩可用[周边两步点积](work/upgrade/moment.md)表示。卷积有界的核已能[传递固定温差](work/upgrade/tail.md)，最近邻尚缺[特定的零场混合四阶估计](work/upgrade/curvature.md)。

四分量减键带的[单表有序时间](work/enhancement/refund.md)和[锥内长段](work/enhancement/prism.md)已可用于磁场高斯的典型经验根。仍需跨过非高斯的历史段。

普通指数图在固定拓扑、各边强度比有界且充分大时，[全部球谐关于球面谱的对数严格凸](work/extremal/strong.md)。中等次数读非线性电势，大次数由[平滑选路](work/extremal/second.md)直接控制相邻二阶差。

短时间球谐比较已从并联推进到[任意固定有限图](work/extremal/frozen.md)，只需各边时间比一致有界，$d\ge3$。两端有多条简单路时每个相邻次数均有严格余量。首项由图上电势区间的正交补量化，任意次数的估计还允许在更大图的串并外接下做替换。

球面热核的精确球谐比较现覆盖[任意固定条数的短时间并联](work/extremal/short.md)，允许时间比无界，并可嵌入串并外接。主要修正由 $\log(w/\sinh w)$ 对 $w^2$ 的严格凸性给出，误差沿全部次数统一。

五分量起，给定互补块到访数后有[两平面的凸序比较](work/manyaxis/balance.md)和[条件改权的体积输运](work/manyaxis/pressure.md)。若每条边已细分为足够多段且单步强度有界，[有号单列判据](work/manyaxis/wire.md)不需限制底图回路数。

四分量真实减键无序带内，普通增长历史处可读[任意弱桥的分格时间和停后自选集](work/enhancement/mass.md)。在磁场高斯的典型经验根上，[真实的二荷磁链](work/enhancement/spine.md)给出所有含磁腿的联合累积量。

在假设真实减弱互补块后仍无序的三、四分量发散点，现均有[严格优于一次的磁衰减](work/loading/window.md)和[随小场移动活动耦合的严格场幂](work/loading/field.md)。保留任意正的减量后，几乎每张真实表的冻结圆周磁化还有三次倒数在零场附近可积。三分量的[被动符号](work/loading/bridge.md)在任意固定正减量处逐表有指数边界估计。

三分量在发散点若减弱一根轴仍无活动有序，现有[同强度冻结后的逐端分解](work/loading/moment.md)和[两个壳和](work/loading/range.md)。即使相邻两点也用五条分离绕路，整次逆边权发散不影响结论。

[同一磁化上盖也覆盖三分量](work/loading/plane.md)，这时被动块是一根实轴，球内只需[补全符号的奇偶](work/loading/sign.md)。三、四分量都可在零场原始表上冻结后读圆周磁化。三分量冻结符号已有的幂下界用的是另一份投影。

四分量 H306 温带内，H448–H450 把[同号点裂及最高次消失](work/enhancement/top.md)带到真实平稳表的有限历史常数部分。非高斯样本可由二荷对数包络的一个正增量识别。另有[多点同号团](work/enhancement/bundle.md)在条件角图上的[全部正矩](work/enhancement/tangle.md)。

五分量起，四轴重采只须给定[互补圈的普通访问数](work/manyaxis/counts.md)便仍有反向格条件。这让[不带停留时间的单圈方差检验](work/manyaxis/discrete.md)和自由盒的访问数问题使用同一类记录。

自由柱中的无色表还可只留[删留后的整数访问数](work/centerlift/erase.md)。对实际输入，依次自选点位时的[相对熵费用](work/centerlift/repair.md)至多为常数乘平均读取点数。因此若定心失败，保留正比例判别熵至少需平均读取 $L\log L$ 阶的位置。

H434–H438 的[任意扣量表](work/relink/chess.md)有严格棋盘界。对单路的[真实终时得分](work/relink/arrival.md)，三分量在零磁化集附近的原点访问项严格有利，未访问项还须比较。另有[同点的精确平方和](work/relink/self.md)，将退序的必要发散压到非对角项。

假设可严格削弱另一平面而仍无序，四分量[实际升温的磁化上盖](work/loading/slope.md)可提高至 $\exp(-c b^{-p})$，$b$ 是增加的逆温，$1<p<3/2$ 任取。新步骤是[在变大球内重排角荷](work/loading/replace.md)并让[次数在多层上传播](work/loading/shell.md)，从而把单点代价的对数幂降到任意大于 $2/3$。

在假设 H306 的四分量真实无序带中，[普通磁化率增长历史](work/enhancement/history.md)给出二荷历史及[所有朝向的比较](work/enhancement/azimuth.md)。磁高斯极限可用[有号报告](work/enhancement/filter.md)和[二荷秩一](work/enhancement/refocus.md)，非高斯极限则由[同表两桥](work/enhancement/suture.md)迫使二荷平方乘体积不小于任意负幂。这些结论要求相应历史及好参数，尚未排除该温带。

自由盒定心的五至七分量缺口可用[短自由柱的正交转移](work/centerlift/channel.md)检验。给定全部无色配对后，[相对熵的收缩系数](work/centerlift/shape.md)至多为 $(N-4)/4$，与重访次数和图的大小无关。还需排除实际输入的熵集中在无色形状上。

一般分量的四轴重采有[连续薄化判据](work/manyaxis/flow.md) H404。由[停留时间的方差界](work/manyaxis/sieve.md)可只查无色圈的形状。另由[条件集中的重标](work/manyaxis/paint.md)可在原周期上改动少量长圈，甚至[插入开放路径](work/manyaxis/mark.md)。

有序退去方向，H396–H398 将[两点的时间密度](work/relink/sequence.md)落实在一条路上，按原点的[离散曲率](work/relink/curvature.md)能恢复多插一条腿时的严格正项。角积分的[空间一阶贡献](work/relink/linear.md)可定号，且有[比热下界](work/relink/plane.md)，余项仍有待处理。全分量 $N\ge3$ 另有任意[横向窗和容量的温度模](work/relink/window.md)及[任意阶空间差分和谱估计](work/relink/weight.md)。

普通指数图在[每点入射耦合之和充分小](work/extremal/weak.md)时有同一比较，无需限制回路数。这由[两种路径熵](work/extremal/route.md)给出。定图任意正耦合还有 $-\log h_n=\ell n\log n+O(n)$，相邻根比较的对数余量 $U_n=\ell\log n+O(1)$，$\ell$ 是最少边数。

对三分量起的热核图，[回路数固定而各边充分长](work/extremal/long.md)时全部 $h_n^{1/\lambda_n}$ 递增，允许非串并块和任意长短比，且可作 H386 的内部替换。若最小费用的整数流有分路，[独立加入一条路的互信息](work/extremal/shift.md)在三分量的费用临界等号下仍有增益。若全走主路，则[首次改道](work/extremal/bypass.md)随荷数增加迅速变得便宜。

**球面热核图的有效电阻。** 以热核时间为电阻，任意两组端口的联合律可分出[独立的共同转动](work/extremal/voltage.md)，时间恰是有效电阻 $R$。全部球谐有 $h_j\le e^{-Rj(j+N-2)}$，且[大次数展开](work/extremal/tail.md)识别了下一项和整数流修正。另有[任意实际两端图的全阶子式](work/extremal/transmit.md)及按整图一次球谐匹配的[内部替换](work/extremal/replace.md)。

全分量的四轴重采有两种新检验。一种是[无色圈上的有号计数方差](work/manyaxis/occupation.md)，另一种允许在[逆矩阵的混合导数差](work/manyaxis/curl.md)中先积分可见轴。对零场表的[自选局部角度偏向](work/manyaxis/posterior.md)还可在看表后任意稀疏硬钉。

从任一有序分支逼近零磁化集合，[单条通场路](work/relink/speed.md)按格步计的扩散常数必须发散，远端格林函数的牛顿系数趋零。[等磁化曲线](work/relink/level.md)给任意散布的有限点阵上联合密度的温度模，一端零磁化时可取任意 $\tau<7/104$。

关于全分量，[总量受限的任意角势](work/manyaxis/field.md)有稀少热点界，不需要弱场的逐表控制。[一列可见的旋转平方公式](work/manyaxis/column.md)给出一个充分条件，涉及四分量起隐藏图上任意实对称二次型。已在[换边树](work/manyaxis/twig.md)上得到尖锐常数，在[割点](work/manyaxis/joint.md)处可无损拼接。

**四分量互补平面减键的反设已有两侧指数限制。** 若在发散点保持活动平面普通边不动、削弱被动平面后仍无序，则在正减键区间内有 $R^{3/2}G(R)\to\infty$，见[净流割](work/enhancement/cut.md)。反向的[严格幂上盖](work/enhancement/seal.md) $G(R)\lesssim R^{-1-\epsilon}$ 还传回原始各向同性点。未知是否有这样的区间。

在[热核单边](work/extremal/strand.md)上，一荷、二荷各有两个端部正级数。二荷多出一项[删边底图真桥的总耗时](work/extremal/flat.md)。在同一批路径上读指定第三点的访问，还能得到任意偶次球谐的等频率部分。所有系数源于[同一顶点的多臂正谱](work/extremal/slot.md)。

全分量原表的单向输运已由[零场的多臂界](work/manyaxis/star.md)归到近乎不受任何四轴重采改变的单调事件。这样的事件也可以从[无色圈](work/manyaxis/loop.md)读出，并能一次[忘掉许多细柱](work/manyaxis/strip.md)。五分量以上尚缺足够的重采混合。

在四分量互补平面减键后若仍无序，[任意弱外端](work/enhancement/port.md)对未动盒的两座正比例内窗同时给出行比较。由此在整个正减键区间，[真实二点](work/enhancement/ridge.md)有严格好于二次幂的下界。未推到原始各向同性发散点。

有序区的一处重接给[带原点通场腿的严格正响应](work/relink/tag.md)。不加该腿的响应与它的比值趋于刚度的导数，尚缺带腿到原差的符号传递。[跳率恒等式](work/relink/clock.md)与[非负鞅](work/relink/score.md)把代价放在实际减时路径上。[给定别处重叠后的反例](work/relink/fold.md)排除了另一种逐条件正性。

[有限回路数的球谐界](work/extremal/rank.md)对任意 $j$ 得到指数 $j(j+N-2)/(N-1)$，常数依赖回路数。对于 $j=2$，[多路并联后反复串入热核](work/extremal/parallel.md)没有常数损失，依据为[负对数角导数的凹性及时间比](work/extremal/force.md)。若一般图精确指数失败，[有限极小图](work/extremal/witness.md)在最少回路上达到且任意拆点的一阶代价都为零。

四分量若互补平面减键后仍有无序温带，则带内几乎处处的固定表磁二点有[共同的端点因子](work/enhancement/factor.md)，在[一致的正负矩](work/enhancement/unit.md)的范围内无需任何幂损失。[任意固定枚分离磁腿](work/enhancement/leg.md)仍逐端使用相同因子。该温带的存在性尚未确定。

对所有有限分量，[全部坐标绝对值的对数方差](work/polarlog/axis.md)可用于[同强度正场的方向比较](work/polarlog/turn.md)，也有[撤场估计](work/polarlog/weight.md)。四分量若存在互补减键仍无序的开区间，[场幂](work/enhancement/flow.md)和[磁窗浓缩](work/enhancement/tail.md)给出附加限制。

**三、四分量在原始平面表上，冻结后加任意弱易轴即有序**，见[研究稿 H314](work/original/order.md)。这去掉了 H275 所需的互补平面减键。抽表温度和条件普通键参数均为原来的 $\beta$。起点仍要求 $\beta\in\mathcal D_N$ 且 $m_*(\beta)=0$。这条结果没有将易轴换成各向同性温差。

若四分量真实模型在互补平面减键后仍保持无序，[真平面升温](work/enhancement/real.md)给磁化极小上界。几乎处处还有[中性响应约束](work/enhancement/budget.md)和[固定原耦合的角二点上下矩](work/enhancement/lower.md)。这一假设尚未排除。

[逐根磁化率保留](work/tree/response.md) H301 把四分量冻结平面的退火阈值推进为几乎每张表的磁化率阈值。对三、四分量，抽取原零场表后只增强圆周键，逐根行和保留原温度的增长，至多损失任意小的幂。

三、四分量的冻结平面已从 H294 提升到[多项式逆矩](work/tree/power.md) H298。原表在零磁化发散点抽取，仅在冻结后稍增圆周边强。证明用[多对二点的生成树代价](work/tree/charge.md)限制一条路能访问的稀少改键，再选择总对数半径足够小的分离盒。

三、四分量零磁化发散点上，允许在冻结后稍增键，原表上已有[整盒点对的逆矩](work/allowance/corridor.md)，对数小于任意固定正幂。证明先用[对数坐标输运](work/allowance/slack.md)控制整盒中的典型损失，再以逐段加宽的通道付稀少事件。这里每块方向数至多二。

**有序区的真实配对。** [单点访问](work/rigidity/visit.md)和[有标记的场路](work/rigidity/strand.md)经[四横窗](work/rigidity/quartet.md)与[二阶转动](work/rigidity/lens.md)给出[共用场路、同闭圈](work/rigidity/joint.md)的远距首项。对 $N\ge3$，刚度已能用这两种概率之比测量。

**四分量的条件易轴有序。** 在无磁化发散点，先将一张平面减键任意小量，按无场无易轴真律抽另一张平面的长度。冻结这些长度后，任意小的单轴平方势就使[条件圆周的记录平均磁化为正](work/enhancement/order.md)。关键是[未切格面](work/bypass/block.md)和[两层费用](work/bypass/cost.md)给[固定邻域高点](work/enhancement/sign.md)，再用[逐次撤场](work/enhancement/iterate.md)。

**退序所需的真实长连接。** 若刚度温导为负，原点处正星改权使[远处两盒的横轴绝对值与内部开边联合增大](work/rigidity/order.md)，而给定[两端记录](work/rigidity/port.md)后的跨原点长连接概率严格下降。这里只比较固定大小的端盒，尚未控制中段。

**逐项比较的障碍。** [四价图的两个负号](work/twomark/negative.md)在每个整数 $N\ge3$ 都可为负。先把真实温导的全部位置和两个磁端点求和，[逐边次数的负号](work/twomark/slope.md)仍可保留。不排除先按温度总次数或空间几何求和的正性。

**可和分支的绝对响应。** [轴向二点尺度](work/thermalrow/axis.md)经[实路径移动](work/thermalrow/middle.md)和[圆周平均](work/thermalrow/circle.md)给出[按位移和键距的平方和](work/thermalrow/sum.md)。任意各自选符号的全格真键响应按磁点位移的二范数至多为磁化率乘同温比热加一的平方根再乘常数。[同尺度能量截断](work/thermalrow/fejer.md)在磁化率倍增时直接扣除近块方差，去掉原来的对数损失。

**四分量的冻结平面。** 在 $N=4$ 零磁化发散点，[整盒旋转再用最后离开](work/enhancement/weak.md)给出按原温度抽半径、降低圆周耦合后的退火指数衰减。退火磁化率和指数质量的阈值已定位。另在减弱互补平面耦合后，[不动活动块的上尾控制](work/enhancement/passive.md)和[负矩比较](work/enhancement/negative.md)给出[先按无势律抽表再施加条件易轴](work/enhancement/frozen.md)的逆磁化矩。尚需证明强侧有序及与真实变温的比较。

**有序相内的零场长键。** [分别调和](work/rigidity/harmonic.md)将[两枚磁点和短键同阶分离](work/rigidity/dipole.md)的首项定为牛顿场之差的模平方乘刚度温导及正因子。[逐方向结果](work/rigidity/transport.md)还给出[过点和过键两种镜面检验](work/rigidity/mirror.md)，允许长键两端对称分居短键两侧。

**XY 排除开温带的推导。** [峰值插入](work/scalar/peak.md)在[同一条极限轨道](work/scalar/orbit.md)内端显出首标量，在外端的归一化作用却为零。[消去主方向](work/scalar/line.md)和[当地有限矩界](work/scalar/remote.md)使双副本正性给出[行列式等式](work/scalar/determinant.md)。以[内端向量系数](work/scalar/vector.md)沿一枚磁腿微分该式，得到[矛盾](work/scalar/threshold.md)。没有要求 W。此链依赖原单元的共形不动场、同温度的延续以及新的格点推导，均须复核。

**假想 XY 开温带。** [同温度延续](work/thresholdshell/inherit.md)及[真空流温导](work/thresholdshell/circulation.md)给[跨温度的磁四点约束](work/thresholdshell/witness.md)。几乎每个温度必须同时有[三次以下全部预测幂](work/scalar/almost.md)和携带[全尺度中性插入](work/scalar/peak.md)的非固定聚点。

**XY 任意临界边界。** [内外密度](work/centerstep/annulus.md)和[几何分层](work/centerstep/geometric.md)使异常所需的单色接线分位数至少达到 $(\log R)^{5/6}$。[反向矩判据](work/centerstep/selection.md)允许阶数随半径下降。[异常纯态](work/centerstep/arm.md)在每个方向的正负号都必须有多条不交贯穿。旧版单侧熵的参考变动见[修正](work/centerstep/infimum.md)。对双切自由环，[有内洞的漏带](work/seam/omit.md)与[联合测试](work/seam/rejoin.md)使异常必须在每一小固定带宽留下条件独立重抽的零区。假定双切反向绝对连续，[两端带权密度](work/centerstep/peel.md)给出填孔的幂次误差，硬钉外角仍须带权。

**严格零场的退序检验。** [三处共线](work/thresholdshell/collinear.md)只读原点近邻能量、轴上 $r$ 到 $r^3$ 的长键及普通磁二点，首项为刚度的对数温导。有序分支若有有限右端，该项的积分必趋于负无穷。

**有序分支。** [横向桥按壳删去最大项](work/thresholdshell/interior.md)后仍可检测刚度退去。[各轴真键](work/thresholdshell/axes.md)的场轴与桥轴在主阶抵消。[慢变场单键](work/thresholdshell/directional.md)已算出抵消后总和的主项，[两腿成直角](work/thresholdshell/elbow.md)时归一给 $-\partial_\beta\log m$，尚缺退序端点附近的单侧积分界。[全频率展开](work/thresholdshell/symbol.md)还给出[全部格边的绝对和极限](work/thresholdshell/absolute.md)，余项 $O_\epsilon(R^{-1+\epsilon})$。[严格零场选向态](work/thresholdshell/cusp.md)中，三向近邻能量对远处纵向自旋的 $r^{-4}$ 首项符号与刚度温导相同。[两条能量键](work/thresholdshell/specific.md)的交矩为 $O_\epsilon(r^{-6+\epsilon})$，在有序紧区间小场至零场一致。若 $\partial_\beta\rho\ne0$，[三向能量和的轴向下界](work/thresholdshell/lower.md)给出零场的六次幂下界。

**XY 最近邻热响应。** [整球记录](work/scalar/history.md)与[首标量定号](work/scalar/unit.md)连接原格和共形谱。[全尺度真键幂](work/scalar/power.md)已把[固定一次窗宽](work/scalar/plant.md)的结论推广到每份不动聚点，不用 W。所有固定局部内部单态都有[统一的主方向及严格幂余项](work/scalar/local.md)，每张非零中性余弦表在该方向上的系数严格正。

**临界零场二荷与真实邻温。** [两枚外腿](work/fieldpower/outer.md)和[场与温度的应用](work/fieldpower/thermal.md)给全分量的磁化下界改进因子及二至四分量真实磁化率倒数的连续模。因子只用 $\beta_*$ 的二荷比。[真实倒数界](work/pressure/envelope.md)把该因子在磁化下界中的次数提到一。$N\ge3$ 时还可用[任意盒连续模](work/pressure/modulus.md)，所需观测尺度由真实磁化定标。若该比可任意小，$M(h)/h^{5/11}$ 趋于无穷。若仅在一列场上同阶，[邻温零场盒和](work/fieldpower/single.md)在全部 $N\ge3$ 也至多损失四次对数。保留原表时，[留盒步数](work/percolation/envelope.md)及[轴向质量](work/percolation/time.md)另给全分量的弱侧界。

**条件角图的热响应。** 在 $\beta_*$、二荷时间上指数 $p<6/5$，任一固定 $N\ge3$ 有[桥迹的远距二荷平方和幂降](work/fieldpower/ribbon.md)。沿已读桥的任意削弱，均保留[迹上能量方差的算子界](work/fieldpower/tube.md)。[固定场腿总数](work/fieldpower/sector.md)后可用二倍荷比控制磁窗在真迹上的相对热导数。另见[局部四次亏损与共同极点](work/fieldpower/pole.md)。

**零场真键。** [径向方差](work/pressure/radius.md)把真键加权和的方差控制在辅助磁窗方差的立方根乘一个加权平方和内，适用全部有限分量。[零磁化点的真实扰动](work/pressure/leverage.md)可在 $R$ 盒逐键改动 $c R^{-7/3}$，[任意系数的指数矩](work/pressure/weight.md)只用 $\ell^{9/7}$ 范数。尚缺真实响应下界。

**真实温度。** [按预测扫描](work/pressure/order.md)和[长度报告的信息](work/pressure/laguerre.md)给全分量正场的[热涨落界](work/pressure/pilot.md) $M p_{\beta\beta}\lesssim h^{-5/9}$，从而在全温区压强梯度有四分之一温度模。任一零磁化点两侧另有[磁化上界](work/pressure/quarter.md)。[扣去共同曲率](work/thresholdshell/tangent.md)可传递增压剖面，所需二阶差商匹配在指定阈值仍未证明。

**真键的方向差。** [方格上两对边的能量差](work/pressure/plaquette.md)在全温区、任意有限分量及齐次场有五次衰减。[每条键的共同标量](work/pressure/trace.md)留给立方体能量。[交错转移](work/thresholdshell/alternate.md)与[实表估计](work/thresholdshell/contrast.md)使任意加权方向差、标量梯度为次高斯。[真实改键](work/pressure/tilt.md)的角矩比和[逐键平方和](work/pressure/gradient.md)中只有剩余的标量项读取压强二阶商。这里还用了 [XY 全温区的撤场幂](work/response/fan.md)。

**磁腿之间的热响应。** [整层磁预测](work/targetclock/projection.md)和[复平移圆盘](work/targetclock/crossing.md)允许两磁点分处局部观测的两侧。由此[逐键导数](work/targetclock/energy.md)的方向差保留 $r^{-5/2}$，共同项保留比热的跨尺度平方和。[轴交换差的全格响应](work/pressure/shear.md)可在正场求真实导数后再撤场。

**整盒的实际变化。** [带源凸性](work/targetclock/holder.md)在所有零磁化点给[按场上界选择的复键宽度](work/targetclock/width.md)。在零场几乎每个温度，[任意有界号表](work/targetclock/quiet.md)乘盒体积的负二分之一次幂后，指定两磁点的变化在磁盒平均尺度上趋零。方向差在所有温度都成立。另有[同温磁二次型](work/targetclock/quadratic.md)与[磁化率倍增](work/targetclock/shellrate.md)。

**真实局部改键。** [全分量实改键](work/targetclock/coarse.md)在 $c/(t^3 D(t))$ 内保持各固定阶多点权，另有[复键窗口](work/targetclock/tube.md)。 [三个短表](work/targetclock/chart.md)和[逐键窗口](work/targetclock/reserve.md)在二至四分量给出边长 $t$ 的盒中各键独立改动 $c/(t^3 B(t))$ 后的多点界，允许改向。三、四分量的[两枚远端](work/targetclock/distant.md)从盒外任意远处读取，过点量仍有双边。

**分离的一荷与二荷。** [二荷纪录上的整盒复窗](work/targetclock/plate.md)和[任意权的解耦](work/targetclock/independent.md)在 $3/2<\rho<2$ 保留二荷本身的尺度。对自由盒中心，[电流的三点平方和](work/centerstep/solenoid.md)给出与两根分离磁腿的必要解耦。

**两个瓶颈。** XY 阈值分离迫使[所有活动键出现同一超对数斜率](work/thresholdshell/optimizer.md)。自由盒定心失败迫使[几乎各尺度的无质量电流谱](work/centerstep/current.md)和[面元环流的相对消失](work/centerstep/vortex.md)。两种必要条件尚未排除。

**双向检验。** [一层实自旋](work/thresholdshell/layer.md)在给定有限体积增压下逐点区分无磁化发散温度。[同一张有限温度表](work/thresholdshell/equivalence.md)只取一个增压，主命题成立时上极限至多零，失败时某个区间的下极限至少 $7/142$。尚缺反向的实际数值上界。

**四倍周期。** [两个端点](work/thresholdshell/period.md)从发散到可和、从有序到无磁化时，无权有号积分都至少按对数增长。[增压带上的积分](work/thresholdshell/common.md)还能看见正测度的无磁化发散点，但同时受到有序内部的影响。

**只读外壳。** [盒外概率核](work/response/channel.md)把小场下的整盒律恢复到任意逆幂的全变差误差，零场对任意 Gibbs 态精确。可把长短键的温度积分检验放到四处薄壳，计算同一个与场无关的有界函数。[读出未知参数](work/response/parameter.md)后可让函数也不依赖温度，允许任意外自旋，恢复半径为 $R^a$，$a<1/3$。[有限周期检验](work/response/finite.md)只需计算同一张有限图的增压、磁化及壳上读数。[分情况选周期](work/response/alternative.md)可让温度积分完全不带权。

**远盒中的真桥。** [镜面到达与占时](work/occupation/mirror.md)在二荷纪录上允许桥端重合，或端距远小于观测距离。盒边长与外距同阶时无需 Wick 假设就有全部正矩的双边界。四分量另有[真实温差的一访行和](work/targetclock/window.md)及[三、四分量稀疏星的过点部分](work/targetclock/sparse.md)。[局部改键](work/occupation/operation.md)还要控制余图的能量差。

**真实短键。** [同增压检验](work/response/contour.md)给阈值差和有限有序右端下的有号温度积分下界，可只用有限零场条带做预测。[每个距离一次盒边界预测](work/response/sphere.md)还可以在全格用零场立方盒的中心均值，略去半径 $\sqrt r$ 内的自旋。 以中心层和[两臂的稀疏记录](work/response/predict.md)预测零场自旋，在每个倍距段统一控制熵误差。若阈值分离，在离 $\beta_*$ 至多 $C h^{2/33}$ 的右侧有[所有这些规则共同的大响应](work/response/partition.md)。

**冻结符号的严格平层有序。** 在每个有序点及所有固定有限 $N\ge2$，[任意非横向投影](work/percolation/incline.md)的冻结符号图都可同时扣去固定振幅和逆温余量，仍在有限厚平层内有无穷簇。二、三分量的[平层半厚与两项余量](work/percolation/width.md)有定量界。实际记录仍由原有序点抽取。[纵轴平层](work/percolation/order.md)与[方向不变性](work/percolation/tube.md)还使完全横向记录在左邻域的退火指数质量为零，尽管典型记录上的质量严格为正。

**两种温度变化。** 对[真实点积](work/dilation/minor.md)，$N\ge3$ 可在删去同一处行后比较两个不同阶的矩阵分布。[柱上开迹](work/threshold/bridge.md)还给[真空二次响应下界](work/threshold/susceptibility.md)。对[只改冻结核](work/percolation/slant.md)，有序点上退火指数质量在弱侧比温差的任意幂都小，方向通过[有限平层公式](work/percolation/tube.md)消去。

**磁盒与零场真迹。** [方差一的局部磁窗](work/fieldpower/finite.md)给四次亏损上界。若端点磁化在全部小场取到 $h^{5/11+o(1)}$，[一至三荷的共同上指数](work/fieldpower/record.md)是 $9/8$。同一列上，[普通角桥的初始表](work/fieldpower/origin.md)在去重迹上有至少 $R^{3/8-o(1)}$ 的算子范数，$N=3,4$ 还有[同窗两桥公共占用](work/fieldpower/overlap.md)。这些零场条件也可从单列实窗亏损和盒和出发。

**弱场下界的等号情形。** [指定跨线](work/fieldpower/coefficient.md)能保留真实横向荷矩。另见[横向两窗零点的总速度](work/fieldpower/speed.md)和[初始角图在桥迹上的算子下界](work/fieldpower/trace.md)。[同时读出桥的两端](work/fieldpower/scale.md)后，若 $N\ge3$ 且 $M(h)\asymp h^{5/11}$ 沿小场列出现，则在同阶场强、半径 $R\asymp h^{-16/33}$ 上，正比例位移的横向 $k$ 荷与 $R^{-15k/8}$ 同阶，$k=1,2,3$。$N=3,4$ 还可回到零场。

**零场记录与真实换温。** [真键合并](work/doubling/carry.md)和[多份独立读数](work/doubling/power.md)给高阶同号荷的全格高斯尾。由此在 $m_*=0$，只看[一张平方表](work/doubling/screen.md)就能把任意加权星能量估计到高斯误差。[改动冻结核](work/doubling/tilt.md)的双向熵代价为温差平方阶。[条件圆周](work/percolation/exponential.md)的有限图版本允许同向场，在原温无磁化发散点给出[固定倍数盒的弱侧短连接](work/percolation/bridge.md)。进一步，[只数留盒开路的步数](work/percolation/step.md)给出全分量的冻结弱侧磁化率 $\Xi_\delta\ge c/\delta$。[有场版本](work/percolation/field.md)还按实际开路总长控制固定表的增压损失。真实场路可用[固定根的转动](work/dilation/anchor.md)和[单轴正权](work/doubling/calibrate.md)分开局部响应与记录漂移。

**全分量的温度界。** [双窗同号亏损](work/doubling/twin.md)控制一条真实边的点积响应，容许有符号的测试。[零场导数](work/doubling/inverse.md)有三点乘积的平方根界。对 $N\ge3$，[正场逐键式](work/doubling/ward.md)将中心化响应限制在纵横核的平方差内。此前的全分量一次倒数 Lipschitz 推论计算有误，已经撤回。尚缺足够的单侧符号。

**虚场首根的温度导数。** [全分量的单槽删除](work/doubling/vacancy.md)给每枚球面因子的有符号留数。改变一处辅助方差对应[两条跳链](work/doubling/jump.md)。[连通窗](work/doubling/pin.md)和[球内表示](work/doubling/dirichlet.md)给可和的留数尾，其首项由两步邻点响应决定。排除重入仍差一次根模长或单侧符号。

**真实温度的一处变化。** [过点亏量](work/neutrality/deficit.md)与[两分量的补充](work/resample/neighbor.md)用一段有界绕路，给全分量的过点开迹权相对两段二点乘积的严格上界。[相邻两端](work/doubling/odd.md)在发散点给一条指定边对远二点的正响应。[两端标签的空间和](work/doubling/pair.md)只处理过点部分，尚缺绕行贡献。$N\le4$ 还可用[两窗偶部](work/resample/parity.md)和[内窗条件](work/resample/window.md)控制局部改变。

**真实能量和冻结方差。** 三维 $m=0$ 时，[一根坐标上的局部量](work/doubling/prism.md)就能按权重的平方和控制星能量的均方估计误差。由此给出任意秩投影后的条件方差界，$N\ge3$ 的条件圆周还可逐边任意加权。[符号能量的高斯尾](work/percolation/noise.md)和[五分量以上的条件圆周](work/percolation/plane.md)另有一般有限图版本。抽表律的温度变化仍须控制。

**保留真实开边的符号喷洒。** [两次时钟](work/response/mixture.md)的指数尾适用全分量，证明用[同一开半球](work/response/sector.md)和[随机场强](work/response/product.md)。四分量以内可以去掉对任意扩大集合取的最小值，用[标记律变换](work/response/tilt.md)直接给条件体积的拉普拉斯上界。XY 在整个候选温区得到旧长路的[严格容量幂](work/response/record.md)和[同阶盒内体积](work/response/volume.md)。这里只改变固定记录上的符号图。

记 $s_i=(X_i,V_i)$。用三个实参数表示每条边的 $JX_iX_j+K V_i\cdot V_j$ 及每点的 $uX_i^2$，$m_X$ 是平移不变 Gibbs 态中纵向均值的最大值。原问题读 $(J,K,u)=(\beta,\beta,0)$。

**两种阈值的同一读数。** 在两个半周期盒上分别加 $h(X+\mathrm iY)$ 和 $h(X-\mathrm iY)$。对数配分之差除以单面面积有极限 $\Sigma(h)$。[表面压强](work/rootwave/surface.md)与[面积谱](work/rootwave/area.md)给两种等价判据。$\Sigma(h)/h^2$ 发散恰在 $\mathcal D_N$，$\Sigma(h)/\sqrt h$ 趋于 $8\sqrt{2\rho m}$，其正性识别有序。[撤去反荷](work/response/release.md)在发散点将下界提高到 $h\Sigma'(h)\gtrsim h$，[沿缝铺盒](work/response/face.md)在 $\beta_\chi\le\beta\le\beta_c$ 的 XY 给 $\Sigma(h)\gtrsim h^{8/9-\epsilon}$。[条带分解](work/response/stripe.md)给局部窗到体压强的表面积误差，对所有固定阶场导数也适用。[按体积计的 Lee–Yang 根](work/response/count.md)在 $[0,h]$ 的密度至多为 $C\Sigma(h/2)^{3/2}$。还须控制增压的实际温度变化。

**三向非均匀偏移。** 零磁化时，[任意频率表](work/threshold/frequency.md)给带低频损失的二次上界。[周期补合](work/threshold/closure.md)与[无散拼接](work/threshold/laminate.md)给随盒变动的偏移表在严格零场的匹配下界。对每个固定非零波数，真空二次项后有统一正幂的余项。常偏移还缺零频附近的幂次控制。

**化学势与余轴。** 在 $N\ge3$、$\mu>0$ 且 $g(\mu)>0$，带荷柱的[单根实余轴](work/threshold/lower.md)有 $\mu\le\tau_U<3\mu$，可直接用[有限自由平层](work/threshold/slab.md)恢复。无相应右仿射段就取下界。三分量加余轴实场可用[交替脉冲](work/threshold/alternate.md)。

**发散集上的化学势。** 令 $g$ 为单平面沿一根格轴的化学势体增压。对每个 $\beta\in\mathcal D_N$，[真实半径的零场棋盘](work/neutrality/tile.md)给 $g(\mu)\gtrsim|\mu|^3/\log^2(1/|\mu|)$，共轭定荷能 $e(v)\lesssim |v|^{3/2}\log(1/|v|)$。[自由内盒](work/response/screen.md)还给小增压时一段距离上的指数下降。小增压的区段还须满足[实场磁化率平台](work/neutrality/plateau.md)和[异号源的逐向限制](work/response/return.md)。[同号荷与实际二阶矩](work/response/scale.md)在 $N\ge3$ 给正场刚度 $\rho(h)\gtrsim\sqrt h$，[XY 窗口](work/secondaxis/window.md)将其补至 $N=2$ 且幂次严格小于 $1/2$。这仍允许零场刚度为零。[实场分割](work/neutrality/divide.md)及[全部距离的下界](work/contraction/threshold.md)已去掉[两窗递推](work/contraction/recursion.md)的双对数，在 $N\ge3$ 给零场盒和与化学势增压的乘积下界。[真温度质量](work/neutrality/interval.md)另由压强在发散点的二阶差控制。

**冻结记录的幂次。** 任意有限分量的无磁化发散点，先在 $Q_{2R}$ 按任意外自旋取一根轴或一个平面的投影长度 $r$。令 $C^r$ 为同盒内耦合 $\beta r_i r_j$ 的自由方向点积。[有符号磁场的行列式](work/resample/determinant.md)与[多尺度磁窗](work/doubling/critical.md)给出某个 $\eta>0$，使 $\log\mathbb E\max_{x\ne y\in Q_R}(r_xr_y/C^r(x,y))^p\le C_p R^{1-\eta}$，其中 $0<p<3\dim P$，$P$ 是所取子空间。另有[高磁化点密度](work/resample/hot.md)和[原温的符号桥](work/resample/visit.md)。三分量的[冻结符号临界逆温](work/resample/order.md)几乎必等于抽表逆温 $\beta$，这里用零场平移不变态抽表，固定记录增加逆温 $s$ 后的自发磁化平均至少为 $c s^A$（$0<s\le1$）。关键是[易轴的自由穿越](work/doubling/interface.md)、[局部旋转耦合](work/resample/coupling.md)及[长簇粘接](work/doubling/gluing.md)。尚缺把抽表律同时改到 $\beta+s$。

**偏移和慢变源。** 任一有序点上，[同面两荷源](work/rootwave/characteristic.md)的非线性变分式允许严格正的连续周期表及有限阶导数。[不同偏移的记录熵](work/rootwave/compare.md)给[三次余项下界](work/rootwave/cubic.md)，再借[仅在条件圆周撤偏移](work/rootwave/withdraw.md)得到[联合增压精确三次项](work/rootwave/coefficient.md)，零场系数为 $(N-2)/(12\pi)$。

**有序点的真实质量。** 固定任意有限 $N$，在有序集的紧区间上，[正场横向质量](work/rootwave/pole.md)满足 $\tau_h\sim\sqrt{m h/\rho}$，并有幂次误差。[全部固定偶阶角流](work/rootwave/power.md)与[逐块实场](work/rootwave/expense.md)给 $N\ge3$ 时 $g(\mu)-\rho\mu^2/2$ 的对数指数恰为三，[逐块熵](work/rootwave/equator.md)将下界提高到严格三次，尚未确定系数。XY 上界可取 $O_\epsilon(|\mu|^{13/4-\epsilon})$。[同面两参数](work/rootwave/dyad.md)还给 XY 在 $|\mu|\le K\sqrt h$ 的联合压强中 $h^{3/2}$ 项。另有[单荷与磁化的过渡](work/rootwave/tangent.md)。

**有序点的横向条件图。** 保持抽表温度为 $\beta$。在相应纯态中，[冻结横轴绝对值](work/doubling/speed.md)及[冻结横向平面半径](work/doubling/radius.md)后，条件图的指数质量在 $\gamma<\beta$ 时几乎处处至少为 $c_\epsilon(\beta-\gamma)^{2+\epsilon}$。[质量上界](work/doubling/ceiling.md)也以正幂趋零。横向平面需要 $N\ge3$，其条件自由 XY 在 $\gamma>\beta$ 的齐向边界磁化为正。在有序点齐次场由 $h$ 降至 $ah$ 时，[相对熵分配](work/rootwave/entropy.md)给出平面外记录和条件角的首项之比 $N-2$ 比一。[同面倾斜](work/rootwave/yukawa.md)给 $\mu/\sqrt h$ 有限时剩余轴的三维 Yukawa 极限。变温仍缺对实际抽表律改变的控制。

**改变作用范围的判据。** 任意 $N\ge2$。$\beta\in\mathcal D_N$ 当且仅当对每个 $t>0$，能在原最近邻模型上加平移不变、每点总强度至多 $t$ 的**有限程单轴铁磁键**使纵向有序。见[有限程增键](work/anisotropy/compact.md)与[按每行总强度的稳定性](work/anisotropy/row.md)。作用范围允许依赖 $t$。保留完整 $O(N)$ 对称时可用[三向几何分布的积](work/anisotropy/range.md)，衰减尺度 $R\ge C t^{-8/9}$、总强度 $0<t\le1$ 给出 $m_R(t)\ge c t^{5/6}$。两类都得到固定 $t$、$R\to\infty$ 的磁化极限，正值的充要条件为 $t>a^{-1}$，其中 $a=\lim_{h\downarrow0}M(h)/h$。尚缺把范围缩回最近邻的步骤。

[只沿一条坐标轴](work/range/line.md)已可保持任意固定内部投影，包括各向同性。$\beta\in\mathcal D_N$ 时，线上平移不变的几何核或沿线的周期有限程图，在 $R\ge C t^{-5/3}\log(2/t)$ 均给 $m_R\ge c t^{5/6}$。相反，$\beta\notin\mathcal D_N$ 时，[任意复矩阵键](work/anisotropy/matrix.md)与复场在统一小行和范围内仍有无零性。另见[联合复邻域](work/disorder/analytic.md)、[逐根速度](work/disorder/velocity.md)、[局部变动](work/disorder/local.md)、[两张荷源表](work/disorder/profile.md)及[非均匀变温的算子界](work/disorder/operator.md)。

[稀疏点集增键](work/contraction/mask.md)允许任意固定有限 $N$，保留各向同性和严格有限程。在 $\beta\in\mathcal D_N$，令 $R=q^3$、$q$ 为大奇数，每 $R$ 个点只选一个活动点。每个活动点增加总强度 $C R^{-1/8}$ 的邻块键，有同一块平移不变态，活动点和全点的两种平均磁化均至少 $c R^{-15/16}$。[逐块完美匹配](work/contraction/permutation.md)另给每活动点仅增六条边的固定环境版本，匹配表一般非周期。两种均未缩回最近邻。

[实场标记路](work/doubling/sheet.md)给任意 $N$ 在三向键强至多 $0.183N$，或两向至多 $0.253N$、另一向至多 $0.05N$ 时的指数混合，允许任意实外场与正交传输。高温侧与候选点附近的弱层都可使用。另有[有限标签的半格比较](work/resample/label.md)，条件于两温度的相容标签后，隐圆周全部有效键可同时增强。[两温度标签](work/resample/separation.md)在磁化率回到有限值或有序相退去时必须指数分离。

**弱易轴判别。** 对 $N=2,3$ 得到

$$
 \beta\in\mathcal D_N
 \ \Longleftrightarrow\
 \liminf_{t\downarrow0}\frac{m_X(\beta+t,\beta,0)}t>0
 \ \Longleftrightarrow\
 \liminf_{t\downarrow0}\frac{m_X(\beta,\beta,t)}t>0.
$$

两个右侧条件均可替换成沿某一列 $t\downarrow0$ 有正磁化。**这后一种等价也已推到 $N=4$**，四分量时已有[显式下界](work/anisotropy/scale.md) $\exp[-\exp(C_\beta t^{-1}\log(e/t))]$，尚未得到线性下界。要从这里解出原问题，还需把纵向的严格增益传到各向同性方向。

* [弱易轴有序](work/disorder/axis.md)从二点不可和出发。在振幅与符号 FK 图的联合律上先读端点再读边，用单点平方响应支付两类揭示代价。对 $N\ge4$ 的同一推导需要横向配分关于半径的格条件。
* [可和区稳定性](work/disorder/stable.md)给任意 $N$ 的逆方向。若 $\beta\notin\mathcal D_N$，所有小的实易轴扰动下均有全分量复场的统一无零邻域及指数关联界。允许非均匀耦合，实参数仍需满足文中的锥约束。
* [纵横逐键比较](work/axis/comparison.md)在 $N=2,3$ 给出 $J\ge K>0,u\ge0$ 时纵向单项式的正纵向响应和负横向响应。两者大小均与端点平方响应一致可比。若 $\beta\in\mathcal D_N$，则沿 $J=\beta+t,K=\beta+\kappa t,u=0$，$0\le\kappa<1/(N-1)$，有 $m_X\ge c(1-(N-1)\kappa)t$。
* [弱轴多点界](work/axis/transverse.md)给任意 $N$。把所有外腿路径从弱轴换到强轴，沿路径插入自环。以最小匹配距离控制任意阶弱轴矩及压强。结合前述结果，在 $\beta\in\mathcal D_N$、$N=2,3$ 时精确确定三条坐标切片去掉交点后的纵向有序与无序两侧。
* [弱场幂次下界](work/disorder/charge.md)与[在同一场强先微分再平均](work/disorder/average.md)给所有有限 $N\ge2$、$\beta\in\mathcal D_N$ 时 $M(h)\ge c h^{5/11}$，将 $M(h)/\sqrt h\to\infty$ 提升为严格幂次。[高次谐波](work/anisotropy/harmonic.md)另给 $c_2\ge c h^{5/6}M^{1/6}$、$M^2 c_2 c_3 c_4\ge c h^5$，其中 $c_j=\langle(X+\mathrm iY)^j\rangle$。
* [非零频预测](work/anisotropy/noise.md)和[纵横键差](work/anisotropy/bond.md)适用所有 $N$。仅给一根轴增键 $t$，纵横二点之差至多是纵向磁化平方加 $C\sqrt t$。另有[垂直场上尾](work/disorder/circle.md)与[磁化路径访问数](work/disorder/visit.md)。
* [XY 弱轴](work/xy/weak.md)与[易轴增压](work/xy/tilt.md)给假设中间温带中的可积性和 $m_X(\beta,\beta,u)=o(u^{1/4}/\sqrt{\log(1/u)})$。这个上界与线性下界相容。[平面读数](work/xy/plane.md)给仅在一个格平面加易轴项时的增压二阶系数。
* [XY 自由薄层](work/xy/slab.md)限制 $\beta<\beta_c$ 时增厚薄层的质量。在 $\beta_\chi<\beta_c$ 的假设下，还要把有限截面的限制与无穷体积的不可和相联系。
* [XY 横向开迹](work/xy/ray.md)和[旋转恒等式](work/xy/ward.md)在 $\beta_\chi\le\beta\le\beta_c$ 上一致给出 $\chi_Y^{-1}=h/m+o(u+t)$，$t$ 是纵向增键，$u$ 是单点易轴，$m$ 是正场 $h$ 下纵向均值。特别在 $h=0+$，$(u+t)\chi_Y\to\infty$。[两色相交](work/disorder/fusion.md)给出同一读数与截断泡图的上界。
* [XY 纵向下界](work/disorder/plane.md)用两份原模型的随机删点。[弱高斯记录](work/xy/channel.md)处理一面或两面上的恢复量。[单坐标双流](work/disorder/tangle.md)和[随机障碍](work/disorder/obstacle.md)给任意垂直记录下的标量 GHS 和微分不等式，仍需控制记录律随温度的变化。
* [弱易轴的矩比较](work/axis/power.md)在 $N=3,4$ 用条件圆周，绕过四分量单轴格条件的一部分。[条件磁化率](work/axis/block.md)给任意 $N$、零磁化时，给定振幅或实际开簇后盒和二阶矩的下尾。
* [XY 三次谐波](work/disorder/triple.md)给发散点齐次小场下 $C_3\ge c h$、$C_2\ge c\sqrt{hM}$。[二荷剩余图](work/xy/mix.md)和[单臂削弱](work/xy/drain.md)在趋近闭温带的正场和易轴混合极限下给 $C_3=o(mC_2)$、$u+t+hm=o(C_2)$。另有[按二荷盒和选择易轴强度](work/disorder/clock.md)。
* [XY 有序曲线](work/xy/onset.md)、[时间标记](work/xy/segment.md)从高温侧考察临界易轴强度 $a_c$。[亚弹道界](work/disorder/bend.md)对所有 $\beta\le\beta_c$ 的普通开迹给出线性位移的指数小上界。结合[二、三阶时间矩](work/xy/mark.md)和[位移排序](work/xy/peak.md)，得到 $a_c\sqrt B\to\infty$，$B$ 是按磁化率加权的一阶开迹时间。[任意阶标记](work/xy/duration.md)进一步给 $a_c\ge c_\epsilon \xi^{-\epsilon}\chi/B$，$\xi$ 是轴向指数长度。另见[场下供体](work/xy/donor.md)及[谐波比与微分不等式](work/disorder/ratio.md)。
* [向上变温](work/interface/raise.md)在假设 XY 中间温带时控制单臂的径向响应。[两份转子的高斯边观测](work/gauge/channel.md)把磁化率写成预测量的和，观测强度与逆温度仍须区分。
* [四分量易轴有序](work/disorder/four.md)把分量拆成两个圆周。用[磁化水平带](work/disorder/band.md)及[条件磁化上尾](work/disorder/sprinkle.md)防止少数半径表承担全部响应，在假设的[易轴无序区](work/disorder/four-arm.md)以冻结圆周图上的揭示微分导出矛盾。[四分量两圆周](work/anisotropy/replica.md)、[纵横响应](work/anisotropy/response.md)及[横向旋转](work/anisotropy/transverse.md)证明几种弱扰动有序能相互传递。
* [四副本分解](work/erosion/hadamard.md)与[零场高斯记录](work/erosion/gaussian.md)保留热响应的平方结构。[两行梯子](work/erosion/ladder.md)排除在一般图上逐键给角流平方界再提磁关联幂，三维全格的总通量问题仍开放。
* [双份净流](work/erosion/double.md)和[正偶重边](work/erosion/parity.md)在 $\beta\le\beta_c$ 排除若干长路。特别在 XY 温度响应实际所用的两份 Taylor 重数表中，正偶重边的连通半径有指数尾，长路几乎必然包含正比例的奇重步。仍须控制许多奇重路间的通量分摊。
* [二荷盒和的限制](work/xy/density.md)给 $\beta_\chi\le\beta\le\beta_c$ 的 XY 自由态。若在任意半径子列上二荷盒和至多为 $O(\log R)$，则一荷盒和在该子列上为 $R^{3/2+o(1)}$。另见[逐系数合并](work/xy/count.md)、[普通桥交点](work/xy/encounter.md)与[外部削弱](work/xy/inside.md)。
* [三份实分量的乘积](work/xy/third.md)及[高次谐波](work/xy/filter.md)在 XY 的每个 $\beta<\beta_c$ 给出三次起的实源二次增压界。若有中间温带，则一、二次均连二阶矩界也不成立。[中性扰动](work/xy/neutral.md)给出弱的多层 Fourier 因子下该温带必须有的稳定性。
* [磁化起点的严格幂](work/xy/endpoint.md)将三维 XY 的 $G(x)\le C\langle x\rangle^{-p}$、某个 $p>1$ 从 $\beta_\chi$ 推到 $\beta_c$，即使两点不同。对任意 $b<\beta_c$，在 $0<\beta\le b$ 有 $M(h)\le C_b h^{p/(p+4)}$，加单点易轴 $u$ 时 $m_X\le C_b u^{p/4}$。另有[三次以上谐波增压的二阶系数](work/xy/law.md)及[三份实分量的四阶符号](work/xy/product.md)。
* [条件定向的自对偶分解](work/xy/dual.md)与[共同拆点](work/xy/slot.md)研究温度响应所用的无向总重数。[闭迹及双流](work/erosion/README.md)给假设中间温带内两温度样本在独立删边后的簇大小限制，以及[实际开迹与单位流的分离](work/erosion/route.md)、[删点代价](work/erosion/price.md)。

* [两转动平面](work/disorder/stiff.md)给 $N=3,4$ 在任一 $\mathcal D_N$ 内的点上 $\limsup X_R/R^{(\sqrt{369}-15)/4}>0$，$X_R$ 为半径 $R$ 立方盒上的二点和。[长管](work/disorder/tube.md)给任意 $N\ge3$ 的 $\limsup X_R/R^{1.01}=\infty$。全尺度上[逐路消去常量](work/disorder/slice.md)与[弱场带](work/disorder/gap.md)对全部 $N\ge3$ 给 $X_R\gtrsim R\sqrt{\log R}$。[轴值和盒和](work/response/annulus.md)给发散点上每个大半径的 $R g(R) X_R\gtrsim\log R$。[轴向纪录](work/disorder/crest.md)把一般 $N\ge3$ 的上极限下界改为 $\limsup R^{(11+\sqrt{23})/8}g(R e_1)>0$。[可和处的长度](work/disorder/extent.md)给正场或零场下横向二次矩长度 $\xi_2\lesssim S_h/\sqrt{\log(2+S_h)}$，其中 $S_h$ 是横向单轴二点的总和。
* [单流独立抽取](work/xy/half.md)、[随机拆分](work/xy/coin.md)及[单源中点律](work/xy/split.md)用一份物理流的记录。另有[单流偶荷开图](work/erosion/even.md)和[能量方差的下降](work/erosion/entropy.md)。
* [法向损失与近邻三点](work/erosion/normal.md)给 XY 的 $\beta_c<0.477$，[球形上界](work/erosion/spherical.md)与[六邻点](work/erosion/star.md)先改进至 $\beta_c<0.474$。[两根半轴](work/erosion/axial.md)、[两处亏损](work/erosion/twin.md)与[四腿同时相交](work/erosion/quartet.md)再给 **$\beta_c<0.4669$**，附[有理数计算](work/erosion/quartet.py)。另有[反号单键](work/erosion/bond.md)、[净流与三键累积量](work/erosion/matrix.md)、[高荷局部模板](work/xy/local.md)及[能量和动量的关系](work/erosion/cone.md)。
* [任意荷的倍荷不等式](work/harmonic/double.md)在 $\beta_\chi<\gamma\le\beta_c$ 给 XY 的轴向 $q$ 荷二点 $k_q$ 以 $r^{(5q^2+4)/6}k_q(r)\to\infty$ 的限制，$q$ 为二次幂。另有[弱易轴的四次谐波](work/xy/pair.md)、[定向的等号](work/xy/interval.md)和[互补配置](work/xy/witness.md)。
* [长管的逐行损失](work/anisotropy/loss.md)将所有 $N\ge3$ 的盒和指数改进到 $\limsup R^{-(27-\sqrt{213})/12}X_R>0$。[温度方向的传播](work/disorder/thermal.md)在任意正紧区间上给 $S=\chi/N\gtrsim\operatorname{dist}(\beta,\mathcal D_N)^{-6/11}$，包括两侧靠近 $\mathcal D_N$ 的情形。另有[一个根的回归](work/anisotropy/root.md)与[两个四元数](work/center/quaternion.md)。
* [零场一阶响应](work/disorder/mixed.md)允许任意有界矩阵耦合方向。[带背景的移荷](work/disorder/move.md)估计给定半径的圆周磁化率。[中点赋值的平方和](work/xy/square.md)、[实记录的反向变化](work/erosion/bridge.md)及[弱壳](work/erosion/barrier.md)继续约束 XY 的假设温带。[三维次数表反例](work/xy/fan.md)说明有限能量和次二次长度可以在同一张简单图中出现。

* [弱场带内的转角](work/disorder/gap.md)、[一根空轴](work/anisotropy/single.md)及[三分量正场](work/anisotropy/three.md)给所有 $N\ge3$ 在 $\mathcal D_N$ 上 $X_R\ge cR\sqrt{\log R}$，在 $S_h<\infty$ 时给横向指数长度 $O(S_h/\sqrt{\log(2+S_h)})$。另有[缓变的管场](work/anisotropy/gradual.md)给 $\limsup X_R/R^{(37-\sqrt{203})/22}>0$，[无迹二次扰动](work/disorder/quadratic.md)及[多条开路](work/disorder/tree.md)给高阶矩界。
* [稀薄记录](work/xy/dust.md)、[无向直线的一荷矩阵](work/xy/strand.md)和[多次标记同圈](work/xy/tag.md)考察假设 XY 温带中的稀疏集。另有[两温度真空的电导](work/xy/window.md)、[多层相加](work/xy/summation.md)及[压低磁窗的弱区](work/erosion/island.md)。
* [整条电缆的半径](work/xy/cable.md)将 XY 化成随机角时间下的条件 Villain 图。[条件荷矩](work/xy/clockpower.md)允许用略增的逆温度支付高于一次的矩，[几乎处处无指数质量](work/xy/quenched.md)适用于磁化率起点以上。另有[割面的连续观测](work/xy/slice.md)。

* [条件高矩](work/xy/envelope.md)、[全方向估计](work/xy/direction.md)和[逐根起点](work/xy/root.md)给出 XY 随机角时间图上几乎处处的条件磁化率发散起点等于 $\beta_\chi$，包括所有正阶矩的起点，临界值处的逐图结论尚缺。若有中间温带，则其中几乎每个温度有[单源律与无源律等价](work/xy/equivalent.md)和[条件二点的两端分解](work/xy/factor.md)。另见[正场的有限记录](work/xy/fieldclock.md)、[只用一个中点的障碍](work/fidelity/root.md)及[齐次正场的角差](work/erosion/rotation.md)。
* 若有 XY 中间温带，在其中几乎每个逆温度，[同一张时间表上的两个极限](work/xy/frozenclock.md)表明以普通量归一后，逐根盒磁化率及给冻结图加场的逐根磁化几乎必然趋于同一严格正的单源密度。[双向相对熵](work/xy/entropy.md)给场下和零场半径记录在至多 $h^\epsilon/(hM(h)^3)$ 条边上的一致总变差收敛，场取二进。另有[普通开迹上的振幅过程](work/erosion/shuttle.md)、[旋转测试](work/erosion/rotate.md)及[两色冻结后的指数差异](work/xy/diamond.md)。
* [镜面净荷的和差矩阵](work/fidelity/cut.md)为正半定。[正子算子判据](work/fidelity/dominate.md)用能被某一位置反射保持的部分下估一荷能隙的热响应。直接的一侧首达不保持正性，另有[双流首达正核](work/erosion/pairkernel.md)。
* [普通开迹首先到达镜面](work/fidelity/polar.md)后，交换两份真空恰给和差矩阵的算子绝对值。若有 XY 中间温带，[首先到达斜面](work/fidelity/front.md)后，仅余图真空在未走过的前方边上就须有常数量级的总响应损失。另见[首达前的访问](work/interface/approach.md)、[球冠](work/interface/cap.md)、[删点](work/interface/prune.md)与[独立真空闭迹的代价](work/interface/winding.md)。有关的平面读数有[余图分部积分](work/xy/stein.md)、[双倍移荷](work/xy/corrector.md)、[给定记录的协方差](work/xy/posterior.md)、[加回开迹](work/interface/insert.md)和[中点熵的二阶导数](work/interface/acceleration.md)。
* [保留二次矩](work/erosion/gain.md)、[相邻大荷](work/erosion/large.md)与[严格球形界](work/erosion/strict.md)在所有有限 $N$ 的零磁化点给最近邻点积严格上界 $1-1/(6G_0)$，$G_0$ 为格点格林核的原点值，另有[热核证明](work/erosion/heat.md)。[整层减弱](work/erosion/grid.md)只需整张割上的响应控制，[匹配边例子](work/erosion/gate.md)说明一般图上的困难。
* 在 $\beta_c$ 及其以下，[周期稀薄弱区](work/erosion/screen.md)用每个 $R$ 周期中至多 $R^{2-c}$ 个弱化点使 XY 全格自由二点以至少 $a\log R/R$ 的速率指数衰减。弱区内的参数可取趋近 $\beta_\chi$。这也允许 $\beta_\chi=\beta_c$。

* [实心盒均匀薄层](work/solid/layer.md)把大负曲率压到原二点相对损失、弱区和测试组总对数响应、源与真空的相应半径记录双向熵均至多 $R^{-1+o(1)}$ 的同一图。另有[重抽闭迹](work/solid/renewal.md)、[联合降键](work/solid/contrast.md)和[部分电缆观测](work/solid/cable.md)。另见[独立删键的负矩](work/solid/island.md)及[角时间逐对下界](work/solid/axis.md)。
* 若有 XY 开温带，[有限盒的同时降键](work/fidelity/screen.md)会产生对数级的负二阶项。[两组平行键](work/fidelity/matching.md)把检验改为混合导数，键强全程至少 $1/20$，测试键之间的平方点积行和趋零。[平行链](work/fidelity/parallel.md)排除了忘掉三维几何的直接比较。另有[试验键长度](work/erosion/reach.md)、[两次换层](work/erosion/lift.md)与[折叠后格条件的限制](work/erosion/fold.md)。
* [沿单臂的负曲率](work/erosion/ray.md)可改为只检验[加权最高点](work/erosion/relay.md)，需避开[长弧反例](work/xy/arch.md)。[振幅观测](work/xy/observe.md)、[整面带噪记录](work/xy/sparse.md)及[精确稀疏记录](work/xy/thin-axis.md)控制单源记录的密度，仍须转到真正削弱耦合的图。
* [首达面](work/xy/aperture.md)、[擦圈](work/xy/erased.md)、[截面分格](work/xy/tiling.md)与[净流的周长律](work/xy/perimeter.md)给出[局部正态近似](work/xy/local-limit.md)、[余数](work/xy/residue.md)及[同时指定多处整数通量](work/xy/prescribe.md)。另见[双向读箭熵](work/xy/backward.md)。净通量不指定实际开迹的经过位置。

**端点和首根。** [稀疏匹配上的条件磁化](work/response/radius.md)给[XY 磁化起点的场上界](work/response/planar.md)，[按同号二荷截断](work/response/cut.md)后可取严格高于 $3/61$ 的幂。[三步绕路](work/response/detour.md)另给跨温度比热上界。[发散点的首根](work/rootwave/scale.md)、[长键的移根](work/rootwave/bond.md)与[无序时的低频下降](work/rootwave/window.md)分别控制温度未定、已在分支内及小场时的响应。

**温度积分。** 取增压 $P$，$R\asymp P^{-1/3}$，$Y$ 是距离 $[R,2R]$ 上各点积增量的最小值，$d$ 是最近邻增量。[有序区的连通谱](work/response/band.md)给出[所有长键的小场首项](work/response/distance.md)，$Y\sim(N-1)m^3 hR/(8\pi\rho^2)$。若 $m=0$ 则 $Y\ge M^2/2$。[两种失败的区别](work/response/criterion.md)在同一尺度上只读 $Y>0$ 的温度。重入要求 $[-d]_+/P$ 的温度积分无界。若该积分在正紧区间上一致有界而阈值分开，则在两阈值之间任一内紧区间上，$R[d]_+/Y$ 的温度积分为 $O(h^{2/33})$。

**重入。** XY 的有序集已知为一个区间。对一般 $N$ 仍须排除有序分支的有限右端，也不能预设 $\mathcal D_N$ 为区间。

**有限截面。** [奇偶谱顶](work/resample/walsh.md)在奇部与扣除全部标量的偶部各只有一个首副本。对 $N\le4$，[双层正锥](work/resample/transfer.md)使偶部只须扣去真空，无需有序假设。

**有序长柱。** 在 $L$ 为偶数、能量为 $O(1/L)$ 的整个窗口，[两层亲和度](work/doubling/affinity.md)和[内部类型次序](work/doubling/degree.md)给[全部振子、横动量和整数重数](work/doubling/oscillator.md)。以重数空间计，减去 $C_{\mathcal R}/(2\rho L)$ 后的 $LE$ 趋于 $2\pi\sum_{k\ne0}|k|a_k$，内部次数至 $D\sqrt L$ 一致。对真实立方周期，[整除事件](work/doubling/permutation.md)给出任意两个有序温度之间普通键数差的积分，仍须控制其正部。

[固定长宽比的压强](work/doubling/shape.md)和[长时间的谱分离](work/doubling/filter.md)将二次幂宽长柱的能量差归到各荷首态，副本外谱隙为 $(2\pi+o(1))/L$。[整数分块](work/doubling/even.md)推至全部偶宽，并给面积时间的迹范数收敛。另见[两面似然](work/doubling/lag.md)与[首荷的温度导数](work/doubling/pulse.md)。[整面只穿一次的配对圈](work/doubling/crossing.md)控制额外切面的预测方差。[高斯切面](work/doubling/plane.md)将有限右端所需的负周期能量差定位到单面 Fisher 信息的差。[周期能量差](work/thermal/excess.md)把刚度的对数导数归到同一键在周期盒倍增前后的变化。[两张切面](work/disorder/seam.md)分离绕数温度导数中的正项，仍有两份协方差。[半格记录](work/inequality/half.md)给所有 $N\ge3$ 在保留部分旧记录时的严格增益，尚须[转换边缘](work/inequality/mobility.md)。见[有序分支与首根](work/thermal/README.md)及[群上正定核的限制](work/inequality/orbit.md)。

* 任意 $N\ge2$，[沿变场的均值](work/thermal/motion.md)、[平滑频带](work/thermal/packet.md)和[一枚真实近邻能量插入](work/thermal/velocity.md)给出[刚度的温度导数](work/thermal/slope.md)。在有序集内的任意紧区间，$m_*,\rho,m_*^2/\rho$ 均为 $C^{1,\gamma}$，$0<\gamma<2/3$。这仍未限制导数在分支端点附近的符号。

* **分支内的导数。** 对每个有限 $N\ge2$，在任一有序紧区间，[变温微分](work/thermal/derivative.md)、[累积量](work/thermal/cascade.md)和[任意阶变温](work/thermal/smoothness.md)给出 $m=m_*$、零场体压强 $p$、刚度 $\rho$ 和 $A=m^2/\rho$ 都是 $C^\infty$。[能量谱](work/thermal/kernel.md)给出能量协方差 $O_\epsilon(\langle x\rangle^{-4+\epsilon})$，比热等于实际协方差之和。[定向纯态](work/thermal/local.md)的[任意固定窗](work/thermal/restriction.md)也在总变差下 $C^\infty$。尚缺 $m_*'/m_*$ 临近候选右端的单侧控制。也可考察[终止与继续的差](work/thermal/stop.md)及[开链终点](work/thermal/endpoint.md)。
* [单腿](work/thermal/reading.md)、[两窗](work/thermal/pair.md)、[慢变场的变分式](work/thermal/texture.md)及[短尺度读数](work/thermal/short.md)进一步给出[小场首项](work/thermal/correction.md)。令 $\lambda=m/\rho$。以下两式在有序紧区间内可对 $\beta$ 求任意固定阶导数，保持余项幂次，$\epsilon>0$ 任意。
  $$
  M(\beta,h)=m+\frac{N-1}{8\pi}\lambda^{3/2}\sqrt h+O_\epsilon(h^{5/8-\epsilon}),
  \qquad
  \rho(h)=\rho+\frac{N-2}{4\pi}\sqrt{\lambda h}+O_\epsilon(h^{5/8-\epsilon}).
  $$
  另有[任意阶场波](work/thermal/fluctuation.md)和[总角流](work/thermal/sum.md)的估计。
* [两枚角流及局部读数](work/thermal/triple.md)、[一个远点的继续与终止](work/thermal/point.md)及[单点半径的变化](work/thermal/radial.md)给导数的其它表示。[局部读数的绝对求和](work/thermal/mixed.md)给任意固定窗有界读数和一条键能的协方差上界 $O_\epsilon(\langle x\rangle^{-7/2+\epsilon})$，将 $m_*'$ 也写成零场绝对可和的热响应。
* [稀疏观测的熵估计](work/anisotropy/modulus.md)及[斜轴记录](work/anisotropy/refine.md)对 $N\ge3$ 的任意正紧温区给出 $M(h)-m_*\le C(h\log^2(2/h))^{1/29}$，$m_*$ 的温度 Hölder 指数可取任意小于 $3/74$ 的正数。另有[任意间距的横向投影](work/anisotropy/projection.md)。
* [酉伸缩](work/center/dilate.md)、[单点高次](work/anisotropy/gradient.md)及[两种分层切口](work/radial/gradient.md)对任意 $\beta>0$ 下单点或一条真键上任意多项式的各向梯度给高斯支配，包括键能沿自身方向的差。[四点交错](work/inequality/quartic.md)得到了全次数正性，还有[两端核的对齐](work/inequality/cap.md)。

* [部分置换](work/inequality/chain.md)把变温问题放进有相同行和的高斯协方差。相邻系数比沿所需方向的正号已经覆盖一段与矩阵阶数成正比的次数范围，尚未到磁化率对应的末端。[两点差](work/inequality/difference.md)给未归一化系数在全部次数的符号。
* [横向谱](work/thermal/spectrum.md)与[变温连续模](work/thermal/temperature.md)给每个有序紧区间上的撤场余项。$m_*$ 局部 Hölder 指数可取任意 $\gamma<16/23$，刚度可取任意 $\eta<2/23$。[不变块估计](work/thermal/shell.md)和[零场偏差](work/thermal/bias.md)将两项指数分别提高到任意 $\gamma<8/11$ 和 $\eta<2/11$。[实源熵](work/thermal/source.md)再提高到 $\gamma<3/4$ 和 $\eta<1/4$。[变向实场](work/thermal/tilt.md)与[扣除频带均值](work/thermal/modulate.md)将刚度指数提高到任意 $\eta<2/5$。常数可能在有序集边界发散。
* [相邻二阶子式](work/inequality/radial.md)给半径响应的充分条件。[两点高斯幂](work/inequality/two.md)和[树上一般径向权](work/inequality/tree.md)已分别得到相应的有符号比较。[邻点加边](work/inequality/fill.md)在保留球面顶点时给出另一种归约。
* [共端谐波](work/thermal/terminal.md)、[平方半径](work/thermal/radius.md)及[条件圆周场](work/thermal/probe.md)给 $N\ge3$ 在**任意**正紧温度区间上 $M_\beta(h)-m_\beta\le Ch^\gamma$、$|m_{\beta'}-m_\beta|\le C|\beta'-\beta|^{6\gamma/(5+6\gamma)}$，$N=3,4$ 取 $\gamma=1/5220$，$N\ge5$ 取 $\gamma=1/8510$。见[整盒同点耦合](work/thermal/hamming.md)。若已知一端零磁化，[原单元的端点估计](../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md)指数更好。
* [双副本的球谐次数](work/inequality/weyl.md)、[双线配对](work/inequality/pair.md)和[等长变换](work/inequality/boost.md)给若干串联下的系数正性。[三向量并联](work/inequality/channel.md)与[两行插值](work/inequality/grid.md)给[任意串并联图](work/inequality/jack.md)上双副本两键差的逐系数非负性。任意图的两键比较仍然缺失。
* [双荷块磁化](work/thermal/two.md)将三、四分量在任意正紧区间上的撤场上界改进为 $C h^{1/1152}M_\beta(h)^{19/1152}$，$m_*$ 的温度 Hölder 指数可取 $1/961$。[横向表输运](work/thermal/transport.md)同时处理至多 $N-2$ 根横轴。
* 在任意有序点，按纵向纯态先取横向半径，再对条件方向图求压强。[冻结横向记录](work/thermal/frozen.md)给出加横场 $h$ 的压强增量为 $h^{6/5}$ 阶，[条件律](work/thermal/law.md)的任一块极限几乎处处有六次方指数尾。见[冻结变温](work/thermal/window.md)。冻结前的有序起点仍未能从这些指数识别。
* [斜轴冻结](work/thermal/oblique.md)区分条件 Ising 和更高维方向的响应。[三阶相消](work/thermal/third.md)给实际变温时各阶[归一化球谐](work/thermal/ratio.md)在有序紧区间上的 Lipschitz 界，尚缺靠近有序集边界时的控制。
* [简单圈分解](work/inequality/circuit.md)给有限多重图的系数正首项。[自避路](work/inequality/polygon.md)将每条路的修正写成同一随机图上的无边概率，其中每对顶点的连边概率恰为二次球谐。[首次返回](work/inequality/return.md)给出三分量 $\beta_*>0.6453$、七分量起 $\beta_*/N>0.2173$，可和侧的指数衰减对[任意诱导子图](work/inequality/exit.md)一致。对自由长方体和偶周期图，[十六步禁圈](work/response/pair.md)进一步给 $\beta_*^{O(3)}>0.651$、十一分量起 $\beta_*/N>0.2196$。
* [任意有限图的二次球谐](work/inequality/harmonic.md)给 $g^2\le (2\sqrt q+(N-2)q)/N$，$g,q$ 为一次和二次带状球谐的均值。特别 $q\ge g^4$。另有[直接边的谐波比](work/anisotropy/direct.md)及[四点交叉段](work/inequality/corner.md)。
* [擦圈后的禁配概率](work/inequality/erase.md)、[一个子格的度数表](work/thermal/side.md)和[稀疏随机点集](work/thermal/seed.md)给宏观圈的条件分拆及有限点抽样的极限。另见[弥散抽样](work/thermal/spread.md)和[稠密点集](work/thermal/dense.md)。
* [三分量定向图](work/thermal/spinor.md)及[宏观分拆](work/thermal/directed.md)给出与单次自旋相联的两向箭头表示，有[高分量投影版](work/thermal/projection.md)。[无限轨迹](work/thermal/trajectory.md)、[两次返回](work/thermal/return.md)、[局部切开](work/thermal/cut.md)得到[沿途占用](work/thermal/clock.md)与[容量](work/thermal/capacity.md)。
* [单点不同轨迹数](work/thermal/hit.md)及[逼近端点的取根律](work/thermal/palm.md)给出[点时间微分](work/thermal/pore.md)和[逐箭生成式](work/thermal/arrow.md)。[逐边插入](work/thermal/ribbon.md)把三分量定向图的权写成带状图的回路数和亏格。
* **一般图的一致高温区。** 存在绝对常数 $c>0$，任意有限零场铁磁图满足 $\max_i\sum_j J_{ij}\le cN$ 时，任意两点积的协方差非负。把两条不同非自环测量键加到正边图上，严格性等价于有经过两者的简单圈。[最短共同圈](work/inequality/gate.md)与[反序区间的换路](work/inequality/splice.md)处理任意长的圈和交错障碍，[收敛](work/inequality/uniform.md)与[累积量](work/inequality/cumulant.md)给出常数范围。尚未覆盖三维临界温度。
* [谱范数版](work/inequality/spectral.md)将该小耦合条件放宽为 $\|J\|_{2\to2}\le cN$。在行和条件下，[任意多小场](work/inequality/magnetic.md)和[任意齐次同向场](work/inequality/field.md)给出沿场磁化的逐键单调性。
* [能量恒等式](work/thermal/dissipation.md)和[开链的方向响应](work/thermal/contact.md)保留了真实温度导数中的正项。[方向律的一阶近似](work/thermal/tangent.md)可在无磁化发散点留下[局部一致的线性泛函](work/thermal/linear.md)。[两份高温图](work/thermal/urn.md)给逐个位置的颜色换接权。

* [斜轴的二值探针](work/anisotropy/oblique.md)对 $N\ge3$ 在任意正紧逆温区间给 $M_\beta(h)^{23/3}-m_\beta^{23/3}\le C h^{1/3}$、$|m_\beta^{13/3}-m_{\beta'}^{13/3}|\le C|\beta-\beta'|^{13/59}$。[热响应的幂和](work/thermal/entropy.md)给 $p'$ 的 Hölder 指数 $13/59$，并控制有序点 $\log m$ 的逐键导数的 $\ell^{72/13}$ 范数。[非均匀变温](work/thermal/profile.md)允许 $\ell^{72/59}$ 的真实耦合改变。
* [四分量正交双标架](work/frame/rotation.md)证明逐点正交时任意多条双副本差边的非负性，[四价混合](work/frame/mixture.md)说明把正交与平行标架混用时出现负项。另见[球面图的 Bethe 比较](work/inequality/bethe.md)、[单端响应比](work/inequality/ratio.md)及[逆距离幂图](work/inequality/conformal.md)。
* [整盒模长](work/thermal/round.md)和[小场穿过有限尺寸尺度](work/thermal/finite.md)在有序紧区间、二次幂边长 $L$ 给[周期压强常数项](work/thermal/casimir.md)。零场 $\log Z_L-L^3p$ 中的对数项为 $\frac{N-1}2\log(\rho L)$，$\rho$ 是体刚度。另见[前列根的速度](work/thermal/nodal.md)。
* [稀疏记录后的横向谱](work/anisotropy/spectral.md)、[局部增量](work/anisotropy/increment.md)及[三分量的算子上界](work/inequality/coupling.md)进一步限制可能的端点行为。

* [有序半直线](work/disorder/halfline.md)给所有 $N\ge3$ 在 $\beta\ge (N-0.112)G_0$ 时 $m_*>0$，$G_0$ 为单位正 Laplace 的格林核原点值。另有[逆谱的严格余量](work/disorder/massive.md)。
* [稀疏诱导子图](work/disorder/comb.md)与[周期图上的重入](work/disorder/reentry.md)给出等价判据。对 $N\ge3$，任意有限铁磁图两键非负，等价于所有最大度至多为三、保留键强度相同的连通周期立方格诱导子图都无磁化重入。若两键非负失效，也能取[密度趋一的周期图](work/disorder/dense.md)，在两个任意接近的相对温度上从有序变为指数混合，再回到有序。还不能推到实心立方格。
* [真键上添中点](work/disorder/contact.md)和[同圈真键的增量](work/disorder/bridge.md)研究零协方差的传播。[三分量半移幂权](work/anisotropy/projective.md)与[混合边势](work/anisotropy/power-temperature.md)覆盖固定图上 $N\ge3$ 的一类低温两键比较，圆周有反例，幂权与本题指数键不同。
* [零场稀疏方阵](work/disorder/resonance.md)给 $N\ge3$ 的场响应和磁化率判别。若有序，任意固定 $j$ 的第 $j$ 个加权逆矩阵奇异值至少为 $c m_* V/j$ 的概率下极限至少为 $c j^{1-N/2}$，见[体积尺度](work/disorder/singular.md)与[空间平均](work/disorder/extended.md)。[加场矩阵](work/disorder/chiral.md)和[两份行列式](work/disorder/split.md)给出[平稳零向量](work/disorder/kernel.md)以及[撤场后同一个矩阵的解](work/disorder/nullspace.md)。另有[扭转](work/disorder/plucker.md)、[同一行的协方差](work/disorder/spinor.md)和[添一行一列](work/disorder/adjoin.md)。
* [共端点](work/anisotropy/hinge.md)及[条件圆周高矩](work/anisotropy/clock.md)研究易轴响应。[分场三点](work/anisotropy/split-field.md)表明在纵场 $h=a+b$、$a,b\ge0$ 时，任一纵坐标与两份横向读数 $Y_aY_b$ 的协方差非正。见[同号腿删根](work/anisotropy/activated.md)与[所有原零点](work/anisotropy/exhaustion.md)。
* 对[两个负号](work/inequality/regular.md)，若已展开的平面多重图最大度数至多六，两标记共面，且 $N$ 是二的幂，[实 Pauli 展开](work/angle/face.md)给非负号。其它受限图见[圈电流](work/inequality/flux.md)和[四端路由](work/inequality/transfer.md)。
* [任意阶同号荷的两份行列式](work/inequality/frame.md)、[任一点的降阶](work/inequality/compress.md)与[关联矩阵](work/inequality/incidence.md)给任意图上的表示。[开迹调和延拓](work/thermal/route.md)和[额外闭圈](work/thermal/diagonal.md)把正场刚度与随机有向图上的[调和函数差](work/thermal/bridge.md)联系起来。
* [列估计](work/center/pair.md)、[终点两种记录](work/anisotropy/combine.md)和[延后揭示](work/center/defer.md)给 $N\ge3$、$m_*=0$ 时 $M(h)\le C h^{1/d_0}$ 及 $A(h)\le C h^{4/(d_0+1)}$，其中 $d_0=19-5\cdot10^{-7}$，$A$ 为沿场与横向分量的二次矩差。

* [余圈与树](work/thermal/forest.md)、[对称重数求和](work/thermal/laguerre.md)、[终点](work/thermal/target.md)和[三分量点时间](work/thermal/contraction.md)考察固定开路记录的读数。另见[两点密度](work/thermal/density.md)、[正场角响应](work/disorder/balance.md)、[反向空缺](work/disorder/circulation.md)、[两个得分](work/disorder/stereo.md)、[只读普通重数](work/disorder/active.md)与[指定路的反向闭圈](work/disorder/trail.md)。
* [指定根的可达集](work/inequality/anchor.md)、[各阶高斯行](work/anisotropy/wishart.md)及[两份 Fredholm 行列式](work/anisotropy/fredholm.md)给出 $N\ge3$ 的平面源表示，后一式要求每个连通分支上都接有正场。四分量还可用[三角坐标](work/anisotropy/triangular.md)及[酉群积分](work/anisotropy/unitary.md)。[独立集的一次延拓](work/anisotropy/side.md)适用全部 $N\ge3$。更多见[易轴与小场](work/anisotropy/README.md)。
* 三分量的两键比较可改用[合并行](work/inequality/occupancy.md)或[有向圈](work/inequality/martin.md)。[仿射边的链缩并](work/inequality/affine.md)对 $N\ge3$ 给出每个双连通块圈秩至多三时的两键正性，指数边拆为许多仿射边后会超过这一限制。


**标记高斯与两键比较。** 设 $A$ 为 $n$ 阶逆 $M$ 矩阵，$p_S=\operatorname{per}_\alpha(A_{S,S})$。对一般有向图，[两条路径](work/permanent/bridge.md)和[固定阶首项](work/permanent/scale.md)给出 $\alpha\ge n+13$ 时 $p_S$ 对数超模，回答了 [Sra 第 4 节问题 (c)](https://hexagonmath.org/pdf/2610.00727v1#page=6)。通过[条件核](work/permanent/kernel.md)、[路径次序](work/permanent/order.md)和[多次相交](work/permanent/excess.md)，在充分大的 $\alpha$ 时得到精确充要条件
$$
         n-2\le\frac{\log(1+1/\alpha)}{-\log(1-1/(\alpha+1)^2)}.
$$
对称情形则有[中心化的复扰动](work/permanent/tilt.md)、[远距离误差](work/permanent/distance.md)与[两键响应](work/permanent/symmetric.md)。任给固定 $K$，当 $\alpha$ 充分大且标记数不超过 $K\alpha$ 时，两条任意对称边有非负响应，对鞍点的相对误差为 $O_K(1/\alpha)$，包括任意弱联系及重复标记。[粗界](work/permanent/rough.md)和[指定导数的递推](work/permanent/moment.md)将对称逆 $M$ 矩阵的对数超模充分条件改进至 $\alpha\ge Cn/\log(2+n)$。要由[等价定理](../ising-to-o-n/work/continuity/permanent.md#等价定理)得到球面两键比较以排除重入，仍需固定 $\alpha=N/2$ 后放开标记数。

## 大分量

令 $G_0$ 为三维正格点 Laplace 算子的无质量格林核原点值。[临界平移](work/large/shift.md)得到一个以收敛积分给出的常数 $\sigma>0$。对 $\beta\in\mathcal D_N$ 且 $\beta\le NG_0$，
$$
       \beta m_*^2=\beta-NG_0+\sigma+O(N^{-1/1000}).
$$
因此 $\beta_*$ 和有序集的**每个边界点**均在 $NG_0-\sigma\pm C N^{-1/1000}$ 之内。[半径归纳后的共同窗口](work/large/half.md)对每个固定 $\epsilon>0$ 给出
$$
  |\beta_*-(NG_0-\sigma)|+
    \sup_{\lambda\in\partial\{m_*>0\}}|\lambda-(NG_0-\sigma)|
                                  \le C_\epsilon N^{-1/2+\epsilon}.
$$
[越过原有指数](work/large/beyond.md)进一步把上式右端改为 $C N^{-1/2-\eta}$，其中 $\eta>0$ 是绝对常数。特别是 $\beta_c-\beta_*\lesssim N^{-1/2-\eta}$。目前给出的 $\eta=10^{-13}$ 只说明方法可以越过这个指数。尚未排除固定 $N$ 下窗口内有多个阈值。

[邻域估计](work/large/nearby.md)及[穿过窗口](work/large/crossing.md)给如下推论。取 $t=t_N\le C$，$t N^{1/2+\eta}\to\infty$。在 $\beta=NG_0-\sigma-t$，无限格点磁化率 $\chi\sim N^2/[G_0(4\pi t)^2]$，轴向指数衰减率 $\tau\sim4\pi t/N$。在 $\beta=NG_0-\sigma+t$，$\beta m_*^2\sim t$。若 $\beta\ge\beta_*$ 后再出现可和点，必须有 $\chi\gtrsim N^{3+2\eta}$ 和 $\tau\lesssim N^{-3/2-\eta}$。以下 $\lesssim_*$ 允许乘固定的 $\log(2N)$ 幂。

* [窗口首根](work/large/window.md)和[有指定远腿的全阶累积量](work/large/cumulant.md)适用于任意有限零场铁磁图。任意 $k$ 个点积的累积量为 $O_k(N^{1-k})$，并可从中另提一个指定标签到其余标签的二点之和。
* [三标签平均](work/large/average.md)与[响应方程](work/large/response.md)利用反射平移在局部方程中同时控制二、三点积的累积量。[加权迭代](work/large/bootstrap.md)记录只用四阶输入的较弱路线。
* [多对数窗口](work/large/mass.md)先将二点与无质量格林核的偏差压到 $O(\log^{30}(2N)/N)$。[三点积项的主部抵消](work/large/cancel.md)把响应方程的控制范围推过半径 $\sqrt N$。[比较两个远点](work/large/difference.md)消去共同的局部修正，给出可用于精确平移的误差。
* [光滑远端方程](work/large/smooth.md)和[可和侧定标](work/large/scale.md)不要求发散。[双窗口测试](work/large/weak.md)、[反射抵消](work/large/reflect.md)和[零频定标](work/large/width.md)先至 $N^{-3/20}$。[局部化](work/large/outer.md)及[两圈内部估计](work/large/inner.md)给出[四分之一次幂界](work/large/quarter.md)。[局部修正](work/large/site.md)、[离开原点的响应](work/large/off.md)与[移动内测试](work/large/move.md)将相对误差再压到 $O_*(N^{-8/5})$，也允许有序点，得到[两侧空间二点估计](work/large/bulk.md)。[连续插边](work/large/star.md)、[两个宽窗](work/large/broad.md)和[中间半径](work/large/radius.md)再至 $O_*(N^{-5/3})$。

* 在[三分之一次幂](work/large/third.md)以后，[未归一的两端](work/large/joint.md)和[局部常数相消](work/large/local.md)给局部误差一个额外的距离倒数。[偏移星](work/large/offset.md)、[宽窄两窗](work/large/nested.md)和[反射差的卷积](work/large/extend.md)得到[八分之三窗口](work/large/eighth.md)。最后[归纳输入](work/large/induct.md)、[窄内窗](work/large/tight.md)、[宽内窗](work/large/loose.md)及[归纳闭合](work/large/propagate.md)把测试半径推进到 $N^\lambda$，允许任意固定 $\lambda<1$。
* 在零磁化发散点，[加宽近区](work/large/reach.md)和[活动窗扣除截距](work/large/gain.md)先处理有标签的平移。[宽插入窗](work/large/cluster.md)、[小插入窗](work/large/disperse.md)与[固定标签](work/large/short.md)提供三个尺度的估计。另用[真实参考边](work/large/reference.md)消去共同局部项，再作[双窗](work/large/excess.md)及[远端比较](work/large/surpass.md)，可达半径 $N^{1+\gamma}$，$\gamma>0$。回到原点还需[平方根半径上的环带估计](work/large/annulus.md)。

**温度响应。** 令 $S_a(z)$ 为每条邻边分半后，位置 $z$ 对 $\log g(a)$ 的对数热响应。不可和点不用分母下限，见[远源范围](work/large/length.md)。[单端正号](work/large/sign.md)用到任意小于一次幂的半径，有序点允许 $a\to\infty$ 读出 $\beta m_*'/m_*$ 的绝对可和分解。[普通边的宽平均](work/large/ordinary.md)、[格点平方](work/large/square.md)与[三点恢复](work/large/triangle.md)给出
$$
 S_a(z)\asymp\frac{|a|^2}{(1+|z|)^2(1+|z-a|)^2}>0
 \quad\big(1+\min(|z|,|z-a|)\le N^{-\epsilon}\min(N,N^{1/6}|a|^{5/6})\big).
$$
对 $1\ll |a|\le N^{1-\eta}$ 且 $0<\epsilon<\eta/6$，此区域的和为 $(4\pi\beta/N+o(1))|a|$。在 $|\beta-NG_0+\sigma|\le N^{-2/5}$，[移动位置](work/large/mobile.md)与[更宽的近端正号](work/large/extra.md)将 $|a|\ge N^{1-\gamma/100}$ 的正号半径提高到 $N^{1+\gamma/5}$，其中 $\gamma=10^{-12}$，可和时另要求 $g(a)\ge N^{-14}$ 或文中的指数长度条件。尚缺外部的符号和大小。

**周期盒的变温。** [真实平均矩阵上的方差](work/large/variance.md)和[零频响应](work/large/zero.md)在 $N\ge C L^3$ 时给出 $\chi_L$ 在整个温区的逐键严格正响应。[分组累积量](work/large/bipartition.md)、[水平穿越](work/large/level.md)和[较低水平](work/large/periodic.md)先推至边长平方附近的分量数。对充分大的 $L,N$，若 $L$ 为偶数，$L\le N^{1+10^{-6}}$，则任给 $A\ge1$，在 $A^{-1}L^2\le\chi_L\le A L^2$ 有
$$
        \partial_{ij}\chi_L\asymp_A (1+|i-j|)/N>0\quad(i\ne j).
$$
[这个范围内的每个水平](work/large/over.md)均只从下往上命中一次。[过渡曲线](work/large/profile.md)还给出磁化率、温度斜率与磁化平方的极限分布。推导先用[常数模探针](work/large/torus.md)、[移动插入](work/large/recenter.md)与[校准](work/large/calibrate.md)达到[线性乘对数幂](work/large/linear.md)。再用[三标签主项](work/large/wide.md)、[远端比较](work/large/compare.md)、[固定两端](work/large/sweep.md)和[误差的变化](work/large/slope.md)。这里还不能固定 $N$ 后放大 $L$。

**任意边界。** 固定 $|\beta-NG_0|\le C_0$，包括所有候选阈值。写 $M_N=\sqrt N/\log^4(2N)$，$r=\min(R,M_N)$。[拼合小盒](work/large/patch.md)及[连续格林核唯一性](work/large/liouville.md)给半径 $R$ 盒中[任意外自旋的内点估计](work/large/limit.md)，
$$
 \left|\langle s_i\cdot s_j\rangle-U(i-j)/G_0\right|
       \le C\min(1/r, |i-j|/r^2),\qquad i,j\in Q_{R/2}.
$$
[整格逐点输运](work/large/transport.md)给任意两个无限体积 Gibbs 态的一个共同耦合，使每个点的均方根距离都至多 $C N^{-1/4}\log^2(2N)$，采用单位自旋的欧氏距离。推导先用[不齐次鞍点](work/large/gram.md)和[任意边界的方差](work/large/boundary.md)达到 $N^{1/3}$，再用[局部能量](work/large/interior.md)和[小盒远点误差](work/large/cell.md)越过这个尺度。

[点积涨落](work/large/fluctuation.md)和[方向差](work/large/direction.md)在固定窗给 $\sqrt N$ 倍的中心化点积及指定有限多个坐标的自旋差的联合高斯极限，总变差误差 $O_F(N^{-1/4}\log^6(2N))$。此处允许任意 Gibbs 态。尚未在放大后的单个方向上控制共同偏移，以上各界也都留有固定 $N$ 余项。

## 无源记录与数刚性

[全格净次数](work/record/rigidity.md)给两个目标提供同一份概率表。每条边把角权写成非负 Fourier 系数的平方和，读平方项标号和各点的净次数。记全格律为 $P$，只平移次数。Hellinger 亲和度满足

$$
         G(x)=\mathsf A(P,P+\delta_0-\delta_x),\qquad
         m_*=\mathsf A(P,P+\delta_0).
$$

证明反向时在两份赋值上分别按同一个表出发，作逐次可逆荷移动，再用压强的熵下界。另有[全格条件独立](work/record/conditional.md)。在零磁化点，任一有限集的净次数总和几乎必然由全体标号和集合外次数决定。

对任意 $N\ge2$，[平面次数](work/record/plane.md)及[条件可取值](work/record/tolerance.md)使用对称 Bessel 展开和沿第一轴撤场的态。记录包括其余 $N-2$ 个实坐标。在零磁化点，给定这些坐标及有限窗外次数，内表恰好能取某一个总和之下的全部整数表。在有序点则能取所有整数表。每一允许的有限荷平移都有正的密度平方根，其一、二阶矩给出角关联。[局部方程](work/record/local.md)给出位移密度的三角比较，还说明三维的零磁化记录不能通过常系数线性预测实现数刚性。

[同号移动](work/interface/shift.md)给出逐个记录的次乘性和有序时块平均的下尾。[中性移动的矩](work/interface/moment.md)把有序等价为 $R_{\delta_i-\delta_0}$ 在某个 $2+s>2$ 阶矩上一致有界。[两种移动](work/interface/walk.md)及[最近邻位置链](work/interface/trace.md)给出有序与冻结记录下最近邻链暂留的等价。暂留性尚不能随温度比较。[二次平移](work/thermal/axis.md)和[近邻平移](work/thermal/bond.md)给出 $N\ge3$ 时相应的加权亲和度的幂次误差。

[开边判据](work/interface/flow.md)使用 Fejér 平方展开。若在零磁化点的平移不变参考态中，将无源整数流的非零流边全开，零流边以 $I_1(\beta)/I_0(\beta)$ 独立打开，所得图无无穷簇，则任意 Gibbs 态相同。数刚性只说明给定全部其余记录后不能以正概率移动净次数，仍须与组合上不存在移荷通路的条件区分。[一单位移荷](work/interface/defect.md)给出该容量表上的可达集和翻转链的位置常返。

[两份自由有向流](work/interface/dual.md)给出另一个 XY 充分条件。两份独立无源 Taylor 展开中任一方向有箭头就开边，若并图无无穷簇，则任意 Gibbs 态相同。[有限尺寸试验](work/interface/bond.md)不能判定临界无穷簇。

[分段热流](work/interface/bridge.md)、[中点流](work/interface/transport.md)及[场重数递减](work/interface/field.md)在次数表上实现随强度变化的预测与流。[两条开迹](work/interface/field-switch.md)读场重数之差。[冻结电网](work/interface/volume.md)在零磁化时即使用似然比作顶点质量仍然常返。[停时测角](work/interface/exit.md)用另一种可调整边强的观测。

[普通流的着色](work/xy/color.md)和[给定中点的条件核](work/xy/kernel.md)在 $\beta_\chi\le\beta\le\beta_c$ 给出 XY 的对称拆分后从固定窗到距离 $r$ 以外的条件混合系数，均值上界 $C r^{-1-\epsilon}$。另有[继续披露](work/xy/phase.md)和[有符号边](work/erosion/signed.md)。

[四轴二部行列式](work/center/determinant.md)、[双平面绕数](work/center/winding.md)及[两槽删除](work/interface/minor.md)保留场角及化学势响应。[辅助方阵](work/interface/reservoir.md)可读一般图上任意有限分量的中性荷。

## 临界边界

XY 可在[任意部分振幅](work/rim/reveal.md)之后[逐点计总费用](work/rim/account.md)，还可比较[异色局部与远端](work/rim/opposing.md)和[保留空圈](work/rim/aperture.md)时的相对密度。整面无空圈时，[四号约束](work/rim/relay.md)保留了多点换色的障碍。

临界 XY 的自由参考图可以在一批相隔足够远的[小盒中拆分两色振幅](work/rim/island.md)，远端的完整自旋联合律所付总变差只按小盒的大小比和位置计，不含每盒点数。相邻小盒的汇合尚缺。对互补高斯观测，[重选像空间](work/manyaxis/lastreport.md)使保持两个事件的相对概率时只余一维报告。

[分离多窗](work/rim/cluster.md)允许二至四分量真正读取各个窗口内的全部自旋，每个奇窗至多留一枚标号。对临界 XY 的[自由参考态](work/rim/trace.md)，保留整张远截层的两色开闭、振幅及 $o(R^p)$ 处指定自旋，$p>1$，内窗给定不同角表所致的报告总变差仍趋零。还没有把它换成任意确定性外界。

[少数锚点的比较](work/manyaxis/fewsigned.md)允许磁窗的较少一方有至多 $d-2$ 个位置，[分隔集](work/manyaxis/isthmus.md)还允许删锚后每个分量分别用一根不同的非负窗。[单列算子](work/manyaxis/localhessian.md)在小盒内可取任意 Hessian，未得到跨越全图的求和。

XY 若在临界还有其它 Gibbs 态，无穷多份只共用平方振幅的独立普通开闭必须在尺度极限中[共同含有横越整环的连通紧集](work/boundarylift/trace.md)。这里的交集只在尺度极限中要求，不要求同一条离散开路。

在六、七分量的普通自由盒定心中，[一层同表双副本](work/centerlift/single.md)的增压与最优实场等价。进一步可只数[齐次场的热点](work/centerlift/homogeneous.md)，其中中间高度的计数压强仍缺。

沿自由盒定心，新增[加列预测](work/centerlift/column.md)及[无权梯度放大](work/centerlift/rough.md)两项必要条件。另一边已将三张平面的充分条件归结到[单层高频观测](work/centerlift/noise.md)的附加信息。[六次谐波的二次体增压](work/centerlift/six.md)将所需幂降到严格大于 $1+33/68$。

**接线与定心。** XY [两色线网](work/wall/wire.md)可在保留有限批正接线比的条件下改键。[半侧截长](work/wall/detour.md)和[镜像位置判别](work/wall/orientation.md)限制了双切环异常，尚未控制完整切面。普通自由盒的[双向停止](work/centerlift/stop.md)给出中心异常的另一项必要代价。

[张满全部坐标的实场](work/sign/solid.md)也可隔离任意外界，只要求隔离层各处有局部共同正投影。回到零场 $m=0$，[交叉两份外界](work/sign/layer.md)把完整内盒逐点对数密度比限制在 $O(R^{2-\alpha})$，其中全分量可取 $\alpha=3/61$。这仍是增长的界。[一轴投影](work/sign/shadow.md)另需外号可用。

[实际接触的条件矩](work/sign/tail.md)在三分量及 XY 中允许先揭示一号无穷簇。[单号开边再喷洒](work/sign/directed.md)进一步只保留同号有限簇作为中间通道。也可只在[预定稀疏匹配](work/sign/pivotal.md)上借用[另一轴的二点正簇](work/sign/rotate.md)。另一方面，[冻结自由盒磁化率](work/resample/box.md)在任意外界的无序发散点给全部有限分量的体平均下幂。两类读数仍未排除固定原点的异常。

自由盒结果与任意 Gibbs 态的结果分列。此处均可在 $m_*(\beta)=0$ 使用，特别包括 $\beta_*$ 与 $\beta_c$。

[XY 中性荷的统一间隙](work/neutrality/marked.md)允许荷量无上界。[定量空间旋转](work/neutrality/rotation.md)适用于全部 $N$ 的零场无磁化周期极限。[空间差分](work/neutrality/difference.md)将 XY 异态中一处删星代价的下界传到其它位置，按距离至多损失八次幂。

**实际接触。** 对 $N=2,3$ 在零磁化时的任意 Gibbs 态，只要一根预选轴的异号无穷开簇间最近邻接触边数有有限期望，这个态就等于参考态。见[两组同号源](work/sign/wall.md)、[壁探针](work/sign/probe.md)及[三分量的含洞图](work/sign/hole.md)。若有互奇态，[任意正喷洒](work/sign/mesh.md)后两号无穷簇必有逃逸连接。只要求几乎必然有限时有[全部异号点对分离](work/sign/distance.md)，尚需控制固定位置。

**任意外界。** 对每个固定有限 $N\ge2$，在 $m_*=0$ 时，[稀疏输运](work/sampling/sparse.md)和[带权采样](work/sampling/surface.md)给出某个 $\sigma>0$，可统一取 $9/10231$。任意两份 $Q_{4R}$ 的 Gibbs 核混合在 $Q_{2R}$ 的相对熵至多为 $C R^{2-\sigma}$。在 $Q_R$ 内任取远多于 $R^{2-\sigma}$ 个中心，固定窗总变差的平均以及[给定投影后的正号磁化和实际长臂概率](work/sampling/cluster.md)均趋零。没有排除孤立异常。
**符号簇。** [无无穷开簇的投影方向](work/sign/subspace.md)构成线性子空间。[平方投影亏量](work/sign/plane.md)与[有限标记核](work/sign/sweep.md)给[三分量的一根轴判据](work/sign/hemisphere.md)。实际符号图一根轴没有异号无穷簇共存就能识别任意态。一个闭半球内的外自旋可随盒变化，中心固定窗仍一致收敛。[四分量](work/sign/partial.md)可用一根无无穷簇的轴加另一根不平行的无共存轴。[中性删点](work/sign/neutral.md)也能识别三、四分量，四分量外界可在某三维子空间中取一个闭半球。另见[逐点削弱的均值张成空间](work/sign/mean.md)。缺口是没有轴假设的任意态。

任意外角的后续结果汇于[固定中心与任意边界](work/center/status.md)及[界面分析](work/interface/README.md)，包括[无限稀疏点的真实角度](work/center/holes.md)、[薄层的条件尾平凡](work/interface/wall.md)和[相位改权](work/center/phase.md)。

* [稀疏点集的输运](work/interface/code.md)与[局部收敛和熵密度](work/interface/local.md)及[三、四分量版](work/interface/block.md)可用于不连通的点集。XY 若有异态，则每个单一谐波的全体点位联合律在任意有限窗外都能区分它，见[对称化识别](work/erosion/projection.md)。另有[局部正交向量](work/interface/score.md)。
* **固定中心。** [易平面增压](work/center/easy.md)结合[两平面交换](work/center/exchange.md)把普通自由立方盒全列收敛扩到 $N\ge16$，[二值探针](work/center/probe.md)和[平方根信息界](work/center/precision.md)再至 $N\ge14$，[双重方差缺口](work/center/deficit.md)再至 $N\ge12$。[高斯热流](work/centerstep/heat.md)和[多副本中的角配分转移](work/centerstep/transfer.md)使[五张平面](work/centerstep/center.md)足以定心。再用[真实偏移的逐边指数矩](work/response/trace.md)、[叶模长演化](work/centerstep/drift.md)、[大计数的净流尾](work/response/passage-angle.md)和[带分母的相位预测](work/oneaxis/branch.md)，[四张平面](work/centerstep/move.md)已足以定心。结合已有 $N\le4$ 的结论，研究稿余下 $5\le N\le7$。推导要用[两点二次谐波](work/center/product.md)和[逐点撤去记录](work/center/leave.md)。前期[投影输运](work/center/metric.md)、[保半径方向更新](work/center/window.md)结合[部分记录](work/center/sparse.md)、[揭示估计](work/center/reveal.md)、[磁化幂界](work/center/thinning.md)和[低频曲率](work/center/charge.md)，将 $N\ge852$ 扩至 $N\ge374$。另有[条件角增压的导数](work/center/score.md)。
* [保留一根轴](work/center/boost.md)、[奇数分量](work/center/odd.md)、[实场转向](work/center/turn.md)及[单向输运](work/center/oneway.md)考察固定中心估计中未用尽的半径。亦可[移走偏移圈](work/center/erase.md)再读剩余零场图。
* [整倍荷表](work/centerstep/repeat.md)允许有限图任意分量数及有荷背景。在三维零磁化点，$N\ge4$ 时给出实四次谐波增压 $O(|t|^{3/2})$。另见[单向半径均方费用](work/centerstep/cost.md)、[中心化高矩](work/centerstep/group.md)和[两类探针](work/centerstep/detail.md)。
* [二次谐波各阶矩](work/center/cycle.md)、[逐点分母](work/center/site.md)和[多次扫描](work/center/sequence.md)在 $N\ge4$ 为易平面增压估计给出 $Q>104/5$，尚不足以再降一档分量数。[正交端的虚轴极点](work/center/pole.md)只需跟踪向原点移动的部分。
* **XY 任意边界。** 若存在异态 $\eta$，则[删去整盒的配分比](work/radial/growth.md)满足 $L_\eta(Q_r)/r^{2p}\to\infty$，$p>1$ 与普通二点的严格幂相同。全格参考态中[有方向的补边](work/radial/tilt.md)或[整张指定方向表](work/interface/slope.md)从 $Q_r$ 出发，可达集有限的概率都必须为 $o(r^{-2p})$。还可允许[少量出容量](work/radial/port.md)。直接改成一份普通流的无向簇有[有限图障碍](work/radial/cycle.md)。
* [普通链的谱条件](work/radial/potential.md)给不同 XY Gibbs 态的两份径向配分比所必需的放大程度。对任意 $N$，[高斯分离层](work/interface/fisher.md)与[正交子空间](work/interface/matrix.md)用相对 Fisher 信息描述非唯一所需的熵变化。
* [锥内外场](work/inequality/wedge.md)在 $N=3,4$ 时允许外自旋在共同三维空间内，并落入两根一致不共线的轴给出的闭半球之交，得到固定窗总变差收敛。XY 任意角还有[壳层熵](work/interface/layer.md)和[异号截口](work/interface/door.md)的必要条件。
* **一个平移周期。** [局部化学势](work/rod/box.md)和[连通集的角曲率](work/rod/path.md)给出[单周期唯一性](work/rod/line.md)。所有 $N$ 的零场有限铁磁图可逼近态，只要在某个非零格向量平移下不变就等于参考态。也允许在外部沿 $N-2$ 个轴加任意实场，另一轴加非负场。更一般地，任意连通 $n$ 点集上，局部偏差超过固定正数的位置数一致为 $o(n)$。这还允许孤立偏差，且没有去掉可逼近性条件。
* [外部保留一根符号轴](work/interface/free-axis.md)已能得到上述单周期结论，覆盖同一闭半球内的任意外自旋。对**任意**单周期 Gibbs 态 $\eta$ 和每个固定轴，两个相反符号无穷 FK 簇共存的概率等于 $\|\eta-\pi\|_{\rm TV}$。[全自旋熵](work/center/whole.md)与[超平面密度](work/interface/screen.md)还给一轴外图在连通 $n$ 点集上的相对熵 $o(n)$。
* [连通集上的指数偏差](work/interface/sample.md)允许一轴外图和逐点不同的全自旋局部测试。由此对任意外界得到[异号作用下界](work/interface/signal.md)、[多臂](work/interface/arms.md)及[变轴截口](work/interface/turn.md)必要条件。
* [穿出簇的指数矩](work/interface/crossing.md)与[单色冲突](work/interface/quadrant.md)把 XY 的一项困难缩至两色同时有正负号时的配分代价。在端点具有共同振幅时已有常数比较。[条件横向谱](work/center/coarse.md)另处理易平面压强估计中的高磁化部分。
* **轴向判据。** [内盒与全格同场比较](work/interface/pin.md)对 $N\ge3$ 只需在一列场强上控制相关体积，并只要求所考察的 Gibbs 态具有特定的轴向非负性。未证所有态均满足该条件。
* **任意态的约束。** [冻结符号的相对熵](work/interface/cut.md)给无穷远任意割上的必要代价。[平面次数表](work/interface/degree.md)允许任意确定性外自旋。若有异于平移不变参考态的纯态，则次数正的诱导图上几乎必然有任意多条顶点不交的无穷路。后一个结论对 XY 不附加假设，$N\ge3$ 需文中的正场条件。
* **自由长短柱。** [合并记录](work/center/merge.md)与[圈抽样](work/center/loop.md)表明某些少量信息已足以辨别两柱。[边次数](work/center/occupation.md)给出条件图，[径向原函数](work/center/primitive.md)与[高斯边观测](work/center/edge.md)允许五分量只读一轴的带噪信号。尚缺相应的熵上界。
* **整格识别。** 对 $N\ge5$ 零场可逼近态，[留圈访问次数](work/center/visit.md)与[连续分拆](work/center/clock.md)各自保留它与平移不变参考态之间的[整格总变差](work/center/tail.md)。五分量时可以只读每点一个访问次数。
* [只读删空连通集后的中性角矩](work/interface/neutral.md)进一步缩小单周期判据。[条件角曲率的指数矩](work/interface/tilted-rod.md)与[薄层角平移](work/interface/surface-gauge.md)允许逐点转角。[两色交比](work/interface/rank.md)另有二元方程表述。
* [只在薄层一面随机揭示](work/interface/probe.md)与[逐层反演](work/interface/unfold.md)给定条件律的极端性和有限厚度版本。[两平面边缘约束](work/center/marginal.md)考察普通自由中心。对 XY，[正场刚度](work/interface/stiffness.md)在全部 $0<\beta\le\beta_c$ 给 $\rho(h)\le C h^{2\delta^2/(4-\delta+\delta^2)}$，其中 $G(x)\le C(1+|x|)^{-1-\delta}$。
* [漏掉整层](work/interface/sheet.md)在 XY 的 $\beta\le\beta_c$ 给出固定其余全部自旋后的单层一致指数混合。[零温投影](work/interface/projection-round.md)、[保留空轴](work/interface/spare.md)、[转向导数](work/interface/turn-source.md)和[反号接触点](work/interface/terminal.md)比较一轴及两轴反号的配分损失。还有[环带选取](work/interface/surface-power.md)和[反射两端差分](work/interface/longitudinal.md)。
* [单色反号的混合响应](work/angle/mixed.md)对任意 $N\ge2$ 的球面锥源图给出无对数的两组混合累积量界。在普通圆周图，[两组同转的第一余弦系数](work/angle/quarter.md)与联合损失只差一个对数，按全正图协方差估计时还多出异色项。已有[逐点变场](work/interface/resilient.md)、[半平面自同构](work/interface/mobius.md)与[正交组有足够接触](work/interface/cone-source.md)时的上界。
* [四组场逐点放大](work/interface/amplify.md)限制单色反号代价很小、两色反号代价很大的图在转角直角附近的响应。
* 若有 XY 异态，[从两点亏损生成的无穷路](work/interface/escape.md)沿途必须有可和的逆配分比，[带符号的访问](work/interface/signed-clock.md)进一步只看点积负的位置。参考图的另一种[正核](work/interface/vacancy.md)保留了零次项。更多见[任意边界索引](work/interface/README.md)。
