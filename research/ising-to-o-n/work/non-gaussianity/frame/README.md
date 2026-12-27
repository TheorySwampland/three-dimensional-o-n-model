# 真桥小盒的时间

主结果是[宽纪录上的二访下界](saturation.md)。取三维最近邻零场球面、固定有限整数 $N\ge3$，在偶周期磁化率端点先取原温度的周期热力学极限。W 表示每条自身方差归一的磁场极限四点都为 Wick 值。下表按[结果清单](../RESULT.md)的依赖编号组织。各项为研究推导，待复核。

| 从哪一步出发 | 可用的结论 |
| --- | --- |
| B67、B69 | [两团逐点界](../onset/pin.md)、[指定桥小盒矩](../onset/visit.md)给一次量级及高阶上界。[真面入盒](scale.md)在内外尺度可比时给实际触盒概率上界，三者均不用 W |
| B85 至 B87 | [两种平面](sectorpair.md)和[小剂量窗口](sector.md)在四分量给真实二次势的磁响应及一致余项，势远离端点时还给[二荷的偶部](even.md)，不用 W |
| D80 至 D83 | 小盒二访过小时可[放大](zoom.md)到分开的同号外腿响应呈体积乘积。[真实双臂](rare.md)及[直连一访](direct.md)两种取样均恢复内窗磁矩，绝对值的位置不同 |
| D84、D86 | [平滑终窗的秩一式](../blocktilt/rank.md)、[单臂精确调零](zero.md)给 $C_i=A_i d_i+o(1)$ 和 $C_i\ge2\sqrt{\alpha A_i}-o(1)$。$A_i$ 是直连一访，$C_i$ 是两臂中标记一臂的时间系数 |
| D85、D87 | [一格点的极点](../overlap/pole.md)和[直连末图一访](../overlap/passive.md)迫使两臂同时有正时间。[交叉判别式](../overlap/discriminant.md)允许两枚不同终窗 |
| D88、D89 | [第三色与粗格点窗](filter.md)给单弱桥的有序终端方向。[逐格同向](ray.md)用真实接合过小引出三列的比例关系。[三处相容性](tiling.md)用正定性迫使 $C_i\simeq A_i$ |
| D90 | [双臂后的圈](../overlap/ordered.md)、[同臂二访](../overlap/center.md)及[终点壳平均](../overlap/shell.md)给 $C\le4\alpha$ 的平均上界 |
| D91、D109 至 D111 | 合用后[稀疏必饱和](saturation.md)，与[单轴 Walsh](../fock/walsh.md)矛盾。只用[实锥条件四次式](../blocktilt/last.md)和[真面预测](layer.md)，无需内端可积 |

由 C137 至 C142 还有更强的结论。在整个宽纪录范围，[有号回归](../forecast/complex.md)经[逐点实锥与卫星](../blocktilt/boost.md)和[一端多层报告](fan.md)给出[分离二荷的 Wick 公式](rigid.md)。仅假定 W 已将 $K$ 固定在下界 $G^2=2\alpha^2G^2$，并得到对任意分离词的真面预测。与此相邻的[附加变量估计](marginal.md)和[交错的实报告](interleave.md)不需要把所有点置于报告区的同一侧。

在分离 Wick 公式上，C143 的[行列式](determinant.md)对四分量给真实二次倾斜的压强，[变平面](orbit.md)可到同向磁极点之前。C144 在任意有限分量给[两根磁腿的平方尾](tail.md)和[纵轴偶词的变换矩](word.md)。第二条使用同一面上纵轴的 Walsh 变换，此时偶词的反射矩和原自旋基底中的条件矩有不同的概率解释。

在 D91 的直连稀疏反设下，D95 的[逐点取等和独立窗](../overlap/translate.md)继续确定双臂与两枚标记的全磁矩。还有[反射复制](../blocktilt/replicate.md)的 D102，稀疏时必有 $b_t/g_t\to0$，参见[磁报告](../matched/README.md)。仅假设整核饱和时，D94 的[四角不等式](../overlap/square.md)给出三点常数上界，仍与 D93 的下界相容。

另有一条有限图路线。[二阶端点矩阵](contact.md)的[一行](row.md)可计算真实占时留取位，[三阶矩阵](ordered.md)精确表达两次标记顺序及余图二荷，可用来估计[首达概率](../duplicate/capacity.md)和[末次离开前的占时](../duplicate/backward.md)。D91 的推导不需要三阶压缩。

