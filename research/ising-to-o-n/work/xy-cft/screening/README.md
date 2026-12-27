# 正场环检验与未标记的真实路

三维最近邻自由 XY 在磁化率端点 $\beta_\chi$ 的研究推导，均待复核。W 指[非零全格距磁极限](../normalization.md)，H 指[标准柱曲率界](../../os/vector/twist.md#把三维环带压到一个标准柱体)，U 指[有限自由环的固定剂量正场检验 (1)](../winding/replace.md)。除特别说明外，假设 W、H。

## 等价判据

* S1 [逐层加场 (2)、(3)](layer.md#条件和结论)给 $T\le C\exp[-cR/(r\Lambda_L(r))]$。由此 $\sup_r\Lambda_L(r)<\infty$ 与 U 等价。正向只用[场路保护](../wire/field.md)、[带场横向核下降](../wire/dose.md)、[正背景压强](../risk/background.md)，反向用[同号替换](../winding/replace.md)和[双腿压到二荷](../fractal/diagonal.md)。命中常数只在保护后的普通零场图上使用。
* S2 [一张无中间场自由环的时间 (1)](time.md#一份没有中间场的路)只需在硬端贯穿的未归一真实时间中排除零原子。反向还给任意弱端本图、本场下的[相对伸展指数下尾 (4)](time.md#反向的相对时间估计)。依赖 S1、[带内 Ward 求和](../axis/transit.md)、[删圈保护](../fractal/protect.md)、[双弱端截断矩](../wire/pair.md)。
* S3 [单根硬端 (2)、(3)](single.md#单根条件)给 $\sup M_1<\infty\iff\mathrm U$。一张实色 FK 表足以将单腿条件转为屏蔽长度。上游为 S1、[强轴外图](../erasure/entrance.md)、[横簇命中转体积](../erasure/contact.md)、[开盒内撤场](../arm/chamber.md)、[正交端](../arm/annular.md)。另见[两路换端](../pruning/transfer.md)的幂次比较。
* S4 [中心根的半盒判据 (2)](half.md#一张图和一个比值)把反例限制到一张自由盒，只在严格负半盒内削弱 $o(\Gamma_r)$ 个点，且覆盖指数小于二。上游为 S3、[强轴访问](../report/orthant.md)、[真实一访](../wire/field.md)、[首入重拼](../erasure/entrance.md)、[有孔壳](../report/cut.md)。

## 一荷反例的结构

* S5 [随机首入面 (1)–(3)](face.md#一个同时成立的结论)同时给贴面层的点数与覆盖、余图的一行响应以及多级窗口损伤。依赖 S4、[场路保护](../wire/field.md)、[双窗亏损](../wire/loss.md)。
* S6 [硬壳增长 (1)](growth.md)给同一前缀上 $M_l/M\lesssim_\epsilon(s/l)^{2-\Delta+\epsilon}$。固定平面时用 $2-\gamma$ 的积分版本。上游为 S4、S5、[原场换端](../report/orthant.md)、[有孔壳](../report/cut.md)。
* S7 [命中后保留两荷 (3)、(4)](charge.md#在命中的小盒留下两枚正荷)在小盒缩成自由角 $b$ 后用 $2b-x$ 计费。与[单路稀疏列](../marked/layers.md)、[末次首入](../report/route.md)、[一枚活动腿](../report/gate.md)合用，得到对有限盒全正单窗的高荷必要条件。
* S8 [全格零场磁矩 (1)](neutral.md#结论)用 S5–S7 及[首入后重设硬壳](../aperture/charge.md)保留带号辅助配偶，代价指数为二。下述 S11 不再重设硬壳，改善该指数。

## 多路和覆盖

* S9 [任意多根的共同命中 (1)、(2)](multiple.md#结论)给 $k$ 条指定真实路在**同一图**同时进入小盒的任意 $\sigma<\lambda_{2k}$ 上界。只需 H。另有 W 时可保留净 $j$ 荷磁团，改付 $\lambda_{j+2k}$ 以下任意幂。依赖 S7 的缩点反向、[同路多盒访问](../report/route.md)、[共同转角](../wire.md)。
* S10 [独立平移后拼接 (1)](translate.md#结论)只用 H。在完整盒内的实路访问后，预定尺度的三半覆盖下尾一致消失，以外根全正响应为单位。依赖 S9、[接线高阶增长](../smoothing/ladder.md)、[多盒访问](../report/route.md)、[自由角接线保护](../stress/hole.md)。三半仍小于真时间指数 $3-D_2$。
* S11 [三半覆盖和两荷 (1)](area.md#结论)由 S4、S8–S10 得到 U 失效时全格磁矩 $P_j(K)\le C_{j,\sigma}K^{3/2-\sigma}$，$\sigma<\lambda_{j+2}$。另见[按同一行加权](../aperture/cover.md)的其它阶数增量。

本页 S1–S11 尚未单独推出等价判据。另见[首次磁矩损失](../twoleg/clock.md)的推进。S9 不能将独立路的单独命中直接相乘。S10 在内部互离时完成这一步，损失只依赖固定的接缝几何。若独立样本的近碰无法排除，现有拼接不再给同图的乘积下界。

## 相位信息与无界纪录

* S12 [整数高斯流的相位信息 (1)](theta.md#正交分数打包)以任意有限图的端荷方差上盖相位边缘的 Fisher 信息分数打包。将结论用于[稀疏诱导环](../pruning/dilute.md)还需同一边集上重算的端荷方差下界能传给边缘信息。见[端荷奇偶检验](../pruning/parity.md)及[直接在 XY 的边观测](../comparison/phase.md)。
* S13 [周期高斯桥的中点权 (1)–(4)](bridge.md)把 S12 的充分条件化成离散高斯后验的协方差符号，或两个平方核的配对。中点权比较已证于正交直积的一维格。
* S14 [连续后验与半格点采样 (1)–(5)](sample.md)把切平面号化成两套取样下同一后验导数的均方比较。也等价于匹配点上先验与观测两种精度导数的次序。一般格的号未知。
* S15 [无界柱纪录的同一份稀疏图 (1)、(2)](sparse.md)只用 W。在无界纪录 $T=J^3$ 下，$c\log J$ 道环同时有 $O_\epsilon(J^{-\Delta+\epsilon})$ 的体积分数，保留未归一弱根响应的比例趋一。上游为[齐次场尺度](../surplus/selection.md)、[首入中面](../column/front.md)、[有号源分区](../kelvin/bond.md)。若 $T$ 沿子列有 $R$ 的固定正幂下界，就有一座稀疏环的两层接线点积有固定正下界。
* S16 [普通盒和超一次增长下两枚弱端的命中 (1)](potential.md#结论)用[无全列的单根时钟](../column/history.md)及[乘积上界的选窗](../aperture/product.md)，将普通幂门槛由 $q<3/2$ 放宽到 $q<2$。两枚弱端都允许任意弱。只需普通盒和一致超一次增长与方差归一磁场无高斯聚点，不需 W 或 H。
* S17 [无穷小场的弱根比较 (1)、(3)](linear.md#两项推论)由[所有尺度的单根次幂界](../column/height.md)给任意弱根到完整内点的上比较，以及两枚弱端的普通桥命中乘积上界。二者均只损任意小正幂，未假设 W 或增长历史。在 S16 的两个假设下用[单根上界](../column/history.md)得到无损版本及 S16 的短证。
* S18 [同图同号两腿 (1)](joint.md#结论)由 S17 和[二荷增长纪录上的单根比较](../twoleg/density.md)，在任意半径把弱根乘积进一步换成一张图上的磁四点，损失为二荷历史误差的任意小指数。在单个二荷增长纪录上用[同时占据 (5)](../column/record.md)即有[无损的命中到时间 (2)](joint.md#结论)。不假设 W、H 或二荷的全尺度增长。

## 全尺度原格界

* S19 [一格增量、严格次二次增长和拉普拉斯矩阵 (1)、(2)、(6)](step.md)由[同盒亏损](../aperture/drift.md)、[质量谱](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)、[牛顿核检验](../../continuity/free.md)及[转移谱锥](../../ward/flux/cone.md)得到。普通磁盒和在每个区间严格超三半且严格次二次。未假设 W。
* S20 [任意薄壳中的真实时间 (1)–(2)](collar.md)给两端可以同侧的普通桥或带弱纵场横向桥的伸展指数短时下尾及任意负矩。以放宽一层的命中事件计价，允许壳外任意非负时间杀死。用 S18–S19、[两弱端时间矩](../column/pair.md)、[全尺度二荷增长](../aperture/interval.md)及[远处删圈](../fractal/protect.md)。未将总时间换成单次穿越时间。
* S21 [普通桥几何像](trace.md)由 S20 及[高阶时间矩](../column/pair.md)给访问集和时间测度的联合极限相同支撑，并确定整个像的 Hausdorff 及盒维数。在 W 下均为 $3-D_2$。
* S22 [微分一枚已加的纵场 (1)](slope.md)在同一张有场图上以横向二点的剂量导数上盖一处小窗的实际命中和时间。由[两条重配开迹](../wire/root.md)在全尺度二荷增长下的用法、[一枚剂量](../twoleg/annulus.md)及 S20 得出。未要求全列极限。
* S23 [任意长宽比的正场壳 (1)–(4)](wall.md)由 S20、S22、[已有正场的混合压强](../risk/background.md)及[全对齐比较](../../ising-ii/annulus/twist.md)得到。对横向弱端保留相对指数下降，对任意角型的联合密度以切图乘积作上盖，允许两端交互读取高精度资料。对数费用按面积与屏蔽指数计。
* S24 [漏掉一片远半面 (1)](omit.md)在 W、U 及正则分区下，给出[两片条件乘积重抽](../hitting/product.md)相对原律的反向一致绝对连续，检验事件须不读某一固定远半面。重抽时仍给出这片半面。依赖[整面投影](../hitting/support.md)、[同层压缩乘法](../modular/duality.md)及[半面远端的有限混合](../armmotion/label.md)。
* S25 [漏掉一片任意小的远矩形 (1)](tile.md)将 S24 所需的远半面缩为固定开矩形。用[端点增益](../hitting/end.md)、[细管与完整外部](../action/line.md)及[带权压强上界](../cofinal/bound.md)把一侧切成若干小片，分别用正能平移。对漏读矩形趋空未得一致模。
* S26 [不给出第三片 (1)、(2)](third.md)在 S25 中连重抽所给的远矩形也可省去，得到任意有界原格读数的交集结论。一端可为半面。用[逐聚点替换](../armmotion/subsequence.md)后不要求 W，仍须在两侧读数中共同漏掉一片。
* S27 [两道白表的梯度 (2)、(3)](gradient.md)说明有共同标签即有非退化的条件预测，其全表高斯梯度平方均值可降到任意给定的负幂。由[原格多段分隔](../twoleg/ramp.md)给出，无 W。相应的多项式弱 Poincaré 尚未得到。
* S28 [对角对称的局部相位 (1)、(2)](local.md)由[框外分解](../armmotion/annular.md)、[远端正规乘积](../modular/reset.md)、[任一开盒循环](../cofinal/open.md)、[两孔坐标](../armmotion/product.md)及 S26 得出。全局对角群在每只方片内的作用可由任一正余量内的磁乘子酉实现，两份实现的比只读边带。未得边带趋空时的强收敛。
* S29 [物理开集的内矩阵 (1)、(2)](matrix.md)由[物理网](../armmotion/boost.md)、[单侧核展开](../modular/transport.md)、S28 的矩形乘积及[两孔坐标](../armmotion/product.md)得到。每一非空时空开集含无穷 I 型因子，有共同内矩阵强星逼近，有限完全正输出增量等于内矩阵测试增量。无须开集去缝。
* S30 [物理两轨的积分费用 (1)、(2)](rail.md)由 S29、[实际运动群](../armmotion/boost.md)、[图面传播](../armmotion/graph.md)、[直缝](../armmotion/seam.md)、[薄口](../pulserow/physical.md)、[折线对偶](../pulserow/notch.md)和 Ising 的单切口混合比较得到。每份有肩部的单侧费用有限，[增长 (4)](../armmotion/growth.md#一张宽度下的剖面条件)中可取统一常数。没有用两条轨道间的平衡式。
* S31 [同一物理网的平带下界 (1)、(6)](strip.md)用 S30 的第二份增量、[矩形分离](../guard/square.md)、[实际矩形极限](../cofinal/rectangle.md)、[原格矩形逼近](../guard/strip.md)及[同列的率](../comparison/tilted.md)直接支付 $Z_P(2R)$。只需一只长矩形，另有端部分档的定量版。
* S32 [同向词的全部拼接 (1)–(4)](repeat.md)在[短词递推](../selection/pulse.md)的表上利用 S30–31，给两种纯脉冲的费用率、任意两长度的拼接和全部二进长度的归一拼接和。若直臂初斜率不超过条带率，固定严格平均速度后送步长所得误差为 $O(\sqrt\epsilon)$。实际管的直臂比较及续臂见[运动臂](../armmotion/tube.md)，两类局部差见[等末端替换](../pulserow/replace.md)。
* S33 [正末端试验与原格开邻域 (3)–(9)](gap.md)由 S32、[严格运动臂](../armmotion/tube.md)、[短词递推](../selection/pulse.md)、[同列有限臂](../selection/contact.md)及[真条带](../comparison/tilted.md)得到。严格速度下全部二进拼接或[保留续臂的标记](../surplus/trial.md)的正上极限迫使一段半径及所有短臂出现统一严格差额。误差按预选臂长的 $\log_2(7/6)$ 次幂计，接[局部输运](../secant/local.md)与[轨道总量](../secant/flow.md)后，平静场及任一轨道两头聚点在各半径均取等。
* S34 [归一化多盒和指定一端的真实后验 (1)–(4)](condition.md)由[全角删边](../../ising-ii/annulus/twist.md)、[单轴与无号记录](../risk/uncolored.md)及[真实匹配](../relative/matched.md)给出。允许任意远端第一色、未着色的第二色开闭及固定阶一般字母偏置。中间报告按同一模型生成。未预设 W。
* S35 [任意互离盒的第二色真号 (1)、(4)](cluster.md)由[两组异号](../density/sign.md)、[单轴及无号资料](../risk/uncolored.md)和[截断穿越](../risk/truncated.md)给各盒一组外连簇真号的双向密度，允许盒间异号。每个盒可依本盒无号记录选择一枚簇再读真号。两端交比误差为半径比的严格高于半次幂。未预设 W。
* S36 [单轴词与一对横色插入的谱局限 (3)–(6)](rotor.md)给可逆球面过程，全部荷底单重严格凸，实二荷可见，条件期望压缩仍不与荷平方对易。两种过程的任意单轴词加两枚横色插入完全相同，四枚时已有差别。该例没有三维共形局部性。
* S37 [大偶角频率的两磁谱差 (1)、(2)、(8)](spin.md)在每份共形不动场中逐频率取系数。首个差项只由真角流同一扭率的整塔给出，对应的有号谱按此阶归一后变差趋于无穷。上游为[径向展开](../stress/contour.md)及[守恒流单重](../oddgain/conserved.md)。尚缺共同谱余量的上界。
* S38 [完整物理首层 (1)](low.md#结论)由[同层量子两片](../twoleg/matrix.md)、[圆反演](../fixed/inversion.md)和[完整物理共形表示](../fixed/group.md)给出。每个不动场的物理径向谱在 $[0,\Delta+\eta/2)$ 只有真空和两枚磁态，$\eta>0$ 统一，不要求所有物理荷平凡。
* S39 [单轴重构 (1)](rebuild.md#结论)用 S38、[两盘分离极限](../hitting/separate.md)及[横色两腿的非消失 (6)](../hitting/first.md#一个排除零投影的条件)。两场的第一色律相同，则两槽各自独立共形交织可把 $Y(f)\otimes Y(g)$ 传到同一张量乘共同符号。约去第二槽的偶矩，即得全部双色磁场律相同。非消失的输入由[单色应力及独立投影 (1)](../pairsector/translate.md#两次独立平均)给出。
* S40 [单色零响应和三球配对 (1)](tangent.md#结论)在每份不动场上用[横色反射偶部](../hitting/even.md)、[有限能中插的板](../pairsector/ope.md)、[完整径向秩界](../copy/purity.md)和[维三响应](../isolation/insertion.md)。纯 $X$ 响应全零时，剩余响应给双反射偶部每个能级上的反对称矩阵，保持三球配对。对数半径的 Laplace 变换保证极点全消时响应恒零。
* S41 [双反射偶部的连续对称 (1)–(2)](discrete.md#结论)由 S38–40、[不动子网的恢复](../pairsector/ope.md)和[远移极限](../hitting/separate.md)得出。三盘上约去中间真空使首层作用只可为带号置换，故连续酉群平凡。内部带号置换及空间全正交不变的维三标量初级态，纯 $X$ 累积量响应与全部磁矩响应同核，接[固定字母根方向](../multiplication/contact.md)和[真面检测](../modulus/detect.md)后，纯第一色响应在该维三层上单射。
* S42 [单色响应的一致检测 (1)–(4)](uniform.md#结论)由 S38–41、[跨场磁谱](../copy/sector.md)和[变分的单腿减项](../isolation/insertion.md)得出。整紧族上各固定双色磁响应可由有限张单色累积量响应一致线性逼近，系数可用单色基场读数的多项式。有限表一致控制维三态二阶范数等价于没有完全稀有单位列。可数紧片覆盖及稠密相对开集局部都有该控制，未排除整族的三次逃逸。
* S43 [全阶磁矩和整函数变分 (1)–(7)](kernel.md#结论)接[磁轨道导数](../pulse/response.md)、[可见方向](../pulse/direction.md)、[各磁点的有界代表](../pairsector/germ.md)与 S42。$m$ 点矩、实际尺度导数及维三响应以 $L^p$ 核计至多付 $C^m(m!)^{\delta/3}$，$p>2,\ \delta<3/4$。给弱 $L^2$ 窗的实际首根导数、根簇平均及整盒白噪声报告的相对迹极限。
* S44 [同阶半数格胞检测 (2)–(3)、(7)](mask.md#有限表)由 S42–43、[同体积次序](../comparison/order.md)、[首根一阶检测](../comparison/centroid.md)、[简单性](../hitting/simple.md)及[相对迹的物理范数](../pairball/physical.md)得到。固定一层的有限组图，取任一足够高的同阶累积量比值，或直接取实际首根比值，可在整紧族上一致逼近双色响应及满足相对迹条件的轨道导数。系数只读同一阶的基场表，导数只用首根有共同正隙的图对。尚未传到原格的步差。
* S45 [一枚共同的简单首根窗 (1)、(8)](cap.md#结论)用[局部点裂](../hitting/simple.md)、[实稳定性](../../continuity/cone-source.md)及球的伸缩律。球面局域角帽在首根处的第二个留数非负、上半连续并对角密度凹，故其点极限对全部不动场一致。径向磨光后附一枚小角帽即可分裂首根。S44 的所有图因此可预先限在同一开集，每张图在全族均有共同正隙，不需按场选择哪些图允许求导。
