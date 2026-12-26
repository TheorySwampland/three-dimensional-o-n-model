# 粒子–涡旋对偶研究结果清单

[研究入口](ENTRY.md) · [既有输入与固定版本](input/README.md) · [主要结论与边界](output/status.md)

目标是同一处方下三维余弦 XY 的单位内部荷与一份单位电荷标量 QED₃ 的单位磁通对应。取自由磁化率端点 $\beta_\chi$，先热力学、后格距。规范侧取正定向 $(0,1,2)$，时间为 $2$。**完整对偶仍未建立。** 新推导均待复核。

## 依赖图

每一行是一个节点。按主题设表，编号固定，回溯时按第三列查直接上游。外加条件单列，不能由箭头自动取得。在同一温度、归一、状态和子列上满足全部前提才能合用。标为“引用”的节点保留来源自身的证明状态。

[S 单流与荷](#s-单流与荷) · [B 正距两点](#b-正距两点) · [I 多流与局域性](#i-多流与局域性) · [A 稀疏选列](#a-稀疏选列) · [H 外壳与荷谱](#h-外壳与荷谱) · [M 质量与阈值](#m-质量与阈值) · [T 温度形变](#t-温度形变) · [R 径向识别](#r-径向识别) · [G 规范场与响应](#g-规范场与响应) · [D 反项与连续极限](#d-反项与连续极限) · [L 格点对偶](#l-格点对偶) · [P 两侧比较](#p-两侧比较) · [U 大磁荷与单点定标](#u-大磁荷与单点定标)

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
| S14 | [多尺度球壳净流上界](work/current/adaptive.md)与[磁径向大荷谱底的下界](work/current/rung.md) | I61、I37–I38、I40、I44、M13、XY 共形子列的纯荷词检测 | 自由临界 XY，标准柱曲率一致界和一条共形磁子列，$1/2<\Delta<1$。任一同列真流的平面压强给 $\liminf_{k\to\infty} L_k/k^{3/2}\ge 2/(3\sqrt{12\pi\underline c})$，$\underline c$ 是 $G(u)/u^3$ 向零的对数平均下极限。不需径向谱紧或投影取等 |
| S15 | [正场方片与球壳传播](work/current/cap.md)和[磁径向大荷的精确主项](work/current/stereo.md) | S12–S14、I37–I38、M16 的方片、XY 单盒预测与荷底凸性 | 同 S13。纯磁径向荷底满足 $L_k\sim a_* k^{3/2}/\sqrt{4\pi}$，其中 $a_*=2/(3\sqrt{3c_*})$，$c_*$ 为同列实际净流的平面三次压强系数。相邻谱底差和对偶主项亦确定，不给下一阶 |
| S16 | [一条共形磁子列的径向大荷量级](work/current/carpet.md) | S14、S15 的几何、M84–M85、XY 荷底凸性 | 同 S14，无单盒预测。$L_k\asymp k^{3/2}$ 且相邻差 $\asymp\sqrt{k}$，$\sqrt{4\pi}L_k/k^{3/2}$ 上极限不超过单位面密度的可见宽板费用 |
| S17 | [正负大荷间的一层径向偏置](work/current/cylinder.md)和[真实净流集中与偏离费用](work/current/flux.md) | S11–S15、I61、XY 最低标量的同号制备 | 同 S13，固定两点的 $k,-k$ 真谐波带荷律。$X/k$ 在速度 $k^{3/2}$ 指数集中到 $\lvert\nabla p\rvert\nabla p/(4\pi)$ 的单位通量场，$p$ 为两点距离比的对数，包含穿点和重叠窗。整个球面强分布的闭集上界用三半次费用减去均值处切平面，尚未证一般开集下界 |
| S18 | [一次流投影与大荷精确首项](work/current/projection.md) | M91–M92、M90、S14–S16、I38 | 同 M91，沿一条满足单流实现与投影取等的列即有 $G(u)=c_*\lvert u\rvert^3$ 与 S15 的精确大荷主项。无需全格距或单盒预测，未认同真谐波 |
| S19 | [逐枚移动远端](work/current/relay.md) | XY 全格距共形磁极限、标准柱、正场环检验、同号底层、开迹双访及低于 $k$ 的归纳假设 | 任意 $k\ge2$，低阶真荷与磁空间最低标量对应时，每固定 $T\ge1$ 有 $\liminf_R u_k(TR)/u_k(R)\ge c_k T^{-L_k}$，常数不读倍率。没有对未识别的第 $k$ 荷使用共形变换 |
| S20 | [两团真荷与单镜取等](work/current/crown.md) | S19、XY 硬端替换和差荷表行列式 | 同 S19，$L_{k+1}+L_{k-1}>2L_k$。同号团两端角系数给总荷的精确幂次上界，真 $k$ 荷与真 $k-1$ 荷加一枚普通磁腿的反射面积平方按严格荷曲率消失。得 $u_k$ 倍率极限 |
| S21 | [逐荷归纳和全部真谐波](work/current/fusion.md) | S19–S20、XY 单镜传整壳、荷曲率、正场贯穿。接触另用 S11–S13 的识别法、R16 的制备、S17–S18 | 非零全格距共形磁极限加正场压强检验已给柱界、底层实现及严格曲率。得所有固定整数荷的真谐波联合分离核，另见 XY 同号树。含流时按所用单流实现逐聚点 |
| S22 | [正场屏蔽与精确大荷首项](work/current/positive.md) | M99、S14、S16、M85、S15 的差分，真谐波另用 XY 全荷严格凸性与同号树或 S21 | 一条非零共形磁子列，$1/2<\Delta<1$，临界整格中间正场检验。得 S18 的同列三次压强及大荷首项，不要求单流投影取等。磁极限为全格距时同时辨认真整数荷 |
| S23 | [一层正纵场的径向反号奇收缩](work/current/odd.md) | S12 的条件、XY 零场单镜配准、横向小穿越、条件 FK 链、正场分片 | $d$ 厚的柱段中心加 $H$ 倍纵磁窗，按真空场期望归一。内部共轭奇空间的转移范数至多 $\exp(Cd^{-2}-cdH^{1/(3-\Delta)})$，同时给齐次纵场横向质量的自然尺度 |
| S24 | [相邻荷跃迁的逆多项式界](work/shell/adjacent.md)及[薄层到严格球面的同号反射](work/shell/thin.md) | S12、XY 球芽分隔与双磁模板、差荷交换、同号实稳定性 | 同 S12，相邻荷单磁腿三点 $f_j\ge c(1+L_j)^{-p}$。$k$ 枚同号腿对 $\bar O_k(\infty)$ 的半径一球面平均控制厚度 $d\le k^{-4}$ 的同心薄层平均 |
| S25 | [高荷最低态对普通球面源的投影](work/current/overlap.md) | S12、S15、S23–S24、Lee–Yang 交错与真实伙伴分组 | 同 S12，单位球面上 $k$ 枚普通正磁腿对单位二点的 $\bar O_k(\infty)$ 的配对，按独立均匀面积积分为 $B_k$，有 $\lvert\log B_k\rvert\le C k\log(2+k)$。先在任一固定荷下去格距 |
| S26 | [实流偏置段的算子界](work/current/segment.md) | S11–S13、S17 的单层迭代、XY 背景 Wick 和带缓冲磁点 | 同 S12。净荷 $k$、至多 $3k$ 枚普通腿制备的闭线性包上，$\sqrt k F$ 偏置的长度 $d$ 径向传播范数至多为 $\exp(k^{3/2}(K(F)-d l_*+o(1)))$。含反荷和双份同号表的端态也适用 |
| S27 | [两次定向数内积移端](work/current/bridge.md) | S26、S25、S11–S13、XY 双副本定向与最近点积分 | 同 S12。真实 $k,-k$ 两点的对数增压下界由两端共用球面标签的积分和三份径向段上盖控制。先按薄体层送格距再取零厚度 |
| S28 | [同号磁词与中央倾斜的容量](work/insertion/polar.md) | S12–S13、S25、I74、实稳定性 | 两侧同号多项式的系数收缩只损失多项式因子。取 I74 输入时，两张均匀球面边缘给带任意 $\sqrt k F$ 偏置的共同积分下界 |
| S29 | [球面上真大荷对的完整净流大偏差](work/current/deviation.md) | S17、S25–S28、P19 的截面截断公式、I74 | S17 加非高斯及自由域旋转夹逼。球面强分布拓扑下，$X/k$ 在速度 $k^{3/2}$ 有 S17 费用的完整好大偏差。任意穿点或重叠的实偏置给精确主项，归一后指数集中于唯一极大场 |
| S30 | [任意硬角界面与球面最低层](work/current/boundary.md) | S12、S15、真实明腿配对、单盒强分离核与球面磁芽 | S12 下，外球任意真角给定时，内球任意磁点词的条件均值模的格距上极限至多是内球径向范数乘 $\exp(C\eta^{-2})$，$\eta$ 为相对球隙。常数独立于荷和腿数。球面单位底态的真磁上确界至多 $\exp(C(1+L_k)^{2/3})$ |
| S31 | [任意远端角条件下的三次压强上界](work/current/wall.md) | S12、S15、S30 的钉扎密度、I55 的有限图比较、I35、I37、单盒强分离核 | 同 S12。紧支实窗 $F$ 离给定角表有统一正隙，先去格距再送 $s\to\infty$，倾斜 $sF$ 的条件配分比对数模上极限除以 $s^3$ 至多 $c_*\int\lvert F\rvert^3$，无需自由域旋转 |
| S32 | [有限个点荷的三半次费用](work/current/end.md) | P19 的截面截断、S17 的切平面下界、紧支散度解 | 任意中性实荷表，逐端扣除 $l_*\lvert b_i\rvert^{3/2}\log(1/r)$。有限部分在强分布拓扑有紧次水平集，三次势与三半次场精确对偶，极大场唯一。给出端部径向逼近和共形变换律 |
| S33 | [大荷同阶增长的多点联合核](work/current/pole.md) | S12–S15、S25–S28、S30–S32、I75 | 固定有限互异点，$\sum n_i=0,\ n_i/k\to b_i\ne0$。真点荷单位核加 $\sqrt k F$ 实净流源，$F$ 避开各点。$k^{-3/2}$ 倍对数趋于 S32 对偶值。上界用 S12，下界另取 I75 输入。包含三个可比大荷的纯磁核 |
| S34 | [多点大荷的球面净流与全部实偏置](work/current/many.md) | S12–S13、S17、S29 的开集证明、S30–S33、I81 替换 I75 的容量输入 | 仅 S12 三项。固定有限互异点，$\sum n_i=0,\ n_i/k\to b_i\ne0$。任意球面光滑实窗，含穿点及接触。$X/k$ 的未归一律在球面强对偶有速度 $k^{3/2}$、费用 S32 的完整上下界。归一及倾斜后指数集中并有全矩，特例 S29 免去自由域旋转与额外非高斯 |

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
| B48 | [温度场与真二荷的联合旋转](work/separation/replica.md) | B40、B43、I4、I6、半周偶模板支配、留隙预测与标量长行估计 | 真二荷纪录列，齐次 $0<\beta_R\le\beta_\chi$，无须柱界。一荷、真二荷及按 $\Gamma_R$ 归一的中心化有界半周偶且立方对称局部模板，每份联合矩极限在重叠窗上有 $O(3)$ 协变与局域标量重构，允许模板极限为零 |
| B49 | [近邻能量的临界单位与有限窗展开](work/separation/caloric.md)及[从较热参考态恢复热磁矩](work/separation/undo.md) | B48、B40、B42、B47、T1、近邻能量协方差与局部移荷 | 无须柱界。共同复返列上，体压强 $P$ 或恒零，或每个 $t>0$ 均正且两端有 $P(t)=t^{3/(3-y)+o(1)}$。任一有限 $T$ 的共同弱聚点经有限盒热改权再耗尽，可恢复 $0\le t\le T$ 的一荷、真二荷和温度场全部混合矩，未给真二荷律的唯一性 |
| B50 | [以单圈切口识别临界热信号](work/separation/response.md) | B49、B43、B40、B42、单圈实际时间与步数比较，流的推论另用 B44–B46 | 同 B49，体压强不恒零等价于临界中心化温度场非零，也等价于各有限剂量上每个非负非零光滑紧支温度窗均非高斯。零分支中整空间有界升温保留两种磁矩，齐次正剂量有 $Rm\to0$，两种归一磁化率均发散 |
| B51 | [每个正易轴窗对升温的严格响应](work/separation/probe.md) | B49–B50、B40、B44–B46、T19、半周偶读数比较 | 另加 B44 的柱曲率尾部下密度条件。热信号非零时，真二荷的任意非负非零光滑紧支易轴窗对数增压对每个 $u>0$ 随升温剂量严格下降。两固定剂量之差在 $u\to\infty$ 时为 $u^{3/(3-y)-1+o(1)}$，未指定严格变化的偶矩为二阶 |
| B52 | [单一二点窗的热取等判据](work/separation/equality.md)与[一处正距取等时的全对易](work/separation/depth.md) | B43、B48–B49、I6、I9，严格性另用 B44、B50–B51 | 无须柱界。一荷或真二荷在两剂量的一处正距二点相等，则该段各剂量的温度标量与对应磁标签在共同域上全对易，混合矩因子化。加 B44 的零散柱条件和非零热信号，真二荷二点在每个正距均随剂量严格下降 |
| B53 | [逐点热斜率与整段严格性](work/separation/slope.md) | B52、B47–B49，临界端点另用 B44、B46、B51 | 一荷和真二荷分别二分。或全部非负剂量的纯磁矩不变且热磁矩因子化，或任一正剂量及正距离紧段的二点有统一正下降斜率下界。加 B44 后下界可含零剂量，真二荷严格分支恰对应体压强不恒零 |
| B54 | [有旋窗的温度严格性与纯流接触](work/separation/strict.md) | B44–B47、B49、B52、A1、G5、相位单调性 | B44 的共同列上，或全部紧支有号改温及整格有界升温的纯流响应含接触均不变，或每枚实光滑紧支有旋窗的完整流方差在有限剂量段有严格正下降斜率下界。后一分支的分离二点能区分任意两剂量，未证与真二荷严格分支相同 |
| B55 | [热流二点的短距下幂与有号质量谱](work/separation/ultraviolet.md) | B54、B47、P5、H5、B44–B46、B51、R15、A1 | B54 的严格分支，选列再保留临界局部热导数。两有限剂量下有旋窗缩到 $s$ 时方差之差介于 $c_\epsilon s^{3-y+\epsilon}$ 与 $C_p s^p$，$\epsilon>0$、$1<p<\min(2\gamma,3-y)$。两质量谱差的总变差在高质量端每个 $\alpha>2-y$ 阶矩均无穷 |
| B56 | [两种磁场的短距热差](work/separation/difference.md)与[原格碰撞处强收敛](work/separation/strong.md) | B40、B42–B43、T1、I4、同号点裂与位移插值 | 保留同号点裂的共同复返列，无须柱界。有限闭剂量三角形上，一荷二点差含原点局部一致收敛且极限在原点为零，真二荷差局部强 $L^p$ 收敛，$1\le p<3/\sigma$、$\sigma<3/2$。一荷核有变化时质量谱差不能至多一次变号 |
| B57 | [一荷与真二荷热差的高频符号](work/separation/sign.md) | B56、B44、B53、B47、B55、B51 | 加零散柱条件并共同选列。两剂量按较冷减较热取二点差，在相应磁标签严格变化的分支，一荷 Fourier 差在任意高频仍有负值，真二荷差仍有正值。未给最终单号，未排除一荷全不变的分支 |
| B58 | [分离流的热差与正权齐次平均](work/separation/annulus.md) | B55、P5 | 同 B55 严格分支。所有有旋窗的短距方差差有共同的对数比下极限 $1<d\le3-y$。完整协方差差在原点局部可积且无残余接触，存在趋零半径列使两种轴向差在同一距离均正，切向与法向之比趋于 $(2-d)/2$，另有正权尺度平均的齐次极限 |
| B59 | [任意远层的真二荷质量微分界](work/separation/residue.md)与[质量开口时普通磁场的可见性](work/separation/open.md) | M1–M4、M10、M12、M49、M55、B42–B44、B47、B50、真二荷远端比较 | 自由 XY，$0<\beta<\beta_\chi$ 且 $mR$ 有界，几乎处处 $0<-m'(\beta)/a(\beta)\lesssim\sqrt{R^3Y(R)}/X(R)$，$a$ 为远层原子权。同 B47 的真二荷剂量复返列，若一处原格缩放质量有正上极限，则紧剂量段一致趋于普通磁场可见质量，所有正剂量均严格正。无需柱界，谱底原子另用接线界 |
| B60 | [单态热标的磁近似与真实质量](work/separation/transport.md)及[临界投影取等向全剂量传递](work/separation/restore.md) | B59、T7、T14、T18、T25、M2、M4、M17、M49、M53、R18–R19、R31、任意给角的中性预测和临界单镜至整壳的预测 | 自由 XY，临界柱界、热标尺度 $d_0<2$ 及同列质量收敛。若 $0<\mu(t)<\mu(T)$ 且该段上一枚中心热标在壳预测的一阶范数中可统一以磁多项式逼近，则 $M(t)=\mu(t)$ 且谱底有原子。R18 的共形及热磁输入加临界热标磁投影取等，足以在每个有限剂量段得到该逼近 |
| B61 | [整张单层角表的热连续性](work/separation/slice.md)与[小片反射及隔层检验回到临界](work/separation/retreat.md) | T7、T13–T15、T18、T25、M41、I7、四臂 Hellinger 界及单镜至整壳传递 | 自由 XY，临界柱界和热标尺度 $d_0<2$。有限升温剂量段，半径 $r\le R$ 的单层全部原角边缘的 Hellinger 距离为 $O((r/R)^q)$，$1<q<\min(2\gamma,3-d_0)$。满足所列振幅、二范数和远镜下界的小片读数可在中间尺度重标，使反射范数和隔层检验传回临界 |
| B62 | [单磁层原子消失时的不可见带荷点](work/separation/shadow.md) | B61、T14、M4、M49、M55、I7、分离预测和反射奇偶分解 | 自由 XY 临界柱界，$Rm_{\rm ax}(b_R)$ 有正下界和有限上界。若 $Ra(b_R)/X_R\to0$，子列上存在尺度 $n\to\infty,\ n=o(R)$ 的一荷小片读数，正时间范数趋一，相对壳距 $h$ 的预测一阶范数至多 $C/h$，对全部分离磁点词不可见。加有限热剂量及 $d_0<2$ 则同一结论也在临界成立，未认定为维数一初级场 |
| B63 | [以临界真壳的第二个一荷特征值检验磁质量](work/separation/rank.md) | B62、真壳四臂估计和空间奇偶分解 | 同 B62 的有限热剂量与质量范围。另有 $G_c(2ne_1)\gtrsim v_n^2$ 且 $v_l/v_n\lesssim n/l$ 时，若 $\liminf_{K\to\infty}K^2\limsup_{n\to\infty}\lambda_2(S_{n,K})=0$，则 $a(b_R)\asymp X_R/R$ 且 $\chi(b_R)\asymp X_R$。缩放质量趋于 $\mu>0$ 时普通磁场在 $\mu$ 有谱底原子，未证特征值条件 |
| B64 | [一次齐次正场增量识别零场质量](work/separation/cavity.md)及[有限截面的首态投影](work/separation/tube.md) | M4、M6、M21、M49、M90、正场响应与一荷转移谱 | 自由 XY，$0<b_R<\beta_\chi$，$Rm\to\mu>0$。固定 $H>0$ 下 $h=H/(R^3v_R)$，若 $\liminf R(m_T-m)>0$，则任一磁收敛列有非零分离二点及 $M=\mu$，谱底原子另需柱界。有限连通截面 $\Lambda$ 上若 $Rm$ 有正下界和有限上界，$R(m_T-m)\ge\eta>0$，则零场首态权满足 $h^2\lvert\Lambda\rvert R^2 a\ge c(1+h^2\lvert\Lambda\rvert R\chi)^{-C}$ |
| B65 | [质量塌缩时的热磁幂下界](work/separation/nearzero.md)与[位移矩检验](work/separation/moment.md) | B64、M4、M21、M38–M39、滑动红外比较 | 同 B64 的自由 XY 纵场尺度，只需 $Rm_T\ge a>0$。若 $Rm\to0$，同列磁聚点的轴核在整数 $L\ge2$ 有 $cL^{-10}/\log^{14}(2L)$ 下界，可见质量为零。若按临界盒和归一的热磁位移测度有局部弱极限，$\liminf Rm>0$ 等价于极限有某个有限的 $1+\epsilon$ 阶矩，无需柱界 |
| B66 | [质量分离时平面片与磁真空的张量积](work/separation/tensor.md)和[任意局部低能态上的磁插入](work/separation/factor.md) | M16、M4、M49、M57、I7、正场响应与分离预测 | 自由 XY 临界柱界，$Rm\to\mu<\infty$，普通磁场可见质量 $M>0$，可为无穷。严格分时磁词减真空传播后在局部制备的 $H<M$ 带内压缩为零。其真空正交部分与磁真空表示的张量积等距嵌入磁空间的正交补。若 $M>\mu$，附加因子含谱端为 $\mu$ 的正负一荷，未断言整个共同空间分解成张量积 |
| B67 | [热磁两种真空配对](work/separation/wick.md)和[真实升温的单磁可见性](work/separation/thermal.md) | T3–T4、T7、T14、T25、M20、B61、I7、自由盒的外部预测和红外比较 | 自由 XY 柱界，热单标 $d_0<2$。紧支改温和磁源各自减去当温二点后有复紧集上一致界，无需磁尺度上指数。任意固定一对非负非零磁窗的定标配对沿子列趋零，在临界和 $0\le\beta_\chi-b_R\le L/T_R$ 的实际温度下等价，含夹在两者之间的非齐次表 |
| B68 | [自由环混合压强保留首态](work/separation/wall.md)与[整格检验的放宽](work/separation/full.md) | B67、M2、M4、M13、M16、M20、M49、M55、M94、M99、T14–T16、自由环全正密度和单腿替换 | 自由 XY，$0<rm\le C_0$。中间环的非负纵场总量至多 $H/v_r$，若实际温度下整格全正混合压强低于固定门槛，则 $a(b)\ge c H^{-2}r^2v_r^2$，无需柱界。临界柱界下带孔自由环也足够，另有热单标 $d_0<2$ 则可将临界的有界剂量检验传至紧升温段，无需 $\Delta_*<1$ |
| B69 | [正场增隙和整层原子](work/separation/slab.md) | B64、B68、M2、M13、T16、外部预测与正场响应 | 自由 XY 临界柱界，$0<c_0\le Rm\le C_0$，$h=H/(R^3v_R)$，$0<H\le H_0$。若 $\eta=\min(1,R(m_T-m))>0$，原格整层原子有 $a(b)/(R^2v_R^2)\ge c\exp[-C\log(2/\eta)/\eta]$。未证某个固定剂量必给正的缩放增量 |
| B70 | [可见质量偏大与自由矩形柱简并](work/separation/crossing.md) | M84、M93、M13、I33、I38、正首向量和绕圈估计 | 自由 XY 临界柱界，$\beta_\chi/2\le b_R\le\beta_\chi$，$Rm\to\mu<\infty$ 且磁矩收敛、分离磁二点非零。矩形柱内正窗的可见一荷底等于某次相邻真荷能量差。若 $M>\mu$，每个充分大 $q$ 在边长均为 $\sqrt q$ 阶的一族矩形中，荷 $q$ 首态与次态之差按物理能量计的下极限为零，简并形状投影含一整个宽度区间 |
| B71 | [加入净流和温变后的非零荷谱底](work/separation/sector.md) | B67、I3、T14、M4、M13、M16、M84、带场配对 | 自由 XY，$Rm\to\mu<\infty$，普通磁矩已有极限且相应联合解析反射空间已构造。在磁场加任意多流、紧支温变或两者的联合真空空间，每个 $q\ne0$ 的谱底仍为 $\lvert q\rvert M$，允许 $M=\infty$。含真实角流且有柱界时中性去真空底为 $2\mu$。未加入一般格距依赖的角片 |
| B72 | [中心化磁偶极乘流的近似](work/separation/mixed.md)与[自由柱全部荷谱底](work/separation/jump.md) | R38–R40、R15–R16、M84–M85、M91–M92、I3、I7、H1、B67 | 临界自由 XY 标准柱界、同列共形磁矩、$1/2<\Delta<1$、磁应力四点 $B>0$ 及 $Dj=2j$。一流两磁可在壳预测中逼近原流，允许纯磁空间外的维二初级。临界或另取 R15 有界热剂量及 $d_0<2,\Delta_*<1$，$Rm_{\rm ax}\to\mu<\infty$ 时各固定宽度及 $q\ge1$ 有 $R E^{\rm fr}_{q,R}(K)\to e_q(K)$，故 $I_{\rm mag}=G^*$、$M=\mu$ |
| B73 | [真实单磁原子的保留](work/separation/residue-flow.md)及[短距极限的有限精度检验](work/separation/lens.md) | B72、M1、M13、M41、M49、M53、M55、M92、T7、B69、I7、H1、小接线严格幂 | 同 B72 实际升温，$0<c_0\le Rm_{\rm ax}\le C_0$ 时原格零横动量层原子 $a(b_R)\asymp R^2v_R^2$，$\chi(b_R)\asymp X_R$，正质量极限保留正原子。另在 $s m_{\rm ax}\to0$ 时，只用柱界、同色互离二点趋于正指数幂律及一流两磁壳预测误差 $O(h^A)$，$A>100/(2\gamma-1)$，$\gamma>1/2$ 为小接线指数，即有 $\liminf a(b_s)/(s^2 v_s^2)>0$ |
| B74 | [小热剂量下互离磁窗与流窗的临界极限](work/separation/tangent.md) | T12、T14、I4、I7、H1、B67 | 三维自由 XY 的临界标准柱界及 T14 热单标条件 $d_0<2$，$b_s\le\beta_\chi$ 且 $(\beta_\chi-b_s)T_s\to0$。按临界磁单位及实际温度的键流，有限组互离小盒中磁流矩与临界之差趋零，含同流窗固定阶相位微分的接触项。互离点核在分离紧集上一致成立，无需磁上指数小于一 |
| B75 | [两端去接线的单磁下界](work/separation/connector.md)及[无柱界的接线盒下界](work/separation/wire-pole.md) | M1–M2、M13、M27、M49、M55、局部钉扎密度及相位比较，定标下界另用 B72–B73 | 自由 XY，$0<b\le\beta_\chi$、$m=m_{\rm ax}(b)$。$p>2s$ 时两接线盒的点积至少 $c(s/p)^2e^{-mp}$，轴向 $G_b(p)\ge c p^{-2}e^{-mp}$ 对 $p\ge1$ 成立，均无需柱界。另取临界柱界及 B73 短距检验，$sm\to0$，允许临界，则 $G_b(n)\ge c v_s^2(1+n/s)^{-2}e^{-mn}$ 对 $n\ge s$ 一致 |
| B76 | [高质量子列的余流检验与磁质量](work/separation/ascent.md) | R38–R39、R10、T14、B72–B75、I4、M4 | 临界自由 XY 标准柱界、同列共形磁矩、$1/2<\Delta<1$、磁应力四点 $B>0$、热单标 $d_0<2$。若独立余流满足 $\liminf_{U\to\infty}\rho_{\mathcal R}([0,U])/U=0$，则有界非负升温剂量下 $Rm_R$ 有界，$n\ge R$ 时 $G_{b_R}(ne_1)\gtrsim v_R^2(1+n/R)^{-2}e^{-m_Rn}$。共同极限 $Rm_R\to\mu$ 时 $M=\mu$，$\mu>0$ 保留正原子，无需磁上指数 |
| B77 | [一荷低能带的单层高矩](work/separation/narrow.md)与[保留真原子谱权的有界角片](work/separation/bounded.md) | M1、M4、M55、M58、整层 Markov 性 | 无序自由 XY，无需柱界。每个 $2<p<8$ 有 $\eta_p>0$，充分小 $m$ 时荷 $\pm1$ 的 $[m,(1+\eta_p)m]$ 能带一致满足 $\lVert f\rVert_p\le C_p\lVert f\rVert_2$。$Rm$ 在正紧段时对任意 $\epsilon>0$ 可取一致有界的时间零一荷片，原格零横动量谱顶权至少 $(1-\epsilon)^2R^2$。$Rm\to\mu>0$ 且有 M58 的三轴点流能带界即得两种原流分离谱底 $2\mu$，无需另加接线条件 |
| B78 | [单层乘子间的真空局部荷](work/separation/causality.md)与[等时两片的横向质量壳下界](work/separation/transverse.md) | I47、B28、B77、M34、M54–M55、R48、原格局域性 | 零场自由 XY，$0<b_R\le\beta_\chi$。对满足几何间隔的有界正负一荷片，窄高斯平滑后真空局部荷交换子在指定轴向分离时间内读出片对配对，误差快于任意负幂。若 $Rm_{\rm ax}\to\mu$ 在正紧段内，取 B77 的充分小固定物理片，横距 $L$ 充分大且固定，等时配对下极限至少 $c e^{-\mu L}/L$，无需柱界 |
| B79 | [真空法向二点与两倍质量阈值](work/separation/front.md)及[阈值上方的质量矩阵](work/separation/aperture.md) | B78、B8、B10、P5、T11、I47、M1、M14、M34、M70–M71 | 无序自由 XY，$Rm_{\rm ax}\to\mu\in(0,\infty)$。真空法向谱 $\sigma_R([0,U])\le C\exp(CU^\alpha)$、$0<\alpha<1$ 即给各模糊聚点谱底 $2\mu$。另有离点 Yukawa 表示时两种单键分离谱及质量谱同底，$[2\mu,2\mu+\delta]$ 上 $1,M^2,\ldots,M^{2n}$ 的质量 Gram 矩阵至少为 $\exp[-C(n+1)\delta^{-1/2}\log(e/\delta)]I$，$0<\delta\le1$。一枚有旋窗的两倍率方差差上界已够 |
| B80 | [无柱界的全频净流协方差下界](work/separation/floor.md) | B77–B79、M18、P5、B8、I47、M2、B2、B28、相位增边单调性 | 自由 XY，$\beta_\chi/2\le b\le\beta_\chi$，$m=m_{\rm ax}(b)$，$d_i=2\sin(p_i/2)$。每个非零格点动量的完整净流协方差满足 $\widehat K_b(p)\succeq c\lvert d\rvert^2\Pi(d)/(m+\lvert d\rvert)$，含同键项。若当温 $R\widehat K_{b,00}(0,1/R,0)$ 有界且 $Rm\to\mu<\infty$，则完整二点极限的质量谱底为 $2\mu$，含零质量。未得无柱界的反向估计 |
| B81 | [真空法向谱的对数积分](work/separation/budget.md)与[真空流谱控制带荷角片](work/separation/angular-plate.md) | B6、B10、B78–B79、R48、M4、T1、局域性及单面预测 | 自由 XY，$\sup_R\int_1^\infty\log(2+\sigma_R([0,U]))U^{-2}\,dU<\infty$。正质量紧段内保留 B79 的谱底及阈值窗界，另有离点表示则保留质量矩阵界。允许临界且不设质量收敛时，法向谱聚点下端为 $d_*$，平方一致可积的有界物理片上任一固定非零荷向量在 $d_*/2$ 以下的紧能带投影趋零。普通磁谱底可见时 $d_*\le2M$ |
| B82 | [单键两流的距离下界](work/separation/distance.md) | B77–B79、B81、B28、法向红外估计 | 无序自由 XY，轴向质量 $m>0$ 充分小，任意固定 $C,\epsilon>0$。$1\le n\le C/m$ 时，$m^{-4}\min(N_b(n),U_b(n))\ge c_\epsilon\exp[-(4/\pi+\epsilon)mn\log\log(1/m)]$，无需柱界、磁标度或流矩输入，未定最优常数 |
| B83 | [两色贯通与真流近阈值谱](work/separation/channel.md) | H1、I2、T7、P5、M1、M16、M27、M34、R49–R50、B79、XY 两色开边及接线比较 | 无序自由 XY，临界标准柱界，$Rm_{\rm ax}\to\mu\in(0,\infty)$。真空净流完整二点的任一极限有 $0<\rho([2\mu,2\mu+d])\le Cd$，$0<d\le1$。$U(L)\lesssim L^{-2}e^{-2\mu L}$，$N(L)\lesssim L^{-3}e^{-2\mu L}$。若另有离点质量表示，上界只需当温接线界和单窗预测一阶界，未得开区间内绝对连续 |
| B84 | [反号偶局部角读数](work/separation/even.md)与[球面衰减给出的质量窗](work/separation/rapidity.md) | B83 的接线比较、M34、M59、M69、R49–R50、XY 两色簇估计 | 同 B83 的正质量列，只加当温 $T(Q_R,\partial Q_{5R})$ 一致有界。固定大小局部角读数在扩大自由盒中一阶绝对矩至多一，若一端共同反号偶，则任意方向分离协方差上极限至多 $C_aL^{-2}e^{-2\mu L}$。一般六图正谱制备若有 $O(L^{-k}e^{-gL})$ 球面界，$k>1$、$g>0$，则有限动量窗在 $[g,g+d]$ 的质量至多 $C_{P,\epsilon}d^{k-1-\epsilon}$，无端点壳 |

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
| I61 | [任意小正磁背景的长波上界](work/thermal/reservoir.md) | I2–I5、I15、I37、I40、M13 | 临界柱界及当温盒的磁单位下界，任意非负紧支纵场 $\le h$。先连续，取长波后再送 $h\downarrow0$，实际净流增压每体积上界为 $\int G(\lvert F\rvert)$，不消去梯度 |
| I62 | [面积阶单位磁荷的散度代价](work/thermal/sheet.md) | I61、I60、I37、I2、M13 | 同 I61，先连续。$O(L^2)$ 枚任意重叠的正负单位光滑磁窗，缩小后的散度表趋于 $\rho$ 时，未归一实际净流的闭集上界按 $\operatorname{div}Y=\rho$ 上的 $\int G^*(\lvert Y\rvert)$ 计费 |
| I65 | [空间直角折线的暴露整数荷拼接](work/bound/elbow.md)与[固定厚度的光滑凸环管](work/bound/quadrant.md) | I40–I41、I60、I30、I33、I37、整数荷谱隙和四阶张量 | I40 的 XY 柱界及连续真空。有限缩放质量时，同一标架中互离的空间直角闭折线管允许打结。另有两条正交反射轴的光滑正曲率平面凸环管。两类均有 $L^3$ 窗的逐轨环量下界，沿各轨切向且强度逐轨恒定时长波压强等于 $\int G(\lvert F\rvert)$ |
| I66 | [沿法向切面插入直段和圆弧](work/bound/hinge.md) | I65、I40–I41、I2、I5 | 同 I40。取等的紧支 Lipschitz 窗在切面处恰为法向时，可整体平移一侧并填入直段，或在支撑远离转轴且转后不交叠的规定角域内填入圆弧。所得窗仍取等，可反复插入，不允许单独移动同一切面上的一片 |
| I67 | [凸多边形的单向窄管](work/bound/crank.md)与[任意空间曲线窄管的横向配对](work/bound/ribbon.md) | I65–I66、I40 | 同 I40，先送长波再令管宽 $\delta\downarrow0$。任意平面凸多边形可用径向 $L^3$ 截面，允许单号。任意光滑简单空间闭曲线可打结、可转动截面，要求几乎每个截面的切向系数分布关于零对称。两种情形下 $\delta^{-2}P_\pm$ 均趋于沿弧长和截面积分的 $G$，一般截面另有分位数配对下界 |
| I68 | [严格星形多边形的横穿弦](work/bound/star.md)及[空间转弦和平面闭路阈值](work/bound/stair.md) | I67、I65、I40、I37 | 同 I67，单向窄管公式扩至核有内点的简单星形多边形和所列空间折线。$\beta_\chi/2\le b_R\le\beta_\chi$ 且零压强半宽 $\mu$ 有限时，$P_-(F)=0$ 迫使任意平面可求长闭路满足 $\lvert\oint_\gamma F\rvert\le\mu\lvert\gamma\rvert$，不要求闭路简单 |
| I69 | [成扇弦的联合转动](work/bound/fan.md)、[光滑严格星形投影](work/bound/bend.md)、[单峰高度](work/bound/height.md)与[逐段重排截面](work/bound/sort.md) | I68、I65–I67、I41 | 同 I67，光滑简单闭曲线有正则严格星形正交投影，或某线性高度恰有两个非退化临界点。先送长波再缩管，切向 $L^3$ 测试按横截面分位数的沿程平均给压强下界。若取值分布沿程相同，则 $\delta^{-2}P_\pm$ 趋于 $\int G(f(s,y))\,ds\,dy$，允许单号。重排也适用于具备指定弦覆盖和转弦估计的闭折线 |
| I70 | [围绕空间开弧的固定厚度闭管](work/bound/return.md) | I65–I66、I41 | 同 I40。单位速 $C^2$ 导弧满足 $(c(s)-c(r))\cdot c'(s)\ge m(s-r)$，$r<s$，截面半径上界乘最大曲率小于 $m/32$。沿平行法标架往返、两端以半圆闭合，逐轨恒幅切向 $L^3$ 窗的压强精确等于 $\int G(\lvert F\rvert)$，无需缩管 |
| I71 | [远处正场下净流的局部半阶界](work/guard/shift.md) | M91 的半阶容量、XY 相位曲率单调性和平滑体积测试 | 自由临界 XY 柱界，允许有限子图和任意边削弱。非负纵场距半径 $r$ 的测试盒至少 $r$，带场腿净流对 $A_i(x)=r^{-1}a_i(x/r)$ 的二阶矩上极限至多 $C\lVert a\rVert_{H^{1/2}}^2$，无需背景平移对称 |
| I72 | [多面体常流的独立方管](work/thermal/parcel.md)和[固定宽高比的两排磁窗](work/thermal/finiteplate.md) | M105、M85、M89、I62、单盒预测和自由域旋转夹逼 | 自由临界 XY 柱界，非零全格距非高斯共形磁律、$1/2<\Delta<1$，另用所列两项输入。先取连续极限再送尺度 $L$，边长 $AL$、间距 $L$、面密度 $b$ 的相对磁窗方阵，体积归一费用为 $\min_{\operatorname{div}V=\rho}\int I(\lvert V\rvert)$，$I(u)=\kappa u^{3/2}$。极小场唯一，费用严格介于 $0$ 与 $A^2I(b)$ 之间 |
| I73 | [有隙轴柱闭合条带](work/thermal/rod.md)、[保留循环的铺管](work/thermal/circuit.md)与[任意实长波测试和全空间大偏差](work/thermal/flow.md) | I72、M105、M84–M85、I7、I15、I30、I62、整数荷隙及带源增边 | 同 I72，真空或两排磁窗的散度 $\rho$。对任意实光滑紧支向量测试 $F$，未归一长波压强为 $\max_{\operatorname{div}V=\rho}\{\int F\cdot V-\int I(\lvert V\rvert)\}$。归一律在强弱两种缓增分布拓扑均满足速度 $L^3$ 的好大偏差，率为约束下的积分费用减去最小值，真空下包括全部无散度 $L^{3/2}$ 场 |
| I74 | [同心球面的单位磁荷积分](work/thermal/spherical.md)、[两端球面权的独立转动](work/thermal/carousel.md)与[磁窗阵列和自由柱的依赖清单](work/thermal/array-index.md) | I72–I73、M105、M85、M93、S12–S13、I15、I62 | 同 I72，采用共形带荷响应。两同心球面各积分 $k$ 枚反号单位磁点，限制经验分布逼近指定光滑概率时，$\sqrt k F$ 实源下 $k^{-3/2}$ 归一对数下极限至少为 I73 对相应面散度的变分值。半径分别趋于 $1$ 和 $D>1$，扣除两端对数权的球面均值后，对正端权一致有均匀面积散度的下界，未给一般匹配上界 |
| I75 | [实偏置下严格磁点的上界](work/thermal/punctual.md)、[指定球面点阵的下界](work/thermal/bouquet.md)及[多个互离球面的容量](work/thermal/multipole.md) | I72–I74、M105、S11–S12、I7、I12、临界磁单位正则变化 | 同 I74，固定有限个两两不交的闭球。各球面同号单位荷数 $k_i/k\to b_i>0$，总荷逐次为零，球面经验概率趋于均匀且间距至少 $c/\sqrt k$。$\sqrt k F$ 实偏置的 $k^{-3/2}$ 归一对数下极限至少为 $\int F\cdot V-\kappa\int\lvert V\rvert^{3/2}$ 对指定试流的上确界，要求球内为零、近球外侧径向、球外光滑紧支无散。球面积分扣除各腿对数权均值后也有一致下界 |
| I76 | [指定磁腿的全格棋盘和面源上界](work/thermal/mixedboard.md) | I61、I75 的严格点上界、I73、I3、I7、I40、S12、S14 的复制估计 | 临界 XY 同 I61 的共同磁流极限及 I75 的严格点条件。齐次正场下胞内互离的非负光滑单位荷窗可与实流窗相交，$\log W_h$ 不超过各胞三向正偶数次反射铺排的每胞对数上确界之和。零场 $O(L^2)$ 枚严格点缩放后趋近零体积紧集时，实偏置 $F(\cdot/L)$ 的对数读数至多 $L^3(\int G(\lvert F\rvert)+o(1))+b\sum_j\log(1/d_j)$，$\Delta<b<1$，无需间距下界 |
| I77 | [严格凸曲面的简单闭轨](work/bound/surface.md)、[割球和局部共形运动](work/bound/mobius.md)及[任意结型的单向窄管](work/bound/knot.md) | I65、I67–I69、I37，任意结型另取 S13 的真空协变 | 同 I69，第二基本形式正定的光滑严格凸紧体边界或凸域正定 Hessian 图上的光滑简单闭轨，先长波再缩管，紧支径向 $L^3$ 截面满足 $\delta^{-2}P_\pm\to\lvert\gamma\rvert\int G(u)$。另加含接触项的真空 Möbius 协变，任意结型的分段 $C^3$ 简单闭轨有同式，允许有限个非反向折角及单号截面 |
| I78 | [稀释的线流概率代价](work/bound/rarefy.md)与[管道下界及并管损失](work/bound/assembly.md) | I40、I42、I59–I60、I65–I70、I77 的凸曲面部分 | 标准柱界下 $\beta_\chi/2\le b_R\le\beta_\chi$，自由净流极限的缩放磁质量 $0<\mu<\infty$。先 $L\to\infty$ 再 $\rho\downarrow0$，$X(F(\cdot/L))/(\rho L^3)$ 按速度 $\rho L^3$ 有闭集上界，守恒有限向量测度的率为 $\mu\lVert T\rVert_{\rm TV}$，其余为无穷。匹配邻域下界适用于垂直固定方向的守恒测度及指定线流有限和的保总变差极限。互离 $N$ 管合并的压强亏损至多为单管亏损和的 $2N$ 倍 |
| I79 | [穿过球面的完整变分式](work/thermal/through.md) | I75–I76、I72–I74、I59 | 同 I75，互离球面允许任意光滑严格正的经验极限密度，保持 $c/\sqrt k$ 间距，亦适用于原均匀同心双球。指定点表的 $\sqrt k F$ 实偏置对数及扣除对数权均值的端权容量除以 $k^{3/2}$，均趋于 I73 对相应面散度的全空间极值，允许穿过球面。固定点表的归一净流 $X/k$ 有速度 $k^{3/2}$ 的强弱缓增分布好大偏差，率为约束费用减最小值 |
| I80 | [不同偏置的共同端点消去](work/thermal/splice.md)、[配对的有限层移动](work/thermal/register.md)及[多面体常流的拼接](work/thermal/polyhedron.md) | S12、S15、S27 的定向数恒等式、I75 的严格点估计、I76 的棋盘、M84–M85、M99 或单盒的谱底识别、M105 的轴柱部分 | 同 S12，先连续。有限多面体剖分的逐胞常流及给定面上单位磁点阵，$\sqrt k F$ 实源的对数下界为试流功减三半次费用。可实现任意紧支分片常无散流，I73 的真空大偏差无需自由域旋转夹逼 |
| I81 | [全格旋转给出的球面变分](work/thermal/orientation.md)及[两条路线](work/thermal/array-index.md) | I80、S12–S15、I75、I79 的几何及端权积分、I59 | 同 S12。闭球两两不交或两张同心球面，给各球严格正光滑方向概率，任一渐近该概率、点距至少 $c/\sqrt k$ 的平衡阵列，给出完整实倾斜增压、独立端权容量及归一净流好大偏差。无需额外热假设或有限自由域旋转夹逼 |
| I82 | [实际温度的可见柱与消端](work/thermal/warmwire.md)及[临界和升温列的全空间净流大偏差](work/thermal/warmflow.md) | M13、M84–M85、M105、I3–I5、I37、I59–I62、I73、I75–I76、I79–I81、G123、G140、S11，充分条件见 M91–M92、M99 | 临界标准柱有界，临界磁单位满足上指数 $\sigma<3/4$，$\beta_\chi/2\le b_R\le\beta_\chi$，$Rm_{\rm ax}\to\mu<\infty$，当温磁矩有分离非零极限且磁流共同选列。若 $I_{\rm mag}=G^*$，先连续再长波，真空、指定多面体和球面点阵的未归一净流测度按速度 $L^3$ 满足强弱缓增分布好大偏差，率为 $\operatorname{div}V=\rho$ 下的 $\int G^*(\lvert V\rvert)$，允许压强折点 |
| I83 | [面积增长的单位荷点阵](work/thermal/frostman.md)与[有界整数磁荷点阵](work/thermal/integer.md) | I82、I75、I80、S11–S12、S31、G130–G131、同号融合 | 同 I82，单位荷中性点表有共同正物理间距，缩放后位于固定紧集，任意半径 $r$ 的球内点数为 $O(1+r^2)$，缩放有号测度趋于 $\rho$。实增压及好率公式保持，允许两符号在宏观重叠。临界 S12 下按本荷二点单位可用固定有界整数荷，增长按总变差计，费用为 $\kappa\int\lvert V\rvert^{3/2}$。未认定与规范侧费用相同 |
| I84 | [体窗中两份磁场消端](work/bound/couple.md)、[对数权控制](work/bound/coercive.md)、[沿轴开柱与偏置旋转](work/bound/calibrate.md)及[平面费用取等的真空大偏差](work/bound/vacuum.md) | I3、I5、I7–I8、I15、I37、I40、I61、I72–I73、I75–I76、I80、M84–M85、S14、S27–S28、S31，充分条件见 M91 | 临界自由 XY，标准柱界、非零全格距磁极限，任一磁流共同列。若 $I_{\rm mag}=G^*$，则含接触净流的真空长波压强为 $\inf_{\phi\in C_c^\infty}c_*\int\lvert F+\nabla\phi\rvert^3$，强弱缓增分布均有速度 $L^3$ 的好大偏差，率为无散场上的三半次费用。无需单盒预测、自由域旋转或高荷点核 |
| I85 | [横向贯穿的逐层二荷势](work/insertion/sheath.md) | H17、XY 严格指数、局部裁剪入口、横向路与二荷势、层访问分数矩 | 临界自由 XY 有非零全格距磁极限。若 $W_{\lfloor R/1000\rfloor}\le A a_R$，在补横向周期的柱中按条抽取贯穿，曲率发散时除期望比例趋零的中层外，各层全部路点的截断二荷势至少为曲率对数的固定正倍。若至少固定正概率有中段不同路点数 $N\le C R/(D b_D)$，$D$ 取指定小幂尺度，则原柱曲率有界，未证此概率条件 |
| I86 | [有场开边增量与未归一短路质量](work/insertion/rejoin.md) | I85、H21、XY 普通桥增量及指定配对 | 临界 XY 非零全格距磁极限，完整无场内盒 $Q_N$，$w=W_{\lfloor N/8\rfloor}\le\epsilon_0a_s$、$1\le r\le s\le N/1000$。有场横向路在 $Q_r$ 内横跨至少 $r/2$ 且在 $Q_{2r}$ 内至多访问 $Ar/(D b_D)$ 个不同点的未归一质量至多 $C e^{CA}w^2 b_s/(a_s^2 b_r)$，$D$ 取指定小幂，无需端角曲率上界 |
| I87 | [原格多点实偏置上盖](work/thermal/sieve.md)、[点位调整](work/thermal/shuttle.md)、[自由斜板的留端估计](work/thermal/funnel.md)与[分层构造](work/thermal/stack.md) | S11–S12、S31、I35、I73、I80、I83、M84–M85 | 同 S12。有界开凸多面体 $\Omega$，常流 $be$，各面单位磁腿保持共同正物理间距，经验密度趋于 $-be\cdot n$。取 $I(be)=ab-c_*a^3$，任意同时送格距倒数 $R$ 和尺度 $L$ 到无穷，再令实偏置的光滑宏观窗在 $L^3$ 趋于 $ae\,1_\Omega$，则体积归一对数读数趋于 $c_* a^3\lvert\Omega\rvert$。无需斜自由域旋转比较 |
| I88 | [临界格距与体积同时取限的带荷大偏差](work/thermal/diagonal.md) | I87、I73、I80、I82–I83、S12、S15、G130–G131 | 同 S12。逐荷定标的有界整数中性点表在宏观紧集内满足面积增长，$L^{-2}\sum b_j\delta_{x_j/L}\to\rho$，按格距截断的最近点距满足 $\sum_j\log(1/d_j)=o(L^3)$。$R,L\to\infty$ 任意相对速度，未归一净流在弱、强缓增分布拓扑按 $L^3$ 有好大偏差，率为 $\operatorname{div}V=\rho$ 下的 $\kappa\int\lvert V\rvert^{3/2}$，允许同点多个标号。未认同规范侧的密度费用 |
| I89 | [固定自由域内的真实流与边界磁荷](work/thermal/enclosure.md) | I87–I88、I73、I83、G130 | 同 I88，改用有界连通 Lipschitz 域 $L\Omega$ 的自由诱导图，所有标签离边界有共同正物理距离，宏观极限可全在边界。实增压由好率共轭给出，强弱缓增分布好率为 $\kappa\int_\Omega\lvert V\rvert^{3/2}$，约束为全空间延零后 $\operatorname{div}V=\rho$。未认定固定荷自由域磁核 |
| I90 | [保留精确整数约束的增边和定向数内积](work/thermal/character.md)及[任意平坦三环面的三向绕数](work/thermal/cycle.md) | I88–I89、I35、I38、I73、I80、I87、G130 | 同 I88，周期矩阵 $N/(RL)\to B$ 可逆，指定三向精确整数绕数 $q$。若按切缝代表有 $L^{-2}(Bq-\sum b_j\widetilde y_j)\to h$，则带荷未归一好率为环面上 $\operatorname{div}U=\rho$、$\int U=h$ 下的 $\kappa\int\lvert U\rvert^{3/2}$。真空 $q/L^2\to w$ 时 $-L^{-3}\log\Pr(W=q)\to\kappa\lvert\det B\rvert^{-1/2}\lvert Bw\rvert^{3/2}$ |
| I91 | [外加单位磁腿时的 Maxwell 上盖](work/bound/marked.md) | I82 的当温输入、I43、I46、I61、I7、S10、I75–I76 | 同 I82，$\mu>0$，先连续，无需磁质量可见或平面费用取等。$1\le n=o(L^2)$，中性互异单位磁腿至多 $Cn$ 枚，聚在固定有限个 $Ly_i$ 的物理半径 $D\ge1$ 内，$D^3=o(nL)$。实光滑紧支 $\lVert F\rVert_\infty<\mu$ 时 $\log Z_L(P;F)\le LQ(F)/2+\sigma\sum_j\log(1/d_j)+o(nL)$，$d_j$ 为截在一的最近点距，$Q(F)=a_2\int\lvert\operatorname{curl}F\rvert^2$ |
| I92 | [长度阶的整数折线与高斯平移](work/bound/polygon.md)及[全部中间速度与真空压强零区](work/bound/dense.md) | I91、M4、M84–M85、I34、I40、I46、I59、I78、I82–I83，充分条件见 B64 | 同 I91，加一荷质量可见 $M=\mu$。真空 $X(F(\cdot/L))/(nL)$ 在任意 $n\to\infty$、$n=o(L^2)$ 时有速度 $nL$ 的强弱好大偏差，率为守恒有限向量测度上的 $\mu\lVert T\rVert_{\rm TV}$。体积压强零区恰为 $d(F)=\inf_\phi\lVert F+\nabla\phi\rVert_\infty\le\mu$，外区下极限严格正。$n=1$ 对整数闭折线和加 $a_2\operatorname{curl}\operatorname{curl}H$ 得局部率 $\mu\lVert T\rVert_{\rm TV}+Q(H)/2$，$d(H)\le\mu$，未及任意实权环流 |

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
| H36 | [单个周期的法向流迹界](work/shell/sandwich.md)与[斜切环面的切向流](work/shell/oblique.md) | I8、I29、S1、绕数与覆盖环面反射 | 零场铁磁余弦 XY，在上端逆温 $\beta_*$ 的一个偶周期 $m\ge4$ 立方只需一向零绕数概率有正下界。$0<\beta\le\beta_*$ 且横截面 $B$ 的两边为 $64m$ 的二幂倍数时，法向及切向每枚键两侧各留 $17m$ 空步的迹范数至多 $e^{C\lvert B\rvert/m^2}/\lvert B\rvert$，未给无限横宽的一致常数 |
| H37 | [周期盒中的全部分离解析图](work/shell/cyclic.md)与[八胞小环面到全格自由态](work/shell/unfold.md) | H36、A3、I29、H2、对角转移和八胞棋盘 | 零场余弦 XY，若在 $\beta_*$ 有正上密度的二进指数使一向零绕数概率有共同正下界，则另有正上密度的 $R=2^j$ 指数，对 $0<\beta\le\beta_*$，周期盒中固定数目宏观互离的定标磁点、角流和有界局部读数有一致复多项式逼近，误差 $Ce^{-cR}$。$\beta_*\le\beta_\chi$ 时全格自由态也有相同磁点和流点的位置估计 |
| H38 | [单周期到全格单键与任意两端](work/shell/stair.md) | H36–H37、I5、I29、A3、覆盖环面和对角转移 | 零场余弦 XY，在 $0<\beta_*\le\beta_\chi$ 的单个偶周期 $m\ge4$ 有一向零绕数概率正下界。任意 $0<\beta\le\beta_*$ 的全格自由态，单键流两侧各留 $Dm$ 步时坐标及面对角板范数至多 $Cm^{-2}$，固定 $k$ 枚互距至少 $D_km$ 的流矩绝对值至多 $C_km^{-2k}$ |
| H39 | [有界带荷读数见证分离流](work/shell/witness.md)与[正上密度好柱的有序重构](work/shell/ordered.md) | H37、A3–A4、B17、I3、I5–I7、I16、临界柱下界和局部钉扎估计 | 自由临界 XY，标准柱好步有正上密度即 $d(T)<1$，可选共同列重构互离磁点与非零守恒流的局域 Wightman 场，法向和切向有号流二点在零和无穷两端均为 $t^{-4+o(1)}$。加 $d(T)<p_-/2$ 则普通磁场无接触、非高斯且分离非零。未给重叠流响应或强交换 |
| H40 | [孤立好柱的两方向流二点](work/shell/isolated.md)与[长区间的好柱比例](work/shell/banach.md) | H37–H39、I29、A3 | 自由临界 XY。一个充分大的二进半径 $r$ 有 $\mathcal T_r\le K$，法向和切向有号流二点在 $l\ge Dr$ 时均至多 $C_Kr^{-4}$，在 $l\ge1$ 时均至少 $c_Kr^{-4}e^{-C_Kl/r}$。好柱步有正上 Banach 密度即给 H39 的有序重构，普通磁场可见另要求同批好步上磁盒和有固定正比例增长 |
| H41 | [截断荷与分离四流](work/shell/fourth.md)及[长区间下的磁空间压缩](work/shell/magnetic.md) | H40、H39、I6–I7、I9–I10、完整体积的一臂估计 | 同 H40 的长区间选列且磁场有非零分离二点，含保留该见证的变温极限。原始同向角流及纯磁空间压缩荷密度的分离四点连通核均非恒零。压缩流局域、守恒且保留严格有序单次插入，实涂抹闭包从属于对偶局部代数，未证自伴或全部多流投影取等 |
| H42 | [整数绕数和真周期四流](work/shell/circle.md)与[周期和全格的依赖清单](work/shell/dependency.md) | H37、A3、和差定向及柱曲率比较，清单另列 H36、H38–H41 | 有限铁磁余弦 XY 图上整数值 Fourier 流读数 $W$ 满足 $\kappa_4(W)\ge2v^2e^{-2\pi^2v}$，$v=EW^2$。临界一枚二进好柱 $r$ 在周期 $2^h r$、固定 $h\ge8$ 时给绕数四阶累积量正下界，H37 的周期分离极限中四流连通核非恒零，无需普通磁场见证 |
| H43 | [球面磁矩常数与高荷跃迁](work/shell/surface.md) | S15、S23–S25、球面正性 | 同 S24，$h=\Delta$，$\rho=2/(2-h)$，单位荷场的球面概率平均 $M$ 满足 $a=\lim_{t\to\infty}t^{-\rho}\log E e^{t\Re M}\in(0,\infty)$、$\lVert M\rVert_n\sim(a\rho)^{1/\rho}(n/e)^{h/2}$。径向能量不超过 $\Lambda$ 的压缩满足 $\lVert E_\Lambda M^q E_\Lambda\rVert\le[C(q+(1+\Lambda)^{2/3})^{h/2}]^q$，$q\ge1$ |
| H44 | [高荷之间的同号球面腿](work/shell/ladder.md)及[固定轻荷的点态下界](work/shell/satellite.md) | H43、S12、S24–S25、S28、差荷交换 | 同 H43，固定正整数 $q_i$，$q=\sum q_i$、$\sigma=\sum L_{q_i}$、$R_j=1+L_j$。两高荷 $j-q,-j$ 之间的 $q$ 条单位球面腿平均至少 $c_\eta R_j^{-q(q-h)-\eta}$。球面点间距至少 $\delta>0$ 时，轻荷 $q_i$ 的点态核在 $cR_j^{-q^2-\sigma-\eta}$ 与 $CR_j^\sigma$ 之间，$j\ge q$，任意 $\eta>0$。无需一致高荷谱隙 |
| H45 | [真二荷的体积分与圆柱强场](work/shell/bulk.md)及[球面二次型的最优跃迁](work/shell/potential.md) | S12、S15、S30、H44、真二荷严格端点及磁芽分隔 | 同 S12，$q=1,2$、$\rho=(1-L_q/3)^{-1}$。真荷体窗在原磁场中局部实现，圆柱单位长度压强 $P_q(\lambda)\sim A_q\lvert\lambda\rvert^\rho$。球面概率平均在 $\operatorname{Dom}D^{1/2}$ 上为连续二次型，平均能量至多 $E$ 的单位态上其模的上确界渐近为 $C_q^* E^{L_q/3}$，$C_q^*=\rho(\rho-1)^{1/\rho-1}A_q^{1/\rho}$，无需二荷平方可积球面迹 |
| H46 | [窄能带和小荷窗口的最优球面磁型](work/shell/band.md) | H45 | 任取 $w(E)\to\infty$，可选 $\epsilon(E)\downarrow0$。限制到空间旋转标量、$\lvert D-E\rvert\le\epsilon(E)E$、$Q\in q\mathbb Z$ 且 $\lvert Q\rvert\le w(E)E^{1/3}$ 时，H45 的渐近常数不变，硬截能 $D\le E$ 亦同。可选相差 $q$ 的两个荷块中单位向量达到相应下界，未要求为单独本征态 |
| H47 | [强场中缝的荷分布](work/shell/seam.md)与[指定整数荷块的窄带跃迁](work/shell/block.md) | H44–H46、S24–S25、S30、正场相位及界面估计 | 同 H45，强一荷场中缝的荷数满足局部高斯渐近。固定 $0<\delta<1/2$，在空间自旋零、$\lvert D-E\rvert\le\delta E$ 的带内，对 $\lvert m\rvert\le c_\delta E^{2/3}$、$1\le q\le c_\delta E^{4/9}$，可逐荷选同一组单位向量，使荷 $m$ 至 $m+q$ 的球面跃迁至少 $e^{-C L_q}E^{L_q/3}$ |
| H48 | [一荷球面迹的模](work/shell/modulus.md)、[径向实时间交换](work/shell/commutator.md)与[一、二荷的最优算子常数](work/shell/normal.md) | H45–H47、S30、磁芽分隔 | 同 H45，$q=1,2$。球面平均压缩到径向能量至多 $E$ 的算子范数和两端单位态分别受平均能量约束的最优矩阵元均渐近于 $C_q^* E^{L_q/3}$，故 $f_{j,q}\le(C_q^*+o(1))L_j^{L_q/3}$。一荷球面迹取模后保留平均能量最优常数，未保证高荷基态取等 |
| H49 | [所有整数荷球面平均的截能幂次](work/shell/growth.md) | S30、H44–H46、H48、真谐波谱 | 同 S30，每个固定 $q\ge1$ 的球面平均截能范数与 $E^{\max(L_q/3,L_q-1)}$ 同阶。$q\ge3$、$E\ge L_q$ 时相对于 $(E/L_q)^{L_q-1}$ 的比值介于 $e^{-C L_q}$ 和 $e^{C L_q}$ 之间，常数对荷数一致 |
| H50 | [高频交换子的真空主项](work/shell/central.md)、[同号连续升荷](work/shell/run.md)及[相对零频排除](work/shell/frequency.md) | H44、H48–H49、S15、XY 真谐波与球面预测 | 同 H49。固定非零荷的重标球面平均在频率尺度 $N$ 的交换子扣真空值后，压到 $D\le C_0N$ 的范数趋零。固定 $q\ge3$、$l=L_q$，$N^{1-l}M_q$ 在相对频差至多 $s$ 的指定光滑截断下范数上极限为 $O(s^{l-3/2})$。宽 $o(N)$ 的同一能带内不留主项 |
| H51 | [三荷以上截能跃迁的普适常数](work/shell/fock.md) | H50、H49、S15 | 同 H50，固定 $q\ge3$。球面平均在能量至多 $E$ 的荷 $m,m+q$ 两块间范数为 $\mathfrak c_l(E-L_{\lvert m\rvert})_+^{l-1}+o(E^{l-1})$，常数由两种玻色粒子的 Fock 空间确定。绝对误差对全部整数 $m$ 一致，限制空间旋转标量亦成立，未给剩余能量趋零时的相对误差 |
| H52 | [两个高荷之间合并小荷的上界](work/shell/cap.md) | H44–H45、S24、球面同号正性及真磁预测 | 同 H44，固定整数 $q=2a+b\ge3$，$b=0,1$。每个 $\eta>0$ 都有 $f_{j,q}\le C_{q,\eta}(1+L_j)^{L_q-\beta_q+\eta}$，$j\ge q$，$\beta_q=2(aL_2+bL_1)/3>q/3$。只用二荷的径向能带型 |
| H53 | [高荷球态在小角片上的真空逼近](work/shell/patch.md) | S30、XY 小接线严格幂及真磁预测 | 同 S30。单位球真磁芽上任取 $\lvert j\rvert\le J$ 各最低态的单位叠加 $v$。对 $x\in S^2$，按 $\lvert v\rvert^2$ 增权的磁律在 $B(x,s)$ 内距真空的全变差至多 $C\min(1,(\sqrt J s)^\alpha)$，某固定 $\alpha>0$。球内有时间宽度的测试只指同一球态增权 |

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
| M63 | [各磁荷的谱加法和相对论下边界](work/mass/addition.md) | M62、L37、L39、L54、L82、G59、R48、留隙预测与复快度 | 同 M62，联合闭谱满足 $\mathscr S_b+\mathscr S_c\subset\mathscr S_{b+c}$，$m_b$ 次可加。正质量扇区的谱下沿恰为 $E=\sqrt{m_b^2+\lvert p\rvert^2}$，未断言质量原子或排除同号束缚 |
| M64 | [真磁通质量支撑的二倍阈值上界](work/mass/flux.md) | M62–M63、M14、M16、L19、L82、L85、G22、D3、I7 | 同 M62。由真磁通质量支撑删去任意有限个正质量，余下支撑的下确界仍至多 $2\inf_{b\ne0}m_b$。若无零质量原子，阈值任意正余量以内均有无穷多支撑点。未证明磁通隙等于 $2m_1$ |
| M65 | [逐张纯点表看见连续谱底](work/current/visible.md) | M62、L94、L90、L84、L92、G59、G62 | 同 M62。每一张纯点表的镜像配对率皆为相应扇区底。固定物理盒、有限总变差、允许内部合并的定标端点，在底以上任意余量内一致见正谱权，在底以下固定距离处加任意一致有界原格标记仍一致不可见 |
| M66 | [深 Higgs 的贯穿磁通代价](work/mass/winding.md)与[全荷质量线性下界](work/mass/tension.md) | D12、D15、D17–D18、D24、D39–D43、G6、G21、G44、G50、L37、L40、L84、M62–M63 | 原 GG，固定 $t_+<4\kappa$，充分弱电荷，对 $t\le t_+$ 有 $m_J\asymp1/d_i$，$m_b\ge c\ell_i^{13}\lvert b\rvert/d_i$。按共同容许周期，贯穿指数尾控制全荷谱底。故在该窗线性磁通隙严格低于两倍单位单极质量 |
| M67 | [按连通分量边界消去大角的线张力](work/mass/boundary.md) | M66 | 同 M66 的深 Higgs 族，$t\le t_+<4\kappa$，$N>i$。原格及连续点源均有 $m_b(t)\ge c\ell_i^5\lvert b\rvert/(e d_i^{3/2})$。定层物理恒源压强在相应半宽的立方内为零，未得到固定系数的 $e^{-2}$ 代价 |
| M68 | [单个真实磁通窗的正部迹与质量原子](work/mass/detector.md) | M62–M63、M66、R49、L55、L57、L64、L96、L82、D18 | 非零荷的深 Higgs 窗，或另设 $m_b>0$ 和文中总荷收敛。若能带 $[0,R]$ 内一枚积分一的水平窗按荷符号压缩后正部迹有限，$R>m_b$，则所查点腿循环空间或整扇区在 $[m_b,R)$ 仅有局部有限的有限重质量原子。迹条件未证 |
| M69 | [谱底质量原子的点单极检出](work/mass/atomic.md) | M62–M63、M65、R48–R49、L94、L92，正部迹推论另用 M68 | 同 M62，$b\ne0$、$m_b>0$。整扇区有谱底质量原子等价于一枚正时间点单极检出它，也等价于 $r e^{m_b r}S_b(r\omega)$ 的一致球面极限不恒为零。有原子时每对同荷纯点制备均检出，若在整扇区孤立则各方向首项严格正 |
| M70 | [二倍荷阈值附近的质量多项式与对数容量](work/bound/capacity.md) | M64、M62、G22、M14、M26 | 齐次 GG 点词极限，真磁通隙 $m_J>0$。每个 $d>2\inf_{b\ne0}m_b$，磁通在 $[0,d]$ 的平方质量矩阵至 $n$ 次的最小特征值至少 $e^{-K_d(n+1)}$，支撑有正对数容量。未给绝对连续性或阈宽一致常数 |
| M71 | [无序 XY 的阈值端质量矩阵](work/bound/edge.md) | M16、B2、M18、M26、M37、M70 的多项式与容量方法 | 自由 XY，临界柱界及完整二点质量表示，$Rm_{\rm ax}\to\mu$ 留在正紧段。$0<\delta\le1$ 时，$[2\mu,2\mu+\delta]$ 上至 $n$ 次的平方质量矩阵下界为 $\exp[-C(n+1)\delta^{-1}\log(e/\delta)]$ 乘单位阵，开段内支撑有正对数容量 |
| M72 | [粗键与模长的能量界](work/mass/coercive.md)及[保留完整塔能量的弱电荷下界](work/mass/rigid.md) | M66、G44、D46、G6、D15、D18、D42 | 深 Higgs 窗，固定 $t_+<4\kappa$，$e$ 充分小，$t\le t_+$，$\lambda=\sqrt{1-t/(4\kappa)}$。有 $m_J\asymp\lambda$ 及 $m_b\ge c\lambda^2\lvert b\rvert/e^2$。共同容许周期的绕数指数尾也给同阶物理恒源平台下界 |
| M73 | [校准质量轴上匹配的必要区间](work/mass/corridor.md) | M72、D20–D21、L93、M62–M64、M16、L82、G22、D48–D49、G44、G54、L63 | 弱电荷，先取逐层单侧真空的共同连续点律。校准中心 $t_e^\diamond$ 以下相距至少 $A_-e^4$ 时 $m_J<2\inf_{b\ne0}m_b$，以上相距至少 $A_+e^4$ 时各质量为零。中间区间是匹配正二倍阈值的必要条件，未证明存在匹配点 |
| M74 | [移动停层的标量尾](work/mass/scale.md)、[相反磁背景的共同平移](work/mass/frame.md)及[双份标量试探](work/mass/trial.md) | M72–M73、M62–M63、M66、D12、D17–D18、D23–D24、L40、L44–L45、L72–L73、L80、G30、G44–G45、G51 | 同 M72，对全部非零整数 $b$ 一致有 $m_b\asymp\lambda^2\lvert b\rvert/e^2$，各充分细层的原格物理率亦然。M73 负侧窗口内相应为 $\lvert b\rvert(t_e^\diamond-t)/e^2$ 阶。未给每单位荷的共同精确系数或两种谱底极限交换 |
| M75 | [小四次系数时绕线的横向容量](work/mass/capacity.md) | M72、M66、G44、D24 | 零质量增量，$0<\kappa\le1$，依次选容许的 $d\le1$ 和充分小的 $e$。原格物理率与连续率均有 $\inf_{b\ne0}m_b(0)\ge c/[e^2(1+\lvert\log\kappa\rvert)]$，$c$ 与三参数无关。此项未乘荷数 |
| M76 | [真空标量的共同相位](work/mass/alignment.md)、[固定形状的平移代价](work/mass/profile.md)及[常磁通管试探](work/mass/tube.md) | M75、M74、M72、M66、D12、D17、D23–D24、G30、G34、G38、G45、L72–L73、L44 | 零增量深窗，先取连续点质量，再送弱电荷，最后送大荷。$e^2m_b(0)/\lvert b\rvert$ 的迭代上极限至多 $2\pi\sqrt{2\kappa}$。充分小 $\kappa$ 再取弱电荷时，有高荷低于所有两份非零荷拆分的质量和，未由此证明孤立质量原子 |
| M77 | [带权 Stokes 公式与每单位磁荷的线张力](work/mass/stokes.md) | M75–M76、M72、M66、M63、G87 | 零增量深窗，$k=\min(\kappa,1)>0$。对每个 $\kappa$ 选 $d$ 和充分小的 $e$，有 $e^2m_b(0)\ge c\max\{\sqrt k\lvert b\rvert,(1+\lvert\log k\rvert)^{-1}\}$，$b\ne0$。$0<\kappa\le1$ 时弱电荷下每单位荷最低代价乘 $e^2$ 为 $\sqrt\kappa$ 阶 |
| M78 | [经典涡旋的格点能量下界](work/mass/classical.md)与[真实截面周期的分量分解](work/mass/period.md) | 二维变分与格点插值、G6、M72、D18、G44、D12、M66 | 零增量。每一非零分离族在活动积分前已有整数分解 $\mathsf K=\sum_c k_c$，单分量确定性延拓的塔能量至少 $n\epsilon I_{\epsilon,n}(k_c)/e^2$。固定 $b$ 时 $\epsilon\downarrow0$、$n\epsilon\to\infty$ 下二维格点最小能的下极限至少为经典变分值 $E_b$ |
| M79 | [周期分量的多变量无零盘](work/mass/gas.md)与[经典涡旋能量下界](work/mass/value.md) | M78、M66、M72、G6、G87、L40、M62 | 深 Higgs 零增量，按真实整数周期分量保留任意固定小于一的经典能量比例。每个固定 $b$ 有 $\liminf e^2m_b(0)\ge E_b$，另有大荷每荷斜率下界 |
| M80 | [平滑联络与标量形状](work/mass/connection.md)、[轴向涡旋试探](work/mass/recovery.md)及[全荷经典主项](work/mass/vortex.md) | M79、M74–M76、M62–M63、G87、G107，连续平台也可用 G122 | 同 M79，$\sup_{b\ge1}\lvert e^2m_b(0)-E_b\rvert/b\to0$，在定层物理质量上先取层的上极限亦成立。故 $e^2h_*(0)\to \inf_{b\ge1}E_b/b$，在 $0<\kappa\le1/8$ 时为 $2\pi\sqrt{2\kappa}$ |
| M81 | [弱电荷和去格距同时进行的经典斜率](work/mass/uniform.md) | M78–M80、M73–M74、M76、D9、D18、D20、L2、L72 | 零质量增量，各层先取热力学极限，$e\downarrow0$ 与 $N\to\infty$ 任意共同速度下 $\sup_{b\ge1}\lvert e^2m_{b,N}(0)-E_b\rvert/b\to0$。在校准值以下按有限层 $\lambda_{*,N}$ 重标，需 $\lambda_{*,N}/e^2\to\infty$ 且 $\lambda_{*,N}\epsilon\to0$ |
| M82 | [经典涡旋的每荷代价与严格结合](work/mass/binding.md) | M78、M80、M76 | $b\ge1$。当 $0<\kappa<1/8$，$E_b-2\pi\sqrt{2\kappa}\,b\asymp_\kappa\sqrt b$，弱电荷下可有任意多种荷严格低于非零荷两簇阈值，未推出孤立原子。$\kappa=1/8$ 时 $E_b=\pi b$，$\kappa>1/8$ 时 $\inf_b E_b/b>\pi$ |
| M83 | [小四次系数的圆盘变分](work/mass/drop.md)与[大四次系数的对数主项](work/mass/london.md) | M78、M80、M82 | $\kappa\downarrow0$ 时全荷超出线性下界的部分由 $x=\sqrt\kappa\lvert b\rvert$ 的圆盘变分余项一致相对逼近。固定 $0<\alpha<1$，先弱电荷再送 $\kappa\downarrow0$，$e^2\lvert\log\kappa\rvert(\tau_b-m_b)\to2\pi$ 对 $1\le b\le\kappa^{-\alpha}$ 一致。$\kappa\to\infty$ 时 $E_b/\lvert b\rvert=\pi\log\sqrt\kappa+O(\log\log\kappa)$ 对全部非零荷一致 |
| M84 | [两排稀疏磁窗的长程率](work/thermal/array.md)和[自由方柱中可见荷底](work/thermal/visible.md) | M4、M13、I7、I37–I38、T4、XY 转移与开迹 | 临界柱界，$Rm\to\mu<\infty$，非零分离磁二点。镜像阵列逐窗间距趋于无穷，$\log k=o(T)$ 则每对每长度费用趋于可见质量 $M$。自由方柱任一正荷窗乘积都见同一可见谱底与原子 |
| M85 | [多对磁荷的外壳代价](work/thermal/escape.md)和[固定面密度的宽板自由能](work/thermal/planar.md) | M84、I62、I38、H1、I7、T4、XY 接线 | 同 M84，先送纵距后增大横纵比。面密度 $b$ 的费用为凸函数 $I_{\rm mag}(b)$，等于自由柱的可见荷底密度极限，至少为 $G^*(b)$，原点右导数为 $M$。磁场尺度不变时恰为常数乘 $\lvert b\rvert^{3/2}$ |
| M86 | [指定三个周期的绕线代价](work/mass/strand.md) | G86–G87、G8、G22、G59、D37、D39、D42、L2、L9、L74、L84 | 固定 GG 层，另两向周期固定为零或求和。相对零周期的负对数代价满足 $\limsup_n d_n(b)/n\le M_{b,N}(t-)$，$b$ 固定。冻结质量且 $b_n/n\to\infty$、$b_n=o(n^2)$ 时 $d_n(b_n)/(n b_n)\to h_{*,N}(t)$，未断言固定荷下的线张力存在 |
| M87 | [整数荷表与周期的低温变分估计](work/mass/network.md) | G1、L84 | 任意偶边长 $n\ge6$，任意整数外荷表及周期同态约束，$0<a\le1$，$s\ge2$，$L_0=\log(2s/a)$。若 $sa^{14}\ge C_\kappa L_0^4$，则相对无荷同约束配分的负对数为最小能量 $sJ_a$ 乘 $1+O_\kappa(L_0^4/(sa^{14}))$，无总体积余项 |
| M88 | [细格至冻结格的全荷主项](work/mass/mesh.md) | M86–M87、M78–M81、D9 | 固定 $\kappa,d$ 和 $t_+<4\kappa$，$\lambda^2=1-t/(4\kappa)$，$a=\lambda\epsilon$。$e\downarrow0$ 时 $e^2m_{b,N}(t)\sim\lambda^2 E_{a,b}$ 对 $N\ge1,t\le t_+,b\ge1$ 一致。绕线代价按物理长度归一后先取体积上极限再缩周期密度窗，也有同一主项。$a\downarrow0$ 时 $E_{a,b}\sim E_b$，$a\to\infty$ 时 $a^2E_{a,b}/b\to2\pi^2$ |
| M89 | [将单盒预测传给自由柱](work/current/column.md) | M84–M85、M16 的方片、I38、XY 整壳恢复与反向删边 | 非零全格距临界磁极限，柱界和单盒预测。宽度 $K$ 的可见荷底至多是任一较小固定宽度的真能量下极限，故宽板 $I_{\rm mag}=G^*$。不需另加磁场共形性 |
| M90 | [正场的横向质量检验](work/thermal/gate.md) | M84–M85、M13、I15、I33、H1、XY 角迹与稳定性 | 固定横宽的自由柱，若一个固定物理实场下的奇谱隙上极限严格超过给定整数荷能级，则该真能级对零场普通磁窗可见 |
| M91 | [用磁窗恢复整层荷](work/thermal/wall.md)和[相邻荷的共同制备](work/thermal/ladder.md) | M90 的端向量、M84–M85、I38、A1、H2、R16 的制备、XY 反射传整壳，取等另用 R4 或 R8 加反射等号 | 标准柱界、一条临界共形磁列与维二初级实现单流且反射取等。逐个固定横宽和荷，原格真扇区能量在所选的自由柱磁极限上收敛到可见能量，故 $I_{\rm mag}=G^*$，不需单盒预测 |
| M92 | [升温后的全部柱荷](work/thermal/warmplate.md) | M91、R16、T14、T4、H2、I2、M85 | 同 M91 加 R16 的热尺度及紧剂量实际升温。保持可见柱荷与真能量相等，宽板费用为 $G^*$，普通磁场谱底为原格缩放质量 |
| M93 | [横向格宽的谱幂与割线估计](work/current/slit.md) | M84 的转移界、I38 的同一荷约定、自由子柱及 XY 时间绕数 | 临界标准柱界，$\beta_\chi/2\le b_R\le\beta_\chi$ 且 $R m$ 有界。任一固定整数荷，有限格距自由矩形柱的真物理荷能量随物理横宽局部一致 $1/2$-Hölder，普通内窗磁矩也等度连续。M89 的左右夹逼可在所有正宽度取等 |
| M94 | [整格正场屏蔽传到升温列](work/current/screened.md) | T14、T15–T16、T18、XY 全正密度与自由盒反向比较 | $d_0<2,\ \Delta_*<1$，临界标准柱界。在 $0\le\beta_\chi-b\le L/T_R$ 时，中间剂量 $U$ 的双硬端混合压强至多增加 $C_L(1+U)^2(s/R)^\zeta$。临界整格检验遂给全部 $s_0\le s\le\rho R$ 的自由盒屏蔽，$\rho$ 可依赖门槛 |
| M95 | [末层实标签的两块协方差](work/mass/coarse.md)与[含钉零高斯积分的单线消去](work/mass/graph.md) | G6–G7 | 深窗末层裸 Hessian 逆的实站和实键块无交叉项，分别有质量参数 $\sqrt{8\kappa}$ 和 $1$ 的格点指数界。另在共轭对称、小活动及加宽高斯可积条件下，奇源二阶矩阵 $G$ 的衰减率取 $b_-$ 时，$G(I+QG)^{-1}$ 可取 $b_-+\min(b_+,b_-)$，其中 $b_\pm$ 严格小于对应裸率。未给真实模型的自能控制 |
| M96 | [单极热响应的弱电荷极限和定层总量](work/mass/measure.md) | G116、G142、M73、M81、M88 | 连续 $\mu_b=-d m_b$ 在 $e\downarrow0$ 时有 $e^2\mu_b/E_b\to\mathbf1_{t<4\kappa}\,dt/(4\kappa)$，对紧段全部子区间和非零整数荷一致。原格反项为 $O(g^2)$ 时，$g=e\sqrt\epsilon\to0$ 给全轴总量 $e^2\epsilon^2\mu_{b,N}(\mathbb R)\sim2\pi^2\lvert b\rvert$，允许层数同时变化。未断言逐点导数收敛 |
| M97 | [软标量与严格冻结的全环面比较](work/mass/cold.md)和[冻结端的周期与单极率](work/mass/frozen.md) | M86–M88、L2、L22、L40–L41、G87 | 充分小固定格点电荷 $g>0$，$a=gv\to\infty$，任意荷表与周期约束下负对数配分比相对冻结值误差为 $O(a^{-2})$。冻结 Villain 模型的荷 $b$ 格步率为 $\lvert b\rvert M$，$1\le\lvert b_n\rvert=o(n^2)$ 时每荷每步绕线代价趋于 $M$。$A=2\pi^2/g^2$，$M=A-4e^{-A}+O(e^{-2A})$ |
| M98 | [冻结 Villain 键流的二粒子阈值](work/mass/seam.md)、[稀疏角改动的谱下界](work/mass/sparse.md)和[深冻结与弱电荷共同极限](work/mass/heavy.md) | M97、M1、M66、L9、L41、L54 | 先热力学。冻结键流法向和切向格步率均为 $2M$，固定充分大 $A$ 时软标量的两种真实磁通率在 $v\to\infty$ 均趋于此值。若 $A\to\infty$ 与 $x=A/v^2\to0$ 同时进行，两率均渐近于 $\min\{2A,\log(1/x)\}$，与两倍单位单极率之比可趋于 $[0,1]$ 任一点 |
| M99 | [双端锁角与自由柱真谱底](work/current/hard.md) | M93、M94、I33、M13、M84–M85、I38、T4、XY 整格压强门槛及多硬端替换 | 临界整格中间正场压强检验。每个正横宽、固定整数荷 $q\ge1$，普通磁窗在真谱底上方 $u$ 内有 $c_q(u/\log(e/u))^{20q}$ 的有限格距谱权下界，$I_{\rm mag}=G^*$，可见与真实磁质量相等。升温另用 T14 热磁尺度和紧剂量。临界不需预给非退化磁极限 |
| M103 | [横向簇的双窗接触](work/guard/port.md)及[正场横向质量的单对数下界](work/guard/dose.md) | XY 柱界、单簇纵场权、横向 Ward 恒等式和正场贯穿估计 | 自由临界 XY，标准柱曲率一致有界。横向 FK 簇接触两枚远隔纵场窗的加权乘积期望由两个单窗量之和控制。再有非零全格距磁极限，$a_s^2$ 为零场轴向单分量二点，$H_s=(s^3a_s)^{-1}$，则 $c/\log(2+s)\le s\,m_T(H_s)\le C$ |
| M104 | [贯穿路径的多段接入](work/guard/slot.md)与[横向质量下界的对数幂小于一](work/guard/save.md) | M103、严格磁指数端点、小接线幂与横向两臂估计 | 同 M103 的全格距假设。取低于小接线指数的 $1/2<\theta<\Delta<b<3/4$，$\alpha=1-2b+\theta>0$。对 $1/(1+\alpha/6)<\nu<1$，有 $s\,m_T(H_s)\ge c_\nu[\log(2+s)]^{-\nu}$，未去掉对数损失 |
| M105 | [倾斜自由方柱的端面接线](work/thermal/oblique.md)与[弯管的分段荷能量](work/thermal/join.md) | M84–M85、M89、M91、M13、M17、T4、T7、T14、R18、I4、自由域旋转夹逼及磁共形融合 | 自由临界 XY。柱界、非零全格距磁极限、单盒预测及自由域旋转夹逼给任意倾角连续横宽的直段指数。另有非高斯共形磁极限和 $1/2<\Delta<1$，固定有限个接头、各段充分长，逐段长度固定先去格距，中性磁词两面界同阶于 $\exp[-\sum_i l_i e_{\lvert q_i\rvert}(K_i)]$，$q_i$ 为切开该段后的一侧总荷。轴平行管可改用 M91 和上述磁条件 |
| M106 | [共轭奇源和末层积分](work/mass/sign.md)与[深 Higgs 窗的孤立磁通质量](work/mass/proca.md) | M95、M72–M73、M78–M79、M81、G2、G6、G9、G12、D12、D15、D18 | 原 GG 配平零增量，固定 $\kappa>0$ 和充分小的 $d$，先逐层热力学再取连续聚点，最后弱电荷。动能单位单次真实磁通的最低质量为孤立原子，$m_J=1+O(e^2)$，权重 $Z=1+O(e^2)$。余谱总量 $O(e^2)$，其质量下端的下极限至少为 $1+\min(\sqrt{8\kappa},2)$ |
| M107 | [一端三次流的长距离余项](work/mass/cubic.md)与[线性磁通余谱的首阈值](work/mass/third.md) | M106、M95、G6、G9、G13–G14 | 同 M106，$\mu=\sqrt{8\kappa}$。除去 $m_J$ 后，真实单流谱的质量下端趋于 $\min(1+\mu,3)$。若 $\mu>2$，任意固定 $\eta,\xi>0$ 下充分小的 $e$ 有 $\rho_{\rm rem}((3-\eta,3+\eta))\ge e^{4+\xi}$，未证阈值处有原子 |
| M108 | [中性局部词的共同低能分母](work/mass/neutral.md)和[中性点词空间的轻质量](work/mass/neutral-spectrum.md) | M106–M107、M95、M72、M80、D1、D18、G12、G14、G33、L40、L82–L83、L88、L105 | 同 M106。零总荷点词空间去真空后，共轭奇部的 $m_J$ 孤立壳重数恰为二，余谱下端趋于 $1+\min(2,\mu)$。$0<\mu<2$ 时偶部有重数一的孤立壳 $m_T=\mu+O(e^2)$，余谱下端趋于 $2\min(1,\mu)$。$\mu\ge2$ 时偶部谱底趋于二。两轻壳分别由一次磁通和一次中心热场生成 |
| M109 | [去掉有限个质量后的单场阈值](work/mass/outer.md) | M108、M106、M14、L96、G33、G12、G18、D15、D18 | 同 M106。单次中心热场质量支撑的首个有限聚点至多 $2m_J$，$\mu\ge1$ 时趋于二。若 $0<\mu<2$，单次真实磁通的首个有限聚点至多 $m_J+m_T$ 且趋于 $1+\mu$。未判断聚点附近的连续谱类型 |
| M110 | [轻质量的热导数和两标量阈值](work/mass/slope.md) | M106、M108–M109、D18 | 固定 $t<4\kappa$ 的紧段，$\lambda(t)=\sqrt{1-t/(4\kappa)}$。充分弱电荷时 $m_J$ 及 $\mu<2$ 时的 $m_T$ 光滑，导数为 $-c_i/(8\kappa\lambda(t))+O_\xi(e^{1-\xi})$，$c_J=1,c_T=\mu$，$\xi>0$，故均严格负。$\mu<2$ 时 $a(S_T)\le2m_T$，从而零增量热场的首个有限质量聚点趋于 $2\min(1,\mu)$ |
| M111 | [向上补场和路段附近的点积](work/guard/pulse.md)及[自由柱的奇谱与内部穿越](work/guard/ribbon.md) | M103–M104、M90–M91、背景混合压强与横向 FK 穿越 | 同 M104，$1/(1+\alpha/2)<\nu<1$ 时仍有 $s\,m_T(H_s)\ge c_\nu[\log(2+s)]^{-\nu}$。固定横宽的临界自由柱，若 $H_R\ge(\log R)^p$ 且 $p>(3-\Delta)\nu$，则场强 $H_R/(R^3v_R)$ 的物理奇谱隙趋于无穷。未推广到任意缓慢增大的剂量 |
| M112 | [固定剂量检验和零场绕圈的磁增压损失](work/guard/witness.md) | M111、M90–M91、磁单位及奇绕圈展开 | 临界柱界，固定自由横截面宽度，时间周期 $n\asymp R$。对 $0<\beta\le\beta_\chi$，先送格距再增大固定物理剂量，奇隙下极限无界等价于零场标出的第二色奇绕圈中，任意固定增压损失上界内的未归一质量上极限趋零。未排除小损失绕圈 |
| M113 | [三矢量处的真磁通谱聚点](work/mass/tri.md) | M106–M109、M95、M14、G9、G13、G33、D15、D18、L96 | 同 M106 的 GG 深窗，$\mu=\sqrt{8\kappa}\ge2$。除去任意有限个质量后，单次真实磁通谱的首个有限聚点趋于三。故对任意 $\mu>0$ 此极限为 $1+\min(2,\mu)$。未判定固定电荷时聚点是否恰为 $3m_J$ |
| M114 | [单流谱的三条传播线](work/mass/triple.md)、[低能三线系数](work/mass/cut.md)及[三倍矢量质量附近的谱密度](work/mass/threshold-density.md) | M113、M106–M107、M95、G9、G13–G14 | 同 M106，$\mu>2$。在三的某个固定邻域内，动能单位磁通质量谱乘 $e^{-4}$ 后依紧支连续测试趋于支在三及右侧的绝对连续测度。密度在三右侧严格正，$\beta(3+h)=h/[32\pi^2(\mu^2-4)^2]+O_\kappa(h^2)$，未断言固定电荷已有谱密度 |
| M115 | [两枚磁通的低动量试探态](work/mass/pair-test.md)与[双矢量阈下的三维偶谱空间](work/mass/below.md) | M113、M106–M108、M95、M80、G9、G12–G13 | 同 M106，充分弱非零电荷，零附近几乎处处的平面动量纤维中，去真空的中性共轭偶部在 $2m_J-\exp(-C/e^2)$ 以下至少三维。$\mu>1$ 时得到严格低于两簇阈值的额外谱，$1<\mu<2$ 时除原轻标量外至少二维，维数不直接计不同质量的个数 |
| M116 | [双矢量核的第二次消去](work/mass/pair-kernel.md)与[改用真实平移不变标签](work/mass/pair-coordinate.md) | M114、M95、M106、M108 | 同 M106，$\mu>1$。消去单根站线与两根修正键线后，偶端和双奇端的剩余核在实际末层平移不变标签中仍有超过 $2d$ 的中心距离指数率及正的相对距离指数率。该界不直接把双矢量传播延拓过两倍真实质量 |
| M117 | [大间隔三项二点检验](work/mass/long-shape.md) | M115、M106、M108、M60、M16、M71、M18、M80、M59、M13、B2、R16 | 自由 XY 柱界及正有限缩放磁质量，净流有分离质量表示，按流隙一计。对任意固定 $\kappa>0$ 的弱电荷 GG 深窗，取空间积分非零的指定法向窗，在一个充分大间隔比较原窗及其 Laplace 导数的三个镜像二点，即可排除任意长度比和非零共同实振幅下的匹配。未处理临界参数共同变化 |
| M118 | [双矢量阈下离散质量](work/mass/pair-spectrum.md) | M115–M116、M114、M106–M108、M95 | 同 M106，$\mu>1$ 且物理电荷充分弱而非零。全中性点词共轭偶部在 $(0,2m_J)$ 只有孤立的有限重数质量原子，每个紧子段至多有限个。低于 $2m_J-\exp(-C/e^2)$ 的总重数至少三，$1<\mu<2$ 时扣除轻标量至少还剩二 |
| M119 | [内部正场穿越与自由柱奇隙](work/guard/edge.md) | M90、M111、I71、正交端穿越比较 | 临界 XY 标准柱界下，正场 $h$ 中完整 $Q_{8L}$ 的第二色 FK 从 $Q_L$ 到外层的穿越率对所有外记录一致充分小，则任意矩形横截面的时间无限自由柱原格奇隙至少 $c/L$。有非零全格距磁极限时，$H_s=1/(s^3a_s)$ 给所有 M111 的 $\nu$ 以 $s\,m_T^{\rm fr}(H_s)\ge c_\nu(\log(2+s))^{-\nu}$，未得固定剂量同阶下界 |
| M120 | [双矢量传播的对数奇性](work/mass/pair-log.md)及[静止壳的核常数](work/mass/pair-vertex.md) | M118、M116、M114、M107–M108、M95、G14 | 同 M118，$\mu=\sqrt{8\kappa}>1$，总平面动量零。$\delta=2m_J-z\downarrow0$ 时带权双线算子为秩三项乘 $\log(1/\delta)$ 加有界余项，后者距阈值为 $O(\sqrt\delta)$。$\mu\ne2$ 时约化矩阵在迹及无迹上的二阶系数分别为 $c_0=(\mu^{-2}+(\mu^2-4)^{-1})/(4\pi)$、$c_2=1/(4\pi\mu^2)$。重合时另保留站槽 |
| M121 | [站线重合的三个极点](work/mass/pair-resonance.md)与[双矢量结合能的指数常数](work/mass/pair-rate.md) | M120、M118、M115、M108 | 同 M120，先连续后弱电荷。共轭偶部 $0<M<2m_J$，$\mu<2$ 时扣除轻标量。写 $\delta=2m_J-M$，两份满足 $\log(1/\delta)=1/(c_2 e^2)+O(1)$。另在 $1<\mu<\sqrt2$ 或 $\mu>2$ 恰有一份按 $c_0$ 同式，$\sqrt2<\mu<2$ 无其余，$\mu=\sqrt2$ 至多再一份且 $\delta\le\exp(-c/e^4)$。$\mu=2$ 另有一份 $\delta=e^2(2\log(1/e)-\log\log(1/e)+O(1))/(16\pi)$ |
| M122 | [静止二流的 Gram 矩阵](work/mass/pair-plane.md)及[阈下极化与真实二流可见性](work/mass/pair-spin.md) | M120–M121、M116、M118、M106、M115、D15、D18、G13 | 同 M121，以实际磁通的中心化二流读数检出扣除轻标量后的全部阈下质量。按 $c_2$ 的两份为同一质量的权 $\pm2$ 两重极化，其余若有均为单重、权零。$\mu=\sqrt2$ 的额外浅壳存在当且仅当迹方向 Schur 补 $\chi_e>0$，此时 $1/\log(1/\delta)\sim\chi_e$，已知 $\chi_e=O(e^4)$，符号未定 |
| M123 | [两种轻线的分割与中心频率](work/mass/mixed-kernel.md)及[含标量的静止两体顶点](work/mass/mixed-vertex.md) | M106、M108、M114、M116、M118、M120–M121、G14 | 同 M106，$0<\mu=\sqrt{8\kappa}<2$，$m=m_J$、$n=m_T$。混合奇部在 $m+n$ 下方的静止阈值行列式为二阶，$\mu<1$ 时双标量偶部在 $2n$ 下方为一阶。阈值矩阵分别为 $c_{-+}e^2 I_2+O(e^4)$ 和 $c_{++}e^2+O(e^4)$，$c_{-+}=(6-\mu^2)/(2\pi(1+\mu)(4-\mu^2))$，$c_{++}=3\mu/(8\pi)$ |
| M124 | [一次磁通第二质量与双标量孤立壳](work/mass/mixed-pole.md) | M123、M106、M108–M110、M116、M118、M121–M122、G13 | 同 M123，充分弱非零电荷。全中性点词奇部在 $(0,m+n)$ 恰有 $m,M_{-+}$，各重二，均由一次磁通检出。$\mu<1$ 时偶部在 $(0,2n)$ 恰有 $n,M_{++}$，各重一，后者由中心化二流检出。两种第二壳距各自阈值 $\delta$ 满足 $\log(1/\delta)=1/(c_{\pm+}e^2)+O(1)$。一次磁通谱首个聚点为 $m+n$，一次热场为 $2\min(m,n)$，后式排除 $\mu=1$，$\mu\ge2$ 时热场为 $2m$ |
| M125 | [第二极点的权及磁通阈值连续谱](work/mass/mixed-cut.md) | M123–M124、M95、M106、M118、M120、G14 | 同 M124，$0<\mu<2$，$L=m+n$、$\delta=L-M_{-+}$。动能归一磁通第二极点权 $Z_2\sim e^2\delta\log^2(1/\delta)/(\pi((1+\mu)^2-1)^2)$。固定小段 $[L,L+h_0)$ 上质量谱绝对连续，内点密度严格正且实解析。按 $x=(M-L)/\delta$ 推前并除以 $Z_2$，弱电荷时对连续紧支测试趋于 $\delta_{-1}+\mathbf1_{x>0}\,dx/((\log x)^2+\pi^2)$ |
| M126 | [双矢量束缚态与一次磁通首个聚点](work/mass/pair-insertion.md) | M118、M121–M122、M109、M113、L96、D15，较小阈值见 M124 | 同 M121，$\mu>1$。每枚额外双矢量阈下质量 $M$ 都给一次磁通谱首个聚点 $a(S_Y)\le m_J+M<3m_J$。$\mu\ge2$ 可取较轻的迹方向质量，故与三倍质量的间距至少为该壳结合能，未判定取等。$1<\mu<2$ 已有 M124 的精确式 |
| M127 | [一枚方差校准整段质量](work/mass/calibrate.md) | M73、M71、M18、L93、G21–G22、G91、B2 | 齐次 GG 任一固定处方先连续再取任意 $R_j\to\infty$。若目标质量谱乘子族随参数连续不减、彼此不同且局部一致受 $Cp$ 控制，同列在稠密参数集已逐正频率匹配，则按任一固定有旋窗方差调温即给两侧乘子在参数和正频率紧集上一致匹配，方差跳幅趋零。未据此识别不可见的低谱端 |
| M128 | [一条有隙匹配列决定下侧接近方式](work/mass/approach.md) | M127、M18、M73、G22、D76、M64 | 同 M127 的 GG，$R_j$ 递增且 $R_{j+1}/R_j\to1$。若每个尺度一份质量的乘子趋于有隙目标 $F(p)\asymp p^2/(1+p)$，则 $F(p)/p$ 严格递增至 $K\in(0,\infty)$，质量从下方趋于唯一有限 $t_*$。任意 $t\uparrow t_*$、$R\to\infty$，$R/\ell_h(t)\to a\in(0,\infty)$ 时两侧乘子趋于 $aF(p/a)$，比值趋无穷时趋零，趋零时仅得下极限至少 $Kp$ |
| M129 | [校准后的带荷磁通与积分热响应](work/mass/dose-source.md) | M127–M128、L93、G21、G96、L81、T18 | 若 M127 同列同稠密参数及同一调温已有真空归一的中性整数点表实源配对收敛，目标连续且标度单位不随质量变化，则任一允许调温在参数紧段上一致匹配。实开盒收敛传至复管紧集及源导数。目标严格正时，先积分热响应、再耗尽热盒、最后送观察尺度，得到目标端点对数差，未得逐点热斜率 |
| M130 | [一般磁盒和的横色质量下界](work/guard/chord.md)及[正场屏蔽的柱曲率代价](work/guard/cost.md) | M103–M104、M119、M38、正交端穿越与临界盒和估计 | 临界自由 XY，$a_s^2=X_s/s^3$、$H_s=1/(s^3a_s)$、$L_s=1+(s/X_s)\sum_{j\ge0,\,2^j\le s}2^{-j}X_{2^j}$。标准柱一致有界时，$s\min(m_T,m_T^{\rm fr})(H_s)\gtrsim1/(\sqrt{L_s}\log(2+s))$ 对任意矩形自由柱宽一致。另仅取柱曲率 $\mathcal T_s=s^{o(1)}$ 及 $X_s=s^{p+o(1)}$，全格有 $\log m_T(h)/\log h\to2/(3+p)$ |
| M131 | [正场扭角代价和化学势增压](work/guard/helical.md)及[全部格点频率的两种极化](work/guard/polarization.md) | M130 的盒和单位、H39、H1、I52、实角及虚角比较 | 临界 XY 取 $h=H_s$，$X_{\lfloor\delta s\rfloor}\le(1-\eta)X_s$。只在 $s,As$ 两尺度有柱界即给刚度 $\rho(h)\asymp s^{-1}$、实扭角代价 $F_h(k)\asymp s^{-3}\min(1,s^2\lvert k\rvert^2)$。全尺度柱界下令 $p=\lvert2\sin(k/2)\rvert+s^{-1}$，平面波流方差与 $p\lvert u_\perp\rvert^2+\lvert u_\parallel\rvert^2/(s^3p^2)$ 同阶，$\lvert u\rvert\le c_*p$ 时相位平均的实角代价及实增压亦同 |
| M132 | [轴段四点与一次流定标](work/mass/axis-charge.md)及[同尺度纯点数据的磁通下界](work/mass/hinge-charge.md) | L19、L61、L81–L82、L93、G22、M63–M64、M127、D76–D77 | 连续 GG 任一单侧，固定 $b\ne0$。同尺度共同定标下，距离 $4R$ 的单极二点有正下界，距离 $R$ 的二点和两份镜像四点有上界，则六个固定磁通字符中至少一个均方偏离一，$c_e^2 R f_t(R^{-2})$ 有正下界。另在轴段跨尺度二、四点幂界 $\Delta<3/4$ 及各子尺度乘子界下，$R\rho_t([0,C/R])$ 有正下界 |
| M133 | [单极点对的磁通紧性与端点接触](work/mass/charged-window.md) | M132、M127、G21、L54、L81–L82 | 质量在紧段，端点相距 $4R$。按指定 $B(s)$ 有终端二点下界、各子尺度二点及互离四点上界且 $B(R)/B(s)\lesssim(R/s)^{2D}$。$D<3/4$ 时一枚非梯度窗在当前尺度的真空方差界给带荷归一磁通的 $0<p<1$ 阶矩界。任意有限 $D$ 下各子尺度逐窗真空指数矩界给带荷全指数矩，避开端点的窗决定重叠窗极限 |
| M134 | [允许柱曲率增长的自由侧壁比较](work/guard/rim.md) | M90、M103、M119、M130、H1、正交端比较 | 临界自由 XY，$B(u)=1+\max_{j\le\lceil u\rceil}\mathcal T_j$。正场下完整盒的横色条件穿越在尺度 $L$ 一致充分小，$R\ge C L B(C_0 R)^2\log(2+B(C_0 R))$ 时任意矩形横宽自由柱的奇隙至少 $c/R$。$\mathcal T_s=s^{o(1)}$、$X_s=s^{p+o(1)}$ 时 $\inf_{\rm fr}m_T^{\rm fr}(H_s)=s^{-1+o(1)}$ |
| M135 | [端角逐对舒张和正场频率检验](work/guard/arc.md) | M131、H1、XY 多端弦长及单频比较 | 有限铁磁 XY 图，沿分段光滑路径各对场端弦长不减，负对数配分比的增量至少为按场强乘积和横色二点加权的弦长平方增量之半。齐次正场下任意格频的恒扭角代价至少 $V_h(k)/2$，方向余弦波的相位平均代价在 $(1-\cos(2t))V_h(k)/8$ 与 $t^2V_h(k)/4$ 之间，$\lvert t\rvert\le\pi/2$ |
| M136 | [正场净流白噪声](work/guard/mist.md)与[磁窗和净流混合压强](work/guard/haze.md) | M111、M130–M131、正场矩界和横色指数衰减 | 临界自由 XY 标准柱界，$h=H_s$，$s,L\to\infty$，$L/s,Lm_T(h)\to\infty$。净流乘 $\sqrt s/L^{3/2}$，中心磁窗乘 $(\chi L^3)^{-1/2}$，有限组复源配分比在紧集上一致为三组白噪声的母函数乘积加 $o(1)$。纵磁、横磁、净流强度分别为 $b(h),1,s\rho(h)$，保留同边接触，未要求角和整数流在格上有共同概率实现 |
| M137 | [静态压强和全部荷扇区](work/mass/static-charge.md)、[纯读数给出的互离混合核](work/mass/joint-charge.md)及[分离长列与点板](work/mass/array-charge.md) | L93、R72、R56、L19、L54、L61、L82–L83、L85、L96、M63–M64、M127、M133、G21、I6–I7、I9、I12、R1 | GG 连续单侧，若指定真空静态窗压强一致有界，则全荷空间法向磁通的能量截断范数为 $O_f(1+L)$。另在 R72 共同旋转下，纯单极核的互离上界及真空磁通各阶矩界给全部互离混合核的解析紧性，保留位置导数、反射正性及 Ward。聚点中的两类纯词长列界可控制整个混合空间的插入板 |
| M138 | [临界纯单极匹配的三点和谱下界](work/mass/critical-charge.md) | M137、M127、G22、L93、R1、R3–R4、R10–R11、I12、磁应力四点 | 假设纯单位点核匹配 XY 共形磁场，$B>0$ 且指定双磁向量的有界伸缩谱段只取有限值，另用 M137 静态压强或真空各阶矩和聚点纯流长列检验。带反荷点对的一次磁通三点取规范值，$B_J>0$。任意 $0\le a<b$ 有 $\liminf_R c_e^2 R\rho_{t_R}((a/R,b/R))\ge(b-a)/(16\pi B_J)$，故 $Rm_J(t_R)\to0$。未证匹配输入 |
| M139 | [只给宏观弱律的带点极限](work/mass/weak-charge.md)与[互离混合核恢复磁通接触](work/mass/contact-charge.md) | M137–M138、M133、I1、I3、I12、G5 | 同 M137 的旋转与纯点上界，真空特征函数趋于有连续各阶矩的弱律，则离荷窗有带点聚点并可在极限内微分。对 I3 的指定 XY 目标，若纯点及互离混合核匹配，另取真空弱匹配或实际真空各阶矩界、完整二点匹配及目标乘子线性上界，则离开磁窗的流窗任意重叠仍匹配。仅弱输入时未给极限前微分收敛 |
| M140 | [无柱界的正场长波压强](work/guard/vapor.md)与[次幂曲率下的磁流白噪声](work/guard/drizzle.md) | M130、M136、正场横色质量、刚度与路径截断 | 临界自由 XY 齐次正场 $h\downarrow0$，$Lm_T\sqrt\rho\to\infty$、$\chi\log(2+L)/\sqrt{\rho L^3}\to0$ 时，以实际刚度 $\rho$ 作单位的净流在 $L$ 尺度趋白噪声，母函数复紧集一致，无需柱界。若 $\mathcal T_s=s^{o(1)}$、$X_s=s^{p+o(1)}$，则 $h=H_s$、$L\ge s^{1+\epsilon}$ 即可，含纵横磁窗 |
| M141 | [缓变正场的小流速局部压强](work/guard/cell.md) | M140、M130–M131、M136、分块正场估计 | 同 M140 的次幂曲率版本，$h_x=H_s b(x/L)$，固定正上下界的 Lipschitz 剖面。$0<a\le s^{-1-\epsilon}$、$L\ge s^{1+\epsilon}$，边中点窗 $A=a F(\cdot/L)$ 的实增压、实相位代价与方差之半均为 $\tfrac12a^2L^3\int\rho(H_sb)\lvert F\rvert^2+o(a^2L^3\rho(H_s))$ |
| M142 | [正纵场中平行磁通管的费用](work/guard/tube.md) | M130–M131、M141、正场磁化上界 | 临界 XY 标准柱界、指定盒和增长及 $L_s$ 有界，$h=H_s$，$N=L/s\to\infty$ 且 $\log\log(3+s)=o(\log N)$。固定多根宽度 $O(s)$ 的平行外加管，实增压、相位代价与方差之半均为 $\pi\rho(h)L\lVert v\rVert_2^2\sum_{ij}\gamma_i\gamma_j\log(L/d_{ij})+o(\rho(h)L\log N)$，$d_{ij}=\max(s,\lvert b_i-b_j\rvert)$ |
| M143 | [磁通窗穿过多个单极](work/mass/endpoint-charge.md) | M139、M133、M137、L93、I1、I3 | 取 M139 任一匹配输入及 M133 的跨尺度单位荷二、四点上界，无需终端二点下界。磁通测试可穿过任意有限组互离单位点荷，$D<3/4$ 时当尺度单窗方差界、$D<1$ 时各子尺度单窗方差界均足以传递特征函数。有限 $D$ 下逐窗各子尺度全部矩界还给极限前流矩收敛 |
| M144 | [有序质量的奇点对 Gram 界](work/mass/odd-charge.md)及[同号磁对温差的体积幂](work/mass/pair-dose.md) | L82、L87、L89、L93、L126、G31、R72、M143、R1、R15、I1、T3、T7、T12 | GG 同一紧段内的有序质量，带一对端点的交叉加权磁通一阶差，经位置积分后模平方至多为真空方差差乘纯四点温差的正半定型。另在 XY 共形磁子列及 R15 有界升温输入下，先连续再缩窗，指定互离小盒上的和差四点交叉差的绝对积分为 $O(\delta^{-K}s^p)$，$1<p<\min(2\gamma,3-d_0)$，$\delta$ 为盒距 |
| M145 | [逐点转角的整数涡旋线](work/guard/vortex.md) | M131、M141–M142、XY 角相位比较与竖直线估计 | 同 M142 的临界柱界、盒和增长及长度条件，横宽 $8L+1$ 的自由柱，齐次纵场按固定整数绕数逐点转角，涡核缩至单格。对任意 $n\ge L$，$\log(Z_+/Z_\phi)/n=\pi\rho(h)\sum_{ij}q_iq_j\log(L/d_{ij})+o(\rho(h)\log(L/s))$，允许中心移动、重合。未及未平滑管的实化学势或方差 |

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
| T30 | [双角平方与最低中性偶标量的单重性](work/crossover/simple.md) | XY 径向谱和融合、荷一底层单重性、双副本实投影 | 临界自由 XY 共形磁子列，$1/2<\Delta<3/4$，磁二点平方局部无对角损失，径向每个有界能带有限维。若内部 $O(2)$ 不变部的去真空底 $d<2$，则该层单重，实中性磁词投影系数同号或为零。未预设最近邻能量或两枚磁点可见此层 |
| T31 | [最近邻能量的最低标量分量](work/crossover/active.md) | T30、XY 磁模板及应力识别、单盒恢复或匹配单环 | 临界自由 XY 非零全格距共形磁场，标准柱界及单盒磁恢复，内部单态去真空底 $d<2$。也可用 $B>0$ 和匹配单环替代单盒恢复。平行单键临界协方差的平方根 $p_R$ 与整壳一阶预测同阶，正则变化指数 $-d$。中心化单键除以 $p_R$ 后在互离热磁核中趋于最低单位标量，未定慢变因子 |
| T32 | [临界单键定标的全格距热律](work/crossover/law.md) | T31 的单盒版本、S12、T3–T4、T12、T14、T16、T27、T29、R16、R19–R20、R45、M16、M42 | 同 T31 的单盒版本，$T_R=R^3p_R$。紧支温表和整空间有界非正温表的磁流响应沿全格距确定，含流接触和紧支热导数。$b_R=\beta_\chi-t/T_R$ 时 $Rm_{\rm ax}\to Mt^{1/(3-d)}$，可见磁谱底同值，分离流谱底为其两倍。$M>0$ 等价于单位剂量李杨边为正或磁化率有限，未排除 $M=0$ |
| T33 | [临界球内的一次热差](work/crossover/transfer.md) | T30–T32、磁径向能带及热模板 | 同 T32，单位球内两份外测有径向向量表示，$U(1)=1$、$V(1)=0$，且反对称双副本外测满足指定双角平方正性。若 $V$ 在内部不变磁词上非零，则每个非零非负球内光滑紧支窗 $b$ 均有 $\int b V(Y)>0$。缩球范数上界另保留 $\epsilon\lVert v\rVert$ 项 |
| T34 | [均匀升温的低阶磁流响应](work/crossover/response.md) | T32、R18、R45、T29 | 同 T32，$y=3-d$。同色两磁窗或真净流方差从临界向正剂量的变化由临界热三点和体压强导数给出，扣除两项后误差为 $O(t^{d/y+\delta})$，某个 $\delta>0$。$d>3/2$ 时右导数为 $-3\int K_B$，$d=3/2$ 时有 $t\log(1/t)$ 项，$d<3/2$ 时有 $t^{d/y}$ 项。含同键接触，无需正剂量开隙 |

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
| R50 | [精确类空交换与球面小窗](work/radial/speed.md) | R48–R49、L93、L82，实时间另用 L96–L97、L101 | 齐次 GG 两组固定端词，去常数后质量至少为 $M$ 则各方向有 $Ce^{-ML}/L$ 上界。轴向率为 $M$ 且满足文中常数项条件时，各方向固定物理宽球面窗内上确界有同一率。另在普通配平点得到严格类空局域性 |
| R51 | [任意方向与纯点端形的同一指数率](work/radial/direction.md) | R50、M65、M62、L93–L94、G82、L92、L84、R48、D47–D48、L90、G62、L54 | 齐次 GG 可微点或所选单侧律，先去格距。两端总荷为 $-b,b$，各自直径和总变差有界，按组内 Coulomb 项与回路有限部分定标，远距指数率一致为扇区谱底。允许方向、端形和组内合并速度任意改变 |
| R52 | [任意多单极的复角与零点检验](work/radial/turn.md) | L93、L85、R48–R49、L98、G82、L95、G45、I5、两斜镜延拓 | 齐次 GG 全部整数荷互异点核旋转不变，等价于每个平衡单位荷阶数各有正测度的一般位置配置，某一固定坐标面复角延拓在一个 $2\pi$ 周期带内的零点按重数少于十六。未验证此判据 |
| R53 | [由固定阶纯单极旋转传到同阶全部热磁通响应](work/radial/decoration.md) | L93、L82、I5、D15、L61、L81、L2、L85、G78–G79、G27、L87、L90，检验另用 R49、R52 | 固定 $n,l\ge1$，各 $n$ 枚 $\pm l$ 荷互离。任一齐次律该阶纯点旋转等价于全部可微点和两份单侧值上同阶含任意热磁通源的联合旋转，含接触与穿点测试。未给磁点互碰的乘积 |
| R54 | [单极二点和单荷平均场的首个角偏差](work/radial/multipole.md) | L93、P14–P16、D50、D15、R48–R50 | 齐次连续点律，先去格距再送远距。二点扣球面均值后的 $r^{-5}$ 项及正平台下单荷平均场扣 Coulomb 场后的 $r^{-6}$ 项，分别为 $\sum_i\partial_i^4G_0$ 及其梯度乘常数。系数只读零平移质量，允许为零 |
| R55 | [最高角频率与点对数目](work/radial/degree.md) | L93、R52–R53、I5、L108、角向量延拓 | 固定荷量 $l\ge1$，$n$ 对平衡纯点的最高角频率 $d_n$ 超可加，与齐次质量及单侧选择无关。有限时是八的倍数，加入热磁通源不提高上限。几乎每个一般位置每 $2\pi$ 周期带有 $2d_n$ 个复零点，允许无穷。全阶旋转等价于 $\liminf d_n/n=0$ |
| R56 | [固定宽度点板的旋转检验](work/radial/tilted.md)与[快度增长的量化](work/radial/quantum.md) | L93、L85、R48–R49、R52–R53、R55、角向量延拓 | 齐次 GG 纯正负单位荷空间。固定正宽度倾斜点板范数的快度增长指数等于 $\frac12\sup_n d_n/n$，取四的非负整数倍或无穷。在一份质量和宽度下 $\liminf_{u\to\infty}e^{-4u}b_s(u)=0$ 等价于所有齐次单侧值和可微点全阶混合旋转，尚未验证 |
| R57 | [同向点链的总快度谱](work/radial/chain.md)及[固定能带检验](work/radial/window.md) | R56、R55、L105、L85 | 配平点，纯单位荷空间两侧按 $K_u=H\cosh u+P_x\sinh u$ 截至 $L$，$A_L(R)$ 为 $0\le u\le R$ 的板型范数上确界。全旋转等价于每个正整数 $L$ 有 $\liminf_{R\to\infty}e^{-4R}A_L(R)=0$，允许各能带取不同快度列 |
| R58 | [只看零荷到一荷的快度增长](work/radial/sector.md) | R56–R57、R55、L97、L114、L82、L107、L93 | 同 R57，输出保留整个一荷扇区。从全部零荷点词空间出发保留 R56 的全阶增长指数，限制输入为热磁真空循环空间时指数为 $d_1/2$。未验证仅凭两点旋转推出全阶旋转所用的额外投影条件 |
| R59 | [空板内任意实磁源的对数代价](work/radial/esscher.md) | L2、L45、L54、L74、L80、L84、L87、L98、G74 | 配平点紧盒中 $k$ 枚平衡单位荷，$a=k\Delta$。若 $2a<1$ 且互距至少 $h$，实闭源置于单张空板，或任意固定 $k$ 且各点时刻互距至少 $h$，实闭源可跨多张空板。均留法向余量 $0<h\le1$，扣除 Coulomb 和高斯项后 $W_q(v)\le C_k\epsilon^a h^{-2a}$，与幅度、支撑大小无关，多板情形先固定 $h$ |
| R60 | [首个非旋转阶的新增子空间](work/radial/filtration.md) | R53、R55–R58 | 普通配平点，若前一阶共同角频率 $d_{j-1}=0$，则第 $j$ 阶只需检验交替添一枚单位荷后 $\mathcal X_{j-1}\to\mathcal X_j$ 的压缩。任意正板宽的快度增长指数为 $d_j/2$，有限能带检验等价。此前各阶旋转且某一步新增空间为零即得全阶旋转 |
| R61 | [穿点实磁源的共同平移](work/radial/translate.md)与[任意多点的空带插值](work/radial/lowpass.md) | R59、G78、G8、L2、L48、L54、L74、L80–L81、L88、L93、分离解析图 | 有界实质量、紧盒内任意固定 $k$ 枚平衡单位荷，互距至少 $h$，$\epsilon\le h\le1$，$a=k\Delta_1$。任意实平方可和源可穿点，$W_q(v)\le C_k\epsilon^a(h^{-1}+\lVert Pv\rVert_2^2)^{2a}$，$a<1/2$ 时指数可降为 $a$。固定分离的连续律保留 Maxwell 二次项，上界只多对数代价 |
| R62 | [一个固定间距的涡线角乘积](work/radial/vortex.md)和[非负读数的取等判据](work/radial/intensity.md) | L126、L82、L108、R53、R55、R58 | 普通 GG 配平点，任一固定高斯平滑宽度和非零位移的复角乘积过程确定全部中性角积。按指定转角比较过程同律等价于所有齐次质量的整数单极和热磁源全旋转。垂直于转轴的位移另有单个非负读数的取等判据，等价于全旋转且中性积由横向场和热场可测，未证取等 |
| R63 | [粗标量的常量二次投影](work/radial/coarse.md)及[物理热场的局部平方恢复](work/radial/square.md) | L126–L127、R62、L81、G30、G33–G35、G37–G38、G41、G79、D11、D23 | 普通 GG 配平点或具备相同高层输入的齐次端点，先热力学、再去格距、最后送停止高度。固定物理窗的中心热场由粗标量模平方及 Poisson 横向场的局部中心平方分别在 $L^2$ 恢复。R62 的条件期望可仅用横向场，尚未由此得到涡线角的可测性 |
| R64 | [有限最高角频率的近镜像信号](work/radial/mirror.md) | R53、R55–R56、R61、G78、L93 | 普通 GG 配平点，若 $d_n<\infty$，平分点表的时间镜面给最高模式的带源反射正性。若 $0<d_n<\infty$，存在固定严格分时表，镜面移到距首点 $r$ 时，所配实源范数为 $O(r^{-1/2})$，一侧自配的最高模式有严格正下界。未排除无限频率 |
| R65 | [横向场函数与真实磁通板](work/radial/wick.md)、[分离磁通逼近热场](work/radial/split.md)及[实时间局部代数](work/radial/spacelike.md) | R63、L126、L96–L97、L106–L107、L114、L61、G34、G38、G40–G41、D12 | 普通 GG 配平点，正 Poisson 律中局部旋度测试的有界函数可读成全部整数荷空间上的板算子，算子范数不超过函数上确界。真空循环空间及全荷直和上，任一开双锥内单用真实磁通生成的实时间 von Neumann 代数已包含热场。未推出双锥 Haag 对偶或真实欧氏概率中热场对磁通可测 |
| R66 | [平面磁源修正的涡线角](work/radial/boundary.md)和[一张时间片的角乘积](work/radial/plane.md) | R65、R58、R61–R62、L46、L54、L81、L83、L96–L97、L126、D11、G78 | 普通配平点，附加指定平面相位后，互离单位角词和正半空间局部旋度读数满足反射正性。同一时间片一份平滑乘积或强度的正半空间条件期望范数取等，即得零荷点词全由真实磁通生成。再有纯两点旋转，或直接满足含指定转角的取等判据，可得全整数荷及热磁源的旋转协变，未证取等 |
| R67 | [时间锥内的磁通和旋度代数](work/radial/radiation.md) | L96、L107、R50 | 普通有隙 GG 配平点，在各固定荷扇区及其直和上，实时间磁通或热场 $A$ 在全时空、开未来锥或开过去锥中生成的代数等于 $\Box A$ 的代数，磁通还与其旋度生成相同代数。未在双锥中得到此等式 |
| R68 | [附着角的中性反射空间](work/radial/onto.md)与[片上强度的预测误差](work/radial/prediction.md) | R65–R67、R58、L46、L54、L61、L81、L83、L96–L97、L125–L126、G78 | 普通有隙 GG 配平点。附着角中性词与半空间旋度读数的反射闭像为全部零荷空间 $\mathcal H_0$，只用旋度则为 $\mathcal V$。单个片上强度按 $t>-l$ 的局部旋度预测，误差满足 $\limsup l^{-1}\log(1/\varepsilon(l))\le\inf\operatorname{spec}(H\vert_{\mathcal H_0\ominus\mathcal V})$，未证明余空间为空 |
| R69 | [两根分离的实磁通管与单极点对](work/radial/path.md)及[整数弦和实管的共同正积分](work/radial/tube.md) | R65–R66、R58、R53、R61、L2、L44–L45、L72、L74、L93、L126–L127、G8、G34、G39、G78 | 普通有隙配平点，先连续再令管宽趋零。平行反向等长双管及其转动的归一配分比若趋于对应点对值，另在正测度配置上有镜像双管和管与点对的同一比较，则全部整数点荷与热磁源联合旋转。共同正积分给固定数目互离段的原格表示和管自项粗界，未取得所需比值收敛 |
| R70 | [沿管的小实势](work/radial/representative.md)与[确定联络的软钉核](work/radial/pin.md) | R69、R61、L72、L80、G44、D9 | 固定有限条互离直段，各段可用整数弦或实管。高层守卫中可令管邻域的真空实势满足 $\sup\lvert B_j\rvert/g_j\le Cg_j^{-3/4}$。确定背景另以实树规范给出软钉核一致隙及尾界，固定粗层先去格距再缩管时两种背景的核元差趋零 |
| R71 | [直管的参考作用](work/radial/row.md)、[无散键系数的填充](work/radial/sweep.md)、[多项式的跨层估计](work/radial/carry.md)与[两阶作用提取](work/radial/expansion.md) | R69–R70、L72–L73、L80、G34、G37、G45、D23 | 固定直段的整数弦或实管，辅助条件积分中提取一阶及二阶多项式。归一父梯度在管内为 $O(\ell^C g^3/R^2+g^{12})$，管外为 $O(g^{12})$。R70 小实势下扣去零父表常数的逐层误差至多 $C\ell^C g^{1/4}$，固定高度缩管回到整数弦系数，未要求管自项之和收敛 |
| R72 | [真空正历史中的直管比较](work/radial/history.md)与[全部整数点单极的旋转](work/radial/rotation.md) | R69–R71、R53、R58、R65、R67、L73、L80、L82、L93、L126 | 普通有隙配平点先送周期、格距再缩管，固定有限条互离直段的归一交叉比趋于点对值，全部零荷点词由真实磁通从真空生成。传到任意实齐次质量平方增量的可微点或单侧，互异整数单极与光滑紧支热磁源联合 $SO(3)$ 协变，保留 Maxwell 因子和源接触项。真空生成结论限于配平点，两阶提取及正历史相对误差待复核 |
| R73 | [整格正场排除低次独立点](work/screen/whole.md) | R1、M94 的整格检验、R38–R39、T16、XY 小接线严格幂及整壳传递 | 临界自由 XY 的非零共形磁子列，$1/2<\Delta<1$，整格正场压强检验成立。预测次数 $p<4\gamma$ 且一镜上对磁词满足单点正交及镜像点对分解的插入为零，$\gamma>1/2$。另有磁应力四点 $B>0$ 时，每个聚点的实际角流都是维二几何守恒初级，平移质量谱 $\pi C_*\,dM$，仍允许纯磁空间外的分量 |
| R74 | [共同聚点上整数荷与原流的接触](work/screen/contact.md) | R73、M94 的整格检验、S11–S13、S21、I4 | 非零全格距共形磁极限及整格正场检验下，一条普通磁腿和实际键流互离核的共同收敛列唯一决定整数荷混合核、互离位置差商及任意重叠的净流响应。另取 $B>0$，每个固定荷和其共轭的一流三点在全格距成立，含接触。未得两流系数的选列无关性 |
| R75 | [带荷形状因子给出的磁通谱下界](work/radial/dispersion.md) | G22、M64、L124、M69、单通道解析及增长条件 | 反号标量粒子质量 $m>0$、荷 $\pm b$。假设两粒子散射等距、形状因子满足指定割面解析、边值及圆盘增长条件，$\lvert F(0)\rvert=\lvert b\rvert$。按有限阈下极点作 Blaschke 修正得 $b_*$，则 $m\chi\ge b_*^2/256$、$\lVert c_e^2\rho\rVert\ge m b_*^2/16$，绝对连续部密度在 $(2m,\infty)$ 几乎处处为正。未给满足前提的临界 GG 列 |
| R76 | [单腿因果交换子](work/radial/causal.md)、[扩维波数据](work/radial/dyson.md)及[延迟核实边值](work/radial/retarded.md) | R72、L96、L107、M14、M69 | 穿越的候选推导。唯一有隙真空、协变局域场、局部荷、正谱锥及所列次指数能带界下，取带荷最低孤立标量壳 $m$。固定图另要求单腿至某个 $m'>2m$ 以下只有有限种质量、真空流在 $2m$ 以下仅有限个正质量。消去指定低壳后给单腿交换子的扩维 Cauchy 数据、延迟核及近光线边值估计 |
| R77 | [质量壳的复变量](work/radial/vertex.md)、[近光线高能界](work/radial/high.md)、[单荷至真空两粒子的穿越](work/radial/crossing.md)及[有限动量窗的类空图](work/radial/graph.md) | R75–R76、L96、L124 | 同 R76，另用紧转移及入态等距性。候选论证由局部荷得到 $F(0)=b$，割线上边值识别反号两粒子振幅，近光线增长指数 $47/100<1/2$，从而适用 R75。逐窗选图只需单腿最低原子孤立，仍要求真空流在 $[0,2m)$ 只有有限个正质量 |
| R78 | [双孤立壳与高质量连续谱](work/radial/channel.md)和[一条孤立壳及任意外谱窗](work/radial/band.md) | R76–R77、L124、M113 | 候选定性穿越。取所列局域性、能带及散射输入。孤立壳 $0<M\le N$ 的静止邻域矩阵元非零，中央场真空谱底 $d>\lvert M-N\rvert$，则充分高质量的绝对连续部密度几乎处处为正，$d\ge M+N$ 可从两壳和起。另有多项式能带界时可换一腿为紧窗 $M\le M_+$，若 $d\ge M_++N$ 且壳窗间非零，结论从 $M_++N$ 起 |
| R79 | [深 Higgs 窗的两条绝对连续谱](work/radial/higgs.md) | R78、M106、M108–M110、M113–M114、M121、M124–M126、G33、L107 | 同 M108 的弱电荷配平聚点，依赖 R78 候选穿越，$\mu=\sqrt{8\kappa}$、$m=m_J$，$\mu<2$ 时 $n=m_T$。磁通谱绝对连续部在 $\mu<2$ 时从 $m+n$ 起、$\mu\ge2$ 时从 $3+\eta$ 起几乎处处密度为正。热场对应下端在 $\mu<1,\mu=1,\mu>1$ 分别为 $2n,2+\eta,2m$。含 $\eta$ 时先固定任意 $\eta>0$ 再取充分弱电荷，未排除并存奇异谱 |
| R80 | [镜面正锥与维二流的单纯性](work/screen/cone.md)及[一次原流识别与二点余量](work/screen/single.md) | R1、R4、R8、R10、R39、R73–R74、S1、S12–S13、M94 的整格检验、XY 磁径向谱 | 临界自由 XY，非零全格距共形磁极限及标准柱界。磁空间内行列式表示的维二极向量初级至多一份。加 $B>0$ 得普通磁腿前一次原流的全列识别。另有整格正场检验可及整数荷，真空二流多出的系数取遍非负紧区间。全部磁流响应与规范流相同当且仅当 $\limsup_m(-m^4 E j_1(0)j_1(me_1))\le C_J$，此界尚待证 |
| R81 | [几何正交流的镜面正性](work/screen/residue.md) | R80、R73、R40、R47、XY 同反号偶层界 | 同 R80，$B>0$，指定聚点实际流为几何维二初级。正交余流 $K=j-\mathcal J$ 的法向分量可与实际流共同加入镜面正锥。若 $K\ne0$，则 $K\Phi$ 子空间底 $d\ge2+\Delta$，由极向量初级取到。若严格大于，则 $d\ge3$ 且另有同能自旋二初级，未排除简并 |
| R82 | [质量尺度的单位荷与临界二点下界](work/radial/scaling.md) | R75、R77 的候选穿越、G22 | 同耦合齐次 GG，固定整数荷 $b\ne0$ 逐项满足 R77，$m=m_b\to0$、$\beta_*=\inf_m b_{*,m}>0$。若上端真空流乘子 $A_*$ 支配各 $A_m$，则 $\limsup_{Q\downarrow0}A_*(Q)/Q\ge\sqrt3\,\beta_*^2/288$，质量递减且相邻比趋一时可换下极限。另有 $A_m(2m)=O(m)$ 时放大后弹性核沿子列在类空紧段至零点局部解析收敛，零点值为 $b$ |
| R83 | [低频流交换子与弹性振幅](work/radial/compton.md)及[局部读数的一粒子压缩](work/radial/elastic.md) | R76–R78 的单壳局部论证、L107、L123、M137、I7 | 齐次 GG 质量单位下，真单极检出的非零荷最低标量壳简单，余谱至少 $1+\gamma$，真空单流质量至少 $\gamma>0$。有协变局域荷、指定反射和点时间流共同多项式带界，则弹性因子在零点共同复邻域有界解析，$f(0)=b$。固定双锥局部流代数单位球压回该壳，扣真空后核在紧动量片有各阶一致光滑界。加静态压强界可及固定长度光滑流词 |
| R84 | [磁荷一粒子的质量尺度极限](work/radial/representation.md)及[类空锥外的酉等价](work/radial/cone.md) | R83、R72、L96、L107、L118、M137、I7 | 同 R83，$m=m_b\to0$，中性非真空也有共同相对隙，另取真空静态压强界及能量域、强局域性、总荷和全旋转输入。放大后同列得到真空及 $\pm b$ 三份局域流表示，放大荷的酉群强读出各总荷，全局两两无交织，任一指定类空锥外彼此酉等价。$A_m(m)\asymp m$、$\chi_m\asymp m^{-1}$，无需阈下有限谱，未给有界双锥定位或单极点场 |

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
| G88 | [点单极的严格局部热响应](work/gauge/dose.md) | L93、L74、G30–G32、G79、L87、L90、D18、M65–M66、L37、D5、L82 | 齐次 GG 可微点或单侧律。任一合并后非零的中性整数表 $q$ 和正测度集上为正的有界非负紧支窗 $f$，局部导数 $\partial_s\log R_{t+sf}(q)$ 在零处严格正。实紧质量段及固定盒内避开零表的有界荷数弱紧集上，齐次增量有共同正下斜率 |
| G89 | [有隙窗口内的单极质量导数](work/gauge/sensitivity.md) | G88、D20、D22、D14、D18、D5、G81–G83、L37、G27、G79、L61、L81–L82、L84、L93 | 有隙区间内部紧段，固定物理盒内有界中性表可合点。$R_t(q)$ 对齐次质量平方增量光滑，全部导数从格点一致收敛，$\partial_t\log R_t(q)$ 等于 G88 局部响应的绝对收敛全空间积分。未交换求导与无限远距 |
| G90 | [窄频磁通波的局部配对](work/guard/wave.md)、[常曲率与仿射虚部](work/guard/affine.md)、[粗标量一次系数](work/guard/soft.md)及[相远小热窗](work/guard/contact.md) | G21–G22、G30–G31、G37–G38、G59、G62、L93、D12、D23、G34、G44、G79、反射奇性 | GG 单侧真空，先固定 $0<p\le P$，去格距后再取窄频极限。余弦与正弦磁通波配局部粗标量的一次系数分别含 $f_t(p^2)$ 与 $p(1-f_t(p^2))/e^2$，用局部键和相距 $D\asymp\ell$ 格步的热胞读出两种 $g^2/D$ 阶响应 |
| G91 | [每个正频率和两个零频系数的严格增量](work/guard/response.md) | G90、G54、G37、G36、G27、G34、G22、L93 | 每个正动量的磁通乘子随质量平方增量严格增加，在正动量紧段与质量紧段上有共同正下斜率。零质量权 $w$ 在正响应半轴内部、$\chi$ 在有限系数半轴内部也各有局部正下斜率。未排除跳跃或认同两条边界 |
| G92 | [折点的奇磁通比较](work/guard/mirror.md)与[单热胞的高阶条件投影](work/guard/project.md) | G90、G31、G79、G38、L74、G19、G37、D23、D13、反射奇性 | 同一质量的两份单侧真空。窄频波配局部磁通和中心化热胞的两侧差受乘子跳跃平方根及局部矩界控制。单热胞可用同一组粗层多项式系数展开到四阶，普通期望中误差 $O(g^5)$，保留外波与局部真面时为 $O(a^{3/2}g^5)$ |
| G93 | [恒磁源压强与零动量系数](work/current/modulus.md) | G84、G87、G8、G55、G60–G61、L63、D42、D45 | 固定 GG 层，$p(h)-c U_{N,t+}\lvert h\rvert^2/2$ 在全部三向源上凸，正系数时密度代价有全局 Lipschitz 梯度。故 $t_{{\rm M},N}\le t_{{\rm C},N}$。两种长波次序分别有二阶差分界，未交换系数 |
| G94 | [同质量两份真空的外波系数差](work/guard/contrast.md)与[每个正频率检出热压强折点](work/guard/jump.md) | G90–G92、G34、G37–G38、G31、D13、D23–D24 | GG 同一质量的两份单侧真空，任一正动量的磁通乘子不同等价于热压强有折点。质量紧段及 $0<p\le P_*$ 上，乘子之差至少为热斜率跳跃乘左乘子的固定正幂再乘正常数。$t>t_{\rm C}$ 时 Maxwell 原子也有同一判据 |
| G95 | [有序点荷的一端与热场](work/gauge/leg.md) | L93、P16、L2、L37、L39–L40、G59、L90、G79、G88、G33、留隙预测 | 齐次单侧点律，相反整数荷两端的定标热源配对以 $O(R^{-1})$ 误差分解为两个一端值，含穿点测试及全部固定阶导数。平台为正时，两端热场趋于同一归一律的独立副本，其非负窗读数受真空随机上控 |
| G96 | [改变盒内质量的点表耗尽](work/gauge/fill.md)与[升质量时的有序端点](work/gauge/rise.md) | G95、G88、L87、L90、L93、G80–G81、G31、L103、L89、G79、L81、P14、G83、L84 | 从 $t$ 处单侧律把扩大盒内增量改为 $s\ne t$，中性表选中从 $t$ 所在侧逼近 $s$ 的极限。起点振幅为正时，降质量的一端值趋于 $s+$，升质量趋于 $s-$ 的一端值乘 $c_b(t)$。仅在取跳跃左端时此因子尚未定为一 |
| G97 | [正平台在质量方向的严格增长](work/gauge/plateau.md) | G95–G96、P16、G79、G88、L82、L84、G83 | 固定非零整数荷，正平台的一端对任一正测度集上为正的有界非负紧支质量方向均有严格正响应。两侧振幅均有共同正下界的紧段上，$\log a_b$ 有统一正下斜率。未证一端局部响应的全空间积分等于齐次导数 |
| G98 | [长磁荷对与热窗的横向高斯界](work/gauge/transverse.md) | G88–G89、L85、L61、M65、L84、M63 | 有隙校准紧段，固定非零整数反荷对轴距 $R$。单位盒中心到轴的横距为 $r$、轴向投影到线段距离为 $d$ 时，局部热响应积分乘二点 $S_t(R)$ 至多 $C\sqrt{S_t(2R)}\exp[-cd-c\min(r,r^2/R)]$。未假定归一代价为多项式 |
| G99 | [物理恒磁源与任意大绕数的共同主项](work/insertion/burden.md) | D24、D39–D40、D44–D45、D59、G87、L93、L40 | 固定 GG 处方，实紧质量段，$C=e^2/(4\pi^2)$。共同容许环面充分大且充分细时，全部整数周期有 $\lvert k\rvert^2/(2CR)\le-\log\Pr(K=k)\le(1+\eta)\lvert k\rvert^2/(2CR)+D_\eta R^3$，$R$ 为物理边长，$\eta>0$。未对固定物理边长先去格距 |
| G100 | [末层连通集给出的化学势平台](work/insertion/contour.md) | D59、D12、D45、G87、G99 | 原 GG 稳定区，取 $g=e\sqrt d$ 充分小，$\ell=-\log g$。轴向起压的物理宽度及大荷单位能量至少 $c/(dg\ell^3)$，相应实部范围内恒源配分无复零点。平台下界由质量序传到更小质量 |
| G101 | [末层真实磁通的缓变测试](work/insertion/gas.md)与[有隙真空的固定剂量长波响应](work/insertion/weak-field.md) | D59、D1、G22、P4、G10、D12、G1、S10、G8、D20 | 齐次 Higgs 稳定段，固定实光滑紧支窗，剂量在文中内区。长波磁通对数矩保留二阶与四阶累积量后误差 $O(L^{-5/4})$，逐层一致。先取连续律时，长度阶主项及 $L^{-1}$ 修正由 $\chi,\chi_2,a_4$ 给出。另在末层纯虚源下无需幅度条件，$\sigma=g\ell^4$ 充分小且 $\sigma\omega\le c_k$ 时，截至 $k-1$ 阶的误差至多 $C_kv(\sigma\omega)^k$ |
| G102 | [小磁源长波下的点荷偶极项](work/insertion/dipole-shift.md) | G101、L93、G74、L45、D5、S10、L81–L82 | 同 G101，缩小剂量内区。固定紧盒内总变差有界的中性整数表允许合点。归一带荷对数矩减真空值为 $-sF(0)\cdot\sum_i d_i y_i+O(L^{-1})$，未识别带荷 $L^{-1}$ 项的系数 |
| G103 | [方环、圆环与闭曲线的起压条件](work/insertion/square.md) | G84、G99、G86–G87、I41 | 各 GG 层先送长波，亦可随后取物理自由能共同聚点。光滑紧支 $F$ 的体积阶压强在 $sF$ 为零，等价于每条闭折线的环量绝对值乘 $\lvert s\rvert$ 不超过按恒源平台支撑函数计的长度。未交换连续与长波极限 |
| G104 | [大点荷扣除 Coulomb 能的自由能](work/bound/macroscopic.md)与[三向恒源平台的稀释读法](work/bound/dilute.md) | D45、G84、L108、L84、L93、G87、L40 | 固定 GG 层，有限中性表荷量除以 $L^2$、位置除以 $L$ 后趋于 $f$，允许合点。扣除完整格 Coulomb 能后，负对数配分比除以 $L^3$ 趋于文中的无散变分值 $\mathscr A(f)$。$\mathscr A(\alpha f)/\alpha$ 在 $\alpha\downarrow0$ 时趋于按恒源平台支撑函数计的最小运输费用 |
| G105 | [面对角化学势与点源率](work/bound/oblique.md)及[短于荷量平方根的高阶差分](work/bound/dipole.md) | G104、D2、G84、D42、G86–G87、G59、L2、L39、L108 | 同 G104，$b\to\infty$。面对角方向 $w$ 上 $n/\sqrt b\to\infty$ 时，反荷对补偿后负对数除以 $bn$ 趋于平台支撑函数 $\sigma(w)$。$n/\sqrt b\to0$ 时，任意固定非零格向量上 $k\ge1$ 阶差分表的负对数除以 $(bn^k)^{3/(k+2)}$ 有严格正有限极限 |
| G106 | [同荷两种间隔消去点核](work/bound/core.md) | G104、G99、G84、G87 | 固定物理电荷，取物理自由能共同收敛子列。先在各层以同一 $b_L\sim L^2$ 比较物理间隔 $LT,LT_0$ 的反荷对。所得单位体积费用再除以 $T$，去格距与 $T\to\infty$ 在全部方向可交换，当且仅当各层恒源零集按 Hausdorff 距离趋于极限压强的零集 |
| G107 | [连续单极的谱底给物理恒源起压](work/current/fugacity.md) | G99、G87、M62、M63、M65、L84–L85、L102、D39、L54 | 原 GG 任一逐层单侧的共同连续列。若 $H>\inf_{b\ge1} m_b/b$，则 $\liminf_N G_N(t_N,H e_0)>0$。故物理压强聚点的零区半宽夹在定层物理宽度上极限与连续大荷单位质量之间 |
| G108 | [恒磁源下的逐层面惩罚](work/convex/packing.md)、[保周期的闭面修复](work/convex/surgery.md)与[折叠后的 Maxwell 能量](work/convex/coarseform.md) | D24、G99、G44、G21、D15、L74、D9、D22、G45、G38、D12 | 原 GG 实质量增量和实恒磁源在固定紧集。全部高层面惩罚之和的倾斜期望至多 $CV$，$V$ 为物理体积。闭面修复保留三向周期，窗口内改动至多 $k$ 枚键和面时，有效作用增量至多 $Ct^2k-c\lVert Y-X\rVert_2^2$，$t$ 为修复阈值 |
| G109 | [实恒磁源下的高层窗口](work/convex/descent.md) | G108、D22、D24–D25、G44 | 同 G108，共同容许环面，固定充分高的 $h$ 及 $N>h$。按全部周期倾斜后，空结构和终点标量、面角共同限制的概率至少 $\tfrac12\exp(-CV\ell_h^{-\beta})$，$\beta>0$。未给指定单个周期后的同一概率界 |
| G110 | [物理恒磁源和固定磁密度自由能的连续唯一性](work/convex/constant.md) | G108–G109、G99、D22、D24–D25、D42、D44–D45 | 固定 GG 处方，每层先送体积再去格距。物理恒磁源压强增量 $G_N$ 与固定磁密度代价 $A_N$ 在全部实参数紧集上一致趋于唯一极限，两者在磁变量上互为凸共轭。$G$ 在零源可微，无平台时 $A$ 处处可微，未给一般非零源处的可微性 |
| G111 | [有方向局部权重下的理想标量](work/convex/envelope.md) | G108–G109、L82、G44、L74、D24、D26、G50 | 共同容许环面，实恒磁源另加逐盒 Lipschitz 热磁通权，磁通槽按固定正宽度作高斯平滑。高层理想标量超过 $\ell_i^2$ 的概率逐站至多 $Ce^{-c\ell_i^3}$，不要求实际权重有反射对称性。去平滑只比较每体积对数配分 |
| G112 | [大点荷背景中的实际磁通](work/bound/profile.md) | G104、G84、L2，高阶差分另用 G105 | 固定层及 G104 的大荷缩放。真实带荷律中扣去 Coulomb 场后的体积归一磁通满足速度 $L^3$ 的好大偏差原理，率为 G104 的无散变分泛函减其最小值。唯一极小场时各固定平滑窗指数集中，未假设一般唯一性 |
| G113 | [对偶涡线的局部特征值](work/guard/theta.md)和[Bessel 系数恢复对偶边量](work/guard/bessel.md) | G59、L2、G30–G31 | 固定 GG 层，零磁源热压强可微。相对 Poisson 律的熵密度趋零，连同确定标记均匀平移原点后取局部极限。几乎每个给定标记下，对偶边量与模长的联合律按边量反号对称化后等于原律，未选定全局角相位 |
| G114 | [调制磁源的二次上界](work/guard/predict.md)与[恒源向低频谱的转移](work/guard/fold.md) | G113、L2、G60、G22、D42、D2、L84 | 同 G113。独立于真空的一致有界调制表，趋零实源的压强二次上界在绝对连续谱部分用实际磁通乘子，奇异部分用 Maxwell 界。轴向恒源可转为调制源，使奇异谱和指定低频邻域外的谱质量同时任意小 |
| G115 | [固定层恒磁源压强在零点的精确二次项](work/guard/origin.md) | G114、D42、D45、G60–G61、G93、L39、G87、G8 | 固定格距，任意实质量含热压强折点。热力学极限后 $p_t(h)=cU_{t+}\lvert h\rvert^2/2+o_t(\lvert h\rvert^2)$，系数取零磁源右侧真空。有限环面零模的上极限至多为该二阶导数，正系数时未证反向或跨格距一致的余项 |
| G116 | [单极可见质量的热测度与低能谱权](work/gauge/escape.md) | L93、M65、G88、M66、D20、P16、M63、G97、G89、G98 | 固定非零整数荷，两点距离 $R\to\infty$ 时，$R^{-1}d_t\log S_{b,t+}(R)$ 在实紧段内部依紧支测试趋于 $-dm_b$。原子为左质量减去先取远距的右极限，未将后者与右侧点律的谱底认同 |
| G117 | [最低质量壳上的局部热插入](work/gauge/shell.md)和[孤立壳的热响应与质量斜率](work/gauge/slope.md) | G116、G89、G98、M69、M65、R49、G83、L84–L85、G88、L61、L93 | 有隙校准段内另假设单腿最低不变质量 $m$ 孤立。单位长度的热响应在轴向除以 $R$、横向除以 $\sqrt R$ 后趋于总量 $\Gamma_b(t)$、横向协方差 $s(1-s)I/m$ 的高斯混合。若紧段上壳间距有共同正下界，内部除有限跳点外 $m_b$ 光滑且 $-m_b'=\Gamma_b$ |
| G118 | [中间反向荷对的有限差比较](work/gauge/echo.md)与[长点对中段的热响应下界](work/gauge/tube.md) | G117、L93、G8、G31、G82–G83、L87、G88–G89、M65、L61、L81、G79、L84、P16、G96 | 任一单侧真空，固定非零荷且 $m_b>0$。长点对中部固定横宽、轴向半宽 $Ch(R)$ 的热响应积分至少 $e^{-Ch(R)}$，$h(R)=1+\log(e^{-m_b(R-1)}S(1)/S(R))=o(R)$。在 G117 的孤立壳条件下 $\Gamma_b(t)>0$ |
| G119 | [短脉冲扩大的二次区](work/insertion/pulse.md)及[磁通的复源内区与四次修正](work/insertion/corridor.md) | G100–G101、D59、G22、D5、L2、D12、S10 | 齐次有隙 GG 稳定段，先取连续真空。固定归一光滑紧支窗，$g=e\sqrt d$、$\ell=-\log g$。实半宽 $b_*/(dg\ell^3)$、虚半宽固定为正的复矩形内，紧集上长波矩母函数最终无零。对数扣去实际方差项后为 $z^4a_4\int\lvert\operatorname{curl}F\rvert^4/(24L)+o(L^{-1})$ |
| G120 | [任意大盒的真空边带](work/current/basin.md)与[可复制的固定周期块](work/current/cell.md) | D22、D24、G44、G99、G108–G110、D39 | 固定允许的原 GG 处方，实紧质量段。恒源压强有固定正增量时，可在停止高度选物理尺寸固定的非零通量数据，接缝损失每体积任意小。无荷盒外壁的接合允许盒径任意增大 |
| G121 | [带端荷的斜柱](work/bound/stream.md)与[保留体积收益的原格单极比较](work/current/plug.md) | G120、D24、D46–D48、G50–G51、L94 的换核、L90、G30 的边带 | 原 GG 有界实质量，柱内选一份固定通量周期块，各端分拆成面积阶枚互离整数荷。先去格距后送柱长。核与参考对换，端费用只占面积阶，体内保留无源自由能差 |
| G122 | [物理恒源平台半宽等于连续大荷单位谱底](work/current/width.md) | G107、G110、G120–G121、M62–M63、L84–L85，三向内球另用 R48–R50 | 每个实质量的两端，$\max\{H\ge0:G(t,H e_0)=0\}=\inf_{b\ge1}m_b/b=\lim_{b\to\infty}m_b/b$，并有同半径闭球包含于零压强集。这里先去格距再取谱底，未将平台宽度与每层先取大荷的极限交换 |
| G123 | [共同长波上界](work/insertion/variable.md)与[闭场的分区构造](work/insertion/laminate.md) | G84、G108–G110、G120、G44、L84 | 原 GG 实质量，先逐层热力学。网格与长波同步时实源体积压强上界由三向 $G$ 给出。有限周期类的精确重心与闭场分区实现密度代价 $A$ 的上逼近，无需可微性 |
| G124 | [实际磁通的共同大偏差和物理压强旋转](work/current/large.md) | G123、G110、G120–G122、G103、G93、G84、G31、L102、G50 | 原 GG 任意实质量，光滑紧支实窗。先去格距或与长波共同趋近，$L^{-3}J(F(\cdot/L))$ 以 $L^3$ 速度满足好大偏差，率为闭场上的 $\int A(t,v)$。$A,G$ 全旋转，恒源零集恰为 G122 半宽的闭球，任意非零圆环切向窗可读 |
| G125 | [点荷第一矩张量](work/insertion/moment-shift.md)与[长度阶尾部的前因子](work/insertion/interval.md) | G119、G102、L93、L81–L82、L84、G74、L95、D5、S10、G101 | 同 G119，实半宽缩小固定比例。紧盒内有界中性表保留真空四次系数，均值的一阶修正矩阵对称部由荷的二阶位置矩确定。非梯度窗在 $x=tQ$、$t$ 位于正实内区时，上尾渐近为 $e^{-Lx^2/(2Q)-tp}/(t\sqrt{2\pi QL})$，$p=F(0)\cdot P_q$，$Q=\chi\int\lvert\operatorname{curl}F\rvert^2$ |
| G126 | [任意多项式频段的相位界](work/insertion/bandpass.md)及[任意实质量的磁通窗整密度](work/insertion/entire.md) | G119、G125、G101、G31、L93、D18、G6、G21、D17、D6、S10 | 充分小的 $d,e>0$，固定质量下界，先取任一周期连续聚点。模梯度独立的有限组实光滑紧支窗，$L\ge1$，特征函数模对 $1<p<6/5$ 至多 $\exp[-c_p\min(L\lvert u\rvert^2,L^{3-p}\lvert u\rvert^p)]$。带荷归一及实磁通倾斜同样成立，联合密度在实域处处正并有整延拓 |
| G127 | [有隙 GG 全阶复管展开](work/insertion/higgs-series.md)与[逐点密度及尾比值](work/insertion/higgs-saddle.md) | G119、G125–G126、L81、I45、I53 的反演方法 | 同 G125，允许无荷。保证实剂量内区和任意紧虚频段上，充分大 $L$ 后对数矩截到 $2m$ 阶误差为 $O(L^{1-2m})$，含固定阶导数。模梯度独立多窗在 $L\Sigma s$ 的密度相对同尺度高斯密度有首因子 $e^{-p\cdot s}$ 和任意有限阶逆长度展开，单窗另给尾比值 |
| G128 | [定层振幅任意趋零的压强](work/guard/moderate.md)和[物理恒源的二次项](work/guard/physical.md) | G115、G110、G123–G124、G8、G60–G61、G84 | 实质量轴，$G$ 的零点 Hessian 为 $c_e^2 W(t)$ 倍单位矩阵，$0\le\limsup_N U_{N,t_N+}\le w_{t+}\le W(t)\le1$。固定层的右侧真空则可用共同趋零振幅和长波读出 $c U_{t+}$ |
| G129 | [面积阶点单极阵列的共同上界](work/current/array.md) | G123–G124、L82、L84–L85、L93、L2、L11、P15 的移壁 | 原齐次 GG，$O(L^2)$ 枚有界整数荷在不同 $d$ 盒中心，逐点定标后不除以本表质量。真实磁通的长波指数上界在速度 $L^3$ 只记极限散度 $f$，每枚荷的局部费用一致有界 |
| G130 | [面积增长散度的有界修正](work/insertion/frost.md)与[点阵的真实磁通下界](work/insertion/implant.md) | G129、G120–G121、G123–G124、G50–G51、L90、D46–D48、G84 | 同 G129，另加每物理球荷量至多 $C(1+R^2)$。任一散度为 $f$ 的有限率场有精确有限窗下界，测试可穿过所有点，允许每层任意偶正方周期 |
| G131 | [给定宏观散度的磁通费用](work/current/transport.md) | G129–G130、G110、G124 | 先逐层送体积，去格距与长波任意速度，或先连续。点阵单位体积代价趋于 $D_t(f)=\min_{\operatorname{div}v=f}\int A(t,v)$，归一带荷律的好大偏差率为该积分减去最小值。所有紧支中性面积增长散度可由互离单位荷取到 |
| G132 | [点阵的稀释、二次费用和高密度](work/current/dilution.md) | G131、G99、G122、G124、G128、G139、G104 的运输法 | 紧支非零中性面积增长散度，先得 $D_t(\alpha f)$。稀释一次项为大荷单位谱底乘运输距离，二次比值趋于 Newton 能除以 $2c_e^2w_{t+}$，允许无穷。高密度二次比值的分母改为 $2c_e^2$。两种有限二次极限的所有最优场除以密度后强趋于 Coulomb 场 |
| G133 | [任意固定分离度的单极阵列](work/insertion/offset-array.md) | G129–G131、L84–L85、L90、L93 | GG 阵列中只须点间保持给定正物理距离，不需粗胞居中。任意测试的一致上界每枚多付 $O(\log(2+k))$，固定分离的连续点表也适用 |
| G134 | [同心球面点阵的磁通与自由能](work/current/concentric.md) | G131–G132、G124、G139 | 径向面积增长散度有唯一最优场，即其 Coulomb 场。两层球壳同点数的距离配分比读出整条 $A$，两种对数不可公度的倍率上远壳费用有正有限极限等价于恒磁源的小源三次渐近 |
| G135 | [有向局部源的高层替换](work/convex/weighted.md)与[恒磁源下的有向局部压强](work/convex/directional.md) | G108–G111、D22–D25、D34、D42、G27 | 原 GG 实质量与恒磁源，热场及磁通的实 Lipschitz 柱函数 $F$ 可线性增长，不作反射平均。任意偶立方周期，先热力学再去格距，全格平移压强 $p(t,H,F)$ 有唯一联合凸极限，有限维参数紧集上一致。相容网格给 $0\le p_j-p\le Ca_j$ |
| G136 | [有向局部导数和联合律的选取](work/convex/selection.md)与[指定整数磁通的局部压强](work/convex/slice.md) | G135、G110、G99、G27、D34、D36、D45 | 同 G135。压强各方向右导数由平移不变切线律上的最大值给出，这些律可用趋零的有界 Lipschitz 局部作用选取。指定 $K=k_n$ 且 $k_n/R^2\to B_N\to B$ 时，压强为 $q(t,B,F)=\min_H\{p(t,H,F)-H\cdot B\}$，对 $B$ 凹，不要求切线律唯一 |
| G137 | [固定磁通下的经验向量](work/convex/average.md)与[热场和磁通的平移经验律](work/convex/survey.md) | G135–G136、D38、D45、G1、G27 | 指定 G136 的整数磁通或取 G135 的恒源，允许有向局部作用。先热力学再去格距，平移经验律在 $H^{-s}_{\rm loc}$ 上弱收敛并收敛局部范数一阶矩的拓扑中，$s>3/2$，满足物理体积速度的好大偏差。凸率为相应压强增量的共轭，零集恰为相应切线律集 |
| G138 | [物理格距的反射调制](work/guard/folding.md)、[标量和磁场的开盒上界](work/guard/open.md)及[开盒的平均方差](work/guard/wall.md) | G114、G128、G30–G31、G44、G50、G123、L2、L74、L84、D24、D26 | 固定物理宽度作反射调制，周期真空实磁源矩母函数受开盒及 Maxwell 界控制。将一枚 $d$ 盒内的光滑磁窗按轴向量反射铺满边长 $d5^{AH}$ 的立方，固定整数 $A\ge21$，依次送体积、层数和 $H$ 至无穷，开盒平均方差的上极限至多为连续右侧真空方差 |
| G139 | [连续恒磁源的精确二次项](work/guard/equality.md) | G138、G128、G110、G124、G31、G36、G54–G55 | 原 GG 任意实质量含热折点，$G(t,H)=c_e^2 w_{t+}\lvert H\rvert^2/2+o_t(\lvert H\rvert^2)$，故 G128 的 $W(t)=w_{t+}$。连续右侧真空中任意非零振幅 $s_L\to0$，长波对数矩除以 $s_L^2L^3$ 后趋于 $c_e^2 w_{t+}\lVert P_T F\rVert_2^2/2$。若两端原子不同，左侧结果可依赖次序 |
| G140 | [磁源增大时的磁通大偏差](work/insertion/intensity.md)、[全空间压强和闭场大偏差](work/insertion/exposed.md)及[中性点荷下的长波压强](work/insertion/charged-pressure.md) | G123–G124、G110、G120–G121、G84–G85、G59、G74、G21、G27、G31、G8、L72、L81–L82、L84、L93、L102、D46、D48、S10、I44 | 原 GG 任意实质量，固定物理盒内总变差有界的中性整数表，含无荷。共同容许周期下 $s\to\infty$，任意 $L\ge1$，$J(F(\cdot/L))/(sL^3)$ 在速度 $s^2L^3$ 的率为无散场上的 $\lVert v\rVert_2^2/(2c_e^2)$。固定剂量送长波则任意偶立方周期均保留 G124 的真空压强和大偏差。两者每层先热力学，允许与去格距任意共同速度或先去格距 |
| G141 | [有限横截面上的静态谱底](work/gauge/static.md)和[固定点荷的谱底读数](work/gauge/point.md) | G118、G116、G96、G89、G26、G50、G62、G79、M63、M65、L61–L62、L84–L85、L93–L94、D24、D46–D47 | 连续 GG 任一热端点 $t$，有界紧支实空间改权。每一纯点词读出本扇区的静态谱底，扣除同改权中性真空能后由任一固定横向位置的点对读取。改至 $s$，先送轴长再放大横截面，$s>t$ 得 $m_b(s-)$，$s<t$ 仍为 $m_b(t)$，无需壳孤立或有隙 |
| G142 | [质量轴总下降量](work/gauge/scale.md)与[任意增长速度的长柱改权](work/gauge/column.md) | G141、G116–G118、G88–G89、G96、G30、L81、L84、L93、D21、M73–M74 | 连续非零整数荷，局部改权的点对热响应先耗尽三维盒，再除轴长送远距，在紧支连续测试下得到全轴 $-d m_b$，保留跳点。由 $t$ 提高到 $s$，任意增宽至无穷的长柱均给 $m_b(s-)$，允许每个固定截面宽度内漏改总量为 $o(R)$。降低质量时同时耗尽的次序可改变指数率 |
| G143 | [有向自由盒与整数闭链修补](work/convex/circuit.md)、[分块选取有向模板](work/convex/arrangement.md)及[经验代价的相分解](work/convex/affine.md) | G135–G137、G110–G111 | 原 GG 实质量与局部作用。全周期恒源经验率对平移不变律的任意概率混合为仿射，零集极端点恰为其中的遍历律。指定磁密度时还需加上 $q$ 关于密度的凹性差，零集的极端点恰由对应支撑源下至多四个磁均值仿射无关的遍历零代价律按目标密度混合得到 |
| G144 | [大盒内的热磁读数替换](work/convex/corridor.md)、[两种磁通方向的平衡](work/convex/balance.md)与[有向压强的正交协变性](work/convex/isotropy.md) | G143、G135、G137、G1、G27、G31、G44、G99、G111、G120–G121、G123–G124、D22–D25 | 原 GG 任意实质量，热场按标量、磁通按轴向量变换。全格同向平移的局部作用在 $H^{-s}_{\rm loc}$ 上连续且至多按局部范数线性增长，$s>3/2$。同时变换恒源或指定磁密度及局部作用时，两种压强和相应经验率均对 $O(3)$ 协变 |
| G145 | [指定局部读数和零磁密度的周期表](work/convex/palette.md)与[一份连续真空中的经验律](work/convex/sample.md) | G143–G144、G137、G135、G31、G99、G110、G120、G123 | 任一连续单侧真空含热折点，大球平移经验律以球体积为速度有 G137 无源率的闭集上界，开集下界限于磁均值为零的律。全部零代价律恰能用对数概率为球体积低阶的事件选出。电荷共轭平均后有完整好大偏差，未给一般非零磁均值点的匹配下界 |
| G146 | [开盒内区的真空选择](work/guard/center.md) | G138、G114–G115、G26、G31、G59、G62、D6、D26 | 定层任意正电荷、正四次系数及实质量 $t$，保留完整站势的开盒内任一点到壁距离趋于无穷，平移后的原变量局部总变差趋于右侧真空，允许 $t_l\ge t$ 且 $t_l\to t$。物理尺度的开盒磁通局部律在热压强可微点也趋于对应真空 |
| G147 | [低密度周期的零动量留数](work/guard/scale.md)与[环面零模的等号判据](work/guard/harmonic.md) | G115、G128、G139、G54、G110、G8、D39–D40、D44–D45 | $D_R(k)=\log[\Pr(K=0)/\Pr(K=k)]$。先送体积，后令 $\delta\downarrow0$，$0<\lvert k\rvert\le\delta R^2$ 上 $2R D_R(k)/\lvert k\rvert^2$ 的最小值按上下极限均给定层 $1/(c_e^2U_{N,t+})$。缩窗前先去格距则给 $1/(c_e^2w_{t+})$。恒源压强局部一致收敛且极限零点二次系数为 $\sigma/2>0$ 时，$K/\sqrt R$ 单分量方差趋于 $\sigma$ 等价于联合趋于 $\mathcal N(0,\sigma I_3)$ |
| G148 | [可移动点阵的联合压强](work/insertion/budget.md)与[开路径和化学势阈值](work/insertion/cycle.md) | G129–G130、G110、G122、G124、G103 | 原 GG 在 $LD$ 内互异的 $d$ 盒中心放至多或恰好 $\lfloor\lambda L^2\rfloor$ 对单位荷，对位置和配对求和。逐层热力学后去格距和长波任意速度，归一后经验配对表 $\gamma$ 与磁通的联合好大偏差率在 $\operatorname{div}v=\partial\gamma$ 上为 $\int A(t,v)$，速度 $L^3$。允许点对数变化时，零压强等价于每条由线段和配对步组成的闭合路线收益不超过 $h_*(t)$ 乘普通段总长 |
| G149 | [位置费用的变分极限](work/insertion/concentration.md)与[微观聚集余下的 Coulomb 能](work/insertion/excess.md) | G148、G129–G131、G133、G140、L2、L93 | G148 的逐表负对数费用除以 $L^3$ 后，在配对测度弱拓扑下 $\Gamma$ 收敛到 $D_t(\partial\gamma)$，有限性等价于 $\partial\gamma\in\dot H^{-1}$。G133 的互离有界点阵无需面积增长，极限散度 $f\in\dot H^{-1}$ 时，闭集与实源对数上界另扣固定物理尺度平滑后散度误差的 $\dot H^{-1}$ 范数平方下极限除以 $2c_e^2$。仅有弱收敛不保证费用收敛 |
| G150 | [高密度与长波同时放大](work/insertion/crowd.md)和[不同集中尺度的联合磁通率](work/insertion/nested.md) | G149、G130–G133、G140、G8、G99、G124 | G133 的中性点阵，每物理球荷总变差至多 $CB(1+r^2)$，按 $BL^2$ 归一的散度趋于 $f$。$B,L,N$ 以任意相对速度趋于无穷，归一磁通以 $B^2L^3$ 为速度，在散度为 $f$ 的场上有好率 $\lVert v-u_f\rVert_2^2/(2c_e^2)$，$u_f$ 为 Coulomb 场。另有有限个两两可分的集中尺度 $R_j=o(L)$ 且 $B_j^2R_j^3/L^3\to a_j>0$ 时，联合率为 G131 的宏观率加各集中率的 $a_j$ 加权和 |
| G151 | [只限制净通量的点阵](work/insertion/cut.md) | G130–G131、G133、G149–G150 | 保留各组的总荷数、荷值、物理间距、支撑及弱收敛条件。每组在固定细度辅助网上对任意胞集 $S$ 满足 $\lvert\sum_{x\in S}q(x)\rvert\le C B\#\partial S$，即可替代无符号球计数的面积上界，保留通常密度、高密度及有限多个集中尺度的压强与磁通大偏差 |
| G152 | [长波磁通的复零点和实阈值](work/insertion/fringe.md) | I56、I41、G103、G122、G124、G127、G139–G140、G36 | 原 GG 任意实质量及有旋光滑紧支窗，含固定紧盒内总变差有界中性荷的归一律。实阈值 $s_*=h_*/d(F)>0$ 时，按体积归一的零点测度在开带内趋零，各模糊聚点支撑的最近点恰为 $\pm s_*$。实压强斜率跳跃 $b$ 处，先长波再缩半径，圆盘质量除以半径趋于 $b/\pi$。未排除带内低于体积阶的零点 |
| G153 | [最细格实相位移位](work/insertion/seam.md)与[任意质量的长波屏蔽](work/insertion/screen.md) | G152、G124、G123、G119、G128、G139、G8、G21、G25–G27、G31、D24、L2、L84 | 原 GG 无荷周期真空，任意实质量，逐层热力学后长波与去格距任意共同速度或先连续，$L^{-3}\log E e^{iJ(F(\cdot/L))}\to0$，有限组实光滑紧支窗的系数紧集上一致。$\epsilon L\ge1$、$\epsilon\le1$ 时另有 $C_F(\epsilon L)^{-2/3}$ 绝对上界 |
| G154 | [单窗复零点的二次计数](work/insertion/zero.md) | G152–G153、G140、G139、G31、G36、D18、I31 | 同 G153，固定有旋窗。充分细层或连续聚点，$L\ge1$，充分大半径 $s$ 的盘内每象限远离两轴的零点数均为 $L^3s^2$ 阶。$W(t)>0$ 时先送长波再取小半径仍为此阶。每个质量的体积归一零点测度聚点支撑距原点均为 $s_*=h_*/d(F)$，零阈值时最近根趋零 |
| G155 | [非单位绕线和周期同余类](work/guard/coset.md) | G147 | 同 G147 的环面压强极限。若某个固定 $k_0\ne0$ 有 $R D_R(k_0)$ 有界，则 $\sigma>0$ 且存在固定模数，使周期概率在每个同余类上有共同子列的连续局部极限。若 $2R D_R(k_0)/\lvert k_0\rvert^2\to\sigma^{-1}$，则 $K/\sqrt R$ 趋于高斯，联合聚点中独立于剩余同余类，允许各类权重不同 |
| G156 | [恒源折点的遍历磁密度](work/convex/lever.md)与[指定磁通的两端体积分数](work/convex/fraction.md) | G135–G137、G143–G144 | 固定实质量、恒源 $hn$，$h>0$。指定密度压强的局部作用左导数在扩大平移平均后检验遍历磁密度的闭包。若 $b_-<b_+$，在任一内点 $b$，两侧导数极限相等当且仅当没有中间遍历密度，也等价于局部磁密度直方图依体积指数集中到均值为 $b$ 的两端混合。依次送体积、去格距、扩大平均，未定相界几何 |
| G157 | [给定散度的共同梯度](work/convex/calibration.md)与[零留数下的极小场唯一性](work/convex/renormalize.md) | G110、G124、G99、G129、G131、G139 | 全空间有有限费用可行场且无额外磁窗倾斜时，全部极小场共用一个校准梯度。紧支 $W^{1,2}$ 散度在任意实质量下有唯一极小场，$w_{t+}>0$ 时 $L^2$ 散度也足够。另满足 G131 的点阵条件时，磁通在唯一场附近依体积指数集中 |
| G158 | [恒源折点与非唯一磁通](work/convex/facet.md)及[方环散度的形变与选态](work/convex/corner.md) | G157、G131 | 恒源压强处处可微等价于所有紧支中性面积增长散度的极小场唯一，只检验有限个平面多边形的带号面积测度已足够。若有折点，方环构造给无限维极小场集，移动局部面片再平滑所得两种逼近在同一磁窗可有不同极限。未判定实际是否出现折点 |
| G159 | [最优场的稳定性和磁窗响应](work/convex/stability.md) | G157–G158、G131、G134 | G131 的散度，$L^2$ 磁窗压强的次梯度恰为最优场集。Fréchet 可微等价于每份最优场的模长几乎处处避开径向代价的仿射段内点。恒源处处可微还等价于对任一固定非零紧支径向光滑 $\psi$，所有正有理倍 $\Delta\psi$ 的磁窗压强在零点均 Fréchet 可微 |
| G160 | [局部可积散度的唯一磁通](work/convex/ray.md)及[奇异散度和平面源](work/convex/plane.md) | G157、G159、G129、G131 | 原 GG 任意实质量，不另加实磁窗且有有限费用可行场。若散度局部可积，极小场唯一。更一般地，允许散度在闭零体积集上奇异，只要该集中两点所连线段之并为零体积，特别允许一张平面。两张平行平面上的局部可积面密度另要求径向压强在正半轴至多一个折点 |
| G161 | [磁窗下极值差的保速轨道](work/convex/orbit.md)和[单窗斜率决定最优场](work/convex/order.md) | G160、G157、G159、G129、G131 | 局部可积散度有有限费用可行场，$F$ 为实光滑紧支窗。$\mathcal R_{t,f}(sF)$ 对 $s$ 可微当且仅当整份最优场唯一。例外剂量至多可数，单侧弱 $L^2$ 极限按模长选出最大或最小场。极值差支于旋度支撑的闭凸包内，未指定折点处实际律对各最优场的权重 |
| G162 | [闭路环量和最优磁通直径](work/convex/diameter.md) | G161、G122、G148、G128、G139、G99、G124 | 同 G161。令 $\gamma$ 为闭折线平均环量绝对值的上确界，$\omega(r)$ 为 $0<h\le r$ 的恒源径向压强斜率跳跃除以 $h$ 的上确界。最优集的 $L^2$ 直径至多 $\omega(\gamma)\lVert\Pi_TF\rVert_2$，$\omega(r)\to0$ 于 $r\downarrow0$。只用 $\gamma$ 的该乘子在无荷时也最优 |
| G163 | [点阵中的局部压强上界](work/convex/bulk.md)及[位置和局部联合场的经验测度](work/convex/mosaic.md) | G129、G131、G135、G137、G143–G144、G27、L82、L84、L93 | 共同偶周期，互异 $d$ 盒中心的面积增长中性点阵，含无荷。逐层热力学后去格距与长波任意共同速度或先连续。位置经验律 $dx\,\nu_x$ 和长波磁通 $v$ 的未归一闭集上界在 $v\in L^2,\operatorname{div}v=f,B_{\nu_x}=v(x)$ 时以 $\int I(\nu_x)\,dx$ 计费，其余处无穷，$I$ 为 G137 无源率 |
| G164 | [同时实现磁密度和局部读数](work/convex/tableau.md)、[原格位置读数下界](work/convex/realize.md)与[点阵下的局部平衡](work/convex/equilibrium.md) | G163、G160–G161、G159、G129–G131、G135–G137、G143–G145、G99、G123、L82、L84 | 同 G163。按实光滑紧支磁窗 $F$ 倾斜并归一后，两尺度读数满足速度 $L^3$ 的好大偏差。率为 G163 的费用减 $\langle F,v\rangle$ 再减去其最小值。零代价恰要求 $v$ 最优且几乎处处 $\nu_x$ 为磁密度 $v(x)$ 的齐次切态，未预设各密度下的联合律唯一 |
| G165 | [有荷内盒的外部积分](work/convex/exterior.md)、[任意偶周期到共同倍数](work/convex/multiple.md)及[任意偶周期的局部平衡](work/convex/unrestricted.md) | G163–G164、G1、G99、G124、G129–G130、G136、D2、D6、D23、D45、L84、L93、L102 | 固定层先将有界正权及内部荷表比较到共同倍数环面。保留点位在共同 $d$ 盒中心和统一面积增长条件，G164 的联合好大偏差、局部零集及带作用压强均可逐层沿任意偶立方周期取热力学聚点，允许该层质量随体积有趋零误差，未要求不同周期在热折点选出同一局部律 |
| G166 | [有限截面的热响应与恒源平台](work/gauge/reservoir.md)和[零荷基态的带荷隙判据](work/gauge/vacuum.md) | G141、G122、G30、G79、G88、D24、M63、L62、L84 | 连续 GG 任一热端点 $t$，截面内升至 $s>t$，静态单位荷代价先送大荷再扩截面得 $h_*(t)$，交换次序得 $h_*(s)$。对有界紧支实截面改权，若热板生成的中性循环空间中改权谱底为孤立单重本征值，则原来有隙的荷仍有隙，未给扩截面一致下界 |
| G167 | [两端点阵间的局部热磁读数](work/gauge/chamber.md)和[双质量柱的点阵费用](work/gauge/droplet.md) | G163–G164、G107、G122、G129、G135–G136、G144、D23、D25、L59 | 共同偶周期，外部质量 $t$，柱内 $s>t$，相反端面点阵的单位面积荷趋于均匀密度 $\pm B$，柱内加轴向实磁源 $H$。固定长宽比先取宽柱和连续极限，再送长宽比至无穷，扣去热压强后每体积费用趋于 $\inf_C\{A(s,C e_0)-HC+h_*(t)\lvert B-C\rvert\}$ |
| G168 | [有限截面的实磁源板](work/gauge/plate.md)与[大荷和横截面共同增长的磁通费用](work/gauge/radius.md) | G166–G167、G141、G107、G122–G123、G132–G133、G139、L61、L84、M63、M65 | 连续 GG，边长 $W$ 的正方截面内由 $t$ 升至 $s>t$。先送传播时间，$b/W^2\to B$ 时，截面内平均磁通趋于 $C$ 的实源共轭费用上下极限介于 $A(s,C e_0)$ 与此值加 $h_*(t)\lvert B-C\rvert$ 之间。$b\to\infty$ 时 $W/\sqrt b\to0$ 或 $\infty$ 分别给每荷谱底 $h_*(t)$ 或 $h_*(s)$，未假设截面读数等于总荷密度 |
| G169 | [恒源切态的热磁控制](work/convex/domination.md)与[共存线的热密度斜率](work/convex/coexistence.md) | G135–G137、G143–G144、G122、G31、G27、G21、G126、L74、L81 | 任意实质量和恒源，切态的非负热窗向量随机受零源左真空上控，中心化磁通协方差反向受其下控。除至多可数个质量外，每条磁折点的整个共存段上，热密度是磁密度的同一仿射函数。若起压半径和零源压强在该点可微且起压有正斜率跳跃，段内斜率为 $-h_*'(t)$ |
| G170 | [同一磁密度的热斜率例外集](work/convex/thin.md)、[恒源平台的磁密度集](work/convex/plateaudensity.md)及[热磁混合导数](work/convex/mixed.md) | G169、G136、G144、G29、G99、G110 | 某一磁密度上热斜率不唯一的质量集，以及某一质量上支撑恒源不唯一的磁密度集，均有 $\mathcal H^{1/2}$ 测度零。$q(t,b)=P(t)-A(t,bn)$ 有 $q_{tb}\in L^2_{\rm loc}$，热密度和支撑源满足 $\partial_b r=-\partial_t h=q_{tb}$。未给全部热磁切态唯一性 |
| G171 | [中间尺度的局部律分布](work/convex/mesoscopic.md)和[两层分区](work/convex/hierarchy.md) | G163–G165、G137、G143、G145、G123、G130 | 同 G165，任意中间物理长度 $r_L\to\infty,r_L/L\to0$。位置与盒内经验律的分布 $dx\,\pi_x(d\mu)$ 及宏观磁通 $v$ 有速度 $L^3$ 的未归一好大偏差，费用为 $\int dx\int I(\mu)\,\pi_x(d\mu)$，要求 $v(x)=\int B_\mu\,\pi_x(d\mu)$ 且 $\operatorname{div}v=f$，允许每个位置有多种磁密度 |
| G172 | [中间尺度磁通的集中判据](work/convex/resolution.md)及[以磁密度预测热密度](work/convex/thermometry.md) | G171、G169–G170、G159–G161、G164–G165、G143、G137、G131、G134、G158 | 若宏观最优场 $v$ 唯一，任意有界立方内局部磁通均值按 $L^1$ 以体积速度指数集中于 $v$，当且仅当 $\lvert v\rvert$ 几乎处处避开径向代价的仿射段内点。G170 热斜率例外集外，局部热密度同样集中于 $r(t,\lvert m_L\rvert)$，$m_L$ 是实际中间盒磁均值，此项不要求宏观唯一 |
| G173 | [局部热响应读出零动量留数测度](work/convex/dose.md)与[空间变质量下的弱场](work/convex/medium.md) | G163–G165、G139、G122、G131–G132、G134、G124、G136、G99、G130、G84 | 先取真实长波极限再变剂量。圆环倾斜的二次热响应和径向散度的一次热响应按质量测度分别读出 $d(c_e^2w_{t+})$ 和 $d(-h_*)$。对紧支光滑质量改动 $m=t+u$，散度及磁窗同乘 $\alpha\downarrow0$，压强除以 $\alpha^2$ 得系数 $c_e^2w_{m(x)+}$ 的约束二次变分，有限时重标最优场强收敛。$\alpha\to\infty$ 时系数改为 $c_e^2$ |
| G174 | [稀疏列的传播错位](work/gauge/shear.md)、[大荷与单荷的长时松弛](work/gauge/release.md)和[有限传播区间的能量释放](work/gauge/capture.md) | M63、M65、M82、L85、L93、G88、G107、G122 | 连续 GG 任一热端点。可选同一组间距 $D_n\to\infty$、列数趋于无穷的同号荷 $b$ 点列，在所选长时起点后且仍远短于列距时起算，能量方差积分到无穷每列趋于 $m_b-bh_*$。固定 $k,b$，另加微小时间错位并按指定矩形平均，积分从 $\delta D$ 至 $AD$，依次送列距、上端比、错位和下端比，得到 $km_b-m_{kb}$ |
| G175 | [指定磁密度的热剂量](work/gauge/border.md)与[小密度下的局部热读数](work/gauge/sparse.md) | G169–G170、G174、G136、G110、G139、G142、G96、G122、G116、G128、G124、G54、G88、P16、M73 | 密度 $B>0$ 相对零源的热密度增量从 $s$ 至无穷的积分等于 $A(s,B e_0)-B^2/(2c_e^2)$，除以 $B$ 后趋于 $h_*(s)$。若一段质量上 $A(t,B e_0)\le C\lvert B\rvert^p$，$1\le p\le2$，则段内几乎处处所有指定密度切态的热增量至多为 $\lvert B\rvert^{p(p+1)/(p+2)}$ 乘所列对数幂 |
| G176 | [有限截面能量的两种谱读法](work/gauge/weight.md) | G166–G168、P17、G110、G132、G134 | 同 G167 的固定端面点阵，$b_W/W^2\to B$。中心化能量除以 $W^2$ 后，低于长柱费用 $c(B,H)$ 固定正量的谱权比任何固定 $e^{-aW^3}$ 更小。先送宽度再缩能窗，$c$ 附近谱权对数除以 $W^3$ 趋于 $-\lim_{\tau\to\infty}(\mathcal C_\tau-\tau c)$，允许负无穷 |
| G177 | [多列点表的横向切口](work/gauge/tunnel.md)与[共线各段的谱底](work/gauge/collinear.md) | G174–G175、M62–M63、M65、L85、L92–L93 | 连续 GG 任一单侧，固定非零整数荷列横距按 $D$ 放大，先送 $D$ 再缩总荷底部能窗，谱权负对数除以 $D$ 的下极限至少为各切口分荷超额质量按横距的积分 $J_*$。中性共线点表轴向间距 $\ell_i R$ 时，$-\log F(R)/R$ 的下极限为 $\sum_i\ell_i m_{q_i}$，$q_i$ 是前缀荷，另有线性尺度平均收敛，未得逐距极限 |
| G178 | [两种单位点表与磁平台](work/gauge/word.md)及[热改权零点与四个门槛](work/gauge/zero.md) | G177、G175、G79、G95–G96、G110、G116、G122、G139、G147、P16、D39 | 同 G177，先长距后增点。交替符号与正负成块的 $2k$ 点表分别给 $Z_k=km_1$ 和 $L_k=2\sum_{j<k}m_j+m_k$，$h_*=\inf_k L_k/k^2$。若 $t>t_{\rm M}$ 各点有单位隙实现列满足局部复增量 $\mathcal E_U=O(R)$、相对零点费用 $\mathcal C_U=o(R)$，则 $t_{1,0}=t_{\rm M}$。指定整数周期列横跨 $t_{\rm C}$ 的盘上两费之和除以 $VB^2$ 发散，四门槛相等仍有条件 |
| G179 | [等时直线阵列的重叠与松弛](work/gauge/alignment.md) | R72 的点核旋转、G174、L85 | 连续 GG 任一单侧，固定 $k\ge2$ 列非零整数荷，等时等距 $Dw$，只平均 $1\le w\le2$。总荷底 $l$ 上方固定正宽能窗的谱权负对数平均至多 $C_\epsilon D$。依次送 $D,A\to\infty$ 及 $\delta\downarrow0$，能量方差在 $[\delta D,AD]$ 的积分按平均绝对误差趋于 $\sum_j m_{b_j}-l$ |
| G180 | [局部闭面变化与振荡](work/convex/oscillation.md)、[恒源下的修复成本](work/convex/dyadic.md)及[任意幂精度的恒磁源窗口](work/convex/precision.md) | G108–G110、G40、G45、G50、L74、D19、D22 | 原 GG 保留全部整数周期，实质量和恒磁源在紧集内。给定 $M>0$ 重选锐窗，充分高 $h$、任意 $N>h$ 的充分大容许环面有 $\mathbb P_H(E_h^+)\ge\exp(-C_M V a_h^M)$。恒源压强及指定密度的极限代价有同阶变分误差，未得单个指定整数周期的窗口概率下界 |
| G181 | [一般局部扰动与同密度切态](work/convex/generic.md) | G136–G137、G143、G170 | 固定实质量和允许作用，对局部决定族加独立、绝对连续且振幅上界可和的任意小随机扰动。几乎必然，指定磁密度切态唯一，例外限于两侧均可微且互为梯度的 $\mathcal H^1$ 零集。在该例外源集外，包括全部压强折点，恒源切态由磁密度唯一确定，至多四个遍历相，未及零扰动 |
| G182 | [旋转不变作用的遍历相轨道](work/convex/rotated.md) | G181、G144、G136–G137、G143、G170 | 旋转不变基准作用及 G181 的旋转平均扰动，几乎每份系数同时适用于全部质量和恒源。按 $SO(3)$ 轨道计，非零源至多三相，零源至多两相。除质量的 $\mathcal H^{1/2}$ 零集外分别至多两相及一相，每个指定磁密度的切态旋转平均唯一且连续，未断言各遍历相轴对称 |
| G183 | [恒源下的局部实面界](work/convex/overflow.md)、[共同小实规范](work/convex/smallchart.md)及[任意切态的局部好事件](work/convex/typical.md) | G180、G108–G109、G1、G31、G44、G135–G136、L74 | 原 GG 固定实质量，实恒磁源在紧集内。任一恒源切态可由趋零的局部扰动实现，并在同列取得指定的单侧真空。固定物理盒内真粗面和理想标量的高层检查失败概率上极限为 $O_M(a_h^M)$，任意 $M>0$。通过时内盒有 $dA_h=g_hX_h$、$\lVert A_h\rVert_\infty\le Cg_h\ell_h^5$ 的共同实规范，保留全部整数周期 |
| G184 | [磁切态和单侧真空的局部等价](work/convex/comparison.md) | G183、G143、L64、G45、D23、G30 | 同 G183，含指定磁密度切态。热磁场 $x$ 取有界开立方内部，$y$ 取留出正宽空带的整个外部，则 $\mu_{x,y}$ 与 $P^\circ_x\otimes\mu_y$ 互相绝对连续，对数密度比在两律下的各有限阶矩一致有界。固定质量下此族切态弱收敛即给局部全变差收敛，未得全空间等价 |
| G185 | [有限经验代价下的局部绝对连续](work/convex/finitecost.md) | G137、G183–G184、G50、G1、L64 | 原 GG 固定实质量，无附加源的平移经验率 $I$。对任一有界开立方和任一单侧真空，每个有限次水平集 $I(\mu)\le D$ 中的局部热磁场律关于真空局部律一致绝对连续，未断言反向绝对连续 |
| G186 | [磁切态和有限率律的短距热磁场](work/convex/zoom.md) | G184–G185、G34、G137、G1、G27、G57、G169 | 同 G185，先取连续律再缩窗。固定互异中心在 G34 定标下各自趋于两份实自由标量的 Wick 平方之和与独立横向白噪声，各中心相互独立且与固定有界局部背景独立，对有界连续测试及有限次水平集一致。G184 的切态还允许多项式增长测试，单中心可对隔开正距且模至多一的任意外部读数一致取极限 |
| G187 | [磁通法向回归](work/critical/regression.md)、[有限总谱的方差传递](work/critical/escape.md)与[单一质量的磁通弱律](work/critical/law.md) | G3、G5、G8、G22、G31、G33、G55、G63、D62、D73 | 齐次 GG 连续单侧真空允许质量、侧别、长度和实振幅同时改变。若各光滑紧支窗二点收敛且极限由 $A\lVert P_T h\rVert_2^2$ 上盖，则各窗平方一致可积，有限维弱聚点保留二阶矩。极限乘子为 $a\lvert p\rvert^2/(\lvert p\rvert^2+m^2)$ 时有限维律按二阶 Wasserstein 距离趋中心高斯，含 $m=0$，未得高阶矩 |
| G188 | [按物理质量选择单位磁通的红外二点](work/critical/crossing.md) | G187、G22、G31、G36、G54、G91、B1 | 齐次 GG 连续单侧真空，固定物理电荷，$R^{-1}J(h(\cdot/R))$ 的 $K=c_e^2R f_{t,\pm}(R^{-2})$。变质量时存在有限非零完整二点子列，当且仅当不存在同一有限质量上 $K_-\to0$、$K_+\to\infty$ 的跳跃。任一固定真空若有这种子列，可另选列保留非零分离核。变质量的末次下穿仍可能只见纯接触 |
| G189 | [辅助单位荷与远距点表](work/gauge/stitch.md)及[各段同时达到谱底](work/gauge/interval.md) | L93、M62–M63、M65、L84–L85、L87、G8、G82、G118、R51、G174，任意转轴另用 R72 | 连续 GG 任一单侧。中性整数点表总变差有界、最小点距有正下界，沿坐标轴跨度 $O(R)$、离一条平行线最远 $o(R)$。逐尺度有 $-\log S(p)=\sum_i m_{q_i}l_i+o(R)$，$q_i$ 为前缀荷，$l_i$ 为段长，允许固定短段。等时点表横径至多 $D$ 时任意固定宽度的底部能窗有谱权下界 $\exp[-C_\eta(1+D)]$，无需点距平均 |
| G190 | [无荷真空中大球经验律的代价](work/convex/ball.md) | G137、G143、G145、G164–G165、G1、G139 | 原 GG 固定实质量，任一无荷单侧真空或 G165 适用的无荷连续聚点。球内平移经验律在局部一阶矩空间按球体积满足好大偏差。速率为全周期率加球外最小磁密度费用，约束为全空间无散，球内各点局部律的平均等于目标且磁均值与场一致。遍历分量磁均值相同时可直接固定球内常场 |
| G191 | [热压强差分与磁响应](work/convex/bracket.md)及[小恒源幂次夹逼](work/convex/critical.md) | G110、G122、G128、G136、G139、G144、G169、G175 | 齐次连续 GG，恒源半宽 $m=h_*$、右侧零质量留数 $\sigma=c_e^2w_{t+}$。$s<t$ 时 $m(s)^2\sigma(t)\le4[P(s)+P(2t-s)-2P(t)]$。若小 $u>0$ 有 $m(t-u)\gtrsim u^\alpha$、$\sigma(t+u)\gtrsim u^\beta$ 且热压强对称二阶差分为 $O(u^q)$，则 $q\le2\alpha+\beta$。$\alpha=\beta=q/3>0$ 时恒源增压与 $h^3$ 同阶，未证输入或比值极限 |
| G192 | [球平均的三次项](work/convex/kelvin.md)与[起压平台的球外费用](work/convex/edgeflux.md) | G190、G143、G134 | 固定质量，先送球半径再缩源。全周期恒源增压 $g(h)\sim c_0h^3$ 当且仅当球内 $g_D(h)\sim c_0h^3/4$，对应三半次费用系数加倍。另当遍历磁均值同向非负且一致有界，总均值模 $b\downarrow0$，球外费用为 $h_*\int_0^1Q_\nu(s)\arcsin(s^{1/3})s^{-1/3}ds+o(b)$，$Q_\nu$ 是各分量密度模的递减分位数 |
| G193 | [热磁联合支撑式](work/convex/joint.md)与[留数变化和四阶下界](work/convex/quartic.md) | G139、G191、G136、G8、G27、G30、G32、G54、G164、G169 | 齐次 GG 令 $\sigma(t)=c_e^2w_{t+}$。从任意质量 $s$、恒源 $H$ 的任一次梯度作联合支撑，仍可加 $\sigma(s-)\lvert K-H\rvert^2/2$，向较大质量可用 $\sigma(s)$。当 $P'_+$ 和 $\sigma$ 都有有限导数，恒源增压扣除 $\sigma(t)h^2/2$ 再除以 $h^4$ 的下极限至少为 $\sigma'(t)^2/(8P''(t))$，另有含奇异部分的测度版 |
| G194 | [尖点周期盒源](work/critical/cusp.md)、[热折点两侧的选温](work/critical/tune.md)与[周期压强和真空流脱离的检验](work/critical/zero.md) | G187–G188、G31、G21、G8、D25–D26、G54、G101、G110、G128、G139 | 齐次 GG，各充分大周期 $R$ 可选有界质量 $t_R$，使尖点窗每胞压强除以 $1+s^3$ 的最大值等于给定充分大常数。两侧未倾斜真空的 $R^{-1}$ 重标磁通可取联合弱极限，保留全部固定阶矩，二点无二次接触。若右侧真空流趋零，必有指定高频损失或最大剂量固定倍数内的周期源复零点正密度，未排除此退化 |
| G195 | [热磁源共同放大](work/convex/parabola.md)与[固定热密度的磁压强](work/convex/dualheat.md) | G8、G32、G57、G99、G110、G128、G135–G137、G139、G143、G169、G193 | 原 GG 任意实质量，热扰动乘 $a^2$、恒磁源乘 $a$ 的压强差除以 $a^2$，$a\downarrow0$ 极限等于全部 $a>0$ 的下确界。只变质量 $a^2u$ 时极限为 $\max_{r\in\partial P(t)}(ur+\lambda_t(r)\lvert H\rvert^2/2)$。固定热密度磁响应系数 $\lambda_t$ 连续凹且不减，右端为 $c_e^2w_{t+}$，起压半宽仍为 $h_*(t)$ |
| G196 | [固定热场经验律的磁代价](work/convex/thermalface.md)与[小密度点阵的局部平衡](work/convex/facetlimit.md) | G195、G54、G131、G136–G137、G139、G143–G144、G163–G164、G193 | 同 G195，允许热折点。面积增长点阵散度为 $af$，先长波再 $a\downarrow0$，热经验律及磁通除以 $a$ 的未归一联合读数按速度 $a^2L^3$ 有好率 $\int Q_{\eta_x}^*(v)$，要求几乎处处为零代价热边缘且 $\operatorname{div}v=f$、$v\in L^2$。只读热密度 $r(x)\in\partial P(t)$ 时缩并为 $\int \lvert v\rvert^2/(2\lambda_t(r))$ |
| G197 | [磁通弱极限的方差损失](work/critical/defect.md) | G187–G188、G22 | 齐次 GG 单侧真空的实倍重标列，二点有共同 $H^1$ 窗上界且与联合弱律均收敛。方差差有正谱、无零质量原子，乘子满足 $F_D(Br)\ge2F_D(r)$，某绝对 $B>1$。若极限二点乘子沿某个趋无穷子列为 $o(r^{\log_B2})$，则保留全部二阶矩。未由此覆盖线性增长 |
| G198 | [随机选频的周期单胞压强](work/critical/wave.md)与[真空流消失时的复零点](work/critical/wavezero.md) | G194、G188、G8、G21、G101、G128、D25 | 原 GG 用随机选频的周期源压强选取常质量。未倾斜两侧及更低单侧的磁通乘子 $F_R(r)\le C_A(1+r)$，联合律在局部 $H^{-s}$、$s>2$ 紧，保留重叠矩和有限源整函数。若右侧局部流趋零，则任意 $r>2/3$ 下按最大剂量缩放的半径 $r$ 盘内离坐标轴区域有正密度周期零点。未排除这一情形 |
| G199 | [重叠磁通词的反射空间](work/critical/local.md) | G198、G187–G188、I6、G5、G33、D4 | G198 控制下任一完整磁通聚点，包括零律。严格分时的磁通词已在整个反射空间中稠密，可作实时间重构，时间重叠或瞬时插入不产生额外反射态。未加入热场或磁荷 |
| G200 | [对偶角的带号反射图](work/gauge/arc.md)、[多片连接](work/gauge/relay.md)与[分离支撑上的平台检验](work/gauge/annular.md) | L2、G113、G55、G60、G124、L93、M65、XY 反射图 | 有限环面 GG 的裸单极二点及真磁通协方差有共同带号分量表示。任一单侧先热力学再连续及长波，同一图上指定 $m$ 对互离窗的带号读数平均以指数尾集中于 $aw_{t\pm}$。两片环带归一增量的极限为 $\int\phi(x)g_t'(H/r)\,dx$，使某一允许厚度下该值为正的 $H$ 的下确界为恒源起压半宽，未要求反射图自身有连续极限 |
| G201 | [静态法向磁通的薄板](work/critical/slab.md)与[三分之二次能量界](work/critical/energy.md) | G198–G199、I6–I7、I16、L84 | G198 选频压强控制的未倾斜单侧真空及各完整聚点，静态法向源薄板有强连续半群，范数对源实部满足二次加三次指数上界。设 $K=1+H$，实 Schwartz 时空测试的厄米局域流满足 $\lVert K^q j^\mu(g)\psi\rVert\le C_{q,g}\lVert K^{q+2/3}\psi\rVert$，$q\ge0$，在光滑能量域上成立 |
| G202 | [固定径向桥后的整数高斯流](work/gauge/clock.md) | L2、径向布朗桥和角时钟 | 原 GG 有限环面，给定中性整数荷及径向桥，按桥时钟协方差的逆 $A$ 抽取满足散度条件的整数高斯流 $n$。真实单位磁通条件律为 $\mathcal N(cAn,cI-c^2 A)$，$c=g^2/(4\pi^2)$，裸配分比为冻结比的桥平均。辅助整数流可异于主值整数表 |
| G203 | [有序质量下和差核的非负内积](work/gauge/gram.md) | L2、G8、G31、G110、L93 | 有限环面 GG 的两份逐站质量有序时，同奇偶的两表 $p,r$ 对应的外荷 $(p+r)/2,(p-r)/2$ 下，真实磁通和差联合测度有非负核内积表示。可保留各站无序模长及整数奇偶表。$p=r$ 时给定辅助记录后和与差独立同分布，未保留两份各自有标号的热场 |
| G204 | [内盒模长比较](work/convex/rawbox.md)、[左端热密度的条件方差](work/convex/coldtrace.md)及[小磁源的左端系数](work/convex/left.md) | G138–G139、G169、G184、G193、G195–G196、G27、G31、G50、G54、L64、L84、D26 | 原 GG 任意实质量，含热折点。固定热密度的小磁源系数满足 $\lambda_t(P'_\pm(t))=c_e^2w_{t\pm}$，留数取单侧连续真空的零质量原子。若 $a^2=o(\Delta)$，则 $2G(t-\Delta,an)/a^2$ 的上极限至多为左端值，另有热压强相对左支撑线的余项 $o(a^2)$ 时趋于该值 |
| G205 | [和差记录的亲和系数](work/gauge/affinity.md) | G202–G203、L82、L93、L126、M65、R51、G174、G189 | 两份有序齐次 GG，先连续再送端距 $T$。指定互离小盒中单位荷排列 $s,r$，底总荷 $b_s,b_r$，令 $a=(b_s+b_r)/2$、$b=(b_s-b_r)/2$、$C=(m_{b_s}^{(1)}+m_{b_r}^{(1)})/2$。完整辅助记录的负对数 Hellinger 亲和系数除以 $T$ 趋于 $m_a^{(1)}+m_b^{(0)}-C$，只留无序模长时上极限至多 $C$ |
| G206 | [质量差展开的连续点过程](work/gauge/mark.md) | L93、G203、G79 | 两份连续 GG 的质量平方表 $s_1\ge s_0$ 保序实现，允许紧支有界改变。第一份带固定中性外荷和实磁源，第二份无荷无源，共用热中心。$u=(s_1-s_0)/2$，$A=(T_0-T_1)/(2e)$，则 $E\exp\{A(u(f-1))\}$ 是简单局部有限点过程的概率母泛函，允许 $f-1$ 有界紧支复值。局部点数有全部指数矩 |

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
| D56 | [大正质量壳的粗磁通](work/diagonal/annular.md)与[中性点荷的反射范数逼近](work/diagonal/chamber.md) | D46–D47、G44、G50–G52、G54、D12、L86、L37、L72–L74、L80、L11、D49 | 共同容许周期。壳增量为 $2Be^2/a_H$，对任意有界外读数，核内有界规范不变函数可沿子列用壳上粗真面函数替代，误差随 $H$ 增大趋零。核与镜像邻域齐次 $t\ge0$、外部镜像对称且增量至少 $t$ 时，中性点荷词可在反射范数用有界核内函数一致逼近 |
| D57 | [加热壳内点荷的远距读数](work/diagonal/margin.md)、[远端固定时的局部质量比较](work/diagonal/comb.md)与[两张中性表的远距相关](work/diagonal/crossing.md) | D56、D53、D55、L82、L84、L87、L73、L45、L39、L11、D49、G8、G27、G59、留隙预测 | 原 GG，先热力学再去格距。几乎每个正质量平方增量，两张中性点表的合并配分比除以各自配分比之积为 $1+o(R^{-1})$，$R$ 为物理平移距离。对方向及固定紧集内有界荷数位置一致，允许内部合点，无须正平台或谱隙 |
| D58 | [正平台传到整个荷子群](work/diagonal/inherit.md)与[有限团分解及统一质量门槛](work/diagonal/crowd.md) | D56、D49、D51、D53–D54、L40、L45、L73、L84–L85、L91、L82、L11、G59、留隙预测 | 非负紧质量段的普通或所列单侧真空。定标角不变投影有正下极限的荷生成的子群中，有界直径和荷数的各表均有正下极限。原 GG 严格高于单位荷平台门槛的任一固定紧段，D51 全距离两面界适用全部固定荷数，门槛与荷数无关 |
| D59 | [从末层读出真实贯穿磁通](work/insertion/terminal.md) | D13、D1、D40–D41、G50 | 原 GG 稳定段，共同容许偶环面，物理边长 $R=Md$。存在逐层一致的 $s_0,H_0>0$，轴向整数周期满足 $\mathbb E e^{zMK_i}\ne0$ 于 $\lvert z\rvert\le s_0$，且 $\mathbb E[e^{H_0R\lVert K\rVert_1}\mathbf1_{K\ne0}]\le e^{-H_0R}$。未将有限体积尾界推至任意偶周期 |
| D60 | [先取连续极限再送远距的单一角方向](work/diagonal/longitudinal.md) | D57–D58、D53–D54、D50–D52、L87、L84、G22、G60–G61 | 几乎每个正质量平方增量，若定标单位荷平台有正下极限，则全部整数荷平台收敛且为正。角标号的远距留数矩阵秩一，唯一方向在横向分量上为 $b\sqrt{M_b}$。正交组合在任意共同速度下首项消失，未证剩余系数 $\lambda_t$ 等于 $1/(c_e^2w_t)$ |
| D61 | [单荷在远半空间的 Maxwell 漂移](work/diagonal/cone.md)与[切面预测的剩余方差](work/diagonal/screen.md) | D60、D50、D52、D54、G55、G60、L84、L40 | 固定充分细层且有正平台，或按 D60 先去格距。先将反荷送远，再令单荷到切面的物理距离 $L$ 趋于无穷。正侧固定磁通窗相对同层真空的 $L^{-1/2}$ 项为高斯平移。普通质量上切面密度差乘 $\sqrt L$ 后扣除该预测的极限方差为 $(\kappa_b-b^2/(c_e^2 w))/(8\pi)$ |
| D62 | [有限二阶矩的调和性与两端回归](work/diagonal/regression.md)及[高斯自由场判据](work/diagonal/normal.md) | 平移混合、负一阶范数上界和互离窗调和条件 | 三维平移不变的中心实随机分布，二阶矩由自由场控制。若有界柱读数混合且任意测试的 Laplace 算子读数在其支撑外的场给定后条件均值为零，则为某一强度的高斯自由场，无须四阶矩 |
| D63 | [固定格距的单极角长波律](work/diagonal/ray.md)与[角和 Poisson 边量的联合高斯性](work/diagonal/parallel.md) | D62、L2、L63、D50–D51、D53–D54、D61、G59–G60、L39–L40、G5、留隙预测 | 固定充分细层，单位荷有正平台且 D53 成立的普通质量。消去不变相位并按平台归一，长波实部趋零，各荷虚部趋于单位方向的整数倍。与 Poisson 边量的任一联合聚点高斯，单位角强度 $a$ 满足 $aw\ge c_e^{-2}$ |
| D64 | [有限角块的旋转导数与留数](work/diagonal/rotate.md)及[角方差的保持](work/diagonal/variance.md) | D63、D50、D52–D54、留隙预测 | 同 D63。立方对称、沿共同角旋转连续可微的实角块 $A$，远距留数为 $\lambda_{\epsilon,t}(\mathbb E\dot A)^2$。单位角高斯强度等于 $\lambda_{\epsilon,t}$，与 Poisson 边量在固定组窗上有二阶 Wasserstein 收敛，未给跨格距的统一可积性 |
| D65 | [去掉局部纵向高斯涨落](work/diagonal/coat.md)与[修正角的正概率分布](work/diagonal/smear.md) | D51、L2、G34、L87、L93、L45、L39、L42、L84 | 共同容许周期，非负紧质量段，固定修正半径 $\delta>0$。有限组 $2\Delta_b<3$ 的整数荷有联合随机分布聚点及各阶矩一致可积性，间距大于 $2\delta$ 的反荷二点保持原值。可微点与指定单侧族有唯一极限矩，未由此认定律唯一 |
| D66 | [独立高斯与涡线角](work/diagonal/splitwave.md)和[格距与长波共同变化的修正角](work/diagonal/simultaneous.md) | D63–D65、D60、D50–D52、D58、L2、L84、G60 | D60 质量，单位荷及固定有限组 $2\Delta_b<3$ 的非零荷。任意共同速度下，修正角仅余一条虚部方向，固定修正半径的选择在二阶平均下无关。两份长波谱均为纯零原子时，与 Poisson 边量的弱聚点联合高斯，含连续后再远距的次序，未排除一般情形的方差损失 |
| D67 | [每胞一次的长波角标号](work/diagonal/packet.md)、[互离点词积分的连续留数](work/diagonal/resonate.md)与[连续角场的长波高斯律](work/diagonal/pass.md) | D66、D60–D61、D64–D65、D49–D54、D57–D58、L84、留隙预测 | D60 的普通质量与正单位平台，固定有限组 $2\Delta_b<3$ 的荷。先去格距再送长波，任一候选的修正角消相位虚部与 Poisson 边量联合趋于中心高斯，有限组测试保留完整二阶矩。各荷虚部为同一强度 $\lambda_t$ 的自由场的 $b$ 倍，中心化实部趋零，未给一般共同速度的方差保持 |
| D68 | [有序侧的角涨落与流响应](work/diagonal/compare.md)、[由整数外荷配分比读取角源](work/diagonal/assembly.md)及[实磁通倾斜的二阶导数](work/diagonal/real.md) | D67、D64–D65、D61、D63、D50、D58、G60、P11、P16、XY 有序态分类和刚度公式 | 固定有序 XY、定层有序普通质量 GG 或 D67 次序的连续 GG，按各自刚度定标。一次角源导数与全部固定阶流源导数的联合响应匹配，实磁通倾斜另给两次角源导数。完整长波公式匹配当且仅当相应 GG 的 $\alpha=c_e^2w\lambda=1$，可用仅含正负单位荷的配分比和检验，未证该数值条件 |
| D69 | [有序荷子群的基本方向和有限荷团](work/diagonal/bundle.md) | D52–D53、D57–D58、D60、D62–D63、D65–D68、P16 | 正质量平方增量的普通可微点，至少一个非零整数荷平台为正。对正平台子群 $\ell\mathbb Z$，固定互离荷团的角留数仅有一个方向。以单位荷组成固定大小同号点团，先连续再长波，任意有限组子群荷的虚部涨落与 Poisson 边量联合高斯并保留二阶矩，无需限制 $\Delta_\ell$，未推出 $\ell=1$ |
| D70 | [角梯度的次高斯界](work/diagonal/schur.md)与[定层有序角的混合矩](work/diagonal/entire.md) | L2、L9、L40、D63–D64、D68 | GG 偶立方环面，固定 $c>0$，任意非零整数 $b$ 的正弦和余弦梯度有次高斯界，常数为 $O(1+e^{b^2/c})$。充分细的固定层有序普通质量，角和 Poisson 边量的长波高斯收敛保留全部固定阶混合矩，复源在紧集上一致。未给跨格距的同一控制 |
| D71 | [Poisson 角切面的移位密度](work/diagonal/plane-score.md)与[平面角涨落对完整得分的预测](work/diagonal/surface.md) | D67–D68、D61、D50、D54、D60、D64、D66、L2、平面移位轨道引理 | 定层有序普通质量 GG 或 D67 的连续次序。含 Bessel 整数标号的切面移位得分之半与角迹联合趋高斯，平面窗 $b$ 的最小预测均方误差为 $(1-\alpha^{-1})(b,b)_\partial$。它与真实磁通切面的剩余方差同时为零，未证 $\alpha=1$ |
| D72 | [任意普通质量的定层角涨落](work/diagonal/sector.md)与[连续后长波的无平台角团](work/diagonal/complement.md) | D53–D54、D58、D60、D62–D65、D67–D70、P16、G59–G60、L2、L11、L40 | GG 固定充分细层任一普通质量，消去不变角后的各固定荷与 Poisson 边量联合趋高斯，保留所有混合矩。共同普通正质量先去格距再送长波，用有限单位荷团时全部弱聚点也联合高斯，无平台标号独立于有平台部分及边量，允许正平台子群平凡 |
| D73 | [无平台角团的带源二点](work/diagonal/amplitude.md)、[外部调和回归](work/diagonal/innovation.md)与[角窗平方的一致可积性](work/diagonal/rare.md) | D72、D69、D68、D65–D66、D62–D63、D53、L39–L40、正间隙预测 | 同 D72 的连续次序。由二点自由场极限、反射谱锥和模长最大相关衰减排除方差损失，所有荷团与边量的联合高斯长波律唯一，保留完整二阶矩，不必预设更高阶矩界。未排除无平台标号仍有非零高斯涨落 |
| D74 | [无平台角团的两种概率](work/diagonal/carrier.md)、[变换远端镜向的磁通矩界](work/diagonal/hinge.md)与[指定无平台点对的长波磁通](work/diagonal/pointwise.md) | D72–D73、D68–D69、G82、L54、L82、L93、正间隙预测 | 同 D73，任意整数荷 $b$ 在连续正平台子群外。两枚定标点荷位于 $Lx,Ly$，带源读数乘 $L$ 后在 $x\ne y$ 的紧集上趋于 $C_b e^{-w_t(h,P_T h)/2}/(4\pi\lvert x-y\rvert)$，含重叠窗和复紧集上的固定阶导数。$C_b>0$ 时自身归一得到真空磁通律，$C_b=0$ 时未定自身归一极限 |
| D75 | [去格距与长波共同变化的角方差](work/diagonal/zoom.md) | D66、D69、D72–D73、正间隙预测 | D66 的固定质量和荷组，$\epsilon\to0$ 与 $L\to\infty$ 任意共同速度。沿角谱和真实磁通谱收敛的子列，修正角与 Poisson 边量的任意联合弱聚点保留完整二阶矩。两谱均为纯零原子时高斯强度由此确定，未断言有正质量谱时也高斯 |
| D76 | [有界角窗与维二磁通](work/diagonal/critical.md)、[任意荷的缩团代价](work/diagonal/collapse.md)及[弱磁通尺度和单极幂次](work/diagonal/power.md) | D75、D50、D52、D58、D63、D65、D69、D72–D74、L2、L9、L39、L45、L82、L93、G22、G59、G82、P16 | 分离有界角窗的配对有正下界且一端带非零荷 $b$，则有限组固定维二真磁通窗中至少一个方差下界为常数乘 $b^2$。连续 GG 的 $t>0$ 任一单侧真空，若 $\limsup_{R\to\infty}c_e^2R f_t(R^{-2})<\eta b^2$，则 $S_b(x)\le C_b\lvert x\rvert^{-1-\alpha/(1+\Delta_b)}$，$\eta,\alpha>0$ 绝对。有限横向系数时适用于每个非零整数荷 |
| D77 | [磁通低质量谱与单极尾部](work/diagonal/strip.md) | D76、G22、G116、L82、L93、L85、D4、D53、L11、L54、M64 | 任意实质量的连续单侧真空，固定非零整数荷。若单流谱有 $\rho_t([0,M])=O(M^p)$，$p>1$，则 $S_b(x)=O(\lvert x\rvert^{1-p}\log^{2p-1}\lvert x\rvert)$。若谱尾至多 $C e^{-aM^{-\beta}}$，$\beta>0$，则单极二点至多 $C'e^{-a'\lvert x\rvert^{\beta/(1+\beta)}}$，单点能量谱也有同幂 $\beta$ 的低能指数上界 |
| D78 | [临界磁通对无平台角方向总数的限制](work/diagonal/rank.md) | D72–D74、D69、D76–D77、P16、L39、L85 | 共同普通正质量，$K_-=\liminf_{R\to\infty} c_e^2R f_t(R^{-2})<\infty$。全部正整数荷的有限团形按长波 $1/R$ 二点系数定义秩 $n_b$，则 $N=\sum_{b\ge1}n_b<\infty$ 且 $\sum_b b^2 n_b\le C(1+N)^{1/4}K_-$。$K_-=0$ 时这些方向全消失，不含更快衰减下的其它定标 |
| D79 | [正裸质量的局部曲率作用](work/diagonal/hop.md)、[无散约束扩散](work/diagonal/dynamics.md)、[零频均化](work/diagonal/resolvent.md)及[定层刚度等式](work/diagonal/saturation.md) | L2、G24、G59–G60、D51、D54、D68、D72 | 固定 GG 层，站势 $(3+\nu)y+\lambda y^2$，$\nu>0$，$u=\min(\nu,1)$，$0<\lambda\le c_0\nu$ 且 $g^2 u^{-1/2}\log^2(2/u)\le c_1$，或固定 $g,\lambda$ 后取充分大 $\nu$。磁通和固定中性荷配分比的周期极限唯一，$w>0$，每个非零荷的裸平台 $m_b>0$，$z_b(x)/m_b=1+b^2/(4\pi c w\lvert x\rvert)+o(\lvert x\rvert^{-1})$，方向一致 |
| D80 | [正裸质量下各荷角团的共同留数](work/diagonal/signed.md) | D79、D58、D63、D70、D72、L40、G59 | D79 整个开区间，去不变角后任意固定多个远隔角团除以各自振幅，距离倒数首项按团总荷两两相乘，虚部留数矩阵为 $q_iq_j/(cw)$。全段 $\alpha_N=c_e^2w\lambda_{\epsilon,t}=1$，保留 D70 的全部混合矩，未推广到固定物理质量的连续次序 |
| D81 | [长闭桥的停留和自能](work/diagonal/walk.md)、[一枚标记闭桥的有效 Hessian](work/diagonal/marked.md)与[全频极化及角留数](work/diagonal/polarization.md) | D79、G24、G60、G67、D9 | 定层先热力学，$\nu\downarrow0$，$0<\lambda\le c_0\nu$，$0<g^2\le C_0\nu$。以 $\mu^2=2(\nu+(8\lambda+g^2)G_*)$ 计，动能单位磁通协方差相对无散投影的亏损乘 $\mu/g^2$ 后全频一致由自由标量极化给出，$1-w\sim g^2/(24\pi\mu)$。未将 $\mu$ 认作粒子谱底 |
| D82 | [试加闭桥的方差下界](work/diagonal/birth.md)、[有限程磁涨落的反向界](work/diagonal/noise.md)及[大正物理质量的全频首项](work/diagonal/rising.md) | D79、D81、D8–D9、D11、G1、G25、G30、G60–G61、G67 | 冻结 GG 中心，固定 $e,d,\kappa$，各层先送体积。若 $\liminf t_N\epsilon/e^2>0$ 且 $t_N\epsilon^2\to0$，任一热力学聚点的全频极化在本质上确界下有 D81 的首项，取 $\mu_N=\epsilon\sqrt{t_N}$，单侧 $1-U_N\sim e^2/(24\pi\sqrt{t_N})$。允许总裸质量平方为负，未把 D79 的刚度等式推到这一扩大范围 |
| D83 | [宽包络试探的剩余方差](work/diagonal/remainder.md)与[磁通方差和角响应](work/diagonal/bell.md) | G65–G66、G44–G46、G51、G54、G56–G57、D12、D81 | GG 取 $a=d5^{-h}$、$g=e\sqrt a$、$m=\sqrt{2B}g$、$t_h=2Be^2/a$，$B$ 在充分大固定紧段。逐层先热力学再送 $h$，额外冻结盒外标量估计角 Hessian。真实细面协方差亏损在宽平面波 $mq$ 上归一后，按离零紧支光滑权积分，与自由横向极化的误差为 $O(B^{-1})+o_B(1)$，对全部 $N>h$ 一致 |
| D84 | [物质流的相对频率紧性](work/diagonal/symbol.md)及[任意缓慢趋大的物理质量](work/diagonal/slow.md) | D82–D83、D81、D11–D12、L48、G21、G52、G59–G61、G65–G67、P3、B8 | 同 D82，只需 $t_N\to\infty$、$\mu_N=\epsilon\sqrt{t_N}\to0$。每层任一周期聚点有 D82 的本质一致全频首项，单侧律可用普通上确界，且 $1-U_{N,t_N\pm}\sim1-W_{N,t_N\pm}\sim1-w_N(t_N)\sim e^2/(24\pi\sqrt{t_N})$。未把 $t_N$ 固定为有限值 |
| D85 | [全动量的相对比较](work/diagonal/broad.md) | D84、L49、D79、D81、D9 | 同 D84，任意 $t_N\to\infty$，允许超过格点截止。$\sigma=\epsilon^2 t_N/2$，物质流协方差与自由复标量角 Hessian $K^{(\sigma)}$、磁通亏损与 $g^2R K^{(\sigma)} R^*/\Lambda^2$ 各有 $1\pm o(1)$ 半正定型界，全部非零动量本质一致。单侧 $1-U\sim g^2\Xi(\sigma)$，固定层单极远距系数另需 D79 的裸质量条件 |
| D86 | [负裸质量的占时方程](work/diagonal/clamp.md)、[六步回路配对](work/diagonal/vein.md)与[具有指数尾的实面作用](work/diagonal/bellman.md) | D79、D81、G24–G25 | 固定层，$0<\eta<8G_*$、$\lambda>0$ 充分小、$\nu\ge-(8G_*-\eta)\lambda$。充分大偶周期 $n$ 上，标量对数配分扣除常数后为 $-V_n(X)+O_\lambda(n^3\exp(-c\lambda n))$，对全部键及实际面表一致。$V_n$ 在任意实面表上逐面周期一，Hessian 的指数加权绝对行和至多 $C_\eta\lambda^{-9/16}$ |
| D87 | [刚度等式延至一段负裸质量](work/diagonal/gain.md) | D86、D79–D80、D85、D9 | 同 D86，另取 $0<g^2<C_\eta\lambda^{9/16}$。保留全部周期扇区，定层先热力学再远距，D79 的唯一性、正裸平台及方向一致的距离倒数首项和 D80 多团公式成立，$c_e^2w\lambda_{\epsilon,t}=1$。冻结 GG 中心时，若 $\liminf_N t_N\epsilon/(2e^2)>G_*$，则充分细层均满足条件，未及固定物理质量 |
| D88 | [标量排斥与磁树公式](work/diagonal/forest.md)、[主树标记](work/diagonal/spine.md)、[相位配对](work/diagonal/mist.md)和[短叶求和](work/diagonal/leaf.md) | D79、D86、G25 | 偶环面 GG，固定 $\kappa,\eta>0$、$\lambda=\kappa g^2$、$\nu\ge-[(8\kappa+1)G_*-\eta]g^2$。先选取有限程规范协方差，再取充分小 $g$。仅对磁相互作用作树展开，得到保留标量总占时排斥的精确方程。按指定配对后取绝对值，对至多三份外部标号先求和短叶，保留主树规范自能 |
| D89 | [主树自能和闭桥回返](work/diagonal/trunk.md)、[磁树压缩与实面作用](work/diagonal/canopy.md)及[含规范首阶反项的刚度等式](work/diagonal/alloy.md) | D88、D86–D87、D68、D79–D80、D82、D85、D9、G25、G60 | 同 D88，有限程涨落积分后的实面作用 Hessian 指数加权绝对行和至多 $Cg^{-5/4}$。恢复真实磁通和全部整数周期，先取定层热力学再取远距，有 D79 的唯一性、正裸平台、方向一致的距离倒数首项及 $\alpha_N=1$。冻结 GG 中心时只需 $\liminf_N t_N\epsilon/e^2>0$ 即在充分细层成立，未及固定物理质量 |
| D90 | [孤立短叶与磁自能](work/diagonal/isolate.md)及[刚度等式的幂次余量](work/diagonal/budget.md) | D86、D88–D89、D80、D9、G25 | 同 D89 的定层 GG，固定 $\kappa>0$，充分小 $g$，只需 $\nu\ge-(8\kappa+1)G_*g^2+g^{2+1/10000}$ 即得定层单极、角团公式及 $c_e^2w\lambda_{\epsilon,t}=1$。冻结中心时 $t_N\ge4(e^2/\epsilon)(e\sqrt\epsilon)^{1/10000}$ 即够 |
| D91 | [单极移位与长树尾](work/diagonal/recoil.md)、[截断后的单闭桥](work/diagonal/modulation.md)、[标记闭桥的主项](work/diagonal/sole.md)及[全距离行列式](work/diagonal/cuttail.md) | D88–D89、D79、D81、D85–D86、D9、L44–L45、G25 | 同 D89，固定 $\eta>0$，$\sigma=\nu+(8\kappa+1)G_*g^2\ge\eta g^2$。逐层先热力学再取 $g\to0$，总变差有界的任意中性整数表，裸配分比负对数扣去 Maxwell 费用后为有质量自由复标量相对行列式对数 $\mathcal D_\sigma(q)+o((1+\sigma)^{-4})$。误差对全部位置一致，未改用 D90 的缩小余量 |
| D92 | [移动质量尺度与整数荷裸平台](work/diagonal/apex.md) | D91、D89、L45、L136 | 同 D91，每层先送端距到无穷。任一固定非零整数荷 $d$，裸平台满足 $-\log(e^{d^2G_*/(2c)}\sqrt{m_d})=D_d(\sigma)+o((1+\sigma)^{-4})$。$\sigma\to0$ 时 $D_d(\sigma)=b[d]+\Delta_d\log(1/\sqrt{2\sigma})-\log c_d+o(1)$，无需 $\Delta_d<3/2$ |
| D93 | [带荷真磁通全窗比较](work/diagonal/torque.md)、[非齐次背景的局部唯一性](work/diagonal/medium.md)及[正站势下的行列式](work/diagonal/array.md) | D79、D81、D86、D88–D89、D91、G25 | 同 D89 的定层 GG，固定余量 $\eta>0$，有效站势 $\sigma_x=\eta g^2+m_x$，任意 $m_x\ge0$。各层逐站逼近后，固定中性整数表的配分比及归一模长和真面联合局部律有唯一周期极限。$g\to0$ 时对总变差有界的荷表和有界 $\ell^2$ 复窗，去纵场磁通母函数与自由横向高斯差 $O(g^{1/16})$，扣 Maxwell 的负对数配分比距自由行列式对数 $O(g^\delta)$ |
| D94 | [有限剂量的真实带荷热磁源](work/diagonal/dose.md)与[质量尺度的单极热磁律](work/diagonal/torch.md) | D93、D91、D9、L42、L44–L45、L140、G42 | 同 D93，有限支撑站表改变 $w$ 保持 $m+w\ge0$，$\lVert w\rVert_1=O(1/g)$ 时有自由热磁源比较。若 $\mu\to0$、$\mu\gtrsim g$，$\sigma_x=\mu^2 V_\mu(\mu x)/2$ 且轮廓有共同正上下界、局部 $L^1$ 收敛，则中心热场在质量单位下有单极相位加权的布朗回路公式，磁通扣纵场后给独立横向高斯因子，允许点合并或逃向无穷 |
| D95 | [有质量行列式的远距交叉项](work/diagonal/dipole.md)、[磁树扩散和远端 Hessian](work/diagonal/lapse.md)及[移动端距的刚度](work/diagonal/matched.md) | D79–D81、D85、D88–D89、D91–D93 | 同 D91，$\mu=\sqrt{2\sigma}\to0$、$\sigma\ge\eta g^2$，$\eta>0$ 固定。中性整数表总变差有界，最小端距 $R$ 只需 $\mu R\to\infty$。扣去逐点裸平台后，负对数配分比为 $(cw)^{-1}\sum_{i<j}d_i d_jG(x_i-x_j)+o((\mu R)^{-1})$，$1-w\sim g^2/(24\pi\mu)$ |
| D96 | [任意大整数荷的行列式误差](work/diagonal/magnitude.md)及[实倾斜下的磁通涨落](work/diagonal/spread.md) | D93、D89、D91、D95、D79、D86、G8、G21、G24–G25、G59 | 同 D93，允许中性荷量及点数随层任意增长，$B$ 为实无散平方可和背景，$u=v_q+B$。提出确定平方项后 $-\log H_m(q;B)$ 距自由行列式对数至多 $Cg^\delta K(u)^{3/2}$，$K$ 为弱 $\ell^{3/2}$ 准范数。按真实均值中心化的磁通协方差除以 $c$ 后距横向投影的算子范数至多 $Cg^{3/4}$，有界二范数窗的母函数趋于相应高斯值 |
| D97 | [宏观整数荷与有质量磁背景](work/diagonal/giant.md)及[局部磁代价和一次响应](work/diagonal/massfield.md) | D96、U2、U5、L45、D9、G24 | D96 中 $\mu,g\to0$、$\mu\ge c_0g$，站势 $\mu^2V_{\rm lat}/2$ 的有界正轮廓有共同正下界且局部 $L^1$ 收敛。各层先热力学，固定有限个中性点荷按 $L^2$ 放大，位置在 $L/\mu$ 尺度互离。扣逐点 $\Delta_n\log(1/\mu)+b[n]$ 后体积归一费用趋于有质量回路积分 $\Psi(H)$。实倾斜一次响应趋于 $-\partial_F\Psi(H)$，中心涨落乘 $\sqrt{cL^3/\mu}$ 趋横向高斯 |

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
| L105 | [坐标方向的单位谱锥](work/lattice/light.md)与[带点单极的相对论联合谱](work/lattice/boost.md) | L88、L96–L97、L83、L54、L40、D2、实标准子空间的 Borchers 定理 | 普通 GG 有隙配平点。各整数扇区删去真空后，联合谱是完整正质量壳的并，满足荷相加的谱包含。真空单腿谱及整个扇区最大谱型在几乎每个质量上与壳测度等价，未得场的 Lorentz 协变 |
| L106 | [短距磁通的实时间 Weyl 关系](work/lattice/algebra.md)与[两侧磁通给出的模谱](work/lattice/modular.md) | L88、L96、L54、L66、L83、模谱分类 | 同 L105。任一非空开集的磁流与热场局部代数无正规迹态。满足两侧楔区短距磁通条件的代数，其每个非零角代数的每个忠实正规态都有模谱 $[0,\infty)$，故为 III 型，若为因子则为 $\mathrm{III}_1$ 型 |
| L107 | [整个外部的整数扇区酉等价](work/lattice/localization.md)与[光锥外局域性](work/lattice/spacelike.md) | L105–L106、L88、L95–L97 | 同 L105。点单极、磁流和热场在共同域上对全部严格类空支撑交换。任一非空开区的整个开类空补上，中性代数在真空循环空间及各整数点词扇区的表示酉等价。坐标楔区代数为 $\mathrm{III}_1$ 型因子，未给有界区因子性 |
| L108 | [有隙相中点单极的截断关联](work/bound/cluster.md) | G2、L37、L83–L85、L88、L80、L46 | 原 GG 配平点，中性隙下界 $\gamma$。固定荷表的互离定标截断关联按最大范数直径至少以 $\gamma/2$ 指数衰减。两中性簇允许内部合点，轴距 $R$ 时配分比偏离一至多 $Ce^{-\gamma R}$。完整扣除 Maxwell 项后可违反反射正性 |
| L109 | [任意纯点表检出配平点扇区底](work/lattice/visible.md) | L105、L88、L40、L83、L72、L95、L80、G8 | 普通 GG 配平点。每份正时间内互异点组成的纯单极表，镜像配对的长时间指数率等于对应整数荷扇区谱底。先去格距，非零荷单腿支撑含整张下沿质量壳，未给壳上正权 |
| L110 | [外荷远处的遍历分量](work/convex/tail.md)与[单极及实源对分量的权重](work/convex/sector.md) | L82、L102、L93、L72–L73、L81、D35、D29、G33 | 齐次实质量的任意偶正方周期共同极限，允许真折点。包住固定中性表且留余量的盒外，带荷热磁通律与真空等价。逐平移遍历分量，补偿后的带荷实源积分除以该分量的真空热源积分，几乎处处夹在两份单侧值之间 |
| L111 | [热压强折点的带荷混合公式](work/convex/mixture.md) | L110、L93、L102–L104、D27、D29、G33 | 同 L110。经验热密度取端点斜率的两部分，未归一带荷测度各为对应单侧测度乘真空端点概率。经验热密度方差上界取等时只有这两项，一般折点未排除中间分量 |
| L112 | [最低质量原子的逐方向可见性](work/lattice/bottom.md)及[所有端形的共同角向界](work/lattice/angular.md) | L109、R48–R49、R51、M63、M65、M69、G8、G62、L54、L105、L93 | 配平点及文中一般单侧点律，非零荷谱底 $M>0$。端形直径与总变差有界，组内补偿后，任意两端 $R e^{MR}$ 倍配对的方向极限均与单点系数 $A$ 双向可比。若有最低质量原子，$A$ 的最大消失阶 $k$ 给一致下界 $cR^{-1-k}e^{-MR}$ |
| L113 | [角向零点所需的阈值谱](work/lattice/plane.md) | L112、R51、R49、M69 | 同 L112 且有最低质量原子。方向 $n$ 上消失阶为 $2j>0$ 时，单腿留正时间后的质量谱在 $(M,M+\epsilon]$ 的权重至少 $c_n(\epsilon/\lvert\log\epsilon\rvert)^j$。坐标方向有零点时消失阶是四的倍数，逐点下界改进到 $c_n R^{-1-j}e^{-MR}$ |
| L114 | [中性真空的楔对偶和局部对偶网](work/lattice/wedge.md) | L105–L107、D15、L96–L97、D4、有序实词的模群论证 | GG 配平点的中性真空循环空间。磁通与热场代数有正能 Poincaré 协变和楔对偶，每一楔均为 $\mathrm{III}_1$ 型因子。以开双锥类空补代数的交换子构造局域对偶网，在楔上与原网相同，未证有界双锥因子性 |
| L115 | [有序质量列的经验热密度相等事件](work/convex/chain.md)与[连续折点和固定层斜率跳跃](work/convex/jump.md) | L110–L111、L102–L104、D24、D27、D29、L87、L89、G59、G31、G33、L81 | 同一有限环面列的有序齐次质量趋于同一点，若一份经验负热密度恒为 $r$，另一份限制到密度 $r$ 的带荷测度等于参考带荷测度乘该事件的真空概率。固定层左右斜率趋于 $a,c$ 时，连续候选的经验密度在 $[a,c]$ 内，两个端点均适用此式 |
| L116 | [固定层的经验模长分量](work/convex/leaf.md)与[按经验值条件化的单极比较](work/convex/conditional.md) | G59、G62、D29、D5、G31、G26、L87、L89、L102–L104、D24、L110、L74 | 固定 GG 格距，齐次正方偶周期任一聚点，平移不变信息由经验模长平方生成，含紧键及整数面。回到配平层列，每层同一聚点内两个条件负热密度之差趋零时，真空与带荷局部读数之差均趋零 |
| L117 | [按固定层相权重取得连续正分解](work/convex/disintegrate.md) | L115–L116、L110–L111、G33 | 同 L116，每层先送体积再沿格距列抽取。真空和补偿后的各中性带荷测度按固定层经验负热密度的共同极限分布分解，分量依参数连续。层参数 $S$ 与连续经验密度 $R$ 满足 $\mathbb E[R\mid S]=S$，未证条件方差为零 |
| L118 | [中性对偶网上的局域整数磁荷](work/lattice/dhr.md)与[带荷楔模群的几何作用](work/lattice/geometric.md) | L114、L107、L105、L96、L101 | 普通 GG 配平点。各整数点词扇区给中性对偶网的可搬移局域端同态，合成时总荷相加，未证明合成等价于同总荷的给定表示。带荷楔实子空间的模群和模共轭在中性观测上实现几何作用，未给点单极标量律 |
| L119 | [有限重数质量面的剩余交换子](work/lattice/commutant.md)与[物理 Poincaré 作用和自旋](work/lattice/particle.md) | L118、R49、L105、L107、L96–L97，重数条件可用 M68 | 同 L118，另设正质量原子在整个非零荷扇区重数有限。在该质量面由中性观测生成的子空间上，共同交换子有限维，正时保向 Poincaré 群万有覆盖有唯一实现，保留实际平移和中性几何作用。自旋表反号对称，单重时自旋为零 |
| L120 | [远场零点与实时间谱](work/lattice/root.md)及[复质量曲面的边界方向](work/lattice/equator.md) | L112、L96、L105、L118、M54、R48–R49、L82 | 配平点，非零荷最低质量 $M>0$ 是原子。两份局域实时间场词在相反荷扇区和上的最低质量交叉谱动量密度乘以能量后，全纯延至复质量曲面。单点远场系数的实球面零点均为该延拓的零点，含赤道 |
| L121 | [有限重数下的孤立角零点](work/lattice/isolated.md) | L112–L113、L105、L119–L120、L96、M69 | GG 配平点，非零磁荷最低质量在整个扇区为有限重数原子，无需质量隔离。单点远场系数在球面至多有有限个零点 |
| L122 | [虚推进后紧支词的群解析性](work/lattice/analytic.md)、[平滑中性观测的插入](work/lattice/generate.md)及[全方向远场严格正性](work/lattice/direction.md) | L96–L97、L105、L112、L114、L118–L120、M69 | 普通 GG 配平点，非零磁荷最低质量 $M$ 在整个点词扇区为有限重数原子。虚推进角 $0\le\theta\le\arccos(1/\sqrt3)$ 后局部词的静止动量取值张成全部纤维。独立于 L121 得 $\inf_{\omega\in S^2}A(\omega)>0$，全部有界端形在各方向有共同的 $R^{-1}e^{-MR}$ 两面界，不要求上方谱隙 |
| L123 | [孤立质量面的磁通核与正迹逆命题](work/lattice/detector.md) | L122、L109、L96–L97、L107、L118、L57、M68–M69、R49 | 配平点 $b\ne0$，在单腿平移空间或整个点词扇区，最低质量 $M>0$ 是孤立有限重数原子，等价于任一固定单位积分实光滑紧支窗的带符号磁通压缩在某个 $R>M$ 有有限正部迹。此时充分小的低能窗内 $\operatorname{Tr}P_R Q(f)P_R=br(R^2-M^2)/(4\pi)$，$r$ 为重数 |
| L124 | [点单极生成的散射态](work/lattice/scattering.md)与[光滑速度窗的实际磁通](work/lattice/velocity.md) | L88、L96–L97、L105、L107、L118–L119、L122–L123、L57 | GG 配平点，非零荷单腿最低质量为原子，各有界能带中上方二进环带谱重平方根可和。正反荷单腿有玻色入、出等距映射，分离速度区可读整数磁荷。若全扇区最低正质量孤立且有限重数，任意光滑紧支速度窗的磁通指数在散射空间强趋于逐腿加权荷的指数，未证散射完备 |
| L125 | [任意联络的逐块相位](work/lattice/adaptive.md)、[小直径荷表的一步积分](work/lattice/many.md)及[中性紧簇的统一余因子](work/lattice/cluster.md) | L2、L44–L46、L72–L73、L80、L90、L93 | GG 有界实质量，$k$ 枚中性单位荷的物理直径至多 $C_* k^{-29/4}$，可重合。逐层热力学后每个 $k$ 先去格距，扣除 Coulomb 项和无质量行列式的余因子有与 $k$ 无关的正上下界，含连续单侧值。未给任意 $k(N)$ 共同列的估计 |
| L126 | [固定物理尺度的涡线角与横向场、热场](work/lattice/phase.md) | L125、L2、L45–L46、L51、L82、L93、G27 | 原 GG 逐层热力学后在可微点或指定单侧端点去格距。$\Delta_d<3/2$ 的涡线角场与整数边表横向场、热场有唯一联合分布极限，含全部固定阶混合矩。$r_N\to0$ 且 $\epsilon/r_N\to0$ 的缩窗给无质量回路角场，对互异中心或同中心逐级分离尺度，各份极限彼此独立且独立于原物理尺度的联合场 |
| L127 | [布朗回路上的短距角场](work/lattice/poisson.md)、[单极与实联络的共同提升](work/lattice/lifted.md)、[物质流的局部平方](work/lattice/quadratic.md)及[原 GG 三场共同短距律](work/lattice/combined.md) | L125–L126、L2、L44–L46、L48、L50、L72–L74、L80、L86、L93、D11、G31、G40–G42、G44、G48–G49、G76 | 原 GG 可微点或指定单侧真空。先连续再缩窗，$\Delta_d<3/2$ 的非零荷涡线角场、物质流和热场联合趋于同一布朗 Poisson 回路集及独立共同角给出的三场，保留固定阶混合矩。短距热场可由同域物质流的高频平方均方恢复。角场与物质流的联合弱收敛另允许 $r\downarrow0,\epsilon/r\to0$ 同步进行 |
| L128 | [单条布朗运动的偶极损失](work/lattice/sausage.md)、[闭桥的小偶极极限](work/lattice/first.md)与[从角场恢复热场和物质流](work/lattice/dipole.md) | L127、L44、G42–G43、G48 | L127 的短距极限。单位角场与相距 $hn$ 的共轭场乘积除以二点均值，减一再除以 $h$，按正荷位于 $x+hn$、负荷位于 $x$ 定向。涂抹后实部和虚部在 $L^2$ 分别趋于负常数乘占时与 $2\pi$ 倍物质流逆旋度的 $n$ 分量。两场均由同一开集内的中性角读数可测确定 |
| L129 | [角场四点的反演障碍](work/lattice/inversion.md)与[物质流和热场的共形律](work/lattice/conformal.md) | L127–L128、L45–L46、G40–G41 | L127 的短距极限。去 Maxwell 的单位角场二点满足标量共形律，互异点上的 $(1,-1,1,-1)$ 四点不满足球面反演的标量公式，含同时反荷的版本。物质流和热场则按维数二和一联合共形协变，测试支撑避开变换极点 |
| L130 | [球面反演的确定联络补偿](work/lattice/dressing.md)与[角场的带相位共形变换](work/lattice/covariance.md) | L127、L129、L44–L45、G43 | 互异中性整数荷表的带源回路核在共形推前联络上另加 $\beta_F(q)=\operatorname{curl}(-\Delta)^{-1}(F_*U_q-U_{q'})$。对 $\Delta_d<3/2$ 的非零荷，角场按共形权和定向变荷后，乘由物质流作用于补偿联络所得的相位，与物质流、热场保持联合等律。测试避开极点，补偿一般非局部 |
| L131 | [两点磁场的共形补偿](work/lattice/bipolar.md)及[两种磁偶极的热系数](work/lattice/loss.md) | L127–L130、G48–G49、L46 | 给整对外荷以确定联络改权，得到共形协变的两点插入。补偿后单桥损失率为 $2\pi\mathfrak a_d$，严格小于原 Coulomb 偶极，随荷数按平方根增长，原值按一次增长。不声称改权可拆成两枚局部插入 |
| L132 | [布朗角场的矩增长](work/lattice/growth.md)与[两种角场的局部正则性](work/lattice/rough.md) | L126–L127、L44–L46 | $1\le\lvert d\rvert\le8$，$p=\Delta_d$。短距角场对实非负非零光滑紧支窗的 $L^k$ 范数为 $k^{p/3}$ 阶。物理和短距角场在每一非空开集上几乎必然局部属于 $H^{-s}$ 及 $B_{\infty,\infty}^{-s}$，$s>p$，两者均不达 $s=p$ |
| L133 | [高整数荷的白噪声](work/lattice/white.md)与[低荷生成的局部读数](work/lattice/subgroup.md) | L126–L128、L131、L44–L46、L93 | $\Delta_8<3/2<\Delta_9$。L126 的正 Poisson 律中，正荷 $d\ge9$ 按 $\epsilon^{3/2}$ 乘格点和后趋于彼此独立的复白噪声，独立于全部低荷、横向场与热场，保留固定阶混合矩。物理及短距两种尺度的任意非空低荷组生成的局部概率代数由荷数最大公约数确定。仅短距时还给出从任一低荷恢复物质流和热场的公式 |
| L134 | [非驻定联络的一步比较](work/lattice/stationary.md)、[小盒外的标量边界代价](work/lattice/harmonic.md)、[零增量小盒内的跳跃角](work/lattice/interior.md)与[任意位置合并](work/lattice/interface.md) | L125、L127、L2、L44、L72–L73、L80、G30、G34、G44–G45、G51、G76、D9 | 原 GG，跳跃角支在 $O(r)$ 小盒，质量平方增量在半径 $10Rr$ 内为零，盒外任意非负。先共同周期热力学、再去格距、最后缩盒，带相位对数加无质量行列式的余项至多 $CR^{-1/2}$。同一质量表上任意位置列有相同重标极限荷表时余项之差趋零，允许合并抵消 |
| L135 | [非负质量表的紧支角相位](work/lattice/switch.md)与[有质量三场短距律](work/lattice/massive.md) | L134、L126–L127、L130、L132–L133、L44–L46、G41–G42、G58、G64、G76、D11 | 质量平方增量 $r^{-2}w$，$0\le w\le M$，重标后局部 $L^1$ 趋于 $v$。依次送体积、去格距、缩窗，绝对荷一至八的涡线角、热场及物质流联合收敛并保留固定阶混合矩。极限由强度 $e^{-O_v/2}d\Lambda$ 的同一布朗回路集及共同均匀角给出，$O_v$ 为回路对 $v$ 的占时 |
| L136 | [近似反射正性的低频谱界](work/lattice/rigidity.md)、[大正质量角场的反射估计](work/lattice/reflection.md)与[单极平台的精确常数](work/lattice/plateau.md) | L135、L126–L127、L105、L82、L93、L102、G58、G67、P16 | 连续 GG 在可微点或任一单侧，$t=m^2\to\infty$。低荷重标角场的非零低频谱质量在半径 $1/s$ 内至多 $C_\alpha s^{-\alpha}$，$0<\alpha<1/8$。$1\le\lvert d\rvert\le8$ 时先取远距，真单极平台平方根 $a_d(t)\sim e^{\Delta_d(\gamma_{\rm E}-\log2)/2}t^{\Delta_d/2}$，固定物理分离的二点另保留 Coulomb 因子 |
| L137 | [整组平移与分离点的导数](work/lattice/atlas.md)及[大正质量的多单极和真实磁通](work/lattice/maximal.md) | L82、L93、L105、L126、L136、G27、G57 | 连续 GG 可微点或任一单侧，$t=m^2\to\infty$。互离中性表 $1\le\lvert d_i\rvert\le8$ 按 $m^{-\sum_i\Delta_{d_i}}$ 缩放后趋于 L136 的单腿常数之积乘 Coulomb 因子，带荷 $(T_t/m,J_t)$ 趋于 $(-c_e,u_q+c_eP_T W)$，含源导数和混合矩的位置导数。另加紧支光滑实质量平方改动 $\lVert v_t\rVert_\infty=o(t)$ 时仍有源结论，未含位置导数 |
| L138 | [带荷磁通的密度及相对熵](work/lattice/densityflux.md) | L137、L64、L70、L75、G1、G21、G81、D23、S10 | 同 L137，含所述质量改动。固定有限组旋度线性无关的三维光滑紧支窗，真实带荷磁通的正密度及各固定阶导数在任意指数权下统一趋于相应高斯值，双向相对熵及以真实密度积分的相对 Fisher 信息趋零。允许固定实倾斜，未比较全分布空间上的熵 |
| L139 | [远隔质量窗口的共同角](work/lattice/separated.md) | L135–L136、L126–L127、L105 | 齐次连续 GG 同 L136，有限个中心 $m\lvert y_i-y_j\rvert\to\infty$，允许物理距离趋零。各中心在 $1/m$ 尺度读绝对荷数一至八的角场、热场和物质净流，极限各取独立的 $e^{-u/2}d\Lambda$ 有向 Poisson 回路，共享同一枚独立均匀角，含全部固定阶混合矩。角场按窗读取 |
| L140 | [正质量轮廓的逐点磁荷系数](work/lattice/surround.md)与[单极附近的局部热场](work/lattice/cloud.md) | L137–L139、L93、L105、L135、G21、G27、G48–G49、G58、G64、S10 | 同 L137 的互离中性表，质量平方 $m^2a_m$，$a_m$ 有共同正上下界、逐份盒外常值。各端 $1/m$ 尺度有局部一致极限 $v_j$ 时，单腿常数改为各自的 $C_{d_j}[v_j]$，带荷局部热场趋于独立的单极联络下复高斯场的中心化模平方加确定均值，与物理磁通极限独立。归一磁通及 L138 仅需轮廓正上下界 |
| L141 | [大质量的热斜率向各端集中](work/lattice/saturate.md) | L140、L136–L137、L139、L93、G88、G95、G97 | 齐次 $t=\lambda m^2$，$\lambda$ 在正紧段内，$m\to\infty$。固定互离中性表配分比或单腿平台平方根 $A$，绝对荷数一至八，右连续值的 $d_\lambda\log A(\lambda m^2)$ 按总变差趋于 $\sum_j\Delta_{d_j}\,d\lambda/(2\lambda)$。真实热响应在各端 $1/m$ 尺度上按 $\lambda$ 的一范数取尽此量，未要求逐个 $\lambda$ 的全空间响应有限 |
| L142 | [大半径与小链角](work/uniform/radius.md)及[沿质量线实现余弦温度](work/uniform/disk.md) | L1–L2、L22、L27、S4、M2、M16 | 盘形细分面的单位电荷模型，同层各点共用四次势，固定链动能与 Maxwell 系数，只变二次项使有效逆温覆盖任意 $[\beta_*,\beta_\chi]$，$\beta_*>0$。三胞间距 $1/R$，$Q_{CR}$ 内任意整数外荷，整盘真磁通取整后的配分测度与相应余弦 XY 整数流的全变差误差为 $O(e^{-bR})$，未取整的固定阶矩和多项式剂量特征函数亦同。三胞度发散，未得规则细格固定物理电荷的结论 |
| L143 | [极向量低频上界](work/lattice/polar.md)、[反荷偶极恢复横向场](work/lattice/undress.md)及[纯点核恢复真实磁通](work/lattice/unsplit.md) | R72 的点核旋转、L82、L93、L126–L128、L135–L136、R63、G41、G78 | 齐次 GG 任一可微点或单侧，先连续再缩物理偶极。$1\le\lvert d\rvert\le8$ 的归一角偶极反对称部分按 $h^{-1}$ 及指定环带测试在均方下恢复 $-d B_t/c_e^2$。全部阶分离单位单极纯点核唯一确定 $e$、整数单极与真实磁通的联合律，含重叠源及穿点接触项。未交换点裂与红外极限 |
| L144 | [由真空稀疏流窗控制带荷红外矩](work/lattice/amplitude.md) | L93、G21、L54、L59、L37、S7 | 连续 GG 在实质量紧段选可微点或单侧，先去格距再送物理长度 $L$。若定标纯单位点核到 $1/L$ 间距有幂上界，且无荷真空反射复制板对任意符号及指定小剂量有一致的每板对数上界，则互离中性单位荷表的真空归一读数满足 $M_L(\boldsymbol x;\lvert Y_L(f)\rvert^p)^{1/p}\le Cp\lVert f\rVert_{C^{0,\alpha}}$，$p\ge2$、$1/2<\alpha<1$。两项输入尚待建立 |
| L145 | [纯四点检验与临界联合匹配](work/lattice/fourpoint.md) | S12、R1、R72、L82、L105、L137、L143–L144、G5 | 自旋侧取 S12，GG 先连续再长波。假设全部阶互离纯单位点核匹配及 L144 的带荷矩界。法向磁通与指定反对称点对的反射范数误差满足先送长波再缩点对的检验，当且仅当全部分离单位荷和磁通混合核连同位置导数、任意重叠实角响应及其固定阶源导数均匹配。复源先限于实轴小邻域。检验可只读纯四点，未得纯点匹配本身 |
| L146 | [一枚真空方差检验](work/lattice/dominance.md) | L145、L144、R1、R3、R5、R7–R8、R10–R11、R72、G22、I6–I7、I12、磁应力四点 | 同 L145 的纯点匹配，取 L144 的纯点幂界及真空复制板检验，另加磁应力四点 $B>0$。每个实光滑紧支窗的 GG 真空磁通方差下极限至少为 XY 方差。任一有旋窗的反向上极限界即给 L145 的全部联合匹配，亦可用固定一处法向分离二点上界替代 |
| L147 | [软标量与圆周热核的和差正性](work/uniform/kernel.md)及[规则格全体积冻结夹逼](work/uniform/bracket.md) | L2、L41、L142、G8、M97 | 规则三维立方环面，任意 $g>0$，势 $\lambda(r^2-v^2)^2$ 满足 $v,\lambda v^2$ 充分大。点单极和整数周期配分比、恒源压强夹在同环面冻结 Villain 参数 $c=g^2/(4\pi^2)$ 与 $c+O(v^{-2})$ 的相应读数之间。一般实磁通源、真空特征函数及协方差比较另保留源变换和高斯修正 |
| L148 | [冻结端的质量与恒源平台](work/uniform/threshold.md)和[Villain 逆质量](work/uniform/slope.md) | L147、L11、L22、L40–L41、M2、M97、冻结角场的红外界 | 自由 Villain 的单位轴向质量 $M(c)$ 在 $(0,c_\chi]$ 从无穷严格递减至零，开区间局部双 Lipschitz，$M^2$ 在离零正半轴 Lipschitz。无序区全部周期聚点和自由态的局部带荷整数流一致，荷 $b$ 质量为 $\lvert b\rvert M(c)$，恒源起压半宽为 $M(c)$ |
| L149 | [规则格同步调节磁荷质量和真流](work/uniform/regular.md) | L147–L148、L22、L40、M2、M98 | 给定余弦 XY 列 $R m(\beta_R)\to\mu<\infty$，按 $M^{-1}(\max(m(\beta_R),R^{-2}))$ 调节 $c_R$，$v_R/R\to\infty$ 且 $\lambda_Rv_R^2$ 足够大，则各非零单极质量除以绝对荷数及恒源半宽乘 $R$ 后一致趋于 $\mu$。$v_R=e^{R^2},\lambda_R=1$ 时真流与带荷窗口按所述误差匹配冻结 Villain。物理电荷发散，尚未识别余弦 XY 的局部律 |
| L150 | [由临界比较向升温传递的方案](work/lattice/heatbridge.md)、[热盒外的流提取](work/lattice/exterior.md)与[薄带补温](work/lattice/veil.md) | L145、L93、L105、T7、T12、T18、T20、I73、I82、G5、G30、G88、R1 | 条件方案。先假定临界联合匹配及带荷矩界，XY 取实际热极限及尺度输入，GG 在紧质量段保序选 $t_L^*-\lambda_L\tau$，磁腿单位沿用基线。局部纯点配分损失匹配及分离镜像热盒上界给盒外混合响应匹配，齐次时 GG 任一磁通窗方差上极限不超过 XY 值。未定临界匹配、热斜率和热盒输入 |
| L151 | [升温固定磁腿的局部误差](work/lattice/fixedleg.md)、[双角场控制多点碰撞](work/lattice/twin.md)及[有序质量的一阶奇部分](work/lattice/odd.md) | L150 的同列设置、R15、R72、T3、T7、T14、S12、I73、I82、L45、L87、L89、L93、L105、L126、L144–L145、G31 | XY 有界升温、磁上指数 $\sigma<1$，固定 $k$ 枚单位腿在 $s\le R$ 的定标配分损失至多 $C(s/R)^p W_s$，$1<p<\min(2\gamma,3-d_0)$，保留最近点因子。GG 基线在所列尺度比及分离上盖下得到双表碰撞积分界。另在 $\sigma<3/4$ 及相应纯点匹配下，带荷一流的温差可由该幂误差及真空方差差控制 |
| L152 | [单窗下界的局部与齐次传递](work/lattice/paired.md)及[两向方差比较](work/lattice/reverse.md) | L150–L151、L145、L89、G31、R4、R16、R72、S12、M18、I82 | L150 另有齐次纯点损失匹配。再给基线双表积分界和一枚指定真空窗方差下界，或改取 R16 的热尺度及局部误差输入，均给两侧齐次形变后单位荷与磁通的全部联合响应，含互离位置导数及穿荷接触。第二条路线不需检验双表与单窗下界 |
| L153 | [镜像平均与普通方差](work/lattice/laplace.md)、[双磁腿的有限精度制备](work/lattice/template.md)及[齐次纯点决定升温磁通](work/lattice/uniform.md) | L150 的同列设置、L151、L93、L144–L146、R1、R15–R16、R72、G22 | 已有临界匹配和共同上界，$d_0<2$、$\Delta,\sigma<3/4$，另取基线一对端点双表一致可积。只比较同剂量下互离纯单位二、四点即得真空磁通二点及一对端点前的一流匹配。纯点比较至 $2k$ 腿则保留 $2\ell+m\le2k$ 的 $\ell$ 流 $m$ 腿，含重叠接触。无需局部热盒匹配，尚缺实际纯点比较 |
| L154 | [齐次大半径端的质量微分](work/uniform/thermal.md)、[真流和单位偶极的正斜率](work/uniform/strict.md)及[旋度平方的沿程响应](work/uniform/bridge.md) | L149、L147–L148、L2、L11、L22、L28、L41、G8、G31 | 规则格固定 Maxwell 系数，$c,\lambda$ 在正紧段，优选半径 $v$ 足够大。真实局部二次势微分有含流接触的展开，固定有旋窗方差和最近邻单位偶极在指定邻域的斜率为正且为 $v^{-4}$ 阶。另在固定无序 Villain 端先取冻结首阶插入再送距离，旋度平方的整层响应 $B_r$ 与 $rH_r$ 同阶，常数可依赖质量 |
| L155 | [共同临界尺度上的真流 Ward 和分离下界](work/uniform/ward.md) | L149、L148、L41、M98、S6、B20–B21、B23–B24、XY 串联及轴向反射 | 临界自由余弦 XY 和冻结 Villain 可选正下密度的共同几何尺度，再抽共同子列并按各自盒单位读数。L149 的规则软标量另选参数逼近冻结端，两侧分别满足单流 Ward，有非零分离一流两磁配对及共同正距带的两流轴值下界。未给两侧磁场相同或多流共同极限 |
| L156 | [有限区域内的非零角涨落](work/uniform/lower.md) | L147、L149、L154、L2 | 规则齐次格取 $c$ 在正紧段、$\lambda v^2\ge L_0$、优选半径 $v$ 足够大。仅约束散度时，任意有限自由子图 $\Lambda$ 上冻结协方差取 $cI+s_0v^{-2}T_\Lambda T_\Lambda^{\mathsf T}$，相应点荷配分比乘 $1-C_k\#E_\Lambda v^{-k}$ 为原裸配分比下界，任意固定 $k$，常数与外部环面体积无关 |
| L157 | [长传播上的积分质量响应](work/uniform/transport.md)与[固定电荷的全磁荷率](work/uniform/rate.md) | L154、L156、L147–L149、L9、L11、L40、G59、G86–G87 | 规则格固定 $0<c<c_\chi$ 的格点电荷，$\lambda v^2\ge L_0$，每层先热力学再远距，最后送 $v\to\infty$。冻结质量、软标量单极率与起压半宽满足 $a_c/v^2\le M(c)-M_{b,v}/\lvert b\rvert\le M(c)-h_{*,v}\le C_c/v^2$，对所有非零整数荷一致。未得关于 $v^{-2}$ 的导数或临界温度段 |
| L158 | [一枚有质量二点选取整条曲线](work/lattice/thermometer.md)及[用热场均值差校准点表](work/lattice/chart.md) | L150–L151、L153、L93、L145、R15–R16、M18、M66、G88、G96、T12 | 固定临界基线 $t_*$ 全长度匹配。若全部大长度或相邻比趋一的列上有界保序质量选择使单位单极二点匹配一份正质量 XY 目标 $G$，则所选质量从下方趋于有限 $t_\circ\le t_*$，任意倍率 $x>0$ 可用一处二点广义逆在两侧得到 $x^{2\Delta}G(xr)$。另有 L153 双表及共同上界时，指定剂量的纯热积分检验等价于相应阶联合匹配的存在性，未证这些输入 |
| L159 | [观察尺度的谱与实际相界](work/lattice/hinge.md) | L158、L153、L146、R16、G22、G54、G116、G122、M16、M18、M63–M64 | 齐次二点匹配及 R16 的热传递输入下，单极能量和磁通质量谱加权弱收敛，极限谱底分别为 $\mu,2\mu$。实际谱底收敛另有轴二点二倍尺度尾和的充要检验。L158 再有临界及一个正质量的二、四点和流二点匹配，则 $t_\circ\in[t_{\rm fin},t_{\rm C}]\cap[t_{1,0},t_{1,\rm ord}]$，未断言各端重合 |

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
| P17 | [平板单位荷与宽板费用](work/match/sheet.md)和[相距很远的多团](work/match/cluster.md) | G129–G134、G122、M65、M82、M84–M85、M89、S15 | 固定实际 GG 参数。点阵逐面积费用是间距的凹函数，斜率从 $a(b)$ 降至 $h_*b$。宽板逐长度费用在观察长度 $\lambda$ 时为 $\lambda^3a(b/\lambda^2)$。若 $a(x)\sim a_0x^{3/2}$，相距 $T$ 的多团费用的对数系数为 $a_0\sum\lvert b_i\rvert^{3/2}/\sqrt{4\pi}$ |
| P18 | [小源幂律与全部宏观带荷检验](work/match/conformal.md) | P17、G131–G134、G99、I62、I41、S15 | 原 GG 先求长波率，再送观察长度无穷。一份正面密度宽板的极限等价于零源三次渐近及任意指定面积增长散度的完整大偏差公式。极限率共形协变，未证所需三次渐近或与固定窗红外极限交换 |
| P19 | [从球壳到大荷对的共同流场](work/match/ends.md) | S17、P18、G134 | 若 GG 小恒源三次项等于 S15 的真流平面系数，先求体积率、再送观察长度和球壳间隔，得到 S17 闭集上界相同的完整归一大偏差率。双方指数集中到同一两点通量场。未给单点 GG 的同阶荷极限 |
| P20 | [一枚光滑真空圆环窗与全部宏观费用](work/match/ring.md) | I41、S15 的平面律、P18–P19，开集及倾斜另用 I73、S29 | 固定圆环形状和振幅，只读长波压强随观察长度的极限，取等就等价于 GG 小恒源的精确三次渐近。若成立，另加 XY 端输入后真空、平板实验有共同的宏观大偏差，两点实验在 P19 的次序有完整的共同倾斜率。未证该检验成立 |
| P21 | [定层点核与大球壁的接合](work/match/nucleus.md) | G99、G104、G106 的带权极小值、G110、G124、P18 的小密度条件 | 若 GG $A(z)\sim a_*\lvert z\rvert^{3/2}$，第一重宏观坐标上半径 $\sqrt T$ 的单点势极小值可以要求外壁附近为纯径向，费用差趋零。允许原局部自由能随层发散。另给球内任意近极小场的一阶积分控制 |
| P22 | [逐点减除后的强分布极限](work/match/relief.md) | P21、S32、G104、G106、G110 | 同 P21，真实定层点荷在 $T x_i$。保留 Coulomb 交叉项，逐点减一份与位置无关的局部常数后，先去格距再送 $T$，或 $T^6\xi_N\to0$，在强缓增分布拓扑有共同紧性且费用 Γ 收敛到 S32。允许任意固定实倾斜 |
| P23 | [单点大磁荷的联合对数与真磁通率](work/match/summit.md) | P20–P22、S34、G104、G106、G112 | 在 P20 圆环检验及 S12 下，同一组 $n_i/k\to b_i\ne0$，$L=\sqrt k$。GG 每层先送体积，再送 $k$、去格距、送 $T\to\infty$，按距离 $LT$ 的同模反荷对定标。与 XY 先去格距再送 $k$ 的单点多端实验有相同的未归一费用、任意 Schwartz 实倾斜和强缓增分布好大偏差。未交换荷与格距 |
| P24 | [只给内球通量时的统一接合](work/match/cuff.md) | P21 的近径向环选择、全密度二次夹逼及小密度三半次条件 | $\sigma$ 球内任意幅度 $M$ 的无散余场，$\sigma^2 M$ 有界。加点荷径向主部后，外球内仍带相同上限的余场自由费用与外壁纯径向的极小值差一致趋零。允许内球任意缩小，给近极小场的一阶质量界 |
| P25 | [任意内球与自由外区的宏观压强](work/match/outlet.md) | P24、S32 | 对越来越小的内球给每一份余场单独计费，立方内真实自由外壁的对偶上界和紧支试场下界都对数据一致，归结为同一个三半次有限部分 |
| P26 | [未定单点测度的抵消](work/match/gate.md) | P24、P25 的开环费用 | 只须对任意收敛内球记录列给出条件积分的一侧估计，即可带出各端的对数常数。允许用不同代理取上下界。对数按分块原点平均后各参考实验精确抵消，允许微观端点错位 |
| P27 | [单点大荷的任意格距次序](work/match/mountain.md) | U19、U21–U25、S34、P20、P23 的对照实验、P25 的外区压强 | 在 P20 圆环检验与 S12 下，P23 全部对应允许规范侧先去格距或任意联动 $N,k\to\infty$，仍先送每层体积，最后送 $T$。各点一枚大荷，含精确单位对归一的未归一多点主项、强缓增大偏差及实倾斜。不含固定荷的红外极限 |

## U 大磁荷与单点定标

| 编号 | 结果与推导 | 直接依赖 | 条件或范围 |
| --- | --- | --- | --- |
| U1 | [复标量单极指数的大荷展开](work/determinant/index.md) | L45、L133 | 去掉完整 Maxwell 因子，通量 $2\pi m$ 的复高斯单极指数在 $m\ge0$ 有严格凸实延拓。$m>0$ 时 $\Delta_m/m^{3/2}$ 严格递减，$\Delta_m=\alpha m^{3/2}+\beta m^{1/2}-\gamma m^{-1/2}+O(m^{-3/2})$，其中 $\alpha=\eta(3/2)/(4\pi)$，$\eta$ 为 Dirichlet eta 函数 |
| U2 | [随荷增长的格点闭桥](work/determinant/bridge.md) | U1、L42、L44–L45 | 无限格单荷 $m\ne0$ 的长度 $l$ 根点和在全部偶数 $l\ge2$ 满足 $\lvert A_l[m]-\Delta_m\rvert\le C\lvert m\rvert^{3/2}l^{-\sigma}$，某个绝对 $\sigma>0$。逐点定标常数 $b[m]/\lvert m\rvert^{3/2}$ 在大荷极限趋于由回路面积矩给出的绝对收敛级数值 |
| U3 | [宏观点表的细层行列式](work/determinant/local.md) | L42、L72、L80、L125、D9、P23 的点荷设置 | 固定有限个 $O(L^2)$ 整数荷，总荷零，间距大于 $8\rho L$。紧支确定面满足指定衰减，在各 $3\rho L$ 内球精确为本点 Coulomb 面。第 $j$ 层行列式对数差减孤立单荷对角和的误差至多 $CL^3\psi(\rho/a_j)$，$\psi(u)=(1+\log(1+u))^K/(1+u)$。$a_h\le\rho$ 时原点平均的细层和减同模参考点对之半也有此界，取 $j=h$ |
| U4 | [单极软钉常数与格点回路](work/determinant/point.md) | U2–U3、L42、L45、L72、L125、G24、G76 | 以 $a_h$ 为单位，$s=5^{N-h}$。孤立荷细层对角和与 $\sum_{l\le s^2}A_l[m]/l$ 之差至多 $C\lvert m\rvert^{3/2}$，对荷、层及分块原点一致。故前者为 $\Delta_m\log s+b[m]+O(\lvert m\rvert^{3/2})$，面积阶大荷时余项可能与体积同阶 |
| U5 | [完整无质量行列式的几何项](work/determinant/field.md) | U1–U4、L42、L44–L45、L72、G24 | 无限格确定 Coulomb 面，固定中性表 $z_i/L\to x_i$ 互异、$n_i/L^2\to b_i\ne0$，格距和 $1/L$ 任意同时趋零。完整无质量行列式对数减参考点对之半，除以 $L^3$ 后趋于 $\sqrt{4\pi}\alpha[P(V)-\tfrac12\sum_iP(V_i^\circ)]$。$P$ 是线性 Coulomb 场三半次积分的有限部分，此处未对给定散度极小化 |
| U6 | [任意分块原点的孤立单极定标](work/determinant/pin.md) | U2–U4、L44–L45、L72、L125、G76、D9 | 改用指定树规范，$S(m;s,\omega)=\Delta_m\log s+b[m]+\kappa_s\lvert m\rvert^{3/2}+o(\lvert m\rvert^{3/2})$ 对 $s,\omega$ 一致，$\kappa_s$ 有有限极限。点距至少 $cL$、各荷 $O(L^2)$、紧支确定面满足 $\lVert D^*F\rVert_\infty\le C\epsilon^3/L$ 时，$L\to\infty$ 和 $a_h\to0$ 任意联合极限下细层行列式按上述三项逐点相加，误差 $o(L^3)$，无需原点平均 |
| U7 | [有窗积分的逐站对数比较](work/step/density.md) | L73、D23、GG 质量积分公式 | 实作用满足统一强凸、指数 Hessian 尾及零点梯度界。在共同内球把外标签置零后，若梯度差至多 $\delta$，则中心站的对数积分密度差至多 $C\ell^C(\delta+e^{-cR}+e^{-cP^2})$，与总体积无关。允许各站先作固定旋转及局部缩窗 |
| U8 | [面积阶点荷的逐层局部作用](work/step/field.md) | U3、U6、L72–L73、L80、L90、L125、L127、G45 | GG 有界实质量，有限个 $O(L^2)$ 中性点荷，$O(L)$ 盒内紧支，确定面有指定平方反比界且 $\lVert D^*F\rVert_\infty\le C\epsilon^3/L$。正常行作局部扣零，内核用确定联络的标量核，扩大后例外站至多 $CL^3\ell_j^C$。线性项的面系数可取 $\lVert v_j\rVert_\infty\le Ca_j^2/g_j$、$\lVert v_j\rVert_2\le CL^{3/2}$，远尾不另乘荷数 |
| U9 | [带荷辅助积分的一步比较](work/step/charge.md) | U7–U8、L72–L73、L80、L125、D23、G45、G51 | 同 U8，父标量和归一真空曲率在带余量盒内至多 $C\ell_j^p$，$4\le p\le7$，零心子窗半径 $\ell_j^b$，$p<b<8$。辅助积分带荷与无荷的负对数差扣父层作用差及复标量行列式后，绝对误差至多 $CL^3\ell_j^C g_j^{1/2}\le C'L^3g_j^{1/3}$。允许 $L$ 超过 $g_j^{-1}$ 的任意固定幂 |
| U10 | [含任意真空周期的整环面一步](work/step/period.md) | U8–U9、L72、L84、L127、D12、G30、G37、G108 | 棋盘复制的紧支点表，保留三向绕数和谐和面，父层满足 U9 的局部界。采用同一套分块的整环面行列式，U9 的误差上界把 $L^3$ 换为物理总体积 $\mathsf V$，适用于零及非零真空周期和最细层行比较 |
| U11 | [停止层外区真磁通与原局部作用](work/step/terminal.md) | U3、U6–U10、G30、G45、G51、G108、G120、G180、L73、L86、D12、D19、D22–D23 | 近点取孤立 Coulomb 面，内球半径 $\sigma L$ 满足指定下界，真空小场如 U9。含裸 Maxwell 常数的停止层带荷作用分为逐点内球自能、外区真实总面下的原折叠作用及内区作用。$P$ 份复制先 $L\to\infty$ 再 $h\to\infty$，或 $a_h^{-1}=L^{o(1)}$ 且 $h\to\infty$，误差 $o(PL^3)$。参考点对消去内球自能，内区交叉项仍须保留。同模荷内球对齐后若错位至多 $Ca_h$，共用真空数据时可作标量旋转使内区读数差为 $o(L^3)$ |
| U12 | [指定三个整数周期的高层窗口](work/localcost/atom.md) | G180、G108–G109、G44、G50、G99、L74、D22、D39 | 齐次无荷 GG 实质量在紧段，先给定三向周期 $K=k$，$B=k/R^2$。对任意 $M,D>0$ 重选锐窗，充分高 $h$、$N>h$ 及每层充分大容许环面上，$\lvert B\rvert\le D a_h^{-3/2}\ell_h^6$ 时高层成功且终点标量至多 $\ell_h^2$、真粗面偏离均值至多 $C_*\ell_h^{11/2}$ 的条件概率至少 $\exp(-C_M R^3a_h^M)$ |
| U13 | [终点周期积分的磁密度代价](work/localcost/period.md) | U12、G40、G99、G110、G120、D22、D24、D39、D45 | 同 U12，固定充分高 $h$ 后，终点物理边长 $P$ 沿任意 $P/a_h\in\mathbb N$ 趋于无穷，$B=k/P^2$。规定宽窗下的单位体积对数积分至多 $\pi_h-A(t,B)+C_Ma_h^M+o_{P;h}(1)$，对全部 $k$ 一致。U12 密度范围内加宽一单位系数的窄窗有相同绝对精度的下界，共同见证边长可用原窄窗及两倍密度范围 |
| U14 | [大密度 Maxwell 余项及磁源斜率](work/localcost/growth.md) | G110、G99、G139、G67、G57 | 齐次 GG 先热力学再连续，$t\ge t_0$。令 $C=e^2/(4\pi^2)$，$J_t(B)=A(t,B)-\lvert B\rvert^2/(2C)$。有 $0\le J_t(B)\le K(\lvert B\rvert+\lvert B\rvert^{3/2})$，且任意 $H\in\partial_B A(t,B)$ 满足 $\lvert H-B/C\rvert\le K(1+\sqrt{\lvert B\rvert})$。无需可微性或小源三次律 |
| U15 | [大荷局部带权正历史下界](work/failure/lower.md) | U8–U9、G30、G40、G51、G108、L72–L73、L80、L86、L125 | 同 U8，每层取充分大共同容许环面。裸配分比带指定实源，提出确定 Maxwell 自能及细层行列式后，至少为保留终点作用差和源的无荷正边缘积分乘 $\exp(-CL^3g_h^{1/3})$。终点内盒取 $6\le p<7$ 的标量和主面界，允许对终点与保留数据附加任意非负权。读取原带荷真面时另补确定源项 |
| U16 | [复制大荷表的高层真实积分](work/failure/upper.md) | U8、U10–U12、U15、L74、L80、L84、L125、G44、G108–G109、G180、D22、D25 | U10 的整环面复制及 U15 的两类实源，保持三向周期，允许空胞、反射、反号和平移。用整环面平方项及细层行列式作同一减除，真实配分与停止层 $\ell_h^6$ 窗内同一折叠积分比的单位体积对数差至多 $Cg_h^{1/3}$，对胞数一致。单表局部下界仍用 U15 |
| U17 | [保留任意终点权的真空外壁](work/wallfield/wall.md) | U15、G30、G40、G51、G120–G121、D22、D24、D47 | U15 的拉回真空正边缘，先定充分大 $h$ 再送 $L$。边长可比于 $L$ 的盒 $Q$ 外留指定薄带，在盒内小场及贴壁切向小角条件下，任意非负终点权的正边缘积分至少为内部开盒作用积分乘 $\exp[-\pi_h^{N,n}V_Q-C_Ma_h^M L^3-C_hL^2]$。读全部保留变量时另按所给外带概率核积分 |
| U18 | [终点开域的磁密度上界](work/wallfield/open.md)及[有孔开域的保通量拼接](work/wallfield/patch.md) | U13、G110、G120、G123、D22、D39 | 无移除终点折叠作用，固定充分高 $h$ 再送 $L$。有界开域 $D$ 内受限积分的 $L^{-3}$ 对数上极限不超过 $(\pi_h+\eta_h)\lvert D\rvert-\inf_v\int_D A(v)$，下确界取可达的弱 $L^2$ 聚点。若目标场在指定密度界内且有小主面的背景逼近，则每个弱邻域在宽窗下有对应减 $\eta_h$ 的下界，全部实二周期与背景逐一相同 |
| U19 | [远窗棋盘估计与强缓增大偏差](work/failure/tail.md) | L84、L2、L20、G123、G165、S32、P23，单胞上界可用 P25–P26 | P23 的真磁通标度及参考除数。若带荷和无荷复制单胞对共同紧支、$C^2$ 相对紧的实窗族有体积阶上界，且主表零源压强有下界，则上界对任意平移一致。未归一测度及自归一律在强缓增分布拓扑按 $L^3$ 指数紧，可传递已有紧支窗的拉普拉斯公式及大偏差。固定 $T$ 的无荷上界无需小源三次律 |
| U20 | [任意正方偶周期的大荷下界](work/failure/odd.md) | U8、U11、U15、U17、U19、L102、G121、G124 | 用辅助共同周期的壳权保留原始局部真空律。每层先送任意偶周期，真实大点荷积分可从下方用贴壁终点积分估计，同时保留任意有限组原格磁通窗的开集 |
| U21 | [一般磁密度的单点有限部分](work/match/part.md) | U14、G110、G124、S32 的径向场、P24 的球面核 | 固定任意物理质量，扣除各球至半径一的纯径向费用。有限恰对应端部有平方可积修正且外区费用有限。得到带任意实倾斜的好凸泛函、紧支窗对偶及保纯径向端的逼近。不要求小密度幂次 |
| U22 | [缩球后扣除法向数据的费用](work/match/neck.md) | U21、P24 的收缩延拓、P26 | 半径 $\sigma$ 的内球上任意允许余场，扣除给定法向迹的外环极小超额后，外壁自由上界与带同样法向数据的紧支下界都对内场一致趋向 U21。固定半径处的非纯径向损失受严格平方收缩控制 |
| U23 | [球内真空键接到有孔外区](work/match/collar.md) | U3、U11、U18、U21 | 固定停止高度，真空主面有上限。仅给内球弱星极限的序列，对任一保留该内场的有界余场目标，都有圆周背景在任意薄层内侧精确保留原键，外区实现指定弱极限及每个整数周期 |
| U24 | [球内测度和有孔外区的真实接合](work/match/seam.md) | U11、U13、U17–U18、U21–U23、P26 | 固定停止高度后任意联动 $N,L$。贴壁下界与自由外壁上界共用一份未知的单点测度。以薄层重取给有内球的连续极限下界，保留有限窗开事件，对格网原点一致 |
| U25 | [单点大磁荷与去格距的任意联合极限](work/match/pointlaw.md) | U3、U11、U13、U15–U24、P26、G110、G124、L84、D22 | 真实齐次 GG 任意固定物理质量 $t_N\to t$。每层先送任意正方偶周期，格距和 $L\to\infty$ 任意联动。各点一枚整数荷 $n_i/L^2\to b_i\ne0$，位置除以 $L$ 互离，参考为同模反荷对。以 $L^3$ 为速度，未归一配分主项、全部 Schwartz 实倾斜和强缓增分布好大偏差均由 U21 给出。也允许先去格距。无需小源幂律，未给固定荷的对偶 |

## 交接

单流配对、互离多流、含接触的扭转导数与磁局域算符分开记录。M16 给出把 M1 的等号带过格距极限的一项充分条件。规范侧的比较须使用单位电荷联络，区分固定耦合的连续极限与后续红外极限。L27、L30、L33 的格点作用与 D22 的参数族有不同的质量、耦合和正则化。
