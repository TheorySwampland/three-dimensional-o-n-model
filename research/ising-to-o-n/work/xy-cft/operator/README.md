# 白表后验协方差与一轴振幅

三维最近邻零场自由 XY，$\beta_\chi$。W 为[非零全格距磁极限](../normalization.md)，H 为[标准柱曲率界](../../os/vector/twist.md)。以下均为研究推导，待复核。目标是打通[分段分隔](../transmission/ramp.md)至[白表传播](../isolation/full.md)的胞宽门槛。**目前仍缺高密度的成团相关和跨时刻外部似然估计。**

| 编号 | 结果 | 依赖与范围 |
|---|---|---|
| O1 | [一轴振幅和任意弱的白表](axis.md)在所有局部磁窗恢复真磁场。连续极限中单个二荷实分量与不沿其本征轴的一色白报告就够 | W、[真二荷反号降阶](../pole/lower.md)、[联合欧氏矩](../integrated.md) |
| O2 | [给定振幅后的符号涨落](posterior.md)对完整后验协方差的 Hilbert–Schmidt 范数没有极限贡献 | O1、[报告密度的导数](../isolation/likelihood.md)。不含给定任意振幅的上确界 |
| O3 | [两个不交的稀少位置集](selection.md)由同一轴的绝对值选择，分别保留两色磁窗，白报告精度再省严格幂 | W、H、O1 的壳、[六点交换](../pole/gram.md)、[二荷单盒增压](../arm/coarse.md)。按磁二点倾斜的二阶界只用 W |
| O4 | [无标号簇分区的阈值](divide.md)为 $vN^3\sqrt{g_N}\to\infty$，允许高斯、真号及只报正号 | 必要方向用 W，充分方向另用 H、[截断簇数](../risk/truncated.md)。要求全图在所读位置上的簇分区 |
| O5 | [物理半径趋零的局部开闭](cluster.md)可在原白表的原后验中替换协方差两端 | W、H、[穿越体积](../erasure/thin.md)、O4 的振幅界、[真号矩](../risk/mask.md) |
| O6 | [联合抽源](collective.md)控制分散的有号方向。任意大指数只余与同一根有固定相关的许多胞挤在一个连通集的情形 | [分歧数](../isolation/visit.md)、[多盒比较](../transmission/finite.md)、[方向矩](../isolation/pilot.md)。单层实际输入用 W 及固定剂量正场检验 |
| O7 | [有号传播](propagate.md)对未加权步保留算子符号，带距离权的绝对值矩阵只需固定阶普通矩 | O6、[分片时钟](../isolation/mark.md)。从所列多时刻矩可接[三扇区](../isolation/sector.md) |
| O8 | [同一时钟各层的后验方向矩](direction.md)同时允许任意多组、事后选择方向 | W、H、[多区域的路径熵](../exit/many.md)。只付每层所选胞数的指数 |
| O9 | [稀少大值的位置](sparse.md)允许多源分歧的十三阶矩开根后损失对数幂 | O6–8、[跨层高水平检验](../clock/level.md)。还需该检验及本文的成团项 |
| O10 | [单位圆上的树](tree.md)即使先验有限距离独立、任意共同钉扎下的局部失配平均指数小，单时刻任意大指数矩仍可能失败 | 有限图。边势不同于铁磁 XY。没有否定时钟传播 |
| O11 | [振幅、无标号分区与白表共享的信息](information.md)至少按正幂增长，分区情形与 $(N/R)^3$ 同阶，$vV_R\asymp1$。连续二荷一色和白表一色的联合律与边缘积互相奇异 | O3、O4、[白表密度矩](../arm/moment.md)。连续奇异性只需 W |
| O12 | [两张原格真壁之间逐荷的秩一逼近](wall.md)在同一删边权空间有 Hilbert–Schmidt 误差。首荷按真磁腿归一后，余项严格复合且在多对数倍率有幂降 | H、[硬端模板](../report/wire.md)、[两刀权](../smoothing/collar.md)。首荷归一另需 W，固定剂量检验成立时取任意倍率 |
| O13 | [硬端与磁窗的二阶子式](minor.md)给 $\lambda_j<p_j\Rightarrow\lambda_2+\lambda_{2j}\le2(\lambda_j+p_j)$，另给同图弱根和正交表的子式平方和 | O12、[单镜到壳](../screen/crossbox.md)、[磁主幂](../multiplication/lower.md)。不需正场检验 |
| O14 | [磁二点倾斜下多壳判别](detect.md)将 O3 的漏失均方误差降为 $\exp(-c\log N/\log\log N)$，若有固定剂量检验则为严格负幂 | O3、O12。两组位置的原密度均保留严格负幂 |
| O15 | [两窗折点无缺项](corner.md)，相隔 $m$ 个活跃下标的归一反射内积至少 $M^{-mv+o(1)}$ | [混合窗](../twoleg/mixture.md)、[逐腿换宽](../twoleg/width.md)、双定向。跨折点可付首尾范数比 |
| O16 | [自由环的正场检验 U](mass.md)等价于齐次横向指数质量 $m_T(H_r)\gtrsim1/r$。正上 Banach 密度的好档给同一条半径列的任意固定倍率检验 | W、H、[奇谱](../pole/field.md)与[逐层正场](../screening/layer.md)。质量的自然下界未证 |
| O17 | [一列格距上的全深度回推](density.md)给单盒 (P)、带真角的分段分隔及任意多盒乘积，共用一条子列 | W、H、O16、[单段分隔](../transmission/notch.md)。另需在长度 $c\log\log R$ 的一列二进段中有正比例的质量好档，尚未证明 |
| O18 | [一座自由环的一次小压强](pivot.md)给 $r m_T(b)\ge c$，只需一份 $0\le w\le b\mathbf1_{A_r}$。指定混合曲率与横号相关同阶，其平方不超过压强的常数倍 | H、[两份定向配对](../../lee/partner.md)、[正交端](../smoothing/mass.md)，再由 O16 放大至任意外半径。未给自然剂量的首次小压强 |
| O19 | [任意集中源的总量判据](average.md)给 $F_r(w)$ 一次小即 $r m_T(C r^{-3}\sum_i w_i)\ge c$。普通桥坏纪录的一整段上，所需相对总剂量至少是纪录的固定正幂 | H、O16、O18、[三组相位](../../lee/phase/rayleigh.md)。后句另用 W、[整段质量](../aperture/mass.md)。不需最大剂量或对数加权 |
| O20 | [二荷纪录上的正场磁矩](envelope.md)给 $M(h)\le\epsilon_0 a_s$ 时的逐腿上盖，若还与 $a_s$ 可比则 $U(h)\asymp b_s$ | [首个倍增距离](../../non-gaussianity/twoplane/envelope.md)、[场端标记](../amplitude/layer.md)、[合格三点](../../embedding/association/harmonic-bridge.md)。只需 $b_l\lesssim(s/l)^{\rho_0} b_s$ 对 $l\le s$，$\rho_0<3/2$ |
| O21 | [一次近档比较给二荷响应](record.md)在 $q=hM s^3\le1$ 时给 $\Theta_h\lesssim1$，$q\to0$ 时二荷相对斜率消失 | O20、[两枚弱端](../pulse/pair.md)、[停时估计](../pulse/bound.md)、[局部方差](../surplus/local.md)。要求一档距 $s$ 固定倍率的同号二点比较，不需要全历史荷比幂降 |
| O22 | [不假设全格距极限的齐次压强](pressure.md)给任意紧正剂量的自然压强、一荷、二荷、两种导数及二荷横向行和 | O20–21、[联合纪录](../companion.md)、[复返矛盾](../drift/power.md)。可从正下密度的二荷盒和纪录集只舍去任意小上密度。未排除稀少坏档 |
| O23 | [空盒命中给指数尾](absorb.md)使 O22 同类指标有 $s m_T(tH_s)\asymp1$、横核按自然单位指数紧、化学势 $g_\beta(c/s)\lesssim s^{-3}$ | O22、[单根纪录](../twoleg/density.md)、[首入重拼](../comparison/entry.md)。一路逐盒开洞和两次吸收 |
| O24 | [柱曲率与自由环检验](cylinder.md)在保留指标的所有固定倍率邻域成立 | O23、[扇区比较](../../lee/spectrum.md)、O16。上自然密度损失仍可任意小，未达所有半径 |
| O25 | [正场和压强由零场律确定](bulk.md)。压强局部盒误差 $O(1/R)$，磁窗误差指数小，真二荷仍可恢复，正场全局部反射空间有谱隙 | O23–24、[三组场](../risk/background.md)、[真二荷的内在性](../drift/intrinsic.md)。只对保留列中的任意零场聚点，不断定不同聚点相等 |
| O26 | [一次好尺度以后的长度预算](relative.md)。由有场质量给全部更大半径的二荷正边界相对幂降。对数场长度只付区段长度乘固定常数及起点常数 | O20、O23–24、[磁谱与二荷同时增长](../../large-charge/chargedrop.md)、[真二荷局部压强](../../non-gaussianity/radiallaw/charge.md)。不需 W |
| O27 | [全部二荷纪录的统一结论](uniform.md)把 O22–25 的密度损失全部去掉。任意固定二荷历史落差下均成立，包含固定倍率的柱曲率和环检验 | O20–26、[联合纪录](../companion.md)、[单根命中](../twoleg/density.md)。对无界历史落差只给最后好起点的距离上界 |
| O28 | [普通严格上幂](drop.md)可从任意二荷纪录起，终点不受限制 | O26 的零场部分、[单步传递](../../large-charge/magneticpower.md)。相对小场上界另用 O27 |
| O29 | [全部半径的正场极限和刚度](field.md)给每个零场聚点的齐次正场、真实二荷、零动量响应及连续刚度。小剂量的相对上幂严格大于 $1/5$ | [全尺度普通历史](../aperture/drift.md)、[真二荷区间比较](../aperture/interval.md)、O23–25。跨零场聚点的唯一性未证 |
| O30 | [一枚单位强度的有向场端过程](cloud.md)的局部全变差收敛等价于 W。大盒为空时可反读全部零场磁矩 | O29、[局部磁窗](bulk.md)、[完整体积的一臂](../../os/vector/twist.md)。未给全部空事件收敛 |
| O31 | [实剂量变权和伸缩](activity.md)给跨半空间的指数最大相关界及严格局部可和的伸缩生成元 | O25、O29–30。完整轨道上各局部期望的导数为零等价于固定，尚缺强迫取等的估计 |
| O32 | [一组有向场端预测另一组计数](score.md)，整份表的分数方差不超过内部期望数与跨组曲率的几何平均乘常数 | 有限图。Lee–Yang 每腿对数导数、Ginibre、[实色配偶](../../large-charge/fieldpair.md) |
| O33 | [体积似然与局部试验](likelihood.md)给两剂量的相对熵密度、面积误差、局部正态性与 Fisher 信息密度 | O30–32、O25 的越界行和。固定几何改变剂量 |
| O34 | [大盒的几何伸缩重叠](equality.md)有计数方差给出的单侧上界。一处取等当且仅当整个零场伸缩轨道固定 | O31、O33、非齐次变权的局部比较。未证实际平静场达到上界 |
| O35 | [零场磁矩的伸缩中点与压强漂移](midpoint.md)。几何平均配分的单侧下界即给 $Y=p_\Phi(t_\Phi)$ 在伸缩轨道上严格单调，零导数当且仅当伸缩不动 | O25、O29–31、O34。没有验证所需的中点符号 |
