# 从 Ising 的全格距选择到 XY 的证明图

**研究推导，待复核。** 目标是三维最近邻铁磁 XY 在 $\beta_\chi$ 零场自由态的归一磁化场唯一性 W。按证明普适类的方法，把 Ising 的[全列定理](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/UniqueLimit.lean#L29)用作整张图的初值。这里记每一段交给下一段的量、余量如何使用及尚缺的输入。已有推导的详细依赖留在[总清单](../result.md)。两种自旋不要求有共同的磁场律或谱。

## 初值

固定同一个小内窗，沿真实格长取方差单位。由尾部紧性取得候选场。用平面读数的取等条件选出不动场族，在此族附近由一份共同的格胞读数识别候选，同时编码实际访问。把实际位移分到会衰减的方向与有限维中心，在中心上用物理配对构造弱原函数。它应控制一次访问的两端，继而把整族缩为唯一场。

~~~mermaid
flowchart LR
    N["临界态与固定单位"] --> K["紧轨道"]
    K --> E["平面取等与稳定场"]
    E --> C["物理坐标与终点单射"]
    N --> A["同一报告的真实步"]
    A --> C
    C --> D["有限维漂移"]
    C --> B["球面标记的相对配对"]
    D --> P["弱原函数"]
    B --> P
    P --> R["一次访问的端点控制"]
    R --> W["全格距唯一"]
    E --> W
~~~

Ising 的 [plane_endpoint](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/AngularEndpoint.lean#L28) 同时给取等族的不动性与平面比较。[cube_chart](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/Report/Spatial/Neighborhood.lean#L47) 给的是同一开放片上的真实轨道、坐标和后验唯一性。[actual_relative](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/Report/Spatial/ActualRelative.lean#L28) 将中心送到同一真球上，得到原点正定和漂移上的相对反对称界。[weak_control](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Selection/ChartFinal.lean) 同时使用这项配对和同一张图的解析性，继而由 [cube_hereditary](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/Report/Spatial/Hereditary.lean) 和 [hereditary_cft](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/HereditaryLimit.lean#L44) 关掉全列的例外子族。这里有两个不能拆开的要求。实际步与被配对的漂移须相配，收敛到坐标端点还须能辨认原场。

## 在 XY 重新配平

| 分工 | 原格上已经能交付的量 | 对下游的改变 |
|---|---|---|
| 启动以及平面取等 | [无需 W 的柱曲率和正场](../route.md#先在原格取得的统一界)、[保护切分](../guard/strip.md)、[轴迹取等](../pairsector/flat.md)、[整圈](../equator/loop.md)及[真实二次增量](../equator/step.md)给出[全部聚点不动且同势](../equator/global.md) | 不用对每个等式子族分别排除穿越。在任何一个聚点附近排除一次晚期离开就够，另有真实速度的平方尾可用 |
| 坐标 | [共同重块与辨认](../relative/step.md)、[真实激活的梯度单射](../modulus/detect.md)、[柱检测](../precision/speed.md) | 无非磁三次正底时，可直接用有限个固定柱计算一步，不要求给所有可能的输入都定义解析更新 |
| 漂移与配对 | [球面标记互易](../taylor/metric.md)和[驻定解析集合](../transport/reduced.md)使形式漂移有一份[满足相对配对的解析替代](../transport/force.md)。[实际柱系数](../analytic/whitney.md)还给任意两次真实访问间的平移 | 形式理想中的相对精度并未使实际误差相对于速度为小量。距固定点的任意幂仍可能大于速度 |
| 局部端点 | [一个磁秩至多一且无非磁三次正底的聚点](../renewal/rank.md)即足够。任意重数在[不变三四点张量](../packing/depart.md)上有另一组判据 | 这些实现都不要求全体 CFT 离散。尚未证明聚点集中总有一点满足任一判据 |
| 磁读数看不到的项 | [实际可达层](../extended/reduce.md)及[正底排除条件](../extended/eligible.md)已经排除部分额外方向。[角势](../equator/peak.md)对完整物理散度有正费用 | $h>0$ 时先处理真实中心可能漏掉的速度，不能直接以磁柱代全体中心。$h$ 计非磁底能恰为三的对称轨道 |

为什么保留初值。前两段已经能独立启动，标记互易在形式商中成立，且秩一的全列推论已经实际用上同一个报告与球面标记。现有[反例](../../ising-ii/background.md)排除特定的全背景比较，[辅助有限字母例](../rayleigh/obstruction.md)表明平均分隔单独不能提供解析性。[光滑圆柱例](../relative/finite.md#无限阶平坦的障碍)说明仅在驻点匹配所有阶仍不够。三者都没有把真实 XY 的空间分隔、物理配对和原格角势放进同一个反例。

## 把角势的余量交给弱原函数

改动发生在实际步、配对与端点三处。以往要求一个解析坐标同时描述所有真实步，或要求速度对到聚点集的距离有某个幂下界。现在从同一份有限阶原函数取得普通步的正增量，极慢步即使原函数倒走，其损失也按到聚点集的任意预定幂打折。角势只须在后一组的一个子集起作用。

| 编号 | 结论 | 输入 |
|---|---|---|
| Ri1 | [全片有共同的有限阶延拓](extension.md)，对到整个真实聚点片的距离取余项 | X1198、X1210 及[固定点系数](../analytic/shift.md) |
| Ri2 | [同一弱原函数在全部步的带号估计](primitive.md) | Ri1、[正式配对](../taylor/metric.md)、[法向收缩](../relative/finite.md) |
| Ri3 | **[允许任意交替的求和](sum.md)**，非退化访问的绝对长度集中在速度小于预定距离幂的部分 | Ri2 |
| Ri4 | **[再排除角势亏损小的步](dissipation.md)**。若 W 失败，余下的步仍要承担渐近全部绝对长度 | Ri3、[整轴平方尾](../equator/deficit.md) |

具体说，$h=0$ 时只需在一片上，取某个 $M\ge2$，处理 $2s_i\le w_i<\rho_i^M$ 且 $E_i>w_i\omega(w_i)$ 的步。$\rho_i$ 为柱到同片真实聚点柱的距离，$s_i$ 是可和的时间尾，$w_i$ 为全散度包络加时间尾，$E_i$ 是剩余角势亏损，$\omega$ 可取任意关于对数可积的非减正函数。在 $h>0$ 的片内，还须让实际坐标检测相应的方向，或另行约束这些方向的累计作用。

## 用完整速度再配一次

在 $h>0$ 的片内，平方尾仍控制完整物理速度，实际压强仍由第一色磁矩取得。这两点使得只检测磁柱的限制可以从角势一侧移开。

| 编号 | 结果 | 输入 |
|---|---|---|
| Ri5 | [高峰的宽度](width.md)，一次相对高的峰耗掉至少峰值的 $3/2$ 次方的平方积分 | [完整对称矩阵](../extended/matrix.md)、[磁矩速度](../copy/speed.md) |
| Ri6 | **[去掉总长可和的部分](window.md)**，速度至多 $\varepsilon$ 的窗可有 $\varepsilon^{-1/2}$ 量级，角势亏损在整窗与 $\varepsilon/\log^{1+\delta}(e/\varepsilon)$ 同阶 | Ri5、X1081、[实际的一步](../equator/step.md) |
| Ri7 | **[反复穿出迫使一组实际磁压强有正的有号差](pressure.md)**，任何秩与额外荷均可 | Ri6、[有限次消矩](../equator/mean.md)、[强场整圈](../equator/loop.md) |

因此可以改为在一个聚点附近排除这种有号差同反复穿出并存。此前[秩一的下界](../equator/section.md)依靠沿一维弧的解析峰宽，现用对称速度方程承担此项。上盖需要优于未归一的速度一次量，只有固定强度磁压强的逐点收敛仍不够。

## 用全体解析参数作同坐标的参照

[有号自由壁的强场估计](../massive/annulus.md)使[空间展开](../massive/polymer.md)可支付完整体积。[移动模板和局部微分](../massive/README.md)把这项上盖转给驻定弧，继而使强球源的常数对全部参数一致。于是 [Ri8 同一窗口内的配准](sheet.md)可以在满维图上使用真正和实际磁柱值相同的解析参照。这一步没有再索取邻近真实聚点的存在性。还需把实际方程在磁图附近的误差估到该窗口的尺度内。

## 将驻定参照提升为正磁场

[实基点的正权调节](../realization/README.md)使收敛驻定弧在共同实邻域上具有磁概率性、反射正性和全部字母的正底。由此在满维片只差[单侧有限盒判据](../analytic/oneexit.md)的局部输入即可排除首出。该判据不要求所有实参数都来自原格，也不要求对每份参照重作实际轨道上的全套分析。具体只须在少数细盒，用实际律的二阶小局部项加边带项表示一次概率差，余量在总变差下比互距高一个正幂。若能把[真实分隔](../relative/matched.md)及其对局部误差的控制传给新驻定律，就有望从两侧各自的空间尾构造此项。此后还须把非满维片和额外物理荷接入。

[分歧区的探测](../frontier/README.md)对这一步给出另一种分工。先在固定微观网格上保留末端状态的真实分隔，向上逐档生成报告。传递到任意中间尺度时，不要求该层报告本身 Markov。只检验少数支撑分开的区域，固定深度的局部报告坏事件能否在共同正权下同时保持小量。若这一点成立，就用 Fr4 把整圈分隔传到极限，然后还需达到[单侧输入](../analytic/oneside.md)中的精度。

## 已传到正驻定参照的部分

[微观正权及带字母的变换](../tag/README.md)把上段的检验接到同一份试验。无字母的配分取原来的双端解。有字母时只多调一次两色首磁矩阵。原始状态继续下移，最后只须在[一批互离位置](../frontier/list.md)计算基点的小概率。[整圈分隔](../tag/local.md)遂能在驻定实参上直接使用，允许两端全部层数。由[磁场芽](../analytic/openring.md)和[整胞传递](../analytic/packetmoment.md)恢复了实际柱上的谱分解所需的一部分环境。与 Ising 的粗图比较，这次把统一的开放片缩到了一族正驻定参照及各自的微观正近似。现阶段最重要的是从这里拿到[两律的单侧误差精度](../analytic/oneside.md)，还须把额外物理荷及维数较低的驻定片接进来。

## 首次把驻定参照用于同柱选择

由[径向长串](../analytic/radialnest.md)或[一张短报告](../sixshell/short.md)，现在可对[嵌套报告环](../analytic/portion.md)控制同一份样本上的条件失配。每一段只将这部分传至下一段，余下在本球面按实际磁二阶结算。[任意支数的图](../tag/forest.md)因此能与外面任意多的原报告配对。这就把[微观校准](../tag/fast.md)的任意固定幂用到随精度增长的整盒，得到[正驻定律的未减势](../analytic/triallimit.md)和[地方下界](../sixshell/trial.md)。

在无三次非磁正底的聚点，这使[强距离比较](../joining/compare.md)适用于一条实际链及一份任意近的解析驻定参照。若驻定图满维，取实际柱与参照柱完全相同，实际一步便同时需要速度的一次下界与二次上界。[首出法](../joining/sheet.md)给 W。若 W 仍失败，每个无三次非磁正底的聚点都要有至少三个磁三次不变方向，且中心形式漂移不能全零。选择环节的余下问题是处理非满维驻定集，及在实际侧有三次非磁正底时去掉原来所需的严格体积幂。

## 对任意磁三次重数的选择

[从实零层出发](../arrival/README.md)解决了上一节的非满维情形。将形式漂移的整闭包主化后，只缩短一个坐标，在漂移次水平内连接实际磁柱与驻定参照。收敛驻定表可以从该处控制真实展开。[解析表的余项](../arrival/residue.md)在路上只达到漂移同阶，但在速度方程中多乘一次路长。于是最后仍可用 Ising 粗图的[解析相对配对及弱原函数](../arrival/select.md#解析配对给长度)。所得结论为有一个无三次非磁正底的聚点就有 W。

## 最高矩的余量与额外物理荷

[实零层上的任意阶相容](../extended/whitney.md)和[主化坐标上的逐项相除](../sixshell/divide.md)使实际磁步在任何物理荷下都能用同一份解析漂移。代价是窗口内真实字母与正驻定参照之间的独立距离 $d$。取最高矩阶 $\rho$ 严格大于主化所需的次数，就只须[在该矩上取得一次改进](../sixshell/summation.md)。更低的每阶已有对应上盖。

余下的坏情形在每个聚点都须给出[真实高比检验](../activation/pair.md)。它在驻定端极稀有，在实际端通过单点和一枚外部事件保持临界的空间三次幂。单点归一以后[确实给出三次非磁正底](../activation/profile.md)。反例窗口的速度及同心环带的移动又给[两向任意空间幂](../extended/egress.md)，额外费用在对数指数上恰是 $\rho/2$。由[实际高度指数](../activation/threshold.md)这样的轨道在后续时间共生于一份子群，其所有非平凡荷的底能都至少为三。由[两孔检验](../sixshell/offdiag.md)反例还要使两孔条件积的整块密度准确损失 $\rho$ 次。

在这里，Ising 证明中由带边界条件的报告给统一解析控制的步骤还缺一个 XY 输入。一种充分的补充是[单孔反向概率](../sixshell/cavity.md)，只查高比事件的低分辨率报告即可。[辅助小报告](../closure/screening.md)在整图及两种单切图上都能取得所需概率。两处同时切开时，允许由额外物理荷在两端之间传播，须对这部分再作估计。

## 在真实轨道上恢复正底的整面归一

这里改用 Ising 证明中另一项分工。相对配对需要把所有真实位移搬到同一张保正的物理图上。磁图已有解析漂移，三次正底与磁图的距离则要从实际步本身读出。[代数峰](../activation/envelope.md)令整段的[完整速度严格小于半阶](../activation/slow.md)，于是可以使用增长对数长度的[特殊共形比较](../sixshell/reflect.md)。在每个预先给定的幂精度下，[实际律的局部换权](../gas/return.md)把磁参照读成真实测量的一份乘积。在这层报告上，若 $f$ 是[单枚活动的非磁三次系数](../sixshell/cubic.md)，则
$$
      a=|f|=d^{\rho/2+o(1)},\qquad f/a\to\sum_\chi c_\chi v_\chi ,
           \qquad c_\chi\ge0,\quad\sum c_\chi^2=1 .
$$
按[逐轨道比较](../gas/source.md)和[两向振幅比值](../closure/ratio.md)，$c_\chi>0$ 识别出真实真空坐标与 $a$ 同阶的全部三次轨道。对每一条这样的荷，任意非负面向量 $u$ 及其原格二阶强代表 $u'$ 有
$$
               [u'\wedge C/(\kappa a c_\chi)]
                             =u\wedge C W_\chi ,\qquad C>0 .
$$
这里 $\kappa$ 是单位球体积，$W_\chi$ 是将正底入射点在球内作均匀平均的角权。[等号证明](../gas/exact.md)先在真实格上用同一枚活动给两侧作测量，以[反向正列的外点公式](../closure/partner.md)补足单侧截幅的另一向。它把[单盒检验](../fixed/test.md)中可能的欠量消去。相同归一进入实际漂移及相对配对的阶数还要另算。特别不能因漂移对这批荷没有磁线性项，就在最高矩上将其删掉。

## 磁坐标与额外方向在同一步上的差额

[单枚的准确磁响应](../gas/general.md)、[两段反演](../gas/inversion.md)把一个非磁三次点同其余磁点的实际配对读到了 $a$ 阶。故一个强度为 $a$ 的非磁插入对磁步的影响可以达到 $a^2$。[同一层上的正底速度](../closure/drift.md)已须同时保留伸缩矩阵作用于一枚活动的项和两枚活动融合的项。磁端则以[共同的采样多项式](../calibration/actual.md)消去有限测量的快频率，将[磁点矩的同一组坐标](../calibration/common.md)与[真实局部剩余权](../closure/residue.md)相接。这里需要等式中二次项的准确系数。若只把 $a^2$ 当误差，沿解析驻定图移动时，磁漂移可以全为零，这项误差仍未受控。

另一处可用的余量来自平面。[真壁分支判别](../extended/chamber.md)和[有限面网的重抽分类](../extended/netcharge.md)给出附加方向能传递时必须保持的规则。在一只闭壁上给定各孔之间的真角，若独立补孔，则每孔均能改动总荷。真空联合律只容许各孔改变量的和为零。在正距的三孔及更多孔上，留出一孔时其余任意组合均有正的条件质量。因此，若利用 XY 的原格正性排除这种规则，也能回到同一张选择图。须控制的是条件支撑，某个双点相关很小仍允许它承载少量完全确定的信息。

## 已能配对的速度范围

若全列选择失败，在任意一份聚点处均有[低速长窗](../closure/epoch.md)，真实速度 $w=o(a^2)$，非磁活动大小为 $a$。在这批窗口内，[近一簇的两步作用](../closure/twopoint.md)给势所需的磁度量，[同一步的实际测量](../closure/match.md)认出所用的底空间长度。[磁功](../closure/tilt.md)中的一份混合项与[非磁功](../closure/energy.md)中的对应项完全抵消。[合在一起](../closure/relative.md)，对某个固定 $\delta>0$，忽略段端的指数小尾，有
$$
       |\mathcal E^+|\lesssim a^{2+\delta},\qquad
       \Delta\mathcal E^+=\ell |V|^2+o(w^2)+O(w a^{2+\delta}) .
$$
这里 $V$ 是实际速度向量，$\ell$ 为报告的对数步长。因一步位移已含 $\ell$，磁侧原函数的系数为 $1/\ell$。用这个系数也已校正[较早的估计](../closure/joint.md)。若 $a^{2+\delta}=o(w)$，已经能看见沿实际轨道的严格正功。在更慢的窗口，误差仍会盖掉主项。即使在每步正功成立的区间，还须用势差控制总路长。

## 排除三次额外方向的另一路

按[仅须在一处做选择](../arrival/select.md)，只需有一个聚点没有 $d_\chi=3$ 的非零物理荷。用[四个实际色号的磁化质量](../flux/mass.md)和[四荷比较](../flux/fourth.md)，任何这一类荷都须满足 $L_4\le3$，其中 $L_4$ 是该聚点普通磁场内旋转权四的最低能量。**等号亦已由[逐层小洞](../flux/threshold.md)排除**。确实若 $L_4=3$，所有额外荷的底能都高于首单态。于是[复制很小的自由洞](../flux/dilution.md)可在铁磁图上作有限强度的改变，一端只插一枚额外荷的质量仍可任意小，四荷磁传递却[每一档都能严格降低](../flux/attenuation.md)。所以 W 失败时每处必须有 $L_4<3$。目前尚未给出某一处的反向谱界。

已有三种检验针对留下的情形。

* [最低磁单态的三点值严格负](../flux/thermal.md)，且[物理荷与非零磁权同在的能量严格超可加](../flux/offset.md)。前一项的磁能量低于三，后一项不能取磁权零。
* [每个荷在完整相位表上的熵率](../extended/allrate.md)正好是 $d_\chi$，只读共同环可能丢掉一部分率。这个等式本身未给 $d_\chi>3$。
* [两环夹层的端号](../sixshell/bit.md)在给定振幅后按两个独立的 Ising 核重抽，壁上的荷须辨认两色奇偶的乘积。[读数可限到强接触集附近](../sixshell/orientation.md)，[同色路径还能绕开另一色可指定的任一固定片](../flux/detour.md)。目前能逐片改变要求，还没有在同一张闭壁上排除这种乘积读数。
