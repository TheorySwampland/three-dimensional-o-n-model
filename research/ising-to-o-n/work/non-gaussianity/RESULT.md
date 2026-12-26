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

## 桥、圈和磁链

| 编号 | 直接前提 | 结论与证明 |
| --- | --- | --- |
| C1 | [平面荷源](../continuity/cone-source.md)、[实际时间](traceaxis/active.md) | 有限图上[三组零方向](nullcone/triangle.md)和[直达线](nullcone/direct.md)控制带外臂的任意荷响应 |
| C2 | [同图盒平均](continuation/scales/ordinary.md)、平面荷源 | [电阻选角](nullcone/forest.md)给两桥相遇的两阶乘界。可积纪录上另有[任意位移的二阶矩](nullcone/offset.md)，用 $b_R^3g_R$ 单位，不用 W |
| C3 | A2、W、宽二荷纪录 | [磁链](tensor/apply.md)给共同分离极限 $G,K$ 及 $2\alpha^2G^2\le K\le4\alpha^2G^2$。这里 $G$ 已按 $g_R$ 除过，$K$ 按 $b_R^2$ 除过 |
| C4 | C3、辅助虚磁源、实根倒数平方和 | [逐图估计](nullcone/diagram.md#高次项)修复高次代价。在可积纪录的牛顿情形，[单圈柱矩](nullcone/weight.md#单圈的柱矩)合计次序后至多 $B^{k+1}(k!)^2$。先固定层及矩阶 $k$ |
| C5 | C4 的实根计算、[行缩放](nullcone/scale.md) | [生成树求和](nullcone/tree.md)可在可积纪录下降至一个阶乘。另有[宽纪录的逐边距离界](duplicate/mixed.md)和分离混色磁链 |
| C6 | C3、[真实前缀换端](replica/witness.md)、[衰减读数](saturation/zero.md) | [近场上界](continuation/first.md)为 $O(r/\sqrt{\Phi(r)})$。无限谱总质量时趋零。该文连续对照也满足此上界 |
| C7 | C3、$\rho<2$、[反射拼接](continuation/predict/mirror.md) | [首达入步与真实面终点](overlap/prefix.md)给标记二阶界。[面终点](overlap/face.md)撤去标记后，相对独立面面积有幂尾 |
| C8 | C3、可积纪录、[混色磁链](polar/all.md) | [余张量](frequency/residual.md)给 $D_T=\alpha{:X^\top T X:}/2+E_T$，整族 $E_T$ 与磁场 $X$ 概率独立 |

## 极点尺度与双层压力

下表的格距推论共同使用 C8，外场强度取 $t\asymp d_R^{-1/4}$，其中 $d_R$ 用主磁窗。有限图恒等式本身不需要 W。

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

## 尚缺的蕴含

* B2 或 B5 到可积纪录。两者涉及 $x$，可积纪录由 $p>3/2$ 保证。[无纯接触时](continuation/scales/interval.md) W 给 $p=x$，还要解决指数范围。
* B6、C7 到反驳 C6。需要首达后同一单位的近场正底，或者能代替此下界的真路径估计。即使有正底，还要处理有限谱总质量。
* D5、D6 到高分量的 D7、D8。平均磁核和单份余图的二荷矩约束有区别。
* D10 到反驳 W。当前精确压力是 Wick 反设下的必要条件。最终只要任一路径得到 A3 的正上极限即可。
