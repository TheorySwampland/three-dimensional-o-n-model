# 从原格消元到不动场弧的解析坐标

**研究推导，待复核。** 三维最近邻铁磁 XY，取 $\beta_\chi$ 零场自由态。记 $P$ 为伸缩不动磁聚点，$E_P$ 为内部及立方不变的能量三磁层。A1–A7 先在基点用 $\mathcal K_P=\mathcal H_P$，A6 连此条件也不需。A8 起把整个构造放宽至基点的非磁物理荷底能都不等于三。以下结论都不预设真实割线。

[Ising II 的解析图](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/Report/PolymerChart.lean#L85)将实际读数的识别和独立复变量上的有界延拓分开。XY 的[平均后验估计](../rayleigh/obstruction.md)在稀有事件上有解析性障碍。本目录选用任意多条原格消元链的磁矩，限定一次插入所动的链数，换取可迭代的全纯界。实际识别只用磁谱及原格散度的分离配对。

## 依赖图

| 编号 | 结果 | 直接依赖 |
| --- | --- | --- |
| A1 | [带标记的磁矩表](network.md)对每枚标记保留 $B^{-20}$，只按磁腿及链数付常数 | [自由壁收缩](../copy/filter.md)、[多盒删边](../transmission/finite.md#一份真场上的多盒)、[全尺度柱曲率](../cofinal/bound.md) |
| A2 | [空隙和切口](geometry.md)控制插入位置的积分，给所有改图的共同权 | A1 的几何定义 |
| A3 | [两端围道](resolvent.md)给三次投影、单腿接触和无穷远积分的全纯延拓 | A1–A2、[低带更新](../copy/renew.md)、[完整带](../copy/physical.md)、[首层](../screening/low.md) |
| A4 | [一次插入](insertion.md)给任意秩的全纯场 $V_u:X_\eta\to X_{\eta'}$，界为 $C|u|/(\eta'-\eta)$ | A1–A3、[三次响应](../isolation/insertion.md)、[本层减项](../isolation/resonance.md) |
| A5 | [有限控制路径](flow.md)对整张表给收敛的齐次展开和唯一性，另有闭路的二阶必要条件 | A4、[忠实性](../modulus/detect.md) |
| A6 | [真实访问的平均引理](average.md)在有限相对长度下把端点差识别为精确三次方向，允许四次附近根分裂 | [实际格长速度](../copy/speed.md)、[自由壁传递第一式](../copy/relay.md)、[散度峰的旋度代数](../copy/peak.md) |
| A7 | [实际不动场弧](visit.md)在秩一时解析到两端，任意秩在有界变差时由有限组有向磁路径唯一决定。给基点任意阶检验 | A3–A6、[秩一总变差](../comparison/variation.md)、[同层谱斜率](../copy/renew.md) |
| A8 | [固定磁谱片及真实邻域](spectrum.md)分别放宽 A1–A7 的条件。无非磁三次底时给邻域内三次磁带的秩稳定 | A1–A7、[单镜到六臂](../screen/crossbox.md)、[实际高度尾](../extended/height.md) |
| A9 | [任意重数的分数步](fraction.md)在真实格长给 $u_*=v+O(a^2)$，含非对称矩阵 | [三次根递推](../extended/history.md)、[单重的分数步](../extended/triad.md)、[实际截断](../extended/truncate.md) |
| A10 | [真实图的格长微分](actual.md)允许点数随格长增加，每条未改链均保留收缩 | A1–A2、A8、[无散 Ward 式](../copy/ward.md)、[局部改动](../extended/contact.md) |
| A11 | [一条新臂](point.md)在空位上把真实散度换成一个标量导数，相邻选择差二阶 | A9–A10、[梯度穿过消元](../extended/history.md)、[三臂分部求和](../extended/triad.md) |
| A12 | [中心化的两端更新](shell.md)把接触和远端各壳的标量恢复到二阶，保留壳数的正幂 | A3、A10–A11、[一荷余项](../extended/contact.md)、[各腿的单位](../mobility/kelvin.md) |
| A13 | **[整张真实表的方程](drift.md)** $\dot Y=\mathcal U(Y)v+O(a^2)$，$\dot v=-D(Y)v+O(a^2)$，$\mathcal U$ 全纯且只损一级，在实际三次方向恰为磁响应 | A4、A8–A12、[实际速度](../extended/history.md) |
| A14 | **[秩一的解析不动弧](selection.md)** 同段到达别点迫使解析解全部阶退化，且足够小的同段到达从头至尾的聚点都不动 | A5、A13、[总变差](../comparison/variation.md)、[非磁低荷的接入](../extended/bottom.md) |
| A15 | [两尺度反射配对](pair.md)以正定的有限 Gram 表解析读出任意秩的实速度，误差 $O(a^2)$ | A9、A13、[三次态忠实性](../modulus/detect.md) |
| A16 | [同参场的横向误差](distance.md)在短弧上沿两个方向传递，$|D|\le C\sqrt{|v|\delta}$。固定表的放大族给近三次速度上界 | A13–A15、[标量零点估计](../comparison/stop.md) |
| A17 | [双向倍率及速度峰](plateau.md)对数权下速度受近五次幂控制，峰值比此距离的每个幂都小，根及各阶 Lie 导数有峰值乘对数幂上盖 | A5、A13、A16 |
| A18 | [不动弧上的磁维数曲率](curvature.md)为 $-4\pi I_X(A)$，磁斜率不必为零。复返极值点给两种符号 | A14、[三次态减项](../copy/subtraction.md)、[磁维数驻点](../passage/extreme.md) |
| A19 | [混合四点的两份反射表](mixed.md)给 $I_X(A)$ 的绝对收敛展开及只用有限谱的指数尾界 | A18、[中心对称交比](../oddgain/paired.md)、[首标量](../oddgain/simple.md) |
| A20 | [首中性标量及其混合词](thermal.md)有同一曲率式，允许外腿能量变化 | A18–A19、[首标量间隔](../oddgain/band.md)、[低带围道](../copy/renew.md) |
| A21 | [逐次球孔公式](repeated.md)给磁腿、首单态及三次态任意固定词的全部导数及阶乘上界 | A3、A8、A14、A20 |
| A22 | [复返弧上的同一概率](current.md)使两种维数的斜率有正半定积分，有限反射表的二阶读数须满足两条严格不等式 | A15、A18–A21、[复返路径](../passage/complete.md) |
| A23 | [真壁上高于一阶的相对矩](wall.md)控制 $\mathcal V_R/a(t)$，单腿减项仍有距离正幂 | [梯度消元及高度尾](../extended/height.md)、[散度粗化](../extended/truncate.md)、[一荷余项](../extended/contact.md) |
| A24 | [单格的伸缩 Ward 式](cell.md)允许任意真外测，指数窗展开在碰撞附近仍有阶乘余量 | A23、[整壁平移](../extended/translation.md)、[单腿参考](../copy/speed.md) |
| A25 | [任意有限报告盒的格长得分](report.md)有某个 $u>1$ 的 $L^u$ 上盖 $C(1+L)^4 a(t)$，不损速度幂 | A23–A24、[远端偶预测](../pulse/direction.md) |
| A26 | [单点条件比的导数有相对指数尾](root.md)，给概率加权实坐标的整段导数界 | A25、[完整报告环](../relative/matched.md) |
| A27 | **[不动弧上每格 Fisher 信息严格正](fisher.md)**，有真格胞局部插入、指数尾字母势、体积归一的 $O(L^{-3/10})$ 误差 | A18、A24、A26、[能量读数](../modulus/label.md)、[三次态单射](../modulus/detect.md) |
| A28 | [任意长度有限盒的共同范数和两场配对](match.md)，按有向参数在实际内部实段 $C^1$ 收敛，固定盒的最近点以 $v(1+o(1))$ 走动 | A13–A16、A25–A27 |
| A29 | [一格内有界观测](probe.md)到最近弧点的总变差至少为 $c\lvert v\rvert$，只用同一个单位，允许目标场振幅另行择近 | A28、[磁响应单射](../modulus/detect.md) |
| A30 | [固定通道的一阶真壁收缩](gain.md)允许有号核的质量集中。先将标记分出首荷，再用各距离环的平均控制余项 | [固定概率通道](../relative/step.md)、[一荷系数](../extended/contact.md)、[实际盒内定标](../relative/matched.md) |
| A31 | [逐代格胞的真实尺度变化](iterate.md)在有界比例访问深度内有一致相对矩，两次重启之差有伸指数尾 | A23–A24、A30、[真壁平移](../extended/translation.md)、[反向密度](../entropy/iterate.md) |
| A32 | **[共同通道的真实相邻步](chain.md)** 在全部报告盒满足 $C(1+L)^4a(t)$ 的概率差，根与边缘加权坐标的归一步强趋于固定律切向 | A25–A26、A28、A31 |
| A33 | **[固定律的实际切向](limit.md)** 为三次势 $U_3 A$ 的整格和响应。根对数比方向恰为 $\partial U_3 A$，体积 Fisher 信息严格正 | A27–A28、A32、[整格谱](../modulus/packet.md) |
| A34 | [整条晚期轨道可用同一字母](cover.md)，[同一真场的核在局部自由图确有二阶收缩](strong.md)。补足 A31–32 中随步数增长的重启比较 | A30、[逐档补读](../interior/ladder.md)、[全部聚点不动](../equator/global.md) |
| A35 | [后验熵提升](entropy.md)给任一有限格长的实际根势，起始代价 $O(R^2)$。每次更新精确写成 $\mathcal P H+M$，新项在各固定矩中有共同指数尾 | [整环局部检验](../relative/matched.md)、[给定前缀的分隔](../interior/ladder.md) |
| A36 | [把势的全部历史压入一个真格盒](carry.md)，只余真角标量、单格零和核及有共同上盖的未装入项。多步真角求和只按最外圈壁预测计费 | A30、A34–35、[反向对数矩](../entropy/iterate.md)、[单场的两种转移](../modulus/packet.md) |
| A37 | [根梯度看见全部磁低层](read.md)。在真角与私有核的联合表示中允许任意 $p>1$ | A36、[单盒预测](../aperture/cube.md)、[低层检测](../pruning/relevant.md) |
| A38 | **[未相减的实际根势有任意高矩的统一指数尾](bounded.md)**。局部初始项 $S_0^2 e^{-\lambda j}$，全局可一次启动。高矩集中用 $p$ 次方本身作自由壁消元 | A34–37、[单镜任意幂传递](../screen/crossbox.md)。局部或全局分别要求用到的聚点无非磁物理底能 $\le3$ |
| A39 | [两端最后截幅](clip.md)以真势差的条件平均读出归一的换表根差。中间改字不付截幅损失 | 未相减的高矩势、[同尾耦合](../modulus/letter.md) |
| A40 | [增长盒的四角估计](box.md)使换表根在全部固定空间多项式权逼近一列准确梯度，不要求这列原函数有界 | A39、[祖先四角](../armmotion/rectangle.md)、[单一切口](../multiplication/slice.md)、[光滑换表](../rayleigh/switch.md) |
| A41 | **[实际缓增割线无 Jordan 项](jordan.md)**。准确梯度的 Casimir 三次读数为零，故 $\nu_j=\nu_0$ | A40、[角向三点递推](../modulus/angularshift.md)、[仿射项系数](../modulus/driftindex.md) |
| A42 | **[最近同参不动场距离严格大于一步速度的量级](near.md)**，即 $\lvert v\rvert=o(d)$，$d$ 只用同一字母律的有限盒边缘族。可在每个开子弧内再选小弧成立 | A32–34、A38–41。整条晚期轨道上用 A38 全局条件。无需假定归一差在某个固定盒上非零 |
| A43 | [非磁正底的极限仍是非磁正底](threshold.md#正底能的极限)，无需给相邻场的特征标选一一对应 | [完整物理谱](../copy/physical.md)、[真面正锥](../cofinal/polar.md)、[各荷正底单重性](../fixed/cone.md) |
| A44 | [用高度有界的测量检验原格镜](threshold.md#一张固定的原格镜)。合并分离小盒并先截幅再预测，以 $O(R^{d-3})$ 倍高度保留底能 $d<3$ 的强度 | [完整径向展开](../pairball/radial.md)、[正锥](../pairball/shell.md)、[三以下磁低带](../oddgain/band.md)、[单镜传递](../screen/crossbox.md)、[多盒删边](../transmission/finite.md) |
| A45 | **[任何非磁三以下底能都迫使另有一列从下方逼近三的非磁底能](threshold.md#在所有更晚的格长取下确界)**，极限场有非磁三次正底。故 A38、A42 的全局条件可只检查非磁三次正底 | A43–44、[全部聚点不动](../equator/global.md)、[正底的原格制备](../fixed/bright.md) |
| A46 | [取足够大的有限二面群作为内部群](anchor.md#选择有限内部群)，低层至三的不变量全部为 $O(2)$ 不变量，仍有逐档补读和真核收缩 | A8、A34、[逐档标记](../interior/ladder.md) |
| A47 | **[同一根测量配准弧参后的两步整盒误差](anchor.md#由当前距离取得所需的双向时间)** 在非空小弧上统一为 $C(1+r)^M d^\gamma$，速度 $O(d^\gamma)$，$1<\gamma<\rho$。达到半数的盒至少有对数级体积，受 (9) 的大值限制 | A32–34、A38、A42、A45–46、[整盒超一次配对](../equator/reverse.md)。用固定柱导数和 Baire 取得沿弧统一常数 |
| A48 | [相对两面混差恢复实际根势](face.md)，可能无统一矩的部分只用零场先验在固定张数真角面上的读数，与报告核无关 | A35、[已知真角间的信息密度](../surplus/seam.md)、[完整环分隔](../relative/matched.md) |
| A49 | [换格长时不经预测的准确恒等式](tile.md)，任一固定方块之和只差一个各矩有界的量就可从外侧取得 | A48。允许加入局部平移差 |
| A50 | **[保留在邻格和中的高矩集中在全部物理能层消失](twice.md)**，对任意 $p>1$，最高矩本身可作自由壁输入，不要求无非磁三次正底 | A49、[大盒外部平方界](../armmotion/outer.md)、[单镜到整壁](../screen/crossbox.md) |
| A51 | [母格平移差商上的大值收缩](spike.md)，在充分大母格上 $p$ 阶集中费用至多 $C N^{3-p}$，$p>3$ 时有严格收益 | A50、[分离自由盒](../transmission/finite.md) |
| A52 | [共用端点和平滑的零场真面](spline.md)，同时保留整块的外面表示、根式和不经真壁预测的四重卷积换格长公式 | A48–49、[穿带信息密度](../surplus/seam.md) |
| A53 | [先在横向两轴求和](plane.md)，可将一枚零场读数换成只用单格厚度的反射对称薄片，两片相接只有有界误差 | A52、[任一偶内测的两侧估计](../pulse/direction.md#原格的一个偶读数估计)、[自由盒反向对数矩](../entropy/iterate.md) |
| A54 | **[全部时间位移的反射下界](slab.md)**，交叠区间也适用。对短区间先补长，再用循环群平均解带有正转移的相接式 | A53 |
| A55 | **[归一协方差每一层的横向和均为零](contact.md)**，全部二阶矩消失，四重平滑权在通常二阶矩中给严格负幂 | A37、A52、A54、[内外密度](../aperture/cube.md) |
| A56 | **[实际报告势的统一指数层尾和任意高矩](absolute.md)**，固定充分大起点后沿整条等比轴成立，含各个固定律。不加任何非磁底能条件 | A34、A50–52、A55、[反向对数矩](../entropy/iterate.md) |
| A57 | [原混差势的一步等于逐档熵更新加上有共同矩的平移差](coarse.md)，在同一外角上按补读位置作长方块混差 | A35、A48、[逐档检验](../interior/ladder.md) |
| A58 | **[平滑后仍有同样的相邻步公式](commute.md)**，可直接用于[超一次中心估计](../equator/secant.md)。移动不同轴产生的二重平移差成对抵消 | A52、A56–57 |
| A59 | [互离小盒可把一阶和二阶费用分开传播](remote.md)，二阶项在有充分访问深度时得任意三以下幂。仅取真实二阶上盖加任意空间幂时无须深度 | [有限高度限制](../extended/restriction.md)、[单镜到整壁](../screen/crossbox.md)、[同时切盒](../transmission/finite.md) |
| A60 | **[挖孔估计无需磁带条件](puncture.md#同时挖多孔)**，四条共用顶部的路径分别给一只相互离开的小盒，整份极端区域若顶部正常则只付 $O(d^{2\rho-1/5})$，不要求访问深度 | A59 的多盒式、[共同顶部](../equator/excision.md)、[稀疏补读](../equator/sparse.md) |
| A61 | **[两份内部改写的长矩形恒等式](rewrite.md)**。相同外圈下，平滑平移差按路径准确消去。按同一色序补真角，长矩形只剩中心核和指数小的坏集，有全部共同矩的联合局部读数预测到 A58 的势 | A48、A52、A56、A58、[整格胞预读](entropy.md#先看补读的局部对数密度) |
| A62 | **[粗测试的全部支撑可以同时删去](erase.md#粗测试的整个支撑都可删去)**。保留各个中间母格的完整薄层后，真实有号偏差只损 $O(\pi H^{-c})$，近区所有小盒坏点也可由一次网格平移避开 | A46、A59–60、[固定正核](../interior/ladder.md)、[对数峰](../rarity/peak.md)。没有估计给出联合薄层后的粗测试概率 |
| A63 | **[一张原格面上的真小概率保留任意接近一的幂](slice.md)**，可在多项式分离距离上用作真实壁预测的起始费用。对同类正算子局部事件，[两次体积约束](../trial/rank.md#两个半径)可放宽到 $D(P)>3$ | A59、[单层正插入](../locality/slice.md)、[单镜传递](../screen/crossbox.md)、[两端可用幂](../trial/rate.md)。一般三维正事件缺算子半正定 |
| A64 | **[任意三次磁态的固定字母表示和各处不同层数的远标记式](mark.md)**。首项只有真实磁响应、同一腿常数和磁维数的对数项 | A27、A33、[三次势谱](../modulus/packet.md)、[球面代表](../oddgain/fixed.md)。不预设真实弧 |
| A65 | **[两份不动字母律的割线给任意固定组磁点的同向超一次式](extract.md)**。各腿分别消去两场的有限谱，首磁根只取一个双重归一。包括两种标量的读数、任意固定一批解析表坐标 | A64、[整盒配对](../equator/reverse.md)、[完整谱秩](../copy/physical.md)。磁秩任意 |
| A66 | [允许所有小间距及重叠磁窗](collision.md)的同一割线，固定阶先定。各簇从中间尺度向内只作根模不超过一的递推 | A65、[最近邻积分](cell.md)、[同心球嵌入](../modulus/label.md)。常数可依赖点数 |
| A67 | [反向预测的任意有限矩均保留奇标记的磁幂](predict.md)，允许任意位置的母胞位串和每步的局部截断 | A64、[球芽的实矩传播](../weakform/digit.md)、[单子位弱作用](../relative/reverse.md) |
| A68 | **[任意多项式远距的奇标记乘积保留超一次割线](word.md)**。先在每层分别传递实际、参照及三次预测，只在终端合并 | A67、[完整报告环](../relative/matched.md)、[相对精度](../precision/ratio.md)、[三次得分矩](../precision/tangent.md)、[整盒配对](../equator/reverse.md) |
| A69 | [按层合并邻近点](merge.md)，所有距离同时得到逐腿的最近点费用，允许任意重合方式 | A68、[任意形状的完整带](../relative/bandcut.md) |
| A70 | **[任意磁秩的当前场相对基点有磁点、磁窗的同向割线](resolve.md)**，超一次误差。有限组磁矩足以检测全强距离 | A5、A34、A64–66、A69、[实际速度段](../precision/speed.md)、[真壁一荷](../extended/contact.md) |
| A71 | [在格胞交界作局部反向预测](corner.md)，保留原通道并在所有有限矩中分出完整低磁层 | A67–68、[有限带球芽](../modulus/hole.md)、[球面实矩](../weakform/digit.md) |
| A72 | [两端各用本层单位的实际、参照和一次配对](endpoint.md)可同时写成一份局部传递，允许任意预定的余项幂 | A64、A68–71 |
| A73 | **[三角逆与局部传播的两侧消元](close.md)**。借助参照的低层可读性，真实余项也保留三以上的指数，允许另换内端及外端 | A71–72 的局部上盖、参照的三角逆收缩 |
| A74 | **[每条消元链的超一次割线](tail.md)**，余项带 $B^{-(3+5\delta)n}$。链长可达任意固定倍的距离对数 | A8、A71–73、[低磁模板](../extended/filter.md) |
| A75 | **[当下场的三次矩阵割线](matrix.md)**，$D(Y(t))=-4\pi\mathcal C_Q(z,\cdot,\cdot)+O(d^{1+\epsilon})$。同时适用于 $G,w$ 及投影矩阵 | A3–4、A7–8、A11、A13、A70、A74 |
| A76 | [逐阶中心势的指数空间尾及柱得分的任意有限矩](exponent.md) | [中心形式图](../taylor/center.md)、[高矩势谱](../relative/variation.md)、[全阶局部化](../taylor/prefix.md) |
| A77 | [驻定形式律在任意层的完整报告圈有指数分隔](regional.md)，允许其余支撑只在细层可读 | A76、[单点形式 DLR](../relative/formal.md)、[完整厚带](../relative/bandcut.md) |
| A78 | [固定阶小盒条件核与任意长单腿的展开](polynomial.md) | A67、A76–77、[任意阶实柱](../taylor/center.md)、[相对精度](../precision/ratio.md) |
| A79 | **[多个层次的有界局部读数可同时取任意高阶](boundedword.md)**。个数允许为距离对数的固定倍，只有正阶作用点损失矩 | A77–78、A69 的合并树 |
| A80 | **[一整批磁腿的报告圈预测有乘积二阶上界](ring.md)**。以小自由盒下的本地预测代真预测，不反向使用删边密度 | A65、A69–70、[真预测](../aperture/kernel.md)、[真实环](../relative/matched.md)、[同时删边](../transmission/finite.md) |
| A81 | [按参照磁幂归一的对数个远标记也能与驻定参数比较到任意阶](many.md) | A77–80。全部预测移到各自圈上后才截幅零次 |
| A82 | [增长点数的实际磁矩与解析表按各腿本层单位比较到任意阶](manyfield.md) | A80–81、[柱归一控制](../transport/order.md)、[局部图换位](../leaf/slot.md)、[全阶字母恢复](../leaf/return.md) |
| A83 | **[$F\equiv0$ 时整张磁表的范数差小于任意预定幂](full.md)**。两份不动场可在有任意额外荷的共同片上比较。无非磁三次正底时还包括等比轴上真实场及修正表 | A8、A10、A13、A82、[有额外荷的不动片](../extended/fixed.md)、[速度检测](../precision/speed.md)、[时间尾](../taylor/chart.md) |
| A84 | [非零形式漂移下用约化有限代数作实代入](remainder.md)。先在未取商的原展开内提高矩，使代入误差幂不依赖矩 | A76、A78、[约化理想](../transport/reduced.md)、[标准余项](../transport/graph.md)、[任意阶实际柱](../taylor/center.md) |
| A85 | [增长标记在约化代数内的同时比较](filtered.md)，固定阶 $k$ 保留 $D^{(k+1)/2}$ | A77–81、A84 |
| A86 | [在约化图上给每个归一标记词选择可控全纯代表](restricted.md)。不在零集外要求物理关系 | A82、A84–85、[分支满秩参数族](../transport/wedge.md)、[整张解析图](../transport/graph.md) |
| A87 | **[任意秩、任意退化时整张磁表到约化解析图的距离](proximity.md)**。不动场为 $O_N(d^N)$。当下真场为 $O_N(d^N+\lvert u\rvert^\epsilon)$，$u$ 为一步真实柱增量，$\epsilon>0$ 在 $N$ 以前固定 | A83 的整图计数、A84–86、[有额外荷的不动律](../extended/fixed.md)、[真实一步检测](../precision/speed.md)、[实解析梯度不等式](../isolation/angle.md) |
| A88 | [两份实际链中用一侧真壁选择统一模板](mobile.md)。无需基点附近的某份不动字母律与两者同距 | [真实高度消去](../extended/height.md)、[有界外行](../trial/rate.md)、[中心化偶传播](../pulse/direction.md) |
| A89 | [整格势的物理读数与私人核的准确移动递推](carrier.md) | A34、A88、[整胞求和](../modulus/letter.md) |
| A90 | **[微观位移差只损一份超一次余项](phase.md)**，对接近二次的小势先以全格一阶传播，再用高层收缩和私人核收缩 | A88–89、[单镜到整壁](../screen/crossbox.md) |
| A91 | [实际低层矩阵和有限柱观测有共同指数尾，固定长度极限的系数有单侧左逆](signal.md) | A88–90、[磁标签](../modulus/label.md)、[高层估计](../equator/reverse.md)、[低带单射](../pruning/relevant.md) |
| A92 | [两份移动真律的势差有同一低层递推，系数由有限柱上盖](couple.md)，混合距离的矩取二或充分近二 | A56、A58、A90–91、[两律熵势](../equator/balance.md)、[真实反向一步](../equator/columnpair.md) |
| A93 | **[两动点的柱速度差](twostep.md)** 满足 $\lvert\Delta u\rvert\le o(1)\lvert\Delta x\rvert+O(d^{1+c})$，全部固定柱有共同方向。允许互距远小于各自到基点的距离 | A91–92、[完整外部预测](../aperture/kernel.md)、[反向望远镜](../equator/reverse.md) |
| A94 | [平移后一起预测的真壁和私人核在任意固定矩只剩一阶费用](diagonal.md)。先留一阶高层幂 $\alpha>3$，在更高的整数矩只计同一子位的对角项 | A34、A88、[带高度的真投影](../trial/rate.md)、[同时删边](../transmission/finite.md) |
| A95 | [A91 的实际低层字母列在任意固定矩和层权下指数衰减](subcell.md)，原微观位移和低层系数不变 | A89、A91、A94 |
| A96 | [有任意有界位置权的单条真实标量臂，乘以 $B^{3m}$ 后按体积平均，在任意固定矩指数衰减](pile.md) | A94、[共用磁模板](../extended/filter.md)、[带高度的传播](../extended/truncate.md) |
| A97 | [空盒内散度的光滑积分有任意矩的速度主项及一阶指数小余项](void.md) | A11、A96、[梯度消元及准确穿过](../extended/history.md)、[粗化截断](../extended/truncate.md) |
| A98 | [长历史的单格字母导数减领口具有同样的分解](longcell.md)。直接重启的初值只按一阶收缩 | A34、A94、A97、[一格实际递推](iterate.md) |
| A99 | **[相邻真步的混合距离可取任意固定有限矩](score.md)**，各半宽 $L$ 统一为 $C_\rho(1+L)^4a(t)$。只在时间积分的坏项开根 | A97–98、[整盒领口](report.md)、[真步重启](chain.md)、[远端偶传播](../pulse/direction.md) |
| A100 | [高矩小的移动势输入在指定固定矩下保留近二次费用](small.md)，按位移的两种原格网分别预测 | A90、A94–95 |
| A101 | [反向一步和任意多步的实际测试允许对偶矩](duality.md)，只在概率比坏集使用预选的模上盖 | A93、[两律整盒对数](../equator/columnpair.md)、[好集比较](../equator/overlap.md) |
| A102 | [从高一档的混合距离 $d$ 降到目标矩，得到真实强表距离 $O(\lvert\Delta x\rvert+d^{3/2})$](amplify.md) | A91–93、A95、A100–101、[真实熵势更新](../equator/balance.md) |
| A103 | **[真实短段的两端配准](segment.md)**。任意磁秩下，柱差之外，任意固定强矩的余项可小于实际段长的任意预定幂。一步速度差同样只余 $o(1)\lvert\Delta x\rvert$ 及该幂 | A99、A102、[双向时间余量](../precision/depth.md)、[实际柱检测](../precision/speed.md) |
| A104 | [原始局部有号和在两份实际律的典型记录上控制对数比方向](signed.md)。只对超过任意预定负幂的地方比值单独检验 | A92、[普通平移差](../trial/flux.md)、[地方支配下界](../trial/bound.md) |
| A105 | [整盒似然可按有界个互离小组的有号总和检验](clump.md)。可为不同组同时选一档空隙 | A104、[真实二阶起步](../equator/remainder.md)、[同时删边](../transmission/finite.md) |
| A106 | **[两枚同号小组的完整镜像](reflect.md)**。同层强迫联合对数比的符号，细层用同一检验上盖整对概率差，任一额外坏点保留两枚旧壁再切 | A104–105、[双侧镜像](../precision/double.md)、[互离两盒](../equator/remainder.md) |
| A107 | [扩大缓冲带后逐步消去两侧的小组异常到任意幂](absorb.md)，不先控制两律共有的任意稀有事件 | A106、[整壁传递](../screen/crossbox.md)、[格胞镜的取整](../extended/reflection.md) |
| A108 | [同一薄外圈下的条件似然比较](thin.md)。两侧分别独立抽内表，单向比较转成交换两槽的密度上盖 | A104、A107、A61 的有限空间改写、[着色试验](../trial/color.md) |
| A109 | [外圈高似然只按面积和厚度收费，定位到一份对数盒的阈值损失任小](area.md) | [稀疏补读](../equator/sparse.md)、[每次局部增读](../equator/excision.md)、A59 |
| A110 | **[两动点的对数盒相对精度](wash.md)**。每个预定 $M$ 下有 $\mu\{\lvert\log(p/q)\rvert>d^{\tau_*}\}\le d^M$，$\tau_*$ 可与 $M$ 无关 | A108–109、[偶表平方根密度的全矩](../replica/entropy.md)、[反号商的严格幂](../risk/flags.md) |
| A111 | **[两端强表按柱配准，余量只用两端速度及时间尾的任意幂](uniform.md)**。任意磁秩，允许相距任意远的两次访问 | A103、A110、[双向时间余量](../precision/depth.md)、[柱检测](../precision/speed.md) |

## 适用范围

* 在没有非磁三次底的秩一点，若能在任意小邻域内同段到达不同的不动场，则实际访问给出一条解析不动场弧。任意阶检验使用收敛的解析解，允许所有低阶系数都退化。
* 任意秩时，若访问的 $H_\nu$ 总量有界且极限整段不动，则全部磁矩由起点和 $r=\dim E_P$ 个点磁矩的有向路径恢复。改变路径可能改变终值。这里没有假定存在开集上的不动场参数族。
* A15–A17 中的严格配对只涉及同一实际场的不同倍率。近五次上界和峰值的任意幂上界使用同一不动场作全尺度参照，有限个固定倍率只得一次上界。
* A18–A22 只用真实不动弧。复返平均中可以保留混合四点和一般磁矩的严格检验，尚未证明它们在 XY 上互不相容。
* A25–A29 的字母表用直接重启的严格内支光滑三角窗，允许完整报告环分隔。任意盒宽的实际导数上盖保留速度幂，体积 Fisher 信息取自不动弧。不同场的配对使用固定盒先作实段极限。
* A30–A33 将相邻步的结论传给固定通道的真实重块历史，允许随段增长的重启次数，且归一步的固定盒检测不丢失。A34 用真壁估计另证所需的实际重启收缩，不将渐近二阶比较直接迭代到增长步数。
* A35–A42 用一次启动的整链处理一个新的比较。无非磁底能至三时，两份未相减的根势有足够高的矩，实际横向割线的对数线性项因此消失。A45 将全轴假设降为各聚点均无非磁三次正底。A47 进一步排除固定盒上的不变横向方向。仍须排除归一概率差转入大盒。只在一段内有谱条件时还须控制该段的初始费用。
* A48–58 另证固定起点后一条晚期等比轴上的实际势共同上盖，并在有共同矩的平移差以内保持完整的逐档熵更新。这里可去掉 A38 的全部非磁底能条件。凡仅以这份势为输入的下游推导均可用 A56、A58。涉及三次实际速度及弧的秩、取样规则或大盒稀有事件的其它假设仍各自保留。
* A60 只替代互离小盒间的估计。它不处理一份外部围住另一端时的条件概率，也未排除共用顶部的异常。
* A64–66 比较两份不动律。A67–70 直接比较实际格长和不动参照，在无非磁三次正底且速度包络不低于指定时间尾的列上使用。磁矩的阶数及误差所需时间倍数先固定，未把逐项割线改写为整张解析表的范数割线。
* A71–75 先固定报告倍率 $b$，再取消元倍率 $B$ 为它的充分大整数次幂。三次矩阵的割线适用于当下的非不动实际场。
* A76–83 与 A71–75 为两条独立路线。A83 先选磁表倍率 $B$，再令 $b$ 为其大幂，要求基点形式漂移全部为零。任意阶估计的常数可依赖基点。尚未把平坦误差直接判为零。
* A84–87 取消 $F\equiv0$ 条件。不动场允许在有额外物理荷的共同片内取两点，实际场沿无非磁三次正底片的等比轴取样。到约化图的最近点在实部选择，未要求该点属于磁聚点集。
* A88–93 用同一通道及两条真实访问，要求共同窗口和真实高度余量，$d$ 取折扣强距离上盖。没有要求强距离事先由固定柱差检出。
* A94–99 仍只排除基点的非磁三次正底。A99 允许任意磁秩，且只对每个预定矩选定相应邻域及包络参数。沿同一段可对速度求和，尚未反过来用两端的互距上盖整条路径长度。
* A100–103 的输入只需两条实际链共享规则。短段应用中长度用各步柱位移模与可和时间尾之和。若两端柱差小于段长的所有幂，A103 还没有用两端柱差本身控制强表互距。
* A104–111 解除 A103 的短段要求。两端须趋于同一无非磁三次正底的基点，且附近同用指定的实际报告规则。对小于两端速度之和的所有幂的互距，A111 仍保留所写的余量。
* A13 对非静止实段也成立。尚未将有误差的受控方程化成精确的有限维中心漂移，也没有由此得到 [Ising 型真实相对配对](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/Report/Spatial/ActualRelative.lean#L28)。全格距唯一性仍待证明。
