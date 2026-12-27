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
| O36 | [单位强度的特殊共形恒等式](special.md)在一个方向成立，当且仅当该零场磁聚点共形。撤去正场时一阶空间矩由严格下幂消去 | O29–31、O34–35 的局部比较、[实场单腿抽取](../../large-charge/fieldpair.md)。未证该恒等式 |
| O37 | [两组完整有向场端的全变差分离](dependence.md)。任意背景下只付真实跨组横曲率，无额外体积因子，允许同址 | 有限图 Ginibre、[混合压强](../risk/background.md)、[实色配对](../../large-charge/fieldpair.md)。连续版用 O29–31、O36 的局部比较 |
| O38 | [一次特殊共形移动的重叠](mobius.md)上极限取一，当且仅当零场磁聚点共形。伸缩轨道未固定时重叠必趋零 | O30–31、O34、O36–37。只用裸磁矩和单位强度剂量、计数方差。实际重叠的下界未证 |
| O39 | [负号取补后的强 Rayleigh 表](cover.md)。任意两组单枚改动有界的表函数，协方差和预测方差只付真实横曲率，常数一。计数 Fisher 及双向相对熵的二次误差均付面积 | [非负稳定逼近](../../lee/response.md)、极化及条件负关联、O30、O33、O37。只对场端实正活动度 |
| O40 | [独立时钟揭露的条件核](reveal.md)有精确期望演化和二阶位移耗散。较高位置矩在固定非全读比例下只付常数倍初值 | O29–30、O37、O39。条件核的乘积在同一历史内计算，未作平均闭合 |
| O41 | [独立留取报告后的全外部条件分离](conditional.md)。中心半盒真表与全外部真表的平均条件全变差小于任意负幂 | O39–40、按距离从远到近的有权揭露。内部报告留取率须统一小于一，允许随位置、标号而异 |
| O42 | [两份余表的交替路交换](exchange.md)。每个固定条件下，完整两组分离至多为两倍真实条件横核，路交换链的单步谱隙恰为翻转率 | [二分匹配表示](../../sector/matching.md)、已读标记转强制匹配、O39–41。允许正负活动度不同，交换核需独立副本 |
| O43 | [非线性报告预测长波净荷](dipole.md)。留取比例 $0<p<1$ 时，线性预测不改变刚度，短偶极计数却可预测至少 $c p^2$ 比例 | O29–31、O37、O39–40、[实色抽取](../../large-charge/fieldpair.md)。另给全读环带的容量上界，未证 $p\uparrow1$ 刚度趋零 |
| O44 | [报告耗散的刚度与局部变分值](prediction.md)。部分报告对长波净荷的全部预测力均可由局部读数的一阶矩实现，且等于条件平均位移的平方时间积分 | O31、O39–41、O43。完整真表的变分值保留 $p\uparrow1$ 时的残余刚度 |
| O45 | [自由端中央层与热回返](return.md)。任意固定长宽比，在自由横截面内逐点夹住整份热对角。全部低能态无角稀有分量等价于一次自由端中央律相对无限柱基态反向绝对连续 | [全对齐比较](../../ising-ii/annulus/twist.md)、[全尺度柱曲率](../cofinal/bound.md)。未证反向界及去侧壁传递 |
| O46 | [双孔相位和两层正转移](phase.md)。非平凡对角对称迫使两孔同时重抽有严格正相位差。若在两孔各自的短板上实现，真双层相对熵须有至少 $e^{c/s}$ 的费用，或行和失控 | O45 的局部反射平方、[局部相位](../screening/local.md)、[磁芽短矩形](../comparison/germ.md)、[两孔坐标](../armmotion/product.md)。未实现所需的局部化 |
| O47 | [双指数核的解析移位](strip.md)。允许任意秩有号双层权，得到算子范数的近似交织。只需带号行和，或直接用图投影 | O46、[有限能量核分解](../action/direct.md)。任意分割共用费率，尚无双孔图的相应逼近 |
| O48 | [多项式熵下的低阶行和](sector.md)。若双层权的熵至多 $C s^{-M}$，$M\ge1$，两端只需 $p>2/(1+\sin(\pi/(2M)))$ 次矩 | O46–47、对称 Markov 热步的复时间收缩角。仍要求完整端的行和 |
| O49 | [倒时间熵与一阶尾](residue.md)。$sE[W_s\log^+ W_s]$ 有界时，O46 只需完整两端行和一阶一致可积 | O47–48。实时间核的纯虚极点使主要贡献成为有界的真实热步 |
| O50 | [短板全纯逼近和时间切面的费用](contact.md)。有界真角权与正离相位的欧氏时间配对为 Gevrey 二阶。若斜面附近的表以 $L\log L$ 切面费用达到 $e^{-cL}$ 精度，则可唯一延拓 | O29、[真表分隔](../pulse/rigid.md)、[全正一臂](../aperture/kernel.md)、[面芽插入](../comparison/germ.md)、[全尺度曲率](../cofinal/bound.md)。未证所列斜面精度 |
| O51 | [小孔的非磁热范数与同层相位](annular.md)。局部任意量子收缩的非磁热范数和任意远端的相位差均为 $O((r/s)^{4\gamma})$，$4\gamma>2$。两孔同时缩小再乘第二份，保留全部幂次 | [双切口](../density/hole.md)、[任意切口](../surplus/plate.md)、[两孔坐标](../armmotion/product.md)、[物理协变](../armmotion/boost.md)、[实时间空档](../equality/phase.md)。尚无相邻片联合的同率比较 |
| O52 | [薄层刚性取向](harmonic.md)。给每胞全部相对角及远处真实角，中心共同角的谐波仍有逐阶对数负幂，严格低于二维覆盖时有距离幂。有限角度换律的对数矩只按有效尺度比的对数计 | [曲率分片](../../lee/series.md)、[标签相位](../../lee/phase/rayleigh.md)、[整数流 Hessian](../../continuity/cumulant.md)、[纯虚偏移](../../lee/screen.md)、[严格小接线](../smoothing/pin.md)。不允许读尽胞间隙 |
| O53 | [稀疏保留的格片](mesh.md)。任意正保留率的 Bernoulli 面格、格内再取任意正比例子片，生成整面磁记录。原格固定密度网给任意附加面角下的正距信息消失 | [面靶再访](../mask/return.md)、[原格开孔](../twoleg/raw.md)、[有噪未来](../separated/aperture.md)、[稀疏双孔](../guard/translate.md)。单凭此项未限定在原支撑的任意小余量内 |
| O54 | [嵌套面格与差异维数](cantor.md)。面上独立保留率可降到格宽的 $\eta$ 次幂，嵌套保留到无穷层也可生成整面磁角。两份绝对连续样本的非空全局差异集具有正的 $\eta$ 维 Hausdorff 测度 | O53、[单面时间](../hitting/plane.md)、[原格再访](../twoleg/raw.md)。可取 $\eta<d_*$，某个 $d_*>1/2$，不动场可取 $d_*=2-\Delta_2$ |
| O55 | [两道壳的条件信息](twin.md)。任意增读整面稀网后，有界面片与正距三维真端的条件互信息有幂速率。适用固定密度和任意深度的嵌套保留 | O53–54、[任意预读](../guard/square.md)、[一次分隔](../twoleg/ramp.md)、[条件秩](../surplus/row.md)、[信息密度](../surplus/seam.md)。尚须网覆盖整面 |
| O56 | [稀窗转角与局部相位](shift.md)。在稀窗与近圈上，只转窗内的共同角再按真律补出整片，局部相位值不变的概率趋一，允许同时任意转动发散枚窗。另有对数费用内的一般转移结论 | O52、O54–55、[两个相反转移](../clock/fence.md)。不允许改变窗内相对形状 |
| O57 | [固定有限的盘内角表](spectrum.md)。伸缩不动场上，取径向能量至多 $\Delta_2/(2-\Delta_2)$ 的真球函数在水平开盘角记录上的条件平均。只用这张表的平移伸缩便生成整面磁角。局部仍允许一圈任意固定正宽余量 | O54、[真球矩](../oddgain/fixed.md)、[球核展开](../clock/proxy.md)、[局部互离网](../clock/fence.md)。每窗截在 $c$ 的条件信息损失至多 $C s^{2c}$，$s$ 为窗宽与外半径之比 |
| O58 | [平面磁词给二次法导及应力](normal.md)。由切向无迹应力的两磁点函数读出 $\partial_3^2\Phi$，进而从三次能量消去全部标量后读出 $T_{33}$ | 伸缩不动场。[磁首层](../screening/low.md)、[应力模板](../stress/diagonal.md)、[应力定标](../oddgain/fixed.md)、[多槽准备](../isolation/band.md) |
| O59 | [远移反射面排除未检出的低能层](mirror.md)。能量低于磁二荷的盘内磁角投影都在平面磁词闭包，满足[线性磁迹的低带条件](../clock/thin.md)。内部反号奇的法反射偶初级可到 $\Delta+\Delta_2$ 以下 | O58、[全阶偶法导](../oddgain/normaljet.md)、[真盒预测](../aperture/kernel.md)、[二荷率](../pairball/charge.md)、[双端准备](../isolation/band.md)。伸缩不动场 |
| O60 | [独立两副本的和场生成交换偶部](replica.md)。真应力的和实现共同搬运，远盘插两枚和场分辨颜色，给任意两枚差场的乘积 | [双盘固定张量](../pairsector/double.md)、[全物理搬运](../pairsector/sector.md)、[两盘首项](../hitting/first.md)、[真流和应力](../oddgain/fixed.md)。伸缩不动场 |
| O61 | [平面磁词等于全部法反射偶的径向空间](fold.md)。独立副本的有限带精确匹配放在同一场的镜像双球，误差逐槽由径向二阶与普通四阶付清 | O58–60、[全阶偶法导](../oddgain/normaljet.md)、[真球矩](../oddgain/fixed.md)。伸缩不动场。未将球面预测像的闭包认作原盘内记录 |
| O62 | [只在大框内预读稀网](escape.md)。小盒中的两侧白表即使贴面，条件互信息仍有超过一的尺度幂。不动场可取任意 $b<2\Delta$ | O54–55、[两根矩](../twoleg/raw.md)、[单面触及](../drift/image.md)。先固定大小比和精度再送网宽 |
| O63 | [类时平面的磁迹](timelike.md)。平面内双锥截面上的磁场生成对应物理盘中 $G$ 与该面反射的共同不动元。一整张平面的对易子由紧群与反射生成，两张不平行时只余紧群 | O61、[盘模作用](../fixed/group.md)、[时间整性](../modular/local.md)、[保时间乘子](../fixed/part.md)。伸缩不动场 |
| O64 | [单实色平面判等](plane.md)。平面开片或任意维数超过一的平面集上的一色互离点矩决定整个三维不动场。也可用有限二点能量测度上的线性迹 | O58–59、[单色模板](../pairsector/translate.md)、[全阶偶法导](../oddgain/normaljet.md)、[双盘判等](../pairsector/double.md)。两份场使用同一组平面插入 |
| O65 | [平面响应的留数规则](linear.md)。若维三单态给出的全部平面磁矩一阶变化为零，则每个能层上的两端响应按法反射偶部的反对称矩阵闭合；切向无迹应力的插入也给零 | O61、[两端分解](../screening/tangent.md)、[有限部](../pairsector/sew.md)、[局部平移](../pairsector/linearward.md)。伸缩不动场，不要求存在实际可微场族 |
| O66 | [平面余项的同核](jet.md)。三次内部及空间单态的归一响应若对所有平面双色磁点词为零，则对全部三维磁点词为零。用一阶最高球谐和双通量逐级取偶法导，最后移远反射面 | O58–59、O61、O65、[全阶偶法导](../oddgain/normaljet.md)。伸缩不动场，识别 $z$ 自身再用[固定字母检测](../modulus/detect.md) |
| O67 | [单色平面的全部径向像及一阶检测](axisplane.md)。平面内一实色点词张成法反射与横色反射的共同偶部。其一阶响应同核于全三维双色检验，维三初级只要求内部带号置换不变 | O60–61、O64–66、[单色张成](../hitting/even.md)、[单色同核](../screening/discrete.md)。伸缩不动场 |
| O68 | [径向空环的逆密度](radialtail.md)。真内外记录相对独立律的密度 $k$ 满足 $\Pr_{\rm 积}(k<e^{-u})\le C\exp(-c (t\wedge1)^{4/5}u^{2/5})$，$t$ 为对数空宽。可把候选旁一部分固定叶与候选合组 | [真球热步](../oddgain/fixed.md)、[热迹](../copy/purity.md)、[双向耗散](../interior/entropy.md)。伸缩不动场，接[短闭链](../rayleigh/atomic.md)的一项几何检验 |
| O69 | [径向整壳的共同质量](ring.md)。分块为任意完整同心球壳，允许任意已固定的壳，只要候选与活动壳不相邻就有逆密度下尾。参考仅条件于已固定的两相邻壳 | O68、[共同前缀](../interior/switch.md)、[真实分隔](../relative/matched.md)。接[短闭链](../rayleigh/atomic.md)的条件核，尚需切向改分块 |
| O70 | [候选可变的连续填孔](batch.md)。候选概率在每一未读分量的质量及删一位时的变化均至多 $\delta_m$，则连续段的对数费用仅 $O(1+\sum_m\delta_m)$。可保留初始误差及早先的特殊方向 | [连续填孔 R46](../relative/refill.md)、[近逆 R47](../relative/gram.md)、O69。第一步后利用上边界再作用为零 |
| O71 | [完整单壳与两壁](collar.md)。任意保留一圈宽 $w$ 完整立方壳的子表给同一漂移检测，误差 $N^C e^{-cw}$。只用这圈壳时，内壁与外壁的四枚活动位分别给相反读数，可取对数平方厚度 | [真实换表](../rayleigh/switch.md)、[有孔配对](../comparison/star.md)、[星形链](../sampling/star.md)、[有限点](../modulus/finitepole.md)。未把壳上其余未微分的读数舍去 |
| O72 | [球面任一侧的近闭四形式](mantle.md)。有真实前史时可取归一厚度 $N^{\epsilon-1}$ 的完整欧氏球壳，内外极点读数分别为 $-J(H)/3$ 和 $J(H)/3$。两圈壳间相差一份支在中间带的三形式的外微分，余项伸缩指数小 | O71、[实际四角](../armmotion/rectangle.md)、[共同前缀](../interior/switch.md)、[保球分次](../rayleigh/cartan.md)。推前后只保证多项式矩 |
| O73 | [保球标量的双重零频](period.md)。取内球首单态的光滑代表乘保球推进体积元，作外微分。标量来源的反射正平方仍可严格为正，点态极限的相应系数为 $3-d$ | [保球分次](../rayleigh/cartan.md)、[标量端项](../rayleigh/endpoint.md)、[双重零频](../screening/zero.md)、[首单态](../oddgain/simple.md)。不排除先投维三通道 |
| O74 | [保球标量测试的零化条件与绝对链](dual.md)。消去相对三形式外微分等价于标准四向量方程及一条横向散度式。由一份不含系数的绝对三链把同一方程移到真场加法一形式上 | O73、[标准扭曲](../screening/green.md)、[保球分次](../rayleigh/cartan.md)、[单点对偶](../screening/dual.md)。尚需一形式提升和空间导数控制 |
| O75 | [一次整球原函数的小球振荡](cap.md)。检测漂移只须一份原函数在两个倍率磁测试下的配对差。真重抽一只球的振荡只付表单位体积。若可作相应局部分解则斜率为零，各局部项无须有运动导数 | [整球原函数](../screening/sweep.md)、[有限路表示](../guard/orbit.md)、[高带检测](../rayleigh/group.md)。未得整网投影的局部分解 |
| O76 | [有限阶单腿修正](replacement.md)。若固定量纲的共形响应由逐腿替换成能量 $\Delta+m$ 的态乘 $m$ 次位置多项式给出，只剩固定颜色矩阵。故高带检测可再消去任意预定有限阶的这批修正 | [径向生成元](../stress/radial.md)、[单腿插入](../isolation/insertion.md)、[维三单射](../modulus/detect.md)。用于互离窗测试 |
| O77 | [在小球上任意阶消失的测试](filter.md)。取有限个中心平均的磁窗测试及二倍伸缩差，在半径 $s^\delta$ 的每个球上条件预测到任意负幂，仍检测整球原函数中的漂移。局部表示允许任意多项式总矩 | O75–76、[弱矩预测](../multiplication/weak.md)、[逐层物理响应](../multiplication/null.md)。接[逐格给定](../guard/reveal.md)的剩余球网 |
| O78 | [真球热浴的传播](bath.md)。用真 Markov 性得平方时间内整球漂移配对保持。同时即使没有漂移，检测测试的二阶质量在这段时间也几乎全部保留 | O77、[R48](../relative/bath.md)、[真球混差](../guard/patch.md)。须另控原函数在慢分量上的配对 |
