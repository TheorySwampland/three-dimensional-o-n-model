# 从四点亏损到首达点和强场余图

**研究推导，待复核。** 以[交接页的临界态和记号](../HANDOFF.md#入口)为准。所有格距极限都在固定温度的偶周期热力学极限以后取。后续材料的起点是[续稿](../continuation/README.md)，其中[单窗判据](../continuation/decay/one.md#一个预先固定的体窗即可)把问题化为任一固定非负非零光滑体窗的单轴方差单位亏损 $d_R$ 有正上极限。目标仍未闭合。

## 零场与增长

* [块二次倾斜](block.md)证明对每个固定有限 $N\ge3$，$\neg\mathrm W$ 等价于块二次倾斜在临界剂量的方差放大倍数有有限下极限。条件高斯自由场定理的 $L^{-5}$ 方差正极限前提在指定态不成立。[相对平坦的磁谱](../newton/slice.md)给出用自身方差时一种高斯子列的充分条件。
* [两处首交](../returnpath/power.md)和[两种门槛](../returnpath/peak.md)给全部分量 $p\ge13/12$，[近点对](../returnpath/gap.md)和[两次调号](../newton/tenth.md)进一步给 $p>1.112$，[打包割](../returnpath/packing.md)和[保住跨距](../returnpath/switch.md)给 $x,p>1.12$，[可见旋转流](../fock/border.md)和[同一配法](../returnpath/midpoint.md)在全部分量给 $p\ge9/8$，[正向截断](../newton/cap.md)给 $25p\ge 9+12x$，当 $x=2$ 时[真迹算子](../newton/limit.md)给 $p\ge15/11$。都不用 W。W 下[回归纪录](recurrent.md)可在两个尺度方向取同一增长幂。[镜像窗](gap.md)给三、四分量的充分条件，只需比较真实触面和单层线性预测。
* [首达点前方](../continuation/first.md)已将 W 下的归一近场上界压至 $O(r/\sqrt{\Phi(r)})$，同时给出连续换时反例。[真实前缀和面终点](../overlap/prefix.md)在 $\rho<2$ 时保留首达入步，给出联合密度比较。[面终点的幂尾](../overlap/face.md)改用独立面积作参照。[跨面桥的两阶占时](../fock/clock.md)恰好读出线性预测方差。[首达报告及面格点终端](../nullcone/conditional.md)可同时保留未动侧的占用。[指定次序](../nullcone/shuffle.md)与[分段抽样](../nullcone/interval.md)允许联合读出更多真访。尚无匹配的近场下界。

* [弱报告复原](noisy.md)把真面预测写成薄带上的光滑函数，给全部微分阶数的合计费用。[回归积分](pulse.md)把多质量的必要条件压到小实场下扣去二次项的后验四阶。[预定带外窗](../overlap/outside.md)可撤去回归，[停读](../overlap/pass.md)给出异常点的长连通段。

* [同尺度化学势](chemical.md)控制整张磁根表的尾，宽纪录上 $R d_R\to\infty$。若 $p<3/2$，[二荷频带](../nullcone/band.md)还给正幂增益。
* [精确磁窗](project.md)以任意小的光滑扰动允许精确同时读取任意固定数目的全色薄带坐标。接入[剩余的一维报告](../fock/mode.md)和[穿带桥检验](../overlap/ridge.md)。

* [两道割](seam.md)用格边布朗桥把两个独立预测的梯度平方和同时控制住。磁红外振幅消失迫使分离端点的删桥报告密度平方发散。另见[实际协方差的积分三角界](../schur/symmetric.md)与[终时真桥上的四阶检验](../overlap/survivor.md)。

* [弱薄壳](shell.md)允许删去端点小球。[只读部分分量](radius.md)精确留下内部振幅项。[读出穿边荷数](charge.md)则使两半的可见坐标独立，穿边后验正反之差的平方由原图四点给出。
* [单个格胞的过环](../flux/law.md)在 W 及非牛顿典型回归时无有限极限二阶矩。对连续报告，另有[旋转轴的二阶费用](../overlap/tangent.md)和[三色反对称估计](../schur/curl.md)。

* [半格首穿](landing.md)用只穿一次的原图质量控制一半，允许在两侧使用不同强度的高斯割。[首段产生算子](create.md)可在同一桥上从两头读取任意前缀。[真面加荷](translate.md)允许变动一份预定磁窗选中的真实角端，另见[同总荷移位](../schur/rotation.md)。如何换成首达权尚未解决。
* [直角盒的越面超额](../overlap/excess.md)在磁谱总质量无穷时给跨越正深度而定标时间为零的真路。[旧时间](../blocktilt/side.md)靠近首达位置时，可作单侧换窗。

* [全空间续接](../overlap/land.md)和[联合前缀](../largefield/joint.md)保留入口以前的占用，允许给两条桥独立加势。[多条桥的逐格估计](../largefield/mesh.md)允许同时选择每条桥上的实际位置。
* [槽上的开路](slot.md)可改用[整组禁槽](ban.md)，不改任何边权。[一根共同方向](bundle.md)给跨组秩一的证明。[多份方向](mode.md)同时删步时只需报告维数小于 $N$，且每块共用一份磁窗。[高斯回归](score.md)给解除维数限制的一条充分条件。

* [未来点的早段费用](future.md)、[扰动高度下的整体变差](front.md)和[条件子空间](subspace.md)把任意分量的首达问题接到初始角图。还需控制初图算子和活动端响应。[首根整列对齐](../returnpath/align.md)与[有界时段冻结](../returnpath/freeze.md)限制了上冲时的预报。
* [真首达的条件能量](atom.md)说明上冲时首次可见入口不能有原子。[两块矩阵势](switch.md)在宽纪录上一刀切开两侧，允许在旧侧读时间。另加可积纪录及牛顿核，[整条条件续路](restart.md)在任意固定分量恢复布朗律，给出微观前缀后仍成立，允许真点起步及全空间终窗。

* [两刀与跳跃](visible.md)、[两张圆周](planes.md)、[同一带场圆周](../duplicate/angle.md)及[首次可见标记](../duplicate/visible.md)在全部分量 $3/2<\rho<2$ 的宽纪录上给出任意真实停法后的整条可见续路。[额外首根](../largefield/jump.md)只可能在可见跳跃中出现。[跳跃穿层](slab.md)控制一段真实路径在全部空间中心的最大响应，用两级球平均的正差可以只付被测区域的体积。

* [整批辅助桥](guest.md)允许在上述任意停法中给出固定多条完整辅助桥。[真实轨迹恢复](restore.md)在任意单一质量的宽纪录上给出真实路径的一致收敛，含全部微观前缀后的条件律，允许从一枚格点起步。一般有跳时另见[短段预报](../duplicate/suffix.md)。
* [固定穿边荷数](type.md)的指数项是非负双线性型。未动侧[方差恢复](distance.md)及[格点成对恢复](pixel.md)对任意多项式批量同时成立。[两层单轴增边](average.md)先给有平方和代价的反平均值，[逐点停报](clock.md)去掉这份代价，故在全部宽纪录上能把任意弱外端的盒平均传到留有间隙的内点。以上三项恢复和比较无需 W。
* [合并同号磁腿](fuse.md)用平衡背景与共轭背景各传一次，给所有固定有限分量的两团平均及逐点上界。配合[远近两团下界](../../xy-cft/endpoint/two.md#两团独立缩放)即得三处近纪录时正窗平均双边比较。后续[指定四点](pin.md)在两处团宽与分离距离合格时得到任意朝向的逐点双边界，并得到指定两端的一访双边界。[真桥小盒占时](visit.md)保留一访费用与其余各次访问的小盒费用，包括两端合点的根闭迹。
* [全分量的二荷跨距](ratio.md)对任意内端 $3/2<\rho<3$ 纪录和外端普通增长给 $b_s/g_s^2\gtrsim b_r/g_r^2$，不需 W。另有[整段普通振幅的传递](../newton/relay.md)，给 $x=2\Rightarrow p=2$。
* [真实余图的平面重抽](repaint.md)在 $p=9/8$ 时定量区分磁盒和增长的上下指数。若重抽相对于原表只使一行占时试验的均值增大到 $(R/r)^{5/16}$ 倍以内，允许任给小幂，则两个磁指数也必须等于 $9/8$。
* [不同条数的平行臂](harmonic.md)按根闭迹比较两图，给出一访权重的反对称差界。见[首碰调号](../fock/collision.md)及[二臂到三臂](../fock/ratio.md)。缺口缩到归一化一臂与二臂的一访均值近于相等的情形。

* [每点一个符号](binary.md)及[单条分支](comb.md)在三、四分量把可积纪录上的四阶问题归到弱报告前缀与后方双对数枚位置的联合矩。另一路[有限阶检验](../flux/appell.md)使用完整的真外圈。两种预测上界均未证。
* [有荷表](../schur/report.md)也有有向反平均值。对零场普通桥，[整桥末图](../nullcone/balance.md)在任意弱双端下仍有第三窗自配的上下界，另有[负矩](../fock/reserve.md)及[小盒](../fock/range.md)的全程变化界。

## 余图与压力

下取 W 和可积二荷纪录 $1<\rho<3/2$。磁窗的普通单轴方差归一为一，外场取 $t\asymp d_R^{-1/4}$。余图由全部旧场路扣去实际时间得到。

1. [极点尺度的磁预测](../blocktilt/pole.md)、[任意支撑的推广](../blocktilt/shift.md)、[余图小亏损](../largefield/remainder.md)、[预定子窗](../largefield/subwindow.md)和[实虚横源](../largefield/mixed.md)给出[一访行和分块复制](../largefield/row.md)，适用于全部固定有限 $N\ge3$。支撑外的推广使用附加混合四阶条件，$p>3/2$ 时可选共同子列。
2. [余图端点对](../overlap/density.md)对 $N=3,4$ 证明了[续稿末批](../continuation/link/README.md)中另加的密度紧性。[边缘与初图比较](../overlap/margin.md)可在一端覆盖全部分量。有限图比较方式另见[混合行](../newton/row.md)。
3. [单侧预测](reflection.md)对全部固定有限 $N\ge3$ 排除余张量在两窗上复制第二份独立 Wick 平方。[磁投影迁移](../harmonic/lift.md)表明 $N=3,4$ 时若余图有两块瓶颈，则短距再定标后必有这样的复制律。另一条证明结合[匹配平方](../duplicate/square.md)与[余图矩下界](../duplicate/window.md)，不需耦合两份振幅。
4. 因此 $N=3,4$ 的[全耦合双层压力](../harmonic/lift.md#排除两块与全耦合压力)只剩秩一主项。还需独立的临界估计来反驳该行为。
5. [多窗截取](../largefield/cut.md)排除全部分量的三块分割。[两块条件经验律](../largefield/saturate.md)经[分离中心](../duplicate/law.md)撤去筛选，与[真实强场反射](../harmonic/mirror.md)合给[全部分量的两块排除和标签交换](mixing.md)。
6. [内部区间](../harmonic/interior.md)结合[低模熵界](entropy.md)、[大簇](../duplicate/end.md)和[高频余迹](../harmonic/terminal.md)给全部固定有限分量的真实竖边双层精确压力，直至 $q=1$。这条证明不依赖第五步的瓶颈排除。多层情形见[层网络](../harmonic/network.md)。
7. [极点高斯报告](report.md)和[竖边表](../largefield/list.md)给两种平方密度收敛，允许保留单层的任意有界读数。[带号场](arctan.md)与[非主重叠尾](tail.md)另给主模系数绝对值小于一时，[余报告密度各阶导数](sobolev.md)的平方收敛。
8. [小簇幂界](dust.md)对全部磁谱成立，不再要求余张量消失。[联合报告](whole.md)把精确薄带坐标和任意固定强度的全盒高斯观测合用。另见[单弱腿相对预测](../largefield/predict.md)、[固定位置的全色真端](../largefield/local.md)及[保留真实首达前缀和终点](../largefield/prefix.md)。
9. [全分量的非饱和](../blocktilt/short.md)及[一致缺口](../blocktilt/gap.md)排除二荷核处处取上界，允许任意正磁谱。

10. [局部高阶恢复](../blocktilt/recover.md)和[单侧压低磁平方](../blocktilt/vanish.md)已在任意磁谱给出全部分量的余张量为零，$K=2\alpha^2 G^2$。横向二荷在[磁极点前](../blocktilt/medium.md)及[根表控制的强度](../blocktilt/root.md)仍由磁平方近似。

## 单圈与多臂

[辅助虚磁源](../nullcone/diagram.md#高次项)和[柱矩 (8)](../nullcone/weight.md#单圈的柱矩)修复两阶乘估计。[逐行缩放](../nullcone/scale.md)及[生成树求和](../nullcone/tree.md)进一步在可积二荷纪录上将单圈柱矩降至一个阶乘。另有[相遇矩](../nullcone/forest.md)、[三组零方向](../nullcone/triangle.md)和[两端外臂与任意荷直达线](../nullcone/direct.md)。
