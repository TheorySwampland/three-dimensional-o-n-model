# 三维自由 XY 的唯一性与共形性

[证明路线](route.md)分开说明全格距选择和给定唯一性后的共形证明。[结果与依赖清单](result.md)按上游结论、推导入口和外加条件排列。

当前可从[平静轨道的取等和实际坐标](result.md#平静轨道的下降投影和实际坐标)、[齐次小场的磁化尺度](result.md#齐次小场的磁化尺度)、[同一自由环的两项判据](result.md#在同一环上分辨柱曲率和正场检验)、[磁场芽与条件余链](result.md#薄集上的真磁场与条件余链)及[光面曲率和四点共形](result.md#单向角曲率和四点的旋度势)分别进入。

固定零场自由态的磁化率端点 $\beta_\chi$，不把它等同于磁化阈值。起点为[已有的非高斯重构子列](../non-gaussianity/README.md#当前结论)。以下为研究推导，待复核。**全格距唯一性、无条件共形和无条件应力构造仍待证明。**

**主问题。** 在同一自由态上证明非零全格距弱极限 W，并证明其分离磁核共形。W 已蕴含[任意确定性正单位下的非零子列分类](normalization.md)，见[形式化的全列推论](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/cf436bd15eca3e73e0bbd03d654d2a7dcf32284d/ONModel3D/QuantumFieldTheory/SpinField/Planar/Scaling/Result.lean#L24)。[局域首零点收敛](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/cf436bd15eca3e73e0bbd03d654d2a7dcf32284d/ONModel3D/QuantumFieldTheory/SpinField/Planar/Scaling/FirstZero/Result.lean#L19)和[两个独立格距的单侧反演比较](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/cf436bd15eca3e73e0bbd03d654d2a7dcf32284d/ONModel3D/QuantumFieldTheory/SpinField/Planar/Scaling/FirstZero/Ball/Result.lean#L50)分别给出判据，尚缺原格比较。另一条路线是沿 [Ising II 的平面选择](../ising-ii/README.md)找伸缩不变律，再用[局部观测](entropy/README.md)和[极限律的孤立性](isolation/README.md)。

**无条件的原格估计。** 由[有号源最佳分区](kelvin/bond.md)、[有孔图浅层表](axis/hole.md)和[外壳界](axis/mask.md)，对普通二点盒和的[倒数求和](growth.md)得到全部半径 $X_R\gtrsim R^{3/2+\tau}$，某个 $\tau>0$。[逐点严格下界](axis/strict.md)还给 $G(x)\gtrsim(1+|x|)^{-3/2+\delta}$，$\delta>0$。关键输入是[真二荷幂降](drift/power.md)和[全方向三点](drift/cone.md)。[相遇费用与迟返](endpoint/power.md)给所有大半径 $Y_R\ge R^\nu$，某个 $\nu>0$。[区间增量](endpoint/increment.md)适用于预选半径占正比例的区段。尚未得出任意长区段上的相对增长。另见[高斯聚点处的亏损尺度比较](recurrent/chain.md)和[全反射空间的低能谱锥](modular/vector.md)。

**同一列的磁场。** 在一批正下密度的二进指标上，[联合重构](companion.md)同时取得非高斯磁场、真二荷和固定半周偶局部读数，普通二点局部强 $L^2$ 收敛，普通盒和对全部较小半径的相对增长幂严格超过三半。还可取双向复返。按该文的历史界，[真二荷由磁场律唯一决定](drift/intrinsic.md)，不须复返。这里仍可能有不同的磁场律。固定普通桥切口的[停后小集估计](arm/sparse.md)只用超一次普通历史。

**从单盒接到应力。** 已有非零全格距极限时，[标准柱曲率界](../os/vector/twist.md)与[单盒磁恢复 (P)](entropy/grid.md)给[非零带迹应力及完整单插入 Ward](separated/sensor-ward.md)。此时共形只缺一枚迹二点为零。若成立，自动有 $B>0$、[固定格步应力](stress/singlebox.md)、[真角流唯一性](stress/onlycurrent.md)及[所有整数荷的全格距极限](harmonic.md)。[任意带荷内盒](fused.md)均有一维主项，给[完整真角律的全变差展开](record.md)。

## 从原格比较接两项目标

**全列选择。** [可和的原格角费用](secant/sector.md)把平均割线缺额归到方环闭口。[窄能窗](fixed/poisson.md)将平静场的二点单调量和高阶取等合为一次投影检验。[全部有限盒坐标](relative/metric.md)允许只在实际访问中寻找有限维漂移。这些步骤可以在 W 之前使用。平静条件、投影上界、同场端点和相对漂移仍缺。

**从 W 推共形。** 一条路线不需柱曲率和正场比较。只要在[一片非空光面形状](weakform/return.md)上取得一次项和常数项的单侧交换子界，就能由[正振子的局部零能方程](copy/harmonic.md)和[单磁点的谱底](copy/oscillator.md)给出共形。另一条路线用单盒恢复和真角分隔。其上游已有[齐次纵场的一荷及二荷单位](surplus/selection.md)，还要控制硬壳之间的实际贯穿。

[比较及依赖 X1–X110](result.md#磁场唯一性与共形性的原格比较)、[普通桥与正场 X111–X119](result.md#普通桥的命中与正场检验)和[真实报告 X120–X125](result.md#从同一份报告到共形响应)把已取得的估计与条件检验分开。

**正场检验的等价条件。** 设 W 成立，以 U 表示[有限自由环的固定剂量检验](winding/replace.md)。[逐层加场](screening/layer.md)给出
$$
   \mathrm U\quad\Longleftrightarrow\quad
   \mathrm H\ \text{且}\ \sup_r\Lambda_L(r)<\infty .
$$
$\Lambda_L(r)$ 衡量普通桥命中半径 $r$ 的盒时，命中质量能否由十倍盒内的平均停留时间按二荷单位控制。允许任意削弱完整邻域外的格边。已有[对数幂上界](fractal/series.md)，[一荷选阶](marked/layers.md)与[两条实际横路](tilt/mixed.md)给双端换窗费用 $\lesssim_\epsilon\Lambda_{\le\theta r}^{1+\epsilon}$，尚未降到严格低于一次。若已有 H，只需考察[一个固定形状的自由环](screening/time.md)，两端同强硬化，带内无场。贯穿路不作时间加权，实际时间除以 $\Gamma_R=R^3\sqrt{K(Re_1)}$ 后的任一极限在零处无原子，恰好等价于 U。

[Ising 的条件共形证明](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/ObservationBoundPath.lean#L49)从一条伸缩协变子列和分离磁矩表示出发。[两种步向的局部替换](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/ObservationBoundReduction.lean#L26)用到[带上费用的负幂](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Lattice/ExternalField/BandPower.lean#L28)。XY 的对应目标是在实际观测后控制远处对局部预测的影响。这里的 W 比给一条伸缩子列强。在同一有限图上把任意钉扎下的横向协方差与无场二点逐一比较，XY 有[反例](../ising-ii/background.md)，下列两种做法分别使用磁窗的镜奇估计和原格真角的条件分隔。

**只留一枚弱外端。** 在 W 下，[同一张自由环](column/clock.md)的未归一短路质量在某个固定正阈值下一致有界，等价于 H。阈值降到零时质量上极限趋零，等价于 U。另可只验[保留正场的单根比较](column/annulus.md)。先有 H 时可换成[零场的单根](screening/single.md)或[一端为完整体窗的普通桥](pruning/window.md)。还可只比较[两种高荷指数](multiplication/power.md)，两者都按荷数的三半次幂增长，若比值沿某列趋于一就有 U。

* **局部反射与求和。** 在 W 下，[偏移镜面的单色估计](fold/offset.md)给 $s^{2\Delta+1-\epsilon}$ 镜奇增益，允许小端有任意固定强度，外侧双色测试覆盖小端。[分区单色的求和](gradient/color.md)把共形性归到两种确定次序下的[双根条件](gradient/ward.md)。不需柱曲率和单盒恢复。实际前缀上的充分高幂衰减尚未证明。
* **从真角到磁观测。** W 和标准柱曲率 H 给[对数幂精度的屏蔽](fractal/series.md)。若有 W 和[固定剂量正场检验](winding/replace.md)，则得 [H](surface/warm.md)、[格距无关的精度与单盒恢复 (P)](tilt/iterate.md)及[多段分隔](transmission/ramp.md)。在后一结论中，预先给定的长方体真角和各点带噪读数都可贯穿两端，独立微调各段强度后，平均条件互信息小于强度的任意指定负幂。
* **从分隔到共形。** [独立参数](isolation/mark.md)可用于[三扇区证明](isolation/sector.md)。W、U 下，[有限自由盒](transmission/finite.md)给同一真样本上不同半径互离盒的误差乘积。[平稳精度表](paths/height.md)给[整区增读得分的局部化](paths/increment.md)及[恒定表上的 Fisher 信息体积上界](gradient/uniform.md)。还须控制[局部试验门槛](isolation/full.md)随胞宽的变化，或消去[第一轮得分](gradient/latent.md)。原格正场检验也还没有从 W 推出。
* **单点检验。** 若一条磁子列有无接触纯幂二点，$1/2<\Delta<1$，只需证明[一枚正欧氏时间点的两次实投影上界](coboundary/heat.md)即可得到这条子列的共形性。尚缺该上界。

* **从 W 推共形。** [严格维数和碰撞](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/cf436bd15eca3e73e0bbd03d654d2a7dcf32284d/ONModel3D/QuantumFieldTheory/SpinField/Planar/Scaling/Collision/Result.lean#L18)已从 W 给出伸缩律及 $1/2<\Delta<3/4$。沿 [Ising 的条件证明](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Conformal/ObservationBoundPath.lean#L49)，先在一层内用[命中转体积](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Erasure/Contact.lean#L38)和噪声平均取得[严格负幂](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/ExternalField/BandPower.lean#L28)，再逐层放大，才能把特殊共形响应局域化。XY 尚缺相应的屏蔽估计。[有号背景](../ising-ii/background.md)阻止直接套用逐背景比较。另有 [H 下的镜奇估计](smoothing/visible.md)、[单盒方向试验](entropy/compass.md)和[自然半径内的后验预测](witten/reveal.md)。H 也仍待证明。
* **屏蔽的原格输入。** W 加全正边界单臂上界给[两个格距的条件似然正负矩](witten/mesh.md)和[小盒擦场](witten/erase.md)。在 W 下，[两方向弱报告](tilt/shell.md)已能在一片中将真实磁腿响应按严格比例压低。若单盒恢复 (P) 失败，[典型半径处的两枚端位](tilt/step.md)会保留正的条件协方差，而任何固定精度的新增壳报告都只需付壳宽量级的信息。这里尚缺连接两端相关与局部磁响应的比较。[给定两色开闭](erasure/belt.md)后的穿带阈值没有去掉开闭记录。
* **伸缩律的用途。** W 和 H 下可把[任意有界中圈插入](replica/space.md)放入同一个可见空间。用[两圈专门选择的磁报告](replica/filter.md)，每种输出都能将预选的有限谱压成秩一，给任意预定幂的内外条件总变差。此处各圈之间必须留空，尚未取得平坦观测表上的同类结论。
* **转动与反演。** [任意固定阶的复旋转拼接](coboundary/vertical.md)在每个格长给出盒单位下分离磁矩的幂次旋转误差，无需 W。[远腿的球谐](atlas/sphere.md)用它将实际反演响应压到球平均与一次球谐。

* [确定真号表](coboundary/grid.md)在每个体积约为 $X_R$ 的胞内读两位。按事先选定的位置，双镜整移和三次抽腿使体积特征函数及固定阶导数的误差至多 $C R^{-1/6}$。[单步反演响应](coboundary/summation.md)趋零就给各聚点共形，二进可和再给全格距唯一和竞争单位分类。另可只在[普通增长纪录](coboundary/record.md)上作[一格移动](coboundary/motion.md)。尚缺实际响应的消失和可和性。
* 对[自由相对单位的两张原格](kelvin/blind.md)，若没有 W，[真实磁报告的重合](kelvin/superlinear.md)会在一批格距对上按严格超一次的指数下降。已有严格维数的伸缩协变场时，非共形会导致[一次指数的重合上界](kelvin/bilateral.md)。反向估计只对额外加噪的表成立。另有[实际四点有号累加](coboundary/offset.md)的共同平移差恒等式，尚缺对平移不变部分的控制。

* 全格距选择需要控制长区间的增长和等式情形。[真余图行和](endpoint/uniform.md)将一致非高斯及普通超三半增长归到首越和两次换端，其中迟返已可用[遍历段上的实际估计](row/return.md)处理，尚缺首越平均和首入。沿 Ising II 的角熵方法已有[平带起步](action/start.md)、[圆角变分](modular/fillet.md)、[角输运](modular/angle.md)与[多边形估计](action/polygon.md)。它们按真实压强计费。在[维三响应秩至多一等条件](isolation/criterion.md)下可由[单场试验](isolation/weak.md)闭合晚期访问。角势比较和所需局部估计尚缺。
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

[平面选择与等式场 X126–X131](result.md#全格距选择的几何与等式场)沿 Ising II 分成三步。[同高延伸与圆角](secant/round.md)把短臂在极限中的损失精确定位到[零角质量](secant/limit.md)。[自适应开角](selection/transport.md)把压强波动放进开角，得到[单一物理试验](selection/endpoint.md)的选择条件。仍须比较割线与完整条带率、识别取等的伸缩律及平静端点。在等式族上，[相对配对](relative/README.md)允许有限维的连续驻定族，尚需建立原格访问所需的局部坐标和配对。

沿[平静窗口的取等与访问 X150–X155](result.md#平静窗口的取等与访问)，平均割线的差可分解为[方环闭口和近展开角](secant/ring.md)两项。已有[三档半径的单侧反演](fixed/kernel.md)及[等式场邻域的实际更新](relative/step.md)。两项均有额外输入，尚未给出全列选择。

对[高斯备选 X132–X135](result.md#高斯备选与完整面)，若极限二点局部平方可积且普通历史有某一正幂，[整个盒外](current/outer-local.md)的有号磁预测误差控制盒内非负测试的自由方差。允许预测窗越过多张面。排除非单质量还缺[普通桥首次出盒时的两窗比较](current/outer-gap.md)。

[条件唯一共形极限](transfer.md)按 Ising II 的量词分类所有正竞争单位。[非零全格距弱极限](normalization.md)已给伸缩律、实解析分离核、单层原格磁迹。结合盒和严格上极限得 **$1/2<\Delta<3/4$** 及二点局部平方收敛。另有[互补高荷端证明](endpoint/strict.md)。另有[原格半径对合](coboundary/bare.md)的两格距充要判据。仅有一个非高斯伸缩协变子列时，[单块微扰](kelvin/one.md)已使全部高荷同号点裂消失，不需原列增长率。

全格距收敛还给[真二荷指数](pole/exponent.md) $2\Delta<D_2<3/2$。严格上界由[独立桥相遇](endpoint/coincidence.md)得到，无需共形或柱曲率。另有[两团独立宽度的四点融合](exact.md)、[单格真二荷正规变化](pole/harmonic.md)和[二荷局部平方](integrated.md)。加共形即有[三荷严格谱隙](endpoint/gap.md)。再加标准柱曲率界可用[前三荷全正边界](crown.md)。在附加条件下还可用[匹配环](third.md)、[正场混合压强](wall.md)或[局限桥同步](endpoint/packet.md)控制三荷。全荷识别另有[中间正场证明](surface/all.md)。唯一性等价于[两个非负荷源的首根逐窗收敛](pole/direct.md)，可用[一份聚点的单侧平方](affine.md)识别。也可只读[一只球内的绝对磁化比](coboundary/zonoid.md)。加[反演比较](pole/inversion.md)等价于全部共形。可合成[单球内的单侧比较](pole/ball.md)、[固定有限点的一次因子](kelvin/marked.md)或[零点计数](zeros.md)。另见[首出与进入](exit/README.md)、[等式场的尺度漂移](isolation/README.md)。只问二点可用[一枚真层预测方差](axis/plane.md)或[无权正和](axis/trace.md)。

## 格点缺口与模板

* [柱曲率](charge/README.md)、[周期热迹](winding/read.md)、[条带及圆盘熵](entropy/README.md)尚待实际界。已有[柱曲率次线性幂界](intersect/stiff.md)与[低能带磁窗界](charge/band.md)，另有[真平面单位速度](action/unit.md)。[真实局部酉群](modular/flow.md)、[带压强代价的正能量](modular/clip.md)和[逐边熵](action/edge.md)不需一致热迹界。在热迹条件下有[横向核性](action/rank.md)、[局部时间平移](energy/flow.md)和[两份正能量](energy/split.md)。
* [匹配单环](smoothing/mask.md)可压到固定门槛。[白噪声报告的体积熵](concentration/dyadic.md)在严格维数的伸缩极限中已无需柱曲率。另见[逐点删减的非负能量](risk/energy.md)、[符号表的正负矩](channel/erasure.md)及[等概率事件](shell.md)。[交替分色的负相关](risk/opposition.md)限制了直接迁移 Ising 正关联的范围。
* 磁场共形且四磁腿读数 $B>0$ 时，[六对面对角自旋](stress/diagonal.md)给 $C_T=9\Delta^2/(64\pi^2B)$，允许格步半径增长。此时各荷谱底都由[唯一](surface/simple.md)的[标量初级态](surface/atom.md)实现。同一条件已给[每荷严格凸及余谱隙](surface/single.md)。全格距共形、$B>0$、标准柱曲率和匹配单环下，[固定有限格步模板](stress/ratio.md)付一份慢变定标即给全部分离核和重叠磁窗单应力 Ward。若指定最近邻一圈，在全格距共形、$B>0$ 和标准柱曲率下，[单镜到六面](screen/crossbox.md)使固定一圈只须再验[反射取等](stress/gate.md)。另见[径向谱计数](screen/trace.md)和[真实局部角的整带估计](charge/chiral.md)。见[应力索引](stress/README.md)、[固定格步的两项检验](stress/trim.md)与[小洞删边](stress/hole.md)。
