# 粒子–涡旋对偶研究结果清单

[研究入口](ENTRY.md) · [既有输入与固定版本](input/README.md) · [主要结论与边界](output/status.md)

目标是同一处方下三维余弦 XY 的单位内部荷与一份单位电荷标量 QED₃ 的单位磁通对应。取自由磁化率端点 $\beta_\chi$，先热力学、后格距。规范侧取正定向 $(0,1,2)$，时间为 $2$。**完整对偶仍未建立。** 新推导均待复核。

## 依赖图

每一行是一个节点。按主题设表，编号固定，回溯时按第三列查直接上游。外加条件单列，不能由箭头自动取得。在同一温度、归一、状态和子列上满足全部前提才能合用。标为“引用”的节点保留来源自身的证明状态。

[S 单流与荷](#s-单流与荷) · [B 正距两点](#b-正距两点) · [I 多流与局域性](#i-多流与局域性) · [A 稀疏选列](#a-稀疏选列) · [H 外壳与荷谱](#h-外壳与荷谱) · [M 质量与阈值](#m-质量与阈值) · [T 温度形变](#t-温度形变) · [R 径向识别](#r-径向识别) · [G 规范场与响应](#g-规范场与响应) · [D 反项与连续极限](#d-反项与连续极限) · [L 格点对偶](#l-格点对偶) · [P 两侧比较](#p-两侧比较)

按问题查阅 [全阶响应](work/insertion/README.md) · [整壳与荷谱](work/shell/README.md) · [磁质量](work/mass/README.md) · [热形变](work/thermal/README.md) · [径向空间](work/radial/README.md) · [规范场](work/gauge/README.md) · [格点构造](work/lattice/README.md)

## S 单流与荷

| 编号 | 结果与推导 | 直接依赖 | 条件或范围 |
| --- | --- | --- | --- |
| S0 | [临界非高斯子列与严格四窗亏损](input/README.md#自旋侧的-lean-输入) | 引用 | 自由态，存在一列 |
| S1 | [折叠面积界与单流紧性](../ising-to-o-n/work/ising-iii/current.md) | 引用 | 逐紧盒磁二阶矩有界 |
| S2 | [任意非负两窗有正协方差，单流单位 Ward 非零](work/current/start.md#一条可直接使用的临界列) | S0、S1 | 可在 S0 内再抽列，允许重叠磁窗 |
| S3 | [扭转、整数流、同键接触的全阶公式](work/current/start.md#扭转响应与角流的区别) | Fourier 展开 | 全格有限支撑，连续换序另证 |
| S4 | [条件局域维二初级与电荷定标](work/current/start.md#何时可称为局域算符) | S1、分离见证，引用径向推导 | 同列 K2、M、R 与维数区间，全阶磁 Ward 另用最低磁层单纯 |
| S5 | [立方体六片和两张镜面给互离四流矩与有限相位的下界](work/current/rectangle.md) | S3、反射正性、复配对 | 原格无条件。沿有分离磁协方差的列如 S2，在任意小的一串物理尺度有统一下界 |
| S6 | [高斯中点折叠与任意荷逐面绝对界](work/current/port.md) | S3、L1、单份流双定向 | 任意中性整数荷，保留原荷词归一。固定格距整面流精确。任意给定缩放点表的条件平均净流有非零 Ward 聚点，要求宏观电荷不全相消 |
| S7 | [任意流窗与一荷、真二荷的最近距离上界](work/current/charged.md) | I5 或 A2 的板估计、真二荷最近点界 | 磁点可重合，允许重叠流窗。一次流的符号配对只需 S6 |
| S8 | [真二荷的联合 Ward 与点裂](work/current/double.md) | S6、真二荷全格距极限，多流另用 S7、I5 或 A2 | W 下分离荷二的单次流可再抽。多流按原磁流列唯一接续。$D_2=3/2$ 时分离单位与白噪声单位不同 |
| S9 | [交叉异色矩形的严格正性](work/current/crossing.md) | 纯磁全旋转、谱锥、二荷两端强点裂 | W 足够，无须流矩或共形。结论为某些瘦长矩形，未给指定形状全体 |
| S10 | [条件净流的和差核、正密度与相对熵](work/current/gram.md) | L1、I55 的真空比较，规范侧 G8，连续自由子图用 I2、I52 | 任意外荷和实倾斜下特征函数的模至多为零荷真空值，协方差至少为真空值。柱界、有限缩放质量及联合弱收敛下，若旋度在小开集线性无关，给定外部净流后各窗仍有实域处处正的整密度，负对数 Hessian 有确定上界 |
| S11 | [逐荷磁单位的全剂量界](work/current/exponential.md) | S7 的板方法、I2、I5、I8，尾下界另用 S6、S10、I30 | 临界柱界与所用荷的最近点乘积上界及有限幂比较。保留外荷各自的磁单位，流窗可穿过合点表，矩根在 $p\le R^3$ 时至多 $Cp^{2/3}$。荷表质量与上界可比时有两端三半次尾 |
| S12 | [全列真整数荷与重叠流的联合极限](work/current/harmonic.md) | S11、S10、I3–I5、I14、真谐波和维二流唯一性 | 非零全格距共形磁极限，$1/2<\Delta<1$，柱界及一对立方分箱恢复。任意固定分离整数荷与任意重叠流窗，包括穿过点荷的全部复源和接触，沿全格距有唯一极限。给逐荷单流三点式。一荷二荷可任意涂抹 |
| S13 | [保留接触的共形变换与球面净流](work/current/sphere.md) | S11–S12、I5 的局部引理、近反射控制远预测 | 同 S12。真实指数源的一形式协变包括所有接触。圆球上有按各固定互异外荷分别定义的实净流有限正测度，散度是指定点荷，保留全共形律及整函数界 |

## B 正距两点

| 编号 | 结果与推导 | 直接依赖 | 条件或范围 |
| --- | --- | --- | --- |
| B1 | [同列非高斯磁场和非零两流质量谱](work/bound/selection.md) | S1、原格谱分解、复返 | 判据 (1) 或充分条件 (4)，另选子列，不默认是 S0 的子列 |
| B2 | [调温的二点谱、隙和小动量系数](work/bound/heating.md) | M1、S3、临界谱上界、Rayleigh 单调性 | 在 B1 列上有分离热磁见证即保留非零二点和短距幂次 |
| B3 | [一个固定真空窗的尾与同半径单键下界](work/bound/tail.md) | S3、带实相位的正转移 | 磁比值和一阶一致可积，弱极限的尾部条件见原文 |
| B4 | [双方向复延拓的单键同半径下界](work/bound/strip.md) | S3、反射、联合谱锥 | 用实际温度，右侧取磁比值与横向流的对数平均 |
| B5 | [双对数平均的单键判据](work/bound/majorant.md)及[全半径次幂下界](work/bound/descent.md) | B4、S5、临界磁反射与流乘子上界 | 前者允许调温。临界全半径至少 $c\exp(-C\sqrt{\log R})$，仍有损失 |
| B6 | [轴向两磁点之间的单流局域核与整面通量](work/bound/axis.md) | B4 的两方向延拓、折叠正性 | 当前逆温的 $D_R+J_R$ 有界，例如 P5 的假设 |
| B7 | [分离二点与双对数无集中](work/bound/concentration.md) | B4–B5、S5 的磁见证 | 比 P6 的平坦镜像更弱的小半径充分条件，仍缺纯正距判据 |
| B8 | [散度与第八谐波](work/current/angular.md)及[两动量的二次项消元](work/current/difference.md) | 反射谱锥、轴向 Stieltjes、双镜面 | 原格各实际温度，离点核按两动量差及格点四次误差控制，不要求方差界 |
| B9 | [四阶加权绝对和与角平均](work/current/sum.md) | B8、整层转移 | 消去壳求和的对数。若 $Rd(R)$ 有界，四次接触也无各向异性 |
| B10 | [二次减除后的完整协方差极限](work/current/subtraction.md) | B8–B9、单轴 Stieltjes | 两动量差有界等价于任意一个有旋窗两个倍率的抵消差上侧有界，容许原始方差发散及四次逃逸 |
| B11 | [三点联合解析图](work/bound/chart.md)与[磁管集中](work/bound/tube.md) | B4、B6、B7、P6 | 前者需对数控制，后者只用分离流衰减和磁见证 |
| B12 | [标记相消](work/bound/marker.md)与[两端口保留的触面迹](work/bound/visit.md) | S3、S6、镜面触面迹二阶上界，W 时用同号点裂 | 一窗镜像同号四点小于一阶平方且无磁接触，给某个小正距两种分离流下界。非零全格距磁场极限给全部大半径 |
| B13 | [复返磁场上的两流下界与正距比较](work/current/recurrence.md) | B12、非高斯不变测度点裂、P5–P6 的平窗估计 | 向外复返给全部正距，向内给任意小的正距族和规范尺度障碍。二进长区间中有磁亏损而流下界消失的比例趋零 |
| B14 | [触面总权的三阶一致可积](work/bound/three.md)及[高斯分离磁核](work/bound/gaussian.md) | B12、触面三标、磁谱 | 无磁接触。谱总重无穷时只用分离二四六磁腿，有限时附加平方和或分带内闭迹二阶矩 |
| B15 | [同层源在总方向开迹的双访](work/bound/inside.md) | 折叠开迹及复 Wick | 两团内部可分别重合。尚未从中推出 B14 的内闭迹条件 |
| B16 | [固定镜面荷的三角上界及总向闭迹一阶尾](work/current/loop.md)与[独立总向探针](work/bound/probe.md) | B14 的无穷总谱重分支、双定向、部分 Wick | 从 B14 去掉平方和与内闭迹矩输入。任何非零正距、无磁接触的高斯磁核均给某个比例半径的两流严格下界 |
| B17 | [按磁盒和增长计算两流下界的比例](work/current/coverage.md) | B12–B13、B16、临界磁谱，前缀比例另用严格三半下界 | 任意长区间，损失只可能集中在磁白噪声。原点前缀的好比例严格大于四分之三。若全尺度磁非退化就有全半径严格下界 |
| B18 | [普通开迹对一张方片的穿越](work/bound/winding.md) | B11 的磁管集中方法、普通迹命中界 | 若固定倍率磁轴值可比而正距两流消失，则相应平均的三阶或五阶绝对矩发散。对单个固定的低正则窗也有必要条件 |
| B19 | [一次短边迫使分离流非零](work/bound/collision.md) | B12、B14 的同迹消失、B16 的闭迹尾、同号双碰撞 | 允许变温。只要磁二点在固定倍率可比、无接触且可见，就有一处固定正距离的两流严格下界。可替代 B17 证明中的高斯与非高斯分支 |
| B20 | [条件二次范数分档与闭迹幂尾](work/current/loop.md) | B16 的三角估计 | 去掉闭迹尾的小盒条件。仅需 $X_R\lesssim R^3 b$，可取 $b=X_R/R^3$。不删 B19 的同迹问题 |
| B21 | [额外镜像荷仍有端口集中](work/current/extra.md) | B12、B16、B20、带源的三标披露 | 允许磁接触。在 (1) 的反设中，任意多个正向反荷对加一对同正及一对同负的逐面流都定位，取互离负半区的独立平均 |
| B22 | [三面八角的失配](work/current/corner.md)和[逐片符号的反例](work/bound/tilt.md) | B21、S6，反例用双定向 | 三张面在精确长方体上至少一处失配。独立平均尚未传到共用几何。一般对称铁磁图上一种逐片加强失败 |
| B23 | [双端同时移荷](work/current/wedge.md)与[面对角的八点轨道](work/bound/orbit.md) | B21、分离磁场的同号双碰撞、磁谱 | 含接触，固定倍率轴值可比且 $X_R\lesssim R^3g(R)$。非零与零碰撞两条分支都排除全部正距流消失 |
| B24 | [一次磁增长给两流下界](work/current/band.md) | B23、S5 的磁窗换算、P6 的单窗估计 | 原格允许调温。任意磁可见列均有固定正距离带，包括 S2 原列。只比较严格分离两流就必须 $M_l L_l=O(1)$，电荷尺度另需输入 |
| B25 | [磁盒和超过轴值时的定量两流下界](work/bound/rate.md) | B12、B16、B20–B21、B23 | 温度可变，仅假设固定倍率轴值可比。$\kappa=\max(1,X_R/(R^3g_R(R)))$ 可无界，某个固定比例上两流缩放下界为 $c\kappa^{-6}$，非零同号双碰撞时可到四次 |
| B26 | [有限次幂](work/bound/power.md)和[任意大于六的幂](work/bound/ratio.md) | B21、B23–B25、部分 Wick 与短边预测 | 逆温可变，$K=2+X_R/(R^3g(R))\le R^B$ 即有一段固定比例距离的归一两流下界 $cK^{-6-\epsilon}$。临界时对所有充分大半径适用 |
| B27 | [磁质量传递与无序侧及端点的两流下界](work/bound/transfer.md) | B26、M1、M6、磁轴首次切割 | $0<\beta\le\beta_\chi$ 一致，全部充分大半径去掉 B26 的 $K\le R^B$。小正磁质量时两种单键谱在 $[2m,Am]$ 至少有 $m^C$ 的质量 |
| B28 | [单点磁端的近光锥估计](work/bound/causal.md)与[二倍磁质量的窄谱窗](work/bound/window.md) | B27、M1、M34、S6、T11 的一步插入、M26 的频谱传播 | 无柱条件。任意固定 $\epsilon>0$，$m\downarrow0$ 时两种单键谱在 $[2m,(2+\epsilon)m]$ 都至少有 $m^{C_\epsilon}$ 的质量。$mn/\log(1/m)\to\infty$ 时对数衰减率除以 $m$ 趋二 |
| B29 | [二倍质量运动壳的单键矩阵谱权](work/bound/polar.md) | B28、M36、守恒与格方片 | $Rm\to\mu>0$，无柱条件，法向与切向三分量的 Gram 矩阵及两种空间动量极化在每个固定壳窗有多项式下界 |
| B30 | [同侧偶极的四个镜像位置](work/separation/port.md)与[同号镜像荷的移动](work/separation/move.md) | B21、S6、带源配对 | 一类直连端口无需盒和，额外镜像荷的总变差连续另用同号双碰撞为零 |
| B31 | [零质量光壳的单键矩阵与两种极化](work/bound/null.md) | B29 的投影、M40、B27、B24、单位方片环流 | $Rm\to0$，含临界点，无柱界。每个固定光壳点的任意开邻域内，三分量 Gram 矩阵及纵横极化均有 $R^{-C}$ 下界 |
| B32 | [四枚额外磁腿的同侧换向](work/bound/switch.md) | B30、B21、B23、B25、S6 | 可变温，各固定倍率磁轴值可比，互异中心的同号双碰撞全为零。某个固定正距离的法向两流有严格缩放下界，无须磁盒和控制或碰撞速度 |
| B33 | [由分离两流反推同面及体积四流](work/separation/rectangle.md) | S5、S6、B4、B21、B25、B30 | 指定两倍率磁轴值可比，允许变温和磁接触。$W_R=R^4N(\lfloor c_0R\rfloor)$ 足够小时，所选四片及互离体积窗的四流矩至少 $c W_R^{-2}$，未排除四点发散 |
| B34 | [一枚镜偶磁腿与奇数枚镜奇磁腿的逐面流](work/bound/odd.md) | B32 的交替路、S6、B21、B30，位置推论另用 B33 | 对称有限铁磁图或全格自由耗尽，过点的坐标或面对角镜面。指定符号组合逐片非负，由两腿面流和镜像磁矩控制，无须盒和或同号碰撞条件 |
| B35 | [两次分离孤立流片的四流下界](work/separation/step.md) | B33、逐键线积分，短距推论另用 B11 的镜像轴值估计 | 可变温，磁轴值在指定小倍率和十二倍处可比。$W_R$ 足够小时，有限组互离光滑四窗的四点矩最大值至少 $cW_R^{-6}$，四阶累积量亦然。实半径允许趋于一的共同伸缩 |
| B36 | [一偶三奇磁腿与一次面流的 Wick 公式](work/separation/gaussian.md) | B34、B30、双定向配对 | 固定倍率磁轴值可比，分离二四六磁矩按点单位局部一致趋于复高斯配对。在四个互离负侧小盒独立平均，允许磁接触，无须流矩上界。未给逐点解耦 |
| B37 | [两磁荷间的直线通量](work/separation/segment.md)与[任意有旋窗的四个镜像](work/separation/ray.md) | S6、B27、B33、B35、B11、居中旋转 | 可调温，各固定倍率磁轴值可比且全部正距 $R^4N_R\to0$。任意两异点间的带荷平均净流趋于线段积分。任一有旋窗按文中两镜互离时，四流矩乘足够小固定倍率的归一法向二点六次幂趋于无穷 |
| B38 | [四镜像的超幂短距增长](work/separation/growth.md) | B37、P8 的磁输入、B11、B33、S6 | 正距磁见证及局部磁二阶界，归一法向两流在小距离 $s$ 至多 $Cs$。每个 $0<\alpha<3/8$ 有一串共同 $t\downarrow0$，先取格距下极限，四镜像至少 $\exp(c_h t^{-\alpha}\log(1/t))$。未仅由分离二点给出四点上界 |
| B39 | [只在一个固定正距离读四流](work/separation/fixed.md) | P8 的磁输入、B37、S4、S6、B4、B25、格步谱锥，匹配推论另用 B11 | 自由 XY 温度列，局部磁二阶界及正距磁见证。若各充分小固定 $s>0$ 有 $\limsup_R(sR)^4N_R(\lfloor sR\rfloor)\le Cs$，则文中有旋窗在每个充分小固定比例的四镜像矩及四阶累积量均趋于正无穷 |
| B40 | [真二荷、非高斯自旋和一次流的共同复返列](work/separation/quadrupole.md) | S6、B24、二荷增长纪录、磁点隔离与联合局域场、双向复返，匹配推论另用 P8 | 临界自由 XY 可选同一二进列，一荷非高斯，真二荷与一荷有全部混合矩和重叠窗的一次流 Ward 极限。两种极限二点在远近两端的幂指数为 $q,2y$，$1<q<y<3/2$。归一法向、切向两流在正距紧段有共同正下界，无须柱界 |
| B41 | [真二荷两端与一次角流](work/separation/double.md)及[混合磁点的一次流旋转](work/separation/rotation.md) | B40 的二荷纪录与共同极限、S6、B31、I4、格步谱锥与单流角图 | B40 纪录列上真二荷腿数 $m=0,1,2,4$ 时，一荷腿数分别至多为 $10,6,2,0$。重叠窗的一次流测度有 $O(3)$ 协变，无须流二阶上界。只带两枚真二荷时另有分离格点插值的幂次余项 |
| B42 | [按真二荷盒方差定标的升温窗](work/separation/warm.md)与[末端包络改进](work/separation/terminal.md) | B40 的盒单位、T1、真二荷矩界、重访和标记圈的时间估计 | 全部半径，无须柱界。自由 XY 在 $Q_{MR}$ 内从 $B\in[\beta_\chi/2,\beta_\chi]$ 逐边削弱至多 $\tau$，$M\ge4L+4$。$Q_{LR}$ 内一荷和真二荷磁窗矩及标记轨迹的变差至多 $C D(1+\log(1/D))^{Cm}$，$m$ 为真二荷数，$D=\min(1,M^{-1}+\tau M A_R)$，$A_R$ 为文中末端包络 |
| B43 | [真二荷定温的非高斯族与两流下界](work/separation/family.md) | B40–B42、S6、B24、一二荷联合局域场，匹配推论另用 P8 | 共同再抽，$\Gamma_R=(R^3Y_R)^{1/2}$，逆温 $\beta_\chi-\lambda/\Gamma_R$。有限非负剂量的一荷均非高斯，两荷混合磁矩在紧剂量段一致收敛，短距指数沿用 B40。归一法向和切向两流在一串趋零的固定距离上有共同正下界，一次流测度可按移动剂量再抽 |
| B44 | [零散柱界下真二荷与局部偶读数的尾部](work/separation/dose.md) | B40、B43、T19、A1–A2 的选列、半周偶模板支配 | 另需文中可用柱的尺度条件，柱曲率大步的尾部下密度充分小即够，尚未验证。任意临界删弱自由图上，有界半周偶局部读数在 $Q_s$ 中的中心化窗和除以 $\Gamma_R$ 后，$p$ 阶矩根至多 $Cp^a(s/R)^{3-d}$，$s\le R$、$p\ge2$、$a<1/2$ |
| B45 | [保留整片箭头的升温与删边比较](work/separation/wire.md) | B42、真二荷对局部偶矩的支配，远处删边另用 B44、H5、T7 | 改温只在 $Q_{MR}$ 内且改动边两侧耦合均至少 $\beta_\chi/3$，带磁窗的整图箭头测度总变差至多 $C\min(1,\tau M^2\Gamma_R)$，无须柱界。B44 的共同选列上，远处删边给整格剂量对局部箭头边缘的某个大于 $1/3$ 的 Hölder 指数 |
| B46 | [同一箭头表的真二荷和温度场](work/separation/count.md)与[共同局域重构](work/separation/local.md) | B40、B43–B45、T19、I15、A1–A2、I3–I7、L1 | B44 的尾部下密度条件下，整空间有界非正或紧支有号的弱星收敛剂量表，以三向平均给重叠窗的全阶热磁流响应。每个有限非负齐次升温剂量有共同局域 Wightman 重构，一荷和真二荷的内部荷为一和二，未排除温度场为零 |
| B47 | [二荷剂量下的质量开口与磁化率指数](work/separation/onset.md) | B40、B42–B43，两流版另用 B44–B46、A1–A2、M17 | 无柱界可再选列。正剂量 $t$ 下，$Rm$ 或全趋零，或上下极限在剂量两端同为 $t^{1/(3-y)+o(1)}$。一荷及真二荷磁化率分别除以 $X_R,Y_R$ 后各自或全发散，或两端指数分别为 $-(3-q)/(3-y),-(3-2y)/(3-y)$。先取格距极限 |

## I 多流与局域性

| 编号 | 结果与推导 | 直接依赖 | 条件或范围 |
| --- | --- | --- | --- |
| I1 | [无源流矩到任意磁词的带源矩](work/insertion/fold.md) | S3、反射、双定向配对 | 各小尺度矩的幂损失 $\delta<1$，允许流窗触及磁源 |
| I2 | [一个周期横向正弦模给体积窗指数矩](work/insertion/torus.md) | 带限指数矩、增边比较 | 二进周期立方体条件 (S)，可在 I1 取 $\delta=0$ |
| I3 | [全阶响应、重叠 Ward、共同反射正性](work/insertion/limit.md) | S3、I1，充分输入 I2 | 在所选磁矩列内共同再抽。原角流直接相乘要求流窗互离 |
| I4 | [互离点的解析核与差商](work/insertion/chart.md) | I3 的矩估计、原格解析图 | 连同 S2 的分离见证，推出共同空间有非零流态 |
| I5 | [有间隙的板算子](work/insertion/slab.md)、[互离联合旋转](work/insertion/rotation.md)、[含接触的旋转](work/insertion/contact.md) | I2、I3、I4、G5 的局部引理 | 需要两类镜面、聚簇，含原格临界和无序侧 |
| I6 | [共同的 Wightman 重构](work/insertion/reconstruction.md)和[局部电荷交换子](work/insertion/charge.md) | I5、I3、OS 重构 | 条件 (S) 下磁场与流相互局域。未断言流作用于仅由磁场生成的空间 |
| I7 | [时间零能量型](work/insertion/energy.md)和[局部酉实现](work/insertion/strong.md) | I6、稀疏估计 | 实测试本质自伴，类空强交换，局部流酉实现内区旋转 |
| I8 | [半周期两键和的逐点正性，标准柱条件等价于 (S)](work/insertion/period.md) | 折叠、正转移、带限尺度比较 | 正性无条件。等价条件在临界点待证 |
| I9 | [纯磁空间内的非零强局域流与多次插入的等号判据](work/insertion/projection.md) | I6–I7 或 A2、非零分离磁二点 | 压缩保单插入，酉属磁网的局域对偶网。保全部有序词另需 (6) 等号 |
| I10 | [截断荷真空大值的下界与分离四流非高斯](work/insertion/tail.md) | I7 或 I9、欧氏磁 Wick 上界 | 任一内区实现，尾沿一列至少为 $\exp(-C u^{3/2})$。不需要伸缩或质量隙 |
| I11 | [欧氏净流各方向的严格四阶与指数比较](work/insertion/fourth.md) | I10、I3–I6 或 A2、和差正性 | 任意非零均方闭线性方向，含接触。真空谱分布与欧氏律分开 |
| I12 | [单周期的错位复制](work/insertion/single.md)与[磁空间的一枚流板](work/insertion/single-field.md) | I2、I5、I7、I9 的方法 | 只需孤立的 $m=2^j$ 上 $\mathcal T_{m/32}+D_j$ 有界及同列非零磁输入。只认定单流，未认定压缩保多流 |
| I13 | [有限磁板与弱单流](work/insertion/unbounded.md) | I12 的单周期部分、I9 的压缩方法 | 只加单周期 $F_j+D_j$ 上界与同列磁输入。强局域再用分离磁轴值在远处可和 |
| I14 | [孤立尺度的投影取等](work/insertion/saturation.md) | I13 | 一次正时间范数相等即保留全部互离多流 |
| I15 | [三线与带源指数矩](work/insertion/interpolation.md)、[等温线](work/insertion/pressure.md)和[自由波形压强](work/insertion/wave.md) | I12–I14 的构造、S3、层转移与镜像复制 | 稀疏尺度 $m^3\Gamma_m(s_0)$ 有界即可得含接触的指数矩和纯磁强局域流，仍需同列磁输入。此判据未证 |
| I16 | [轴向重构](work/insertion/axis.md)与[静态偏移](work/insertion/bias.md) | I15、S3、B4 | 稀疏波形压强条件，沿轴实现局域荷。偏移生成元在共同型域上凹。二点无二次接触时仿射 |
| I17 | [正磁源 Sobolev 界](work/insertion/source-norm.md)与[混合词法向高频](work/insertion/normal.md) | I15–I16 | 单周期波形，法向消失另要无二次接触、磁单位界与等时无质量 |
| I18 | [从分离核恢复接触](work/insertion/identify.md) | I17、相位 Ward、聚簇 | 同一坐标架的重叠响应唯一。转角另用文中的二点幂界及分离旋转 |
| I19 | [单个周期所有固定剂量的旋转](work/insertion/angle.md) | I15–I16、I5 的角度归纳 | 每个剂量在同一列上有界即得互离多流全旋转与强局域性。重叠另用 I18 |
| I20 | [无额外重叠态](work/insertion/complete.md)及[非高斯稀疏选择](work/insertion/sparse.md) | I17–I19、B1 的复返 | 一份固定波形剂量的好步和磁亏损同时有正上密度，给非高斯同列强局域及全接触 |
| I21 | [尖峰波形](work/insertion/peak.md)、[真点插入](work/insertion/point.md)与[完整接触](work/insertion/union.md) | I15、I18–I20 的方法、S7 | 同一稀疏周期一枚剂量，允许磁白噪声。真二荷另取 W |
| I22 | [由正弦模激活尖峰](work/insertion/activate.md)与[静态能量和单频四阶](work/insertion/static.md) | I21、A2，静态另用 I10–I11、I16 和正隙 | 激活只用部分历史。长时间四阶密度在非零旋度条件下严格正 |
| I23 | [热极限旋度四阶系数严格为正](work/insertion/susceptibility.md) | I21–I22、P4、B2 | 热磁见证、正缩放质量、尖峰或带权列。可与 G10 比较，未知相等 |
| I24 | [单面实相位的严格二倍角差](work/insertion/phase.md) | I23 的带荷 Gram 法、P5 的磁条件、纯磁重构 | 无须隙。可见分离磁二点，单面实相位有正下界。普通非零均值窗另有方差判据 |
| I25 | [一张周期图上的大矩、尾与实相位](work/insertion/readout.md) | I15、I21 的波形定义，独立截面与末层转移 | 临界上端。大矩阶数随周期增长，尾与正弦组合另用膨胀参数 |
| I26 | [横向秩](work/insertion/rank.md)、[长波四阶下界](work/insertion/lower.md)与[任意有旋窗的短偶极检验](work/insertion/dipole.md) | I24、P5、S6 | 分离磁见证，可有磁接触。任一有旋窗方差有界即给所有有旋窗严格四阶。去掉方差和量化长波各有磁端条件 |
| I27 | [定向磁短偶极](work/insertion/angular.md)和[任意有旋窗的严格实相位](work/insertion/phase-local.md) | I24、I26、P5 | 可见分离磁二点和一枚有旋窗的方差界即得 $\chi(2A)>\chi(A)^4$ 及严格高斯比较，允许零积分 |
| I28 | [四阶下界的尺度比例](work/insertion/frequency.md) | I26、B13、B17、磁四点复返 | 临界全格，不加流上界。紧集内所有非梯度窗共用有正下密度的步，可同时有磁亏损及分离两流下界 |
| I29 | [零绕数与同尺度压强](work/insertion/return.md)、[一枚平移偶矩](work/insertion/finite.md)与[整层梯度的平移](work/insertion/strip.md) | I15、I21、I25、双盖及势比较 | 在一座与波形同周期的环面上检验即可，不用共同历史。阶数随边长变动 |
| I30 | [方环管绕数](work/insertion/annulus.md)与[三次增压及三半次尾](work/insertion/cubic.md) | M13、I1–I2、I8、荷能量比较 | 仅柱界和有界缩放质量，无需磁极限输入。欧氏净流任意光滑紧支有旋窗在连续极限有 $\log\mathbb E e^{sX}\asymp\lvert s\rvert^3$，原格到 $cR$。与 I10 的实时间荷分开 |
| I31 | [单窗复零点与分离高阶连通流](work/insertion/order.md) | I30、I27 的等号方法、I18 的接触恢复 | 柱界且缩放质量有上界。任意有旋窗的每个象限零点数与半径三次幂同阶，无须磁极限可见 |
| I32 | [从一枚全格窗重建自由盒脉冲](work/insertion/synthesis.md) | I8、I26、I2、H8 的脉冲检验 | 只要两份有符号坐标置换或固定二幂伸缩像的横向秩达到二，一枚足够大的固定剂量在二进格距上一致有界即等价于全柱条件 |
| I33 | [自由方环管的一次绕数](work/insertion/pipe.md)与[长方环管的全格下界](work/insertion/rectangle.md) | I30 的管分解、M13、增边比较 | 临界柱界，$Rm$ 有界。管宽远大于 $R$、边长远大于管宽时，一次绕数的负对数按周长读出磁质量。任意 $s>\limsup Rm$ 有单分量光滑窗使全格长波增压密度下极限严格正 |
| I34 | [全格真空流的长波增压阈值](work/insertion/threshold.md) | I33、I35、M13、I15、I29–I30 | 同 I33，单分量实紧支光滑窗 $\lvert f\rvert\le1$。$R,L\to\infty$ 无相对速度条件，全窗增压消失与某窗正下界的阈值分别为 $\liminf Rm$ 和 $\limsup Rm$。可先取连续极限，同列真空净流弱极限唯一决定 $\lim Rm$ |
| I35 | [穿板开迹的终点分组](work/insertion/guard.md) | H1、I15 的静态重复、I29 的壁标签、M13 的一荷转移 | 临界柱界，$Rm\le M$，单分量光滑紧支窗 $\lvert f\rvert\le1$。$0\le s\le Rm-\delta$ 时长波增压密度至多 $C_\delta L^{-2}\log^2(2+L)$，对充分大 $R,L$ 一致 |
| I36 | [稀疏返回尺度的长波质量公式](work/insertion/threshold-return.md) | I34–I35、I33、I12、I15、I30、M13，选列可用 A5 | $R=2^j$，$Rm$ 有界，仅要求文中柱曲率与固定剂量正弦压强在双向无界的返回步上有共同上盖。仍得 I34 两个阈值和连续真空流的质量公式，未在任意指定列证明返回条件 |
| I37 | [自由横宽的一致逼近](work/insertion/width.md)与[由真空流恢复整条化学势压强](work/insertion/recover.md) | I35 的分组、H1、I33、I30、M13 | 临界柱界，$0<\beta\le\beta_\chi$，不限制缩放质量。单分量指定可数窗的边缘弱极限决定同列压强曲线，紧剂量上一致。$\beta\ge\beta_\chi/2$ 时零区给 $\lim Rm$，可为无穷 |
| I38 | [大荷首能量与单个绕数原子的代价](work/insertion/canonical.md) | I37、M13、I33、周期绕数比较与凸共轭 | 临界柱界，$Rm$ 和物理横截面荷密度有界。各物理边长趋于无穷，不限边长比。自由及周期单位面积扇区能量、单个绕数的单位体积负对数概率均为化学势压强的凸共轭加 $o(1)$ |
| I39 | [反向长带的局部压强](work/insertion/profile.md)与[横向分布的大偏差](work/insertion/deviation.md) | I37、I35、I2、M13 | 临界柱界，$0<\beta\le\beta_\chi$，横宽 $L$ 和长宽比 $A$ 任意联动趋于无穷。另取 $\beta\ge\beta_\chi/2$ 且缩放压强局部一致趋于 $G$，横向分布有速度 $4AL^3$、速率 $\int_D G^*(y(z))\,dz$，原格联合极限及连续流均可 |
| I40 | [长波向量窗的各向同性上界](work/insertion/vector.md)与[长方形环量下界](work/insertion/circulation.md) | I37、I39、I33、I30、I2–I3、I5、G5 | 临界柱界，全格连续真空净流。任意实紧支光滑向量窗的长波增压上极限至多 $\inf_\phi\int G(\lvert F+\nabla\phi\rvert)$，下极限由同标架的互离长方周环量控制。未给一般窗取等 |
| I41 | [固定圆环窗的长波压强与精确尾率](work/insertion/vortex.md) | I40、I37、I39、M13 | 同 I40，任意定向轴及光滑紧支 $F=u(r,z)e_\theta$，归一长波增压趋于 $2\pi\int rG(su)\,dr\,dz$，紧剂量上一致。特选一枚窗的各倍率边缘可恢复 $G$，临界尺度不变时每个非零此类窗有精确三半次尾系数 |
| I42 | [单圈直径的加权尾界](work/insertion/reach.md)与[磁隙内的线性长波上界](work/insertion/linear.md) | I34–I35、场端开迹和单圈计数，连续旋转另用 I40 | 临界柱界，$Rm\ge m_0>0$，自由子图或全格。文中横向二阶差分条件下，单分量对数矩在 $\lvert s\rvert\le m_0-\delta$ 至多 $Cs^2L$，三分量用 $3\lvert s\rvert\le m_0-\delta$ |
| I43 | [有隙真空流的小剂量 Maxwell 增压](work/insertion/maxwell.md) | I42、I2、B2、I8、双定向和差核 | 同 I42，改用全方向二阶差分界。固定小剂量下对数矩减方差项为 $O(s^4/L)$。$Rm\to\mu\in(0,\infty)$ 的连续真空流首项为 $\tfrac12 s^2a_2L\int\lvert\operatorname{curl}F\rvert^2$，$a_2>0$，小偏置下有高斯涨落 |
| I44 | [圆环单窗的高剂量尾和大荷主项](work/insertion/dilation.md) | I41、I40、I37–I39、M13、I2 | 同 I41，不要求尺度不变。$Lt\to\infty$ 即得圆环对数矩除以 $L^3$ 后的压强公式，误差 $o(t^3)$。有限缩放质量、窗支在离轴处时，负对数尾等于单窗对数矩的凸共轭加 $o(v^{3/2})$。特选平顶窗还确定同列单位环面大绕数和大荷能量主项 |
| I45 | [有隙真空各偶阶累积量的局部展开](work/insertion/coefficient.md) | I43、I22、I40、M1，四阶严格性另用 I23 | 临界柱界，连续真空净流，$0<\mu<\infty$。每个偶阶 $n\ge2$ 的首个允许项为 $L^{3-n}a_n\int\lvert\operatorname{curl}F\rvert^n$，可按 $L^{-2}$ 展开至任意有限阶。未证更高阶首项非零 |
| I46 | [单分量磁隙内部](work/insertion/subthreshold.md)与[任意方向的长度阶 Maxwell 主项](work/insertion/interior.md) | I35、H1、I37、I40–I43、单圈增压 | 同 I45，$\lvert s\rvert\inf_{\phi\in C_c^\infty}\lVert F+\nabla\phi\rVert_\infty<\mu$ 时，净流对数矩除以 $L$ 局部一致趋于 $\tfrac12s^2a_2\int\lvert\operatorname{curl}F\rvert^2$。未在一般向量窗的区间外证明体积增压严格正 |
| I47 | [固定格步能带的角荷交换子](work/thermal/discrete.md)与[低能有限角旋转](work/thermal/implement.md) | T11 的一步插入、整层转移、原格谱锥与能量滤波 | $0<\beta_R\le\beta_\chi$，无柱界。对有空间余隙的定荷小盒乘子作窄能量滤波，在固定低能输入上以任意幂精度实现内区旋转。外窗可依赖预定角度段，未给酉群连续极限 |
| I48 | [实时间磁词的强极限](work/thermal/realtime.md) | M47 的逐腿估计、磁盒和上界、整层转移与分离欧氏点词极限 | 无柱界或远端可和要求。实时间 Schwartz 涂抹的固定磁词作用于真空或固定正欧氏时间准备，在各阶能量图范数中强收敛，允许空间点随列收敛。未给任意外向量的算子收敛 |
| I49 | [固定小剂量的全阶长波展开](work/insertion/series.md) | I45、I43、I2、单圈计数 | 同 I45，$\lvert z\rvert\le s_0$ 且 $\Re(z^2)\ge0$。充分大 $L$ 后无零点，对数矩截到第 $2m$ 阶累积量的误差为 $O_{m,F}(L^{1-2m})$，剂量上限与阶数无关 |
| I50 | [有时间厚度的欧氏磁块与远处角荷](work/thermal/slab.md) | I47、原格频带传播、四块 Gram 矩阵 | 无柱界，真空输入与固定格步能带输出。磁块宽 $W\le S^{1/3}$，距切口为 $S$ 量级。在格步时间 $\lvert t\rvert\le cS$ 保留 $e^{WH}$ 的厚度补偿，移荷误差至多 $Ce^{-c'\sqrt S}\lVert F\rVert_\infty$ |
| I51 | [端面线性消失的余表](work/insertion/wall.md)与[扣除方差后的常数界](work/insertion/bounded.md) | I46、I42、I35、H1、I43、I49 | 同 I46，$d(F)=\inf_\phi\lVert F+\nabla\phi\rVert_\infty<\mu$。长波对数矩减一半方差非负且有界，有限维窗族内紧集一致 |
| I52 | [有旋净流的全频特征函数与整密度](work/insertion/density-law.md) | I2、I30、H1、实角增边与相位比较 | 临界柱界，$\beta_\chi/2\le b_R\le\beta_\chi$，$Rm$ 有界，允许零质量。连续真空流任意有限组模梯度线性无关的实光滑紧支窗有联合密度，可延拓至全部复空间 |
| I53 | [小偏置高斯尾比值](work/insertion/mills.md)与[联合密度的逐阶修正](work/insertion/saddle.md) | I49、I52、I45、I43、I46、H1 | $0<\mu<\infty$ 的有隙连续真空，临界柱界。模梯度线性无关的有限组窗，在足够小的实偏置下，联合密度与单窗尾对相应高斯量的比值有任意固定阶修正 |
| I54 | [削弱图的实相位](work/insertion/real-angle.md)与[共同复圆盘](work/insertion/disk.md) | I42–I43、I49、I45、I53、H1、单圈比较 | 原格缩放质量有正下界及柱界，任意自由子图小实角的对数特征函数扣二阶项后为 $O(t^4/L)$。同 I49 的连续极限，任意有限组窗在固定复球内无零点且有全阶长波展开 |
| I55 | [整个磁隙管域的复展开与概率](work/insertion/tube.md) | I51–I54、I45、H1 | 同 I46，$d(\sum_j\Re z_j F_j)<\mu$ 的每个紧集，充分大 $L$ 后无零点。对数矩截到 $2m$ 阶误差 $O(L^{1-2m})$，允许复偏导。正定时 I53 的密度比值扩至该域实紧集，单窗尾至 $v<\mu\sigma^2/d(F)$ |
| I56 | [固定圆环窗复零点的内缘](work/insertion/edge.md) | I41、I31、I55、M13、I2 | 同 I52 且 $Rm\to\mu<\infty$。固定圆环窗 $\lVert u\rVert_\infty=1$ 的最近零点模趋于 $\mu$。正质量时最近零点只在 $\pm\mu$ 聚集，零质量时半径与 $L^{-1}$ 同阶 |
| I57 | [单波形的物理能带界](work/thermal/finite.md)与[任意薄正时间带的酉逼近](work/thermal/thin.md) | I15、I48 的磁单位、T11、I47、I7 | 同列一枚固定剂量正弦增压有界，磁场与法向流的空间窗能量次数为 $1/2,1$。任一固定物理能带全部输入上可同时逼近实时间酉及伴随，精度先定。切向另用全柱界 |
| I58 | [能带内全部整数荷的法向流检验](work/thermal/detect.md)与[稀疏二点的加权平均](work/thermal/average.md) | I50、I47、M1、T11、B1、B2、P5 的方差比较，连续版用 I6–I7 | 指定支撑、增长及低能条件下，每层 $m_R>0$ 可用一枚扩大的窗，含临界可改用 $\sum_j(1+Y_{2^j})^{-1}=\infty$。连续强局域实现另有谱级数条件下的全局荷强预解极限 |
| I59 | [高斯涨落与长度阶之间的净流大偏差](work/insertion/level.md) | I55、I43、I46、I42、I39 的指数紧性 | 同 I55，$Z_L(F)=X(F(\cdot/L))$。$1\ll r_L\ll\sqrt L$ 时 $Z_L/(r_L\sqrt L)$ 有速度 $r_L^2$ 的完整大偏差原理。$Z_L/L$ 的速度 $L$ 上界含系数 $\mu$ 的总变差项，下界只在文中磁隙内倾斜可达处取得 |
| I60 | [体积阶概率代价与环流下界](work/insertion/bulk.md) | I39–I41、I59 的紧性方法 | 临界柱界及有限缩放质量，允许 $\mu=0$。$Z_L/L^3$ 的闭集上界在无散 $L^{3/2}$ 密度上取 $\int G^*(\lvert Y\rvert)$。轴对称环流和所列长方周环流有匹配的开集下界，未得一般无散密度的下界 |

## A 稀疏选列

| 编号 | 结果与推导 | 直接依赖 | 条件或范围 |
| --- | --- | --- | --- |
| A1 | [对数平均下的前后尺度选择及稀疏指数矩](work/current/average.md) | I8 的对径正性、带限比较、压强 | 假设 (A)，允许个别压强余项很大 |
| A2 | [选列上恢复柱曲率、全阶重构、强局域与电荷](work/insertion/selected.md) | A1、I1、I3–I7 的论证 | 以带小幂损失的估计替代统一 (S)，指定磁列须另查相容性 |
| A3 | [只数超门槛的周期步，选同一条非高斯且有局域流的列](work/current/density.md) | I8、A1 的变步递推、A2、B1 的纪录和复返 | 只需周期零绕数概率在足够大比例的步上有固定正下界。条件未证。该列独立选取 |
| A4 | [由绕数比例选取共同守恒流](work/insertion/density.md) | A1、A3、B17、I20、I29、磁增长严格三半界 | 临界零绕数概率有固定正下界的步上密度达 $5/8$ 即够，更一般用 $d(P)<p_-/4$。尚未建立此假设，未将此常数传给 T19 |
| A5 | [复返列上的三次增压指数](work/insertion/recurrent.md) | I20、I30–I31、I15、复返选择 | 正上密度的单个波形剂量好步足以选真空列，缩放质量有界。非高斯磁见证另保留原标记或用 A4。三次指数与三半次尾允许 $o(1)$ 次幂误差 |

## H 外壳与荷谱

| 编号 | 结果与推导 | 直接依赖 | 条件或范围 |
| --- | --- | --- | --- |
| H1 | [正场外壳的整数流指数矩](work/shell/wire.md)与[任意整壳角的复相位比较](work/shell/gram.md) | I1–I2、I8、幽灵开迹 | 复相位比较为有限图恒等框架。光滑窗指数估计用柱曲率有界 |
| H2 | [周期板与分离光滑性](work/shell/period.md)、[壳方差差阵](work/shell/difference.md)及[单键的整壳一阶预测](work/shell/edge.md) | H1、I8、删边和两壳比较 | 柱曲率一致有界给 $h_j(R)\lesssim R^{-2}$，取有限自由盒或自由极限 |
| H3 | [单平面记录与反推柱曲率](work/shell/plane.md) | H2 的镜像方法、S5 的相位拼缝 | 需一小块锁角后的平面相对密度四阶控制。H2 的单键结论也已加强到真律二阶预测 |
| H4 | [平面二阶判据](work/shell/second.md)、[弱磁窗与稀疏抽样](work/shell/soft.md)与[两壳亲和](work/shell/affinity.md) | H2–H3 的接线与近反射，另用一臂幂上界 | 全尺度的柱曲率有界等价于一张平面的接线密度或一荷预测二阶有界。弱场判据仍为条件 |
| H5 | [接线的好尺度](work/shell/checkpoint.md)与[前缀预测](work/shell/sparse.md) | H2、A3 的选中心 | 柱曲率经验分布在同一前缀列紧，给任意高比例中心的两向轻幂包络，取齐次温度上确界 |
| H6 | [任意外角的大整数荷](work/shell/charge.md)与[磁荷谱底](work/shell/spectrum.md) | H1 的 Gram 比较、角零点、共形磁荷凸性 | 格点环带在好尺度有指数损失。在所述好柱比例的共形磁词空间，荷谱底与荷数的三半次幂同阶 |
| H7 | [固定荷的径向态数和大荷配分](work/shell/entropy.md) | H6、薄环外幂上界 | 同一共形子列，所述好尺度比例。荷数不超过小常数乘能量的三分之二次幂时的上下界 |
| H8 | [单个自由盒的一个流窗](work/shell/pulse.md)及[一条闭迹的尾部](work/shell/loop.md) | H1、I8 的柱曲率判据、删路 | 全尺度标准柱有界等价于所定自由窗在一枚充分大参数的指数矩有界。单圈尾仍须估计 |
| H9 | [自由窗的复零点计数](work/shell/zero.md)与[按尺度累积的上界](work/shell/gradient.md) | H8、角 Gram 与零点势 | 全尺度柱界可换成指定流窗的方差和加权零点数。仍须控制靠近实轴的根 |
| H10 | [径向实时间的荷试探](work/shell/local.md)与[固定荷态数的下界](work/shell/count.md) | 共形磁场条件、I10 的局部收缩方法 | $1/2<\Delta<1$。去掉 H6 的谱底上界和 H7 的态数下界所需柱条件。其它方向未由此取得 |
| H11 | [可比周期的大荷传输](work/shell/packet.md) | H10、I15、共形磁谱凸性 | 所选共形磁列只加一个可比物理周期的波形增压界，得 $L_q\asymp\lvert q\rvert^{3/2}$ 及正荷相邻差与平方根同阶 |
| H12 | [原格六面传输](work/shell/finite.md)和[初级态数](work/shell/primary.md) | H11 的事件移动法、I15，初级另用 H7、H10–H11 | 原格只读单周期压强。初级下界只用磁共形。真本征态计数上界另要好柱比例 |
| H13 | [带场整路重采样](work/shell/clock.md)和[纵向磁词的损失](work/shell/word.md) | 横向有号端比较、带场分区、相位 Rayleigh | 有限铁磁 XY，非负纵场。一根空轴足够，损失按实际场端标签数计 |
| H14 | [抽完全部场路的随机零场图](work/shell/bath.md)与[同时选出多条贯穿](work/shell/factorial.md) | H13、角度零点及相位比较 | 有限铁磁 XY。余振幅混合保留全部横向桥和绝对时间标，贯穿用阶乘矩选取 |
| H15 | [指定整数通量](work/shell/sector.md)、[磁词的相对误差](work/shell/relative.md)及[一阶响应](work/shell/linear.md) | H13–H14、角度 Rayleigh | 两端曲率 $T$，固定词长及 $1\le\lvert Q\rvert\le(2-\delta)T$，对自由端值作一阶展开，误差为二次。词长增长另限范围 |
| H16 | [重算端角的旋转公式](work/shell/form.md)、[线性词长鞍点](work/shell/saddle.md)和[端角 Fourier 偏置的高斯记录](work/shell/readout.md) | H14–H15、换向比较及高斯张量 | 有限图。通量与词长之和小于 $(2-\delta)T$ 时可比较系数比。余振幅的单臂导数仍须控制，未给柱界 |
| H17 | [整路换色](work/shell/colour.md)、[单臂磁化](work/shell/palm.md)与[贯穿簇联合矩](work/shell/cluster.md) | 实色配对、横向 FK 表示、相对角 Bernoulli 乘积 | 有限铁磁 XY，非负纵场 $u+v$。按两端权取样的横向 FK 簇在 $T=K_h(u,v)\ge1$ 时满足 $\mathbb E_{uv}F_A\le C m_f/\sqrt T$，无加项。另得各阶联合矩及互异簇阶乘矩界 |
| H18 | [任意集合的整簇触及](work/shell/reach.md)与[软探针](work/shell/probe.md) | H17 的换色与吸收、横向振幅正关联、接线曲率 | 同 H17 的有限图，$T>0$，任意非负探针，允许与端场重叠。$T\mathbb E_{uv}\tanh G_A\le2b(T)K_{h+g}(h,g)$，硬极限给整簇命中概率上界 |
| H19 | [贯穿簇的指数矩和三荷接合](work/shell/contact.md) | H17、纵向配对与三荷标记 | 有限图 $T\ge1$，奇次矩母函数的系数上界给二次矩，以单臂磁化与撤场磁单位控制 |
| H20 | [多条贯穿同时换色的簇并集](work/shell/pack.md) | H17、H14 的有序选路 | 有限图，允许换色后合簇。按阶乘矩取样给 $1\le k\le T$ 的一阶矩界，先抽原表再均匀取 $k\le T/4$ 条给 $Ce^{-cT}+C\sqrt{k/T}\,m_f/z$ 的上尾界 |
| H21 | [中面贯穿簇判据](work/shell/criterion.md)及[单尺度双向比较](work/shell/same.md) | H17、H19、非零全格距磁场、二荷点裂与一臂估计 | 临界标准柱，任意孤立尺度列上，曲率有界等价于某个共同 $\eta>0$ 满足 $\Pr_{uv}(Z_R\ge\eta)\ge\eta$。两类判据的尾部下密度相同，未证明统一正下界 |
| H22 | [截断后正关联与无对数的中面簇下界](work/shell/clip.md) | H21、H17、中面一臂与横向簇比较 | 同 H21，每个尺度 $\mathbb E_{uv}\min(1,Z_R)\ge c/(1+T_R)$。改以同柱中面平均纵磁化归一，截断均值在 $c/(1+T_R)$ 与 $C/\sqrt{1+T_R}$ 之间 |
| H23 | [非高斯母尺度的薄支撑磁窗](work/shell/mother.md)与[外场内区的真二荷](work/shell/reserve.md) | 非高斯增长纪录、体积窗增压、H17、H19、二荷递推与局部反射 | 临界自由 XY，无须全格距极限。母尺度上球质量指数 $d>2-\eta$ 的窗有严格次二次高剂量增压上界。给定磁轴值幂界且外场磁化足够小时，真二荷由历史包络控制 |
| H24 | [母尺度贯穿簇判据与尾密度](work/shell/return.md) | H23、H17、H21–H22 的中面比较、柱曲率下跌计数 | 任意母步子集及前缀列，两种磁单位的截断簇均值倒数与曲率有相同的尾部上、下密度。孤立母步的曲率上界给八倍柱簇读数正下界，同半径仍需较早一步，未控制其余尺度 |
| H25 | [接场腿的定向比较](work/shell/guest.md)与[普通端到场端的真实首达](work/shell/shuttle.md) | 双副本定向、实色直连、场路首达与内区融合 | 定向比较用于有限铁磁图非负纵场。首达另取临界非零全格距磁极限，无须柱界。$D/S\to0$ 且时间足够短时有相对幂次改进，$D\asymp S$ 仍未给相对下尾 |
| H26 | [普通桥的双侧首达](work/shell/ordinary.md)与[从场端换到真实普通端](work/shell/relay.md) | H25 的合并定向、普通桥停时、首达前缀与内区融合 | 临界非零全格距磁极限。远近端距分离时，平面或体格的普通桥按时间取标，两侧首达前较小占时有幂次下尾。换端公式保留一条或两条真实直连，有限图部分允许非负纵场 |
| H27 | [两个硬端间按时间取标的首达下尾](work/shell/stamp.md) | H26、普通端与场端的首达、平板一次矩 | 同 H26，无须柱界。无限平行硬端的真实贯穿在中面指定点按占时取标，$\Pr(\min(S_+,S_-)\le t s^2b_s)\le Ct^c$，$s$ 为自然半径。未控制按贯穿条数归一的下尾 |
| H28 | [有限自由盒内的普通腿与中面二荷](work/shell/collar.md) | H21 的同面一臂与点裂、分离三点、六面命中、带荷乘积下界 | 临界自由 XY，取指定母步，或有非零全格距磁极限时取任意大 $R$。盒内互离且远离边界的二点与二荷三点分别可比于 $g_R,g_Rb_R$。标准柱中面内区二荷至少 $cb_R$，后一情形中央二荷可比于自然半径的 $b_s$ |
| H29 | [稀有首段在两种标记测度间的传递](work/shell/exception.md) | H26 的换端、H21、余图小盒命中与体窗中继 | 临界非零全格距磁极限，无限硬端或有限标准柱的中面中央。首段半径与换端距离之比趋零且普通两端参考质量趋零时，一普通端与一场端的标记质量趋零蕴含两场端质量趋零。反向另用一臂上界 |
| H30 | [按总条数抽取的有限柱真实贯穿](work/shell/unmarked.md) | H28、两端分配、小目标估计与固定标记 | 临界非零全格距磁极限。自然半径 $s$，$L_s=s^2b_s$。中央任一边长 $s$ 的方块中，占时与访问点数同时可比于 $L_s$ 的概率可比于 $1/T_R$。整面占时的幂次下尾另按访问点数加权，未得一次逆矩上界 |
| H31 | [任意整数荷实配对的柱曲率损失](work/shell/source.md) | 转动恒等式、横向实际路与多桥时间、任意荷的特征函数支配 | 有限铁磁 XY，非负纵场按标签分组，复腿矩为正。读完各腿后的平均角曲率损失矩阵介于零与各场端净荷的协方差之间。两组场时按余图逐次选点接一腿，$n$ 次期望损失至多 $n/4$ |
| H32 | [指定弱端和普通直配的角代价](work/shell/cost.md)、[按横向方差选桥](work/shell/erase.md)与[逐步对数代价](work/shell/logarithm.md) | H31、H23、H28、H21、相位单调性与真实路配对，多窗另用 H30 | 有限铁磁 XY 两组非负场，允许按余图选桥。累计对数代价为 $o(T)$ 时余曲率与原曲率之比依概率趋一。临界母步若 $T\to\infty$，可用 $O(T^{\lambda/(1-2\theta)})$ 条普通桥以趋一概率将归一中面横向方差压到 $T^{-\lambda}$，$0<\lambda<1-2\theta$ |
| H33 | [一次正交场抽取](work/shell/orthogonal.md)与[两个方向的逐点响应](work/shell/quadrant.md) | H32、H23、正交场实配对、相位比较与相邻荷比 | 有限铁磁 XY，抽去正交新场 $w$ 的全部普通桥，旧场 $h=u+v$ 的期望曲率损失至多 $h^{\mathsf T}K_{h+w}w/4$。正交时逐点两分量各在相应同向响应的一至二倍间。临界母步 $T\ge1$ 时可保留一半曲率并使归一中面横向方差至多 $CT^{-(1-2\theta)}$ |
| H34 | [正交抽取后再加横场的平方和公式](work/shell/semigroup.md) | H33、单轴实配对 | 同一非负窗 $f$，按 $tf$ 抽去 $N$ 条桥，余图记 $p$。以 $B_p(s)$ 表余图横场指数矩，则 $\mathbb E_t[\lambda^N B_p(s)]=B(\sqrt{\lambda t^2+s^2})/B(t)$，$\lambda\ge0$。在 H33 母步的同一余图可同时控制全部阶的中心化磁矩 |
| H35 | [保留未标记贯穿律](work/shell/stability.md)与[在任意到达步改变未来试验](work/shell/intervene.md) | H33–H34、H23、H30、逐路加场比较与横向首击公式 | 适应地作正交抽取，H33 中对齐角曲率之和期望为 $B$。余图各自归一再混合的完整贯穿边缘与原律总变差至多 $3B/(4T)$。按前段停在到达步，选 $0\le w\le g$，按指定后端余图质量改权后全路误差至多 $4K_h(u,g)/T$ |

## M 质量与阈值

| 编号 | 结果与推导 | 直接依赖 | 条件或范围 |
| --- | --- | --- | --- |
| M1 | [全格磁质量 $m$ 与两种键流的精确指数率 $2m$](work/mass/threshold.md) | S3、折叠正性、跨组配对、正转移 | $0<\beta\le\beta_\chi$，固定温度，格距极限只直接保留下界 |
| M2 | [零横动量层谱原子，磁质量的双边微分界及唯一调温](work/mass/inversion.md) | M1 中的磁质量定义、一访与能量比较 | $m:(0,\beta_\chi)\to(0,\infty)$ 连续严格递减 |
| M3 | [热侧整层二荷幂降和严格磁化率增益](work/mass/plane.md) | M2、T1、临界增长纪录 | 原格估计，指数为某个正数 |
| M4 | [热磁可见质量与各荷谱底](work/mass/limit.md) | M1、M2、按荷配对 | 需保住宏观二阶矩。可见磁质量与原格缩放质量的等号另有判据 |
| M5 | [热侧层原子及中间反射](work/mass/mirror.md) | M2、M3 | 不以极限幂律为前提 |
| M6 | [中点命中概率判据](work/mass/midpoint.md) | M2、M4、双流一访 | 按质量调温，区分磁场非退化与底谱保留 |
| M7 | [磁强度与质量的共同温度曲线](work/mass/turn.md) | M2、M4、Ginibre 单调性 | 无接触且协方差总质量无穷的临界列，热磁曲线可能和真实质量分离 |
| M8 | [曲线的实际单流连续性与全阶响应](work/mass/source.md) | M7、I1 的小参数矩界、虚偏移单调性 | 在 A3 列可用，区分单流连续与一般高阶的子列选择 |
| M9 | [质量环带磁比与中点访问](work/mass/annulus.md)及[两类谱反例](work/mass/example.md) | M5–M6 | 同温度判据。反例为格点 Green 函数混合，未实现为 XY |
| M10 | [有限温度前缀的二荷严格幂降](work/mass/drift.md)与[指数长度内的热通道](work/mass/warm.md) | M3、M5、临界首越及复返的长段论证 | 真实热图，结论在 $\xi$ 的固定倍以内。柱条件下另有简化路线 |
| M11 | [质量倍增区间的一项局部热差](work/mass/spread.md) | M2、M4、A3 的选尺度 | 另假设 (S) 的临界盒归一增量上界。在所选列所有固定正质量有非退化热极限，区别于周期正弦模条件 |
| M12 | [实频与加倍虚频](work/mass/response.md)、[边界弱导数](work/mass/pole.md)、[逆层核](work/mass/jump.md)和[中心窗](work/mass/center.md) | M2、M4–M6、M11 的尺度比较 | [质量导读](work/mass/README.md)分列非退化、质量等号与原子。比较条件未证。M8 可用 I15 的带源输入 |
| M13 | [自由横宽的一荷能量](work/thermal/strip.md)与[化学势压强的零区](work/thermal/chemical.md) | H2 的柱条件、扇区转移、M1 | 仅需临界柱曲率一致有界。压强零区读原格缩放质量。磁流合成空间的谱底下界不假定最小谱权可见 |
| M14 | [因果分布的扩维波方程与单流谱上界](work/thermal/commutator.md) | 实时间谱锥、局域荷与能量域，如 I6–I7 | 单流时间分量阈值不超过任意可见非零荷的两倍谱底。局域性若仅沿坐标轴，另用一轴小动量 |
| M15 | [两磁投影与分离三点的指数](work/current/threshold.md) | M14 的频谱引理、M4 的磁配对与 I13 的型 Ward | 一流两磁即给投影谱底 $2M$，$M$ 为连续可见磁质量。原流有 $2\mu$ 到 $2M$ 两个界，纯磁饱和或 $\mu=M$ 时取等 |
| M16 | [有限场强平面片](work/thermal/plate.md)和[原流谱底](work/thermal/edge.md) | M13–M14、T11、H1 | 只加临界标准柱曲率一致有界。沿 $Rm\to\mu<\infty$ 的每份分离流二点聚点，两种流阈值均为 $2\mu$，不要求磁极限可见 |
| M17 | [全距离与连续剂量质量](work/thermal/rate.md)及[带权列](work/thermal/weighted.md) | M16、A2，升温表另用 T14 | 全柱条件下给原格双边界及同列剂量下的质量连续。小幂带权只传所选列的阈值与化学势零区 |
| M18 | [全格所有频率的流乘子](work/thermal/symbol.md) | M16–M17、I8、B2 | 柱界下在整个温带与 $p^2/(m+\lVert p\rVert)$ 乘横投影同阶，使用格动量 |
| M19 | [短支撑的磁词滤波](work/current/filter.md) | M1–M2、全层低能谱锥、跨组配对 | 无须柱曲率。用发散系数选择各荷及中性两种反射型的低能真空向量，不能据此识别常规磁极限 |
| M20 | [两端接线的有限阶检验](work/mass/certificate.md) | M13、T14 的热表 | 单一有间隔的几何可给正隙充分条件。按全部几何使判据充要，未检验所需严格不等式 |
| M21 | [正场的横向质量增量](work/mass/screen.md) | M1、M4、四点 Ginibre、Stieltjes 与削弱时钟 | 无须柱条件。正缩放质量列上，一个缩放场的相对增量或磁化非线性可检验所有磁聚点的分离非退化 |
| M22 | [正质量与磁二点的远尾](work/mass/tail.md) | R15–R16、M16 | 临界共形与投影取等传给真实升温的全部条件下，有限阶位移矩判别正质量 |
| M23 | [有限正质量下的磁状态方程](work/mass/field.md)和[统一的李杨无零盘](work/mass/zero.md) | M1、M4、M21、重叠区域方法及李杨定理 | 无须柱条件。真实磁化率和质量给逐点复纵场的零点下界。分离见证到非高斯的反向另需文中选列 |
| M24 | [双变量热磁导数](work/mass/mixed.md)和[联合 Gevrey 界](work/mass/joint.md) | M23、T16、T18、T24 | 有柱和磁热尺度的正质量区间，真实齐次实磁场及热增压联合 Gevrey $3/2$ |
| M25 | [状态方程有限展开与正场横向隙](work/mass/equation.md) | M22–M23、M21、横向剖面比较 | 保留 M22 的临界识别条件。两项合用等价于正质量，未证两项成立 |
| M26 | [固定荷片](work/thermal/single.md)、[因果频谱的定量传播](work/thermal/propagate.md)与[阈值附近的流谱权重](work/thermal/weight.md) | M14、M16–M17、T11 | 只加临界柱曲率界。沿 $Rm\to\mu$ 两种流在 $[2\mu,2\mu+\delta]$ 的正谱质量至少 $c\exp(-C\delta^{-2}\log^2(e/\delta))$，$\mu$ 在固定紧段 |
| M27 | [接线片比较周期谱端](work/thermal/extreme.md)与[横向加倍的增压序](work/thermal/lateral.md) | M13、M20 的接线片、T23 的周期比较、整数荷凸性 | 仅临界柱曲率界，$Rm$ 上下有正界。另有横截面大于总荷的稀薄区域内的多荷能量上界 |
| M28 | [有源双盖](work/mass/cover.md)和[整数荷的片投影](work/mass/sheet.md) | 有限图双盖恒等式、M27、M13、T23 的绕数比较 | 有限图的投影不等式无柱条件。加柱条件及 $Rm$ 两侧正界后，宽 $nR$ 周期柱一荷缩放质量误差至多 $Ce^{-cn}$ |
| M29 | [李杨边的割线比较](work/mass/slit.md)、[实背景的两色复邻域](work/mass/background.md)及[横向隙](work/mass/transverse.md) | M21、M23、M4、同向场横向支配 | 不用柱界。正缩放质量且零场磁分离非零时，横向尾读出整份磁反射空间的隙，$\log M(H)$ 对 $H^2$ 局部 Lipschitz，可能超过原格缩放极限 |
| M30 | [各阶温度导数的共同磁场带](work/mass/partial.md) | M23–M24 | M24 正质量紧段，热磁混合导数界加强至 $C^{k+l+1}(k!)^{3/2}l!$ |
| M31 | [周期一荷有限宽度误差的两种指数](work/mass/width.md) | M28、M13、横向转移的绕数比较 | 临界柱界，$s=Lm$ 足够大。$L(E_1-m)$ 的上下误差分别至多多项式乘 $e^{-s}$ 和 $e^{-2s}$，下界对全部整数荷同时成立 |
| M32 | [周期磁谱的指数精度](work/mass/torus.md)和[热力学李杨边](work/mass/edge.md) | M13、M21、M23、M28–M29 | 仅临界柱界。在实际磁化率和相关长度的单位下，周期最近根倒数平方误差为 $O(\log^2(2+n)/n^2)$，$n$ 为周期与相关长度之比。正质量列的边不逃逸 |
| M33 | [真纵场的硬钉估计](work/mass/pinning.md)与[四阶状态方程判据](work/mass/fourth.md) | M21、M29、M32、磁场凹性 | 仅柱界。正零场缩放质量下界等价于一份缩放正场的横向屏蔽及零场四阶检验，不需临界共形与磁流投影取等，未证该检验成立 |
| M34 | [原格带质量的低能谱锥](work/thermal/cone.md) | M1、M4 的荷隙比较、复快度拼接 | 无柱条件，$0<\beta\le\beta_\chi$。任意 $\eta>0$ 的统一低能截止内 $E^2\ge(1-\eta)(g^2+\lVert p\rVert^2)$，非零荷取 $g=\lvert q\rvert m$，中性去真空取 $2m$ |
| M35 | [固定平面片的一荷质量壳](work/thermal/orbit.md)与[无柱条件的各荷色散支撑](work/thermal/dispersion.md) | M34、M1、全格聚簇与谱加法，固定片另用 M16、M26、T7、H1 | $Rm\to\mu<\infty$。低能联合谱中一荷含整张质量壳及不变质量至少 $3\mu$ 的区域，$\lvert q\rvert\ge2$ 和中性去真空两型各填满相应质量锥。固定片见证需临界柱界，未断言壳上有原子 |
| M36 | [运动质量壳窗的单磁谱权](work/thermal/moving.md) | M34–M35、M9 的磁轴估计 | 无柱条件，$Rm\to\mu>0$。一荷质量壳每个固定点的任意开邻域内，未归一单磁谱权至少 $R^{-C}$。未给常规归一后的非零下界 |
| M37 | [单流阈值谱权和长时间误差](work/thermal/sharpen.md) | M26、M34 | 临界柱界，$\mu$ 在非负紧段。两种点流在 $[2\mu,2\mu+\delta]$ 的谱权下界改为 $c\exp[-C\delta^{-1}\log(e/\delta)]$。长时间估计先取格距极限 |
| M38 | [正纵场的横向李杨根](work/mass/perpendicular.md)与[全格小盒装箱](work/mass/packing.md) | M29 的割线、M23 的无零盘方法、横向屏蔽，装箱用 M32 的端点检测法 | 无柱条件。$h>0$ 允许 $\beta\ge\beta_\chi$，此时 $h\downarrow0$ 有 $m_T^3\le ChM$。文中长度场强条件下，横场盒最近根倒数平方到热力学边的误差为 $O(n^{-2}\log^4(2+n))$ |
| M39 | [正场屏蔽和四阶压强的零场质量判据](work/mass/probe.md) | M38、M29、M23 | 任意 $0<\beta_R<\beta_\chi$，无柱条件。$\liminf Rm>0$ 等价于一份缩放正场的横向质量正下界及文中带六次对数的压强差检验。有同列压强极限时后者可换为原点四阶 Peano 展开 |
| M40 | [两轴交域](work/thermal/axes.md)和[单点磁场的光锥谱权](work/thermal/light.md) | M19、M34–M36、有限带频谱传播 | $Rm\to0$，无柱界。整张一荷光壳的每个固定开窗有原格多项式权，含临界点 |
| M41 | [由临界整壳预测得到零隙热磁尾](work/mass/sharp.md) | R16、M22、T18、临界镜面到整壳比较 | 保留临界共形及流识别条件，物理质量严格正等价于热磁场标度磁化率有限。零隙时磁二点有严格小于三的幂次下界 |
| M42 | [全段李杨边与磁化率的共同极限](work/mass/radius.md) | M41、M29、M23、M32、M38、T16、T29 | 保留 M41 的共形及投影条件。真实升温紧剂量段上，缩放李杨边和磁化率倒数一致趋于极限磁增压解析半径和磁化率倒数，两者恰在零质量处为零 |
| M43 | [正质量段李杨边的连续模](work/mass/motion.md)与[相关长度换算及零质量端](work/mass/vary.md) | M30、M32、M38、T14–T16、T25、T27，全段极限另用 M42 | 柱界和热磁尺度下，正质量紧段李杨边有 $u\log^q(2/u)$ 一致模，无须临界共形。加 M42 后，极限边与磁化率倒数均有跨零质量端的带对数幂次连续模 |
| M44 | [零质量光锥磁包](work/thermal/packet.md)与[缩小盒内的运动谱窗](work/thermal/local.md) | M19、M34–M36、M40、跨组配对 | 无柱界，$Rm\to\mu<\infty$。$O(\sqrt R\log^2 R)$ 格步盒内的磁词可选一荷壳。正质量另含一荷三倍质量以上、多荷及中性两型相应质量锥，零质量各型均有光锥面。系数允许增长 |
| M45 | [远磁包的低能排除](work/thermal/relative.md)与[零质量中性偶部的类时谱窗](work/thermal/interior.md) | M44、M34、M40、相对欧氏时间拼接 | $Rm\to0$，无柱界。两枚异号磁腿减真空可在缩小盒内选择静止或单轴动量的任意严格类时窗。限内部共轭偶部，未推广到一般空间方向 |
| M46 | [单键弱场能量差的正质量检验](work/mass/constraint.md) | M41–M42、M24、T16、M17 | 保留 M41 的共形与投影条件。任意速度趋零的缩放纵场下，单键能量差除以磁化平方并定标，在紧剂量段强 $L^1$ 收敛到逆磁化率导数。区间从零起的积分极限为正等价于右端开隙，未证正性 |
| M47 | [磁词复平移的逐腿分离界](work/thermal/strand.md) | M1、M34、跨组磁配对 | 在所选尺度有文中磁轴值幂上界，近临界无序侧含端点。固定腿数、横向虚移在谱锥内留定比余量，复转移向量范数至多 $C_{l,\delta}\Lambda^{B_l}v(d)^l$。实横移可撤低能截止 |
| M48 | [热磁远尾二分](work/mass/rapid.md)与[中垂面上的可见质量下界](work/mass/bisect.md) | R30–R32、R16 的磁包、M41 的磁化率判据方法、T7、T4 | R32 下 $c(V)\ne0$，无须原流投影取等。$M=M_\Phi$ 连续不减，正值等价于热磁化率有限。紧剂量段 $G_t(L)\ge cL^{-a}(1+ML)^{3-a}e^{-ML}$，$L\ge1$，$a<3$ 按文中选取。未证 $M=\mu$ |
| M49 | [一次全对齐预测与可见磁谱底原子](work/mass/fixed.md) | M1、M4、平面钉扎及磁预测，曲率可用 M13 | $Rm$ 有正下界和有限上界，当温一个倍率的接线曲率有界。整层和按给定单位收敛到非零正谱的 Laplace 值且谱底 $M>0$ 时，$M$ 处有原子。未证孤立或 $M=\lim Rm$ |
| M50 | [中垂面的空间积分和磁虚频发散](work/mass/middle.md) | M48、M4、R33，逆核另用 M12、M23 | 同 M48，$0<k=(2-2\Delta)/\theta<1$。$G_t(L)\ge cL^{-2-k}(1+ML)e^{-ML}$，$L\ge1$。若 $M=M_\Phi>0$，则 $S(-(M-\delta)^2)\ge c_M\delta^{k-1}$，此界单独不保证原子 |
| M51 | [辅助尺度与有限快度](work/thermal/rapidity.md)、[共同频率延拓](work/thermal/ray.md)、[逐对积分](work/thermal/pairing.md)及[多列磁点](work/thermal/column.md) | M47、M2、M9、M34、复快度拼接与跨组配对 | $Rm\le R^{-3\rho}$，选取 $R^{1+\rho}\le S\le R^{1+2\rho}$。多列磁词在有限快度段有逐对频率代价上界，远距分组极限在任一固定符号开参数盒内不能一致多得正指数 |
| M52 | [全部类时窗的磁词谱权](work/thermal/timelike.md)与[零质量全锥的短支撑选择](work/thermal/shrink.md) | M51、M34、M44–M45、M19、M40 | $Rm\to0$，无柱界。正能锥每点的任意开邻域，各非零荷及中性去真空两型均可在短盒内选出。支撑半径和系数绝对和的对数至多 $C_\epsilon R^{1/2+\epsilon}$，一荷类时窗用三腿。未给固定连续磁窗的谱权 |
| M53 | [一枚真实流的磁逼近保留原格层原子](work/mass/pinned.md) | M2、M13、M49、M4，局部输入可用 R16、R30、M41 | 临界柱界，$Rm$ 在正紧段，另加文中自由盒单键预测逼近。先在每格距送距离，$a(\beta_R)\asymp X_R/R$。磁收敛列上若 $Rm\to\mu$，则 $M_\Phi=\mu$ 且该处有原子，未证孤立 |
| M54 | [局部向量在有界质量段的动量密度](work/mass/shell.md) | 正能质量锥、两轴外的因果条件、标准实子空间的 Borchers 关系 | $2+1$ 维有限正谱，质量正下界，允许固定空间余量。任意有界质量段乘有界 Borel 权后，空间动量密度实解析。未要求读数按 Lorentz 张量变换 |
| M55 | [原角平面片的一荷质量壳谱权](work/mass/patch.md) | M54、M34、M2、M1、M49 的平面钉扎方法 | $Rm\to\mu>0$，无柱界。可选单位二阶范数的当温片函数，其每个有限能量谱聚点在一荷质量壳上有解析动量密度，$f(0)\ge(2\pi)^{-2}$。未要求普通单磁场在该壳有权 |
| M56 | [有限自由盒的三项磁原子检验](work/mass/gate.md) | M2、M4、M49、M55、钉角密度与有限盒比较 | 无须柱界，$Rm$ 在正紧段。固定时间间隔的两片、片点及点点组合若满足 $\limsup\mathcal D_R<1$，则 $a(\beta_R)\asymp X_R/R$、$\chi(\beta_R)\asymp X_R$。未证该严格不等式 |
| M57 | [缩小一荷片后的壳上两点](work/mass/shrink.md)与[固定强度方片的原子](work/mass/square.md) | M55、M54，固定强度另用 M16、H1、M26 | $Rm\to\mu>0$。只截质量 $\mu$ 后，缩片再按常数归一给自由标量正频两点，不控制壳外谱。临界柱界下指定 $K=1$ 正场方片在该壳有解析动量密度且原点严格正 |
| M58 | [一次接线与能带界识别原流阈值](work/mass/carrier.md) | M55、M1、M16 的交换子与频谱论证、T11、I12 | $Rm\to\mu>0$，当温一个倍率的接线曲率有界给有界方片及轴向局域性。再加三方向点流的多项式能带界，即有单位荷与两种分离单流阈值 $2\mu$。不要求全柱界 |
| M59 | [中性和高荷的阈值无原子](work/mass/onset.md)与[二倍阈值流谱的幂次上界](work/mass/rim.md) | I6、M4、R32、R16、M48、R30 | 具文中实时间重构的纯热磁空间，$M=M_\Phi>0$。中性去真空两型及 $\lvert q\rvert\ge2$ 的谱底 $2M,\lvert q\rvert M$ 均无壳投影。M48 下单位热磁流有 $0<\rho([2M,2M+d])\le C d^\sigma$，$\sigma>1/3$。原流另取 R16 |
| M60 | [同一反射位置的三项分离二点检验](work/mass/shape.md) | G2、G12、D4、P5，统一范围另用 M17 | 固定深 Higgs 参数窗，目标自旋流谱支撑至少两点。电荷充分弱时任意观察长度和共同非零振幅都不能同时逼近三项。临界柱界及有界缩放质量下可统一门槛 |
| M61 | [特选周期质量线上的单位磁通质量壳](work/mass/monopole.md) | L27、L30、M55、L24、I58、L67，单个单极另用 M53 或 M56 | $P=e^R$，$Rm\to\mu>0$，无须柱界。片上总荷一的单极词线性组合与自旋侧具有相同非零质量壳投影，闭面读出 $2\pi$，单层磁通滤波读出荷一。物理电荷发散，未证壳孤立 |
| M62 | [连续点单极与磁荷扇区谱底](work/mass/packet.md) | L82–L85、L90–L93、L40、L54、G62、L37 | 齐次实紧质量段，逐层单侧真空的共同点词极限。整数荷 $b$ 的定标点单极二点轴向指数率 $m_b$ 等于整个点词扇区的能量谱底，零荷含真空。仅得 $\limsup_N m_{b,N}\le m_b$，未交换去格距与无限长传播 |
| M63 | [各磁荷的谱加法和相对论下边界](work/mass/addition.md) | M62、L37、L39、L54、L82、G59、留隙预测与复快度 | 同 M62，联合闭谱满足 $\mathscr S_b+\mathscr S_c\subset\mathscr S_{b+c}$，$m_b$ 次可加。正质量扇区的谱下沿恰为 $E=\sqrt{m_b^2+\lvert p\rvert^2}$，未断言质量原子或排除同号束缚 |
| M64 | [真磁通质量支撑的二倍阈值上界](work/mass/flux.md) | M62–M63、M14、M16、L19、L82、L85、G22、D3、I7 | 同 M62。由真磁通质量支撑删去任意有限个正质量，余下支撑的下确界仍至多 $2\inf_{b\ne0}m_b$。若无零质量原子，阈值任意正余量以内均有无穷多支撑点。未证明磁通隙等于 $2m_1$ |
| M65 | [逐张纯点表看见连续谱底](work/current/visible.md) | M62、L94、L90、L84、L92、G59、G62 | 同 M62。每一张纯点表的镜像配对率皆为相应扇区底。固定物理盒、有限总变差、允许内部合并的定标端点，在底以上任意余量内一致见正谱权，在底以下固定距离处加任意一致有界原格标记仍一致不可见 |
| M66 | [深 Higgs 的贯穿磁通代价](work/mass/winding.md)与[全荷质量线性下界](work/mass/tension.md) | D12、D15、D17–D18、D24、D39–D43、G6、G21、G44、G50、L37、L40、L84、M62–M63 | 原 GG，固定 $t_+<4\kappa$，充分弱电荷，对 $t\le t_+$ 有 $m_J\asymp1/d_i$，$m_b\ge c\ell_i^{13}\lvert b\rvert/d_i$。按共同容许周期，贯穿指数尾控制全荷谱底。故在该窗线性磁通隙严格低于两倍单位单极质量 |

## T 温度形变

| 编号 | 结果与推导 | 直接依赖 | 条件或范围 |
| --- | --- | --- | --- |
| T1 | [小幅升温保留整格磁矩的定量窗](work/thermal/window.md) | 临界双荷幂降、开迹 | $u_R=\tau X_R R^{-\epsilon}\to0$ 时原极限不变，$u_R=O(1)$ 时分离磁窗保正 |
| T2 | [实际单流配对的升温连续性](work/thermal/transport.md) | S1、T1、三次合图 | 非零分离磁窗，误差含临界测试方差。在该方差有界时整段可同列取极限 |
| T3 | [紧支温度微扰和标量收缩](work/thermal/volume.md) | Ising 配对法、XY 规格与比较 | 尺度、表中四种临界外预测及分离热插入，热标量与二荷严格分开 |
| T4 | [整空间升温和小窗稳定](work/thermal/hot.md) | T3、磁开迹截断 | 一致有界非正剖面，非平凡形变另检验一阶导数 |
| T5 | [流与热键接触](work/thermal/insertion.md)和[整空间实际单流](work/thermal/global.md) | T3、T4、S3 | 另需流的预测、混合近对增益、互离极限。整空间还需临界源方差界 |
| T6 | [从单标预测产生分离热核](work/thermal/kernel.md)、[逐阶 Ward 减除](work/thermal/subtraction.md) | S3、T3 的格点界、T5 的流单标 | 可再共同抽列，免去预给分离核和流热双标预测 |
| T7 | [热对的小幂估计](work/thermal/pair.md)和[自由盒的一阶预测](work/thermal/collar.md) | T6、I8、删边和小接线估计 | 统一柱曲率及文中热尺度条件下，剩下各类单标的有限盒一阶预测 |
| T8 | [单胞热差与质量比较](work/thermal/cell.md) | T3 的尺度和预测、S1 的格点电荷 | 另需壳上复源热差检验，给质量量级与磁化率量级 |
| T9 | [热态平面小片与零动量原子](work/thermal/visibility.md) | M2、M4、平面预测 | 固定精度有限磁词逼近给 $a\gtrsim X_R/R$，可独立于 T8 使用 |
| T10 | [温度单位](work/thermal/unit.md)、[匹配报告的自由盒判据](work/thermal/report.md)与[自由盒单胞检验](work/thermal/island.md) | T7–T8、二荷幂降、自由盒反射 | 分开给定一阶检验与质量检验，所需定量比较尚未证明 |
| T11 | [低能带上的点流及真空能量测度](work/thermal/band.md) | I2 或 A2 的流板、M1，真空另可用 P5 | 全低能态与真空单腿的估计各用不同输入，适用实际热图 |
| T12 | [光滑流分块的热响应](work/thermal/partition.md)及[整空间的联合生成函数](work/thermal/background.md) | H1、T6–T7、T10 的温度单位 | 柱曲率和磁尺度条件，所有有界非正热剖面同列，保留全阶磁流接触。无需 H2，非退化仍待证 |
| T13 | [传入自由盒](work/thermal/reflection.md)、[热方向见证](work/thermal/witness.md)与[留缝正壁](work/thermal/pin.md) | T10、T12、删边与整壳预测 | 热预测达到包络比例时，分离热二点非零。传到磁场另需匹配检验 |
| T14 | [积分热对归纳](work/thermal/block.md)与[全部流接触](work/thermal/blend.md) | H1–H2、T10、T12 | 柱曲率与磁尺度条件下，允许热尺度上指数严格小于二，推广紧支和整空间热响应 |
| T15 | [两侧压强和曲率](work/thermal/pressure.md)、[前缀接线](work/thermal/prefix.md)与[磁流温窗](work/thermal/cold.md) | T14、H2 的接线、I15 的反射 | 两侧真实温度的自由态统一估计，降温侧容许自发磁化 |
| T16 | [局部增量](work/thermal/increment.md)、[体压强](work/thermal/bulk.md)与[零场磁化率](work/thermal/equation.md) | T14–T15、同向场 Ginibre | 升温且有柱界和热尺度。在同列减去一阶和单胞真空二次，磁增压可交换体积与格距极限 |
| T17 | [任意稀疏受控环带](work/thermal/annular.md) | T14–T15 | 有号整空间热表，远端的降温正部在所列环带内服从热尺度条件 |
| T18 | [实际背景再作热扰动](work/thermal/repeat.md)、[真温度热标](work/thermal/actual.md)和[正隙段整空间微分](work/thermal/smooth.md) | T14–T16、M16–M17 | 柱与热磁尺度条件下，升温的局部响应，整空间高阶另要正缩放质量 |
| T19 | [零散尺度热对](work/thermal/sparse.md)与[同列升温](work/thermal/sparse-flow.md) | A3、H5、T14、M17 | 只要临界柱曲率超过大门槛的下密度够小，可同取一份临界列及真实升温列，未证正剂量必给正隙 |
| T20 | [一枚方差检验](work/thermal/test.md)与[两块压强的热单位](work/thermal/dose.md) | M18、T14–T16 | 只加柱和热尺度界时质量函数仍紧，无须磁尺度。[温变导读](work/thermal/README.md)区分各档条件 |
| T21 | [整空间响应的四阶 Gevrey 界](work/thermal/gevrey.md) | T18、T20、格胞反射 | 在实际质量函数严格为正的开集内部，对齐次剂量的一切阶导数有界，未证解析性 |
| T22 | [格胞计数](work/thermal/count.md)与[质量增量](work/thermal/modulus.md) | M20、T18、T20 的热尺度、T14 的热对 | 只加柱与热尺度。每个有限剂量段有统一的 $u^{1/3}\log(e/u)$ 连续模 |
| T23 | [复温度的二次上界](work/thermal/screen.md)及[周期绕数与连续模](work/thermal/winding.md) | T22、M13、T18 | 正缩放质量区间，得到 $\sqrt u\log^{3/2}(e/u)$ 的一致模 |
| T24 | [重叠区域的无零盘](work/thermal/disk.md)、[统一导数界](work/thermal/order.md)和[正隙平方根模](work/thermal/root.md) | T21–T23、M13 | 正质量段得到 Gevrey $3/2$ 阶及无对数的质量连续模。测磁词另要磁尺度条件 |
| T25 | [相关长度换基温](work/thermal/length.md)与[全段正则性](work/thermal/regularity.md) | T24、T18、M17、T15–T16 | 只加柱和热尺度，全段 $m_R^{y/2}$ 一致 $1/2$-Hölder，$1<y<2$。压强斜率及局部响应按文中指数，测磁另加磁尺度 |
| T26 | [一荷实变分](work/thermal/bend.md)和[近 Lipschitz 模](work/thermal/almost.md) | T23–T25、M27 | 柱和热尺度条件。只需真空有隙的二阶差分上界，正质量段连续模 $u\log^2(e/u)$ |
| T27 | [全段质量幂的 Lipschitz 界及导数收敛](work/thermal/lipschitz.md) | T26、T25、M28 | T25 的假设下，$m_R^y$ 一致 Lipschitz，$m_R$ 在 $1\le p<y/(y-1)$ 的 $W^{1,p}$ 强收敛。正质量段容许斜率向下跳，不保证有正质量点 |
| T28 | [远热预测的平方积分](work/thermal/budget.md)、[真实比热](work/thermal/capacity.md)及[反向 Hölder](work/thermal/reverse.md) | T13–T16、T18、T25 | 统一柱和热尺度，无磁尺度与正隙要求。全紧剂量段 $P_R\to P$ 强收敛于某个 $p>1$ 的 $W^{2,p}$，保留单胞二次减除 |
| T29 | [热信号的同时存在](work/thermal/signal.md)和[全格距热律的压强放缩](work/thermal/scale.md) | T28、T12、T14、M17 | 远热核非零等价于 $P''(0)>0$，允许无穷。另有全格距临界热二点及升温压强时定出热幂和压强形式。热信号本身尚未推出正质量 |

## R 径向识别

| 编号 | 结果与推导 | 直接依赖 | 条件或范围 |
| --- | --- | --- | --- |
| R1 | [异色点裂的维二投影，单流接触及互离双流](work/radial/template.md) | 磁共形输入 M、径向谱带估计 | $1/2<\Delta<1$，电荷定标需 $B_J>0$。任意多模板另有谱条件 |
| R2 | [跨切面角得分检验 $B_J>0$](work/radial/score.md) | R1 | 有限报告表的增益条件，尚未在原格证明 |
| R3 | [楔形四分之一转动](work/radial/quarter.md)和[法向流的磁投影](work/radial/normal.md) | R1、三点解析与两点幂界如 I2–I4 | 再加磁对的角范数检验，给规范三点和法向二点下界 |
| R4 | [饱和时的全部互离槽识别](work/radial/equality.md) | R3、联合反射正与解析核 | 一处法向二点达到下界，强于只定电荷 |
| R5 | [特殊共形半群差分](work/radial/damping.md)和[截断荷交换子](work/radial/cutoff.md) | R3 的几何、磁共形表示 | 应力共形荷判据的辅助估计 |
| R6 | [从磁应力识别原格流](work/radial/stress.md)及[纯磁板输入](work/radial/implementation.md) | R1、I6、R5 | 需磁应力和能量正则性，未以内部流替代应力 |
| R7 | [径向局部制备](work/radial/packet.md)、[传递到磁词](work/radial/transport.md)与[空间截断荷](work/radial/charge.md) | R5–R6 的共形方法、I2–I7 的局域输入、磁应力四点量 | 在磁场空间作应力对易，不以已有应力板界为前提 |
| R8 | [从磁应力识别原格流的全部分离磁词](work/radial/weak.md)与[复返列版本](work/radial/return.md) | R7、I2 或 A3、同列磁共形与 $B>0$ | $1/2<\Delta<1$，有维二初级和法向二点下界，未断言磁投影饱和 |
| R9 | [磁双锥代数中的从属](work/radial/algebra.md) | R8、I9 | 纯磁场内压缩的流，不用双锥 Haag 对偶 |
| R10 | [磁投影下的整条质量轴](work/radial/spectrum.md) | R3 的三点和反射正性、B2 质量表示，或 R8 | 同列共形磁模板下谱测度支配常数乘 Lebesgue 测度。再用 D4 比较要求实际规范流隙乘长度趋零 |
| R11 | [孤立尺度上的初级单流](work/radial/single.md) | I12、R8 的径向方法 | M、应力四点正和固定同色磁对的有限能值条件，详见文内假设 |
| R12 | [双锥实现旋转的真空代价](work/radial/collar.md) | 磁共形输入 M，构造上界另用 I9 或 I12–I13 | 下界只需 M。柱条件或复返下上下同阶，未假设磁应力 |
| R13 | [磁对 Casimir 的零投影](work/radial/casimir.md)和[质量乘子](work/radial/weight.md) | R1 的磁模板、I9 或 I13、R10 谱法 | 另需投影后的内外荷关系，根 Casimir 指数矩是未证的充分条件 |
| R14 | [用实际磁双锥作 Casimir 有限带检验](work/radial/wave.md) | R12–R13 | 去掉根 Casimir 全谱尾条件，保留文中的带内检验 |
| R15 | [温度短距误差与总谱重](work/radial/thermal.md)、[频率和算子](work/radial/contrast.md)及[只比较流差](work/radial/matching.md) | T14–T15、R8、B4、P5 的谱比较 | 真实升温可去全局温表截断。正距热差匹配时，临界谱下达零与热正隙已经限制规范参数 |
| R16 | [热态纯磁生成](work/radial/purity.md)与[磁双锥](work/radial/continuation.md) | R15、I14、临界维二磁代表及投影取等 | 在这些临界输入及热尺度假设下，对升温后互离多流不必逐温度另验投影取等 |
| R17 | [热磁向量和剩余总谱重](work/radial/lift.md) | R15、R16 的磁包方法 | 无须取等。起点为给定的临界维二磁初级。一般未证迁移向量自身守恒 |
| R18 | [热标能带](work/radial/probe.md)、[磁空间的热标量](work/radial/scalar.md)及[两流响应系数](work/radial/coefficient.md) | T14、R8、R15，热态磁阈值另由 R16、M16 | 磁共形和应力见证下的单热标识别。两流处方另须临界饱和，未自动给非零系数 |
| R19 | [有限初级制备](work/radial/finite.md)、[热磁见证到热流](work/radial/strict.md)与[一阶消失的刚性](work/radial/rigidity.md) | R18、T14、M16 | 一类二点的一阶热标全消失会冻结该类的热响应。可见热磁到每个有旋流的严格关系另要磁共形、应力与取等 |
| R20 | [各剂量的严格热响应](work/radial/monotonicity.md) | R19、T18 | 分磁与流两类，各须任一温变见证。任意有限剂量段上有相应严格下界 |
| R21 | [椭球坐标及一次抵消](work/radial/ellipse.md)与[远磁腿及二次抵消](work/radial/far.md) | R13 的谱法、I6、H7、磁共形及单磁楔局域化 | 一致正弦模条件。原单流的远磁腿有球对称首项。另加正 Casimir 参数的所述系数至多变号一次即可得电流初级见证 |
| R22 | [自旋分离](work/radial/harmonic.md)、[后裔权](work/radial/descendant.md)、[平均谱下界](work/radial/average.md)和[有限区间](work/radial/interval.md) | R21、B2、H7、共同磁对空间 | 磁共形与正弦模条件，无应力。$\Delta<3/4$ 有后裔和的统一常数，$\Delta<1$ 仍可用足够长的质量比区间 |
| R23 | [余弦展开](work/radial/cylinder.md)、[高自旋数列](work/radial/ladder.md)与[不同维数计数](work/radial/density.md) | R21–R22 | 磁共形与正弦模条件，$1/2<\Delta<1$。双腿反对称通道若满足文中计数条件，则 $B_J>0$，伸缩平均的两腿三点为规范形状 |
| R24 | [球面保持群](work/radial/orbit.md)、[球平均虚平移](work/radial/angular.md)、[全自旋系数](work/radial/helicity.md)与[取等选列](work/radial/attain.md) | R21–R23、R1 | M 与 (S)，系数绝对可和用 $\Delta<3/4$。对数平均达到磁模板常数时才由此选出完整的原流 |
| R25 | [四次角差](work/radial/gap.md)及[偶自旋整列原子](work/radial/tower.md) | 非高斯磁共形列、相邻荷曲率与 $B_J>0$，可用 R23 | 无须柱界。任一荷曲率为零，迫使中性对称双腿对每个偶自旋 $l\ge2$ 有维数 $l+2$ 的可见初级。未排除整列 |
| R26 | [紧化圆柱的 Casimir 传播](work/radial/compact.md)与[线段内的零层识别](work/radial/segment.md) | R1、R3、R13、R23 的余弦计数法、I9 或 I12 | 同列 M，$1/2<\Delta<1$，反对称双腿可见的正根 Casimir 谱满足文中计数条件。得 $B_J>0$，原流零层投影等于磁模板，$d\rho(M)\ge dM/(16\pi B_J)$ |
| R27 | [等时双腿交换子](work/radial/geodesic.md)、[线段多项式](work/radial/polynomial.md)和[原键的整个双磁腿投影](work/radial/raw.md) | R26、R13、R22、R24 的初级谱计算 | 同 R26，未作伸缩平均即有 $P_2k^\mu(f)\Omega=P_0k^\mu(f)\Omega$，识别全部互离一流两磁三点。计数条件未证，未推广至任意磁词或多流 |
| R28 | [荷曲率取等的中性奇自旋谱条件](work/radial/resonance.md) | R25、R13、R22、中性标量谱与相邻荷比较 | 非高斯共形磁列，$1<q=2h<2$ 且 $B_J>0$。取等迫使同一 $\beta$ 配出四层初级谱，$q\le3/2$ 时中性奇层必有维数 $2\beta+1$ 的自旋一。闭谱升级为原子另有条件 |
| R29 | [任一整数荷底层的双腿检验](work/radial/charged.md) | R26–R27、R1、磁谱底单重及四同簇 | 同一共形列上，若荷 $k>0$ 谱底有原子，其维二自旋一方向为基本方向的 $k$ 倍。另可改用这对荷的根 Casimir 计数 |
| R30 | [热磁向量的纵谱及面积项](work/radial/longitudinal.md)与[升温后的纯磁局域场](work/radial/field.md) | R17、R15、R16 的磁包、T14、T18、T7 | 同列 M、柱界及热磁尺度，给定临界维二内部行列式型极向量初级。有限升温后有局域厄米 Wightman 场，纵谱一阶矩有限且决定总荷面积项。无需原流或热标投影取等，守恒另计 |
| R31 | [临界热标的中性通量](work/radial/neutral.md)及[热磁向量的真空守恒](work/radial/heated.md) | R17、R30 的纵谱、T18、T7，充分条件另用 R18–R19、R29 | R30 加临界单镜条件，得纵谱和面积项为零。磁应力四点 $B>0$ 及临界热标磁投影取等足够，无须原流磁投影取等 |
| R32 | [热磁流的 Ward 恒等式、内部荷和可见阈值](work/radial/ward.md) | R30–R31、R1、I6、T6、T18、M14、M4 | R31 下共同光滑能量域守恒，单流允许重叠磁窗。$c(V)\ne0$ 时 $m_W=m_{W^0}=2M_\Phi$，$M_\Phi$ 是实际热磁场的可见谱底，未识别为原格缩放质量 |
| R33 | [空间积分与强局域性](work/radial/linear.md)和[热磁向量的散度](work/radial/defect.md) | R17–R18、R30、R31 的单镜条件、R32 | 在 R17 的维二向量存在条件下，热磁向量本质自伴且强局域。带局部散度场的 Ward 公式保留磁接触，单镜条件成立后为局域守恒荷。无需原流磁投影取等 |
| R34 | [临界热标的一次反射通量检验](work/radial/marker.md) | R30、R18 的共同热标、R33、R31–R32 的通量方法 | 对任一固定 $u>2r>0$，临界磁初级在热标外的环带通量与热标乘积的反射平方为零，等价于 R31 的单镜条件。无须热标或原流投影取等，未证该读数为零 |
| R35 | [临界余谱的高质量对数平均](work/radial/annulus.md) | R34、R30、R32–R33、R22 的谱积分、H2、T7 | 同 R34，$\sigma$ 为 $j-V$ 的质量谱。若 $\liminf_{U\to\infty}(\log U)^{-1}\int_{[1,U]}M^{-1}d\sigma=0$，则 $c(V)=1$ 且 R34 的通量为零。沿原列升温即有单位荷，无须余谱全零 |
| R36 | [双尺度温窗](work/radial/partition.md)与[当温热标的小通量](work/radial/balance.md) | R30、T18、T7、R31 的局部改温、R18、R33 | 同 R30，每方向升温剂量趋于 $t>0$。在分离两球的磁词配对中，热磁流散度为当温热标小通量极限的 $3t$ 倍。此温度守恒等价于这些极限全零，未反推 R34 |
| R37 | [临界余谱控制两种质量与投影取等](work/radial/residual.md) | R17、M4、M16–M17、R16，取等另用 R8、R18–R19、R35 与三次接线排除 | 同 R17，$j-V$ 的总谱重 $S<\infty$ 时对任意 $\delta>0$ 有 $\mathfrak m(t)\le M_\Phi(t)\le(1+\delta)\mathfrak m(t)+C_\delta S$。全格距共形、应力见证及匹配单环等额外条件下，另有热标或原流投影取等的充分判据 |
| R38 | [同列点插入空间的应力能量与有限环压强](work/radial/pressure.md) | R1 的 M、标准磁应力、通量分级与自由端点方程 | $1/2<\Delta<1$，磁应力四点 $B>0$ 且临界柱界成立。排除能量 $1/2$ 的标量及能量一的自旋 $1/2$ 初级。零能量与几何场的互离核因式分解，另加带内洞的正场压强检验则只余常数 |
| R39 | [原键流在应力伸缩下的两种能量](work/radial/extension.md) | R38、H2、R18 的点板、R33、R10 | 同 R38 的基础条件。$j=J+R$，$J=Dj/2$ 是非零维二共形极向量初级，$R$ 有零伸缩能量，两者均守恒。加 R38 的压强检验可得 $R=0$，仍未给原流磁投影取等 |
| R40 | [由两枚几何流制备标准应力](work/radial/joint.md) | R38–R39、R19 的双腿投影、薄环计数与应力唯一性 | 磁场与 $J$ 共同生成的径向空间中 $P_{JJ}T=T$，制备保留原格一阶壳预测。$J$ 的互离四点不全是高斯配对，$R=0$ 时可直接改用原键流 |
| R41 | [一枚热标与零伸缩能量流的混合项](work/radial/crossed.md) | R39–R40、R18、R3、H2、I9 | 同 R39 加热标共同实现及 $d_0<2$。一枚热标、一枚 $R$ 与任意互离 $\Phi,J$ 词的核为零。一次热标对几何词的投影由维数 $1<d\le d_0$ 的有限个标量初级实现，仍可有不可见部分 |
| R42 | [热磁见证到实际原流的严格响应](work/radial/common.md) | R38–R41、R18–R20、T14 | 同列 M、$B>0$、柱及热磁尺度界。$DY\ne0$ 等价于互离一热两磁非零，推出一热两原流非零及全紧剂量段的严格性，无须原流或热标磁投影取等 |
| R43 | [固定精度的单盒磁分箱](work/radial/precision.md) | R1 的 M、磁径向能级计数、单镜传递、H2、R3、I9 | 磁共形子列及柱界，不预设应力。每个固定物理小尺度通过指定同一精度检验，预测次数不超过二的点读数即在纯磁空间实现。只检验行列式极向量第一分量也足以识别原流、得 $B_J>0$ 及磁投影取等 |
| R44 | [荷一光锥的混合四点](work/radial/light.md)与[解析条带传递热见证](work/radial/strip.md) | R1、R19–R20、R40 的径向制备、R3、R18，充分条件可用 R43 | 不预设应力。指定两种可见初级的四点不能全因式分解。温变共同列上原流磁压缩为维二极向量初级，原流或热标至少一者投影取等，则一热两磁非零推出一热两原流非零 |
| R45 | [仅恢复原流时的三种热信号](work/radial/screen.md) | R44、R19–R20、T29、R38 的正场屏蔽方法、R16 | 磁共形、柱界及热磁尺度，原流为磁初级且投影取等。$Y\ne0$、一热两磁非零和一热两流非零等价，无须热标投影取等或应力见证。未证每个正剂量开隙 |
| R46 | [一次有限环正场压强的小量门槛](work/radial/gate.md) | R1 的 M、R38 的正场屏蔽方法、单镜传递，原流应用另用 R39–R42 | 磁共形子列和柱界。固定预测次数上限，各固定小物理尺度有一剂量通过同一正门槛即可排除满足成对因式分解的磁不可见点。加 $B>0$ 且取次数二，可得原流为几何初级，未得磁投影取等 |
| R47 | [只用两流两磁四点的共形检验](work/radial/four.md) | R19–R20、单流 Ward、R3、R10、R18 的差商、R40 的径向方法、R44 的条带法 | 温变共同列，临界互离两流两磁核按维二极向量和 $1/2\le\Delta<1$ 标量共形变换，即由热磁见证得到一热两原流非零和全剂量严格性。无须高阶纯磁共形、应力或投影取等 |
| R48 | [点单极和带荷词的精确色散下沿](work/radial/pole.md) | L93、L82、L88、两斜镜与保留第三动量的复快度 | 齐次 GG 连续可微点或所选单侧律。每份文中局部词制备或单极点腿删去零能原子后，任一质量 Borel 窗的非空谱支撑由完整相对论质量壳组成，包括无质量情形。未要求壳权旋转不变 |
| R49 | [逐质量的动量密度与旋转判据](work/radial/helmholtz.md) | R48、L88、L93、L82 | 同 R48。几乎每个质量上的条件动量测度与壳测度等价，谱重数几乎处处只依赖质量。非零荷单极分离二点全旋转等价于其未加权谱对每个正整数 $K$ 有 $\liminf_{L\to\infty}L^{-9}\nu\{m\le K,E\le L\}=0$ |

## G 规范场与响应

| 编号 | 结果与推导 | 直接依赖 | 条件或范围 |
| --- | --- | --- | --- |
| G1 | [GG 面心换算、全阶界、连续守恒与旧版范围](work/gauge/source.md) | 偶环面闭性、高斯支配、反射正性 | 每层先热力学再去格距，$J=(e/2\pi)*F$，$F$ 为动能归一化 |
| G2 | [在统一估计处一次选择反项与见证](work/gauge/family.md) | G1、固定版 UniformNGx 等中间结果 | 深 Higgs 窗，按所选反项的任意可容许层族。组合结论并非原 Lean 主声明 |
| G3 | [时间切片、线性谱率双边界和分离四点](work/gauge/slice.md) | G2 | 有限套法向流测试，有一组截断四点严格正 |
| G4 | [有隙磁通的低动量界、解析性与轴向谱](work/gauge/momentum.md) | G1、线性谱隙如 G2 | 不用一般旋转，方差另有 $2(e/2\pi M)^2\Vert\operatorname{curl}h\Vert_2^2$ 上界 |
| G5 | [从分离流矩恢复全接触](work/gauge/contact.md) | 守恒、振荡界及反射 | 两侧满足所列矩界，纯流或已消去带源右端的差核 |
| G6 | [粗面高斯比较](work/gauge/coarse.md)与[二次响应严格正](work/gauge/axis.md) | G1、G2、G4、末层气体界 | 固定 $\kappa,\delta_0$ 后足够弱耦合，独立于面对角路线 |
| G7 | [驻点二次型](work/gauge/hessian.md)、[粗采样唯一性](work/gauge/sampling.md)及[弱耦合极限](work/gauge/weak.md) | G6、G1、坐标反射 | 先去格距，再 $e\to0$，$2\pi J/e$ 给质量一的 Proca 场强对偶 |
| G8 | [带磁荷的双副本与四阶正性](work/gauge/duplicate.md) | L2 的模型、G1，任意非梯度窗严格性另用 G2、D3 | 先固定格点的 Gram 核，后作连续推论 |
| G9 | [末层四阶误差](work/gauge/expansion.md)与[径向交换公式](work/gauge/classical.md) | G2、G6–G7 的粗面和驻点计算、GG 末层局部权输入 | 所选反项的弱电荷窗，粗格四面直径至多 $\ell^2/100$。新增的统一估计 |
| G10 | [弱耦合的长波四阶系数](work/gauge/coefficient.md)与[全动量误差控制](work/gauge/harmonic.md) | G9、G8、P4、D3 | 固定 $\kappa,d$，$a_4/(e/(2\pi))^4\sim3e^2/(2\kappa)$。联合长波极限取 $L/(1+\ell)\to\infty$ |
| G11 | [二流态逼近径向质量](work/gauge/radial.md) | G7、G9、D4 | $d$ 取文中更小范围，$\ell\to\infty$。逼近 $\sqrt{8\kappa}$，未证明粒子原子或谱底相等 |
| G12 | [径向色散附近的二流谱权](work/gauge/residue.md)及[单流谱集中](work/gauge/vector.md) | G9、G11、D4 | 两个固定时间差给 Proca 协方差一致 $O(e^2)$ 误差。二流结论要求粗格距更小 |
| G13 | [阈上密度下界](work/gauge/branch.md)与[一流和三流的混合转移](work/gauge/transfer.md) | G9 的六阶余项、G12 | 矢量加径向质量以上的小窗，弱耦合取极限后的测度下界，未认定固定电荷谱型 |
| G14 | [粗标签变分](work/gauge/label.md)、[二阶修正](work/gauge/self.md)、[两条传播线](work/gauge/dispersion.md)、[低能谱](work/gauge/density.md)及[同族截短](work/gauge/restriction.md) | G9、G12、D4、末层谱估计 | 同一族的弱耦合列，$(M-1)^2 d\rho/e^2$ 在有限质量区间的极限及阈下误差。原谱未缩放时的粒子问题另计 |
| G15 | [Cartesian 变换](work/gauge/cartesian.md)与[全动量首项](work/gauge/stieltjes.md) | G14、D12、G12 | 用实测二次系数定标，$e\to0$ 一致控制 Stieltjes 余项 |
| G16 | [经典背景](work/gauge/background.md)、[行列式有限部](work/gauge/trace.md)与[响应位移](work/gauge/shift.md) | D13、G15、D9 的精确消元 | 同一中心反项下二次响应的弱电荷修正。有限部按原选数 |
| G17 | [四阶上界](work/gauge/envelope.md)与[任意源](work/gauge/generator.md) | G9、G12、G14 | 固定有限组 Schwartz 复源的生成函数，四次以上的剩余为电荷平方的小量 |
| G18 | [截肢后三四点首项](work/gauge/amputation.md)与[整段交换式](work/diagonal/exchange.md) | G17、D16、G16 的参数差，整段另需 D18 | 弱耦合下四点首项在连续测试取等。对标量槽可用二阶单位球 |
| G19 | [给定模长的响应](work/gauge/conditional.md)和[运动长度四点](work/gauge/uniform.md) | G18、D18 | 局部小质量源、弱耦合与长波无相对速度条件的首项 |
| G20 | [长波二至二十点](work/gauge/series.md) | G9、G12、D18、末层精度 | 先长波后弱电荷的树系数。六二比四四趋十，仅到所列阶 |
| G21 | [任意逐点质量的磁通序](work/gauge/order.md) | G19 的双副本、D20、G1 | 原格方差和实矩母单调，移动尺度的夹逼以及无隙边缘的必要界。未指定窗外唯一聚点 |
| G22 | [环面形状比较](work/gauge/comparison.md)及[未设隙的谱](work/gauge/spectrum.md) | G21、D4、L2 | 每个固定格距至多可数的例外质量。按文中量词取共同旋转及反射正的磁通聚点 |
| G23 | [零质量磁通的极限](work/gauge/maxwell.md) | G22、G1 | 长波中心极限定标仅得 Maxwell 方差混合，遍历时混合退化。未必在临界流的维二单位下有界 |
| G24 | [固定格距的 Coulomb 响应判据](work/gauge/coulomb.md) | G21、D20、L2 | 以横向方差的一致正下界为准，高质量充分条件与有隙窗分开 |
| G25 | [短程桥](work/gauge/bridge.md)、[占时](work/gauge/occupation.md)、[符号链](work/gauge/chain.md)和[余项幂界](work/gauge/rate.md) | G24、D9、D20 | 改善 Coulomb 响应的质量门槛至 $O((e^2/\epsilon)g^{1/120})$ 余量，上界仍发散 |
| G26 | [联合层律](work/gauge/layer.md) | G22、G21 | 每层除可数质量外径向与紧链角局部极限唯一。充分小格点电荷另含整数面 |
| G27 | [早停的压强上界](work/gauge/pressure.md)和[全实质量的联合热场](work/gauge/thermal.md) | G21–G22、D12–D14、D18–D19 | 指定 GG 中心及电荷下，全实质量的真实热场与磁通有共同联合聚点、局部指数矩和紧支质量改权。窗外未证有隙或唯一 |
| G28 | [局部改权耗尽](work/gauge/exhaustion.md) | G27 | 每个给定基线上的单调极限可复合，保留反射正性。未认同为每个目标质量的齐次周期构造 |
| G29 | [活动区二次型](work/gauge/coercivity.md)及[全实轴二次压强](work/gauge/quadratic.md) | G27、D13–D14、D18 | 指定中心。$t=0$ 的热场对平方可和窗次高斯，一般质量另按压强切线分档 |
| G30 | [跨层提升](work/gauge/lifting.md)、[内盒](work/gauge/interior.md)、[边带](work/gauge/boundary.md)和[两种改温次序](work/gauge/limit.md) | G28–G29、D23–D24、G26 | 全部实质量的耗尽压强等于齐次压强差，压强可微点给热场完整边缘的唯一性 |
| G31 | [有隙回归](work/gauge/return.md)、[异质量正核](work/gauge/pair.md)及[全轴联合唯一性](work/gauge/unique.md) | G30、G28、D23、G21 | 指定 GG 处方。压强可微点的全部周期近似和改权耗尽给同一份热场磁通联合律。折点的左右联合律唯一，未排除其它均值 |
| G32 | [逐窗斜率下界与压强强凸](work/current/strict.md) | G31、G22、D20、G27 | 任意紧质量段上的全部周期聚点。每个横向非零的固定窗，二点和实特征各有严格的增量下界。未给电荷或观察尺度一致的常数 |
| G33 | [联合遍历](work/gauge/ergodic.md)、[标量无接触](work/gauge/atom.md)和[全轴的局部中性场](work/gauge/local.md) | G31–G32、G29、D15、G18 | 含可微点及两侧真空，未加质量隙。热场无接触及所有有旋窗的磁通严格四阶也适用于折点中间周期聚点 |
| G34 | [软钉格林核](work/gauge/green.md)、[内盒条件高斯](work/gauge/cavity.md)、[细层误差](work/gauge/increment.md)与[短距热场极限](work/gauge/wick.md) | D9、D12、D23–D24、G27、G29–G31、G33 | 固定 GG 参数、任一实质量及周期候选。热场缩放趋向自由复标量的 Wick 平方，与 Maxwell 短距场及原背景独立 |
| G35 | [短距热核、谱重与质量差](work/gauge/short.md) | G34、G33、D3 | 可微点及两侧真空，$\widehat C_T(p)\sim e^2/(2\lVert p\rVert)$，$\sigma_T([0,L])\sim e^2 L/\pi$。热协方差的质量差另有幂次改进 |
| G36 | [一个单位热盒与逐动量严格响应](work/current/response.md) | G22、G27、G31–G32 | 固定处方。在几乎每个正动量平方上，质量导数几乎处处严格为正，逆函数绝对连续。对所有质量区间共用至多可数个可能平台动量。未读零动量 |
| G37 | [层间自由投影](work/gauge/transport.md)、[真实局部一步](work/gauge/step.md)、[质量差的常量项](work/gauge/reduction.md)及[热均值](work/gauge/mean.md) | G34、G30、D12–D13、D23–D24、G27 | 同层比较两质量，先送体积、再去格距、最后缩短物理长度。固定阶相位不变的局部粗标量多项式差首项由热场均值差决定 |
| G38 | [粗键角二次变化](work/gauge/probe.md)、[两个高斯系数](work/gauge/vertex.md)与[高动量磁通](work/gauge/ultraviolet.md) | G37、D32、D12、G22、G31，物质流另用 D11 | 固定 GG 处方，可微点及单侧真空，实质量紧段上一致。$1-f_t(p^2)\sim e^2/(16p)$，$p^2\Delta f(p^2)\to-e\Delta q$。若有折点，两侧磁通二点必不同 |
| G39 | [短距二点、磁通谱尾与质量差的谱和](work/gauge/polarization.md) | G38、G22、D11 | 同 G38，动能单位下 $\rho_t([L,\infty))\sim e^2/(8\pi L)$。物质流质量测度为 $M^2d\rho_t/e^2$。质量差的二次矩极限只用指定平滑截断 |
| G40 | [高层锐窗](work/gauge/window.md)、[物质流逐阶导数](work/gauge/jet.md)与[自由复标量行列式](work/gauge/determinant.md) | G38、G37、D11、D24、D32、G34 | 每个固定阶可另选辅助窗，原反项不变。先取连续律，再沿层尺度缩短有限支粗键生成的联络，矩由正则化行列式在零点的导数给出 |
| G41 | [联络逐层分解](work/gauge/refinement.md)与[物质流的短距极限律](work/gauge/connection.md) | G40、G38、D11 | 同 G38，任意有限组实 Schwartz 联络 $b_r=r^{-1}b(\cdot/r)$，$r\downarrow0$。净物质流 $K$ 的联合律及各阶矩趋于一份无质量自由复标量的联络响应，方差为 $\lVert P_T b\rVert_{\dot H^{1/2}}^2/16$ |
| G42 | [联络的闭回路与概率尾](work/gauge/circuit.md)和[布朗回路公式](work/gauge/loop.md) | G41、L44、I30 的比较 | 任意有旋 Schwartz 联络，短距物质流的尾为指数阶，与 XY 真空实净流的三半次尾不同 |
| G43 | [细管探针的单极相对振幅](work/gauge/string.md) | G42、L44–L45 | 先缩短联络观察尺度，再送管径为零，最后把反荷送远。读取中性单极的相对振幅及混合物质流，未控制同一条固定物理分离列的开放点荷 |
| G44 | [整条正半轴的真实粗标量与块平方界](work/guard/half.md) | G8、D7、D24、G30–G31、G34 | 固定 GG，站点物理质量平移有共同下界即可，无上界。多项式大物理盒内的全部高层守卫成立，失败概率小于任意幂 |
| G45 | [大正质量下的粗标量强凸性](work/convex/action.md) | D13、D19、G29、G34、G40 的改窗、逐层余项衰减 | $t=2B e^2/a_h$，先定任意充分大 $B$。在小角规范和块平方界下，未移除作用有 $B g_h^2$ 量级的标量强凸性，允许块软惩罚 |
| G46 | [积分标量后的角响应](work/current/shield.md)及[磁通有限层下界](work/current/heavy.md) | G44–G45、G30、G37–G38、D12、D23、G40 的改窗 | G45 选数，保留真实测度。复指数权与消梯度把长波角响应的方差损失控制至 $C/B+o(1)$，允许观察长度按任意预定幂增大 |
| G47 | [大正质量连续极限的 Maxwell 律](work/current/photon.md) | G46、G21–G22、G31、D11 | 固定 $e$，每个实 $t$ 先取周期连续聚点再令 $t\to+\infty$。$0<L\le t^D$ 的三半次定标给横向白噪声。单侧真空的单流谱底小于任意逆幂。固定质量的加强见 G54 |
| G48 | [同一份布朗回路](work/gauge/soup.md)、[保留热槽](work/gauge/retain.md)、[带钉标量](work/gauge/pin.md)和[热场与物质流的联合短距律](work/gauge/joint.md) | G34、G37–G42、D32、G5 的接触恢复 | 同 G41，实质量紧段、任意有限组窗含重叠。热场和物质流趋于同一 Poisson 回路集的补偿占时和有向积分，含各阶矩。未把物质流与磁通置于同一正概率空间 |
| G49 | [单极背景的热场和单点系数](work/gauge/monopole.md) | G48、G43、G39、L44–L45 | 互异整荷可非中性，按短距、细管、送远补偿荷的顺序取相对插入。单荷 $d\ne0$ 的热场为磁联络下的 Wick 平方加均值 $-\mathfrak a_d/(2\pi\lvert z\rvert)$，$\mathfrak a_d>0$。未得固定物理间隔的局域磁荷 |
| G50 | [多盒同时失效](work/guard/sparse.md)与[带孔正活动积分](work/guard/hole.md) | D24、G44–G46、G34、G40 的改窗、GG 的结构和活动积分 | G45 选数，按实际失败种子在任意大容许环面作精确非负分解。外部保留处可读真面差额，其余仅留活动积分、标量圆盘和逐面光滑乘子，指定坏盒有联合超多项式上界 |
| G51 | [活动塔的逐层正积分](work/gauge/tower.md)及[真实活动积分的局部导数](work/gauge/smooth.md) | G40 的改窗、G45、G34、GG 的局部解和系统估计 | 固定质量紧段或 G45 选数。在可容许小场中距移除区足够远的站上，负对数与折叠作用之差有任意幂小的一二阶导数，二阶另有粗格距离指数尾。逐坐标，无体积因子 |
| G52 | [局部曲率强凸](work/convex/curvature.md)、[折叠角响应](work/convex/response.md)及[孔相位和真实导数](work/convex/phase.md) | G45–G46、G38、G50–G51 | G45 选数。仅需局部小面及面块均方。固定孔相位时二阶响应有指数尾与加权二次差界，按团积分相位后对各孔常值的梯度满足 Ward，另留相位协方差 |
| G53 | [逐个消去稀疏孔相位](work/current/mixing.md)与[在孔附近压平梯度](work/current/mask.md) | 纯有限格递推和几何，应用用 G44、G46、G50、G52 | 给定孔时相位影响可任意大。按无重复路径计数后，角导数的相位协方差有平均指数界。压平取势后外差分仍保留长波因子 |
| G54 | [任意长波的磁通方差下界](work/current/patch.md)及[固定物理质量半轴上的 Coulomb 响应](work/current/coulomb.md) | G50–G53、G46–G47、G21–G23、G31–G32、D11、D20–D21 | 原 GG 固定小电荷，先热力学再去格距。充分大且有限的质量平方平移 $t$，两份单侧真空均有 $0<w_t=\rho_t(\{0\})<1$，$w_t\to1$。全部周期聚点有横向方差下界。临界非零流二点只能在两个有限边界之间，未证两者相等 |
| G55 | [时间与空间的旋转排除长波方差混合](work/current/boost.md) | G23、G31、G33、D3–D4 的实时间重构，非退化性用 G54 | 任意单侧真空，$L^{-3/2}Y(h(\cdot/L))$ 全律趋于 $\sqrt{w_t}\,W(P_T h)$。无须正质量隙。允许质量与尺度联动，只需重标二点型逐窗趋于同一常数倍的横向投影 |
| G56 | [带孔标量逆算子的平方](work/convex/inverse.md)与[大质量的 Maxwell 亏损上界](work/convex/trace.md) | G44、G50–G54、D23 的核逼近 | G54 参数，$t$ 充分大时 $1-w_{t-}\le C e^2/\sqrt t$，故每份周期候选都有同阶横向方差亏损上界。首项见 G67 |
| G57 | [条件标量协方差](work/gauge/massive.md)及[热均值和压强的首项](work/gauge/asymptotic.md) | G30–G31、G34、G44–G46、D23、D24 | 固定处方，$t\to+\infty$。全部周期候选热均值密度为 $-e\sqrt t/(2\pi)+o(\sqrt t)$，共同压强为 $t^{3/2}/(6\pi)+o(t^{3/2})$ |
| G58 | [有质量的联合短距律](work/gauge/crossover.md)和[磁通修正及移动质量谱](work/gauge/screening.md) | G48、G57、G21–G22、G31、D11、G39 | $r\downarrow0$，$r\sqrt t\to m$ 有限，热场与物质流共用质量 $m$ 的布朗回路律。$(\sqrt t/e^2)\rho_t(\sqrt t\,dz)$ 在严格正半轴有密度极限 $(1-4/z^2)_+/(8\pi z^2)$，故 $\liminf(\sqrt t/e^2)(1-w_t)\ge1/(24\pi)$，正质量谱在零附近的加强见 G67 |
| G59 | [任意格点电荷的实面提升与单侧混合](work/current/layer.md) | G26 的紧角模长部分、G21、G31 的正核、G33 的不变权重、D11、L39 的谱锥、任意块最大相关界 | 每个固定格距，任意 $g>0$、严格正四次系数。除至多可数质量外全部角与分支有周期局部总变差极限。可微点及单侧端点的模长实面联合律唯一、混合且有尺度一致的块相关界 |
| G60 | [零动量乘子与全频下界](work/current/zone.md) | G59、L39 的反射序、D3、G22–G23、G44 | 固定层单侧真空有确定 Maxwell 长波律，方差为 $U$ 乘横向投影。全频下界 $W$ 满足 $cU\le W\le U$，若 $g^2\mathbb E\rho_0^2\to0$ 则 $W-U\to0$ |
| G61 | [固定层全频响应阈值的有限物理质量上界](work/current/floor.md) | G59–G60、G54、G56、G24、G31、D21 | GG 同一冻结中心。$t_{{\rm C},N}$ 一致有界，固定大 $t$ 有 $1-Ce^2/\sqrt t\le\liminf_N w_N(t)\le\limsup_N w_N(t)\le w_{t+}<1$。未交换长波与连续极限 |
| G62 | [由模长与实面恢复全部开角字符](work/current/fiber.md) | G59、L2 的角系数 | 固定格距，任意 $g>0$。全部单侧端点和每个压强可微点有完整局部总变差极限及混合。通过对有限键平移取 Fourier 系数，反演联合概率律 |
| G63 | [长柱的可逆链](work/guard/chain.md)与[只需有限横向系数的中心极限](work/guard/normal.md) | G22、G8、G26、G31、G33、长柱形状比较与块最大相关界 | 任一连续单侧真空有 $\chi<\infty$ 即得 $L^{-1/2}J(h(\cdot/L))\Rightarrow\sqrt\chi\,W(\operatorname{curl}h)$，含联合二阶矩。无需谱隙，允许从左趋近有限系数端 |
| G64 | [非齐次正质量表的局部短距律](work/gauge/profile.md) | G48、G57–G58、G21 | $t=r^{-2}v_r$，重标坐标上 $0\le v_r\le C$ 且局部一阶范数趋于 $v$。热场和物质流有共同回路律，强度乘 $e^{-O_v/2}$。含总表可降至零的紧支改权 |
| G65 | [正频率与长波的比较](work/convex/twist.md)、[软钉核](work/convex/wave.md)及[真实变分试探](work/convex/trial.md) | G51–G54、G56–G58 | G54 选数。用三维逆算子迹控制正频率向零外推的二次差，以单盒线性试探给局部角响应的首项上界 |
| G66 | [局部低频观测](work/gauge/auxiliary.md)、[积分标量的角导数](work/gauge/score.md)、[撤去观测](work/gauge/observation.md)及[局部响应与真实磁通](work/gauge/defect.md) | G51–G54、G56–G58、G65 的正频率记号 | G54 选数。局部测试的非 Maxwell 角 Hessian 有重标上界，由有质量极化和 $O(1/B)$ 误差给出，供 G67 的替代证明使用 |
| G67 | [大正质量下 Maxwell 零原子首项](work/convex/residue.md) | G54、G56–G58、G65，替代路线可用 G66 | 两份单侧真空均有 $1-w_t\sim e^2/(24\pi\sqrt t)$，正质量谱乘 $\sqrt t/e^2$ 按 $M/\sqrt t$ 推前后在闭半轴弱收敛，乘子首项全频一致。未证明固定质量下有严格的正质量谱下界 |
| G68 | [长波角响应的绝对误差](work/convex/packet.md)、[全长度生成泛函](work/gauge/law.md)与[平方可积窗的指数矩](work/gauge/square.md) | G67、G58、G52–G54、G47、G56、G66、D11 | 固定 GG，先取各 $t$ 的连续律再令 $t\to+\infty$。有限组 Schwartz 窗共同伸缩时，磁通与互补物质场各自生成泛函的高斯首项误差为 $o(\min(e^2/\sqrt t,e^2L))$，全长度一致。$L^2$ 紧集改用 $o(e^2/\sqrt t)$ |
| G69 | [带外权的局部试探](work/gauge/field.md)和[频带角响应上界](work/gauge/band.md) | G68 的平移平均、G52–G53、G56–G58、G65、带权短盒试探 | 外权 $0\le P\le1$ 不读内标量与孔团相位。粗格频率 $\lvert q\rvert\le C_0m$ 的单方向键表，极化上界首项保留 $\mathbb E P$，算子误差至多 $C_{C_0}g^2/m+o_{B_*}(m)$。梯度另有零频比较 |
| G70 | [复源球上一致的大质量首项](work/gauge/operator.md) | G68–G69、G67、G66、G52–G54、G31、D11 | 任意周期候选、单侧真空及同质量混合。磁通与互补物质场各自的生成泛函及固定阶 Fréchet 导数在横向复 $L^2$ 有界球上有 $o(e^2/\sqrt t)$ 误差，允许随质量改变测试。三阶以上累积量有同阶小量 |
| G71 | [局部质量导数的频带迹](work/gauge/response.md) | G67、G58、G57、G48、G42、G27、G30–G31、D11 | 齐次质量增量 $c/r^2$，$r\downarrow0$。对非负光滑紧支质量方向，归一互补场二点的负导数夹入光滑紧频乘子后，与布朗回路算子之差的迹范数在 $c$ 正紧段上积分趋零，未给逐个 $c$ 的迹范数收敛 |
| G72 | [有界局部质量变化的全空间二点算子](work/gauge/absorb.md) | G71、G67、G58、G33、G38、G30–G31、G44、D11 | 重标坐标中 $p$ 支在固定盒，$0<\gamma\le c+p\le C$。互补场协方差除以 $e^2r$ 后按算子范数一致趋于相应回路二次型。允许任意振荡，$c$ 收敛及 $p$ 弱星收敛时也按算子范数收敛 |
| G73 | [正背景下热源与磁通源的混合展开](work/gauge/mixed.md) | G70–G72、G48、G58、G57、G27、G30、D11 | 同 G72。纯热对数归一常数误差 $o(1)$，改权后磁通或互补物质场的对数矩误差 $o(e^2r)$，含固定阶混合导数，分别用热源 $L^\infty$ 和流源 $L^2$ 的算子范数。固定 Schwartz 旋度窗的 $2n\ge4$ 流项另有 $(e^2r)^n$ 阶回路系数 |
| G74 | [穿过任意外荷的真面小盒](work/guard/plate.md) | L54、L73–L74、L80、L44–L45、D24，减去确定场另用 L72 | 原 GG，实紧质量段，固定物理盒内总变差有界的中性荷表。反射配分满足文中 $\Lambda_N+C/r$ 界时，半径 $s$ 的归一真面测试扣去 Coulomb 场后有对数矩上界 $C\lambda^2+C\lvert\lambda\rvert(1+\sqrt{s\Lambda_N})$。由 L80 及高层的负质量延拓可取 $\Lambda_N=C$，真实守卫可先固定高度 |
| G75 | [随机站相位的确定单极联络](work/gauge/frame.md)与[只旋转终点标量的粗代价](work/gauge/rotation.md) | L72–L73、L80 的停止层正测度与曲率接合、G34、G45 | 固定物理盒内有界荷表，允许合并。只旋转终点标量，在守卫事件上带实面源 $v$ 的停止层积分对数至多 $C(1+a_k^{-1})\ell_k^5+\lVert v-v_0\rVert_2^2/2$，其中 $v_0$ 读 Maxwell 线性项 |
| G76 | [确定性规范与线性项](work/gauge/chart.md)、[固定高度的单极软钉](work/gauge/anchor.md)与[有限停止项](work/gauge/finite.md) | G75 的径向势、L72–L73、L80 的局部读数、G30、G34、G40–G42、D46、L44–L45 | 固定中性整数荷标签、弦截断、辅助规范及停止高度 $h$，先送体积。各固定层磁软钉核按带指数权的逐行绝对和收敛。逐步行列式差之和扣去原格完整 $\mathcal D(q_N)$ 后有有限极限，允许极限点重合，不依赖合并速度 |
| G77 | [在缩小的荷盒中减去确定联络](work/guard/tilt.md) | G74、L72、G44、L2、L54、L74 | 中性荷及整数路在半径 $\rho/4$ 内，$C\epsilon\le\rho\le1$。取 G74 的常数板界，$a_h\lesssim\rho$ 且 $h$ 充分大。减去确定联络并重作粗化后，实倾斜下有界区域各高层守卫失败概率至多 $Ce^{-c\ell_h^3}$，原带荷律下通过概率至少 $e^{-C/\rho}$ |
| G78 | [补回板壁 Coulomb 势](work/guard/compensate.md) | G74、L74、L81、L80、G8、L48 | 有界外荷表和有界实质量表。扣掉确定场后带荷真面在全部平方可和窗上有共同次高斯界，热场可取紧盒内任意 $L^p$、$p>2$，给出小盒中的 Maxwell 近似 |
| G79 | [任意细度的压强上界](work/guard/pressure.md)及[带荷平方可积热源](work/guard/thermal.md) | G27、G78、L81、G34、D12、G44、G48 | $P_N(u)\le C_\eta u^{3/2+\eta}$ 对全部 $u\ge1$ 一致。带荷实际热场对紧支 $L^2$ 方向有次高斯界，允许紧支非负 $L^p$ 质量增量，$p>3/2$ |
| G80 | [移动单极的软钉逆](work/gauge/motion.md)与[真实单极余因子的位置界](work/gauge/holder.md) | G76、G34、L72–L74、L80–L81、L86、L44、G59、G74 | 每层先送共同容许周期，固定盒内质量齐次，盒外可在同一实紧段变化。两份同标签中性表最大物理位移 $\lambda$，允许合并抵消。$\log(e^{\mathcal D}H)$ 之差至多 $C\lambda^{1/1024}$，成对规范下停止层内盒边缘有同阶总变差界 |
| G81 | [有外荷时恢复真实热场](work/gauge/recover.md)与[点荷合并的热磁通联合幂次界](work/gauge/coalescence.md) | G80、L72–L74、L80–L81、L88、D23、G27、G44–G45、G74、G76 | 同 G80。对盒内全部实 Lipschitz 窗可用同一耦合，真实热场及单位磁通读数的期望绝对差至多为 $C\lambda^{3/2048}$ 乘测试范数。固定有限组窗的联合母函数及各阶参数导数在复紧集上有 $1/1024$ 阶位置界，允许穿过荷点 |
| G82 | [非中性点组的相对行列式](work/gauge/multiplet.md)、[互离荷盒中的有号乘积](work/gauge/array.md)及[正时间点组的范数合并](work/gauge/fusion.md) | G80、G34、L42、L44–L45、L72、L74、L80–L85、L91、L95、G44、G50、L37 | 齐次实紧质量段，共同容许周期及已有点词子列。全扇区点组板扣除 Coulomb 能及相对行列式后，位置的算子范数 Hölder 指数在中性时为 $1/1024$，非中性时为 $1/2048$。只需与板端留正余量，允许任意合并及同时刻 |
| G83 | [同板热磁通相位](work/gauge/phase.md)与[点组及联合实指数](work/gauge/tilt.md) | G80–G82、L74、L80–L82、L86、L95、G30、L72 | 同 G82。板内留余量的 Lipschitz 热窗和 $C^2$ 磁通窗可与移动荷点重叠。任意固定有限组窗的复源板及各固定阶参数导数在复紧集上一致有界，位置差保留 G82 的两种范数指数 |
| G84 | [宏观切口的闭整数面修复](work/insertion/repair.md)与[全空间磁通长波原理](work/insertion/induction.md) | D45、G1、G59、G21、G26、L84 的有限体积棋盘、L2 | 固定 GG 格距及实质量，零磁源正方周期任一热力学聚点。体积归一的真实磁通在分布空间满足速度 $L^3$ 的好大偏差原理，率在无散 $L^2$ 密度上为 $\int I(v)$，其余为无穷。未给跨格距一致的切口估计 |
| G85 | [只在测试区附近加大质量的 Maxwell 下界](work/insertion/island.md) | G54、G31、G1、G44–G46、G50、G52–G53、D12、G27 | GG 共同中心，固定光滑紧支 $F$、$\delta>0$ 和质量下界。可取固定 $R$ 与有限 $T_*$，在半径 $RL$ 的盒内将增量设为 $T_*$，使充分细层全部 $L\ge1$ 有 $\operatorname{Var}J_N(F(\cdot/L))/(c_e^2L^3)\ge\lVert P_TF\rVert_2^2-\delta$ |
| G86 | [磁化学势下的局部律](work/insertion/plateau.md)与[两份热端点的共同选取](work/current/tilted.md) | D42、G31、G59、L2、L9、G74 的角比较，第一篇另用 G84 | 原 GG 固定层，恒源在压强平台严格内部。可微质量的有源周期真空与无源局部律相同，含实指数矩及精确的带荷偏置。任意质量可共同选到两侧各自的热端点 |
| G87 | [开口长方柱的配分率](work/insertion/prism.md)及[全荷化学势的等式](work/current/chemical.md) | G84、G86、D45、G59、L11、L40、M62、M66 的时间反射 | 固定层所有偶正方周期聚点，恒定时间磁源的压强平台宽度等于 $\lim_{b\to\infty}M_b/b=\inf_{b\ge1} M_b/b$。包含热折点，无需贯穿的指数矩界。物理宽度的上极限不超过连续点荷对应下确界 |

## D 反项与连续极限

| 编号 | 结果与推导 | 直接依赖 | 条件或范围 |
| --- | --- | --- | --- |
| D1 | [闭整数位移、局部倾斜与体积指数集中](work/diagonal/tilt.md) | G2 的气体构造 | 固定层，需将真空气体估计用于新乘子。属新增纸面推导 |
| D2 | [双盖去错缝，恢复面对角反射正性](work/diagonal/cover.md) | D1、原格闭性 | 辅助双盖和原环面用同一质量反项 |
| D3 | [连续磁通全阶正交协变及任意镜面反射正性](work/diagonal/rotation.md) | G1、G5、D2、I4–I5 的几何方法 | 所选气体窗口，轴向量反射，不用自旋侧的周期方差前提 |
| D4 | [磁通全动量谱与局域重构](work/diagonal/spectrum.md) | D3、G2–G4 | 正的有限质量测度，线性谱底未认同为孤立粒子 |
| D5 | [联合局部律与格点反射](work/diagonal/local.md) | D1、D2、带局部插入的气体推论 | 新增到模长与键读数的推导 |
| D6 | [冻结每层反项后取任意边长](work/diagonal/freeze.md) | D5、压力比较 | 逐层固定一个反项聚值；不推出反项或连续极限唯一 |
| D7 | [任意局部读数的红外界](work/diagonal/infrared.md)与[密度集中](work/diagonal/density.md) | D5、D6、径向矩界 | 未另重标的标量密度在所选聚点退化 |
| D8 | [固定格步的局部联合极限](work/diagonal/ultraviolet.md)及[常量模长变分式](work/diagonal/variation.md) | G1 的原格定义、L2 的拓扑分解，逐层另用 D6 | $e_f,\rho_f\to0$，裸反项比收敛及体积条件。只读固定格步 |
| D9 | [小场压力误差](work/diagonal/window.md)、[层树计算](work/diagonal/tree.md)与[共同反项的线性发散系数](work/diagonal/counterterm.md) | D1 的参数窗口、D8、GG 逐层递推 | 所选 $\kappa,\delta_0,\ell$ 固定，固定格步的标量共同常模为零。未求对数系数 |
| D10 | [局部标量及链、面读数的改进退化](work/diagonal/suppression.md) | D7–D9 | 冻结层族，固定格步内平方一致可积，按格距负二分之一次幂仍退化 |
| D11 | [物质流与磁通流的精确源变换](work/diagonal/matter.md) | G1、D4、D8 的整数表示 | 物质流为跳跃 Fourier 变量，保留旋度接触，和磁通有相同单流谱底 |
| D12 | [历史变量](work/diagonal/history.md)、[中间步方差](work/diagonal/fluctuation.md)、[条件投影](work/diagonal/projection.md)与[短距 Maxwell 极限](work/diagonal/maxwell.md) | D4、D11、GG 多层估计的纸面接续 | 固定所选耦合先取连续聚点，后取短距，磁通谱总质量 $(e/(2\pi))^2$ |
| D13 | [物理质量平方改变的稳定区间](work/diagonal/stability.md) | D9、D12、G2 | 另选中心反项的末层提取系数为零。$\lvert t\rvert\le c e^2/\delta_0$，仍在有隙窗内 |
| D14 | [压力二次差](work/diagonal/pressure.md)、[分离估计](work/diagonal/separated.md)与[质量导数的连续标量](work/diagonal/response.md) | D13、D5–D6、反射棋盘估计 | 同列质量族的密度与磁通混合矩，非零二次涨落。仅由零动量还不能排除纯接触 |
| D15 | [分离标量见证](work/diagonal/witness.md)与[联合旋转和谱](work/diagonal/scalar.md) | D14、G9、G12 | 质量导数场在同一层族的分离正距非零，可和原磁通共同重构。谱允许接触 |
| D16 | [质量导数场的弱耦合极限](work/diagonal/radial.md) | D15、G14 | 相同反项与同一内闭质量窗，先去格距再取弱耦合，两个独立自由场 |
| D17 | [无移除区比较](work/diagonal/vacuum.md)与[固定物理质量差](work/diagonal/range.md) | D13、D16、GG 末层输入 | 在指定共同选数下可先固定有限多个正的真空参数缩放。保留原物理电荷单位 |
| D18 | [末层统一门槛](work/diagonal/uniform.md)与[整段物理质量响应](work/diagonal/segment.md) | D17、D14、G15 | 任意预定 $t_+<4\kappa$ 的半轴 $t\le t_+$，共同子列的紧支混合矩局部光滑。未到无隙边界 |
| D19 | [各固定层中心反项的热力学唯一性](work/diagonal/period.md) | D13、D17、尺度复制 | 指定零末层质量提取和锐窗，不涉及连续极限唯一性 |
| D20 | [电荷平方尺度的校准](work/diagonal/crossover.md)及[首个有限部](work/diagonal/offset.md) | D18–D19、G16 | 移动高度联合重标和质量族，可到距离校准值常数倍电荷四次方。校准值尚未等同相变点 |
| D21 | [小场轮廓](work/diagonal/profile.md)、[层轨道](work/diagonal/orbit.md)、[统一收缩](work/diagonal/contraction.md)和[校准复合律](work/diagonal/calibration.md) | D17–D20 | 固定共同选数与参考终点，质量校准值唯一。允许趋零的质量误差时，重标交织任意质量的聚点集，未给整份连续律唯一性 |
| D22 | [逐站极限](work/diagonal/site.md)、[高斯标记](work/diagonal/probe.md)、[高层截断](work/diagonal/cut.md)和[磁通律唯一性](work/diagonal/unique.md) | D21、D18、D5、末层气体 | 固定所述参数、反项和周期耗尽，在有隙窗口的全格聚点唯一类别中取磁通连续极限。未知跨正则化唯一性 |
| D23 | [局部质量插入](work/diagonal/insertion.md)、[一步实核](work/diagonal/kernel.md)、[插入的局部化](work/diagonal/localize.md)及[联合律唯一性](work/diagonal/reconstruct.md) | D22、D12、D18、G27 | 同 D22 两个有隙区间。含固定中心的热场与磁通、任意有界紧支质量改动，允许质量参数随层收敛 |
| D24 | [高层小场事件](work/diagonal/guard.md)与[全质量压强唯一性](work/diagonal/bulk.md) | G27、D21–D23、反射棋盘 | 固定配平处方、小物理电荷、先热力学后去格距。仿射减除压强局部一致收敛 |
| D25 | [多盒有限熵估计](work/diagonal/entropy.md)与[局部倾斜压强](work/diagonal/tilted.md) | D23–D24、G27 | 有界 Lipschitz 联合局部源反射复制后的二参数压强唯一 |
| D26 | [磁通平方周期源](work/diagonal/quadratic.md)与[折点斜率](work/diagonal/endpoint.md) | D25、G31 | 小实源。压强的两侧源斜率是两个单侧真空的磁通方差除以盒体积。可微点的联合唯一性允许趋零的额外周期源 |
| D27 | [折点选择](work/diagonal/coexist.md)、[次梯度](work/diagonal/face.md)和[端值事件](work/diagonal/selection.md) | D26、G31、G33 | 若有折点。允许有限环面上质量随体积逼近每层质量，能实现整个热密度均值区间。二维次梯度另准许趋零的周期平方源 |
| D28 | [联合空间的偶扇区隙判据](work/diagonal/even.md) | G31 的正核、G30 的径向序 | 具反射正性的联合真空。联合正隙等价于热场和磁通平方的两类正指数率，未在任意质量证明两者成立 |
| D29 | [经验热密度条件律](work/diagonal/fiber.md)与[和表示唯一时的遍历性](work/diagonal/sum.md) | D27、G31、G33 | 折点周期候选，对不变热信息作条件仍受两侧有序夹持。经验密度支撑每个和只有一种无序表示时，几乎处处得到有序遍历分解 |
| D30 | [联合经验量的序](work/diagonal/empirical.md)和[同步端点](work/diagonal/extreme.md) | D27、D29、G33 | 周期候选中只按经验热密度向本质上下端倾斜，同时达到所有磁通平方读数的相应本质端点，无须和表示唯一 |
| D31 | [共存响应的两端线段检验](work/diagonal/contrast.md) | D26–D27、D29 | 若有折点。倾斜压强的方向导数检出磁响应偏离两端内插的第三周期遍历态，允许趋零的周期平方源 |
| D32 | [纯角累积 Hessian 与复行列式](work/current/hessian.md) | D9、D12–D13、D21、D23、G34 的软钉界 | 无移除递推，高处角数据的二阶响应与一个软钉复标量的对数行列式二阶导之差为 $O_\eta(g_h^{2-\eta}+a_h^2)$。固定键数，间距任意 |
| D33 | [热场与磁通耦合盒源](work/diagonal/coupled.md)和[第三态的单侧检验](work/diagonal/excess.md) | D25–D27、D29、G27、G31 | 盒权 $1+s\exp\{\sigma[\lambda Y(h)^2-T(f)]\}$，$s,f\ge0$，$\lambda$ 非负充分小。若有折点，指定方向导数严格超出两端内插等价于趋零盒源可选出读数在线段上方的内部周期遍历态 |
| D34 | [全格平移压强](work/diagonal/translate.md)与[切态的有限环面选择](work/diagonal/tangent.md) | D24–D25、D27、G1、G27、G29 | 任意固定实质量，反射平均的有界 Lipschitz 局部读数可重叠。切态恰为所加局部读数的上确界范数趋零时的全部弱极限。允许读取半径随层增长，未保证扰动后反射正 |
| D35 | [切态的遍历分解与内部相选择](work/diagonal/simplex.md) | D34、D24、D27、D5 | 全平移与坐标反射群下，切态集是面。若只调齐次质量所得折点周期候选超出两端混合，则可按 D34 选出热均值严格居中、平移遍历且三轴反射正的分量 |
| D36 | [切态的热场序](work/diagonal/envelope.md)、[Poisson 核比较](work/diagonal/poisson.md)和[热斜率端点的联合唯一性](work/diagonal/anchored.md) | D34–D35、G30–G31、D26–D27、D29、D33 | 每个实质量，切态的热场边缘受两侧夹持，任一端点均值确定整份热场磁通联合律。可微点切态唯一，无须切态有反射正性 |
| D37 | [周期扰动的熵稳定性](work/diagonal/robust.md)与[任意扰动的平均绝对误差](work/diagonal/pattern.md) | D36、D34、D24–D25、G33、D6 | 有限格相对熵密度趋零，负热密度均值趋于端点，后者在可微点自动成立。固定物理周期下局部联合律趋于对应端态，无周期时控制平移窗期望的平均绝对偏差 |
| D38 | [固定磁通周期拼接](work/diagonal/shell.md)与[热密度和经验联合读数的大偏差](work/diagonal/deviation.md) | G1、D2、D6、D34、D36–D37 | 先热力学后去格距，每层指定 $\lVert\mathbf k_n\rVert=o(n^2)$ 的周期与不指定有同一好速率函数。经验负热密度的零代价区间为 $[P'_-(b),P'_+(b)]$ |
| D39 | [贯穿磁通的质量序](work/diagonal/winding.md)和[高质量的离散高斯比较](work/diagonal/twist.md) | G1、D8、G8、G25，小周期局部律另用 D37 | 有限格逐站增加质量，各周期相对零周期的配分比不减。齐次裸质量达 G25 门槛，先送边长 $n$ 再令 $g\to0$，$2\pi K/(g\sqrt n)$ 趋于三维标准高斯，含各阶矩 |
| D40 | [贯穿磁通的指数压低和两个阈值](work/diagonal/thread.md) | D39、D5、D9、D13、D19–D21、G1 | 固定充分细层的共同容许环面，$t\le t_{N,\mathrm H}$ 时非零周期概率随边长指数小。单位周期代价的线性增长阈值和逆边长衰减阈值有相同裸质量平方首项，未证两阈值相等 |
| D41 | [整截面磁通的复无零盘](work/diagonal/disc.md)与[小外磁场平台](work/diagonal/meissner.md) | D1、D13、D39–D40、G1 | 固定层及共同容许环面，$t\le t_{N,\mathrm H}$。$\lvert\Re h_i\rvert\le\xi_N$ 时 $\mathbb E_t e^{nh\cdot K}=1+O(e^{-\xi_N n})$，小实场的热力学压强增量为零。未给 $\xi_N/\epsilon$ 一致正下界 |
| D42 | [恒定外磁源的热力学压强](work/diagonal/bias.md) | D39–D41、D2、D6 | 固定层全部边长，压强增量随质量不减，平台阈值 $t_{N,\mathrm H}\le t_{\rm M,N}\le t_{\rm spread,N}$。在 D39 的高裸质量区，物理压强增量去格距后局部一致趋于 $e^2\lVert H\rVert^2/(8\pi^2)$ |
| D43 | [块条件比较](work/diagonal/bath.md)、[逐站解除钉扎](work/diagonal/release.md)、[孔团相位积分](work/diagonal/orbital.md)及[零周期守卫](work/diagonal/zero.md) | G50–G54、G44–G45、D12、D23、D39、G40 的改窗 | G54 的大质量选数。零磁通周期保留坏盒联合尾与标量四阶矩。积分后的局部作用可跨周期比较，局部差及混合角导数有平均指数尾，速率可依赖固定两层 |
| D44 | [绕孔的单位周期联络](work/diagonal/seam.md)、[最低频率的对称差](work/diagonal/harmonic.md)与[有限物理质量下的贯穿磁通](work/diagonal/penetration.md) | D43、G52–G54、G46、D19、D21、D39–D40、D42 | 固定充分大 $t_h=2Be^2/a_h$，$t\ge t_h$，各 $N>h$ 层先送共同容许边长。全部周期配分比有离散高斯双边界。单位周期代价线性增长、逆边长衰减和恒源平台三个阈值均在有界物理质量段，未证相等或唯一收敛 |
| D45 | [谐和代价以上的周期余项](work/diagonal/quantum.md)和[指定三向磁密度的自由能](work/diagonal/magnet.md) | D39、D42、D8、L2、G44 | 每个固定层。任意 $k_n/n^2\to q$ 的单个扇区有每站点代价 $I(q)$，与恒磁源压强互为凸共轭。减去 $2\pi^2\lvert q\rvert^2/g^2$ 后余项在格点为零，在其余点严格正。未给物理磁密度下的连续极限 |
| D46 | [单极核外的逐层小角细化](work/diagonal/collar.md)与[永久核心的有限代价比较](work/diagonal/core.md) | D43、G50–G54、G30 的链映射、L2 | 固定 $N>h$ 与有限个互离物理核，原无荷真空变到指定细胞荷表。核心及外围标签的变更代价可依赖层数，远处逐中心作用仍有指数尾 |
| D47 | [单步阻尼](work/diagonal/damping.md)、[跨层值差](work/diagonal/cascade.md)、[逐站导数](work/diagonal/station.md)、[端区外的单极代价](work/diagonal/arm.md)及[同核外孔替换](work/diagonal/tile.md) | D43、D46、D12、D19、G50–G54、L63 | 固定充分高的停止层 $h$。扣去固定端区常量后，单极作用对称差的平均绝对值上界与最细层、体积及端距无关。同核数据可跨远处孔表与整盒平移比较，未消去端区的层数损失 |
| D48 | [同通量联络拼接](work/diagonal/bridge.md)、[带壳层条件的参考配分](work/diagonal/aperture.md)与[交换两套单极核心](work/diagonal/graft.md) | D46–D47、G30、G44、G50、G52、G54、L63 | 固定充分高的 $h$ 及 $t_h=2Be^2/a_h$。两枚相反单位点荷各平移整物理盒，目标核仍充分分离。在充分大共同容许偶环面上 $z_{N,n}(q)\ge e^{-C_h}z_{N,n}^{\mathcal B}(q_0)$，一致于 $N>h$、目标间距及盒内偏移 |
| D49 | [保留参考壳层](work/diagonal/reserve.md)、[单位点磁荷](work/diagonal/platform.md)与[有限中性荷表的全距离下界](work/diagonal/constellation.md) | D48、L72–L73、G44–G45、G51–G52、L42、L44–L45、L63、G26、L11、D19，零能原子另用 L39 | 原 GG，固定有限中性整数荷表，先送体积。充分细层及全部 $t\ge t_0$，任意位置含合点有 $e^{E_q/(2c)}\liminf_n z_{N,n,t}(q)\ge e^{-C-\mathcal D_{\le}(q)}$，回路截到 $\epsilon^{-2}$。单位二点按逐点自能及物质幂次重标后，零能原子有一致正下界 |
| D50 | [轴向二点超过平台的下界](work/diagonal/exterior.md)、[反荷送至无穷远的真磁通律](work/diagonal/outward.md)及[远处留数与单荷实面](work/diagonal/decay.md) | G59、L39–L40、L9、L37、L2、谱锥旋转，物理下界另用 D49 | 固定格距单侧真空，非零整数荷 $b$ 有 $z_b(ne_i)\ge m_b\exp(\delta b^2/(c(n+1)))$。若平台 $m_b>0$，反荷沿任意方向送远有共同真磁通律。全方向二点超出平台的首项由轴向留数给出，单荷平均场为 $b v/(4\pi\lvert v\rvert^3)+o(\lvert v\rvert^{-2})$ |
| D51 | [归一单极二点的全距离控制](work/diagonal/lock.md)与[固定空间点的时间谱](work/diagonal/plate.md) | D49–D50、L84、L45、L39、分离核的导数估计 | 原 GG，质量取严格高于 D49 门槛的固定紧段，有界中性荷表全距离满足 $e^{E_q/(2c)}z(q)\asymp e^{-\mathcal D_{\le}(q)}$。单侧族定标点单极的正能谱在低能有 $\nu_\epsilon((0,E])\asymp E$，沿分离二点收敛列零能原子收敛至平台 |
| D52 | [共同长波下的单荷与磁通矩阵](work/diagonal/horizon.md)及[零横动量留数的交换条件](work/diagonal/goldstone.md) | D50–D51、L2、D3、G22 | 同 D51，有限组非零整数荷。格距与远距共同变化时，单荷平均场有 Coulomb 首项，归一二点超过平台的量在各方向均为物理距离倒数阶。沿分离收敛列，零横动量留数收敛等价于相应正谱在趋零正能段无额外堆积，尚未排除该堆积 |
| D53 | [固定格距的中性局部相关](work/diagonal/neutral.md)与[面对角的定标点荷板](work/diagonal/slab.md) | G59、G62、G31、G26、G8、G30、L37、L39–L40，留隙板另用 L84–L85、D51 | 固定 GG 层，几乎每个齐次质量增量，任意原格局部平方可积读数或各自中性的角角色相距 $R$ 时协方差为 $o(R^{-1})$。另在 D51 单侧族上，坐标及面对角两侧各留正物理时间的定标点荷板有逐层一致范数界 |
| D54 | [调和尺度的多点首项消失](work/diagonal/harmonicity.md)及[分离积与各整数荷共用的方向](work/diagonal/product.md) | D53、D50–D52、L40、L63、留隙预测 | 调和二点条件下，偶坐标格上某一坐标或面对角投影互异的至少三个中心化角标号，乘积期望为 $o(L^{-1})$，$L$ 为物理伸缩长度。固定充分细层，有序半轴内部几乎每个质量，纵向留数为零，横向留数矩阵至多秩一，未给共同去格距结论 |
| D55 | [互离局部质量的反射配分](work/diagonal/wall.md)、[局部大正质量下的旋度窗](work/diagonal/quench.md)与[连续热场和磁通的远距相关](work/diagonal/far.md) | D53、D46–D48、G21、G27、G30–G31、G44、G46–G47、G50–G52、G74、G79、L11、L37、L80、L82、L87、留隙预测 | 先取连续律。几乎每个正质量平方增量，热场和磁通生成的局部平方可积读数相距 $R$ 时协方差为 $o(R^{-1})$。每张固定互异点中性荷表对远处此类读数的归一均值改变量也为 $o(R^{-1})$，例外集可依赖荷表 |

## L 格点对偶

| 编号 | 结果与推导 | 直接依赖 | 条件或范围 |
| --- | --- | --- | --- |
| L1 | [余弦 XY 的整数面模型与中性反射空间](work/lattice/cosine.md) | S3、I1 的有限边尾界，质量另用 M1 | 精确 Bessel 权，$\partial=-d^*$，保留绕数或指定自由边界 |
| L2 | [GG 软标量的对偶自旋表示及 Coulomb 因子](work/lattice/maxwell.md) | G1 的原格定义、Poisson 求和 | 有涡线代价的 Villain 权，未等同 L1 |
| L3 | [裸单极的近对角障碍](work/lattice/defect.md) | L2、径向矩与移弦 | 固定 $e$，$dm=q$ 的裸定义，允许乘法定标和指定范围内的接触反项 |
| L4 | [有活动标量的特制格点规范实现](work/lattice/soft.md) | L1、M1 | 固定非二次面权和协变角截断，额外有隙因子的旋度按 $O(\sqrt a)$ 退出。未把作用量改成 L2 |
| L5 | [正高斯卷积面权的整数扇区](work/lattice/convolution.md) | L1、L2、弱场幂界 | 只改面权，无链角和半径截断。先热力学，含端点，裸单极与取整磁通误差指数小 |
| L6 | [实际磁通及余项的渐近分解](work/lattice/separation.md) | L5、离散 Hodge 截断 | $g^2/a$ 有界时单流一致。趋零时已有各阶同列一致，固定正电荷时完整磁通另有余项 |
| L7 | [整数扇区总变差与实际背景比值](work/lattice/window.md) | L5、L6 的截断法 | 卷积作用量，$ae(a)^4\to0$，无需预有多流极限或多标记估计 |
| L8 | [多标记树界的推广](work/lattice/mark.md)、[连续余项的识别](work/lattice/residual.md) | L6、指定 GG 气体构造 | 识别依赖另证的多标记输入 (T)，不能只援引两标记声明 |
| L9 | [两种反射和连续张量分解](work/lattice/positive.md) | L6、L7，识别为原 GG 另用 L8 | 需要相应的联合极限。分母选为同一模型的磁通小数部分时不需要 L8 |
| L10 | [热算符为面磁通平移](work/lattice/temperature.md) | L5、L7 | 适用非均匀温度，核对同面多次插入 |
| L11 | [压强导数识别余项](work/lattice/pressure.md)及[整体角窗与任意铁磁改动](work/lattice/spin.md) | L5、L7 | 识别依赖热力学导数和参数量词。角窗结论可越过端点作局部升温或降温 |
| L12 | [增盒实现与原 GG 余项的整份联合律](work/lattice/box.md) | L1–L2、L5、L11 的钉角比较、临界一访幂降 | 仅在扩大的有限盒内改面权，外用原 Maxwell。无须 L8，余项用同列原模型的真空，含裸单极 |
| L13 | [末层标记](work/lattice/terminal.md)、[弱电荷比较](work/lattice/weak.md)与[粗面差额](work/lattice/branch.md) | L5–L7、GG 末层簇展开 | 齐次卷积余项的同族识别，粗面标记在原积分中提出是新推导 |
| L14 | [细格方差的迹](work/lattice/trace.md) | L13、L7 | 原 GG 真空与余项逐面比较到指数精度。保留同反项和同环面 |
| L15 | [角窗独立](work/lattice/independence.md)与[齐次改权联合局部律](work/lattice/joint.md) | L11–L12、D1、D5、L13 的末层标记及 L14 的纵向投影估计 | 卷积模型取多项式窗，原 GG 真空与全格 XY 带荷读数的总变差分解，不依赖粗面差额 |
| L16 | [长波的裸总磁通及外荷](work/lattice/infrared.md)与[移动的长短距离窗口](work/lattice/overlap.md) | L12 或 L14–L15、G2、P3，移动短距另用 D12 | 改面权，$\log R\ll 5^N\ll R$ 时同列裸流读数直接给 XY。固定原电荷而规范物理长度趋无穷 |
| L17 | [单面局部观测与接触项](work/lattice/local.md) | L5、L15，单谐波另用 D10 | 改面权，紧链角与模长单独不承载该单极 Ward |
| L18 | [仅用分离外荷二四点的单极障碍](work/lattice/shell.md) | G1 的高斯支配与原格反射、L2 | 原 Maxwell 固定物理电荷，正距二四点至多多项式增长。容许文中非负局部整饰和收缩荷云 |
| L19 | [局部荷在能带中的下界与 Maxwell 带荷板](work/lattice/charge.md) | L18 的板反射，实时间另用局部荷交换子和能量界 | 正密度的尺度，区分实时间条件与规范积分估计 |
| L20 | [异号及复端点](work/lattice/shell.md#任意符号的局部端点与-xy-磁配对)与[两尺度和可见谱](work/lattice/scale.md) | L19、S5 的磁配对、G2，整饰读联合变量时另用 D5 | 只取匹配的分离磁二、四点就要求 $e_l^2 L_l\to\infty$。另有中性局部隙时 $\limsup M_l L_l\le 2 M_{\rm vis}$。排除原 GG 固定深 Higgs 选数的任意观察长度 |
| L21 | [物理质量与面温度的混合导数](work/lattice/mass.md) | L15、D13–D14 | 齐次卷积模型，两种参数的局部混合配分导数指数小。[格点导读](work/lattice/README.md)按比较对象索引 |
| L22 | [细分面](work/lattice/subdivision.md)、[规则立方格](work/lattice/block.md)与[逐细面接触](work/lattice/fine.md) | L2、S3、正场边界衰减 | 二次 Maxwell 与通常软标量，前者改变胞结构，后者块周期两种系数。块面总通量和外荷接余弦 XY。逐细面光滑测试另有显式局部项 |
| L23 | [自由块 Green 核与稀疏穿面流](work/lattice/neumann.md)及[齐次 Maxwell 作用](work/lattice/membrane.md) | L22、L2、S3 | 规则格、通常跳跃、齐次 Maxwell 与四次势。标量二次势分块取两值。所有固定阶单极与粗面实际磁通同列给 XY |
| L24 | [全部细格变量的局部条件律](work/current/channel.md)及[局部读数和反射空间](work/current/equivalence.md) | L23、L1 | 允许文中增长类，分离期望和反射空间双向对应。域内乘积作一枚读数。全部读数版使用更快的细分 |
| L25 | [局部改动块面](work/lattice/notch.md)与[统一加性质量方向](work/lattice/film.md) | L23 | 固定周期基准势、跳跃与 Maxwell。离散的大质量改动给所选温度。另有逐键温度版 |
| L26 | [孤立方圈](work/lattice/plaquette.md)及[裸质量的连续温度斜率](work/lattice/slope.md) | L23 | 固定周期势、齐次裸质量改变，使用格点二次项单位 |
| L27 | [九点片](work/lattice/saddle.md)、[多片退火](work/lattice/patch.md)与[实际物理质量方向](work/lattice/physical.md) | L26、L23 | 把改变项减至 $a^2\tau\sum_i r_i^2$，有固定函数 $\beta(\tau)$ 及正斜率。仍用特定周期势，物理电荷发散，四次系数随格距改变 |
| L28 | [弱相关平均的复参数界](work/current/analytic.md)和[真实局部质量导数](work/current/mass.md) | L27、L24 的半径方法、S3 | 归一磁通与单极响应，原格求任意固定阶紧支质量导数再取极限。含实际逆温链式项 |
| L29 | [标量真空的逐块减除](work/current/vacuum.md) | L27–L28 | 紧支真实质量差和任意固定阶导数。分离的纯标量累积量无须新减除，同处保留局部项 |
| L30 | [物理质量线上的局部反射读数和精确谱底](work/current/space.md) | L24、L27–L29、M19 | 周期二次势。给定任意 $\mu\ge0$ 同列匹配，指定增长类的连续转移子空间给荷 $q\ne0$ 的 $\lvert q\rvert\mu$ 及中性去真空的 $2\mu$ |
| L31 | [平移对称密度作用](work/lattice/density.md)与[固定邻域的构造](work/lattice/wave.md) | L23 | 可用高次密度相互作用选出全部平移的图案，未有细格两种反射正性 |
| L32 | [相邻两次命中的反射算符](work/lattice/order.md) | 平移与两类反射正性 | 排除标准齐次势下的特定周期图案机制，对可能的均匀对偶本身不作否定 |
| L33 | [物理质量与细步平移不变](work/lattice/homogeneous.md) | L27、L31 | 固定邻域的光滑密度作用，同一真实二次项平移。仍有特选图案，L32 的两类细步反射正性不可兼具 |
| L34 | [原 Maxwell 积分内的复平移](work/current/shift.md) | L27–L28、L22 的自由块 Hodge 分解 | 在不改变参数的原格上提出无散高斯部分，不触及大半径表面和片内角，允许固定阶混合导数 |
| L35 | [光滑细面磁通、实源与接触](work/current/face.md) | L34、L28、L30 的平行标签比较 | 固定实源及相位与局部质量的任意固定阶导数。互离窗直接用裸细面磁通，重叠须减显式块内高斯项 |
| L36 | [去掉平行标签并保留放大的磁窗](work/current/mesh.md) | L35、S3，热微分另用 T14、T18 | 临界单位的有限磁窗及实相位无需柱界。相位导数用同列矩界。紧支热微分在局部热响应条件下成立 |
| L37 | [中性隙给非零磁荷隙](work/lattice/gap.md) | L2、L9 的反射、L20 的路径移位 | 普通齐次固定层，两个轴的中性磁通隙足够。非零裸磁荷指数率不低于相应中性隙的一半 |
| L38 | [齐次模型的裸单极长程序](work/lattice/condensation.md) | G25、L11 的模长比较、L2 | 固定充分小格点电荷，总裸质量系数高于文中门槛。有限个中性配置的下界可依赖格距，未给连续非零下界 |
| L39 | [单极长程序到全横向响应](work/lattice/stiffness.md)与[Goldstone 留数](work/lattice/residue.md) | L37–L38、G21–G22、G26、面反射谱锥 | 齐次固定格距，反射条件如原文。横向正响应阈值不高于单极长程序阈值，裸质量首阶的加强见 G61 和 L63 |
| L40 | [固定层平移遍历](work/lattice/ergodic.md)及[点源看见磁荷谱底](work/lattice/spectrum.md) | L37、L39、L9、G26、D14 | 普通齐次层。点源率给整荷扇区谱底，谱加法另需中性混合，后者在小格点电荷下除至多可数质量成立，单侧加强见 G59 和 G62 |
| L41 | [冻结齐次端的长程序与刚度等价](work/lattice/villain.md) | L1、L22、L39、镜像质量层与两流解耦 | 严格冻结、对偶自由盒耗尽。未把逆向移至可动标量 |
| L42 | [局部改势与高斯回路](work/lattice/string.md)、[格步带荷质量](work/lattice/upper.md)和[热场加法中心](work/lattice/center.md) | L40、L2、L23、D6、D9、D13–D14、D19、G27 | 固定 GG 与有界物理质量平移，每个固定非零荷 $M_{d,N}\le C\sqrt g$ 按格步计。未给有界物理质量 |
| L43 | [只扣 Coulomb 自能的额外衰减](work/lattice/attenuation.md) | L42、L2、L23、G8 | 同一 GG 族的中性点荷配置，固定物理分离处仅扣点自能仍有幂次损失，可加固定多个光滑磁通插入 |
| L44 | [中间距离的磁行列式](work/lattice/determinant.md)及[单极回路的连续热迹](work/lattice/holonomy.md) | L42–L43、D7 | 先热力学极限，轴向反荷对 $1\ll R\ll g^{-1/3}$ 格步，扣除完整 Coulomb 能后等于 $(e^{-b_d}+o(1))R^{-4C_d}$。$C_d>0$，只读短物理距离 |
| L45 | [带荷相对熵与真实联合读数](work/lattice/charged.md)、[单荷指数](work/lattice/index.md)和[多点合并](work/lattice/fusion.md) | L44、L42、L2、G27、G8 | 原 GG 有界物理质量平移，固定有限中性荷表，格步直径 $R=o(g^{-1/3})$。完整扣除 Maxwell 因子后有多尺度合并律，$\Delta_1\simeq0.0968074043$。带荷配分归一后光滑磁通与热场同真空极限 |
| L46 | [完整扣除 Maxwell 因子后的涡线角场](work/lattice/vortex.md) | L45、L44、L2 | $1\ll R\ll g^{-1/3}$，$\Delta_d<3/2$ 的荷有唯一联合分布极限和各阶混合矩。单位荷两点违反标量反射正性 |
| L47 | [逐尺度物质回路插入](work/lattice/insertion.md) | G24–G25、L2、L42、L44–L45、D7 | 原 GG，固定有限中性荷表，最小格步间隔 $r\ge1$。完整扣除 Maxwell 的余因子至多 $C\min(r,g^{-1})^{-\sum_j\Delta_{d_j}}$，不限制最大距离 |
| L48 | [原格极化比较](work/lattice/polarization.md)与[全格动量上界](work/lattice/momentum.md) | L47 的闭游走律、L42、D7、G38 的粗键变化、D32、G34、L39、G26 | 固定 GG 选数及紧段内物理质量平移，充分细层的任意偶立方周期聚点。物质极化几乎处处为 $O(\min(\lvert\xi\rvert,g^{-2}\lvert\xi\rvert^2))$，无频率下限 |
| L49 | [移动格动量的极化首项](work/lattice/coefficient.md) | L48、G38 的粗键与格动量公式、G37、D32、G34 | 同 L48，$g^2\ll\lvert p\rvert\ll1$ 上本质一致有 $\Gamma_N(p)=\lvert p\rvert P_{\rm tr}(p)/16+o(\lvert p\rvert)$。未给 $\lvert p\rvert=O(g^2)$ 的首项 |
| L50 | [保留条件均值的试测度](work/lattice/trial.md)与[单极簇的距离范围](work/lattice/range.md) | L44–L45、L47–L48、D7、D14、G8 | 同 L48，固定有限中性荷表允许重合。$R=o(g^{-1})$ 时完整扣除 Maxwell 后为 $e^{-\mathcal D(q)}(1+o(1))$，L45 的合并与 L46 的角场相应延伸。$R=O(g^{-1})$ 仅得常数倍比较 |
| L51 | [带源回路比较与角场独立性](work/lattice/factor.md) | L50、L47、L45–L46、G27、L2 | $R=o(g^{-1})$，带荷归一后 $X-u$ 与热场的联合指数矩同真空。另在 Poisson 律中，短距低荷角场独立于所列热场和涡线投影的共同极限，未认同两种磁读数 |
| L52 | [单极长管比较](work/lattice/tube.md) | L42、L48、L50、L45 | 固定 GG 族，有界物理质量平移。固定磁荷的格步谱底上界改进为 $C g$，保留两端自能及幂次，物理单位仍可能发散 |
| L53 | [闭管整数通量变换](work/lattice/winding.md)与[两份配置拼接的带荷物理质量上界](work/lattice/sewing.md) | G27、G30、G34、D19、D24、L2、L37、L40、G26 | 原 GG 有界物理质量平移，固定磁荷 $b\ne0$，每层先取热力学极限和谱底。任意正方偶周期聚点有 $M_{b,N}/\epsilon\le C_{b,T_0}$，有隙原族另有正下界。未给点单极的连续谱权 |
| L54 | [带荷时间片的局部磁通](work/lattice/slice.md)与[连续磁通表示](work/lattice/sector.md) | L53、G26、L19–L20、L37、L39、D2、D5 | 原容许周期聚点，固定非零整荷。加面对角反射正性再抽列，有连续转移、时间零磁通酉群及磁通板。固定物理支撑的磁通在有限能带非零，未从无穷远荷算符识别扇区 |
| L55 | [远移返程臂的端盖](work/lattice/cap.md)与[无穷远磁通的整数荷](work/lattice/infinity.md) | L53–L54、L37、D24、D14、G27、L2 | L54 加各层真空水平磁通的一致正物理隙。全部整数荷同列，沿所选空间截断 $W_b(sf_j)$ 强趋于 $e^{isb}I$。不同荷的磁通表示无非零有界交织，未构造改变荷的局域场 |
| L56 | [细长管横向剖面](work/lattice/profile.md)与[整数磁荷的短距定位能量](work/lattice/cost.md) | L53–L55、L48、D12、G38 | 同 L55，给定趋零的半径与容差两列，在共同构造中限制时间零圆盘磁通以概率一落在 $b\pm\delta\lvert b\rvert$。固定 $b\ne0$，先缩半径再送容差，$r^2 E_b(r,\delta)\to2\pi b^2/e^2$ |
| L57 | [时间零磁通的能量型界与最优态刚性](work/lattice/form.md) | L54、L56 的谱区间下界 | 任意有限能量向量属于每个 $H^1$ 空间窗磁通生成元的定义域，无须先识别无穷远荷。L56 的渐近最优态在每个固定缩放窗上均方趋于单位圆盘内均匀密度 $b/\pi$ 的读数 |
| L58 | [任意平滑磁通剖面的实现与最低能量](work/lattice/recovery.md) | L53–L57 | 同 L55，固定非零整荷 $b$，实光滑紧支剖面 $u$ 可变号且 $\int u=b$。给定半径趋零列，时间零缩放磁通可逐窗均方趋于该剖面，$r^2\mathcal E\to(2c_e^2)^{-1}\int u^2$。只要求均值收敛仍有此下界 |
| L59 | [带荷板的小场条件](work/lattice/guard.md)与[短时空间磁通脉冲](work/lattice/pulse.md) | L53–L54、D24、D12、D23、G30，所选向量另用 L55–L56、L58 | 在正端点生成的同列带荷表示，$v_t=t^{-1/2}v(\tau/t,x)$ 仅含空间分量。$t\downarrow0$ 时 $K_t(zv_t)$ 强趋于 $\exp(-z^2c_e^2\lVert v\rVert_2^2/2)I$，复参数紧集上保留各阶强导数 |
| L60 | [时间零磁通的能量双交换子](work/lattice/commutator.md) | L59、L54、L57，无穷远荷另用 L55 | 实 $H^1$ 空间窗，Weyl 群保持能量型域，按型导数有 $[Q(f),[H,Q(g)]]=c_e^2(\nabla f,\nabla g)I$。L55 的酉乘子在能量图范数中也强收敛 |
| L61 | [带荷空间的真实热场板](work/lattice/thermal.md)与[薄板二阶矩](work/lattice/thin.md) | L54、L59、G27、G29–G30、G34、D23 | GG 配平点，热场磁通板可取复 $L^2$ 源，实静态质量改动给强连续自伴半群。正带荷端点留固定外带，对固定光滑空间窗先取连续上极限，宽 $t$ 的热场二阶矩为 $o(t)$。未给等时热场算子 |
| L62 | [带荷表示上的静态质量平方变化](work/lattice/potential.md) | L61、L60、L55、L54，定位另用 L56–L58 | 原配平有隙族，实 $u\in L^2(\mathbb R^2)$。同一型域上 $H(u)=H+V(u)$，$V$ 实线性且在时间零磁通酉群下不变。小扰动保留简单有隙基态，未处理空间常量耗尽 |
| L63 | [带单极联络避开冻结区](work/current/frame.md)与[固定物理质量下的单极长程序](work/current/ordered.md) | L38 的整数串、G53–G54、D43、D46、G8、G59、L39–L40、G61 | 原 GG 存在有限 $t_0$，全部充分细层及 $t\ge t_0$，任意有界荷数中性表在先送体积的次序有与端距无关的正下界。下界可依赖层数。$t_{N,\mathrm H}\le t_{\mathrm C,N}\le t_{\mathrm{mon},N}\le t_0$，未证聚并或单极的连续极限 |
| L64 | [给定盒外的细层局部律](work/lattice/conditional.md)、[带荷板的有限秩逼近](work/lattice/compact.md)及[局部酉等价](work/lattice/normal.md) | G30、D12、D23–D24、L54–L55、L59–L62 | 原 GG 配平点，局部板留正宽空带，在有限能带上跨整数荷有共同紧性。每个有界空间区域的等时磁通乘子表示彼此酉等价，未推广到实时间非交换局部代数 |
| L65 | [等时磁通的高能尾和联合密度](work/lattice/tail.md)与[局部支撑](work/lattice/support.md) | L64、L48–L49、L58–L60、G1 | 同 L64。非零光滑窗的真空磁通向量截断二阶能量按对数发散。任意有限组线性无关窗的真空联合律有全支撑及密度，一、二维时密度在每个紧集有正下界。各荷向量的谱测度均绝对连续 |
| L66 | [整数荷扇区中热场磁通的共同短距律](work/lattice/zoom.md) | G34、L53–L54、L59、L61 | GG 配平点，时空同缩的实相位板弱算子趋于独立 Wick 平方与 Maxwell 场的特征值乘恒等。固定阶矩限于留足外带的正词准备。纯磁通且为开板内紧支光滑势的星号旋度时有强极限 |
| L67 | [实际粗面磁通检验全部整数荷](work/thermal/flux.md) | L27、L30、L1、I58、I47、M44、M52 | 特选周期二次势，随最大窗加快细分。$Rm\to\mu<\infty$，正质量无须柱界，零质量可用柱界或 I58 的级数条件。给定增长类的单极词加一枚粗面总磁通并作平移组合，反射范数中读出 $q$ |
| L68 | [全部局部扇区内的磁通旋转](work/thermal/sector.md) | L30、L24、L27、I57、I47、I48 的磁单位 | 特选周期质量势，$P=e^R$，一枚波形及磁单位界。固定物理区域的单极和磁通在共同连续转移空间实现强连续酉群，时间分量在规定余隙内旋转磁窗。物理电荷发散 |
| L69 | [缩回小盒的远处带荷态](work/thermal/far.md)与[固定测试的真空副本](work/thermal/copy.md) | L68、I57、M44、M52、M9、跨组配对 | 同 L68 且 $Rm\to\mu<\infty$。每个非零荷和所列动量均有连续统多个正交真空副本，$\mu=0$ 时这里只取零能动量。非平凡全局旋转不属于固定磁流测试生成的代数，扩大格点窗的 L67 另计 |
| L70 | [等时磁通小窗平移](work/lattice/translate.md)与[允许终点的条件过渡](work/lattice/restart.md) | L64–L65、L59、G30、D12、D17、D23–D24 | 原 GG 配平点。任意固定有限组线性无关的水平光滑紧支窗，真空联合密度全局有界，具有任意小于 $1/3$ 的正 Hölder 指数，且每个紧集有正下界 |
| L71 | [短时间板的条件概率与混合尺度复制](work/lattice/short.md) | L70 的小窗平移、D24、L61、L64 | 原 GG 配平点，先固定空带 $R=d5^{-J}$ 及所用高度。满足文中分层坏事件条件均值界的局部读数有 $\lVert K_{2R}(F)\rVert\le C'D$，保留系数 $D$ 的一次幂，允许各整数荷及带符号端点 |
| L72 | [单极背景](work/convex/pole.md)、[磁核](work/convex/magnetic.md)及[软钉行列式](work/convex/pinned.md) | L2、L44–L45、D12、D19、D46 的树规范 | 固定物理盒中任意有限整数荷表，先送体积。停止于充分大固定高度 $h$，复标量磁 Hessian 各步行列式差之和等于无质量磁行列式加 $O_h(1)$，允许合点 |
| L73 | [接合](work/convex/attach.md)、[外区移位](work/convex/join.md)、[一步比值](work/convex/ratio.md)、[带权历史](work/convex/edge.md)与[固定物理间隔的单极下界](work/convex/lower.md) | L72、D17、D23–D24、G44–G45、G50–G51、L45 | 原 GG 共同冻结中心，质量平方平移在固定非负紧段。物理紧盒内扣除完整 Coulomb 能后 $H_q\ge\exp(-C-\mathcal D(q))$，互异点紧集上至少 $c\epsilon^{\sum_i\Delta_{d_i}}$。未凭保留历史得到上界 |
| L74 | [带荷理想标量和真面估计](work/guard/charge.md) | G8、G44、G50、L2、L52、L48 的全频极化 | 任意实磁通倾斜的带荷概率下，理想标量乘积的特征函数模由零荷真空控制。真面平均的对数矩有来自极化与相对配分的误差，配合 L52 先给深度随 $N$ 增长的真实守卫 |
| L75 | [有限能带的磁通算子值密度](work/lattice/spectral.md)与[等时磁通的快速 Fourier 下降](work/lattice/smooth.md) | L54、L64、L70–L71，外荷及实倾斜另用 S10 | 原 GG 配平点，固定 $k$ 枚线性无关的实光滑紧支水平窗。各整数荷能带 $[0,E]$ 压缩的联合谱密度按算子范数光滑，$\alpha$ 阶导数至多 $C_\alpha(1+E)^{(k+\lvert\alpha\rvert)/2}$。双侧传播 $0<R\le1$ 时以 $R^{-1}$ 代替 $1+E$ |
| L76 | [指定磁通值附近的短时核](work/lattice/packet.md)与[谱测量的短时精确常数](work/lattice/sharp.md) | L75、L70–L71、L54–L55、L59、L64–L65 | 同 L75，取有隙选族。真空及留有空带的正带荷准备在 $\sqrt t$ 窗内有协方差率 $M$ 的高斯增量极限。$R^{k/2}\lVert D_{b,R}(z)\rVert\to1/\sqrt{\det(4\pi M)}$，上界对全部 $b,z$ 一致，下界对固定 $b$ 在紧集一致 |
| L77 | [水平磁通的多时刻核和条件路径](work/lattice/path.md) | L75–L76、L54、L61、L65 | 同 L76。多时刻密度有高斯上界。每个指定初值均可取连续条件路径，时间缩短为 $t$、增量除以 $\sqrt t$ 后趋于双边布朗运动，指定两端按同尺度给布朗桥。未假定原过程有 Markov 性 |
| L78 | [多个磁通值的首次命中](work/lattice/hitting.md)与[单个水平磁通的局时](work/lattice/occupation.md) | L77、L75、L64–L65、L70 | 同 L77。$k\ge2$ 时指定点命中概率为零，固定时间内白化小球的命中首项只对真空给出。$k=1$ 时有联合连续局时，固定点有任意实指数矩，给定初值后路径和局时短时联合趋于布朗运动及其局时 |
| L79 | [指定磁通值的相互作用与能量](work/lattice/delta.md) | L75–L76、L78，静态质量另用 L62 | 单枚磁通的 $d_x=\delta(Z-x)$ 有无穷小型界。固定整数荷和 $x$，$\sigma=c_e^2\lVert\nabla f\rVert_2^2$，$\lambda\to+\infty$ 时 $H-\lambda d_x$ 谱底为 $-\lambda^2/(2\sigma)+o(\lambda^2)$，正端点板由局时指数给出。$k\ge2$ 时真空点值在原能量型域上无有界型延拓 |
| L80 | [单极曲率的局部比较](work/convex/patching.md)、[可变停止层](work/convex/surface.md)、[细管平移](work/convex/strip.md)、[单面分解](work/convex/split.md)与[固定物理盒中的两面估计](work/convex/upper.md) | L72–L74、D24、G44–G45、G50–G51、L45 | 同 L73 的原 GG、固定盒和有界非负质量增量。扣完整 Coulomb 能后 $H_q\asymp\exp(-\mathcal D(q))$，即使点在合并中也一致。并给减去确定联络的真实局部守卫。未由比较单独给出极限唯一性 |
| L81 | [配平点小体积与水平跃变](work/lattice/endpoint.md)及[逐站有界质量的实源估计](work/guard/source.md) | L54、L61、L73–L74、L80、G74、G27、G44 | 所述原 GG 周期近似和带荷条件律，荷可合并，热场与磁通的 $p$ 阶矩根由 $C\sqrt p$ 乘 $L^1$ 与 $L^{3,1}$ 测试范数和控制，允许再作固定实源改权。一般不能降到 $L^3$ |
| L82 | [齐次点单极、磁通与热场的联合分离极限](work/current/puncture.md) | L2、L45、L54、L80、G27、G59、G74、I4 的插值 | 实紧质量段，逐层单侧真空。按单点自能与逐荷指数定标，共同再抽，固定互异整数荷位置，全部重叠热和磁通源的整函数、接触、Ward、两类反射及分离点解析核。异号二点含正指数 $1/r$ 的奇性，无普通分布延拓 |
| L83 | [有隙基线的点单极算子和时间零跃变](work/lattice/monopole.md) | L80–L81、L54–L55、L61、G74 | 同列分离点词反射空间。两侧保留正时间时有稠定可闭的换荷算子，无穷远整数荷和水平磁通跃变。未在时间零给单极算子的普通定义 |
| L84 | [镜像荷表的局部配分与任意距离的上界](work/bound/chess.md) | L2、L37、L45、L72–L74、L80、G74、G30、D12，逐站上界另用 L11 | 原 GG，先送共同容许偶环面体积。总变差有界的中性荷表在任意位置含合点有 $e^{E(q)/(2c)}z(q)\le C\exp[-\mathcal D_{\le1}(q)]$，回路截到 $\epsilon^{-2}$。该上界允许实紧段逐站质量，固定胞宽的八胞局部配分比较取齐次非负有界增量 |
| L85 | [两侧留正时间的点单极有界](work/bound/sandwich.md) | L84、L81–L83、L54、L61、L11、G74、L2、G27 | 原 GG 齐次实紧质量段，固定插入荷 $l$，两侧传播至少 $a>0$。定标点单极从 $b$ 到 $b+l$ 的算子范数对全部整数 $b$ 一致有界。水平磁通跃变的范数误差为 $O(\sqrt\eta)$，零传播时可读有限能带矩阵元，非零荷无真空点向量 |
| L86 | [余因子的有限层读数](work/convex/readout.md)、[合并连续性](work/convex/merge.md)及[真实磁通源](work/convex/source.md) | L72–L74、L80、G44、G51、G76、D22、G74 | 非负紧段，所在固定盒内齐次，外部可非齐次。$R=e^{\mathcal D(q)}H_q$ 和同盒带磁通源的版本可连续合并，零增量及盒内齐次从零改权时极限唯一 |
| L87 | [耗尽零质量增量盒](work/convex/deplete.md)、[两质量的带荷热核](work/convex/chargepair.md)与[单极系数唯一性](work/convex/unique.md) | L86、L80、L45、G31 及其两质量核、G30、D19、G59 | 非负可微点 $t_N\to t$，任意偶正方周期聚点。扣完整 Coulomb 和磁行列式后的系数唯一，任意合并和位置连续，物理直径趋零时为一。另有单侧值及其热均值条件 |
| L88 | [实际点单极下热场与磁通](work/lattice/background.md)及[逐点定标和高能谱](work/lattice/point.md) | L80–L83、L86、G76、G74、L64、D22–D23、L45 | 原 GG 零增量配平点，实际带荷律只依赖极限的整数荷表。任意合并速度、局部实质量与磁通改权可取，分离点真实热磁通整函数全列唯一 |
| L89 | [用真空相位控制外荷联合律](work/current/swap.md) | G31 的两质量核、L87 的空间平均与热核、L81、G74 | 有序的逐站质量、同层极限，单位荷位置在互离盒内各自积分，条件特征值之差的平方积分至多是真空特征值差的常数倍。热磁通真空相同时带荷联合律也在位置二阶均值相同 |
| L90 | [负质量增量下的单极系数](work/convex/negative.md) | L86–L87、G74、G44、D22–D23、G31 | 纯配分的唯一性及合并扩到任意实紧质量段。所有 $t\le0$ 可取任意趋近的选温和任意偶正方周期 |
| L91 | [正时间传播中的范数合并](work/bound/fusion.md) | L84–L86、L74、L82 | 非负紧质量段，共同容许周期。按各簇自身的 Coulomb 和定长回路补偿后，单极在正余量的板上按全扇区算子范数合并，给连续精确融合系数 |
| L92 | [合并传给全部热磁通源](work/current/merge.md) | L82、L45、L81、L86、L90、反射正性 | 齐次逐层单侧真空，纯配分余因子的无源连续性足以使自身归一的带荷联合律在任意合并下连续。只用真实点单极的镜像平方和外部的局部测试 |
| L93 | [一般质量下带荷联合律的唯一性](work/current/unique.md) | L87–L90、L92、G31、G74、L81–L82 | $P$ 可微、任意偶正方周期、$t_N\to t$。任意合并的有界整数荷表，热场和磁通全源联合律、分离点单极响应全列唯一。另有两份单侧律及其热均值判据，未认定折点中间值 |
| L94 | [同总荷替换与全距离比较](work/match/exchange.md) | P14–P15、D47–D49、D55 的局部交换、G51、G74、G78、L84、L90 | 原 GG 逐层单侧真空，实紧质量段。在单位荷定标平台有一致正下界的列，任意固定整数中性表在所有位置有 D51 的两面比较。充分大正质量门槛可取为同一个，与荷数无关 |
| L95 | [互离中性荷表的乘积上界](work/lattice/array.md)、[正时间点单极板](work/lattice/bounded.md)与[缩小荷盒的代价](work/lattice/shrink.md) | L72–L74、L80、L83、L88、L20、L59、L44 | 每层先送体积，$m$ 份固定余量的互离有界中性表，逐盒扣除完整 Coulomb 能及磁行列式后带盒外真面源的配分至多 $C^m e^{\lVert v\rVert^2/2}$。配平点按 $r$ 同缩时每盒常数及固定荷点板范数均至多 $\exp(C_\eta r^{-1-\eta})$，$\eta>0$ |
| L96 | [实时间点单极和磁流](work/lattice/real.md)、[横向反射给出的局域性](work/lattice/causal.md)与[局部磁荷旋转](work/lattice/ward.md) | L95、L88、L54–L55、L57、L61、L65、L81、L83 | 普通 GG 配平点，时间 Gevrey 阶 $1<\beta<2$。点单极、磁流和热场在共同能量域上满足 $\lvert\Delta t\rvert<c_0\lVert\Delta x\rVert_\infty$ 的局域性。覆盖支撑的局部磁荷生成相应整数相位旋转，未确定最优传播锥 |
| L97 | [带点单极的共同循环空间](work/lattice/cyclic.md) | L96、L95、L88、L54、L59、L61、L81、D5、L37 | 同 L96。任一非空实时间开集内的场多项式作用于真空，或作用于任一固定整数荷扇区的共同域向量后取线性包，均在全体点词扇区直和中稠密 |
| L98 | [交替荷串的短时间范数](work/bound/alternating.md)与[点单极的两侧能量代价](work/bound/energy.md) | L95、L85、L72–L74、L80、L83–L84、L88、L90、L45、D12、G46 | 配平点，固定非零整数荷 $l$，$A=\pi l^2/e^2$。全扇区直和有 $r\log\lVert B_l(r,x)\rVert\to A\log(2)/2$。两侧各加 $(1+H)^{-p}e^{-\lambda\sqrt H}$ 后有界当且仅当各侧分别满足 $\lambda>\sqrt A$ 或 $\lambda=\sqrt A$ 且 $2p>\Delta_l+1/4$ |
| L99 | [实时间单极的临界测试阶](work/bound/beurling.md) | L98、L96、L91、L85 | 同 L96，时间测试扩至二阶 Beurling 类，允许点单极取固定空间点，保留局域性与局部荷作用。仅满足某个二阶常数时，对文中单边窗 $u_{\sigma,b}$，非零荷 $l$ 的任一非零有限能带输入有输出向量恰在 $2\sigma>A$ 或 $2\sigma=A$ 且 $b>\Delta_l-5/4$，$A$ 同 L98 |
| L100 | [点单极的极分解与高能波包](work/bound/polarity.md) | L91、L54、L81–L85 | 有 L91 合并及时间零磁通和谱锥的点词空间。两侧留正时间的非零荷点插入单射且像稠密，极部分酉地换荷。固定右侧时间，左侧取 $t/2$，有限能带输入经极酉后，$t^{3/2}(H-A/t^2,P)$ 有协方差 $\operatorname{diag}(2A,A,A)$ 的高斯极限，$A=\pi l^2/e^2$ |
| L101 | [任意实时间小盒中的酉换荷](work/bound/unitary.md) | L96、L88、L54、L57、L59–L60、L66、L83 | 同 L96。每个有界开盒内用线性场酉群和单位点单极涂抹的极部分生成的代数含酉算子，将各扇区 $b$ 送到 $b+1$，同时交织该锥外全部磁流及热场酉群。未给两盒的完整场代数强局域性 |
| L102 | [任意偶周期的外部权与守卫](work/convex/period.md)及[细管外原格律的合并](work/convex/thermal.md) | D19、D24、L64、L72–L74、L80–L81、L86、L90、G26、G30、G44、G50–G51、G74、G76 | 每层先送任意偶正方周期。逐站实紧质量段有带荷守卫及热磁通矩界。齐次质量下，同一周期列上共同紧支、总变差有界的中性表趋向同一弱极限时，余因子与联合母函数之差趋零。固定标签子列上，连接树的固定宽管外原格律按总变差合并 |
| L103 | [保留共同外部变量的位置界](work/convex/transfer.md) | L102、G80–G81、L80 | 同 L102，质量在荷点和测试所在的扩大盒内齐次。保留盒外任意 $[0,1]$ 值原格读数时，联合母函数及固定阶导数仍有 $1/1024$ 阶位置界。可取同一耦合使外部配置不等的概率至多 $C\lambda^{3/2048}$ |
| L104 | [任意偶周期的带荷端点](work/convex/endpoint.md) | L102、L87、L89–L90、L93、D24、G26、G31、L11 | 齐次 $t_N\to t$，若无荷热均值密度趋于 $-2eP'_\sigma(t)$，则 L102 中任意弱收敛中性表的余因子与热磁通联合母函数及固定阶导数趋于对应单侧值。未给真折点两端之间的唯一性 |

## P 两侧比较

| 编号 | 结果与推导 | 直接依赖 | 条件或范围 |
| --- | --- | --- | --- |
| P1 | [全尺度匹配的必要条件](work/match/scale.md) | S5、G1。质量部分用 G2 或 G4 | 互离完整四点匹配强制 $e^2 L\to\infty$ 及 $ML=O(1)$。固定深 Higgs 窗不相容，未排除临界红外对偶 |
| P2 | [排除分离独立增量，中心化字符的反射态非零](work/match/noise.md) | S5 的镜像几何、S3 | 任一有分离磁见证且真空特征极限在零连续的列，无需流矩。字符匹配也要求 $ML=O(1)$ |
| P3 | [无序 XY 横向系数](work/gauge/susceptibility.md)与[共同的长波涨落](work/gauge/infrared.md) | S3、M1、S5、G2、G4、G6 | 长度各取 $L=\lambda\Xi$，共同放大 $\sqrt\lambda$，得白噪声旋度。未放大同趋零 |
| P4 | [四阶响应的低频阶数](work/gauge/quartic.md) | P3 的聚簇、G8、D3、XY 双副本与局部环 | 固定参数，区分非零四阶累积量与低频首个非零阶 |
| P5 | [单一方差与分离流二点的无限总谱重](work/match/pair.md) | B2 的逐温度转移、B4、S5 的磁见证 | 只须一个非梯度窗实际方差有界。在正下密度短尺度累积质量至少线性。分离二点匹配已要求 $e^2L\to\infty,ML=O(1)$ |
| P6 | [一对平坦镜像与分离二点的计数](work/match/flat.md) | B4、P5 的磁计数及单键传递、联合谱锥 | 只检验一对沿平面接触且各阶平坦的窗有界，无需方差界。另用严格分离窗的匹配得到 P5 的长度限制 |
| P7 | [抵消差的正下界和有限 Taylor 系数的长度无关检验](work/match/moment.md) | B4、B10、P5、G4 | 有磁见证则两倍率差有正下极限。实际有隙且四次动量系数有界时，仅比较有限个高阶系数即可排除任意给定 $e^2/M$ 上限 |
| P8 | [严格分离二点与磁原点质量](work/current/atom.md) | B26、P6 的法向窗、S5 的磁见证、G1 | 仅逐个匹配一组严格分离镜像对。$e^2L$ 有界迫使磁二点有原点质量，余量的半径衰减达任意小于 $1/6$ 的正幂。因此无磁接触列必有 $e^2L\to\infty$ |
| P9 | [单窗稀疏高阶检验](work/match/order.md) | I30–I31、G1、D11。复返另用 A5 | 柱界和有界缩放质量。任给 $d$ 和起始阶，单个有旋窗的 $2d$ 的全部充分大倍数阶累积量匹配即迫使 $e^2L\to\infty$。在有界范围内给定量有限阶差异 |
| P10 | [无序侧与有限横向系数侧的长波比较](work/match/finite.md) | P3、I43、G63 | 固定无序 XY 或柱界下有限正缩放质量的连续净流。与任一有限横向系数的连续单侧真空比较，唯一长度比、有限维二阶 Wasserstein 收敛，允许从左逼近 |
| P11 | [有序侧整数荷与长波磁通的联合对应](work/match/ordered.md) | L1–L2、L40、L63、G59–G61、XY 有序态分类和联合低频公式 | 有正磁化的固定 XY 与大正物理质量的固定充分细 GG 层。互离远端归一整数荷为共享 Haar 相位各幂，独立于横向高斯流，保留全部重叠流窗。允许选对角列 |
| P12 | [单个细胞的整数磁荷与全部复流源](work/match/site.md) | L23、L27–L28、L30、L34–L36 的高斯平移与平行标签 | 周期二次势，$P_*=R^4$ 或 $e^R$。固定多个中心细胞各自放任意整数荷，按荷平方去自能。真实细面扣除块内接触或直接作局部投影后，复紧集与余弦平行标签比较，允许固定质量窗 |
| P13 | [真整数荷和两种正磁通读数，独立的 Maxwell 噪声](work/match/split.md) | P12、S11–S13、L36 | 同 S12 及 P12，临界 $\tau=0$。中心单极按真谐波单位，穿面与局部投影读数趋于同一净流。真实逐细面剩余除以 $\sqrt{ck/R}$ 后为独立白噪声旋度，方差系数是单位方形的扭转函数积分。含重叠复源及分布收敛 |
| P14 | [远距整数荷的相位因子化](work/match/plateau.md) | L40、G59、L84–L85、D51 的上界、I4 的差分 | 原 GG 实紧质量段逐层单侧真空。最小物理点距 $D\ge1$，逐点定标的整数荷矩与零能投影乘积之差至多 $C_{\eta,\boldsymbol b}D^{-1+\eta}$，不要求正平台 |
| P15 | [多单极与长波磁通的联合因子化](work/match/remote.md) | P14、L82、L84–L85、L92、G59 | 同 P14，$D,L\to\infty$ 任意相对速度，允许同时去格距。单极矩的投影因子化保留所有重叠长波磁通复源及固定阶导数，允许多枚荷缩到同一长波点 |
| P16 | [连续端点上的有序侧联合极限](work/match/phase.md) | P11、P14–P15、L93–L94、D49–D51、G55、G60–G61、L11 | 原 GG 任一连续单侧真空。正平台的整数组成子群，非平凡时 $w>0$，在该群上与有序 XY 有共同的独立相位和横向高斯律。所有足够大固定质量均含全部整数荷。任意同时伸缩版等价于定层零动量系数收敛 |

## 交接

单流配对、互离多流、含接触的扭转导数与磁局域算符分开记录。M16 给出把 M1 的等号带过格距极限的一项充分条件。规范侧的比较须使用单位电荷联络，区分固定耦合的连续极限与后续红外极限。L27、L30、L33 的格点作用与 D22 的参数族有不同的质量、耦合和正则化。