四分量另有[真实势的磁预解式](../blocktilt/product.md)和[真面解析逼近](analytic.md)。整核饱和时，[单向导数](bound.md)给所有三点至多两份 Wick 值。[互补平面的条件判别式](compress.md)证明靠拢两点时系数恰好趋于两份 Wick 值。[磁极点之前](../forecast/branch.md)的预解式不需整核饱和。上述饱和分支现已由 D110 排除。

另有三四分量的可积纪录判据。A30 的[零场棋盘矩](board.md)和[密度合并](contraction.md)用两份周期图上的逐盒固定次数张量。A31 的[截断](clip.md)及[逐腿消矩](high.md)允许去掉任意预选的有限个低频多项式方向。仍缺多盒同时出现时的统一上界。

用磁四点亏损本身作单位时，[定向](orient.md)及[按行排序](rowmass.md)控制四阶切片。有限图结论不要求 W，[两尺度比较](span.md)中注明了何时要加 W。C162 至 C165 用有号报告传递这一精度，得[逐点内积判别](dual.md)、[实窗改号](scalar.md)和[四点差的逐腿上界](../forecast/four.md)。

[两份磁亏损](product.md)在三四分量可相乘。[同号斜率](slope.md)和[两窗配分](response.md)用单腿的真实响应估计异地根表，适用于任意固定有限 $N\ge3$。若宽纪录间二荷比下降，把内窗在极限前放大任意固定倍数可得[对大窗磁谱的限制](escape.md)。所需的内核条件可放宽到[总积分无穷](shell.md)。见 C170、C171。

C183 至 C184 在真层上把一对实轴改用[角频率](circle.md)。[层间传递](stationary.md)使大场的指数项沿法向时间不变，[角荷两组分开](arc.md)排除磁反射平方的大值损失。可积纪录的[半空间吸收](absorber.md)在四分量可用[正传递](cone.md)与[拼接](glue.md)扩展至所有宽纪录。B109 的[条件链延长](fold.md)对真层和变换层保留两端联合概率。

在四分量，[两处真点重复](repeat.md)与[双带移动](rear.md)处理未动半空间内的指定一访，向外增长条件可用[同时纪录](outward.md)取得。[整胞下界](grid.md)和[外界面反射](../fock/hinge.md)现在都允许选取位置。见 B111 至 B112、B115、C197。

B116 至 B118 处理另一种定时概率。在 [小偶极](dipole.md)、[补窗](multi.md)和[三分量实轴版本](../fock/orbit.md)的两种增长条件下，[续桥](stay.md)在固定比例的未动空带后对任意弱端有时间高矩。[短带](thin.md)接[按高度分开](gap.md)，给[空间小集](adjacent.md)的幂次估计。四分量还同时有局部换胞和定时概率。[三分量的一访](../fock/dwell.md)给出 $\rho<2$ 时相同的结论。与 D91 的无筛选情形相比，这里仍只让一端任意弱，另一端取本地窗。B120、B121 与 C201 的[分组压强](pressure.md)、[整层中心化](center.md)及[三分量实锥](../fock/ribbon.md)还给[法向分离角词](chamber.md)的同时比较。B122 把向外幂放宽到任意 $1+\delta>1$。

B123 的[逐行平方和](array.md)接 C204 的[真二荷实源](baseline.md)。在上述有效尺度及 W 下用[两次实根测试](intercept.md)和[有序二访](restart.md)证明物理终点附近有正时间，见 C205。C208 的[多层锥壳](narrow.md)允许观察路径后选法向，该项给出倒数层数的上界。C212 在[弱桥末图](fresh.md)恢复另开普通桥的全部有序时间。C213 将[真实停下后弱桥的换端](column.md)归至相对于这条普通桥的奇异一访。C217 得到[常规部分的终点公式](partial.md)，C218 在[带场的原始角表](../overlap/weighted.md)控制奇异位置的能量。在可积纪录上 C222 的[末图恢复](inside.md)和[无序占时](propagate.md)已给出避锥的幂界。在四分量，C241 的[两个正交平面](tandem.md)与 C242 的[单位根矩母式](../fock/unity.md)将[首铃概率](ring.md)接到 C243 的[宽纪录避锥幂](lamp.md)。C244、C245 用[共轭薄层及真空上界](../forecast/mixed.md)得到[三分量的对应结论](../forecast/bell.md)。尚未得到 C222 的平方根指数。最终仍须按 A3 在自身方差单位证明四点亏损的正上极限。

B139 在[完整盒](drop.md)和[实际切口](ticket.md)按二点下降估计三四分量普通表的失效代价。B140 的[一批窄带](stack.md)把各阶振幅矩放到不同尺度。四分量可在同一[切口表](stripprice.md)上保留带号二荷与普通腿的位置误差。完整盒允许旧路绕到其它面，现有代价仍弱于半空间的任意负幂界。
