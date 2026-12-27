# 物理网上的光面切口与等末端替换

三维最近邻自由 XY 在 $\beta_\chi$，每份方差单位磁聚点和同一逆格距序列上的任一自由超滤。记 $\mathcal K_0$ 为物理真空生成空间，$\mathcal H\subset\mathcal K_0$ 为磁空间。主要结论[局部替换 (3)](replace.md#同步替换)是物理网中实际运动词的 $J=C-I$ 差只取决于所换两段的形状，覆盖[脉冲行的两类替换](../fixed/pulse.md#两种替换)。全程无须假设 $\mathcal K_0=\mathcal H$、全格距唯一性 W 或预先的共形作用。以下均为研究推导，待复核。

## 依赖

| 编号 | 结论 | 主要输入 |
|---|---|---|
| P1 | [整补区去掉无穷远因子](far.md) | [含远端的格形量子生成](../cofinal/exterior.md)、[固定角投影](../cofinal/shape.md)、[单端条件预测](../fixed/relay.md) |
| P2 | [物理紧集对偶与凸片楔交的双向强实现](convex.md) | P1、[任意斜楔](../cofinal/speed.md)、[小开盒循环](../cofinal/open.md) |
| P3 | [连通开区的磁压缩、对偶与平面传播](join.md) | P2、开交中 $\operatorname{span}\mathcal R(O)p\mathcal R(O)$ 强闭包含一，$p$ 是磁投影 |
| P4 | [二元微扰的严格性](strict.md)及[有限测试的互补端对偶与闭性传递](complement.md) | [相对熵二次式](../action/information.md)、两份转置行的正交分解、[测试端有限矩阵逼近](../fixed/matrix.md) |
| P5 | [物理开集的共同输出和统一薄口](physical.md) | [物理 Lorentz 网](../armmotion/boost.md)、[原格薄口](../armmotion/window.md)、[每档费用](../selection/bootstrap.md)、[全尺度真压强](../cofinal/bound.md) |
| P6 | [非负折线缺口平面和光面对偶](notch.md)，再到[全部连续次二次光面对偶及有界剖面平移](profile.md) | P2、P4–5、[直缝删除](../armmotion/seam.md)、[半侧模包含](../energy/horizon.md#标准模作用) |
| P7 | [开区环带分裂](annular.md)与[两轨及尾部重接](seam.md) | P2、P5–6、[类空图传播](../armmotion/graph.md)、[直缝和圆缝](../armmotion/seam.md) |
| P8 | [一次平台的对偶传递](plateau.md)，进而[每对有肩轨道的带帽开区对偶](capped.md) | P4–7、[曲边精确对偶](../cofinal/exact.md)、[单侧有限增量](../screening/rail.md#剖面和结论) |
| P9 | [两处外臂不变时的中段对偶](segment.md) | P4、P8、[运动拼接与盘外拆臂](../armmotion/tube.md)、[有限接触](../armmotion/finite.md)、[增添有限臂的单侧界](../screening/rail.md#测量端另含远离标记点的有限臂) |
| P10 | [两份开口的比较](opening.md)和[任意横宽平台的总增量相等](matched.md) | P5、P8–9、共同倾斜片、[单侧积分上界](../screening/rail.md#测量端另含远离标记点的有限臂) |
| P11 | [全部等末端片段的局部替换](replace.md) | P9–10、[两侧交换次序](../armmotion/balance.md)、[有序费用的相加](../screening/rail.md#不读两端和有帽时的相加) |
| P12 | [跨网一致的对数模谱尾与直径积分夹逼](spectrum.md) | 物理正谱锥、两只固定开盒的循环性和有限阶时间能量 |
| P13 | [有限步极限角区两向夹逼](sandwich.md)和[四角模差的定量弱上界](modulus.md) | P11–12、[有限词差额](../screening/gap.md)、[角区几何](../armmotion/end.md) |
| P14 | [全部倍率的联合次高斯界和交叉配对所需的熵](tilt.md) | [六面反射预测](../../continuity/prediction.md) |
| P15 | [短臂内消失面片上的单次有序访问判别](ballot.md) | P14、[有序样本](../secant/visit.md)、[真臂等号](../cofinal/conditional.md)、[二值报告](../column/bit.md) |
| P16 | [自由端整截面相对同截面无限柱的反向对数矩](cylinder.md)及低能态稀有性的排除 | [四段迂回](../entropy/log.md)、[补棱与迭代](../entropy/iterate.md)、[热对角与自由端](../operator/return.md) |
| P17 | [双曲球卷积的严格正平方根](hyperbolic.md) | [临界体积律](../oddgain/volume.md)、一维高斯混合 |
| P18 | [三能稀有记录的等变点与方向信息下界](escape.md) | [稀有载体](../oddgain/carrier.md)、[临界体积律](../oddgain/volume.md)、[物理荷](../fixed/part.md) |
| P19 | [正侧壁的镜像柱与无限静止正盖](roof.md) | [正壁两缝归约](../twoleg/pillar.md)、[薄层迭代](../separated/plate.md)、[联合谱锥](../../ward/flux/cone.md) |
| P20 | [近壁强迫方向的三份小幂、冻结等号的传递](tower.md) | [两色同时退火](../clock/double.md)、[接线矩](../clock/wire.md)、[有向次模代价](../density/submodular.md) |
| P21 | [另一色失效点上接线即开簇接触](carrier.md) | [裸交比](../density/bare.md)、[有限活跃端](../density/anchor.md)、[截断穿越](../clock/neutral.md) |
| P22 | [有限远端的响应比像为零长度集](ratio.md)及固定强度以上点的同时定向 | P21、[固定振幅下的接线亏损和](../density/anchor.md)、[实际号次模代价](../density/submodular.md) |
| P23 | [两色强伙伴和正宽区间的联合像面积为零](image.md) | [区间构造](../armmotion/interval.md)、[裸交比](../density/bare.md) |
| P24 | [读到半张无界镜面的半侧删弱比较](detour.md) | [分离配分比](../twoleg/pillar.md)、[切向谱锥](../../ward/flux/cone.md) |
| P25 | [单面缺一孔时的比较和量子插入过孔](perforated.md) | [局部制备](../twoleg/outside.md)、[物理对偶](../cofinal/exact.md) |
| P26 | [内外筒独立时间和有限正腰的稀有截面](double.md) | P24、[腰部非负切口](../mask/waist.md)、[正侧壁谱隙](../mask/pillar.md) |
| P27 | [内片与外环在同次取样中同时稀有](annulus.md) | P26、[有限外墙](../mask/outer.md) |
| P28 | [同层闭合荷配对与多正壁截面同时稀有](pack.md) | P26、[物理支撑](../armmotion/boost.md)、[本圈正投影](../armmotion/product.md)、[锁住细棱](../mask/wire.md) |
| P29 | [正壁上的整面稀有测试只须一条外臂](branch.md) | [下室](../mask/piston.md)、[横裂](../mask/crack.md)、[分离费用](../twoleg/pillar.md) |
| P30 | [任意共连两端图之间一段自由筒的开合](joinfree.md) | P16、[带外图的比较](../twoleg/rectangle.md) |

P1、P4 中的二元严格性可先单独使用，分别进入[物理协变性](../armmotion/boost.md)和[曲边精确对偶](../cofinal/exact.md)。P3 讨论磁空间上的扩网，P5–11 的主线在物理空间上完成。[磁空间的薄口版本](frame.md)及[条件几何模型](opening.md)独立保留，P10 用后者的抽象比较和光坐标计算。P7 用 P6 中的物理切口和模群。[单侧费用](../screening/rail.md)的前两节只须 P5–6、开片传播与直缝，P8 无须先有 P9。P9 以后才使用有界臂的额外费用，P11 才需两侧交换次序。

## 与脉冲行的接口

以 [Ising 的精确脉冲行](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Contact/Refinement.lean#L28)为参照。原来的姿态参数固定后，P11 给出全部有限路径的实数表，任一水平词上可取共同退让定义的有号增量。由[运动切口 (7)–(8)](../armmotion/tube.md#条件信息及原格直臂)，此表有四点法则、续臂单调和直臂上盖。P10 中每次上升先用同一张近光开片，再在两种旧背景之间比较负项。因每个平台可以有自己的常数，直接由一个低平台分别往上逼近两个目标即可，不需要对台阶总数或各阶斜率给统一上界。结合[固定横宽的增长](../armmotion/growth.md)和[配平周期](../armmotion/period.md)时，长表平带下界与四角极限仍应引用各自的证明。本目录的物理局部性本身并未证明磁场的 W 或 C。

P13 的估计只支付[连续的有限臂读数](../screening/gap.md#给所有短臂共用的连续下界)在一个固定直径区间上的积分。半径和模参数上的四角误差平方积分、模参数零点导数的五次方积分均由该读数积分的平方根上盖，适用于共同内外小开盒上有十二阶时间能量界的收缩。并不要求直臂初斜率离取等有统一上界。

P14 允许所有配对的时间区间有共同内点，只计端点重数。P15 给出非唯一性的实际后果，在一张直径趋零的面片上交换两列报告的次序，需要正的单位报告熵代价。尚缺同次访问内的次线性熵上盖。

P16 对同一个自由横截面成立，排除[自由柱的稀有低能](../relative/rare.md)。此处的对数矩不直接给出包住内端切口的整个三维球壳角律的反向绝对连续。

P17 与[双曲跳过程](../pairball/levy.md)说明正子球嵌入及体积等式本身相容。P18 给一处物理检验，若三能稀有荷存在，在其任意固定态上按均匀方向作双曲距离 $t$ 的保球推进，角记录可读出的方向互信息至少为 $(2-o(1))t$。
