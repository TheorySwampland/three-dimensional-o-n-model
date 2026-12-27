# 运动臂

研究三维自由 XY 在 $\beta_\chi$ 的[脉冲等式路线](../fixed/pulse.md)。所有磁场结论取方差单位的任意聚点及明列的额外条件。各项为研究推导，待复核。

| 结果 | 输入 | 输出 |
| --- | --- | --- |
| [A1 平面薄口](window.md) | [角的局部式](../secant/corner.md)、[任意聚点的强实现](../fixed/entire.md) | 对原格作方向与格胞平均，厚 $e$、半宽 $r$ 的条件信息至多 $C(e/r)L(\log r)$。传到磁网时须保留负项的外代数 |
| [A2 固定横宽的增长](growth.md) | [两类局部替换](../fixed/pulse.md)、续臂单调、单宽度剖面费用 | 任意纯词长 $n$ 的臂费 $O_h(n\log^2 n)$，八段差消失 |
| [A3 周期延拓](period.md) | A2、直臂近零斜率、两端稀疏宽度条件、平带下界 | 三段转向先增重复数再加长周期，得到 $\alpha=z$ 及两种末端合并代价消失 |
| [A4 平带下界](line.md) | [矩形尺度费用](../modular/rate.md)、[真外部](../equality/box.md)、单边探针比较及一列长矩形的有限输出下界 | A3 所需的完整平带下界 |
| [A5 磁平带率](rate.md) | [带权压强](../modular/mean.md)、A4 的真实外部界、[正距四角](../equality/split.md) | 磁矩形率 $Z(a)$ 存在、递减凸。非平凡磁空间时严格正。A4 改取此率只需带权压强与单边探针比较 |
| [A6 单边试验](probe.md) | A5、[有限输出逼近](../fixed/matrix.md)、楔对偶 | $Z(a)$ 等于一份三楔交中的有限读数对两道标准楔的信息差除以宽度的上确界。原格两端分别作弱磁压缩后再相乘，得到同一条带率 |
| [A7 物理平带率](physical.md) | A5 的分块、[压缩核分解](../modular/transport.md)、[分离信息夹逼](../action/information.md) | 坐标轴的两量子矩形先送格距再送长深，有共同的率 $Z_{\rm p}(a)$。等于全物理局部激发空间中一侧对整个半面的信息密度 |
| [A8 单侧条件期望](residual.md) | A6、A7、[磁酉实现](../fixed/entire.md) | $Z_{\rm p}(a)-Z(a)$ 恰为对一侧整个物理半面作保真空磁条件期望的相对熵密度，非负递减。次指数支配足以消去 |
| [A9 成对切分](cut.md) | [平直起步](../action/start.md)、[方环恒等式](../secant/ring.md) | 均角固定矩形从上控制完整缺额时，比[撤回的估计](../modular/partition.md)多一项 $O(N(m)/D^2)$，其中 $N(m)$ 是方环闭口信息 |
| [A10 局部斜切](slope.md) | A7、A9、[全方向条带率费用](../modular/mean.md#先做原坐标和外部) | 原长条的方向任意固定，只在切口用共同角平均。若闭口在稀疏小物理宽度上有界且 $V^\sharp$ 有界，则原格轴向缺额极限等于 $Z_{\rm p}$ |
| [A11 固定方向的矩形率](direction.md) | A5 的分块、[平直起步](../action/start.md)、全方向费用 | 有界 $V^\sharp$ 下，每方向先送格距再送长深都有率 $Z_\nu$，下半连续。先均角的率等于 $\int Z_\nu\,d\nu$。不要求闭口有界 |
| [A12 直臂端部的扩格](reach.md) | [实格阶梯](../modular/anchor.md)、[平直起步](../action/start.md)、[同高外包](../secant/extension.md) | 矩形纵向余量只付到所用长度的逐档费用。若 $V^\sharp$ 有界则移动半径的有限直臂极限 $e(u)=O(1+u^\rho)$，故 $l=0$ |
| [A13 共同标签](label.md) | W、U、[两片条件振幅](../hitting/product.md)、[面角投影局域性](../hitting/support.md)、磁楔对偶 | 给定余面后，半面和远小片相对条件边缘积的极限密度的零区恰为两份共同离散标签不等之处。排除这一标签足以消去 A8 的熵率差 |
| [A14 单份上半壳](hemisphere.md) | A13、[穿带真角](../transmission/notch.md)、整面及盒壁的 Markov 性、[固定真盒的远端增益](../hitting/support.md) | 余面加一份上半壳可以任意精确地恢复每个共同标签事件。可改用一道无限竖直半平面。两份边界下上半壳预测的亲和系数下尾检验足以消去标签 |
| [A15 对角投影](pinching.md) | A8、A13、[稀有尾](../hitting/margin.md)、[固定真盒的远端增益](../hitting/support.md) | 对任意正离方窗，磁期望是按反楔内可数标签所作的对角投影，标签熵由原面条件信息控制。磁空间投影属于物理空间上全局磁代数的中心 |
| [A16 极大交换](masa.md) | A13、A15、[半面及其内孔](../hitting/support.md#半面及其内孔) | 有界面片的全部磁乘子在物理空间生成极大交换代数。故全局磁网的对易代数等于其中心 |
| [A17 每个聚点](subsequence.md) | [原格分隔](../twoleg/ramp.md)、[平稳计划](../twoleg/stationary.md)、[单盒恢复](../aperture/cube.md)、[两侧幂](../twoleg/design.md) | 对[整面一阶逼近](../hitting/margin.md)、[条件振幅](../hitting/product.md)、[面角投影](../hitting/support.md)及 A13–16 全部去掉 W。给定余面后远端增益的幂可取严格大于 $1/2$ |
| [A18 两孔乘积](product.md) | A16–17、[漏去第三片](../screening/third.md)、[小开盒循环](../cofinal/generate.md) | 两方片给余面后的条件乘积 $L^2(q)$ 恰是整个物理空间，磁投影为密度支撑的指标。两孔各自有正的纤维秩一作用 |
| [A19 多孔坐标](holes.md) | A15、A18、[小格生成](../cofinal/grid.md) | 任意多个分离方孔可同时取条件乘积坐标。可用坐标半面同各余孔分离的每组孔，磁投影支撑的切片要么相同要么互斥 |
| [A20 四孔的群](four.md) | A19、[有限格形的生成](../cofinal/exterior.md) | 四个可分孔的标签匹配为同一可数离散阿贝尔群上的零和。以一只大框及三只远孔取特征标，所得酉在大框内保留局域对易，共同不动投影为磁投影 |
| [A21 大框外的余角](annular.md) | A16、A18、A20、[格形投影](../cofinal/shape.md)、[带宽条件振幅](../cofinal/collar.md)、[格形的量子生成](../cofinal/exterior.md) | 每个四孔酉在严格内方片的作用，可用本片略扩后的磁角和远框外的磁角共同实现。未对余面特征标预设平移不变 |
| [A22 物理 Lorentz 群](boost.md) | A16–17、[四孔的紧群](../comparison/symmetry.md)、[整补去远因子](../pulserow/far.md)、[物理轴楔](../cofinal/mirror.md)、[欧氏速度](../cofinal/speed.md) | 物理局域代数由轴楔模群作真实的几何推进。谱荷沿相交窗口补入，群律中的自伴不确定性和一圈旋转都消失 |
| [A23 图传播](graph.md) | A22 的水平投影 | 任一严格类空 Lipschitz 图上的整个因果影若局部可读，原点也可读 |
| [A24 物理去缝](seam.md) | A22–23、[面角图细管](../guard/arc.md)、[条件投影](../cofinal/reset.md)、[单道距离带](../cofinal/collar.md) | 物理平面任一开片去掉有限条直线、圆弧后生成同一代数。允许在任意推动过的图面局部使用 |
| [A25 交叉增量](balance.md) | A22–24 的直缝、[共同有限输出](../screening/matrix.md)、[单侧费用](../screening/rail.md)、[物理薄口](../pulserow/physical.md) | 两条无界轨道在两种顺序下的增量和相等，允许有两头外尾。以近光图的共同开片和新端点的薄片完成，不截断远端 |
| [A26 前缘整图](tube.md) | A22–24、[曲边精确对偶](../cofinal/exact.md)、[补有限光边](../pulserow/seam.md)、[同列直臂](../selection/contact.md) | 全部严格速度的运动臂拼接、整管两种读法、盘外去一臂和真实直臂上界。半径无例外 |
| [A27 有限切口](finite.md) | A26、[带帽对偶](../pulserow/capped.md)、[互补端与相对闭性](../pulserow/complement.md)、[单侧费用](../screening/rail.md) | 从两根平直臂逐侧转到任意有限字，不先假定局部替换或同步比较 |
| [A28 圆盘四角式](end.md) | A2–3、A25–27、[等末端局部性](../pulserow/replace.md)、[完整平带](../screening/strip.md)、[幂次递推](../selection/pulse.md)、[恒速试验](../screening/gap.md)、[四模群](../fixed/matrix.md) | 实际运动给每一聚点的直臂初斜率下界。若在几乎每一半径斜率取等，则物理网满足全部连续角剖面的四角模群公式 |
| [A29 截锥的一阶矩](moment.md) | A22、[光面模群](../pulserow/profile.md)、[二次剖面](../fixed/sector.md) | 两根光方向上的二次形式域传递，任意物理局部光滑图向量在各锚点、各系数的截锥上有模对数绝对一阶矩 |
| [A30 热探针](heat.md) | A22、A29 | 任意复局部图向量加正热后，在大于源半径的任意平移竖直盘上有指数尾。时间光滑时可撤热保留所有阶，截锥仍保留绝对一阶 |
| [A31 整锥标准](future.md) | A30、[双向反演](../fixed/inverse.md)、[连通区磁外网](../fixed/lift.md) | 物理未来锥标准，模群真实伸缩各平移，生成元在全部局部光滑图向量上为两只内盘的生成元差 |
| [A32 局部速度](velocity.md) | A22、A30、[轴谱统一控制](../fixed/continuous.md)、[真面实现](../comparison/tilted.md) | 任一聚点的两盘模差作用于磁窗，真面有界实量子算子逼近只损对数幂。另有 A31 时即真伸缩速度 |
| [A33 中线相对差](midpoint.md) | 标准形式、相对模算子，适用时用 A30 给探针高阶矩 | 两态模中线配对的任意固定阶时间导数按标准向量距离保持一次界，同时趋近同一基态时有相对一阶公式 |
| [A34 真实小盒标记](record.md) | A33、[全部有限盒的坐标](../relative/metric.md)、[实际得分](../aperture/score.md) | 对两份实际高斯格胞报告的平方根纯化，热窗的一阶标记只读本盒，按盒大小付多项式。未由测试交换推出标记放大次序互易 |
| [A35 无限外表后验矩](posterior.md) | [真实匹配分隔](../relative/matched.md) | 真实后验平均在逐盒 Hellinger 振幅上有相对一阶展开，余项达到任意固定小于二的幂。包含无限外表的正则化热窗 |
| [A36 根商配对](pairing.md) | A35、[维三根商](../multiplication/contact.md) | 一只有界内盒与完整外表给真实的正配对。局部标记作用于相同的维三根商，只证实部一步的驻定响应 |
| [A37 祖先四角](rectangle.md) | [实际固定通道](../relative/step.md)、[匹配分隔](../relative/matched.md)、[有限盒得分](../modulus/score.md) | 多项式盒权真实割线只需向细层追溯两重对数深度，即有任意分离块的指数小混差与根梯度的指数空间尾。没有使用最坏外表 |
| [A38 真实增读链](chain.md) | A37、[分档补读](../interior/ladder.md)、[整盒峰](../interior/history.md)、[混合根差](../comparison/step.md) | 各个对数尺度整盒的低阶归一差在无固定窗信号时消失。若高阶峰仅在大盒上取得，归一差必集中于稀有事件 |
| [A39 单列内洞](outer.md) | [不动场应力](../oddgain/fixed.md)、[匹配分隔](../relative/matched.md)、[外球界](../stress/cap.md)、[整面以外的平方预测](../stress/outside.md) | 任一共形不动场列上，内盒任意删边后远处全角事件概率的上极限至多为真空概率上极限的平方根乘常数。尚未同时切外盒 |
| [A40 双切传播](annulus.md) | A39、[外盒反向](../entropy/iterate.md)、[共同事件](../stress/common.md)、[实际乘积](../sampling/visit.md) | 若能排除两张壳共同读出的不变非平凡事件，则双切环在该场列上相对真空一致绝对连续。实际访问上可取任意空间幂及任意固定的预测权矩 |
| [A41 多根回路](cycle.md) | [独立端记录](../stress/label.md)、[固定振幅亏损](../clock/neutral.md)、[真实开迹](../risk/jointarms.md) | 对多个互离的同号组，只需对经过远端的简单回路求和。曲率矩阵足够小时有距离平方和界 |
| [A42 根标签](tag.md) | [奇流上界](../density/crossing.md)、[真实开迹](../risk/jointarms.md) | 逐振幅只列实际经过的根，未选组从每项全部撤去。按访问比例的对数平均插标签，不受根度数影响 |
| [A43 指定回路的另一色](mixed.md) | A41–42、[单色切口](../clock/double.md)、[去端交比](../density/bare.md)、[环带树](../density/forest.md) | 一圈标签配对与各内根另一色交比同时过阈值时，保留回路和最小树的两份空间幂 |
| [A44 随机稀疏组](packing.md) | A42–43、[有限远端](../density/anchor.md) | 各尺度任意选取、允许看过样本，另一色坏格中有充分大互距及 Assouad 计数的一批可同时在本色各自同号，真实损失按严格幂下降。尚缺整套覆盖 |
| [A45 单调重采](update.md) | [无号端](../density/anchor.md)、[格条件](../stress/label.md)、[带外振幅](../entropy/tube.md) | 全正参考上改变内盒振幅，使一色对远方接线关联低于一且该色振幅只减。可试算全部历史，只按保留的有限方案计费 |
| [A46 两色区间](interval.md) | [点对比值](../twoleg/link.md)、[去端交比](../density/bare.md)、[有限外端](../density/anchor.md) | 每色构造一份上半连续区间，距离受比值控制，区间宽不能同时非零。单色正宽集合有另一色总交比下降的覆盖 |
| [A47 线上的阈值](seamline.md) | A46、[强伙伴的面积界](../pulserow/image.md)、[带外振幅](../entropy/tube.md) | 可取阈值使同时取不到严格号的点组成零维紧集，每一点有一色区间为单点且无远处强伙伴。未证此集可去掉 |
| [A48 抹去长连接](erase.md) | A45、[有限活跃号表](../density/anchor.md)、[同向合并](../twoleg/link.md) | 任一固定细骨架在保留外事件的正质量上可整体接成一色的一根，或给定任意固定互距后在不同片上用相反号，且可保留这一色的旧比值下界 |
| [A49 偏移镜面](bridge.md) | [半侧绕道](../pulserow/detour.md)、[双删键的外尾](../twoleg/outside.md)、[偏心正角](../mask/quadrant.md) | 两侧测试转为有隙单面读数的两种充分条件。对共同方环核的一阶和二阶比值分开，尚缺在删键偏权下撤去远尾 |
| [A50 双平盖](lid.md) | [分段报告](../twoleg/ramp.md)、[薄夹层串联](../separated/plate.md)、[共同号](../screening/gradient.md) | 两张离面 $u$ 的真盖给定后，面内正距两端的条件信息和共同号的条件方差按 $e^{-c/u}$ 下降，允许真角先读。球壳内相隔 $a$ 的两组给定两侧真记录时，条件信息上界为 $C(1+r/a)^2 e^{-ca/w}$ |
| [A51 小孔单盖](single.md) | A50、[条件秩](../twoleg/segment.md) | 两个条件独立重复读数的判号误差可经有限秩换至单读数。两孔径 $r$ 小于盖距 $u$ 时，共同号仅用余面与一张盖可达 $C_N(e^{-c/u}+(r/u)^N)$ |
| [A52 固定比例单盖](adjacent.md) | A50–51、[逐环的有限秩近似](../twoleg/segment.md) | 给定每个 $N$，两孔半径只须 $r\le c_N u$，单侧近孔上方的方盖和余面即可把共同相位平方误差降至 $C_N u^N$，$c_N$ 至少为指数级 |
| [A53 一枚插入穿盖](travel.md) | A50–52、[两孔相位冲突](../surplus/clash.md)、[过孔换序](../pulserow/perforated.md)、[自由壁一阶积分](../twoleg/slit.md) | 分箱数不进入复时间上盖。非平凡荷使外孔插入移动到同一时间方向两张盖以外时，仍在一整段上有某幂下界，另一枚保持静止 |
| [A54 外端的指数精度](exterior.md) | A53、[整外端的共同号](../surplus/outercap.md)、[物理谱锥](boost.md) | 另一枚切口在上盖或下盖之外且距盖 $s$ 时，带荷相位配对的误差至多为 $C\exp(-c\min(s,1/s)/u)$，可在同一竖线取两端 |
| [A55 直边接触的两枚收缩](touch.md) | [触点移荷](../membrane/charge.md)、[物理楔](boost.md)、Connes–Størmer 齐性 | 两侧互反荷收缩的乘积强星趋单位。直廊两端反荷之积可逐片换成中性收缩的乘积，无范数增长 |

[各向条带率](../comparison/tilted.md)和[盘上的两根直臂](../cofinal/conditional.md#两根直臂直到相切点)给出的同列比较已足够使用 A28。由[平静列和轨道的两头](../screening/gap.md#平静列和轨道的两头)，每个平静极限及任一聚点的伸缩轨道两端的聚点均满足 A28 的取等条件。与[物理射线](../surplus/ray.md)合用，可走[轴应力迹](../pairsector/flat.md)得到整个平静集上的共形性，另可由 A29–32 读出真实局部速度。
