# 平面角势与实格距选择

三维最近邻自由 XY 在 $\beta_\chi$，未认同磁化阈值。以下为研究推导，待复核。**全列唯一与共形仍未得出。** 本目录分两种量词。第一种要排除任意晚的格距偏离，第二种只在若干长前缀上取一条兼具非高斯性和角势取等的列。

**现行选择链。** [逐尺度估计](bootstrap.md)及[原格直臂的极限](contact.md)把真实几何和场律放在同一列上。由[实际运动表](pulse.md#在-xy-中使用的表)的四步词递推，任意小的固定相对臂长 $v$ 均有 $\liminf_{t\to\infty}(F_v-X)(t)\ge-Cv^{\log_2(7/6)}$。这给出所有预选物理窗口所需的可和下界。[短曲臂](pressure.md)和[物理内在势](../secant/potential.md)给同场平静端点的绝对值，并在每份聚点上给有界上半连续的 $m$。它在[不变概率支集的闭包](critical.md)上连续，且这份闭包已取到全部势值。余下的选择可按[两个值的分层](level.md)分别处理。

**前缀上的原格结论。** [阶梯的刚性转矩](torque.md)直接给出 $\sum_{j\ge4}m_{2^{-j}}(k\log2)\lesssim P_k$。直臂小角积分、有限割线损失积分、双肩的末端力和累计作功也都可对同一组角档或臂长档求和。由[全尺度柱曲率和周期压强](../cofinal/bound.md)，$P_k\asymp k+1$。结合[开缝和局部求和](bootstrap.md)，有 $V_j,C,N=O(1)$，因而对所选前缀 $\alpha=j_0=p_*=n_*=0$。该证明独立于运动表和异侧薄带的比较。这里 $\alpha$ 指多边形角项的右导数，与物理直臂的初斜率分开。

**仍暂停的方向。** [异侧薄带 (7)](same.md#直线两侧也能分离)挖去 $C$ 后的链式不等式漏掉了条件 $B$，异侧 (7)、(10) 及 [power (3)](power.md#改成异侧) 尚未证明。以下保留原尝试，但伸缩指数、正幂、以它们推出的慢速缩角及良时刻的加权局部费用须按条件推论读取。同侧两翼、阶梯下界和双肩分解不受该步影响。[良时刻的剩余常数](good.md#良时刻的剩余常数)只用阶梯转矩的可和界，保留可能非零的常数。

## 结果与依赖

| 结论 | 直接输入 | 条件与未决项 |
|---|---|---|
| [逐尺度的几何费用](bootstrap.md#闭口与局部求和)给每个方向的条带缺额、每档矩形及阶梯费用、半圆盘、方形基准和方环的共同常数上界 | [矩形分离](../guard/square.md)、[开缝](../guard/ring.md)、[局部角式](../secant/corner.md)、正角模板和两臂差的局部求和 | 原格。结合[短边](../secant/sector.md)得[每个前缀的平均平衡](bootstrap.md#每个前缀上的平均平衡)，未控制负部 |
| [任意磁场列上的近光切分](chart.md)对分离有号折线、交点处短段相合的两条斜线给同一方向上的四切分条件信息趋零，同时保留矩形试验的共同界 | 上一项、折线截断及局部角式、格胞和转角的联合选择 | 原格。几乎每个固定方向可选各自的子列。对有界剖面，在磁压缩可用时扩到全部分离连续表，未对无界斜线直接作该推断 |
| [任意时间段的比较](near.md)给长度 $T$ 内的角矩增量与作功上盖 $C(1+T/(1+\lvert\log b\rvert))$，以及保留两份同高外包条件信息的反向割线估计 | [局部输运](../secant/local.md)、反角阶梯、[同高延伸](../secant/extension.md)、圆角径向式 | 原格。$T$ 趋无穷且臂长趋零时，任意平移窗内的割线减条带的平均下极限非负，未给出固定窗下界 |
| [原格直臂的短段与极限](contact.md)给 $E_R(vR)\le C\sqrt v$，每份磁聚点 $P$ 上的完整有限直臂 $e_P$ 和条件信息 $c_P$ 唯一且联合连续 | [光滑余量](../secant/rim.md)、[测后细管](../guard/line.md)、[正距传递](../cofinal/arc.md)、[沿端部扩格](../armmotion/reach.md) | 任意磁场列，无需 W。用的是物理网的读数 |
| [稀疏方片与长杆](rod.md)给任何磁聚点上 $e_P(v)=o(\log v)$，且关于聚点一致 | [去弧](../cofinal/conditional.md)、有限输出的递减连续性、原格开缝 | 全部直杆。由此能在密度趋一的长宽比档上控制纵向增量，还未处理闭口 |
| [四步词递推](pulse.md)给 $\liminf_{t\to\infty}(F_v-X)\ge-C v^\gamma$，$\gamma=\log_2(7/6)$ | [完整均角条带率](../comparison/tilted.md)、[周期延拓](../armmotion/period.md)、两种四步词的三处拼接 | [真实运动表](pulse.md#在-xy-中使用的表)已给全部输入。不要求先有有限的初斜率 |
| [平静端点的绝对值](pressure.md)等于一份由磁聚点决定的回路读数减短长两段弧管的条件信息极限后除以二 | [平静回路](../secant/collar.md)、[有隙两处变化](../cofinal/cut.md)、局部删角、在内切点固定的直管上移动半径 | 条件。几何臂长下界可和及足够长的平静窗口即可。无需端点不动，也无需另证每个实角的压强极限 |
| [支集上的连续性与值域](critical.md)给 $m(B)=m(Z)=m(K)$ 是闭区间，其中 $B$ 为不变概率支集的闭包，$Z$ 为整轨直臂取等，$K$ 为全部磁聚点 | [内在势](../secant/potential.md)、局部输运、[全角比较](../secant/collar.md) | 还得任意过去聚点的势值相同。未来聚点只得一侧 |
| [势值的幂次逼近](accuracy.md)给 $0\le j(P)-B_h(P)-2m(P)\le C h^\sigma$，其中 $\sigma>0$ | [支集上的固定角](critical.md)、[双肩回路](../secant/loop.md)、短曲臂 | 对全部不变概率支集的闭包成立，故涵盖不动场。若有一段势值，单一分辨率的物理读数须分离至少 $c h^{-\sigma}$ 个场 |
| [两处改动的完整模相消](first.md)把 $C_h=o(h)$ 提升为四个完整模生成元在小盒光滑矩阵元上相消到 $o(h)$ | [盘的模形式](../fixed/inverse.md)、[共同有限表](../cofinal/effect.md)、补片相对熵差 | 伸缩不动。两端各取一只光滑酉时误差为 $O(\sqrt{C_h(C_h+h)})$ |
| [连续径向形变](direction.md)的全部弱一阶聚值均为角度上的正线性泛函，旋转平均唯一 | 上一项、[平面反演](../fixed/inversion.md)、真实直臂 | 伸缩不动。[两极点换图](round.md)由[直线模式](../membrane/graphlog.md)进一步得到唯一的光面生成元表示和短弧管误差 |
| [同一分区乘积方向](score.md)将正距量子互信息的一阶向量配对写成三个完整模读数，消去缝后整环只余两盘及两种短弧管 | [物理梯度](../cofinal/score.md)、[离散回路](../cofinal/loop.md)、余循环的模作用 | 允许任一磁聚点。先固定内外分区乘积再缩缝，未证跨场方向在改变分辨率时仍有统一逼近 |
| [横跨活动边的小盒](probe.md)使四个正距梯度的配对可直接缩缝，读成条件信息和有号相对熵的极化 | [有隙条件信息](../cofinal/conditional.md)、物理梯度、测量端的数据处理 | 任一磁聚点，要求一条切口可以避开所选小盒。两端固定角分离的薄口还有 $O_Y(h^{3/2})$ 的一阶配对上盖 |
| [同一只盘的二进和](turn.md)在局部光滑 $Y\Omega$ 方向上有可和一阶项，截到 $h\asymp t^2$ 的试验在 $\Omega+tY\Omega$ 上有近二次余项 | 上一项、[短弧的二进差](../cofinal/short.md)、[相切曲臂](../membrane/cone.md) | 任一伸缩不动场。试验可固定同两处相切点，探针盒留出相应角余量。两场割线的共同局部表示尚缺 |
| [共同补片的模估计](remote.md)在所有缝宽给 $\lvert g_C(Y)\rvert\le c\lVert Y\rVert^{1-\alpha}\lVert\Delta^{-1/4}Y\Omega\rVert^\alpha$，$\alpha>0$ | [量子分支的分离](../cofinal/event.md)、[光滑边缘](../secant/rim.md)、[有限端的夹逼](../modular/matrix.md) | 任一磁聚点，固定切口或短管。由此[全部固定径向带](../cofinal/band.md)可用定性去缝，短管两次开口的尾在各带内可和 |
| [实楔的两侧](wedge.md)给[正欧氏时距的一枚标量](euclid.md)，任意正时距在去缝时有局部一致的解析极限。每次短管开口只付 $O_\epsilon(b^{3/2-\epsilon})$ | 上一项、[物理点场](../fixed/board.md)、[共形群](../fixed/group.md)、[局部探针](probe.md) | 伸缩不动场，直线分隔的改动及其有限和。保留真实补片响应的相消。未证欧氏时间降到零时可积 |
| [有号熵形式](valuation.md)及[重叠方窗](primitive.md)使任一能量 $d>2$ 的标量初级在无穷远定义单片响应 $s_v(E)$。它对一般有限圆线分区成立，局部总误差 $O(a^{d-2})$ | [固定球谱](../cofinal/band.md)、[补片模估计](remote.md)、链式与横截选择 | 伸缩不动。对两处有隙的改动，真实的一阶量恰等于这些单片读数的四角差 |
| [欧氏远端的首项](far.md)使上述构造延伸到任一正时距的标量插入。[两侧对偶](dual.md)还给 $i(A,E)=s(A)+s(E)-s(E\setminus\overline A)$，其中 $i$ 为内片与整外部的实际梯度 | 上两项、[有限测量对偶](../pulserow/complement.md)、[外部效应式](../cofinal/label.md) | 正则 $A\Subset E$。回路化为两只盘及两档短管 |
| [严格类空折面](bridge.md)、[其上的标量投影](sheet.md)及[时间高度交错](deform.md)给固定边界的内部不变性 | 外部低带制备、测后量子分离、[开发展](../armmotion/graph.md) | 无穷远插入，$d>2$，时间反射及单位盘模共轭不变的实标量。适用任意严格类空的有限分片仿射图及多边形 |
| [双曲面的同一圆盘](hyperbola.md)和[按角度分层的窄环](zero.md)给 $s_v(B_r)=0$。[实点反演](centre.md)将零值延伸到任一正欧氏时距 | 上一项、[共同水平图](../membrane/hyperboloid.md)、[外部单片的解析邻域](../membrane/analytic.md) | 正时距还要求坐标楔模共轭不变。结果适用于维三的全正交群不变实标量 |
| [近圆图的台阶比较](saw.md)对斜率 $O(h)$、径向相差 $O(h^{1+1/32})$、至多 $O(h^{-1/32})$ 段圆线的图给单片响应差 $O(h^{1+1/128})$ | [弦的两端](../secant/flank.md)、[任意长度薄带](../pairsector/boost.md)、低带与局部角窗 | $d\ge3$，无穷远或任一实类空外点。[交替近圆图](../secant/tooth.md)及[解析首导](../membrane/tangent.md)进一步给[整圈的标量响应为零](../secant/stationary.md)，先取正欧氏时距再缩短弧长。尚缺实际两场割线的读法 |
| [共同实时间平均](poisson.md)对全部检测级使用同一 Cauchy 核，令有界径向权的全欧氏半空间积分在整圈上的标量响应为零 | [真实矩阵的点极限](../cofinal/euclid.md)、[整圈的标量响应](../secant/stationary.md)、保持全部短管的圆反演 | 每一固定正宽度。先固定一项送检测级，再对全部短角按绝对值求和。仍需[真实割线的匹配 (5)](poisson.md#接到两份场的条件) |
| [任意径向能态的局部熵界](energy.md#分离代价同能量相加)给 $R_M\lesssim(1+L)^3$ 及 $\delta\lesssim w^{-2}+(1+L)^3$，真实矩阵二次型在每个 $s>3/2$ 径向图单位球上一致收敛 | [低带盘外制备](../membrane/cycle.md)、[变宽横截口](../membrane/pinch.md)、两次带标号混合 | 全部物理荷，$L$ 为径向上限，$w$ 为横截余量。一般态在能量指数上允许多付任意正数 |
| [同一槽的任意局部等距变化](channel.md)在近最优条件信息上只付 $O(\sqrt{\varepsilon\log(e/\varepsilon)})$ 乘变化范数。[只要求对易子的一阶边缘不变](lift.md)时可改用真空向量范数和分支信息 | [中点熵律](../cofinal/midpoint.md)、有限输出对偶、[三处精度](../cofinal/tower.md) | 固定几何，条件槽精度另加一份阶数对数。用于实际割线须估计同一读数上局部变化的大小 |
| [短帽的平移](patch.md)使长宽 $a$ 的局部探针与全部远处在直边或圆弧边的条件信息至多为 $C a^{4/3}$。[局部改动的标量响应](spike.md)在固定凸片夹逼下为 $O_\epsilon(a^{7/6-\epsilon})$ | [薄口与双带](../pairsector/boost.md)、[单向对偶](../pulserow/complement.md)、径向能量、真实二次型 | 不动场。对于标量，插入远离此改动，且若热时距很小则需平面位置落在同一片内 |
| [正时距降到圆弧](edge.md)使 $d=3$ 未平滑点响应沿真圆弧内部绝对可积，近边上界 $O_\epsilon(\rho^{-11/6-\epsilon})$ | 上一项、单盘零值、共形反演 | 结合[接点的正幂](../secant/junction.md)给[单根短管的共同绝对积分界](edge.md#短管内圆弧)，未由此交换全圈求和与去平滑 |
| [正余量标记和近圆图](margin.md)在高度和斜率为 $O(h)$ 的固定段数图上有 $O(h^{1+\eta})$ 的响应 | 真实两肩、实点反演、解析形变 | 伸缩不动，$d\ge3$。结合[短管的全空间积分](../secant/bulk.md)，维三标量在未平滑的短管和上也给出零 |
| [局部二次型展开](local.md)将有隙信息加有号相对熵的中心化二次型压成 $O(r^{2\Delta})$。[球面重叠窗口](sphere.md)据此构造纯态熵差 $\Delta S_E=A_E-R_E$ | 任意径向能态上界、双热板、物理偶荷间隙、[拥挤的横截](../membrane/crowd.md) | 任意伸缩不动场，态须有足够高的能量矩。保留全部正则片的有隙链式和普通信息，$A_E-A_{E'}=K_E$ |
| [窄带中同时移动两侧](belt.md)给任一圆盘 $A_E$ 的模流不变性 | 上一项、[折面局部界](fold.md)、严格类空图的传播 | 在高图阶的矩阵元上成立。移动中只用局部改动的对数分支费，不需一般曲面上的精确对偶 |
| [扭度筛选](twist.md)说明单位盘的真空行只含真应力子表示。[一侧应力](charge.md)由此证明 $\Delta S_E$ 为盘内应力通量减相对熵。旋转不变态上球帽的能量系数为 $\pi(1-\cos r)^2/(2\sin r)$ | 上一项、[磁守恒初级分类](../oddgain/conserved.md)、[物理 Ward 公式](../pairsector/conformal.md) | 伸缩不动场的完整物理网，先在群光滑态上成立。半球系数符合[三球面的有限量](../hitting/hemisphere.md)，未在任意有限能态上断言相对熵连续 |
| [任意有界体源的补片制备](prepare.md)使各真球帽上的相对模对数二阶矩、相对熵和有隙条件信息有场强多项式界。局部态距离 $\epsilon$ 对应 $\epsilon^{1/4}$ 的信息模量 | [模角的等式](../hitting/hemisphere.md)、[盘外制备的标号界](../secant/branch.md) | 不需源在模角或柱时间上的正间隙。各槽必须同处一只真球帽，在同一帽上比较态 |
| [以匀强源为参考](reference.md)对[球帽的细管源](../hitting/localize.md)给两侧相对熵 $D_M(\xi_q\Vert\xi_U)=O(T^{-\delta})$，从单侧真空应力减去 $U B$ 即得到对应单片差再减 $F(U)$，误差同阶 | 上一项、[有界模扰动](../hitting/araki.md)、[略弱的制备](../secant/branch.md) | $s=T^{-\alpha\nu}$，$0.999<\alpha<1$，赤道挖缝幂取充分大。剩下的是单侧应力和磁乘子之差的变化 |
| [两个值的选择](level.md)将三种失败分别限在双重等值的连通集、固定势值内的一段 $D$ 值和覆盖一段势值的访问 | [支集上的连续性](critical.md)、$Z$ 上的[严格第二标量](../surplus/rigid.md) | 条件。第二标量取轴上读数时，在不动场上等价于磁维数。三个排除条件尚须验证 |
| [局部压强选角 (5)](transport.md#同一张表的斜率)在同一时间窗、同一半径试验上给全时间斜率下界，留下作功和可换到任意内部实角的角导数 | [原格角输运](../modular/angle.md)、[有号原始函数](../modular/variation.md)、[公共顶弧](../modular/shelf.md)、[割线](../modular/secant.md) | [全部尺度上的压强上盖](../cofinal/bound.md)已保证所需指数包络有限。[单侧上界 (6)](transport.md#用未来一侧的稀疏读数给共同上界)另给只须一列时刻的共终判据 |
| [全列选择](endpoint.md)只要求固定相对臂长的下极限再送臂长趋零，不要求收敛速率 | 上一项、[角势正部](../modular/top.md)、[场律轨道](../normalization.md)、[完美子集](../isolation/passage.md) | 共终上界已有。可和割线下界和同场物理比较已给出，取等识别与等式族条件见[分层选择](level.md)。[只比较一次访问内的端点](endpoint.md#只比较一次访问内的端点)，其势差只须遗漏任意小的一列数，亦可[只识别整段平静中的场](endpoint.md#只识别整段平静中的场)。[局部输运](../secant/local.md)已允许同表取固定角，若下界误差按几何臂长可和，还可先固定开角再送格距 |
| [快速缩角的圆盘选择](disk.md)把角势、导数和作功直接换成圆盘读数，并能先固定臂长再沿平静列取等 | [切盘和半圆盘](../modular/trapezoid.md)、[双肩变分](../modular/fillet.md)、[三档半径](../fixed/kernel.md) | 幂次上界为原格结果。全列斜率需固定臂长下界，不需压强前缀均值，[共终上界已给出](../cofinal/disk.md)。快速缩角时离切线高度已小于一格，慢速版本另需尚缺的下降率，同场端点须另证 |
| [多边形的角度变分 (2)](polygon.md#结论)将固定二进边数的熵差写成同一方形基准及无限凸角积分 | [端点积分](../modular/trapezoid.md)、[平均矩形](../modular/mean.md)、[平带起步](../action/start.md) | 原格，误差对数时间积分按实际压强计费，常数可依赖边数 |
| [前缀恒等式 (2)](prefix.md#选择前缀)把平均割线减条带率精确写成 $c_*/\pi-2\alpha=y-x-j_0$。非负时，零角原子和角作功的均值均消失 | 上一项、[同高延伸](../secant/extension.md)、[圆角径向式](../secant/round.md)、[正向删角](../modular/secant.md)、[角输运](../modular/angle.md) | 所需前缀条件已有。[方环闭口 (6)](../secant/ring.md#有号的完整前缀)将负部精确分成方环条件信息的一次增长率和近展开角导数，第二项由阶梯转矩消去。另有[按压强计的版本](prefix.md#当前缀均值发散时) |
| [一端靠近顶点的条件信息](corner.md#不同距离的代价)给 $\alpha$ 的精确读数，两边距顶点可比的接触对 $\alpha$ 贡献为零 | 上两项及原格两点条件互信息 | 阶梯转矩还排除距离比趋零时的集中 |
| [双肩作功的分解](work.md)给任意有界标签的共同两尺度费用。总量平衡时，作功均值的缩角极限恰为零角质量，方环闭口没有一次增长 | [圆角](../secant/cap.md)、[等半径作功](../secant/work.md)、[闭口](../secant/ring.md)、前缀恒等式 | 两尺度上盖为原格式，平均分解所需的前缀条件已有。缩角后作功的均值由阶梯转矩消去 |
| [阶梯的外射线转矩 (1)](torque.md#阶梯和尾部估计)与[同时读取全部小角 (4)](torque.md#用一条固定阶梯同时控制所有小角)给近展开角一阶矩的可和上界 | 局部角式、刚性转动、两半矩形的相消 | 原格。取补集后把右线所见的有限高度阶梯与更弱的凸角比较 |
| [直臂、有限割线和作功 (6)](torque.md#直臂力和有限割线)可按二进角度或臂长求和。前缀取极限后只剩方环闭口增长率 $n_*$ | 上一项、[单侧圆角替换和割线平滑](tip.md)、双肩分解 | 原格上界按 $P_k$ 支付，普通前缀的条件已有。尚须排除局部时间窗中的抵消 |
| [异侧的薄带与长斜翼](band.md)和[两边都跨线的版本](band.md#两边都允许跨过参考线)给出按相对厚度除过的角档求和界。两端均可任意长，薄端可再减薄 | 两外支线的紧三角形、[水平力](../secant/platform.md)、转矩的可和性、[全尺度压强](../cofinal/bound.md) | 原格。给出原异侧比较所需的平均小量，仍缺更精确的角带差上盖 |
| [同侧两翼](same.md)、[折线两侧截断和原格阶梯下界](straight.md#一段折线的双侧截断)、[同侧的无限延伸](power.md#一根薄带对一根斜翼) | 直线带、角的局部式、平移及角度变分 | 这些单项仍可用。[额外压强窗口的伸缩指数](shift.md)及[正幂收缩](power.md)原证明依赖尚缺的异侧步骤 |
| [下降中的良时刻选择](good.md)在局部费用受控的平静中心，固定角试验与盘势之差在缩角后只余一个与半径和窗偏移无关的常数 | [转矩的可和界](torque.md#直臂力和有限割线)、[一次访问与完美子集](../isolation/passage.md)、总量盘势 | 选择仍需每个不动场的剩余常数至多可数、同常数端点势差条件、单位平静场固定或[整段的严格单调量](good.md#只在整段平静场上使用严格单调量)、完美集条件及二倍时间段上盘势负变差的一致绝对连续性，后者可由 $m'(t)\ge-C/t$ 保证 |
| [平静过渡的一对有序端点](passage.md)可替代逐步严格单调量。对每条非不动轨道，存在一对前后不动聚点使后者磁指数严格较小即可 | 固定端点的最大与最小、完美集再定位、[连续配对](../fixed/continuous.md) | [一列宽窗的有号积分](passage.md#只沿一列前后时刻作积分)非负足以同时给出两端存在和严格次序，积分不除窗长。还可用[各找一次有限移动或一列真格配对](passage.md#各找一次有限移动)。尚需相应输入及所接选择定理的其余条件 |
| [沿一条格轴作单侧纪录](record.md)把高阶检验限制到未来不超过当前或过去不低于当前的二点斜率中心 | 无接触轴谱、[分离解析图](../../ward/flux/chart.md)、[单外腿](../fixed/column.md)、有序不动聚点 | 斜率的原格表示无须唯一性。仍须证明纪录中心上的符号和所接选择定理的其余条件 |
| [一枚指数核的平均负部](window.md)给同一条非高斯复返场的完整局部平衡、零角无原子及一列平静实角窗 | 前缀恒等式、[双向复返](../../non-gaussianity/recurrence/window.md)、[有限窗口](../modular/selection.md)、[两种零点](../secant/limit.md) | 需文中的一次负部检验。仍须将取等接到磁场 |

## 与 Ising II 的关系

[主定理](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/UniqueLimit.lean#L29)先调用 [plane_endpoint](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/AngularEndpoint.lean#L28) 选表和等式场，再在同一族上验证局部选择条件。下游的[全列定理](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/HereditaryLimit.lean#L21)只用斜率及共终上界、[等式集](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Selection/PotentialEquality.lean#L23)上的固定和刚性、[同表同场端点差](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Selection/PotentialEndpoint.lean#L39)。每张表允许不同加常数。

* [原格输入](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/AngularInput.lean#L32)中的输运、保留角减条带的晚期下界和固定角上界分别有不同职责。XY 的角输运和多边形已能支付删角费。这里把试验先放进势中，避开再换标签所需的各半径导数上界。[斜率式](transport.md#同一张表的斜率)仍保留 $G_v$ 的真实符号。
* Ising 的[等式场固定](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/AngularFixed.lean#L62)同时取得重构网上的条带取等。这是对实际格距列和指定磁场的识别。XY 的[矩阵接触](../modular/contact.md)保留外部磁代数对易代数的负项。[固定矩形与条带率](../modular/rate.md#一对长矩形)只保留 $J(DR,D^2R,zR)/D^2\le R\,i(zR)+O_z(D^{\rho-1}V^\sharp_{\ell(R)})$，其中 $V^\sharp_j=\sum_{k\ge0}2^{-\rho\lvert j-k\rvert}V_k$，$\sigma<\rho<1$。[长条分割 (3) 的链式不等式方向有误](../modular/partition.md#分成保留段)，但[切口的独立证明](../guard/strip.md)已给每个方向的双向误差 $O_z(D^{-1})$。这并未把量子读数识别为磁读数。
* Ising 的[回路试验](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/LoopExperiment.lean#L32)通过两种角度修补把端点势差换成 $J-P$ 的差。[固定角比较](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Selection/Loop/Column.lean#L58)还需要整个角区间的模量。[本目录的端点 (9)](endpoint.md#只比较固定开角)只完成由随动开角到实角读数和零作功的转移，[固定支线滑动](../secant/slide.md)、[回路](../secant/loop.md)和[短曲臂](pressure.md)已在可和下界的条件下给出同场读数。
