# 研究结果与直接依赖

[问题定义](ENTRY.md) · [按主题查阅](README.md) · [未证步骤](HANDOFF.md)

按有向无环图排列。每行依赖栏的编号都指向更早的行，表示从这些前提推出本行。只列关键数学依赖，基础文献和逐式调用见链接正文。旧结果按用途合为输入节点，新推导均待复核。反例和未证命题不作为前提。除非另写，格点模型采用三维最近邻、任意固定有限 $N\ge2$，$m=m_*(\beta)$，$\pi$ 是零场偶周期极限。

## 输入

| 编号 | 可用结论和适用范围 | 依赖 |
| --- | --- | --- |
| A1 | [阈值和分类](input/README.md#哪些温度必须分清)给 $0<\beta_*\le\beta_c$、两端发散、磁化连续。分类只用于平移不变态。XY 已知无重入 | 已有结果 |
| A2 | [任意边界与自由盒](input/README.md#任意临界边界)区分 Goel 的符号条件、面积平均与指定中心，附后续形式化范围。自由盒已有 $N\le4$ 与 $N\ge12$ | 已有结果 |
| A3 | [真实场标记路](../ising-to-o-n/work/continuity/real-wick.md)及[球面配对](../ising-to-o-n/work/continuity/return.md)允许任意实场 | 旧稿 |
| A4 | [零场盒子与正场压强](../ising-to-o-n/work/periodic-threshold/field.md)、[块最大相关](../ising-to-o-n/work/continuity/maximal.md)及[非零动量比较](../ising-to-o-n/work/periodic-threshold/response.md) | A1 |
| A5 | [同号荷与条件圆周](work/disorder/average.md)在 $\mathcal D_N$ 给 $M(h)\gtrsim h^{5/11}$ | A1 |
| A6 | [可和区稳定性](work/anisotropy/matrix.md)、[有限程增键](work/anisotropy/range.md)与[正场复邻域](work/disorder/analytic.md) | A1 |
| A7 | [有序分支](work/thermal/README.md)内的温度微分、[短频带](work/thermal/short.md)、[小场系数](work/thermal/correction.md)与[周期能量](work/thermal/excess.md) | A1，A3 |
| A8 | XY 的[严格幂次](work/xy/endpoint.md)、[电缆](work/xy/cable.md)和[平行键判据](work/fidelity/matching.md)。后者以阈值分开为假设 | A1 |
| A9 | $m=0$ 时[弱场上界](../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md)、[平面交换](work/center/exchange.md)及[自由盒扫描](work/center/sequence.md) | A1，A3 |
| A10 | [半格重采样](work/inequality/half.md)在 $N\ge3$ 保留原记录时可增温 | A1 |
| A11 | [真实场的开路步数](work/disorder/duration.md)与[有限磁化率的温度导数](work/disorder/slope.md) | A1，A3 |
| A12 | [长柱各荷首能量](../ising-to-o-n/work/uniform-phase-diagram/cylinder/coefficient.md)、[周期压强修正](work/thermal/casimir.md)和[整盒首根](../ising-to-o-n/work/phase-diagram/first.md) | A1，A7 |
| A13 | [径向分部](../ising-to-o-n/work/uniform-phase-diagram/arm/radial.md)、[真实场下的中心化压强](../ising-to-o-n/work/walsh/finite/pencil.md)及[混合场供体](../ising-to-o-n/work/xy-threshold/donor.md)用于 XY | 旧稿 |
| A14 | [各向同性的终点幂](work/anisotropy/combine.md)在 $N\ge3$、$m=0$ 时给 $M(h)\lesssim h^{1/d}$，任意 $d>135/7$ | A9 |
| A15 | [临界 XY 逐点下界](../ising-to-o-n/work/xy-cft/axis/strict.md)在 $\beta_\chi$ 给 $G(x)\gtrsim (1+\lvert x\rvert)^{-3/2+\delta}$，由 Ginibre 传至 $\beta_c$，无须先认定两个端点相等 | A8 |
| A16 | [临界 XY 等温线](../ising-to-o-n/work/xy-cft/amplitude/thermal.md)在 $\beta_\chi$ 有 $M(h)\gtrsim h^{1/(3+\eta)}$，$\eta>0$，由 Ginibre 传到 $\beta\ge\beta_\chi$ | A1 |
| A17 | [简单圈与禁配图](work/inequality/polygon.md)给自避路的精确权，[擦圈的主子式](work/inequality/erase.md)给条件于骨架的访问概率 | A3 |
| A18 | [Bethe 比较](work/inequality/bethe.md)、[单球面响应比](work/inequality/ratio.md)及[对称共端点比较](work/inequality/triangle.md)给发散点近邻能量的严格余量 | 旧稿 |
| A19 | [球形模型上界](work/erosion/spherical.md)给零磁化时 $u_N\le1-1/(6g_0)$，[格林值区间](work/erosion/gain.md)给 $0.2526<g_0<0.25275$ | A1 |
| A20 | [大分量能量](../ising-to-o-n/work/phase-diagram/mass.md)与[共同窗口](work/large/beyond.md)给 $\beta_*$ 和全体相界位置，误差 $O(N^{-1/2-\eta})$ | A1，A3 |
| A21 | [九步记忆](work/xy/directed.md#带弦的自避路计数)按当前格路的弦修正后继数 | 旧稿 |
| A22 | [局部虚场零点](work/disorder/local.md)和[连通有限图的单根](../ising-to-o-n/work/phase-diagram/simple.md)给锥方向的导数与同号性 | 旧稿 |
| A23 | [球面的二次因子](work/thermal/vacancy.md)和[锥管内的热作用](../ising-to-o-n/work/continuity/cone-heat.md)给单点分解与高斯积分后的无零性 | 旧稿 |

## 真实格点上的阈值和重入

| 编号 | 结果 | 依赖 |
| --- | --- | --- |
| B1 | [逐频谱导数](work/response/band.md)在有序紧区间上给低频连通谱迹严格随场减小及统一余项 | A6，A7 |
| B2 | [长键点积](work/response/distance.md)在 $r\to\infty$、$hr^2\to0$ 时增量等价于 $(N-1)m^3hr/(8\pi\rho^2)$。最近邻右导数为 $m'/3$ | B1，A7 |
| B3 | [温度积分](work/response/criterion.md)在 $R\asymp P^{-1/3}$ 用同一长键区分两种失败。有限右端强制负部发散，负部有界时阈值差强制正部比值积分为 $O(h^{2/33})$ | A1，A4，A5，B2 |
| B4 | [长管反射](work/contraction/interval.md)在 $N\ge3$、$\beta\in\mathcal D_N$ 给每个大尺度 $R\,G(R e_1) X_{R^{0.9998}}\gtrsim1$，$X$ 为盒内二点和 | A4，A5 |
| B5 | [实场弱层](work/doubling/sheet.md)给三向 $\beta/N\le0.183$ 或两向 $0.253$、竖向 $0.05$ 以下指数混合，可有正交输运 | A3 |
| B6 | [高斯切面](work/doubling/plane.md)把零场周期能量差分解为单面信息与补读另一面的预测增益 | A7 |
| B7 | [仅穿一次的圈](work/doubling/crossing.md)把预测增益夹在绕数方差和真实单圈期望之间 | A3，B5，B6 |
| B8 | [连续片段](work/doubling/trail.md)在各键强度不超过 $0.253N$ 时对圈及开路的偏向片段给指数界，应用于单穿圈 | B5，B7 |
| B9 | [零场压强二阶差](work/pressure/fold.md)在二阶差商有界的发散点给 $S\gtrsim\lvert\Delta\beta\rvert^{-3/4}$，$S$ 为单分量磁化率 | A1，A11 |
| B10 | [分层温度积分](work/pressure/layer.md)给 $S^{-11/8}\log^{-3/16}(2+S)$ 零扩展属于局部 $W^{1,2}$，允许发散集不连通 | A6，B9 |
| B11 | [真实负响应](work/pressure/budget.md)区分有序退去和回到可和区。两种重入都强制某段负部积分至少按小场对数增长 | A1，A5，B3，B9 |
| B12 | [单尺度二阶差](work/pressure/point.md)在 $N\ge5$ 的可和点控制磁化率及二点算子的真实温度导数 | A11，B9，B10，B11 |
| B13 | [带模长的频带](work/rootwave/orbit.md)在有序紧区间将逐频场导数传到二次幂周期盒的固定前列虚根 | A12，B1 |
| B14 | [长键移根](work/rootwave/bond.md)给每条充分长键增强时前列根严格移向零，主项是环面双调和差核 | B1，B13 |
| B15 | [场射线](work/rootwave/window.md)不要求有序，给小动量谱下降和正场相关体积限制 | A5，A6 |
| B16 | [首根尺度](work/rootwave/scale.md)在周期发散点给 $r_L\lesssim(\log(2+L)/L)^{3/2}$，同时无序时可取小量，XY 可去对数 | A1，A12 |
| B17 | [固定长宽比](work/doubling/shape.md)在有序点给二次幂横截面、整数长宽比和无限长柱的压强修正 | A7，A12 |
| B18 | [两面似然](work/doubling/lag.md)以有限横向频率逼近完整似然，分离预测平方与尚无符号的改权协方差 | B6，B17 |
| B19 | [长时间谱与能量](work/doubling/filter.md)在有序点、二次幂宽度给首球谐副本外谱隙 $(2\pi+o(1))/L$ 及面积时间完整低能重数。仍需最近邻导数的单侧界 | A12，B17 |
| B20 | [径向前缀](work/fieldpower/prefix.md)在 $N\ge3$ 的投影图上恢复真实转动，分离前缀后的角磁化导数 | A5 |
| B21 | [两种传输](work/fieldpower/transfer.md)在弱场幂界达到同阶时，要求两个方向的径向导数权集中在不同条件图上 | B20 |
| B22 | [平面净流](work/resample/jump.md)以一个内平面的正跳核精确读取旋转不变测试的真实温度导数，尚缺两种流之差的符号 | A3 |
| B23 | [定量旋转](work/neutrality/rotation.md)在 $m=0$ 的周期极限给全方向 $G(x)-g(\lvert x\rvert_2)=O(R^{-5/2}\log^7 R)$。未对任意态作旋转假设 | A1，A4 |
| B24 | [等增压场带](work/pressure/strip.md)在阈值分开的假设下，固定距离 $R\asymp t^{-1/3}$ 的温度积分比 $B_t(d)/B_t(Y)\le C R^{-9/8}$。保留符号即可，不假设发散集连通 | B3，B9，B11 |
| B25 | [磁化率倒数](work/pressure/level.md)含发散零点在内有局部有限 $4/3$ 次变差，另给单侧导数界 | B9，B10，B12，B24 |
| B26 | [接近最大速度](work/pressure/speed.md)时开迹长度与同侧的零场比热下界相联系 | A11，B11，B25 |
| B27 | [周期增压](work/rootwave/pressure.md)在 $P(h)\gg D/L^2$ 给磁化比收敛，$N\le4$ 取 $D=1$，其余取 $\log^2(2+L)$ | A4，A5，B15 |
| B28 | [相隔两层](work/rootwave/strip.md)在齐次实场给压强绝对误差 $O(L^{-2}\log^2 L)$ | A3，B27 |
| B29 | [次线性根序](work/rootwave/rank.md)在任意 $a=o(V)$ 给 $j_a/(V r_{a,L})\to m$，且 $r_{a,L}\to0$ 当且仅当 $\beta\in\mathcal D_N$ | A9，A12，B16，B27 |
| B30 | [全体虚场驻点](work/rootwave/stationary.md)给首根与真实增压温度导数的共同正权式，驻点处响应仍无符号 | A11，B16 |
| B31 | [全部偶数横宽](work/doubling/even.md)的有序长柱在面积时间上以迹范数收敛到方向热核，给全部固定有限分量数的低能重数 | B17，B18，B19 |
| B32 | [第一荷热响应](work/doubling/pulse.md)在两种层上分离严格正项与模长改权 | B19，B31 |
| B33 | [第一荷速度平方](work/doubling/budget.md)以零场压强曲率和首二荷能量控制 | B32 |
| B34 | [取到弱场幂时的两份径向权](work/fieldpower/shell.md)在 $N\ge3$ 有一侧紧而另一侧逃逸 | B4，B20，B21 |
| B35 | [逃逸权的体积](work/fieldpower/volume.md)使 $o(1/(hM))$ 个任意预选点均只得小量 | B34 |
| B36 | [方格绕数](work/resample/circulation.md)在开迹上保留实际访问的贡献，删去开迹后闭圈变化尚缺符号 | B22 |
| B37 | [整圈转角](work/resample/twist.md)在 $N\ge3$ 正场给一键扭转时方向差的双侧估计 | B22，B36 |
| B38 | [双面投影](work/contraction/projection.md)在 $N\ge3$、$m=0$ 的发散点将壳内预测的主要误差归到振幅导数 | B4，B23 |
| B39 | [增长的长宽比](work/doubling/aspect.md)在有序紧区间控制真空修正和层均值，允许长宽比为宽度的小正幂 | B31 |
| B40 | [两层的亲和度](work/doubling/cap.md)使有序长柱在 $1\le q\le L^{1/2-\delta}$ 上的 $L^2 E_q/[q(q+N-2)]$ 一致以幂次趋于 $1/(2\rho)$ | B31，B32，B33，B39 |
| B41 | [零场整盒模长](work/rootwave/shape.md)在有序紧区间、二次幂边长给磁化模长一阶修正的分布及各阶热导数矩 | A7，A12 |
| B42 | [线性多个根和驻点](work/rootwave/envelope.md)给 B41 同一条件下的相位和振幅，小序号还给热导数 | B30，B41 |
| B43 | [同一场腿桥](work/fieldpower/bridge.md)在弱场幂取到同阶时给相反激活次序及反向费用紧性，前向变化尚无所需控制 | B34，B35 |
| B44 | [擦圈的净流](work/resample/erase.md)在实际自避骨架上给条件协方差和访问上界，度数六、键强至多 $0.253N$ 时保留统一正项 | A17，B22，B36 |
| B45 | [任意边界下冻结振幅](work/resample/mass.md)在发散点给一轴或一平面上另取的自由二点次指数负矩，带两端半径的尖锐范围是 $0<p<3a$（活动维数 $a<N$）。在可和点，平移不变记录有正质量 | A1，A4，A6 |
| B46 | [实稳定四圈](work/contraction/cycle.md)给最优常数 $2$，并控制投影壳的两种导数 | A6，B38 |
| B47 | [固定磁化水平的释放](work/pressure/cross.md)在交换权下控制角增量相对二次谐波的比，趋零的水平间尚缺求和 | B20，B21，B35，B43 |
| B48 | [低荷解析插值](work/doubling/symbol.md)在有序紧区间把首态谱写成球面本征值除以横宽的全纯函数 | B19，B39，B40 |
| B49 | [增长长宽比的压强微分](work/doubling/scale.md)允许任意预先固定的导数阶数，长宽比的上限依阶数调整 | A7，B31，B39 |
| B50 | [低荷的热响应](work/doubling/response.md)使 B40 的估计可沿真实逆温任意固定阶微分 | B32，B40，B48，B49 |
| B51 | [整盒复振幅](work/rootwave/quadrature.md)在有序紧区间及二次幂边长给模长特征函数的固定阶热导数 | A7，B41 |
| B52 | [线性序号处的低频能量](work/rootwave/packet.md)在驻点与根比的热响应中分离 $m^2$ 正项及 $\rho'-m^2$ 余项 | B13，B42，B51 |
| B53 | [一根绕数的方差](work/rootwave/spread.md)给任意偶边长的周期整盒模长反集中与最低非零格频下界 | A12，B16，B41 |
| B54 | [首根与首驻点的缺口](work/rootwave/gap.md)在无序点乘 $L^2$ 均发散，在有序点沿二次幂有确定极限 | B30，B41，B42，B53 |
| B55 | [轴值与盒和的对数乘积](work/response/annulus.md)在 $\mathcal D_N$ 每个大尺度给 $R g(R)X_R\gtrsim\log R$，$N\le4$ 可用 $X_{R^{0.99}}$。一般分量的内环带另用正场 | A4，A5，A8 |
| B56 | [壳内星能的高矩](work/contraction/annulus.md)在隐去一个角平面后利用不同厚环带上同时出现的标记，给后验导数的各阶矩上界 | B38，B46 |
| B57 | [同一路径上的所有子区间](work/fieldpower/interval.md)在弱场幂同阶时迫使远端增量的归一化平方和有对数损失 | B35，B43，B47 |
| B58 | [低荷的固定复圆盘](work/doubling/window.md)把 B50 的逐温度响应推到 $q\le\epsilon\sqrt L$，并估计模长方差与二次差分 | B32，B40，B48–B50 |
| B59 | [零绕数概率](work/rootwave/zerocharge.md)使整盒模长的相对方差及两种缺口在全部偶边长皆至少为 $c_N p_0^4$ | B53，B54 |
| B60 | [化学势增压](work/neutrality/plateau.md)在发散集上满足 $g(\mu)\gtrsim\lvert\mu\rvert^{34/9}$。若 $a=R^3 g(1/R)\le1$，在 $[R,R/a]$ 上相配的实场磁化率同阶 | A4，A5，B15 |
| B61 | [对数积分](work/neutrality/sum.md)给发散集上 $\sum_{j\ge1}[2^{34j/9}g(2^{-j})]^{-9/8}\le C$，定荷能为 $o(\lvert v\rvert^{34/25})$ | B60 |
| B62 | [实场圈层](work/neutrality/slab.md)用两张正荷源表与化学势增压控制横纵二点质量 | B15，B60 |
| B63 | [零场逐向上界](work/neutrality/shoulder.md)在 B60 的低增压区间给 $m=0$ 的二点上界，$N\ge5$ 撤场另有对数项 | A4，B60，B62 |
| B64 | [振幅的两段噪声带](work/contraction/ramp.md)把核心区逐点导数的严格幂延至边缘。带权总和仍缺 | B38，B56 |
| B65 | [振幅似然停场](work/contraction/stopping.md)给 $N\ge3$、发散集上 $m=0$ 时条件圆周的归一盒源二点平方均值至多 $C R^{-11/8}(X_R/R)$，另一端任意远 | A5，B4，B38 |
| B66 | [逐层单轴读数](work/doubling/visible.md)在任意有限连通正耦合截面可见全部保持本轴的群不变激发 | A12 |
| B67 | [反号偶谱](work/doubling/parity.md)中去掉内群不变量的首能为 $E_2$。$2\le N\le4$ 去掉常数即足够 | B19，B66 |
| B68 | [小隙首向量](work/doubling/moment.md)在任意温度有统一 $4+\delta_N$ 矩和首隙温导界，$N\le4$ 矩阶可取任意小于八 | B32，B33，B67 |
| B69 | [区间释放](work/pressure/interval.md)在同阶场腿桥上以 $(1+G_{ij}/M^2)^{-6/5}$ 控制磁化平方导数的加权平方和 | B20，B35，B43，B47 |
| B70 | [双闭区间](work/fieldpower/closed.md)给同阶序列上同时保留两端的反向分母递推，对数下界可删近项及大横向二点项 | B57，B69 |
| B71 | [全区间极大值](work/fieldpower/maximum.md)同时控制磁化太小或二次谐波超过四次幂给定倍数的尾项 | B21，B43，B69，B70 |
| B72 | [条件符号喷洒](work/resample/spray.md)在 $N=2,3$ 给集合连通率的磁窗微分下界，固定原记录 | B45 |
| B73 | [最低格频分布](work/rootwave/motion.md)在 $m=0$ 的有序归一尺度上任意移动有界区间概率趋零，可扣除逐层旋转不变预测 | B16，B53 |
| B74 | [固定序号根比](work/rootwave/pair.md)在有序紧区间全部大偶宽上消掉二次项，以三次项读出 $\rho^{-3}$ 和真实温导 | B31，B42，B49，B51，B52，B54 |
| B75 | [稀疏荷源](work/response/thinning.md)在随机启用整层时将总凹度控制到均匀实场的凹度与同段内纵横差之和 | A5，B15，B62 |
| B76 | [异号分层](work/response/opposite.md)在 $m=0$ 的发散点，若 $a=R^3g(1/R)\le1/2$，则 $G(8Le_1)\lesssim R^{-3}C(R)a^{17/13}\sqrt{\log R}$，$L=\lceil40R\log R\rceil$。全尺度化学势下幂可取任意大于 $64/17$ | A9，B60，B63，B75 |
| B77 | [正场远端的平方根微分](work/response/return.md)多出 $\xi^2/d^2$ 因子。代回异号分层使 B76 中的幂增至 $3/2$ 并付 $\log^3 R$，发散集上 $g(\mu)\gtrsim\lvert\mu\rvert^{11/3}\log^{-10/3}(1/\lvert\mu\rvert)$ | B15，B60，B75，B76 |
| B78 | [正场刚度下界](work/response/scale.md)在 $N\ge3$ 的发散点给 $\rho(h)\gtrsim\sqrt h$。结合一荷柱估计，发散集上任意 $N$ 有 $g(\mu)\gtrsim\lvert\mu\rvert^{10/3}$ | A1，A4，A5，B60 |
| B79 | [共同分隔面](work/contraction/separator.md)在低盒和尺度给条件角图的过面表与同时成立的磁化率限制。尚缺在承载质量的位置恢复无条件体积 | A8，B4，B23，B65 |
| B80 | [有场张量类型](work/doubling/degree.md)对任意有限连通正截面的 $d\ge2$ 根空轴，内部次数至少 $q$ 的谱首能恰为 $E_q$ | B66，B67 |
| B81 | [定荷绕圈](work/doubling/cycle.md)在有序区控制面积时间及荷增长时的绕数分拆和温导。固定 $q\le N$ 可读全分拆 | B31，B40，B58，B80 |
| B82 | [整除事件](work/doubling/twist.md)以一次坐标循环置换读每一圈绕数均被 $N$ 整除。在 $L\log L\ll l\ll L^2$ 给有序渐近及各阶温导 | B40，B48，B58，B81 |
| B83 | [无迹扭转](work/doubling/frame.md)检验不变子空间，实格嵌入反例排除双副本逐边组比较 | B67，B80，B82 |
| B84 | [整桥权重](work/fieldpower/weight.md)在同阶序列对 $m^4$ 增量保留 $(1+G/M^2)^{1/55}$，高代价部分按行范数可删 | B21，B35，B69–B71 |
| B85 | [自适应增量](work/fieldpower/increment.md)以所选 $m^4$ 增量质量的 $4/29$ 次幂控制同一部分二次谐波 | B43，B71，B84 |
| B86 | [整段最后接触](work/pressure/last.md)用另一条角路的最后接触控制一次释放，要求同阶序列在任意小位移集以外仍有质量 | B35，B43，B47，B69–B71 |
| B87 | [保留箭的漂移](work/neutrality/drift.md)以完全横向角流曲率支配净流协方差，正场刚度中剩高频配对 | A5，B15 |
| B88 | [异号荷源的一阶距离矩](work/neutrality/ramp.md)由同序截断与化学势控制，包括不同层段间的项 | B60，B62，B76 |
| B89 | [零磁化端点的支撑面](work/pressure/onset.md)控制所有有序分支上的加权和，给 $N\ge3$ 零磁化点的温度幂及可删去的右端带宽 | A14，B11 |
| B90 | [可和分支](work/pressure/border.md)给磁化率倒数 $8/3$ 次幂除端点距离平方的可积性，付对数幂 $1+\epsilon$ | B10，B25，B26，B89 |
| B91 | [窄频率组](work/pressure/narrow.md)在抽象压强类同时达到平方积分估计的幂和对数边界 | B10，B90 |
| B92 | [振荡压强](work/pressure/oscillation.md)说明有界零场曲率与逐根控制仍允许 $h^{-8/11}$ 级负部积分。未构造格点反例 | B11，B25 |
| B93 | [模长壳](work/rootwave/shell.md)在 $m=0$ 排除相对宽度 $1/L$ 的移动平方模长窗留下正概率 | B53，B74 |
| B94 | [两盒模长接近](work/rootwave/coincidence.md)及特征函数的频带能量有全温度判别极限 | B30，B42，B54，B74，B93 |
| B95 | [固定序号范围的极值](work/rootwave/lobes.md)给首 $L$ 个波瓣的正权平均，极限只读刚度 | B30，B53，B74，B94 |
| B96 | [外半环预测](work/rootwave/hidden.md)允许用外部全部资料预测内段加权磁化，误差下界取真实绕数尺度 | B53，B73 |
| B97 | [两磁窗方向](work/rootwave/direction.md)在球谐次数与 $\sqrt L$ 同阶时区分零磁化与有序，读出刚度 | B17，B31，B51，B53 |
| B98 | [实心球投影](work/rootwave/alignment.md)由两磁窗对齐的有界正权直接计算有序内部的能量增量 | B97 |
| B99 | [跨窗荷与同窗腿](work/rootwave/charge.md)将方向测试换成三份正图，温导只读普通键副本数之差 | B17，B31，B41，B97 |
| B100 | [单开迹](work/rootwave/single.md)用端点时间差分布及其真实温导提取有序区刚度 | B31，B51，B52，B53，B74 |
| B101 | [固定长宽比两层亲和度](work/doubling/affinity.md)在有序点给定首层方向，比较移位与扭转后的对层核，读出零模和全部非零振子 | B17–B19，B31，B39 |
| B102 | [真实周期整除事件](work/doubling/permutation.md)给立方盒的逐圈概率渐近及两个有序温度间的能量积分 | B82，B101 |
| B103 | [宽度倒数尺度的完整谱](work/doubling/oscillator.md)给有序点所有 $LE=O(1)$ 的横动量、内部类型与重数。不变子空间首激发趋 $4\pi/L$，总重数十 | B31，B80，B101 |
| B104 | [双反射过盒](work/neutrality/passage.md)在发散集全尺度给 $g(\mu)\gtrsim\lvert\mu\rvert^3\exp[-C\sqrt{\log(1/\lvert\mu\rvert)}]$。按同一张真实半径表选端点 | A1，A4，B60，B76 |
| B105 | [XY 正场窗口](work/secondaxis/window.md)用截断二阶矩控制零场盒和。在 $\beta\ge\beta_\chi$ 给 $\rho(h)\gtrsim h^\gamma$，$\gamma<1/2$ | A8，A15 |
| B106 | [整段实场](work/secondaxis/plate.md)用所有更小场的截断二阶矩控制磁化率平台，$N\le4$ 只需当前场 | A5，B15，B60，B105 |
| B107 | [面片扭角](work/rootwave/wedge.md)在周期盒给体化学势控制的特征函数估计 | A1，B60 |
| B108 | [绕面交换](work/rootwave/exchange.md)仅用坐标反射，在零磁化点强制五个位移间有显著相对差 | B107 |
| B109 | [两个远点的单开迹](work/rootwave/remote.md)用 $G_L(4n,4n,0)/G_L(n,0,0)$ 一致判别刚度，$n=\lfloor L/64\rfloor$。重入强制边数差的缩放热积分负发散 | B14，B31，B51–B53，B74，B100，B108 |
| B110 | [比热余量](work/pressure/remainder.md)在 $N\ge3$ 从压强曲率扣去零场能量方差，余量仅支于零磁化发散集 | A1，A6，B2，B11，B24，B25 |
| B111 | [等增压线的刚度](work/pressure/stiffness.md)给 $N\ge3$ 发散点逐场的 $\rho^2/(hM)\gtrsim P^{-1/5}$ 和全分量对数平均 | B11，B15，B24，B78，B110 |
| B112 | [局部增压接近与真实短键](work/pressure/window.md)在 $N\ge3$ 以零场磁窗的压强亏额和比热余量控制几乎处处的 $\limsup \lvert d\rvert/\sqrt P$ | A4，B78，B110 |
| B113 | [一份实场位移](work/pressure/fill.md)给 $N\ge3$ 局部增压的亏额上界。小场相关体积有界时 B112 的上极限为零 | A14，B15，B112 |
| B114 | [两块逐点揭示](work/fieldpower/reveal.md)在 $N\ge3$ 将场幂问题归到两种条件响应的乘积，均值估计还不控制乘积 | A5 |
| B115 | [正交高斯观察](work/resample/observe.md)在保留条件均值及协方差时把剩余不确定性压到一条仿射线 | B114 |
| B116 | [输出磁化截断](work/centerstep/output.md)在两块响应比较中删掉大磁化读数，四轴时可同时截去两端 | B21，B85，B114 |
| B117 | [格胞和的高斯逼近](work/contraction/block.md)在低盒和尺度给厚面带精确格胞和与远窗的总变差解耦，另限随振幅选取的有号线性预测 | B4，B65，B79 |
| B118 | [零场棋盘](work/neutrality/tile.md)将单张振幅表上的传荷放进真实反射，得到 $\mathcal D_N$ 全集的 $g(\mu)\gtrsim\lvert\mu\rvert^3/\log^2(1/\lvert\mu\rvert)$ 及 $e(v)\lesssim\lvert v\rvert^{3/2}\log(1/\lvert v\rvert)$ | A1，B60，B104 |
| B119 | [真实半径表上的自由内盒](work/response/screen.md)在零磁化发散点保留普通二点的固定比例。若 $a=R^3g(1/R)$ 小，$R\le d\le cR/\sqrt a$ 时 $P(d)\lesssim C(R)d^{-3}\exp(-c'd/R)$ | A3，B23，B60，B118 |
| B120 | [多对端腿](work/neutrality/release.md)控制条件角图两端接线曲率的指数矩 | B118 |
| B121 | [同一有限柱](work/neutrality/sheet.md)以柱曲率的振幅自由能夹住两个尺度的化学势增压 | B118–B120 |
| B122 | [方向曲率](work/neutrality/direction.md)在 $m=0$ 允许任意外界，长度宽度同时趋无穷时的条件柱曲率固定偏差有体积指数尾，另有纯态下界和方向极限 | A1，B118，B121 |
| B123 | [全部桥同时支配](work/contraction/partition.md)给任意分量的有号源随机分区及两块半径同时减小的耦合 | A3，B79 |
| B124 | [有号实场](work/contraction/tilt.md)以相反场的配分比控制两类场桥相遇的总概率 | A3，B123 |
| B125 | [带背景分区](work/contraction/background.md)对 $N\ge3$ 的正纵场保留横核及指定场腿路径，额外扣量读出二次谐波损失 | A5，B123 |
| B126 | [在原图逐圈去除](work/contraction/clock.md)给全部场腿路径共同的端点函数延拓和二值路径覆盖数比较 | B123，B125 |
| B127 | [小场反号接缝](work/doubling/mirror.md)在 $N\ge3$ 有序紧区间的二次幂立方上作局部比较 | A7，B49 |
| B128 | [接缝频带](work/doubling/section.md)给协变局部磁窗与倾斜矩 | B127 |
| B129 | [接缝压强精度](work/doubling/defect.md)将正场频带传回零场 | B102，B127，B128 |
| B130 | [单轴 FK 无奇绕事件](work/doubling/reflection.md)在 $N\ge3$ 的有序紧区间读出 $\rho^{-1/2}$ 与任意固定阶真温导，限二次幂宽度 | B49，B102，B127–B129 |
| B131 | [冻结开闭的代价](work/doubling/pivotal.md)在有序点至少为 $\sqrt L$ 阶，与振幅重权项必须共同处理 | B101，B102，B129，B130 |
| B132 | [半盒接缝](work/rootwave/parity.md)在首根前以独立 Bernoulli 差表示总荷，首根给公平的一对及奇偶热响应 | A12，B29 |
| B133 | [放大条件场](work/fieldpower/dilate.md)在原路径上控制标记尾及余程响应负矩 | B43 |
| B134 | [两块散度](work/resample/divergence.md)在四轴条件图保留旋转中的交叉误差 | B114 |
| B135 | [高斯观测尺度](work/resample/noise.md)在四轴条件响应中截去两端精度 | B115，B134 |
| B136 | [两圆周的伴随传输](work/fieldpower/adjoint.md)将两组响应写在同一份带标记的长度空间 | B43，B114，B133 |
| B137 | [旋转场的凸序](work/fieldpower/convex.md)在 $N\ge3$ 控制确定非负测试的条件磁化及有号测试的二阶耗散 | B134，B136 |
| B138 | [位移外逃的必要性](work/pressure/escape.md)对 $N\ge3$ 零磁化点，热响应达到平方根阶必须有正场横向位移逃离自然半径 | A14，B11，B25，B112，B113 |
| B139 | [逐场腿相位导数](work/pressure/phase.md)给全分量两组场各自的横核单调性，去掉 B113 误差的对数因子 | A3，B113 |
| B140 | [固定零场表的条件谐波](work/contraction/harmonic.md)在 $N\ge3$ 可按同号腿全部退场，去掉振幅 FKG 条件 | A3，A5，B65，B120 |
| B141 | [真实振幅下的两窗曲率](work/contraction/terminal.md)用 $v=1+X_R/R$ 给 $g(C\log R/R)\gtrsim R^{-8/3}v^{-16/3}\log^2 R$ | B4，B23，B65，B79，B118，B120，B140 |
| B142 | [在全部距离递推](work/contraction/recursion.md)给 $X_R g(1/R)^{3/8}d_R^{5/4}\gtrsim1$，$N=3,4$ 可取 $d_R=1$，$N\ge5$ 取 $1+\log(1+\log v)$。三次量级的上界会给 $X_R\ge R^{9/8-o(1)}$ | B78，B119，B141 |
| B143 | [真质量与压强的温度二阶差](work/neutrality/interval.md)给发散点两侧相邻温度的质量上界，不要求发散集连通 | A1，B104，B118，B119 |
| B144 | [小正场和等增压线](work/pressure/flat.md)上，在横向相关体积 $Q\le q$ 或 $\delta\le q$ 的温度集，$d^2/P$ 积分分别为 $O(q^{2/7})$ 或 $O(q^{1/2})$ | B11，B15，B24，B60，B78，B106，B138 |
| B145 | [磁化趋平](work/pressure/saturation.md)的温度集 $(hM-P)/P\le q$ 给 $d^2/P$ 积分 $O(q\log(2/q))$ | B24，B110，B144 |
| B146 | [穿面角响应](work/pressure/seam.md)在发散点给 $J(h)\gtrsim h$，$N\ge3$ 有 $\rho(h)\lesssim J(h)^{3/2}/h$ | A4，A11，B78，B111，B139 |
| B147 | [局部虚角](work/contraction/lipschitz.md)将有限窗内的实场和任意 Lipschitz 虚角同时送进体压强 | A3，B118 |
| B148 | [实场分割](work/neutrality/divide.md)在 $g(1/R)\le hM$ 时给 $\chi(h)\lesssim X_R$，无需两块格条件 | A4，B60，B118，B147 |
| B149 | [同一距离与变温](work/contraction/threshold.md)去掉 B142 的双对数，$X_R g(1/R)^{3/8}\gtrsim1$，也控制相邻温度的实际质量 | A5，B143，B148 |
| B150 | [两端相对角根](work/contraction/pencil.md)每个双曲角随两端场的对数均为一阶 Lipschitz，留空轴时两个场加权的自组及交叉横核随余弦完全单调 | B139 |
| B151 | [冻结的单轴奇绕数](work/doubling/frozen.md)在有序点的二次幂立方上有宽度 $L^{-1/2}$ 的变温窗口 | B131 |
| B152 | [真实角图上的横向二次矩集中](work/doubling/cone.md)在有限图 $hV\ge1$ 给全部固定阶矩及配对界 | A3 |
| B153 | [小纵场间的冻结比较](work/doubling/sprinkle.md)在有序点的二次幂立方上取 $h=L^{-2}$ 至 $L^{-2+\delta}$，只需冻结耦合差 $L^{-1/2+\epsilon}$ | A7，B152 |
| B154 | [横轴绝对值上的条件符号](work/doubling/distance.md)在有序选向纯态、冻结 $\gamma<\beta$ 时有退火任意幂下降和磁化率界 $C_\epsilon(\beta-\gamma)^{-4-\epsilon}$ | B151–B153 |
| B155 | [相隔区域的振幅事件](work/doubling/record.md)给冻结表的递增事件加小量后的分离估计 | B152–B154 |
| B156 | [冻结横向 Ising](work/doubling/speed.md)在有序纯态中几乎处处有指数质量下界 $c_\epsilon(\beta-\gamma)^{2+\epsilon}$，零质量起点为 $\beta$ | B45，B154，B155 |
| B157 | [冻结横向 XY](work/doubling/radius.md)在 $N\ge3$ 有序纯态中也有该质量下界，冻结表的指数质量与磁化阈值均为 $\beta$ | B45，B152–B156 |
| B158 | [旋转下的带标号矩阵序](work/fieldpower/order.md)允许实测试和第二块同号荷 | B137，B139 |
| B159 | [插入和移走的散度](work/fieldpower/matching.md)使弱场幂饱和时出现通场路的大重叠匹配 | A3，A5，B43 |
| B160 | [共用闭圈的两套真实路径](work/fieldpower/background.md)在给定闭圈后独立抽取时，给场导数亏损以接触上界和对数改进 | B43，B159 |
| B161 | [访问量的弱高斯记录](work/fieldpower/posterior.md)在该幂饱和时强制高占据、低响应的后验位置 | B135，B159，B160 |
| B162 | [双角的 Fisher 信息](work/fieldpower/fisher.md)控制条件能量占用矩阵和加权交叉项 | B134 |
| B163 | [整面差分](work/solid/plane.md)给无序发散点正谱逼近 $rG(re_1)$ 和离散对数梯度的定量分离 | A4，B23 |
| B164 | [弱半径的二值记录](work/fieldpower/binary.md)在弱场幂饱和时迫使径向响应或三次谐波在前缀前后显著变化 | B20，B34，B162 |
| B165 | [实际场路两端的读数](work/fieldpower/contact.md)在同一假设下分离原二次谐波和削弱后的累积量 | B43，B159，B164 |
| B166 | [有序点的多尺度磁窗](work/doubling/tower.md)给横向交矩同时偏小的指数尾 | A4，A7 |
| B167 | [横向短连接](work/doubling/shortcut.md)在冻结记录上由多尺度磁窗和截断得到 | B45，B157，B166 |
| B168 | [横向指数质量的幂上界](work/doubling/ceiling.md)与下界合用，夹住有序纯态中冻结模型逼近抽表温度的质量 | B156，B157，B167 |
| B169 | [任意场腿的相位](work/rootwave/phasefield.md)由反演后的实稳定性给全分量实角下界和虚角上界 | B75，B139 |
| B170 | [同平面联合压强](work/rootwave/ramp.md)由有场横核夹住，在化学势零点的二阶导数为带场刚度 | B169 |
| B171 | [条件角曲率](work/rootwave/fluctuation.md)的方差、指数矩及变温导数受同一场表的角流四阶量控制 | B169 |
| B172 | [有序点的总角流](work/rootwave/gradient.md)在 $h^{-1/2}$ 阶的第四累积量全来自条件曲率的方差，给出系数和剩余项 | A7，B171 |
| B173 | [沿路的整行平方和](work/fieldpower/gradient.md)在真实二值揭示中控制二次谐波的局部损失 | B34，B164，B165 |
| B174 | [被动次数与自环](work/fieldpower/diagonal.md)将任意前缀的剩余表恢复到同一份记录空间 | B164，B173 |
| B175 | [同点两种响应](work/fieldpower/pressure.md)在弱场幂饱和时强制被动行和与主动响应同时大 | B34，B164，B174 |
| B176 | [保留指数权](work/rootwave/beyond.md)先给 $N\ge3$ 有序点超二次增压的 $16/5$ 次下界 | A7，B170 |
| B177 | [一阶涨落修正和切口](work/rootwave/mass.md)给任意有限分量有序点的正场横向指数质量两侧平方根界 | A7，B170 |
| B178 | [横向平面谱的端点原子](work/rootwave/pole.md)在全部温度有一致下界，有序时 $\tau_h\sim\sqrt{mh/\rho}$，继而得到磁化球面上垂直荷的首项 | B170，B177 |
| B179 | [单平面磁化过渡](work/rootwave/tangent.md)在垂直方向的 $t^{1/4}$ 邻域给单荷及磁化的联合凸对偶极限 | B178 |
| B180 | [逐腿平移根谱](work/rootwave/marginal.md)将真实相位对数配分的上下界化为有限阶矩 | B139，B169 |
| B181 | [有序区小偏移展开](work/rootwave/slope.md)给 $h^{-1/2}=R$、偏移至多 $R^{-1-\delta}$ 时任意负幂精度的有限阶截断 | B170，B177，B180 |
| B182 | [全部固定偶阶总角流](work/rootwave/power.md)给联合压强的首个涨落项和 $N\ge3$ 超二次余项的近三次下界 | A7，B172，B176，B181 |
| B183 | [块模长亏损的负矩](work/rootwave/shortage.md)在有序零场给出压强上界所需的坏块估计 | A7，A12 |
| B184 | [逐块实场](work/rootwave/expense.md)给有序区化学势和定荷能量扣除二次项后 $N\ge3$ 的对数指数三，XY 余项为 $O_\epsilon(t^{13/4-\epsilon})$ | B170，B182，B183 |
| B185 | [首次返回](work/inequality/return.md)逐步扣除骨架之前的访问，$\beta_*/N$ 在 $N=3,4,5,6,\ge7,\ge10$ 分别严格超过 $.2151,.2159,.2164,.2169,.2173,.2180$。附[整数证书](work/inequality/return.py) | A17，A18，A21，B44 |
| B186 | [短出口](work/inequality/exit.md)使 B185 的可和侧指数界同时适用任意删点的诱导子图。附[出口计数](work/inequality/exit.py) | B185 |
| B187 | [已访点次数与十六步禁圈](work/response/pair.md)给三分量 $\beta_*>0.651$，从十一分量起 $\beta_*/N>0.2196$，自由长方体亦有一致指数衰减。附[有理界](work/response/pair.py)和[整数检验](work/response/pair.cpp) | A17，B185 |
| B188 | [多荷与实场](work/rootwave/rotor.md)在三分量起给反对称化学势矩阵的联合插值 | B178，B179 |
| B189 | [磁化球面边缘](work/rootwave/corner.md)给多荷与接近磁化球面的磁矩同时变化的能量极限 | A7，B178，B179，B188 |
| B190 | [真实横向层和](work/rootwave/diffusion.md)给有质量点横向位移的高斯型和指数型尾 | B178 |
| B191 | [横向质量的增量](work/rootwave/holder.md)由层和给出含对数的连续模 | B178，B190 |
| B192 | [越过相关长度](work/rootwave/propagation.md)给有序分支内小实场长层距的横向点值极限 | A7，B177，B178，B190 |
| B193 | [横向配对路](work/rootwave/variation.md)给真实正场的两参数导数及质量的局部 Lipschitz 界 | B178，B191 |
| B194 | [质量的精确场速度](work/rootwave/speed.md)给 $\log\tanh(\tau/4)$ 对 $\log h$ 的 Lipschitz 常数一，零场可和区内对逆温局部 Lipschitz | A5，A6，B178，B190，B191 |
| B195 | [扩散子列](work/rootwave/mixture.md)在有质量处对数密度一的层距给每方向高斯混合极限与格轴方差支撑 | B178，B190，B192 |
| B196 | [刚越过质量](work/rootwave/expense-edge.md)在 $\lambda=\min(\tau,1)$ 给 $g_H(\tau+d)\gtrsim d^2(\lambda+d)/\log^2(8/(\lambda+d))$，固定有质量点小距离时可去对数 | B118，B178，B190 |
| B197 | [XY 首抵碰撞](work/rootwave/landing.md)给有界密度上定荷能量中点差下界 $c\delta\exp(-C/\sqrt\delta)$ 及化学势压强导数模 | B196，原单元同层接回 |
| B198 | [被动行和](work/fieldpower/excess.md)的矩与原幂饱和时的两端集中 | B69，B174，B175 |
| B199 | [被动次数逆向鞅](work/fieldpower/reverse.md)给相对熵耗散式 | B174，B175，B198 |
| B200 | [逐轴记数](work/fieldpower/wick.md)给被动块两种传输式 | B174，B175，B198 |
| B201 | [实场传输](work/fieldpower/dual.md)给非零被动场的归一系数平方下界 | B174，B175，B199，B200 |
| B202 | [给定半径](work/fieldpower/radius.md)的被动权与高热响应事件 | B114，B174，B175，B199–B201 |
| B203 | [给定配对重采](work/fieldpower/refresh.md)对高响应位置控制重抽后仍保留大值的概率 | A5，B137，B175，B202 |
| B204 | [两条跨线](work/fieldpower/strand.md)控制两角谐波交叉导数，四分量起适用 | B43，B69，B134，B136，B162，B175 |
| B205 | [多份活动配对](work/fieldpower/duplicate.md)的后验曲率控制平方磁化的条件方差 | B162，B175，B202，B203 |
| B206 | [大自环](work/fieldpower/precision.md)把被动次数表的精度延至 $u^{-2+\epsilon}$ | A5，B69，B164，B174，B175，B201，B202 |
| B207 | [二阶时间式](work/fieldpower/clock.md)给普通半度数协方差在确定方向上的对数幂界 | B162，B202，B206 |
| B208 | [方向尾界](work/fieldpower/direction.md)加强 B207 的确定向量控制 | B207 |
| B209 | [迟时大方差](work/fieldpower/late.md)在被动权高值熵小时强制大次数方差方向 | B201，B202，B206，B207 |
| B210 | [四条短绕路](work/fieldpower/detour.md)压低单点引起的迟时大跳 | A5，B34，B47，B69，B159，B174，B198，B202，B206，B207 |
| B211 | [普通次数表的大方向](work/fieldpower/quotient.md)在 B209 条件下可删任意 $o(t)$ 个位置 | B207–B210 |
| B212 | [候选方向族](work/fieldpower/family.md)排除用预定的小族逼近 B211 所需的方向 | B208，B210，B211 |
| B213 | [有质量球形上界](work/doubling/mass.md)在 $\chi\in(1,\infty)$ 比较全部正热时间的谱平均。等号决定整个谱 | A19 |
| B214 | [访问与两份正响应](work/doubling/share.md)在 $2\le N\le4$ 按开迹的不同点求和给真实热导数，星伸缩使命中概率不减 | A19，B36，B72 |
| B215 | [任意弱化的最近邻键](work/response/pairbond.md)在 $N\ge3,\ 0\le J_e\le0.21701N$ 给自避骨架加权指数尾，B187 也扩至任意诱导子图。附[有理数检验](work/response/pairbond.py) | A17，A18，B185–B187 |
| B216 | [串并图单键配准](work/response/pairising.md)给球谐递减锥的点乘封闭和 Ising 比较 | A18 |
| B217 | [半格的符号比较](work/doubling/bath.md)给 $N\ge3$ 顶点覆盖以外不读时的单键及二步键双侧估计。[两个相邻未读点](work/doubling/dimer.md)已可破坏三分量的逐配置超模性，附[有理验证](work/doubling/dimer.py) | A10 |
| B218 | [开迹前缀的热响应](work/doubling/depletion.md)在 $N\ge3$ 把真实导数写成沿开迹的剩余半径函数与闭迹基准之差 | A17，B214 |
| B219 | [局部耗时取根](work/doubling/determinant.md)在固定有序点给出至多 $N-1$ 个位置上的两律共同极限 | A1，A17，B218 |
| B220 | [第三轴的正卷积补偿](work/doubling/compensate.md)使开、闭取根的前后耗时及边通过数在任意固定窗口有相同的共同子列极限，适用 $N\ge3$ 有序点 | A1，A17，B36，B218，B219 |
| B221 | [有序开迹的整条时间与步数](work/doubling/profile.md)在 $N\ge3$ 给共同的 Beta 比例和所有前缀对预定权的均匀化 | A1，A17，B218，B220 |
| B222 | [顺次指定方向](work/fieldpower/predict.md)允许按已读总次数选择点及该点的系数函数 | B208，B211，B212 |
| B223 | [低精度辅助记录](work/fieldpower/preview.md)允许先看全图另一份独立计数再顺次决定 | B211，B222 |
| B224 | [在每键插两个高斯点](work/fieldpower/subdivide.md)使给定辅助记录后的半径得分在同一色格正交，可测试重抽磁化 | B175，B203，B206 |
| B225 | [球谐判据](work/fieldpower/criterion.md)用两重截断给压力估计。被动图二次球谐若有 $p<8/3$ 的比较则弱场幂严格提升 | B203，B224 |
| B226 | [球面热核边](work/fieldpower/cable.md)给端点沿边移动时的一阶关系和驻点方程 | A18，B225 |
| B227 | [分场的共同角表示](work/fieldpower/phase.md)用正极点和二元行列式同时读高次谐波，并给热核边的跨臂约束 | A3，A18，B226 |
| B228 | [球面热核边上的一维比较](work/fieldpower/arm.md)将两次谐波与一次谐波幂的比值最小点推到分支 | B225–B227 |
| B229 | [相邻荷比](work/fieldpower/slope.md)在 $d\ge4$ 将所需幂降至 $2d(d-2)/[(d-1)(d-3)]$。$d\ge9$ 时小于 $8/3$，仍缺分支比较 | B226–B228 |
| B230 | [根点同号荷的入射计数](work/doubling/charge.md)扣去荷数后逐阶不增，给出实场中取向差的最近邻系数 $3\beta\le\lambda\le1+3\beta$ | A3，B221 |
| B231 | [热核边的分支条件](work/fieldpower/network.md)将谐波幂比较归到度量图上的正上解 | B224，B226，B228，B229 |
| B232 | [固定终点的净流](work/fieldpower/current.md)在 $N\ge3$ 任意有向边上以其起点出发的流为上界，并保留钉点的横向余项 | A3 |
| B233 | [同时重抽全部内角](work/rootwave/refresh.md)给真实变温的正增益和仅依赖射影自旋的余项 | A7 |
| B234 | [仅以分组长度的相对熵](work/rootwave/price.md)支付两温之间的磁化大偏差下界，扣除了严格二次项 | A1，B233 |
| B235 | [逐表实场增益](work/rootwave/radius.md)允许直接测弱场压强，仍缺长度表变律项 | A5，B233 |
| B236 | [改变分量数的开迹](work/doubling/dimension.md)按分量数的连续参数读出热响应，投影时可扣全部单点检验 | A17，B218 |
| B237 | [实场与化学势的余项](work/rootwave/dyad.md)由无场的 $q$ 次幂给联合估计。有序紧区间的 XY 在同阶窗有 $h^{3/2}$ 的系数 | A7，B170，B182，B184 |
| B238 | [单槽删除](work/doubling/vacancy.md)用一根辅助轴给全分量的两份正谱、实际变温式及每枚根的二阶矩阵界 | A22，A23 |
| B239 | [两种跳率](work/doubling/jump.md)把辅助对角变化读作有符号 Bessel 根上的对称链，允许本点方差降到零 | B238 |
| B240 | [虚场零点处的连通窗](work/doubling/pin.md)用单点虚场导数控制整个窗口的复密度，代价至多按点数指数增长 | A22 |
| B241 | [球内表示](work/doubling/dirichlet.md)用 Dirichlet 本征函数实现删槽，给出半度数正核和所有有界虚根上的可和逐槽留数尾 | B238–B240 |
| B242 | [多枚同址标签](work/doubling/exclusion.md)随对角方差按两类粒子排斥过程演化，给首根同号与异号的差商公式 | B238，B239 |
| B243 | [空槽与两荷的联合齐次化](work/doubling/chart.md)在实场控制空槽波动，在首根给删槽的切向矩阵 | B238，B239，B242 |
| B244 | [两个独立端窗](work/doubling/twin.md)给任意非负两窗、有符号第三窗的同号四点亏损及改键协方差联合矩阵下界 | A23，B238，B243 |
| B245 | [首根展宽](work/doubling/spread.md)给同号二阶的同点与邻点可比及大读数时的严格差 | B239–B242 |
| B246 | [任意固定阶](work/doubling/ladder.md)允许在首根附近添点或移动同号标签，真实三荷比至少为场磁化率的 $4/9$ 次幂乘常数 | A5，A11，B238–B242，B245 |
| B247 | [同号比值的谱间隙](work/doubling/rank.md)使小比值在一段增长格路上仍强制亏损，给三维正场任意相邻三阶球谐矩之比的下界 | B246 |
| B248 | [去掉根点列的双窗矩阵](work/dilation/compass.md)给真实磁化率倒数的负导数一个正中心和全盒四次亏损控制的误差项 | A18，B230，B244 |
| B249 | [倾斜时间轴的偶次系数](work/fieldpower/coefficient.md)在 $N\ge3$ 同向实场按恰好 $k$ 条跨线保留真实的横向 $k$ 荷矩 | A5，B69 |
| B250 | [抽掉所有场路](work/fieldpower/through.md)给条件圆周完全跨线部分的下界，单处磁化导数可保留至少一条实际跨线 | B47，B69，B204 中的圆周计算 |
| B251 | [场腿桥的双端高水平](work/fieldpower/scale.md)在 $5/11$ 幂达到同阶时迫使正比例压强尺度位移上真实横向二、三荷各与一次项相应幂同阶，$N=3,4$ 传至零场 | B21，B24，B34，B35，B43，B57，B69，B71，B84，B206，B249，B250 |
| B252 | [固定荷数的行列式](work/inequality/frame.md)、[降一阶](work/inequality/compress.md)及[关联矩阵](work/inequality/incidence.md)提供磁重权的端点表 | 既有推导 |
| B253 | [抽两次端点](work/dilation/collision.md)将实际温导数写成两种同址率的差和正项，三维周期 $N\ge3$ | B230，B244，B248，B252 |
| B254 | [压缩前后的行](work/dilation/shadow.md)控制秩二端点表到共同一阶表的平方 Hellinger 距离，任意 $N\ge3$ 可取二次测试 | B252，B253 |
| B255 | [加一行](work/dilation/row.md)给 $N\ge3$ 磁重权点积的正比式，允许先投影到三、四、六维 | B252–B254 |
| B256 | [删一处全部行](work/dilation/minor.md)同时表示零阶和一阶真温导数中的余项，投影有满行秩时有逐样本总量收缩 | B230，B252，B253，B255 |
| B257 | [两个读点的一维核](work/dilation/basin.md)把磁重权二点的一项精确写成零阶样本的可达集外总磁化率 | B253，B255，B256，已有可达性 |
| B258 | [秩二项的真实配对](work/dilation/access.md)把正项还原为两迹的有向可达，连同外图项可去掉辅助箭头，保留普通闭圈 | B252，B253，B255，B257 |
| B259 | [不交自避路的联合权](work/dilation/avoid.md)精确分解真实磁化率导数，第一条路仅一条边时一般图仍能违反逐对乘积上界 | A17，B253，B258 |
| B260 | [擦圈路与避开它的圈](work/dilation/retain.md)给真实温导数的总长式，逐真键的擦除率一致离零 | A17，B230，B236，B258，B259 |
| B261 | [避开点集的二点阵](work/dilation/schur.md)是降半径图的正混合，三维周期可按正谱方向数估计避开总长 | A17，B230，B259，B260 |
| B262 | [一般图的正方向数障碍](work/dilation/spectrum.md)在圆周已有固定点集大小而正方向数无界，未排除正部迹界 | B259，B261 |

## 改动模型和条件记录

| 编号 | 结果 | 依赖 |
| --- | --- | --- |
| C1 | [稀疏活动点](work/contraction/mask.md)在周期发散点增加各向同性有限程键，密度乘行和达到 $C R^{-9/8}$ 即有序 | A5，A6 |
| C2 | [逐块完美匹配](work/contraction/permutation.md)将每活动点新增度压至六，得到某个固定匹配表的空间平均有序。未控制指定环境 | C1，A6 |
| C3 | [有限标签](work/resample/label.md)给 $N\ge3$ 的条件圆周耦合增益 | A10 |
| C4 | [标签分离](work/resample/separation.md)给重入或发散后恢复可和所必需的跨温度指数分离 | A1，C3 |
| C5 | [逐角分配](work/resample/toss.md)使字母表不依赖温差，给固定表及递增表的真温度导数 | C3 |
| C6 | [同温记录](work/resample/source.md)恢复平面二点、磁化及 $m=0$ 时的磁化率。温度改变后仍有记录改权费用 | A1，C4，C5 |
| C7 | [得分微降](work/resample/drop.md)放宽 C6 的整表比较，允许各点按温差小幅下降 | C5，C6 |
| C8 | [稀疏钉扎](work/resample/pin.md)在 $N=2,3$ 将真场磁化下界传给固定半径下的符号喷洒，得到簇大小的发散矩 | A5，B45，B72 |
| C9 | [多起点同时转动](work/resample/merge.md)在 $N=2,3$ 把线性项的误差交给丢失代表的并簇 | B72 |
| C10 | [喷洒造成的增量](work/resample/increase.md)保留非负外场，并可逐点扣除喷洒前的齐向磁化 | B72 |
| C11 | [实际二度点集](work/resample/branch.md)上正交路径的退火指数估计，含看过第一色边再选子图，范围 $2\le N\le10,\ \beta\le0.253N$。附[整数检验](work/resample/branch.py) | A3 |
| C12 | [非孤立点的诱导图](work/resample/leaf.md)上正交符号退火指数混合，限 XY、$\beta\le0.468$。附[整数检验](work/resample/leaf.py) | C11 |
| C13 | [半格危险率](work/resample/hazard.md)在三分量把隐藏单轴的全部阈值化为两个标量 | A10 |
| C14 | [单轴方差](work/resample/moment.md)在垂直场单点先验中由支撑与方差的增长控制任意图非负实场全部单项矩 | C13 |
| C15 | [一色格重抽](work/resample/variance.md)给全分量单项矩的充分条件，允许不同半表 | A10，C13，C14 |
| C16 | [两轴方差](work/resample/disk.md)以支撑和方差控制垂直场下的全体复单项矩，适用于任意 $N\ge3$ | A10，C14，C15 |
| C17 | [二步与四步环](work/resample/debit.md)在三分量候选温区支付全部短圈的逐次插入损失，尚余长圈、配分及插入率的协方差 | A19，C14 |
| C18 | [两轴升维](work/resample/lift.md)给局部实维数改变的支撑及方差比较，并容许按热导数强度叠加访问 | C14，C16，C17 |
| C19 | [实际增压的温度导数](work/doubling/balance.md)分为已抵消取向的标量项与环境项，前者在系数门槛内有下界 | A18，A19，B230，C17 |
| C20 | [横向自环](work/doubling/self.md)使标量项的系数门槛覆盖任意固定分量和正紧温区 | B230，C14，C19 |
| C21 | [逐点读有限个位](work/doubling/bit.md)在 $n>3\beta-N/2$ 时也保留严格标量增益，并给逐次揭示的环境差。未给环境差下界 | C19，C20 |
| C22 | [全部递减测试](work/doubling/drift.md)在自环强度趋于无穷时给出必要系数上界，与三、四分量的候选重入温区冲突 | A19，B221，B230，C19，C20 |
| C23 | [真实场密度比](work/doubling/likelihood.md)加权的梯度分子在全部平方振幅中联合绝对单调，排除梯度在单点极小振幅集中 | C19，C22 的测试动机 |

## XY 的实心盒与多分量开路

| 编号 | 结果 | 依赖 |
| --- | --- | --- |
| D1 | [部分电缆](work/solid/cable.md)用热响应控制弱键上全部或部分半径路径的双向相对熵 | A8 |
| D2 | [重抽根闭迹](work/solid/renewal.md)给删点后盒和及每点受损概率控制 | A8 |
| D3 | [联合降键](work/solid/contrast.md)在假设阈值差下，在同一图上实现大负曲率及全盒小热响应 | D1，D2，A8 |
| D4 | [均匀薄层](work/solid/layer.md)在两种键强的实心盒内实现同类矛盾所需配置，原二点相对损失至多 $R^{-1+o(1)}$ | D1，D3，A8 |
| D5 | [空边报告](work/solid/vacancy.md)在小固定报告率下给任意报告条件的 Ginibre 比较、真空格条件及稀疏匹配影响界 | D3，D4 |
| D6 | [全层报告](work/solid/report.md)对真空和有源似然比给伸缩指数例外界，允许自适应揭示 | D4，D5 |
| D7 | [自由链分组](work/response/color.md)在 XY 两端点间按盒内二点和乘对数分配匹配，保留至大部分终点的自由二点 | A8 |
| D8 | [键长记录下尾](work/response/radius.md)由多终点 Gram 及真实背景下的压强控制后验磁化，传给比热 | A8，A13，D7 |
| D9 | [同温小场上界](work/response/planar.md)在 XY 的 $\beta_c$ 给 $M(h)\lesssim h^{1/23+\epsilon}$，某个 $\epsilon>0$ | A8，A13，D8 |
| D10 | [独立删键](work/solid/island.md)使稀少删键后无限簇内两点负矩受稍低逆温度的完整格点控制，$t>\beta_\chi$ 时逐根淬火发散 | A8 |
| D11 | [连通删键簇](work/solid/clock.md)给角时间条件二点的小正阶平均比较 | D10 |
| D12 | [固定角时间](work/solid/axis.md)允许与高保留率独立删键图耦合，在其无限簇上控制小负矩。去掉指标一般无负矩 | D10，D11 |
| D13 | [角时间高矩](work/solid/moment.md)在假设温带的内紧区间以稍高逆温的同位移二点控制 | A8 |
| D14 | [淬火二点的对数](work/solid/bubble.md)有三次幂下尾界，每个固定根的平方泡图发散 | D12，D13 |
| D15 | [整面振幅](work/solid/relay.md)在两端点间给条件下的移根与二点下界，允许读任意平面子集 | A8 |
| D16 | [保留三步绕路](work/response/detour.md)对任意 $s<\beta$ 以 $C/((\beta-s) M_s(h)^2)$ 控制真实格点的比热，$\beta>\beta_\chi$ 时可改进 $h^{-2/3}$ | A13，D8，D10 |
| D17 | [按后验二荷截断](work/response/cut.md)将 XY 在 $\beta_c$ 的弱场上界幂提高到 $3/61+\epsilon$，若两阈值分开则可取 $3/49+\epsilon$ | A15，D7，D8，D9，D16 |
| D18 | [任意有限平面片](work/solid/patch.md)上两轴单臂振幅律与真空两两相对熵至多随片点数对数增长 | D15 |
| D19 | [端点小盒以外的时间](work/solid/exterior.md)在假设温带几乎处处给两点密度下尾和上尾，允许自适应读取 | A8，D12，D13 |
| D20 | [任意角时间子表](work/solid/arm.md)在同一假设下局部化单、双端密度，误差一致于端距 | A8，D19 |
| D21 | [角时间的同温度负矩](work/solid/reverse.md)在假设温带几乎处处给无穷分支上的一致界，移去指标时负对数有三次尾，双向熵有限 | D10，D14，D20 |
| D22 | [点对平均](work/solid/average.md)允许预定几何及小幂端点密度，给完整角时间后的偏差尾界 | A8，D19 |
| D23 | [独立删点掩盖](work/solid/mask.md)在假设温带内几乎每个温度的正上密度尺度给实心盒下尾和掩盖后根闭迹的远处预测下界 | A8，D2，D3 |
| D24 | [共同块配对](work/solid/block.md)对退火半径表上偏置相反的两色给跨块二点的指数比较，并量化表律偏向端点的损失 | A8 |
| D25 | [共用汇点的物理双流](work/solid/junction.md)在假设温带中几乎处处，即使读全有向并表，中心少量颜色与整体交换后的总变差仍有幂次小量 | A8，D2 |
| D26 | [盒外有向路](work/solid/bypass.md)给两流在汇点附近多项式半径以外仍能换色的高概率保证 | A8，D25 |
| D27 | [逐箭头抽读](work/solid/thinning.md)在整个中盒用 $R^{-3/2}$ 抽读率，平均总变差至多 $R^{-3/4+o(1)}$ | D2，D25 |
| D28 | [平方可和改键](work/solid/slope.md)在 XY 假设开温带几乎每点给有号改键后的逐边热响应及其梯度的统一上界 | D4，D20，D25，D27 |
| D29 | [三点比例](work/solid/triangle.md)用空间旋转和轴值对数凸提高逐边费用的距离幂。初始三点估计适用任意固定 $N$ 的零磁化发散点 | B23，D19，D20，D22，D28 |
| D30 | [容许多项式增长的削弱](work/solid/tail.md)在同一开温带用每个二进壳的 $\ell^q$ 预算控制远处非均匀削弱 | D19，D28，D29 |
| D31 | [两个多重偶极](work/solid/mirror.md)按交叉轨迹数比较有号误差和跨接概率 | A8，D4 |
| D32 | [固定整荷的倍荷下界](work/solid/harmonic.md)在假设开温带几乎处处给同温度的上下指数 $a_{2m}\le4a_m-2$ | D31 |
| D33 | [三点的真格差](work/solid/visit.md)给一访与热响应的乘积下界，允许两端相距一格 | B163，D25，D28 |
| D34 | [读出有向箭头的鞅](work/solid/read.md)在稀疏匹配允许略过少数边后控制逐步似然 | A8，D4 |
| D35 | [按指定分散权](work/solid/weight.md)在双流和按流平方改权样本下保留高概率界，未控制改权后的新似然 | D34 |
| D36 | [一枚场腿的两种角响应](work/secondaxis/arm.md)在假设开温带几乎处处给一访下界和固定模板的撤场误差 | A8，A15，A16 |
| D37 | [反向单臂定量分离](work/secondaxis/reverse.md)对增长的一荷模板保留 $R^{-3/4-\delta/2}$ 乘对数的误差 | A15，D36 |
| D38 | [给定远访的一次计数](work/secondaxis/profile.md)控制离开受访点附近的全部无向边重数线性投影 | D36，D37 |
| D39 | [相同删星率下的额外损失](work/secondaxis/test.md)去掉线性投影后仍须由非线性余项支付 | D38 |
| D40 | [物理有向流](work/solid/history.md)在任意历史后继续读取的双向矩，以未读取的确定子图控制 | D15，D34，D35 |
| D41 | [整批读取](work/solid/batch.md)按受检端点与该批位置之间的读前荷矩估计损失 | D35，D40 |
| D42 | [多个略过位置](work/solid/cluster.md)的同时偏差在稀疏匹配上有超多项式尾，窗内保留多对数个例外 | D34，D35，D40 |
| D43 | [分层弱键](work/solid/stack.md)允许固定的大匹配间距而负混合导数比至少为对数阶 | A8，D3 |
| D44 | [相邻辅助端点](work/solid/anchor.md)以同时移动多对荷的指数尾控制多条略过键 | D35，D40–D43 |
| D45 | [单个子层调温](work/solid/onset.md)在假设开温带的每个温度使匹配上的负混合导数比超过任意常数倍对数，点积下界改为固定逆幂 | A8，D43 |
| D46 | [任意图的移荷比](work/solid/ratio.md)按到访二矩得带权平方和，在层状图上允许用很小的真实点积归一 | A8，D34 |
| D47 | [平滑双端](work/solid/smooth.md)使超对数的负导数和逐步似然估计在同一组三强度图上成立，仍有略过的键 | D34，D35，D45，D46 |
| D48 | [稀疏耦合改动](work/solid/modulus.md)比较确定性弱扰动与真实独立无序 | A8，D45，D46 |
| D49 | [横移避开删键](work/solid/translate.md)在避开一批删键后恢复原端点 | D40，D44–D48 |
| D50 | [加宽横窗](work/solid/width.md)使改权样本能读到预定的大负响应 | A8，D35，D41，D45，D49 |
| D51 | [整个局部窗](work/solid/complete.md)可同时用两份普通源或一份双荷源读取，允许同一随机横移 | A8，D5，D41，D45，D47，D50 |
| D52 | [无向表的定向交换](work/solid/global.md)将 D51 的似然界推广到全图 | D51 |
| D53 | [同时移动源和接收键](work/solid/marked.md)使改权律在整表上集中 | A8，D45，D51，D52 |
| D54 | [两列方向](work/neutrality/euler.md)按合计无向表计算条件协方差及负调温项 | D45，D52 |
| D55 | [真空闭迹](work/neutrality/mixing.md)控制两组定向的条件全变差，已披露不对称强度的箭头仍允许使用 | D5，D45，D54 |
| D56 | [两温度的 Hermite 次数](work/neutrality/hermite.md)给奇态与真空的梯度能量差 | D45，D54，D55 |
| D57 | [奇重切面的二叉分割](work/solid/odd.md)给整张弱面的对数响应下界 | A8，D54 |
| D58 | [随机切面检验](work/solid/contour.md)使假设温带迫出两轮廓同键的相位放大 | A8，D35，D45，D57 |
| D59 | [弯折切面](work/solid/contact.md)在共同穿边处给严格高于二次的逆幂接触费用小参数指数矩 | D58 |
| D60 | [偶数条轮廓](work/solid/real.md)将必要放大归到沿路径的真空配分比，允许整组实乘数一起移动 | A8，D45，D54，D58，D59 |
| D61 | [双挫折方格](work/secondaxis/chiral.md)排除一般图的有符号单边四腿上界 | D58 |
| D62 | [差向开迹](work/neutrality/crossing.md)给任意相位下的两偶极协方差界及访问估计，余项为削弱后的相位代价 | A8，D5，D54，D58 |
| D63 | [弯折线真空费用](work/secondaxis/price.md)给线长上界和局部替换、沿线平均 | A8，D57，D59，D60 |
| D64 | [连续削弱报告](work/secondaxis/probe.md)给任意背景的嵌套耦合和远段全变差估计 | A8，D5，D62，D63 |
| D65 | [低斜率前缀重合](work/secondaxis/coincidence.md)在真实三维自由盒给 D58、D60 的指数放大，D59 的接触矩单独不足 | D58–D60 |
| D66 | [单轴奇偶](work/solid/orthogonal.md)在给定无色次数后保留双荷单键响应的非负号 | A8，D5，D45 |
| D67 | [整张反号表](work/response/cover.md)给真空、单荷与双荷的条件配对公式，以及正交两表和同时奇绕的比较 | B72，D60，D66 |
| D68 | [两种荷的比例](work/solid/hinge.md)翻一键的损失受前后两张表各自的整键热响应控制 | D45，D51，D67 |
| D69 | [连续权基态反例](work/response/ground.md)在三维实心盒实现规范协变、整割变号及有界逐表总变化 | D67 |
| D70 | [稀疏反射的反向预算](work/resample/cube.md)在单反号背景给出双荷总敏感度下幂。单荷从全正表出发已读出普通开迹的访问数 | A8，D45，D51，D66–D69 |
| D71 | [单键反射](work/solid/meeting.md)在普通背景下等价检验同一份流中所有源迹都到达此处 | A8，D45，D68 |
| D72 | [两块不交奇方格](work/solid/routing.md)使反向键费用可用原键热响应的任意略低于一次幂支付 | D45，D68，D70，D71 |
| D73 | [固定大小的一组反射](work/solid/packet.md)把相遇比较推广到固定局部支撑 | D66，D71，D72 |
| D74 | [斜率不受盒宽限制](work/solid/rough.md)的随机切面与次序 | D59，D60 |
| D75 | [沿随机线小幅削弱](work/solid/tube.md)给保持正号的平均损失界 | A8，D5，D59，D60，D71，D74 |
| D76 | [Koch 曲线](work/solid/snow.md)在翻动同一真键的条件下给全尺度接触的指数矩 | A8，D59，D60，D65 |
| D77 | [稀疏真反射组](work/solid/seed.md)在原一荷行和小时可同时放入多组，并给带反射图的导数上界 | A8，D29，D67，D68，D72，D73，D76 |
| D78 | [厚方环奇通量](work/secondaxis/annulus.md)从 $\beta_\chi$ 起在同一批正下密度尺度上有统一正概率 | A8，D5，D26 |
| D79 | [共同子图的符号](work/secondaxis/common.md)把实乘数检验的下界从共同圈推广到共同子图 | D58，D60，D65，D78 |
| D80 | [线性长轮廓](work/secondaxis/length.md)在相应几何条件下必使实乘数检验指数增长 | D59，D60，D74，D78，D79 |
| D81 | [接近一维的双向 Hölder 曲线](work/secondaxis/granular.md)在固定距离常数后仍有同一障碍 | D76，D78–D80 |
| D82 | [成组翻转](work/neutrality/jump.md)用无源概率表刻画多键同时反号的响应 | D54，D57，D60，D62，D63，D78，D79 |
| D83 | [绕孔电流](work/secondaxis/circulation.md)在假设温带内给净流记录的承载约束 | A8，D54，D78 |
| D84 | [两温度的实际绕孔圈](work/secondaxis/conceal.md)要求同一记录下有指数多个低重叠候选，未要求同次配对出现 | D78，D83 |
| D85 | [独立随机读有向次数](work/secondaxis/thinning.md)后残余相位特征函数的矩由降温支付 | D78，D79 |
| D86 | [全图桥半径](work/solid/holonomy.md)可与局部有向窗口联合检验绕孔奇偶 | A8，D1，D63，D64，D72，D73，D78，D79，D85 |
| D87 | [按时钟标记](work/solid/clockmark.md)允许优先揭示净流大的键 | D78，D85，D86 |
| D88 | [每键高斯报告](work/solid/gaussian.md)加全图时钟仍可有固定绕孔误判率，固定精度函数允许读该键时钟 | A8，D78，D85–D87 |
| D89 | [净流协方差平方](work/solid/clockgain.md)由同一键的方差导数支付，可先给全图时钟 | D83，D85–D88 |
| D90 | [稀疏高谐波](work/neutrality/harmonic.md)在普通背景上限制同号端点矩 | A8，D5，D68，D71 |
| D91 | [中板确定性删弱](work/neutrality/deletion.md)控制每个固定荷点积的相对损失 | A8，D71，D75，D77 |
| D92 | [适应性披露](work/neutrality/adaptive.md)允许按先前有向记录决定下一批读数，保留中板强度预算 | D40，D91 |
| D93 | [独立平均反射轴](work/neutrality/filter.md)给高倍频核的单调性和稀疏线的同号估计 | D68，D90，D91 |
| D94 | [一次谐波反射](work/neutrality/first.md)控制任意固定阶两端荷的比例 | D67，D77，D90，D91 |
| D95 | [薄板反射复制](work/neutrality/repeat.md)在稀疏组条件下保留任意固定荷的上界 | A8，D71，D77，D91，D94 |
| D96 | [无迹探针](work/neutrality/probe.md)给分离键的固定多荷开路步数混合矩。$N\ge4$ 不限阶，三分量多荷至二阶，单荷适用全分量。D91–D92 可改用四次对数 | A3，B23，D91，D92 |
| D97 | [以垂直圆周记真实变温](work/neutrality/thermal.md)对 $N\ge3$ 把开路数与条件角配分的径向导数分开，重入和阈值需不同的余量 | A5，A11，B218，C19，D96 |
| D98 | [移动一单位荷的简单路耦合](work/fieldpower/oriented.md)在任意整数背景控制逐箭差、局部温度导数和所有整数荷的逐边净流 | B232 的单位流记号，双层开迹 |
| D99 | [时钟先验](work/solid/transport.md)的混合对数导数严格正，可在记录高斯方向时保留所有键 | A8，D88 |
| D100 | [三个外荷的似然](work/solid/likelihood.md)给定高斯方向和局部时钟后由真空点积控制 | D1，D45，D88，D99 |
| D101 | [真实净数的随机符号](work/solid/binary.md)逐份保留似然下界，允许同时读取全部键 | D45，D100 |
| D102 | [逐记录的相位模](work/solid/signal.md)允许任意外荷，给净流协方差下界。在 $\beta>\beta_\chi$ 的厚环上，逐份弱符号记录均难猜奇偶 | A8，D78，D88，D100，D101 |
| D103 | [任意线性投影上的加性噪声](work/solid/laplace.md)给逐份相位、协方差和配分下界，单键允许 Laplace 噪声 | D45，D54，D78，D86，D88，D100–D102 |
| D104 | [移动外荷、实偏移和记录中心](work/solid/displacement.md)保留对称似然比较 | D5，D45，D103 |
| D105 | [厚环每个整数绕数](work/solid/winding.md)有相对零绕数的 $c^{k^2}$ 下界及逐键总数预算 | D5，D68，D78，D102–D104 |
| D106 | [厚环真实扭转](work/solid/twist.md)给两份能量方差的差额，限假设温带 | A8，D43，D45，D78，D83，D102，D105 |
| D107 | [纵向叠加](work/solid/tower.md)允许在固定候选温度取任意小逆幂绕角，保留超对数比值 | A8，D45，D104–D106 |
| D108 | [净流的访问权](work/fieldpower/visit.md)在实际偶周期图任一指定普通中继点有一致严格余项，含圆周 | B232，D98 |
| D109 | [多重荷的逐边净流极值](work/fieldpower/multipole.md)适用于全部有限 $N$ 和任意同阶源汇表。一般分量将所有正荷一起移到出发点 | B232，D98，D108 |
| D110 | [热核图沿边的对数凸性](work/fieldpower/cycle.md)以生成树补集读球谐，Casimir 幂归于两种占用势的比较 | B226，D109 |
| D111 | [三、四分量真实削弱图](work/fieldpower/physical.md)在饱和序列有逆幂磁化放大的必要条件，改幂可用任一 $p<4$ 的球谐下界 | A5，D108 |
| D112 | [从三枚荷中抽取一条路](work/fieldpower/stopping.md)给全过程密度比及与四荷的 Hellinger 代价，限 D111 的同阶序列 | D111 |
| D113 | [同一路过程中的两点插入](work/fieldpower/along.md)在真实削弱图有任意固定同号阶数的预算，允许逐点加权 | B47，D111，D112 |
| D114 | [桥的同侧扣除和释放](work/fieldpower/forward.md)在全分量同阶序列中必须主要发生在不同距离 | B35，B43，B57，B69，B84 |
| D115 | [半周扭转的柱](work/solid/column.md)在假设的 XY 阈值差下有周期平移不变的负二阶响应检验 | A8，D43，D45，D52，D63，D106，D107 |
| D116 | [真空流上的平方差](work/solid/transfer.md)以首向量之比作正改权来读出半周局部差 | D115 |
| D117 | [短周期一次横穿](work/solid/poisson.md)给无符号方差差额，长周期绕数有两份 Poisson 之差的极限 | D43，D45，D105，D107，D115 |
| D118 | [横穿的定根环境](work/solid/process.md)保留高度、方向和实际配对的带标记 Poisson 逼近 | D43，D115–D117 |
| D119 | [逐层调温](work/solid/interval.md)让整段固定温差与局部激活共用同一子层 | D1，D45，D100，D115 |
| D120 | [显露一次完整横穿](work/solid/exposure.md)后另一段的箭头和时钟仍接近真空 | A8，D1，D41，D43，D115，D117，D119 |
| D121 | [带噪净数及真实整键](work/solid/screen.md)与原桥时钟同读，判别增量由点积比控制 | D1，D101，D103，D119，D120 |
| D122 | [间隔调温的几率比](work/solid/odds.md)控制两端递增时钟读数的绝对偏差，可直接用指定强侧 | D86，D119，D121 |
| D123 | [各段的条件横穿数](work/solid/bin.md)在联合报告后仍有独立 Poisson 近似，区间数可大于预定幂 | D105，D115，D117–D119，D121 |
| D124 | [保留横穿位置与实际路线](work/solid/palm.md)时仍可用长周期分箱条件律 | D115，D117–D120，D122，D123 |
| D125 | [长柱上的逐点绕数](work/solid/moderate.md)在固定温差强侧、给定部分记录后有高斯相对误差，可到标准差乘一个正幂 | D103，D115，D117–D119，D123 |
| D126 | [四分量两端旋转](work/neutrality/window.md)在真实前缀的同阶序列上将一侧限制到原横向核很小的位置 | B35，B69，D111 |
| D127 | [另一侧的近处贡献](work/fieldpower/boundary.md)在相同四分量序列上用原横向核分离位置 | B47，B69，B70，D111，D114 |
| D128 | [其它点的球谐](work/neutrality/remote.md)在指定点的真实前缀放大后仍有远处乘幂上界，适用三、四分量同阶序列 | B69，D111，D126 |
| D129 | [凸函数与边能量](work/fieldpower/perspective.md)在四分量两平面图上度量两端核比的改变 | B137，D111，D126 |
| D130 | [真实开路逐步换色](work/fieldpower/switch.md)把该代价写成各次通过的熵和，限制四次幂饱和 | D111，D129 |
| D131 | [单键平方改权](work/solid/variance.md)把绕数方差的强度响应读成条件方向二次量，在假设温带内强制超对数亏量 | A8，D45，D54，D102，D107，D115，D118，D125 |
| D132 | [两份真实真空的合计表](work/solid/posterior.md)给定后保留有奇偶约束的逐点绕数估计 | D115，D125，D131 |
| D133 | [指定整数绕数](work/solid/score.md)在同一张图上还原单键改权，允许绕一圈 | D131，D132 |
| D134 | [有限段的局部合计](work/solid/collar.md)可重建条件定向律与单键平方改权 | D54，D55，D115，D118，D131 |
| D135 | [三荷旋转](work/neutrality/near.md)将四分量第二侧限制到更少的预定点 | B35，D111，D126，D127 |

## 任意零磁化边界

| 编号 | 结果 | 依赖 |
| --- | --- | --- |
| E1 | [稀疏输运](work/sampling/sparse.md)以任意点集的相对熵控制整根自旋不等的最少期望数 | A6，A9，A14，D17 |
| E2 | [迭代选层](work/sampling/surface.md)将内盒熵和固定偏差异常点数压到 $O(R^{2-9/10231})$ | E1 |
| E3 | [长符号臂](work/sampling/cluster.md)控制低于面积阶的稀疏平均，各中心可预选不同轴。仍非固定中心 | E1，E2 |
| F1 | [单腿配对](work/sign/subspace.md)给实际无无穷开簇方向的线性子空间 | A3 |
| F2 | [平面投影](work/sign/plane.md)给三、四分量在所列符号条件下的长度序与平方亏量传播 | A1，A2，F1 |
| F3 | [消去余项](work/sign/sweep.md)在有限标记核及削弱后尾均值为零的条件下得精确配对，并传给条件圆周图 | A3，F1，F2 |
| F4 | [单轴](work/sign/hemisphere.md)使三分量一轴无异号共存即唯一，任一共同闭半球外界固定窗收敛 | A2，F2，F3 |
| F5 | [部分配对](work/sign/partial.md)使四分量一轴无无穷簇、另一不平行轴无异号共存即唯一 | F1，F3，F4 |
| F6 | [中性删点](work/sign/neutral.md)用于三、四分量。四分量外自旋可取三维子空间中的共同闭半球 | F2，F3，F4 |
| F7 | [均值张成空间](work/sign/mean.md)从有限削弱后均值的正交补恢复配对方向 | F1，F3，F6 |
| F8 | [接触边积](work/sign/contact.md)以实际异号无穷簇接触的加权乘积放宽三分量和 XY 轴条件 | F1，F4 |
| F9 | [正交轴](work/sign/project.md)在四分量以一根无无穷簇的轴与垂直轴上可积的接触边积识别参考态 | F1，F5，F8 |
| F10 | [标记核上界](work/sign/deficit.md)在有限圆周图从全正磁化与真实标记核控制二点亏损 | F1，F3 |
| F11 | [单轴磁化](work/sign/rate.md)将三分量一闭半球外界的中心磁化衰减定量到幂次 | E1，F4，F8，F10 |
| F12 | [双号无穷路](work/sign/branch.md)在 XY、三分量互奇态给实际图的条件失败率和小幅增开后的不交臂数 | F8，F11 |
| F13 | [删星比较](work/neutrality/star.md)在 XY 使整星与任一相接单键的删去代价可比 | A1，A8 |
| F14 | [标记荷的间隙](work/neutrality/marked.md)允许任意总次数中性荷，常数不依赖电荷大小 | F13 |
| F15 | [两键传播](work/neutrality/transfer.md)由参考图联合删键超额传递代价。[轴向电流](work/neutrality/power.md)给初步多项式下界 | F13，F14，E2 |
| F16 | [空间差分](work/neutrality/difference.md)使临界 XY 整星代价沿任意方向传递，距离损失至多八次幂 | B23，F15 |
| F17 | [固定正测度](work/neutrality/mass.md)将全格磁二点逼近为连续或格点 Yukawa 核混合，允许各阶差分 | B23，F16 |
| F18 | [二荷历史纪录](work/neutrality/record.md)在 $\beta_*$ 给相对误差，$N\ge3$ 用[二荷上指数](../ising-to-o-n/work/non-gaussianity/returnpath/power.md)可取无穷多尺度 | F17 |
| F19 | [横向动量](work/neutrality/transverse.md)将磁二点混合余量改进到 $O(r^{-3}\log^{11}(2r))$，另给正密度二荷纪录的相对估计 | F17，F18 |
| F20 | [XY 角流张量](work/neutrality/tensor.md)在 $0<\beta\le\beta_c$ 给低频横向投影及高于一次的误差 | A8，B23，F19 |
| F21 | [全方向的质量测度](work/neutrality/current.md)在 XY 两端点间给角流矩阵最小奇异值 $\gtrsim_\epsilon r^{-4-\epsilon}$ | F15，F20 |
| F22 | [有限圆周窗口](work/sign/angle.md)从邻键亏损及对齐磁化恢复全变差上界 | F10 |
| F23 | [单轴外图](work/sign/window.md)在 $N=2,3$、$m=0$ 时给固定窗口全变差幂界，包含任意共同闭半球外自旋 | F3，F4，F11，F22 |
| F24 | [四分量的中性条件](work/sign/fourth.md)给同类幂界，包含任一三维子空间中的共同闭半球外界 | E1，F6，F11，F23 |
| F25 | [面对角虚频](work/neutrality/mirror.md)给任意有限分量、全部逆温下垂直格线上局部自配对的谱锥边缘上界 | A4 |
| F26 | [固定拉普拉斯特征值](work/neutrality/balance.md)时两个方向的谱密度随分量特征值之积绝对单调 | F25 |
| F27 | [全分量角流](work/neutrality/edge.md)给全部逆温的横向质量混合及 $O_\epsilon(r^{-5+\epsilon})$ 余量。在 $\beta_*$ 指定态上相对法向主项为小量 | B23，F20，F21，F25 |
| F28 | [固定投影下的同号化熵](work/sign/entropy.md)由异号实际接触的加权一阶矩控制 | F8 |
| F29 | [高维球面桥](work/sign/cable.md)同时控制已读投影及开闭的方差，常数只按观测数的多项式增长 | A9，F28 |
| F30 | [接触边的空间权](work/sign/weight.md)把投影律的熵一并计入。$N=2,3$ 一轴接触边的加权一阶矩有限即唯一 | F1，F4，F11，F28，F29 |
| F31 | [按接触概率重排](work/sign/order.md)允许 $\sum p_a^{1/502}<\infty$，四分量另需一正交轴上没有无穷簇 | F9，F23，F30 |
| F32 | [逐边选桥](work/sign/scale.md)把空间权降到 $d^{33}\log^{27}d$，改按概率时只须某个 $\epsilon>0$ 满足 $\sum p_a^{1/(12+\epsilon)}<\infty$ | F29–F31 |
| F33 | [两份独立开边取并](work/sign/double.md)在原异号无穷簇上作有限扩张，接触概率的平方根可和即得相应唯一性，仍需增开 | F9，F28–F32 |
| F34 | [两块长度的 Poincaré 界](work/sign/length.md)在 $N\le4$ 用条件二阶球谐的行和，尚无该行和的一致控制 | A2 |
| F35 | [接触与点割](work/sign/separator.md)在异号共存时，有限 $k$ 阶接触矩迫使每号删有限集后的每个无穷簇含至少 $k+1$ 条点不交射线 | F1，F4，F12，F32 |
| F36 | [异号点对距离](work/sign/distance.md)在接触数有限时给全部异号无穷簇点对的指数距离和有限及矩比较 | F1，F8，F30 |
| F37 | [固定投影的接触一阶矩](work/sign/source.md)给实际异号与同号配分比的下紧性。退火投影仍缺 | F1，F8，F28，F33 |
| F38 | [固定记录下的近邻大簇](work/resample/near.md)在 $N=2,3$ 及几乎每个喷洒强度下，两起点在多项式子尺度内同时被标记时趋于同簇 | B72，C8，F11 |
| F39 | [标记簇体积](work/resample/size.md)在同一范围给根簇在 $Q_R$ 内的逆体积均值上界，至多为 $(\sqrt R X_R)^{-1}$ 乘对数损失 | A8，B72，C8，F38 |
| F40 | [频率轴的高阶角误差](work/neutrality/axis.md)在历史幂 $1\le q<7$ 下得到正 Yukawa 测度及带格差的相对阶数 $\min(2,(7-q)/2)-\epsilon$ | F17–F19，F25，F26 |
| F41 | [两组同号源](work/sign/wall.md)在任意非负内源下控制 XY 根只接到远墙的加权概率，允许任意实的横向外场 | A2，B72 |
| F42 | [右半平面壁探针](work/sign/probe.md)在 XY 零磁化时对任意 Gibbs 态，仅需一根轴的异号无穷簇实际接触边数期望有限，即该态等于参考态 | A2，F1，F8，F41 |
| F43 | [含洞的三分量外墙](work/sign/hole.md)将 F42 推广到 $N=3$，只用一根轴的实际接触数一阶矩 | F1–F4，F10，F11，F41，F42 |
| F44 | [异态的正喷洒](work/sign/sprinkle.md)在 $N=2,3$ 任意正强度下使两号无穷簇由原图及喷洒并图连通，允许删任意有限集 | F1，F4，F42，F43 |
| F45 | [只在匹配上喷洒](work/sign/mesh.md)可限于任意预定有界间隙的边集。仍允许中途走真实有限簇 | F44 |
| F46 | [有限角扭片](work/rootwave/phase.md)在发散集控制横向频率轴的角流下界，$c(t)/t$ 的正对数损失按尺度平均有界 | B108，F26 |
| F47 | [法向角流](work/rootwave/seam.md)用复移位在发散集得到 $J(R)\ge R^{-4}\exp(-C\sqrt{\log R})$ 及有界平均对数损失 | F46 |
| F48 | [光滑角流与柱曲率](work/neutrality/column.md)在 $N\ge3$ 的零磁化点给 $c(t)$ 与 $g(t)/t^2$ 两个对数积分的收敛等价性 | B120，F27 |
| F49 | [固定一号的无穷开簇](work/sign/tail.md)后仍有实际接触数条件期望下界，可去掉边界代价小的部分 | F11，F36，F41–F43 |
| F50 | [正交场的一点比较](work/resample/quarter.md)在 XY 允许任意非负同轴内场，给远处仅固定半径时任意点集的联合密度比 | B72 |
| F51 | [整组钉点一起转](work/resample/corner.md)把半径密度比较扩至 $N=3,4$ 的两块 | B72，F11，F24，F50 |
| F52 | [异向实场的三角界](work/sign/triangle.md)以对齐横核从下控制实际端场磁化，另有 XY 的平方误差 | F41，F42，F49，F50 |
| F53 | [在固定窗外作全纯延拓](work/sign/continuation.md)给两种外牌的加权局部总变差趋零，允许有界的内壁横场与正场之比 | F22，F30，F41–F43，F49 |
| F54 | [只保留一号的喷洒](work/sign/directed.md)在 $N=2,3$ 异态下仍使两号无穷簇相通，可先删任意有限点，仍可走同号有限簇 | F1，F44，F53 |
| F55 | [任意边界下的冻结压强](work/resample/box.md)使无序发散点的条件自由盒平均磁化率有正的下幂，允许绝对值或平面半径。未证明固定根发散 | A1，B45，E1 |
| F56 | [高振幅正号边](work/sign/positive.md)上任意小的增开已使互奇态中的两号无穷簇连通，限 $N=2,3$ | F1，F36，F54 |
| F57 | [预定匹配上的增开](work/sign/pivotal.md)也足以产生上述连通，匹配间隙有界 | F45，F54，F56 |
| F58 | [两根不平行轴](work/sign/rotate.md)可只借第二轴的孤立二点正簇，或用共用开边币取一小片方向 | F1，F56，F57 |
| F59 | [高磁化点密度](work/resample/hot.md)给冻结符号图增加逆温后小场超过固定水平的概率下界 | F55 |
| F60 | [冻结方向图的短连接](work/resample/shortcut.md)将任意外自旋下的次指数矩改为对数幂增益，允许抽表温度变化 | B45，E1，F55 |
| F61 | [冻结符号桥的访问](work/resample/visit.md)在原温度以高概率通过许多增加逆温后的高磁化点 | B45，F59，F60 |
| F62 | [两色二次型的指数矩](work/doubling/split.md)在 $N\le4$ 用真实二点矩阵归一，允许任意子信息 | A3，B166 |
| F63 | [无磁化发散点的冻结距离](work/doubling/critical.md)在 $N\le4$ 以负对数计有严格幂次增益，传到任意外界 | A1，B45，B167，B168，E1，F60，F62 |
| F64 | [半空间分离](work/doubling/gap.md)在全部有限分量付 $\log\log$ 损失，不用有符号磁窗的指数矩 | B45，B168，F60，F63 |
| F65 | [有符号磁场的行列式](work/resample/determinant.md)给全部有限分量的多窗指数矩和冻结距离幂次，任意外界下归一负矩的对数至多 $C_p R S^{-\eta}$ | B75，F60，F63 的尺度和截断 |
| F66 | [指定局部场的延拓](work/sign/transfer.md)在任意实符号及垂直场中保留有界归一比值 | F53 |
| F67 | [散点外场](work/sign/scattered.md)使实墙比较的距离幂不依赖于测试腿数 | F10，F22，F29，F41–F43，F49，F53，F66 |
| F68 | [有限区域的单号喷洒](work/sign/vanishing.md)在 $p_R\log\log R\to\infty$ 时通过率趋于一，原正号路径可离盒 | F42，F53，F54，F66，F67 |
| F69 | [按桥的秩计数](work/sign/overlap.md)控制实际有限接触时通过一个有限簇的接近 | F1，F8，F36 |
| F70 | [薄化后的喷洒](work/sign/margin.md)给实际接触有限时过渡门槛的两侧线性约束 | F1，F36，F54，F69 |
| F71 | [逐键冷却](work/doubling/cooling.md)用两端磁化控制降温损失及冻结符号核行和 | F59 |
| F72 | [桥上任意长子段](work/resample/length.md)给增加逆温后的磁化平方下界，允许任意外界和所有有限分量 | F61，F65，F71 |
| F73 | [删点增压](work/doubling/shield.md)给覆盖零场符号路的任意自选区域下界 | F59，F65，F72 |
| F74 | [非齐次场的极值](work/doubling/capacity.md)比较逐点磁化限制和线性响应限制下的源总量 | F59，F65，F71–F73 |
| F75 | [易轴的乘性位移](work/resample/latitude.md)在 $N=3$ 无序发散点给冻结一轴的严格增键后弱场磁化下界 $\exp(-C\sqrt{\log(1/h)})$ | B72，E1，F55 |
| F76 | [易轴多层切割](work/doubling/interface.md)给 $N=2,3$ 发散点在任意外半径下的内盒自由穿越概率 | B72，单轴易轴下界 |
| F77 | [两次独立触发](work/resample/trigger.md)在增加易轴势和冻结耦合后以距离的负幂强制局部连接 | B45，B72，F51，F60，F63 |
| F78 | [旧簇共同保留](work/resample/coupling.md)在三分量中把局部例外作乘积控制，并把全部旧图和已触发的连接嵌入原半径强图 | B72，E1，F75，F77。保序加强不用于主链 |
| F79 | [逐层粘接](work/doubling/gluing.md)在稠密大簇间按短距离的负幂加边，使触及内盒的旧大簇相连 | F76，F77 的使用情形 |
| F80 | [三分量冻结临界逆温](work/resample/order.md)在 $\beta\in\mathcal D_3$ 且 $m_*(\beta)=0$ 时几乎必为 $\beta$，固定记录增键后的正磁化平均有幂下界 | A1，E1，F55，F76–F79 |
| F81 | [下调冻结逆温](work/resample/decay.md)在三分量每个零磁化点给符号单臂的指数尾，原点簇体积有正指数矩，率均有温差幂下界 | B45，B72，F59，F78，F80 |
| F82 | [两温记录](work/resample/difference.md)给三分量零磁化发散点与更高零磁化逆温间单向损失及熵的体积下界，允许任意小于全增益的半径缩放 | B72，F76，F78，F80，F81 |
| F83 | [固定邻带](work/sign/band.md)比较一号无穷簇外的两种反号条件律 | F36 |
| F84 | [同一投影的双图闭割](work/sign/fold.md)按圈比较两端之间的接通事件 | F70 |
| F85 | [两份不同投影](work/sign/exchange.md)增加有号 Ising 开边，改用完整配分比 | F8，F30，F36，F69，F84 |
| F86 | [异号无穷簇的伸缩指数分离](work/sign/corridor.md)适用所有有限分量的零磁化发散点，取接触有限事件 | F8，F36，F65，F69 |
| F87 | [空域内横向开路](work/sign/cone.md)给二、三分量填满盒中的连接下幂 | B72，F22，F86 |
| F88 | [多项式分离](work/sign/polynomial.md)给二、三分量有限接触时距离至多 $d$ 的全部异号无穷簇点对数为 $O((1+d)^B)$ | C10，F1，F11，F36，F86，F87 |
| F89 | [给定两号无穷簇](work/sign/prediction.md)后局部预测误差的高次可和估计 | F11，F36，F49，F67，F86，F88 |
| F90 | [稀疏无限点列](work/sign/sample.md)的完整自旋与簇位置条件律 | B72，F11，F67，F86，F89 |
| F91 | [任意三分量 Gibbs 记录](work/sign/giant.md)在零磁化发散点增强冻结符号后，自由图几乎必有下密度至少为温差正幂的无穷簇 | E2，F78，F80，F82 |
| F92 | [定点的多点下幂](work/sign/anchor.md)对任意有限域、真实外自旋和指定有限集 $T$，冻结后正边界连接乘振幅均值至少 $(cs^A)^{\#T}$ | F36，F78，F80，F82，F87，F88，F91 |
| F93 | [三分量单轴的极小振幅](work/doubling/cavity.md)在两个温区给超过整份温度增益的逐点损失和熵下界。附[删直边计算](work/doubling/cavity.cpp) | A19，A21 |
| F94 | [余维一投影](work/response/flat.md)在任意有限分量零磁化发散点附近都不能逐点增加。$N\le7$ 或充分大时覆盖 $\beta_*\le b<b'$ 且 $m_*(b')=0$，大分量允许秩至少 $N/4$。附[自由管计算](work/response/tube.py) | A1，A18–A20，B185，F93 |
| F95 | [三分量支撑扩张](work/resample/vacancy.md)可把新孔移到旧图中的叶点或孤点，任意多项式窗口的错误可压到任意幂，整表的标签次序仍失败 | B72，F51 |
| F96 | [指定 XY 配对路](work/doubling/burden.md)上的正交磁化有指数矩估计 | E1，F75 |
| F97 | [重抽符号桥](work/doubling/passage.md)任一长子段的平均正交磁化一致小，容许看表后选端点及小温差 | F60，F63，F72，F96 |
| F98 | [长方柱反例](work/doubling/throat.md)在实际三维 Ising 柱上把场磁化与两条到场路的概率分开 | A19，B5 |
| F99 | [虚角反射与远相位](work/doubling/phase.md)给 $g_2(0.6453)>0.599$，将 F93 的单轴障碍延至所有 $\beta_*\le b<b'$ 且 $m_*(b')=0$。附[有理数证书](work/doubling/phase.py) | A1，A19，B185，F93 |
| F100 | [独立叶点筛选](work/resample/filter.md)在三分量允许两侧反向调节小比例温差，低振幅上可以同时比较，若有两个无磁化温度则整表仍有体积代价 | F51，F82，F95 |
| F101 | [小半径损失](work/contraction/loss.md)在单轴和圆周上按半径权补偿整点删除和非线性缩放 | F94，F100 |
| F102 | [随机接线或清空](work/contraction/shell.md)在实际单轴表上支付任意大盒的接线，代价为表面阶 | F93，F94，F101 |
| F103 | [隔开一层的盒](work/contraction/island.md)把保留退火二点时的局部似然下界推进到两温二点比 | B23，B45，F102 |
| F104 | [同时支付递增测试](work/contraction/wire.md)在单轴 FK 上允许按预定边集随机强制接线 | B153，F102 |
| F105 | [三分量单轴障碍延伸](work/doubling/mass.md)允许 $.618\le b<b'$ 且新温无磁化。附[温区计算](work/doubling/mass.py) | A21，B213，F93，F99 |
| F106 | [半格标签损失](work/resample/variance.md)在两个候选三分量温度上给退火方向的体积熵下界 | C13–C15，F81，F82 |
| F107 | [任意真实外界的连接下幂](work/sign/reach.md)对指定多点保留连通或全在无穷簇的并事件 | F1，F36，F87，F88，F92 |
| F108 | [单轴同号外图](work/sign/comparison.md)给二、三分量内部多点振幅密度比的逐点对数幂余量 | F41，F43，F49，F51，F67 |
| F109 | [有限接触上的冷冻结图](work/sign/cold.md)在三分量任意零磁化 Gibbs 记录上，限接触有限事件，给下调逆温的指数衰减 | F1，F8，F36，F81，F91，F108 |
| F110 | [双侧探索后喷洒](work/sign/stiffness.md)在二、三分量用两组已达点的硬钉转角代价控制后续连接 | B72 |
| F111 | [磁窗累加](work/sign/junction.md)给一个转角代价内的多尺度下界 | C8，F38，F62，F63，F110 |
| F112 | [标记簇容量](work/sign/growth.md)在 $X_R\ge R^{5/4+\epsilon}$ 时给正比例尺度的容量与预选远窗质量 | F39，F63，F110，F111 |
| F113 | [二进分支探针](work/sign/cascade.md)将长路上分离小窗的容量转给后续可达集，保留实际盒和比 | F110–F112 |
| F114 | [全部旧长路](work/sign/broad.md)在未证的两尺度相对增长下界下得到任意小逆幂的归一容量 | F110–F113 |
| F115 | [同一批穿越簇](work/sign/matching.md)对全部有限分量给一列成对窗中的原符号大簇、不同下标与簇的一一配对及容量 | F64，F65，F111，F112 |
| F116 | [根簇容量](work/sign/potential.md)对全部有限分量给原图下界。二、三分量可由喷洒递推放大，在 XY 零磁化发散点有 $\psi_s(k)\ge c_s e^{c_s\sqrt k}$ | A15，B72，F110–F115 |
| F117 | [冻结磁化](work/sign/field.md)在二、三分量通过根容量放大真实正场磁化，未给零场正极限 | C8，E1，F62，F110–F112，F116 |
| F118 | [逐表转角代价](work/sign/curvature.md)适用于所有有限分量的任意固定两轴长度表，允许原键任意弱。右侧核也按同一表计算 | F110 |
| F119 | [只扣一侧交项](work/response/column.md)把一列窗口尾界的最小值提升到几何平均 | B72，F110，F111，F113，F118 |
| F120 | [高斯报告](work/resample/detector.md)把标量条件核的温差转给冻结符号。三分量可读出强侧磁化和弱侧指数质量 | C14，C16，E1，F80，F81 |
| F121 | [同步改变噪声](work/resample/channel.md)在 $t\le0.255N,\ \lvert t-b\rvert\le10^{-5}$ 给一次重抽时的严格增益，原样本按 $b$ 固定，附[有理检验](work/resample/channel.py) | C16，F80，F81，F120 |
| F122 | [旧长路的容量下幂](work/response/record.md)在 XY 零磁化发散点允许只添 $R^{-\rho}$ 时钟，得到容量至少 $R^{1+z}$ 的伸缩指数尾。对数指数存在时可到归一容量的任意小逆幂 | A8，A15，F110–F114，F119 |
| F123 | [改变标记抽样律](work/response/tilt.md)在二、三分量给喷洒点集体积的条件拉普拉斯上界。全分量可在固定平面长度后用 | C8，F62，F110，F112，F113，F118 |
| F124 | [同阶盒内的体积](work/response/volume.md)在 XY 的每个零磁化发散点给每条旧长路添 $R^{-\rho}$ 后至少 $R^{3/2+\eta}$ 个点，例外至多 $\exp(-R^\xi)$ | F112，F114，F122，F123 |
| F125 | [两种冻结压强](work/sign/projection.md)将任意固定分量数的冻结平面磁化传给冻结符号 | B72，C8，F55，F117，F118 |
| F126 | [辅助号与有理场](work/sign/terminal.md)允许全分量的任意垂直边界记录，给齐向硬壁的上界 | A3 |
| F127 | [整批硬钉极限](work/sign/limit.md)在任意有限分量有相对误差 $e^{N/H}$，在实际格点允许扩大固定厚度 | A18 |
| F128 | [已达集的硬壁](work/sign/rim.md)对全分量给原图的单次喷洒导数，尚缺任意硬钉扩张的下界 | B72，F36，F126，F127 |
| F129 | [逐列转动分部](work/doubling/column.md)在同一可见表上保留两组边强的条件核与真实密度梯度 | A3，B72 |
| F130 | [零场表上的冻结磁化率](work/doubling/shell.md)降逆温 $\delta$ 时至少为 $\delta^{-1/2}\log^{3/8}(1/\delta)$ 阶，上极限指数至少 $\sqrt3-1$，限发散点、隐一轴或两轴且仍有可见分量 | A1，A3，A4，F129 |
| F131 | [单点速度](work/contraction/velocity.md)给三分量无磁化发散开区间内的一处真实抵消，并允许剔除高幂例外 | F81，F82，F102 |
| F132 | [单次拉普拉斯比较](work/contraction/hazard.md)给全体 $N\ge3$ 半格重抽的递增开边序 | C7，C13，C15，C16，F104，F106 |
| F133 | [星全闭检验](work/contraction/closure.md)在两段次序下等价于任意外图的退火 FK 随机序 | C15，F132 |
| F134 | [真实邻边的严格余量](work/contraction/reserve.md)把 C17 的插入损失上界从 $0.98$ 降到 $0.881$ | C14，C17，F120，F132 |
| F135 | [同一报告噪声](work/resample/smear.md)在三分量两候选温度间给方差次序的体积级障碍 | C14，E1，F80–F82，F120，F121 |
| F136 | [交替观察](work/resample/alternation.md)给定前一正交报告后最后一步仍有增益，未控制同时改变全部步骤。[有理检验](work/resample/alternation.py) | C14，C16，F120，F121 |
| F137 | [额外单点观测](work/resample/release.md)渐降精度时全分量的一步热增益适用于每份确定输入，仍取噪声均值 | F80，F120，F121 |
| F138 | [逐份噪声余量](work/resample/margin.md)在 $2\le N\le33$ 保留对角项后容许原报告的漂移，附[有理证书](work/resample/margin.py) | C14，C16，F120，F121 |
| F139 | [平方和回落](work/response/drawdown.md)以历次最大回落控制归一容量，二、三分量可用，不要求存在对数指数 | F114，F119，F122 |
| F140 | [辅助号两端](work/sign/tangent.md)以配分比的超调和界控制硬壁转角代价 | F126 |
| F141 | [任意分量的两个可达集](work/sign/fringe.md)给最小扩大代价的时钟上界，大代价可损失体积对数 | F110，F140 |
| F142 | [四分量的两个平面](work/sign/block.md)给同向与正交差的扩张、投影条件下的磁化和标记 | C8，F62，F123，F128，F141 |
| F143 | [只转到同一开半球内](work/response/sector.md)对全分量、任意实垂直场给两列场的转角上界，并允许一侧的场强在乘积扇区内改变 | F126，F140 |
| F144 | [独立重抽场强](work/response/product.md)在正负六次矩有界时给与点数无关的 Harnack 比较 | F143 |
| F145 | [壁场混合与实际时钟](work/response/mixture.md)去掉 F141 的体积对数。全分量用任意扩大的最小角代价，至四分量可直接用原角代价，F123 相应扩到四分量 | F42，F110，F123，F141–F144 |
| F146 | [交替重抽正交投影](work/contraction/orthogonal.md)在二分图读 $M$ 处、留一根空轴时有 $c/M^2$ 的谱隙 | A3，F136 |
| F147 | [同一张含噪表](work/resample/calibration.md)在三分量以有限盒读数估计零磁化发散点，给假设开温带内的温度协方差限制 | F80，F81，F120，F135，F138 |
| F148 | [只保留含噪向量的方向](work/contraction/angular.md)在 $N\ge3$ 可逐表补回长度。三分量可由此冻结原无磁化发散点 | F120，F138，F147 |
| F149 | [两次重抽](work/resample/turn.md)在真实三分量周期上对强场和大参数配分比不保序 | A19，F146 |
| F150 | [单键二点的两次重抽](work/resample/winding.md)在实际高温周期上也有反向变化 | F146，F149 |
| F151 | [正交钉根](work/neutrality/orthogonal.md)控制归一横向响应，实际加场权下有和式比较 | B72，D97，F99 |
| F152 | [按不同过根开路数](work/neutrality/coefficient.md)在三、四分量候选温区保留严格正项，剩余正交钉根差仍须控制 | C19，D97，F151 |
| F153 | [正交加场](work/sign/wedge.md)用两投影和及同一半平面内的导数估计硬壁变化 | F143 |
| F154 | [整组两向硬钉](work/sign/torque.md)把所有非零场从至少 $H$ 改为无穷，只付 $e^{C/H}$ 的相对费用 | A3，F127，F153 |
| F155 | [空轴实场下的三点乘积](work/sign/bridge.md)给两个真实横向二点相乘的中继下界，允许任意实垂直场 | A3 |
| F156 | [任意硬壁到内点](work/sign/shell.md)在零磁化发散点给单轴逆幂下界，普通立方壳给 $cR^{-3}$ | A4，F126，F127 |
| F157 | [扩大后保留的点对](work/sign/relay.md)在零磁化发散点对全分量以严格小于一的距离幂控制指数损失 | F63，F65，F86，F111，F141，F145，F153–F155 |
| F158 | [空轴二点平方根之差](work/sign/julia.md)由两份实际垂直场下横向二点的逐点几何平均支付 | A3，F126，F153，F155 |
| F159 | [对角识别](work/response/diagonal.md)在 $m=0$ 时只用一根坐标的平方均值及有限垂直实场，恢复完整 Gibbs 态 | A1 |
| F160 | [同一强壁的比较](work/response/insulate.md)给无异号共存任意态或自由盒极限与正场参考的平方根差，保留指定位置 | A1，F1，F8，F158，F159 |
| F161 | [任意外自旋的短臂判据](work/response/animal.md)由无场辅助号的短臂得到，在同号化时只按真正接到外端的壳点付费 | F8，F30 |
| F162 | [可和温区 Gibbs 唯一性](work/response/summable.md)在全部有限分量成立，任意外界符号单臂一致指数衰减等价于 $\beta\notin\mathcal D_N$ | A1，A6，F158–F161 |
| F163 | [整个内盒](work/response/interior.md)的自旋边缘在任意外自旋下有指数全变差与相对熵界，可和温区紧集上一致 | A3，F155，F158，F160–F162 |
| F164 | [由一张参考图得到有效尺度](work/response/reach.md)给 $O(L^3\log^3(2L))$ 的任意边界短臂与内盒比较。任意温度、齐次非零场下 Gibbs 态唯一 | B78，B170，F161–F163 |
| F165 | [中层交比](work/sign/annulus.md)对满足 F164 的内场给任意两外界的内区逐点密度比。齐次非零场及可和零场的单臂指数率为横轴质量 | F158，F160–F164 |
| F166 | [任意两集合的密度差](work/sign/sharp.md)保留参考横核的指数率，固定核心最坏外界的全变差指数率恰为横轴质量 | A3，F155，F164，F165 |
| F167 | [只读两个格向](work/contraction/vertical.md)仍可补回整条竖线。全分量允许指定的逐表增益，用于有序横轴及三分量无磁化发散点，附[有理证书](work/contraction/vertical.py) | C14，C16，F120，F132，F138，F147，F148 |
| F168 | [去掉一块频率开集](work/contraction/filter.md)可在三分量仅保留截频的原表 | F120，F147，F148，F167 |
| F169 | [固定合并重图](work/doubling/merged.md)对两块各至多二维给反向计数的全部混合矩非负 | D97，F152 |
| F170 | [过点标记下的星占用](work/doubling/occupancy.md)由不同路数和 Bessel 分布控制 | A17，B230，F152 |
| F171 | [近邻同号二荷](work/doubling/strict.md)在正紧温区和有界齐次场给 $\lambda_h\ge 3\beta+\epsilon$，含零场两枚均匀标签 | A11，A18，B230，F151，F170 |
| F172 | [正交钉根的交错](work/neutrality/interlace.md)给 $N\le10$ 相应区间内的星伸缩严格似然比序 | A1，A18，A19，B214，C19，D97，F151，F152 |
| F173 | [真实均匀场的根响应](work/neutrality/bisector.md)二荷对数增速严格超过一荷。全分量只变根星和该点场 | A11，A18，B230，D97，F151，F152 |
| F174 | [星伸缩的相邻荷比](work/doubling/upper.md)每固定阶有严格小于一的对数导数上界，给 $\lambda_h\le3\beta+1-\epsilon$ | B230，F170，F171，F173 |
| F175 | [条件两块的乘积二点](work/resample/rotation.md)给真实变温的旋转分部 | B72，B214 |
| F176 | [两轴同时截去小振幅](work/resample/twin.md)在三分量无序发散点增强冻结符号边后，有同点磁化积下幂 | F87，F92，F120 |
| F177 | [单向振幅移动](work/resample/flow.md)不增加相对目标温度的熵密度，短时有严格方向 | F55，F176 |
| F178 | [一根冻结轴的重权](work/resample/weight.md)给平均强磁化下界 | F80，F82 |
| F179 | [两侧移动的一阶熵](work/resample/tangent.md)在只固定第一轴平方律时为零 | B45，F156，F177，F178 |
| F180 | [任意位置插入正交圆周读数](work/resample/insertion.md)仍给强符号磁化统一下界 | B72，F22，F87，F91，F155，F178，F179 |
| F181 | [正交磁化率取根](work/resample/palm.md)在三分量给整条冻结温度曲线的分部式，保留同一临界点 | B45，F80，F81，F178，F180 |
| F182 | [取根单点分布](work/resample/mark.md)和过点的严格两臂费用，含真实格点短绕路 | B214，F178，F181 |
| F183 | [有界个分离标签的星伸缩](work/doubling/upper.md)在全分量给严格上界，$N\le4$ 另有正下界 | B214，F169，F174 |
| F184 | [交换两端的二荷](work/neutrality/angle.md)给真实齐次场中 $\lambda_h-3\beta$ 的分量数显式下界 | A1，A18，A19，F173 |
| F185 | [长分量共用一号](work/sign/trunk.md)将 F164 的衰减尺度换为 $O(L^{3/2}\sqrt\chi\log(2L))$，起始距离另乘一个对数 | A14，B78，F110，F156，F161，F163–F166 |
| F186 | [转动已达簇](work/sign/revolve.md)对有空轴且另一轴分量至少 $h>0$ 的内场给任意外号的 $Ce^{-chR}$ 界，起始距离 $C h^{-1}\log(2/h)$。亦有完整内盒比较 | F161，F163–F165 |
| F187 | [整星的替换](work/neutrality/factor.md)把两枚同号标签相对亏量趋零传到全部星强度和两类线性插入 | F170 |
| F188 | [过点的严格亏量](work/neutrality/deficit.md)在有界绕路邻域把 $N\ge3$ 的过点开迹权压至两段二点乘积的 $1-\epsilon$ 倍 | A18，B214，F170，F182，F187 |
| F189 | [相邻位置的命中率](work/resample/neighbor.md)给全部分量的恒等式，并在二、四分量补上严格系数 | A18，F180，F182 |
| F190 | [两种键强的条件核](work/resample/resolvent.md)全分量有精确的两腿求和式 | F170 |
| F191 | [分数配分插值](work/resample/fraction.md)把余块的温度损失转为易轴和角图质量，限两块维数各不超过二 | B72，F190 |
| F192 | [振幅任意递增测试](work/resample/sandwich.md)与相邻两块响应均和单点同阶，$2\le N\le4$ | B214，F175 |
| F193 | [沿给定格路转移](work/resample/ribbon.md)把 F192 的近邻界延至任意距离，费用随距离指数增长 | C7，F192 |
| F194 | [局部自旋的影响](work/resample/collar.md)逐个内窗按外沿面积付费，限 F192 的分量数 | F192，F193 |
| F195 | [任意固定内窗与实际二点](work/resample/window.md)可用过中心开迹权控制，限 $2\le N\le4$ | B214，D54，F170，F193，F194 |
| F196 | [两窗的反号奇偶部](work/resample/parity.md)分别由全分量二点和 $N\le4$ 二阶球谐控制，有逐点密度版 | F170，F195 |
| F197 | [高精度高斯边报告](work/contraction/precision.md)对逐份标量和圆周的条件比较保留平方根量级的斜率超额 | C14，C16，F138 |
| F198 | [半张连续记录](work/contraction/sublattice.md)只保留偶点投影允许加性扰动，附邻域平方和时有 Lipschitz 温度读数 | C13，C14，F80，F81，F120，F135，F147，F167，F197 |
| F199 | [一阶温差的表分离](work/contraction/offset.md)在真实偶点表平均弱化，三分量无序发散到较高无序逆温有体积指数分离 | C14–C16，E1，F80，F81，F106，F120，F198 |
| F200 | [光滑温度读数](work/contraction/gradient.md)全表单轴的一阶导数绝对值和有统一指数矩 | F80，F81，F175，F199 |
| F201 | [闭迹步数比](work/doubling/return.md)在真实零场偶周期把 $\lambda_2$ 界于 $3\beta+1/2+c$ 和 $3\beta+1-c$ 之间，允许 $O(1/\chi_2)$ 误差 | B230，B236，F170，F173，F183 |
| F202 | [相邻两端的反对称响应](work/doubling/odd.md)在发散点给远点的条件角界，单独一条相邻边的响应有严格正下界 | A18，B23，F201 |
| F203 | [两任意标签的过点开迹](work/doubling/pair.md)有真实星导数的空间加权上下界，未含绕行贡献 | A18，B214，B230，F173，F183，F201，F202 |
| F204 | [多腿与二腿的响应](work/contraction/removal.md)给全表温标的本点对数导数界，允许完全删点 | F200 |
| F205 | [双层正锥](work/resample/transfer.md)在任意正铁磁连通有限截面、$N\le4$ 上给非真空标量谱严格低于二阶球谐首值 | A12，A18 |
| F206 | [奇偶谱顶](work/resample/walsh.md)对全分量识别奇部与非标量偶部各自唯一的首副本，$N\le4$ 的偶部只须扣去真空 | F205 |
| F207 | [标量谱差下界](work/resample/spacing.md)在 $N=2,4$ 用单层振幅及非标量谱差定量，三分量多一项投影权重 | F205，F206 |
| F208 | [三点乘积界](work/doubling/inverse.md)逐项控制一条边对任意二点的响应，平方根损失尚在，原一次倒数推论撤回 | B244 |
| F209 | [张满全部坐标的正场](work/sign/solid.md)在隔离层只需分区有正投影，可得任意外界的完整内盒对数密度比指数小 | A3，F8，F186 |
| F210 | [零场对数密度比](work/sign/blanket.md)在 $m=0$ 以隔离层实场和分块递推取得面积以下的固定幂 | A14，E1–E3，F165，F209 |
| F211 | [保留真实振幅的全正检验](work/sign/cloud.md)给稀疏磁化和指定长臂的矩界 | A6，E3，F209，F210 |
| F212 | [齐向场的真实热响应](work/doubling/ward.md)在 $N\ge3$ 用纵横核平方差控制逐键中心化导数，原场磁化率倒数推论撤回 | B244 |
| F213 | [有限截面的标量差](work/resample/width.md)在 $N\le4$ 的正方截面上至少为面积的负指数 | F205，F207 |
| F214 | [一阶真实热响应](work/resample/score.md)用转移链鞅结合标量及二阶首值，定量估计层间热导数 | B33，F205，F206，F213 |
| F215 | [首达单层](work/resample/arrival.md)给一阶本征向量的非负系数展开和全部分量的梯度平方预算 | A3，F205，F206，F214 |
| F216 | [秩一层间作用](work/contraction/rank.md)在任意分量数上给非真空标量谱严格低于二阶球谐首值 | A23，F205 |
| F217 | [非齐次秩一链](work/contraction/radial.md)在各层出边共用同一聚合时控制两端径向协方差 | F216 |
| F218 | [秩一树](work/contraction/tree.md)在相同聚合条件下给外腿逐对比较和两键上下界 | F216，F217 |
| F219 | [逐轴开路加权](work/neutrality/tilted.md)给四分量两平面图的径向旋转和开路扣除 | D126，D129，D130，F170 |
| F220 | [同向开路积分](work/fieldpower/ladder.md)可交换，转动的二阶项含余图角响应 | B43，D111，D126，F219 |
| F221 | [两角核同时很小的内层](work/fieldpower/level.md)在同阶序列上仍须承载几乎全部通过量 | D111，D129，D130，F220 |
| F222 | [平方根核的改键比较](work/doubling/transport.md)给多边同时变化时的矩阵级数上界与最大行和反平方根的边权二范数界 | A1，B244，F155，F158，F162，F208，F212 |
| F223 | [保留一种符号时的记录移动](work/percolation/shift.md)按真实条件能量增量平方严格降低熵费 | F102，F177 |
| F224 | [冻结符号能量的高斯尾](work/percolation/noise.md)在任意有界度与正紧键强图上控制给定平方后的中心项，含非负场 | B208，F102 |
| F225 | [条件圆周能量](work/percolation/plane.md)在 $N\ge5$ 用两端余长控制平均条件方差，允许有限图同向场 | B208，C7，F224 |
| F226 | [两根轴上的真实响应](work/dilation/pair.md)用转动和端点压缩读出冻结符号增温的贡献 | F175，F204 |
| F227 | [四荷的平方表测量](work/dilation/fourth.md)在三维 $m=0$ 给两份正交符号核乘积的冻结热响应上界，与端距无关 | A1，A4，B45，F226 |
| F228 | [Ising 平方场射线](work/dilation/ray.md)上的磁化比、截断二点和单键响应完全单调，给调整单点振幅的相对界 | F226，F227 |
| F229 | [一根坐标上的星能量](work/doubling/prism.md)在三维 $m=0$ 给局部估计和任意秩投影后的星能量条件方差界，含单轴平方表，$N\ge3$ 另有任意边表的条件圆周方差界 | A1，A4，B45，F224，F227 |
| F230 | [逐点的平方长度](work/dilation/star.md)使增键配分的对数比、符号二点分别为 Bernstein 函数，给一阶和二点混合导数的相对界 | C23，F226，F228 |
| F231 | [固定根转动](work/dilation/anchor.md)在真实过点次数内给局部冻结符号响应严格余量，适用于同向实场和零场两端点 | B214，D97，F129，F175，F228，F230 |
| F232 | [单轴正权](work/doubling/calibrate.md)保留几乎全部场路过点项，给真实变温所缺的记录漂移下界 | A5，A11，D97，F152，F229 |
| F233 | [按角流在真键两端合并同号荷](work/doubling/carry.md)允许已有任意标签，给同阶非齐次源比较 | 直接角展开 |
| F234 | [活动圆周的条件能量](work/percolation/circuit.md)对有限有界度图和同向平面场补齐 $N=3,4$ 的协方差算子界 | F225，同号源二阶符号 |
| F235 | [固定旧记录的热响应](work/percolation/temperature.md)把有限图同向场、任意同序正键表的全相对熵控制到单轴及至多一张活动平面的联合长度记录熵 | F223，F224，F234 |
| F236 | [两端差与非负磁窗的面积式](work/dilation/area.md)分出真二荷项，沿两端块链有单侧界，任意实表在链上有反例 | B258，B259，B261，F183 |
| F237 | [反对称积和式](work/dilation/skew.md)把原周期近邻温度上界化为两根非负列之间的读数 | B230，B255，F236 |
| F238 | [逐点删标与单圈计数](work/dilation/cycle.md)把整阵判据降到对角，普通列只支于两标号时每个固定正圈权也有逐系数反例 | F237 |
| F239 | [物理近邻列](work/dilation/column.md)在重标极限给 $\partial_\beta(\beta\chi_L)$ 及逐物理列数的检验，另有五标记反例 | F237，原单元的双角平方、低圈秩计算与整盒极限 |

## 普通自由盒定心

| 编号 | 结果 | 依赖 |
| --- | --- | --- |
| G1 | [整倍荷](work/centerstep/repeat.md)允许有荷背景，$N\ge4$、$m=0$ 时给四次谐波增压 $O(\lvert t\rvert^{3/2})$ | A9 |
| G2 | [单向平方费用](work/centerstep/cost.md)在 $N\ge5$ 控制偏移平面间的半径耦合 | A9，G1 |
| G3 | [中间频段](work/centerstep/band.md)使 G2 的指数可取任意 $\kappa<20/49$ | G1，G2 |
| G4 | [分组实根](work/centerstep/group.md)给中心化二次谐波高矩 | A9，G1 |
| G5 | [两类探针](work/centerstep/detail.md)同时控制普通读数与二次谐波的后验方差和扫描前下尾 | G4，A9 |
| G6 | [整列与三轮扫描](work/centerstep/join.md)使平面数的充分门槛降到 $321/62$ 以上，尚不能用五个平面 | A9，G5 |
| G7 | [保序输运](work/centerstep/order.md)在偏移表的同一计划上同时控制一次和四次费用 | G3，G6 |
| G8 | [五平面的两段](work/centerstep/end.md)在 $Q=19.9999$ 处理 $1\le a\le1.428$ 和 $1.85\le a\le2$ 的方差。中段尚缺 | G4，G5，G6 |
| G9 | [保序表上的角配分斜率](work/centerstep/slope.md)给普通偏移下的相对熵和费用，放大偏移时仍缺估计 | G7 |
| G10 | [固定到访数的角配分](work/centerstep/contact.md)在倍乘时有普通相对熵与原偏移斜率的误差，仍损失一次放大率 | G9 |
| G11 | [逐点交叉](work/centerstep/mosaic.md)在同一最优计划上控制任意确定子集换位后的两份相对熵 | G7，G9 |
| G12 | [高斯观测后的位移](work/centerstep/heat.md)以热流中最优费用的下降控制观测后验方差 | G7，G9，G11 |
| G13 | [直段速度](work/centerstep/velocity.md)给内插熵和端点例外集的费用上界 | G7，G9，G12 |
| G14 | [带噪声的多副本](work/centerstep/skew.md)在相邻两级精度间以反对称位移放大速度，保持整图单射 | G13 |
| G15 | [放大偏移的角配分](work/centerstep/transfer.md)使用原表普通分母抵消主副本费用，每点余量至多 $C_{\epsilon,p}t^{0.401}+\epsilon g(2pu)$ | G9，G12，G13，G14 |
| G16 | [共同参考表与五张平面](work/centerstep/center.md)在 $N\ge5$ 给零磁化化学势的对数幂界，$N\ge10$ 足以使普通自由盒沿全部整数半径固定中心收敛，新增 $10,11$，待复核 | A1，A2，A9，G6，G15 |
| G17 | [末轴的定向圈](work/oneaxis/color.md)用一个 Ising 块承载化学势体增压 | A9 |
| G18 | [有利实轴](work/oneaxis/spare.md)给奇数分量的共同参考表。$N=9$ 所需末轴转移下界仍为条件 | G15，G16，G17 |
| G19 | [长环反例](work/oneaxis/ring.md)排除在任意记录图上直接套用单色放大 | B22，G17 |
| G20 | [直接旋转二次场](work/centerstep/axis.md)把平方半径间的二次费用改善到 $O(t^{0.4757})$，尚未传至角配分 | G3，G6，G7，G9 |
| G21 | [两次代价的转移率](work/centerstep/rate.md)将一次、二次幂 $A,B$ 传到任意低于 $(A+B)/4$ 的偏移指数，现可超 $0.2155$ | G12–G16，G20 |
| G22 | [同号荷的前列根和](work/centerstep/trace.md)对有符号线性项只付总亏量与单点同号矩 | G4 |
| G23 | [全轴倾斜的单轴边缘](work/oneaxis/marginal.md)给 $N=9$ 的相对熵差条件及单点反例，仍需实际格点估计 | G15–G18，G21 |
| G24 | [单色倍乘余项](work/oneaxis/double.md)把两份同色偏移的代价拆为相对熵及给定配对后的反向颜色权 | G17，G18 |
| G25 | [局部匹配强制换色](work/oneaxis/relay.md)给颜色失衡的积分估计，仍需控制指数矩 | G17，G24 |
| G26 | [半柱桥的耦合](work/oneaxis/bridge.md)表明若自由盒有定心异常，则直段上同一梯度代价有正幂放大 | E1 |
| G27 | [整张柱的径向导数](work/oneaxis/radial.md)在隐去两轴后必须出现幂次放大 | G26 |
| G28 | [保留低维实场的两层锁定](work/oneaxis/shell.md)给柱上内块磁化与齐次场费用的更强幂 | E1，G1，G6，G27 |
| G29 | [真实半径上的低角谱](work/oneaxis/angular.md)若定心异常则有足量条件圆周图同时传角且有低能奇函数 | G27，G28 |
| G30 | [有向开迹的厄米矩阵](work/oneaxis/hermitian.md)给三轴投影后的余子式计算 | G28，G29 |
| G31 | [给定高斯边的两相位核](work/oneaxis/gaussian.md)给正测度下的能量分解，一张方格排除逐表符号 | G28–G30 |
| G32 | [只隐藏符号的滤过](work/centerstep/filter.md)给最后一层的耗散和前面各层的径向余项 | G27，G28 |
| G33 | [只留弱平面半径](work/centerstep/orbit.md)给散度平方恒等式，另有真实路的非对角上界 | G22 |
| G34 | [切口的局部算子](work/neutrality/collar.md)在边长 $R$ 的方窗只付 $\exp(CR^{3/2}\log R)$ 的代价，允许外接任意零场铁磁图 | A2 |
| G35 | [实际横向方波](work/neutrality/wave.md)比较角流与带平面数系数的化学势，允许有序点及 $N=2,3$ | B121，B122，F27，F48 |
| G36 | [任意实维分色的细分](work/oneaxis/simplex.md)使嵌套记录中端点预测的方差可以求和 | G27 |
| G37 | [对称柱的两条同端路](work/contraction/excursion.md)用反色匹配分量隔离纵向协方差的正误差 | B150，G16 |
| G38 | [频率子空间的秩](work/response/entropy.md)使四次谐波的熵幂可达 $0.37094$，二次输运代价幂可达 $0.48907$，化学势换尺度指数可达 $0.21884$ | G1，G3，G6，G20，G21 |
| G39 | [逐级取小的格熵](work/response/ladder.md)使二次场降档时一次和四次费用可共用计划，二次幂超过 $0.5048$，化学势换尺度指数达 $0.22277$ | G1，G6，G7，G20，G21，G38 |
| G40 | [单位区间费用](work/oneaxis/unit.md)将二次幂保留到除以当地四轴平方半径后的表 | G1，G6，G20，G38，G39 |
| G41 | [两端的 Hardy 估计](work/oneaxis/hardy.md)用最优计划的斜率与位移交量控制极端比值及直段熵 | G7，G13，G15，G40 |
| G42 | [按端点距离分层](work/oneaxis/level.md)在交量和热流下降有同样幂次时传递任意略小的幂。两项上界仍缺 | G12，G14–G16，G40，G41 |
| G43 | [平衡扩散上的曲率](work/centerstep/ground.md)在一端真实偏移律中给普通角 Hessian 的时间积分界 | G9，G12，G39 |
| G44 | [绕圈的有向覆盖](work/neutrality/excursion.md)把四平面换尺度的增益归约到典型段的倒退与横移矩 | B121，G6，G9，G16，G21 |
| G45 | [开路和闭圈共用时间表](work/oneaxis/cloud.md)压低可在已访点内短接的长路贡献 | G28，G29，G36 |
| G46 | [两类补边](work/contraction/gate.md)缩小全纯角速度中检验触端事件所用的图 | A2 |
| G47 | [给定两平面后的角度差](work/oneaxis/free.md)在任意小熵律下给单位相位的预测幂次 | G38，G40 |
| G48 | [全部半径记录的 Fisher 信息](work/oneaxis/force.md)在真实倾斜及其旋转下控制模长梯度 | G15 |
| G49 | [两辅助点的角词](work/oneaxis/wire.md)在细分边上保持单位相位估计 | G40，G47 |
| G50 | [带模长分母的预测](work/oneaxis/weighted.md)允许分母降到正幂的小截断值 | G40，G47，G49 |
| G51 | [三轴绝对费用](work/neutrality/triplet.md)用三倍荷控制单轴倾斜与一张平面的转动 | G18，G38，G40，G47 |
| G52 | [真实偏移的迹估计](work/response/trace.md)给逐边混合 Poisson 上界和细分边高斯尾，允许在正交平面上取不超过原偏移的条件图 | G9，转移算子 |
| G53 | [窄门上的箭数](work/response/gatecount.md)给任意确定半径表的最坏体平均高矩量级 $L^{2(p-1)}/\log L$，小熵密度不能排除汇流 | G52 |
| G54 | [两段角边](work/centerstep/strand.md)用单向箭数对数凹性和合并重数互换，定量分离弱段与强段的斜率 | G1 |
| G55 | [布朗运动的全部模长](work/centerstep/stream.md)使初始偏移在每个时刻有正确定律，并保留重采以后的增压下界 | G9，G52，G54 |
| G56 | [有限角词的局部移荷](work/oneaxis/branch.md)将相位预测和有分母的版本转到细分支链 | G38，G47，G50，G55 |
| G57 | [叶模长的演化](work/centerstep/drift.md)给放大偏移的角斜率平方与超大值的一次矩预算 | G52，G54，G55 |
| G58 | [小模长的净流尾比较](work/response/passage-angle.md)在另一偏移下用提高四轴分量吸收两个模长倒数 | G9，G52，G54，G55 |
| G59 | [四张平面的固定中心](work/centerstep/move.md)把换尺度指数提高到任意小于 $0.252414$ 的正数，给出 $N\ge8$ 任意零磁化点的自由定心，新增 $8,9$ | A1，A2，G6，G16，G38，G55–G58 |
| G60 | [对数几率坐标](work/rootwave/logit.md)保留偏移表的二次费用幂 $0.50482$ | A9，G7，G9，G20，G38，G39 |
| G61 | [高斯观测的熵耗散差](work/rootwave/dissipation.md)给对数几率表转移的等式 | A9，G15，G16，G60 |
| G62 | [多段高斯桥](work/neutrality/relay.md)按有限阶消去桥上角传递变化，保留端键 | G49 |
| G63 | [整条模长路径](work/neutrality/clock.md)用角时间的导数与净流尾直接恢复四平面结论 | G16，G54–G56，G58 |
| G64 | [固定绝对坐标](work/centerstep/shell.md)在全部条件符号层上给跨壳互信息上界 $CR^2(d+1/R)^{3/64}$ | E1 |
| G65 | [两层分别观察](work/oneaxis/observe.md)用两次高斯精度积分控制相位差预测 | G56，G59 |
| G66 | [预测迹](work/oneaxis/rank.md)给单层 Ising 的加权界、两层的合成与实际模长下的二次迹估计 | G1，G38，G47，G64，G65 |
| G67 | [双圆周外部预测](work/centerstep/horizon.md)用同时钉扎和 G66 的二次迹给普通记录的平均高谱尾 $O(k^{-0.602})$ | G47，G66 |
| G68 | [最优场增压](work/oneaxis/envelope.md)与任意熵预算的平方预测幂互换，给逐表高谱迹下界 | G38，G47，G56，G66 |
| G69 | [单层模长记录的相位差](work/oneaxis/reduce.md)足以传递角增压。三张平面还缺最优场增压严格超过 $3/2$ 的幂 | G47，G54–G59，G68 |
| G70 | [已知分量总荷](work/contraction/adapt.md)后可选余下开边率 | G46 |
| G71 | [参考态删点比](work/contraction/fringe.md)允许同时保留点和边，给 XY 异态的参考图条件 | G46 |
| G72 | [单边全纯平方](work/contraction/factor.md)给两类截断的最优常数 | G46，G70，G71 |
| G73 | [球面边核](work/contraction/mean.md)控制算术与几何平均差及一颗星的配分 | G71，G72 |
| G74 | [串并图](work/contraction/network.md)给两端几何平均和不通概率比较 | B150，G73 |
| G75 | [球面卷积](work/contraction/sphere.md)和[紧连通群](work/contraction/group.md)的最佳收缩系数 | G73，G74 |
| G76 | [单格胞反例](work/contraction/chord.md)排除用一般不通概率代替几何平均 | G74，G75 |
| G77 | [真实星形删点](work/contraction/star.md)保留邻点的余边可以同时增强，允许任意外界 | G73 |
| G78 | [保留中心方向](work/contraction/direction.md)在四分量起给逐方向加强 | G77 |
| G79 | [共同高斯记录](work/centerstep/posterior.md)将柱中各纵向切口同时降至迹至多三且保持端部四图交比 | A2 |
| G80 | [每层二点后验](work/centerstep/chord.md)把余下层空间降至一维，给交比向下波动的指数尾 | G79 |
| G81 | [同步报告真边](work/centerstep/fourth.md)以同一创新下终点场差四阶矩控制交比 | G79 |
| G82 | [正交场插值](work/centerstep/complex.md)在偶数维用带外积项和对数雅可比余项的输运界 | G81 |
| G83 | [互补输运](work/oneaxis/cayley.md)给任意逐边正交变换下两个雅可比的精确增量 | G81，G82 |
| G84 | [位移压强](work/centerstep/shift.md)给真实零场周期上一致有界确定场的严格代价与最优输运的大特征值约束 | A4，G79，G81–G83 |
| G85 | [双向导数](work/centerstep/stiffness.md)与内部位移平方互控到截面积误差 | G82–G84 |
| G86 | [后验线性响应](work/response/capacity.md)以每处割面上的后验响应给真实协方差的容量上界与非负余项 | G81 |
| G87 | [有限程逆算子](work/response/propagator.md)将两端协方差界改写为减弱跨块键后的协方差沿真实报告的积分 | G86 |
| G88 | [两次旋转](work/oneaxis/cross.md)给条件角的四阶比较 | G38，G56，G68，G69 |
| G89 | [四份同均值读数](work/oneaxis/split.md)给加权记录的分离 | G56，G88 |
| G90 | [方向次序](work/oneaxis/logit.md)将分离代价写成累计位移下界 | G88，G89 |
| G91 | [开路的去重访问](work/oneaxis/range.md)识别方向位移的总量 | G88，G90 |
| G92 | [符号双流的必经边](work/oneaxis/pivotal.md)进一步限制方向位移的有效位置 | G88–G91 |
| G93 | [微小转角](work/oneaxis/micro.md)联系大伸长和端权的变化 | G81–G83，G85 |
| G94 | [高斯读数的切向代价](work/oneaxis/raw.md)加大点场对角方差时仍可一致估计 | G82，G85，G93 |
| G95 | [弦距的两支](work/oneaxis/fork.md)给高斯输运的首项修正 | G94 |
| G96 | [球面对数成本](work/centerstep/sphere.md)有统一的转角上界和邻边能量比较 | G79，G82 |
| G97 | [连续转动](work/centerstep/arc.md)留出球面位移的四次余项和导数谱余项 | G96 |
| G98 | [测地平方成本](work/oneaxis/geodesic.md)保留 G96–G97 的估计且去掉奇异项 | G96，G97 |
| G99 | [欧氏输运的矩阵耗散](work/centerstep/dissipation.md)将中点矩阵的导数控制到边界与位移平方阶 | G81，G84，G85，G93 |
| G100 | [大伸长的软方向](work/centerstep/soft.md)与真实场对确定方向的曲率约束 | G84，G99 |
| G101 | [随机分块](work/oneaxis/disperse.md)给固定谱段的位移插值 | G82，G83，G96–G99 |
| G102 | [测地输运的曲率](work/oneaxis/curvature.md)给中点矩阵的协变导数和有限谱段界 | G98，G99，G101 |
| G103 | [空间块的 Witten 估计](work/oneaxis/witten.md)用位移二、四次量控制完整谱余项，指数依次为 $3/5,2/5$ | G79，G97–G99 |
| G104 | [只用公共柱内部](work/oneaxis/interior.md)给 $Lq\lesssim X/L+X^{4/5}Y^{1/5}$，还可只读位移超过门槛的二次量 | G79，G98，G103 |
| G105 | [异态的逐根增长](work/response/rooted.md)在 F160 条件下，$N\ge3$ 的指定行盒和具有任意低于 $71/45$ 的下幂，$N\ge5$ 还给距离平方倒数加权和的对数下幂 | A14，B78，B170，F160，G59 |
| G106 | [删去整块后](work/centerstep/hybrid.md)仍可在两端检测大位移 | G96，G98，G104 |
| G107 | [独立调节两端](work/oneaxis/area.md)时内带输运速度的 Gram 行列式有下界 | G79，G86，G103 |
| G108 | [热流与波方程](work/oneaxis/wave.md)限制异常端标签的前两个谱值，亦可选一张等强自由诱导图 | G79，G103，G107 |
| G109 | [原自由立方体的慢模](work/oneaxis/cubewave.md)在固定中心异常时有强制的跨层低谱限制 | A1，G108 |
| G110 | [交叉谱变号](work/oneaxis/alternation.md)给不同低谱值及反号次数的必要条件 | G107–G109 |
| G111 | [余四维的投影记录](work/centerstep/visible.md)逐表比较四图交比，给混合标签的方差和梯度界 | F146，G79，G107 |
| G112 | [共同内区下界](work/centerstep/anchor.md)对四维所有零场铁磁外接取同一参考，五分量仅一轴平方即可判别强分离标签 | F146，G111 |
| G113 | [平方表嵌套](work/centerstep/sandwich.md)在四维给全部坐标平方的双向密度比，在五至七维有条件版本 | G112 |
| G114 | [有符号投影](work/oneaxis/signed.md)在四维可读三轴，并保留逐点比较 | G113 |
| G115 | [只读一个子格](work/centerstep/parity.md)或含噪低维边仍有逐记录交比估计 | G111 |
| G116 | [完整自旋的乘积支配](work/oneaxis/product.md)对二至四维及有条件的五至七维给多块互信息界 | G112，G114，G115 |
| G117 | [观测隐藏角的边点积](work/oneaxis/clock.md)后，沿精度积分的内区似然梯度受共同下界控制 | G111，G112 |
| G118 | [自由盒的局部反向斜率](work/oneaxis/reverse.md)在固定中心异常时每个固定点都须有至少对数时长的齐次场磁化下降 | A14，B15，B78，F158–F160，G105 |
| G119 | [初端的有符号荷响应](work/oneaxis/concavity.md)用两个非负二次型控制负荷源改变后的中性差，反射差仍有磁化率损失 | F155，G118 |
| G120 | [反向行和须及远处](work/oneaxis/distant.md)在 $N\ge3$ 排除半径 $h^{-p}$ 的来源，$p<90/263$。$N\ge4$ 另有加强 | A14，B15，F158，F160，G28，G118 |
| G121 | [固定点的相对角零点](work/centerstep/pole.md)用局部虚旋转控制根数。若中心异常，同时有多枚根长时间反向移动 | A18，G118 |
| G122 | [各枚角零点的速度](work/centerstep/residue.md)由两份非负响应之差给出，反向部分在每处有磁化预算 | A18，G28，G121 |
| G123 | [场支撑穿孔](work/oneaxis/perforate.md)允许在固定自由盒极限上加一列远场，以终点实际磁化给出删除预算 | F158，F159，G28，G118，G120 |
| G124 | [低磁化供给点](work/centerstep/supply.md)可在整条射线上选定，角零点反向时每个供给点均远弱于所选根 | A14，G1，G28，G118，G120–G122 |
| G125 | [仿射标记](work/oneaxis/marks.md)用正场后验取稀疏表，有反向时长和同时稀释的鞅公式 | F158，G118，G123 |
| G126 | [变仿射权的两端比较](work/oneaxis/knob.md)给空轴对角及磁化的平方根型交叉估计 | F155，F158 |
| G127 | [同一张独立表的整段曲线](work/oneaxis/sample.md)在 $N\ge4$ 复现局部磁化及任意固定阶对数导数，允许删去所有靠得过近的标记 | F158，G118，G123–G126 |
| G128 | [两轴实场的优化](work/centerstep/cap.md)将负响应压到第一轴，第二轴的协方差绝对值和很小 | G118，G123 |
| G129 | [非负两轴场](work/centerstep/quadrant.md)只优化第二轴均值，若中心异常则在两轴均值可比处有长时间的反向混合协方差，且适中场点单独有贡献 | G118，G128 |
| G130 | [保总场的分块抽样](work/centerstep/cell.md)把各小盒的普通指数场集中到一点，固定窗与有限阶场响应有指数尾 | F155，G127 |
| G131 | [多表分拆](work/oneaxis/tiling.md)能使每张表的点距接近块宽并同时保留响应 | G127，G130 |
| G132 | [横向近对角的场点](work/centerstep/thin.md)承接普通自由盒的反向根响应，同一张稀疏表覆盖全部缩放 | B15，F155，F158，G123，G124，G126，G130 |
| G133 | [反向角零点的供给](work/oneaxis/debit.md)扣除标记点自身场后的必要量 | A18，G121，G122 |
| G134 | [不同供给点的配对损失](work/oneaxis/loss.md)实现反向角响应并控制同点差 | A18，F155，G122，G133 |
| G135 | [两种端场](work/sign/binary.md)在中心异常假设下限制偏转点的数目及响应 | G118，G125，G127，G129 |
| G136 | [全格弱场上的稀疏偏转](work/sign/mask.md)保留实际指数场，允许接近体积平方根的强度比 | G118，G129，G130，G135 |
| G137 | [双向偏转](work/sign/ternary.md)在 $N\ge5$ 同时压低偏转密度和横向响应绝对和 | G128，G136 |
| G138 | [交叉配对两份边界](work/sign/layer.md)把任意两份零场边界对内盒逐点对数密度比降至 $O(r^{2-\alpha})$，使平均长臂降至 $O(r^{-\alpha})$ | B78，F8，F164，F165，F210，F211，G105 |
| G139 | [有一根可用轴时的投影和开闭](work/sign/shadow.md)在允许外部正号的条件下进一步改进密度比 | F160，F165，F186，F210，G138 |
| G140 | [保留首谐波的换权](work/oneaxis/match.md)用同号极点控制其余阶的误差，可换指数、仿射和固定方向标记 | A23 |
| G141 | [固定强度的稀疏标记](work/centerstep/lift.md)同时保留横向近对角和固定根的反向响应 | G125–G127，G130，G132，G140 |
| G142 | [嵌套同向硬钉](work/oneaxis/pin.md)逼近全段弱场曲线，中心异常强迫许多次添加远钉后磁化下降 | A18，F158，G126，G130，G132，G140，G141 |
| G143 | [同时改动多块](work/oneaxis/group.md)在近对角和间距条件下控制一组硬钉变动 | G140，G142 |
| G144 | [自然间距的硬钉](work/oneaxis/mesh.md)把候选点间距提升到体积密度的负三分之一次幂，强负响应仍在 | G123，G124，G131，G132，G142，G143 |
| G145 | [低磁化两点的联合密度](work/oneaxis/joint.md)将强负响应转成两端指定方向下的对数交比 | G140，G144 |
| G146 | [独立虚角偏转](work/centerstep/orient.md)不按配分重权仍可比较放大后的标记响应 | G126，G140，G141 |
| G147 | [平缓的纯梯度偏移](work/centerstep/bump.md)在异常时必须压低根的两种荷读数 | G123，G126，G132，G141，G146 |
| G148 | [根荷插入的单步耦合](work/centerstep/cover.md)只移动一枚标记端点，给反向响应的概率公式 | G125，G146 |
| G149 | [只冻结投影的割边](work/sign/square.md)以条件磁化平方的平均控制恢复符号的费用 | E3，F210，F211，G138，G139 |
| G150 | [多副本读数](work/doubling/power.md)在 $m=0$ 给所有 $k\ge11$ 的同号荷二次增压及全格高斯尾，$N\ge4$ 只须 $k\ge6$，允许近邻两端 | A1，A9，E1，F233，G1，G38 |
| G151 | [一张平方表的星能量](work/doubling/screen.md)用正多项式和两次分部在 $m=0$ 给任意权估计误差的高斯尾 | B45，F224，F229，F232，G150 |
| G152 | [冻结核改温](work/doubling/tilt.md)在 $m=0$ 给两个方向的相对熵指数矩，含任意秩活动块星权与符号、圆周的逐边权 | B45，F224，G151 |
| G153 | [两份条件角反向扰动](work/percolation/exponential.md)在有限有界度图上给任意边权的条件圆周高斯尾及改温熵界，允许同向平面场 | F224，F228，F234，F235，G152 |
| G154 | [任意秩条件星能量](work/percolation/rank.md)在有限图任意有界场有逐点权费用，余维至少五时无损 | B207，B208，F224，G151–G153 |
| G155 | [同一张表的冻结实场增压](work/percolation/window.md)对全部非负场同时给平方根差的尾界，传至旧真实记录上的弱侧磁化率下界 | A2，A14，A15，F18，F55，F80，F224，F228，G153 |
| G156 | [冻结短连接](work/percolation/bridge.md)在零磁化发散点允许温差 $R^{-3/2}$ 和固定倍数自由盒，磁盒和相对损失由 $l/R+sR^{3/2}$ 控制 | A3，A4，B45，B168，F63，F65，F224，G153，G155 |
| G157 | [同时控制全部事件](work/percolation/event.md)在冻结 FK 图上允许按实际记录更改开边赔率，负对数根号差由指数尾控制 | B45，F224，G151，G155 |
| G158 | [固定原表的退火指数质量](work/percolation/mass.md)在零磁化发散点及有序纯态的横向给出极限与弱侧上界，活动一轴或两轴 | A2–A4，B45，B119，B166–B168，D43，F63，G155，G156 |
| G159 | [平层公式](work/percolation/tube.md)使退火指数质量在有序纯态方向转动下不变 | B156，B157，G158 |
| G160 | 有序点[固定斜向记录](work/percolation/slant.md)后在任意幂的场强上仍保留原投影磁化，弱侧退火质量比任意幂小，允许完全横向 | A2，B45，B156，F224，G155，G159 |
| G161 | [纵轴区域分离](work/percolation/longitudinal.md)并在有限周期图上以转角换取条件符号图的逆温余量 | B45，B152，B153，B155，G160 |
| G162 | [给定其余分量后在三维钉远壁](work/percolation/pin.md)给有序点的纵向振幅上自由符号长路，$N\ge3$ | A3，B72，F158，G161 |
| G163 | [圆周远壁比较](work/percolation/arc.md)从一根空轴沿小角解析延拓，给中央第一分量的整表耦合 | B72，F158，G162 的远壁定义 |
| G164 | [斜场周期记录](work/percolation/needle.md)在全部 $N\ge2$ 给小投影下的自由长路，补齐 G162 的圆周情形 | G161–G163 |
| G165 | [两条长路的近点](work/percolation/mesh.md)在任意零场发散点用多条互离盒链保证指定距离内的局部连接 | B45 |
| G166 | [细长方柱内的合并](work/percolation/pass.md)给可局部耦合的粗边和不增的失败概率上界 | F77，F79，G162，G164，G165 |
| G167 | [纵轴平层的严格冻结有序](work/percolation/order.md)允许固定扣去振幅及逆温余量，故任意方向退火质量在左邻域为零，圆周取 G164 | B156，G159，G161，G164，G166 |
| G168 | [两类带场符号簇的合并](work/percolation/merge.md)用纵横均值的有序差控制斜轴记录与横向二次矩的协方差 | B152 |
| G169 | [任意非横向投影](work/percolation/incline.md)在每个有序点的冻结符号和平层临界逆温都严格较小，两者随投影不增，在趋横时都回到原值，全部 $N\ge2$ | B153–B156，G161–G168 |
| G170 | [横向最小记录的逆矩](work/percolation/transverse.md)在二、三分量有序点给全正交壁上的代价严格小于一次幂，利用递减倾斜不降低纵向磁化 | B45，B72，B167，B168，F60，G165，已有整盒同点耦合 |
| G171 | [投影趋横时的平层尺度](work/percolation/width.md)在二、三分量有序点至多为投影倒数的拉伸指数，逆温与振幅都有同类余量 | B156，G161，G164–G167，G169，G170 |
| G172 | [条件磁化比的分部](work/percolation/picone.md)在两轴正场把任意改弱分为非负项，原温记录上控制逆比及其空间差 | A11，F181，F224 |
| G173 | [响应权与损失权](work/percolation/bias.md)在任意有限图上随机支配局部权，只比较给定其余分量后的一轴绝对值 | G172 |
| G174 | [可见符号簇的停止](work/percolation/stop.md)允许任意递减簇权，用同簇未触壁二阶矩消去冻结弱侧估计的跨壁项 | A4，B45，F63，F129，F130，G156 |
| G175 | [冻结磁化率的温差积分](work/percolation/span.md)在零磁化发散点无穷大，盒和上指数异于 $3/2$ 时有倒数阶上极限下界 | A4，F63，F129，F130，G155，G156，G174 |
| G176 | [留盒开路的步数](work/percolation/step.md)给全部有限分量零磁化发散点的冻结弱侧 $\Xi_\delta\gtrsim1/\delta$，全格短连接的相对总损失为 $O(\sqrt{\delta X_l})$ | B45，B244，B258，B260，F63，G156，原单元的轴向盒平均 |
| G177 | [有场表上的全部开路](work/percolation/field.md)按同号二荷控制改弱增压损失和轴外正场的冻结磁化率，保留真实记录似然项 | A11，G176 |

## 表面压强和两种阈值

| 编号 | 可用结论和适用范围 | 依赖 |
| --- | --- | --- |
| H1 | [逐个接缝角根](work/rootwave/inertia.md)在物理首根以内随虚场振幅有序，给接缝荷绝对值的似然比序 | B132 |
| H2 | [两半互补荷源](work/rootwave/liouville.md)在强度 $L^{-2}$ 给单个二次幂周期盒的一维变分极限 | A7，B75 |
| H3 | [序号与边长同阶](work/rootwave/angles.md)时得到接缝角根的极限密度 | B29，B54，B132，H1，H2 |
| H4 | [首根振幅下的总修正](work/rootwave/loss.md)在有序紧区间严格为负，与第二位起各固定序号的正修正区分 | B13，B41，B97，H2，H3 |
| H5 | [两半互补单荷的表面首项](work/rootwave/shore.md)在 $h\to0,\ L\sqrt h\to\infty$ 给出 $8\sqrt{2\rho m}$ 的归一化极限 | A7，B16，H2 |
| H6 | [面积以下的全部角根尺度](work/rootwave/tail.md)给序号小于边长阶及介于边长、面积之间的渐近式，有序点可取物理首根 | B29，B132，H1，H3，H5 |
| H7 | [表面压强](work/rootwave/surface.md)在全部偶宽有极限，$\Sigma(h)/h^2$ 发散等价于 $\beta\in\mathcal D_N$，$\Sigma(h)/\sqrt h$ 极限为正等价于有序 | A6，B55，B62，H2，H5 |
| H8 | [面积谱](work/rootwave/area.md)使互补单荷的纯虚根和首根以内的角根共用一份极限测度 $\Gamma_\beta$，支持触零识别发散，有序时有平方根首项 | A6，H1，H3，H6，H7 |
| H9 | [表面压强的对偶上界](work/rootwave/upper.md)给 $e(\Sigma/9)\le32P/9$，$P$ 为同强度实场增压 | H5，H7 |
| H10 | [撤去反荷](work/response/release.md)在任意有限图控制净流增压及导数。发散点有 $h\Sigma'(h)\gtrsim J(h)\gtrsim h$ 和面积谱负一阶矩发散，若 $m=0$ 则 $\Gamma_\beta([0,t])\gtrsim t^{90/61}$ | A4，A16，B62，B146，E1，H7–H9 |
| H11 | [只沿接缝铺盒](work/response/face.md)在零磁化发散点以各尺度的零场二点下估 $\Sigma$。$N\ge3$ 给 $\Sigma(h)\gtrsim R\min(X_R^{-8/3},h^{16/11})$，XY 给 $\Sigma(h)\gtrsim h^{8/9-\epsilon}$ | A15，B118，B119，B142，F19，H10 |
| H12 | [同一层上的转角与温导](work/pressure/kinetic.md)把最近邻点积差写成单点球面热核的正权积分，也给互补源在真实接缝变温时的公式 | B11，B146，H7 |
| H13 | [相邻两半的矩阵束](work/rootwave/pencil.md)统一压缩普通虚根、接缝角根、互补单荷根及实场穿面曲率 | H1，H6–H8，H10 |
| H14 | [近源和远源的反向比较](work/rootwave/reverse.md)给 $\Sigma\lesssim_\gamma J^\gamma (P/g^{-1}(P))^{1-\gamma}$，$0<\gamma<1/9$，发散点用小场 | B139，H7，H9，H13 |
| H15 | [穿面曲率的常数及积分](work/rootwave/moment.md)给 $4J\le\Sigma$，可和及有序点的极限比分别为 $4$ 及 $16\sqrt2$ | H5，H7，H9，H13，H14 |
| H16 | [共轭棋盘的八种条带](work/response/stripe.md)给任意正实场的局部窗每点增压误差 $C\Sigma(h/2)/L$，同阶控制各阶对数场导数、复场及平滑的根计数 | B62，B75，B147，B148，H7，H9 |
| H17 | [体积谱与窗口首根](work/response/count.md)给 $\sigma([0,h])\lesssim\Sigma(h/2)^{3/2}$，$L^2\Sigma(h/2)$ 充分小时任一局部振幅表的首根大于 $h$。发散点有 $\limsup_{h\downarrow0}h^{-32/33}\Sigma(h)>0$ | A5，B29，H8，H11，H16 |
| H18 | [同一零场半径的三个读数](work/response/ratio.md)给 $h_L=(L^3X_L)^{-1/2}$ 时 $(L^3P(h_L))^{3/2}\lesssim1+L^2\Sigma(h_L)\lesssim1+L^3g(1/L)$。四点全尺度 Wick 会使三者在正密度尺度上同时大 | A4，B3，B148，H9，H16 |
| H19 | [实场镜像](work/rootwave/mirror.md)在任意对称图上以同强度两端横核的带权积分控制撤去一侧实场的代价 | H7，H9，H10，H13 |
| H20 | [横核一次矩的实窗上界](work/rootwave/box.md)给体压强和局部窗每点误差的 Mellin 比较 | B113，B146，H9，H13，H15，H16，H19 |
| H21 | [一次矩与复场](work/rootwave/cut.md)给有限窗的首根和体根计数，允许读较小场 | B75，B139，H17，H20 |
| H22 | [正场中一类荷的计数](work/rootwave/coin.md)将逐点体根上界改用同一场的纵横差一次矩 | B29，B75，H16，H17，H21 |
| H23 | [同号三阶式](work/rootwave/triangle.md)以 $J_D^{3/2}+(hM)^3$ 控制体根的三次矩，发散点可去掉后项 | B15，B146，H17，H22 |
| H24 | [在正场撤掉一盒](work/rootwave/hole.md)得到小窗的面积误差和极小根的对数权 | B62，B75，B139，B148，H20，H22 |
| H25 | [接缝角根的热迹](work/rootwave/laplace.md)给互补荷源增压和真实横向一次矩的共同正测度 | H7，H8，H10，H13–H15 |
| H26 | [两半荷源移动](work/rootwave/slide.md)给重叠层数离散凸性，单缝 $C=\Sigma/2$ 满足 $e(h C'(h)/2)\le P(2h)$ | B62，B169，B170，H7，H9 |
| H27 | [相邻两层加高斯噪声](work/response/pairseam.md)给每步后验均值差平方积分 $hM-P$，把最近邻热响应归到零场单层函数，误差为同阶熵率 | B2，B3，H12 |
| H28 | [相对角根分配](work/contraction/share.md)把角根分到另一端的各个场腿 | B139，B150 |
| H29 | [穿越响应谱](work/contraction/cross.md)沿定积与定比曲线分别给纵横和差的正混合 | B150 |
| H30 | [相邻两层的联合观测](work/response/pairmode.md)对所有跨层矩阵元给同一半正定余项与迹积分预算 | B3，H27 |
| H31 | [层 Markov 响应](work/response/pairfilter.md)将后验梯度平方的两个区间积分写成相邻层衰减，给竖向磁化率导数下界 | H27，H30 |
| H32 | [有序块磁化的负矩](work/rootwave/chaplet.md)和方向估计去掉原有的小幂及对数损失 | A12，B39，B40，B182–B184 |
| H33 | [同面实场与化学势](work/rootwave/termination.md)给开路和剩余分量谱隙的比较 | B139 |
| H34 | [非零实场的复邻域](work/rootwave/biased.md)在同一平面放入实化学势 | A6，B170，H33 |
| H35 | [剩余轴层谱](work/rootwave/loaded.md)给 $N\ge3$ 倾斜开路的谱读数 | B178，H33，H34 |
| H36 | [前两项逆矩](work/rootwave/ledger.md)约束带偏移的谱重 | H12，H34，H35 |
| H37 | [移动的化学势](work/rootwave/moving.md)在 $N\ge3$ 有序点、$\mu/\sqrt h$ 有有限极限时给剩余轴的缩放层谱 | A7，B170，B178，H34–H36 |
| H38 | [化学势接触面](work/rootwave/facet.md)若有不同的荷斜率，磁化上界的平方关于荷严格凹 | B178，B190，B197，H34 |
| H39 | [额外正交场](work/rootwave/spare.md)在 $N\ge4$、$\mu>0$ 只给二次增压 | B188，H33，H36 |
| H40 | [随机正交场](work/rootwave/noise.md)可生成具有任意符号的二次扰动 | H34，H39 |
| H41 | [同层二点](work/rootwave/portrait.md)给磁化平方关于荷及正交读数的联合凹性，严格性限有有限支撑斜率的相应弦 | H38，H40 |
| H42 | [周期脉冲](work/rootwave/pulse.md)用时间原函数平方控制任意固定周期的场差 | H36，H38 |
| H43 | [错层正交二点](work/rootwave/lag.md)保留接触面的联合凹性，未给一般错层严格性 | H38–H42 |
| H44 | [加入相邻时间层](work/rootwave/neighbor.md)对 $N\ge4$ 保留接触面的平方凹性和荷方向的严格性，允许三个格轴的最近邻能量 | H34，H39–H41，H43 |
| H45 | [两个纵向标签的经线根](work/rootwave/meridian.md)给有场三点逐项估计 | A3，B150 |
| H46 | [多个标签的根移动](work/rootwave/compass.md)给场强导数的总量限制 | B150，H45 |
| H47 | [固定一端后的两条场路](work/rootwave/junction.md)约束逐键热响应 | H45 |
| H48 | [三分量零磁化温度](work/rootwave/third.md)补齐接触面上的正交扰动 | H40–H44 |
| H49 | [正化学势下正交实场](work/rootwave/quiet.md)在 $N\ge3$ 任意温度无一次项。三分量接触面的相同结论也覆盖有序温度 | H33，H34，H39，H41–H44，H48 |
| H50 | [一层试探的定量界](work/rootwave/escort.md)让正交增压至多为 $C_\mu a^{4/3}\log^{4/3}(2/a)$ | H33，H34，H39，H42，H49 |
| H51 | [逐块熵](work/rootwave/equator.md)在所有 $N\ge3$ 有序紧段给 $g(2\mu)-4g(\mu)\gtrsim\lvert\mu\rvert^3$，包括对偶严格三次下界 | A12，B39，B40，B183，B184，H32，H33 |
| H52 | [降场后条件角的横谱](work/rootwave/budget.md)给有序点降场时保留一根横向模式的相对熵界 | A7，B15，B182 |
| H53 | [有序相相对熵的精确分配](work/rootwave/entropy.md)外记录和条件角分别有 $N-2$ 份和一份首项，含冻结角磁化展开 | A7，A12，B18，B31，B39，H52 |
| H54 | [倾斜时的剩余轴](work/rootwave/yukawa.md)在 $N\ge3$ 有序点给三维 Yukawa 极限及带权端点三维极限 | A7，H34，H35，H37 |
| H55 | [同面联合增压的实场导数](work/rootwave/dyad.md)在正实场为普通导数，零场沿右侧读数 | B237，H34 |
| H56 | [时间频带](work/rootwave/band.md)控制有序点上同面场比偏移平方小一幂时的正交谱 | A12，B237，H33–H36，H51，H53–H55 |
| H57 | [小同面场下三维谱](work/rootwave/fine.md)确定此尺度上有偏移的平面外极限 | A7，B237，H54–H56 |
| H58 | [不同偏移的记录熵](work/rootwave/compare.md)给出有序区两份平面外记录的相对熵下界，含显式三次系数 | H34，H53，H56，H57 |
| H59 | [化学势三次余项](work/rootwave/cubic.md)在任一有序点、$N\ge3$ 给 $g(r)-\rho r^2/2$ 的三次系数下限至少 $(N-2)/(12\pi)$ 及对偶界 | B182，B184，B237，H32，H51，H55，H57，H58 |
| H60 | [三个边向的慢变偏移](work/rootwave/fold.md)在所有温度有二次上界，无须偏移为梯度 | H33 |
| H61 | [平面内横向谱](work/rootwave/active.md)在偏移与场的平方根同阶时给有序点三维极限 | A7，B170，H34，H54，H60 |
| H62 | [正荷插入](work/rootwave/insert.md)在定向作用下给局部两荷均值乘积的磁化上界 | B139，B170 |
| H63 | [同面两荷源的非线性变分](work/rootwave/characteristic.md)在有序点允许任意连续严格正周期源及固定化学势比例，含有限阶场导数 | A7，H60–H62 |
| H64 | [小熵时的不变块平方](work/rootwave/inherit.md)把有序零场两点的块平均传给相近的平移不变正概率 | A7，A12，B183，H32 |
| H65 | [平面外的谱平均](work/rootwave/aperture.md)给略大偏移下正交轴块平方的定量上界 | A7，B237，H35，H36，H54–H56 |
| H66 | [只在条件圆周撤去偏移](work/rootwave/withdraw.md)保留实际平面外记录，得到联合磁化的首修正下界 | A7，B171，B237，H34，H52，H55，H56，H64，H65 |
| H67 | [联合增压的三次项](work/rootwave/coefficient.md)在任一有序点给全比例的精确系数，含化学势、共轭及同阶场磁化展开，不含分支端点一致性 | B170，B182，B184，B237，H32，H55，H59，H64–H66 |
| H68 | [真荷相位](work/threshold/phase.md)在固定有限截面上用一层高斯场读出本征函数相位梯度的能量上限 | A12 |
| H69 | [真空转移上的预测](work/threshold/energy.md)将归一化的桥内梯度积分精确化为两倍荷能，并给相对熵界 | H68 |
| H70 | [低秩投影](work/threshold/block.md)在零磁化点用分离块的熵限制少数方向承担的荷 | A1，A6，E1，G138，H69 |
| H71 | [完整绕圈与过点回段](work/threshold/winding.md)在 $N\ge3$ 用一根正交轴分开化学势真实温度响应，给阈值和重入的两种积分条件 | B118，D97，G9，H51 |
| H72 | [单点标记的实根](work/threshold/marker.md)将绕数增压的温度导数分为一次标记、正交钉点差和二阶余项，零磁化时标记有小参数界 | E1，F152，G6，H33，H51，H71 |
| H73 | [两端真实度数](work/threshold/endpoint.md)在 $N=3,4$ 的无磁化点附近给每次非空标记的严格正余量，未控制正交钉点差 | A2，H71，H72 |
| H74 | [化学势固定窗](work/threshold/window.md)在标记稀疏时将二次项分解为接到窗边的真实同号荷混合和二阶余项 | H71，H72 |
| H75 | [按整圈标记](work/threshold/palm.md)保留固定度数及过窗绕数的阶乘尾，给标记过点下的一圈主项 | H71，H72，H74 |
| H76 | [星的放大与边界实根](work/threshold/scale.md)给全分量单次标记的回段损失严格处于零和二之间 | H72–H74 |
| H77 | [矩阵铅笔与头两个根](work/threshold/pencil.md)在 $3\le N\le10$ 的无磁化点附近把回段损失压到严格小于一，尚余正交钉点差 | F65，F172，H71–H74，H76 |
| H78 | [反射交换两端标签](work/threshold/cylinder.md)在 $N\ge2$ 的发散集邻域给贯通一荷过根部分的严格星增益，未处理绕开部分 | A2，A5，B214，F173，F183 |
| H79 | [柱上的命中密度](work/threshold/density.md)沿全偶宽以正极限判别有序，零磁化时有幂上界 | A2，B19，B31，E1，G6，H78 |
| H80 | [一荷开迹的两点矩阵](work/threshold/bridge.md)有余弦双曲主项与半正定余项，系数取自磁谱首原子 | H78 |
| H81 | [真空层二次响应](work/threshold/susceptibility.md)及最近邻差的二次响应都下控贯通开迹的过点率平方乘截面积再除以谱隙 | B68，H78，H80 |
| H82 | [正交实场变化](work/fieldpower/speed.md)控制全体横向两窗零点倒数的总变差及各阶横向荷根号差，$N\ge3$ | A2，E1，F158 |
| H83 | [场腿桥的真实点集](work/fieldpower/trace.md)在同阶假设下迫使初始角图限制到迹的算子范数至少为常数乘 $R^{3/8}$ | A5，B43，B251，D112 |
| H84 | [有限实窗撤场](work/fieldpower/local.md)用角矩权与倒根总速度比较横向高荷，只损耗窗口方差和两个零场行和 | H82 |
| H85 | [局部场腿桥](work/fieldpower/finite.md)在零磁化点把方差一实窗四次亏损压到零场行和的 $16/5$ 次和，立方窗上为 $C(X_R/R^{9/8})^{8/5}$ | A2，A5，B20，B43，B249，H18，H84 |
| H86 | [非齐次双端](work/fieldpower/window.md)在磁盒和至多 $R^{9/8}$ 阶而四次亏损有正下界时，迫使零场二、三荷同时达到上界量级，全部 $N\ge3$ | B21，B35，B43，B47，B57，B69，B71，B84，B249，B251，H84，H85 |
| H87 | [未改场的初始角表](work/fieldpower/origin.md)在 H86 条件下给零场真实桥上的算子下界 $R^{3/8}$，并允许假设和结论都损失任意小幂 | B43，E3，H83–H86 |
| H88 | [正交补两枚标记](work/fieldpower/marked.md)去掉最后一步即精确还原单点及两点的前缀，H87 条件下迫使实际表上有大量高水平点对的加权贡献 | B20，B43，B202，H85–H87 |
| H89 | [同窗两桥的公共占用](work/fieldpower/overlap.md)在 $N=3,4$ 的 H87 条件下至少为 $R^{3/8-o(1)}$，并得确定权的远距响应下界 | A5，H85–H88 |
| H90 | [五比十一的必要条件](work/fieldpower/record.md)在 $\beta_*$ 对全部 $N\ge3$ 给一、二、三荷的共同上指数及 H87 的尺度列，条件为磁化幂在全小场同阶到任意小幂 | A2，A5，B148，H84，H87–H89，原单元二荷时间下界 |
| H91 | [柱上定荷态](work/threshold/null.md)的正交轴差来自有限张实根，倒根和在非负窗上超可加 | F65，H79，H80 |
| H92 | [相邻荷的根表](work/threshold/adjacent.md)用一次相邻首态跃迁控制全表倒根距离 | H91 |
| H93 | [定荷降一阶](work/threshold/rotation.md)用整体转动识别带横轴奇性的首态并给平方核上界 | H33，H91 |
| H94 | [贯通线换色](work/threshold/exchange.md)把相邻定荷的正交轴变化分成符号图上的两个正项，热比较另有记录变化 | B214，H74，H91，H93 |
| H95 | [定荷曲率与两份记录熵](work/threshold/overlap.md)受同一张振幅表上两条符号路的平均访问交叠控制 | H94 |
| H96 | [正荷长波的有限窗](work/threshold/wave.md)在任意有号横窗给真实混合二次场的时间平均下界 | H93，原单元定荷长波 |
| H97 | [单点磁隙](work/threshold/facet.md)在任意固定化学势下迫使体增压有同侧仿射段，先取宽度极限后读谱，所有 $N\ge2$ | 原单元定荷转移、压强及实锥场 |
| H98 | [两平面同偏移](work/threshold/support.md)在 $N\ge4$ 将升荷磁谱支撑传给余轴，无右侧仿射段时余轴的真实退火时间质量等于化学势 | H94，H96，H97 |
| H99 | [带荷柱的中性奇局部试验](work/threshold/odd.md)在宽度极限的谱支撑受一根实余轴控制 | H97 |
| H100 | [正密度的单根余轴](work/threshold/lower.md)对全部 $N\ge3$ 有 $\mu\le\tau_U\le\mu+m_+<3\mu$，排除相应右仿射段后下界取等 | H97，H99 |
| H101 | [带荷柱的冻结自由平层](work/threshold/slab.md)由有限窗的退火二点精确恢复余轴时间质量 | G159，H99，H100 |
| H102 | [交替正交脉冲](work/threshold/alternate.md)使余轴增压在三分量也有对数平方损失的二次界 | H33，H39，H42，H50 |
| H103 | [三向偏移的频率比较](work/threshold/frequency.md)在零磁化点给任意变动表的上界与正同面小场下界，按零频邻域的谱质量另计损失 | A2，E1，F27，H60，原单元的体刚度与随机反射 |
| H104 | [守恒流的周期补合](work/threshold/closure.md)在任意温度与固定周期偏移给严格零场体极限和撤场等式 | H60 |
| H105 | [自由盒中的无散拼接](work/threshold/laminate.md)在零磁化点将任意变动表的下界延至严格零场，固定非零波数的二次式余项多一个正幂 | H103，H104 |
| H106 | [大角响应的可见流截断](work/fieldpower/cut.md)在 $\beta_*$ 及磁盒和上指数 $9/8$ 的相应列上，去掉 $L_i\ge R^{-t}$ 的通量只付负幂，$t<35/144$ | 原单元的可见旋转流、同表和差及指定配对逐边界 |
| H107 | [两臂的零场预测](work/response/predict.md)用中心层及稀疏点表，整段时间共同付一次条件熵，梯形平均的倍距差余项非负。另有只用有限零场条带的规则 | H27，H30 |
| H108 | [温差 $O(h^{2/33})$ 内的共同检验](work/response/partition.md)若阈值分离，同一点上所有间距至 $c r^{3/8}$ 的分组预测都有大正响应。有限有序右端另迫使增压比无界 | A5，B2，B3，H30，H107 |
| H109 | [平移不变外腿的移入](work/fieldpower/outer.md)对全部有限 $N$，只用零场 $\beta_*$ 的二荷比 $\theta_r$ 控制邻温真实场 $c_2/M^2$ 和周期两根均匀腿，$r$ 可至温差、场与周期倒数之和的固定负幂 | E1，原单元的三角式、临界轴值与弱腿时间矩 |
| H110 | [真实邻温的响应](work/fieldpower/thermal.md)在全分量给临界磁化下界增益 $\Theta(h)^{-6/11}$。二至四分量还给一次倒数的局部 Lipschitz 常数 $C\Theta(t)$。XY 有幂降，其余需要零场比值输入 | A5，B3，G177，H90，H109，原单元的倾斜投影与全方向荷比 |
| H111 | [留盒步数的二荷比](work/percolation/envelope.md)在 $\beta_*$ 可用此前任意一档，得到冻结弱侧 $\delta\Xi_\delta\gtrsim 1/q(\lfloor\delta^{-1/2}\rfloor)$ | G176，H109，原单元的弱腿一次矩 |
| H112 | [冻结弱侧的指数质量](work/percolation/time.md)在 $\beta_*$ 给退火质量上界 $C_\epsilon\delta^{\max(1/p,2/3)-\epsilon}$。$p$ 为临界二荷时间上指数。定表平均距离可用 $1/m(R)$ 温差 | F65，G156，G158，G159，G176，H111，原单元的全阶弱腿时间及真实速度 |
| H113 | [真实磁化率的两种倒数界](work/pressure/envelope.md)给全分量临界 $M(h)\gtrsim h^{5/11}/\Theta(h)$，相应零场 $11/6$ 次倒数的温度连续模及压强曲率版本 | A11，B9，H18，H109，H110，[邻温对数比较](work/disorder/thermal.md) |
| H114 | [横向各阶荷的改键界](work/fieldpower/bond.md)对每个固定阶用删一个根后的系数保留真实低阶荷，局部移一枚角标签至多付线性阶数 | A6，F222，H82，[两表逐根式](work/disorder/profile.md) |
| H115 | [邻温固定阶荷的传递](work/fieldpower/reach.md)在 $N\ge3$ 用临界磁化控制真实横向荷及共同鬼点的原格二点与二荷 | B249，E1，H82，H109，H110，H114 |
| H116 | [任意大小观测盒](work/fieldpower/cell.md)把场与温差误差控制到 $M_*(t)\log(2/t)/\sqrt{X_r/r^3}$，只用临界盒平均，在弱轴值胞直接普通配对 | H109，H115，原单元的首个倍增距离及弱腿时间矩 |
| H117 | [邻温的可变盒连续模](work/pressure/modulus.md)用所有半径的临界数据给 $N\ge3$ 的磁化、磁化率下界及跨发散集的倒数幂界 | A11，H109，H110，H113，H116 |
| H118 | [单列五比十一同阶](work/fieldpower/single.md)时全部 $N\ge3$ 在温差 $O(t)$ 的无磁化温度都有零场盒和 $R^{9/8}$ 阶至多损失四次对数，$R=t^{-16/33}$。三阶同窗双边界可在真实正场小区间传递 | A5，B24，B34，B251，E1，F166，H82，H115，原单元的反射范数 |
| H119 | [固定增压与观测半径](work/response/contour.md)下两臂预测的有号温度积分，阈值差迫使加权下界 $3/16$ 倍对数，正测度的发散点迫使 $R^{1/8}$。有限有序右端另给 $7/142$ 倍对数 | A1，A4，A5，A14，B3，B24，H107，H108，H118 |
| H120 | [一层立方边界的真实预测偏差](work/response/hollow.md)用实场标记路恢复一阶项，配合任意固定高矩和最大相关估计两盒误差 | A3，A4，E1，F155，H118 |
| H121 | [每档一次盒边界预测](work/response/sphere.md)允许计算每个预测值时留空半径 $\sqrt r$，总误差 $O(P)$。阈值差的短温段选点可留空 $c r^{9/16}$，直接在全格计算 | B3，H108，H119，H120 |
| H122 | [只读盒外的测试](work/response/exterior.md)用两点条件多项式估计场的任意固定阶修正，读数本身与场强和场向无关 | A1，H120，原单元的同向背景次高斯界 |
| H123 | [盒外概率核](work/response/channel.md)在零场对任意 Gibbs 态精确，在增压至多 $C R^{-2}$ 的齐次场下有任意逆幂全变差精度。仅用两处定厚壳可恢复半径 $R^a$ 的整盒，$a<2/5$，也可对阈值及重入用同一个壳上测试 | H119，H122 |
| H124 | [同时略去温度与磁场](work/response/parameter.md)在任意边界下以同一概率核恢复半径 $R^a$ 的盒，$a<1/3$，条件全变差误差为任意逆幂。长短键检验每个 $R$ 只剩一个与温度和场均无关的函数 | H119，H122，H123 |
| H125 | [同一有限周期图上的有号积分检验](work/response/finite.md)允许边长为观测距离的固定大幂，阈值差取 $u=(L/R)^3$，有序退去取 $u=1/R$ | A14，B3，E1，H109，H119，H123，H124 |
| H126 | [有限周期零模](work/response/offset.md)用两盒反射与实场球面网。对有序退去，位移取两盒差，保留 $u=R^{-2}$，边长只须 $C R^2$ | H119，H123，H124，H125，原单元的有限周期红外界 |
| H127 | [阈值间有无可和点](work/response/alternative.md)均可去掉温度权。遇到可和点只用 $C R^2$ 周期，全段发散时用单分量投影耦合取 $R^{39}$ 周期 | A5，A14，B3，D17，E1，H125，H126，原单元的二次输运 |
| H128 | [首次到达赋权](work/occupation/arrival.md)对任意固定有限 $N$ 的指定普通桥，实际访问次数、不同点数、时间三者的正矩及截断均可比，允许到达时选权 | 原单元的指定配对单边重数、逐次接纳与普通链时间密度 |
| H129 | [真桥远盒的镜面比较](work/occupation/mirror.md)在 $\beta_*$、$N\ge3$ 的二荷纪录上，观测盒与外距同阶时，任意端距及合点的实际到达概率和全部正矩双边，无 Wick 假设 | A3，H128，原单元的两团指定磁腿与真桥占时 |
| H130 | [远处局部降键与桥扣量](work/occupation/operation.md)得到两种随机终图的实际损失及原表冻结损失的上界，分离真实改键的余图能量项 | A3，B123，G176，H129，原单元的时间衰减生成元 |
| H131 | [三访中间切口](work/targetclock/middle.md)在四分量把三访的上界降到一访矩阵乘积，得到真实星形调温时的一访行和控制 | 原单元的指定桥染色、带标记的半径导数及两块振幅格条件 |
| H132 | [四分量真实改键](work/targetclock/window.md)在三个距离同阶的二荷纪录上给 $c/\sqrt{m_R X_R}$ 的局部温差，以及真实周期一访行和反平方根的斜率界 | A11，H131，原单元的真桥小盒矩及弱腿矩 |
| H133 | [稀疏星的过点部分](work/targetclock/sparse.md)在三、四分量给实际增键时过点命中权的正导数，未控制绕行 | F183，H131，H132，原单元的带标记半径导数和真桥占时 |
| H134 | [增压带的有号斜率](work/thresholdshell/slope.md)只要左端发散且全段无磁化，温度检验带 $Rh^2/u$ 权即可在 $R^{3/2}$ 乘至多一次对数的周期取二进正下密度 | A5，A6，A14，B27，D17，E1，H124，H125，H126，H127 |
| H135 | [四倍周期](work/thresholdshell/period.md)足够检验从发散到可和及从有序到无磁化，增压取 $K R^{-2}\log^2 R$ | B28，H125，H126，H127，H134 |
| H136 | [两张隔离壳](work/thresholdshell/guard.md)给盒平均范数的周期误差，在全段发散逐档无权检验中可取 $R^{20}$ 周期 | A6，B28，E1，H127，H134，原单元的实轴比较、扭转及二次输运 |
| H137 | [四倍周期同一积分](work/thresholdshell/common.md)对正测度无磁化发散点给正下密度上的 $R^{1/120}$ 增长，有序内部平方根修正也会使该项增大 | A5，A7，A12，A14，B28，D17，H123，H124，H125，H126，H127，H134，H135 |
| H138 | [一层自旋的逐温度判别](work/thresholdshell/layer.md)对 $\mathcal D_N\cap\{m_*=0\}$ 上每一点都有指数小误差。用远处一片观察面可让归一化期望差趋于该集合指示 | A1，A5，B24，B28，D17，E1，H124，原单元的实场次高斯界 |
| H139 | [双向有限周期检验](work/thresholdshell/equivalence.md)把阈值重合及无重入同时换成一个 $4R$ 周期、单一增压、有限温度表上的量。成功时上极限至多零，失败时某个紧区间下极限至少 $7/142$ | A1，A14，H124，H125，H137，H138 |
| H140 | [三类短表](work/targetclock/chart.md)在非齐次铁磁图上控制任意固定阶的分离多点，另需初态选出的一组轴距普通二点下界 | 原单元的反射谱锥、荷交换、逐腿权与二荷包络 |
| H141 | [二荷尺度真实改键](work/targetclock/reserve.md)在二至四分量保持短表，盒内各键可任意改动 $c/(t^3 B(t))$。全分量在短表控制下有任意固定阶的加权占时界 | F169，H128，H140，原单元的时间切口 |
| H142 | [盒外两端](work/targetclock/distant.md)在三、四分量任意三处合格尺度，真实改键 $c/(t^3 b_t)$ 后仍有逐点一访双边，普通二点的相对变化至多 $C b_R^2/(b_s b_t)$ | H128，H140，H141，原单元的共同抽取、普通增长与同号两团四腿 |
| H143 | [有号终窗](work/targetclock/quotient.md)给任意分量两种热响应的差。三处同尺度且两终点相邻时，对数比值的逐键导数至多二荷二点的四次根阶 | B244，H140，原单元的荷交换、同号两团与指定配对重数 |
| H144 | [带任意背景的单槽](work/targetclock/polar.md)直接给移动一枚标签时真实热导数差的半正定核 | B244，H143，原单元的指定配对重数 |
| H145 | [负响应的平方预算](work/thresholdshell/deficit.md)在 XY 例外子层至多付同图一访上界与热导数之比的对数 | A8，D45，原单元的能量上界、普通配对与定向平方 |
| H146 | [所有活动键同一斜率](work/thresholdshell/optimizer.md)在 XY 阈值差假设下迫使同一真实弱层的归一化负 Hessian 有超对数正特征值及正特征向量，保留三阶切向限制 | D45，H145，原单元的定向平方 |
| H147 | [法向电流谱](work/centerstep/current.md)在自由盒异常时几乎所有二进尺度趋于无质量横向投影，轴向常数为 $1/(2\pi)$ | [全联合谱锥](work/erosion/cone.md)，原单元的角流轴谱、二荷频带和自由盒异常下界 |
| H148 | [横向面元环流](work/centerstep/vortex.md)在零磁化且 $N\ge4$ 时有可和的轴向四次距离矩，定心异常处另有同尺度比值限制 | G59，H147，原单元的有限频率衰减 |
| H149 | [任意分量的局部真键窗口](work/targetclock/coarse.md)在 $c/(t^3D(t))$ 内保持全部固定多点权和指定轴对下界，梯度至多付 $\sqrt{t^3 X_t}$ | B244，H140，H144，原单元的荷交换、普通轴与指定配对重数 |
| H150 | [复键多点窗](work/targetclock/tube.md)给稀疏实键与虚部的联合判据及固定阶混合导数 | H149 |
| H151 | [方格上的方向能量差](work/pressure/plaquette.md)对所有有限分量、所有逆温度及齐次实场有 $O(r^{-5})$ 两点和二次谱降幅 | A1，F164，[全联合谱锥](work/erosion/cone.md)，原单元的转移测度 |
| H152 | [逐真键的标量项](work/pressure/trace.md)把不可和部分还原到立方体能量。三分量以上的协方差误差为 $O(r^{-3-1/24})$，虚改键只需二范数与标量方差 | B110，H151，[三向压强模](work/thermal/entropy.md)，原单元的反射预测、能量比较与指定配对重数 |
| H153 | [交错高斯转移](work/thresholdshell/alternate.md)给任意有限分量、齐次场的三向压强在零和方向上的二次上界，有限周期上横向键能差为次高斯 | H151 的斜面反射思路，独立推导 |
| H154 | [实键表的费用](work/thresholdshell/contrast.md)把方向差与标量梯度都放入二范数，任意剩余表只读共同增温的二阶商 | H152 的定义，H153 |
| H155 | [任意支撑的角矩比](work/pressure/tilt.md)对计数作熵控制，给实改键双向对数界和各阶复导数窗口，可有正场 | H154，[泊松观测](work/thermal/entropy.md)，原单元的指定配对重数 |
| H156 | [逐层分配磁腿](work/response/fan.md)给 XY 全温区的撤场误差。三向不同有 $h^{1/33}$，各向同性有 $h^{1/21+\epsilon}$ | A13，A15，D7，D8，原单元的红外、四腿配对、强场方差与严格上幂 |
| H157 | [逐键对数响应](work/pressure/gradient.md)的无迹项及标量梯度平方和仅付初态角矩的负对数与常数。全分量、全温区的能量混合误差一致可和 | H152，H154–H156，[斜轴的撤场](work/anisotropy/oblique.md) |
| H158 | [复矩形中的无迹键能](work/targetclock/rectangle.md)在不可用单面分离时仍有两根磁腿尺度因子及 $r^{-7/3}$ | H151，H152，原单元的整层拼接与配对 |
| H159 | [两张多项式的圆盘](work/targetclock/disk.md)把指数提高到任意小于 $5/2$ | H158 |
| H160 | [磁点的整层预测](work/targetclock/projection.md)在所有固定矩保留磁腿尺度，复横移及复时间也有高于二的矩 | H151 的谱锥，H158，原单元的无零点与整层转移 |
| H161 | [复转移之间的磁点](work/targetclock/insert.md)保留中间点的全部尺度因子，常数只付实间隙比的固定负幂 | H160 |
| H162 | [任意位置的局部插入](work/targetclock/crossing.md)把半空间预测的幂原样传给任意朝向的磁三点，含实场 | H158–H161，原单元的整层拼接与配对 |
| H163 | [真键的逐点热响应](work/targetclock/energy.md)在无迹项上保留 $5/2$，整条键保留比热的二进平方和与两腿之间的绝对和上界 | B110，H151，H152，H157，H162，原单元的立方体能量谱 |
| H164 | [带源凸性拼盒](work/targetclock/holder.md)保留每对格点的盒平均尺度，在有界温度二阶商处给 $T^{-3/2}$ 的任意复键窗口，方向差无需温度条件 | H154，H157，H160，H162，H163，原单元的指定配对重数 |
| H165 | [任意权与指定磁点的解耦](work/targetclock/quiet.md)在上述平方根尺度对每个有界复振幅保留高斯指数及两点小阶误差，真键不需相对下增长 | A1，H152，H154，H157，H163，H164，原单元的能量白噪声与反射预测 |
| H166 | [从撤场选择盒宽](work/targetclock/width.md)在全分量零磁化点给真键 $T^{-157/64}$ 的复窗及实际邻温磁化率的盒和下界 | A14，D17，H18，H113，H157，H164，原单元的正场方差 |
| H167 | [磁二次型方差](work/targetclock/quadratic.md)在有限零场球面图由 $5\lVert G\rVert_{\rm op}^2$ 控制，给同温真实温导数的平方和 | A6，A11，B110，原单元的正交亏损与同色累积量 |
| H168 | [一次磁化率倍增](work/targetclock/shellrate.md)所需同区间比热平方根积分，下界按四分之三质量半径读取 | A11，H113，H167 |
| H169 | [变尺度的轴交换差](work/pressure/multipole.md)把近反射范数按 $5/2$ 次幂传至任意更远整面，保留真实磁点对的两腿因子 | H151，H162 |
| H170 | [方向差的全格响应](work/pressure/shear.md)在对称截断及正场真实导数上至多 $C a_d d^{9/10}\log^{1/5}(2d)$，导数有撤场极限 | F164，H151，H154，H162，H164，H169，原单元的指定配对重数 |
| H171 | [一处小盒的二荷比较](work/targetclock/sector.md)用整层四阶预测处理两侧分离，再用一枚辅助腿控制三中心 | B23，H160，H164，原单元的二荷纪录增长、真面预测与多层物理矩 |
| H172 | [二荷纪录的整盒复窗](work/targetclock/plate.md)对 $3/2<\rho<2$ 保留所有固定阶分离中心的一、二荷各自上界 | H140，H164，H166，H171，原单元的六标签式与逐腿权 |
| H173 | [分离磁角词的实际解耦](work/targetclock/independent.md)在整盒平方根尺度对微观号表保留全部初值，真键要求温度二阶差商有界，方向差无此要求 | H165，H172，原单元的同号合点 |
| H174 | [角流与两磁点的全尺度平方和](work/centerstep/solenoid.md)在 $N\ge4$ 零磁化点带对数权，中心异常迫使两腿对归一电流解耦 | A1，H147，H148，H151，H158，H160–H162，原单元的角流偏移和反射预测 |
| H175 | [给定一列的正权](work/pressure/probe.md)由二次谐波估计条件核的九次方，并给出任意辅助窗的同号对角下界 | [记录下的两轴比较](work/anisotropy/virtual.md)、[置换圈](work/center/cycle.md)，原单元的双角 Gram 式 |
| H176 | [零场径向能量界](work/pressure/radius.md)在全部有限 $N\ge2$ 控制任意真键加权和方差，只付辅助磁窗方差的立方根 | A13，H175 的双角论证，原单元的全维径向分部和独立点对角界 |
| H177 | [单轴偶多项式](work/pressure/ninth.md)在 $N\ge3$ 由有界直径读数的两次分部得体积归一方差至多 $C(v x^7 y)^{1/9}\log^4(2v)$ | H158，H175，[带噪分部](work/anisotropy/projection.md) |
| H178 | [同温盒和的真键复窗](work/pressure/leverage.md)在所有零磁化点可取逆宽 $R^2 X_R^{1/6}\lesssim R^{7/3}$，键能协方差 $O(r^{-4/3})$ | B244，H152，H164，H172，H176，[高斯支配](work/anisotropy/even.md)，原单元的荷交换和低分量键比较 |
| H179 | [任意实表的指数矩](work/pressure/weight.md)在零磁化点由 $\ell^{9/7}$ 范数控制，给所有定阶角词的真键对数梯度 $\ell^{9/2}$ 界 | H155，H172，H176，H178 |
| H180 | [正场的两根空轴](work/targetclock/transverse.md)对 $N\ge3$ 给温度与场的联合响应平方和上界，保留纵横核之差 | F164，H167，原单元的锥源逼近和正交亏损 |
| H181 | [跨任意相区的磁核比较](work/targetclock/arch.md)只用两端磁化率和所跨区间的压强曲率质量，$N\ge3$ | A2，B110，H168，H180 |
| H182 | [保留指定有限块的曲率](work/targetclock/curvature.md)给 $N\ge3$ 真实邻温的有限尺度下界，二阶差商与空间余项有幂时提高 $3/4$ | A5，A11，B110，F164，H18，H113，H157，原单元的两窗分解 |
| H183 | [先逐键取绝对值](work/thresholdshell/whole.md)在可和点给全格真键响应的位移平方和界，允许按磁点对各自选键表 | B110，H154，H163，H164，H167，H170，原单元的近轴步差与单边重数 |
| H184 | [同一层的两个距离](work/thresholdshell/layers.md)由两预测的乘积估计将点态界中的二阶差商降为同温比热 | B110，H154，H160，H162，H164，H183，原单元的反射预测 |
| H185 | [只付近块外的能量涨落](work/thresholdshell/escape.md)在可和分支的磁化率倍增时扣除有限立方体方差 | A2，A11，B110，H18，H163，H168，H183，H184 |
| H186 | [扣除共同曲率后的增压](work/thresholdshell/tangent.md)在二阶差商趋向有限零场方差率时给所有有限分量的邻温严格增益及全部定阶场导数比较 | A5，B9，B110，H18，H160，H185 |
| H187 | [按过去的长度分配热读数](work/pressure/order.md)在正场按预测磁化扫描匹配，异常点可推迟读取而不重复支付抽样率 | A13，H176，[顺序分部](work/center/triangular.md)，原单元的全维径向分部和独立点对角界 |
| H188 | [长度通道的高频信息](work/pressure/laguerre.md)用 Laguerre 系数支付近邻读数在两种转移中的阶乘费用 | [两层梯度](work/radial/gradient.md)、[二值探针](work/center/probe.md) |
| H189 | [正场热涨落中的磁化因子](work/pressure/pilot.md)在全分量得 $M p_{\beta\beta}\lesssim h^{-5/9}$，压强梯度有一致四分之一温度模 | A3，H187，H188，[后验分块](work/anisotropy/posterior.md)，原单元的正场能量方差 |
| H190 | [有序集边缘及真键响应](work/pressure/quarter.md)在 $N\ge3$ 零磁化点两侧给任意 $\theta<7/104$ 的磁化上界，所有分量的全温区真键对数响应五次方可和 | A14，H152，H154，H157，H164，H189 |
| H191 | [低于体积幂的历史界](work/scalar/history.md)在 XY 给任意磁聚点上整球预测的强二阶预紧及非零性 | [原单元的单镜传递](../ising-to-o-n/work/xy-cft/screen/crossbox.md)，[后验矩](../ising-to-o-n/work/xy-cft/channel/power.md)，[强投影](../ising-to-o-n/work/xy-cft/aperture/germ.md) |
| H192 | [不动场记录上的首标量](work/scalar/unit.md)给两磁点协方差及任意下一半径的范数比 | H191，[有限带定号](../ising-to-o-n/work/xy-cft/oddgain/control.md) |
| H193 | [从光滑角对回到最近邻键](work/scalar/plant.md)，若 XY 各磁聚点伸缩不变则真实键能必有非零首标量振幅，给两键、两外腿及整个局部单态的幂 | D72，H191，H192，[首层间隔](../ising-to-o-n/work/xy-cft/oddgain/band.md) |
| H194 | [闭温带的相对幂与柱曲率](work/thresholdshell/inherit.md)把 XY 的同温度磁聚点及长窗结论延到两个起点之间 | A8，[同盒亏损](../ising-to-o-n/work/xy-cft/aperture/drift.md)，[不动场](../ising-to-o-n/work/xy-cft/comparison/fixed.md) |
| H195 | [接线环温度积分](work/thresholdshell/annulus.md)给普通与二荷两半径比的跨温度次序，并控制每段的 $R g_R^2/b_R$ | H194，[行列式](../ising-to-o-n/work/infrared/sharpness/charge.md) |
| H196 | [多点电压及方形环流](work/thresholdshell/circulation.md)以真空流的横向频率增量控制上述温度积分 | F20，H194，H195，[带场标记](../ising-to-o-n/work/infrared/sharpness/voltage.md) |
| H197 | [开隙与磁四点](work/thresholdshell/witness.md)，至多可数的温度以外都须有不动场满足 $D_2\le4\Delta-1$ | H194，H195，H196 |
| H198 | [开隙几乎处处的真球外预测](work/scalar/almost.md)对每个固定局部中性余弦表为 $O_\delta(R^{-3+\delta})$，真键协方差有三以下所有距离矩 | D68，H191，H192，H193，H194 |
| H199 | [全尺度中性插入](work/scalar/peak.md)表明开隙几乎处处必有非固定聚点，且整球预测越过全部首标量幂 | H191，H192，H193，H194，H198 |
| H200 | [单色冻结接线的分位数](work/centerstep/quantile.md)，XY 任意边界若不唯一，则固定正阶指数矩的对数至少为 $(\log R)^{3/2}$ 阶 | [壳层熵](work/interface/layer.md)，[单轴比较](../ising-to-o-n/work/xy-cft/risk/wiring.md)，[整层预测](../ising-to-o-n/work/xy-cft/entropy/tower.md) |
| H201 | [两份任意角表的密度比](work/centerstep/annulus.md)及最坏边界总变差，费用只用单色分位数 | H200 |
| H202 | [有限矩传递](work/scalar/transfer.md)，低于三次的历史上盖可从中间尺度的一组有限矩和单镜界传至真球 | H191，H194，H198 |
| H203 | [极限轨道两端](work/scalar/orbit.md)，峰值插入内端为首标量，外端另有可持续的固定参考窗 | H192，H193，H194，H199，H202，[整轨有限增量](../ising-to-o-n/work/xy-cft/secant/flow.md)，[轴迹判据](../ising-to-o-n/work/xy-cft/pairsector/flat.md) |
| H204 | [消去一维分量](work/scalar/line.md)后预测快于参考窗一个严格幂 | H191，H192，H202，H203，[首层间隔](../ising-to-o-n/work/xy-cft/oddgain/band.md) |
| H205 | [归一化远端响应](work/scalar/remote.md)受当地自由盒有限矩控制，峰值插入响应为零，参考窗响应为一 | H199，H202，H203，H204 |
| H206 | [真实双副本的行列式](work/scalar/determinant.md)及小磁对零比值 | H194，H199，H202，H205，[半和差正核](../ising-to-o-n/work/xy-cft/oddgain/neutral.md) |
| H207 | [传递内端向量系数](work/scalar/vector.md)在除以小距离后仍有相对小量 | H191，H192，H194，H202，H203，[双奇增益](../ising-to-o-n/work/xy-cft/oddgain/magnetic.md)，[自由盒反向](../ising-to-o-n/work/xy-cft/smoothing/box.md) |
| H208 | [三维最近邻 XY 阈值重合](work/scalar/threshold.md)研究证明候选，未假设全格距极限。仍待独立复核 | A1，H194，H198，H199，H203，H204，H205，H206，H207 |
| H209 | [不需全格距假设的真键幂](work/scalar/power.md)，XY 在 $\beta_\chi$ 的所有半径有统一相对上下幂，每份不动聚点有首标量定标 | H191–H193，H199，H202–H208 的尺度列反证 |
| H210 | [所有固定中性读数](work/scalar/local.md)的同一主方向，余项小一个严格幂，每个非零中性余弦系数严格正 | D72，H192，H193，H203，H204，H209 |
| H211 | [几何分层](work/centerstep/geometric.md)将 XY 异常所需相对熵提高到 $(\log R)^{5/2}$，冻结接线分位数至少 $(\log R)^{5/6}$ | H200，H201，[自由权和](../ising-to-o-n/work/xy-cft/smoothing/weight.md) |
| H212 | [接触场的单对数损失](work/centerstep/disc.md)，两组反号源及横场同时变动，允许按样本选定 | [离散点半平面](work/interface/terminal.md)，[复参数](work/interface/mobius.md) |
| H213 | [选定对数半径的环带](work/centerstep/selection.md)只需 $(\log R)^{-a}$ 阶反向矩，$a<3/2$。两侧接触场的共同下界 | H200，H211，H212，[异簇计数](work/interface/crossing.md) |
| H214 | [对自由参考取下确界](work/centerstep/infimum.md)，可单取内侧。[两侧损失](work/interface/inside.md)修订为总和及单侧下界，连通集[选带](work/interface/surface-power.md)及[变场](work/interface/resilient.md)据此换尺度 | H211，H213，[单轴偏差](work/interface/sample.md)，[穿出簇号](work/interface/neutral.md) |
| H215 | [逐号的贯穿](work/centerstep/arm.md)，XY 异常纯态每轴每号至少 $(\log R)^{3/2}$ 条不交开路。反向分量和为 $o((\log R)^{5/2})$ 的任意边界可排除 | H211，H214，[事后删边](work/interface/arms.md) |
| H216 | [有序桥的中段热响应](work/thresholdshell/interior.md)，任意有限分量，扣两端并逐壳删去若干最大项，退序仍迫使正漂移积分发散 | A7，H151，[横向终点](work/thermal/endpoint.md)，[混合导数](work/thermal/mixed.md) |
| H217 | [宏观分离的单键分量](work/thresholdshell/axes.md)，场轴及桥轴给相反的 $R^{-1}$ 主项，总和至多 $O_\epsilon(R^{-5/2+\epsilon})$ | H216，[有序旋转](../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md)，[局部系数](work/thermal/reading.md) |
| H218 | [内洞外的两只半壳](work/seam/half.md)，已给内面时用有界精度白表隔开两侧内盒与外面 | [上侧取盒](../ising-to-o-n/work/xy-cft/twoleg/raw.md)，[单段回推](../ising-to-o-n/work/xy-cft/twoleg/ramp.md)，[原格尺度](../ising-to-o-n/work/xy-cft/aperture/kernel.md) |
| H219 | [漏读窄带及极远面角](work/seam/omit.md)只改变正幂量级的平均预测总变差，允许镜像对称内洞 | H218，[同号预测](../ising-to-o-n/work/continuity/predict-ward.md)，[穿面条件秩](../ising-to-o-n/work/xy-cft/surplus/row.md) |
| H220 | [正交镜面的联合测试](work/seam/rejoin.md)。双切环异常要求每一小固定带宽的条件积都有零区，且单侧联合密度的高分位数随带宽按幂增长 | H219，[正交镜面](../ising-to-o-n/work/xy-cft/twoleg/corner.md)，[偏心六臂](../ising-to-o-n/work/xy-cft/mask/twin.md)，[对角传播](../ising-to-o-n/work/xy-cft/smoothing/pair.md) |
| H221 | [两端带权的逐点密度](work/centerstep/peel.md)在 XY 双切反向绝对连续下容许任意多项式权，并给填孔误差。异态要求删点比每步倍率趋于无穷 | H200，H211，H220，[删点比](work/radial/growth.md)，原单元的双切传播与半周商 |
| H222 | [初图二荷在普通桥迹上的限制](work/fieldpower/ribbon.md)。全 $N\ge3$，$\beta_*$、$p<6/5$，已读迹上每档的 $3p/(3-p)$ 次和至多损任给小幂，平方和有远距幂降 | A2，B56，B204，原单元的[五次和](../ising-to-o-n/work/non-gaussianity/fock/five.md)、选字、双角比较和逐处二荷费用 |
| H223 | [迹上角图热响应](work/fieldpower/tube.md)，同时允许任意位置削弱，远距部分的能量协方差与半径 Hessian 的算子范数均按幂消失 | H222，原单元的[两颗星](../ising-to-o-n/work/non-gaussianity/fock/current.md)及角图能量比较 |
| H224 | [磁窗的局部四次亏损](work/fieldpower/pole.md)改进单点四次幂下界。高响应点要共享配分零点，并有归一留数的空间差比较 | A5，H82，H84，H86，H89，原单元的[平衡实稳定逼近](../ising-to-o-n/work/continuity/cone-source.md)及[远距响应](../ising-to-o-n/work/non-gaussianity/fock/level.md) |
| H225 | [双角展开固定场腿数](work/fieldpower/sector.md)，真迹上所有正窗的相对热导数平方和只付二倍荷比及任给小幂 | B162，H223，原单元的[两荷源](../ising-to-o-n/work/continuity/cone-source.md) |
| H226 | [一份近邻能量带外部动量](work/thresholdshell/carrier.md)，各固定阶场波和温度微分的均值方向估计 | A7，特别是[变场传递](work/thermal/motion.md)、[加入频带](work/thermal/velocity.md)及[任意阶变温](work/thermal/smoothness.md) |
| H227 | [慢变场下单键的局部能量](work/thresholdshell/directional.md)，给定方向的格边各阶场波系数与方向刚度响应，三向相加给刚度温导 | H226，A7，特别是[慢变场变分式](work/thermal/texture.md)及[单腿](work/thermal/reading.md) |
| H228 | [两条横向腿在一条格边处成直角](work/thresholdshell/elbow.md)。全有限分量的真实三点主项，直角单键经归一给磁化对数的负温导 | H190，H216，H217，H227 |
| H229 | [全频率的能量微分](work/thresholdshell/unrestricted.md)，任意场波上均值方向微分到 $R^{-3+\epsilon}$ | H226，A7，特别是[变向实场](work/thermal/tilt.md)与[频带矩](work/thermal/packet.md) |
| H230 | [两条磁腿的全频率展开](work/thresholdshell/symbol.md)。两份真实纵向交矩、方向梯度及质量响应，余量一致包括一个高频率与一个低频率 | H226–H229，[全频率横向倒数](work/thermal/inverse.md) |
| H231 | [单键温度响应的全格绝对和极限](work/thresholdshell/absolute.md)，两处零场局部项及显式空间密度。任意删去体积的无穷小比例后仍分别得到正负两部分的积分 | H216，H227，H228，H230，A7 |
| H232 | [一枚纵波及一份指定短频带](work/thresholdshell/short.md)，能量本身可带外部动量，保留短频带的平方根增益 | H226，H229，H230，A7，特别是[短频带估计](work/thermal/short.md) |
| H233 | [纵向单腿的动量卷积](work/thresholdshell/convolution.md)，对场取对数微分后获得首个依赖动量的系数 | H227，H230，H232，[变分式的迹](work/thermal/correction.md) |
| H234 | [零场单键对纵向自旋的远距首项](work/thresholdshell/cusp.md)。三向相加后的负四次幂系数给刚度温导，有序退去需要远端负相关 | H227，H230，H231，H233，原单元的[刚度边缘](../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md) |
| H235 | [两条实际能量各带动量](work/thresholdshell/twin.md)。两动量可高且相消，任意正阶慢变场导数及均值方向微分均给负二次上幂 | H226，H229，H230，A7 |
| H236 | [有序区单键能量相关的六次幂上界](work/thresholdshell/specific.md)，允许任给小幂损失，正场至零场一致，全频率谱有场强一次展开 | H229–H231，H235，A7 的[能量谱](work/thermal/kernel.md) |
| H237 | [零场格轴能量相关的下界](work/thresholdshell/lower.md)，三向和的六次幂系数下极限控制刚度对数温导的平方，非驻点的对数衰减指数为六 | H216，H217，H227，H230，H231，H234，H236 |
| H238 | [严格零场的共线检验](work/thresholdshell/collinear.md)，一个短键与一条远处长键的协方差除以真实二点差，读出刚度对数温导 | A2，H216，H230，H234，H236，[纵向尾](../ising-to-o-n/work/uniform-phase-diagram/ordered/tail.md) |
| H239 | [零场双窗的分别调和性](work/rigidity/harmonic.md)及横向四阶的幂余量，有序紧区间上适用 | H158–H162，H228，H231，H236，H238，原单元的[有序磁窗](../ising-to-o-n/work/uniform-phase-diagram/ordered/window.md)和[平方场](../ising-to-o-n/work/continuity/massless-square.md) |
| H240 | [两端同阶的严格零场长键](work/rigidity/dipole.md)与原点三向能量的协方差，首项为牛顿场之差的模平方乘刚度温导及正因子 | A2，H228，H234，H239 |
| H241 | [单条实际格边的方向系数](work/rigidity/transport.md)由固定场的相邻尺度比较传回严格零场 | H227，H230，H231，H234，H236，H239，H240 |
| H242 | [两种镜面的单侧预测](work/rigidity/mirror.md)，用条件方差迹及一个非负项测出刚度对数温导，给退序的必要积分 | A1，H238，H239，H241，原单元的[整层拼接](../ising-to-o-n/work/continuity/glue.md)与[刚度边缘](../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md) |
| H243 | [坏格胞的末次离开](work/enhancement/exit.md)，任意半径律的一档联合稀疏条件给条件符号或圆周模型的退火指数界 | G158 的路径切割 |
| H244 | [冻结平面弱侧的指数质量](work/enhancement/weak.md)，四分量零磁化发散点上退火磁化率阈值、退火与几乎处处质量消失阈值均为实际逆温 | A1，B45，B72，E1，G158，H243，[两平面旋转](work/center/turn.md)，[条件角高矩](work/anisotropy/clock.md)，原单元的[正场加权旋转](../ising-to-o-n/work/ising-ii/positive.md) |
| H245 | [轴向尺度的整层预测矩](work/thermalrow/axis.md)，保留可按位移平方求和的磁腿因子 | H160，H183 的轴值求和，原单元的[多层物理矩递推](../ising-to-o-n/work/large-charge/mergepair.md)和[配对](../ising-to-o-n/work/large-charge/labelexchange.md) |
| H246 | [沿实路径搬动远腿](work/thermalrow/middle.md)，两个复间隙中的近磁点保留轴向尺度并付可量化的距离比误差 | H161，H184，H245，原单元的[远半空间预测](../ising-to-o-n/work/continuity/prediction.md) |
| H247 | [两距离的圆周平均](work/thermalrow/circle.md)，固定半径插入保留实际预测界和对距离比可和的余项 | H162，H245，H246 |
| H248 | [位移和能量壳同时平方和](work/thermalrow/sum.md)，全格真键先分别取绝对值再按位移平方求和只付同温比热，发散点近壳小阶无需相对增长 | A6，B110，H163，H183，H245，H247 |
| H249 | [同尺度立方体方差](work/thermalrow/fejer.md)，扣除近块的绝对响应和实际倍增估计去掉对数，给定半径上界时端点余量有显式下界 | A2，A11，B110，H18，H163，H185，H248 |
| H250 | [任意两个远窗的零场响应](work/rigidity/probe.md)，取向平均后由两纯态均值的球面梯度内积给出方向系数，测试可只要求先验可积 | H234，H239–H241，原单元的[有序旋转](../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md) |
| H251 | [真实横轴符号簇的长连接](work/rigidity/cluster.md)，原点星局部得分的条件增量测出刚度对数温导，负部判据只留一根轴的长度表 | H239，H242，H250，原单元的[横轴符号唯一](../ising-to-o-n/work/continuity/resample.md)与[刚度边缘](../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md) |
| H252 | [两个负号的逐系数反例](work/twomark/negative.md)，每个整数 $N\ge3$ 均有负值，包括高围长四正则二分图，可细分嵌入三维格。附[整数例子](work/twomark/example.py) | [四线通道](work/inequality/cut.md)的张量记号，[高围长归约](work/inequality/regular.md)，原单元的[系数定义](../ising-to-o-n/work/dimer-hit/parity.md) |
| H253 | [磁化率分子的逐边次数](work/twomark/slope.md)，同时对全部真键取齐次温导、求和全部磁点之后仍有负系数，负部相对量可达总次数的一次幂 | H252 |
| H254 | [远处局部记录的严格随机序](work/rigidity/order.md)。在刚度温导非零的有序点，原点正星改权使横纵轴的远盒长度及开边按相反方向变化 | D97，H250，H251，[根响应](work/anisotropy/root.md)，原单元的[荷轴](../ising-to-o-n/work/embedding/charge-axis.md)与[有序磁窗](../ising-to-o-n/work/uniform-phase-diagram/ordered/window.md) |
| H255 | [给定整份两端记录的相对响应](work/rigidity/port.md)，在配套开边核下长连接的比例首项对任意弱的端口一致 | H239，H250，H251，H254 |
| H256 | [固定被动平面的减键](work/enhancement/passive.md)，四分量发散点上易轴磁化对任意弱单点势有依赖该减键量的幂下界 | [四分量易轴](work/disorder/four.md)，[半径辅助权](work/disorder/sprinkle.md)，[上尾代价](work/anisotropy/scale.md)，[小场偶读数](work/anisotropy/even.md) |
| H257 | [正矩转负矩](work/enhancement/negative.md)，只改变被动平面强度，控制另取条件圆周的磁化和零场二点 | H256，[上尾代价](work/disorder/sprinkle.md)，[场带](work/disorder/band.md) |
| H258 | [先冻结后加易轴](work/enhancement/frozen.md)，四分量零磁化发散点先减弱另一平面再抽无势表，条件磁化的某阶逆矩小于任意逆场幂 | H256，H257，[四分量易轴](work/disorder/four.md)，[场带](work/disorder/band.md) |
| H259 | [两色线网改图](work/wall/wire.md)，保持预定有限批正接线比，在任意有限曲长线网的正厚度邻域内改键 | 原单元的[小接线](../ising-to-o-n/work/xy-cft/smoothing/pin.md)、[局部重采](../ising-to-o-n/work/xy-cft/armmotion/update.md)、[管道代价](../ising-to-o-n/work/xy-cft/entropy/tube.md)及[接线控制](../ising-to-o-n/work/xy-cft/cofinal/bound.md) |
| H260 | [镜面截长](work/wall/detour.md)，双切环异常会使原律镜面后验全变差在每个固定截长上都有至少指数阶的常高度尾 | H220，原单元的[绕行](../ising-to-o-n/work/xy-cft/pulserow/detour.md)与[远尾](../ising-to-o-n/work/xy-cft/density/tail.md) |
| H261 | [辨别两种镜像删弱](work/wall/orientation.md)，在上述异常下整面加一侧能辨别，有限截长和两侧紧表仍有正错误率 | H220，H260，原单元的[角度比较](../ising-to-o-n/work/ising-ii/annulus/twist.md)和[柱比较](../ising-to-o-n/work/xy-cft/twoleg/pillar.md) |
| H262 | [全纯相位的双向停止](work/centerlift/stop.md)，将自由盒中心异常的必要二次费用限于被取消的停止或反向停止 | G27，G28，原单元的[全纯相位](../ising-to-o-n/work/longitudinal-zero/phase.md)、[停止](../ising-to-o-n/work/longitudinal-zero/probe-stop.md)、[正倾斜](../ising-to-o-n/work/longitudinal-zero/probe-tilt.md)与[分解](../ising-to-o-n/work/infrared/hodge.md) |
| H263 | [角内的正负矩](work/enhancement/sector.md)，固定外层表只增单位角的平方势，即可比较另一符号图的正矩与负矩 | F230，H257 |
| H264 | [两张长度表之间的场](work/enhancement/bridge.md)，把随机少量增键变成第一张表的外场，配合短路得零场二点下界 | [标量纵向三角](work/anisotropy/triangle.md) |
| H265 | [冻结圆周零场纵向二点](work/enhancement/pair.md)，减弱另一平面后再加条件易轴，在多项式大的自由盒中有固定阶负矩的子幂上界 | H257，H258，H263，H264，[标量比较](work/axis/comparison.md)，[四分量易轴](work/disorder/four.md) |
| H266 | [低磁化倾斜和水平带](work/enhancement/band.md)，按同阶对数计算有序耦合中各处改动及邻点的费用 | H257，[振幅揭示](work/disorder/axis.md)，[磁化水平带](work/disorder/band.md)，[对数权](work/disorder/sprinkle.md) |
| H267 | [提升冻结圆周邻域磁化的负矩](work/enhancement/box.md)，邻域可依赖矩阶，固定后小场费用小于任意逆场幂 | H256–H258，H266，[对数权](work/disorder/sprinkle.md) |
| H268 | [有界总场的磁化测试](work/enhancement/probe.md)。给定第一张表，对无场下第二张表取平均，冻结号磁化的邻域平均仍有任意固定负矩 | H258，H265–H267 |
| H269 | [从固定盒中一个高点到有序](work/enhancement/iterate.md)，随机长度的符号图在邻域下尾条件下任意增键即有正的平均磁化 | F74，[标量纵向三角](work/anisotropy/triangle.md) |
| H270 | [固定小盒中的最短路](work/bypass/distance.md)。两种端点归一的号核在局部长度上有距离表示，经过一个内点时可同时压平六条路 | F230，Ising 双流切换 |
| H271 | [两次抽样后的小长度](work/bypass/tilt.md)，负幂低于三及带一枚星导数的负幂低于二时，任一处仍有相对的正阶长度负矩 | H258，H263，H270 |
| H272 | [未切格面的连通性](work/bypass/block.md)将 H271 提到任意固定阶，改读足够大的固定盒磁化，允许单位号场 | H270，H271 |
| H273 | [两次抽样的交叉费用](work/bypass/cost.md)，按第一张表的稀有递增事件筛选后仍能用单位角势微分支付第二次改动所见的全部对数权 | F230，H263，H266，H268，H272 |
| H274 | [符号磁化的邻域下尾](work/enhancement/sign.md)，无场抽两次表后，固定邻域无高点的概率至多为任意指定场幂 | H263，H266，H268，H273 |
| H275 | [四分量冻结平面的条件易轴有序](work/enhancement/order.md)，抽表时只减弱互补圆周，不带易轴，冻结后才在活动圆周加任意小的单轴势 | H258，H265，H269，H274 |
| H276 | [一处的真实场路访问数](work/rigidity/visit.md)，远处普通副本半度的响应由相邻次数的差给出，次数可随距离对数的平方根增长 | D97，H250，[正交钉点](work/neutrality/orthogonal.md)，原单元的[荷轴](../ising-to-o-n/work/embedding/charge-axis.md) |
| H277 | [两组普通步共用一条场路](work/rigidity/strand.md)。三分量以上由真实开路给出归一化条件占用 | H239，H250，H251，H276，[标记探针](work/neutrality/probe.md) |
| H278 | [两组横向窄窗的四阶连通项](work/rigidity/quartet.md)，零场能量插入后没有五次幂首项 | H158，H159，H162，H239，H240，原单元的[有序旋转](../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md) |
| H279 | [两枚无一次转动响应的远窗](work/rigidity/lens.md)给球面 Hessian 的收缩及同圈概率 | H239，H240，H250，H277，H278，原单元的[二阶转动](../ising-to-o-n/work/uniform-phase-diagram/ordered/hessian.md) |
| H280 | [两点共用场路与同闭圈](work/rigidity/joint.md)，三分量以上无步数重权，两概率比给刚度，两份条件占用之差给退序检验 | H239，H250，H276，H277，H279 |
| H281 | [两份速度拼成同一条真实轨迹](work/centerlift/pair.md)，余量由两臂重访的上升阶乘比给出，另有未加权长轨迹的幂尾 | A3，G6，H262，[重访](work/centerstep/repeat.md)，原单元的[全纯相位](../ising-to-o-n/work/longitudinal-zero/phase.md)与[访问](../ising-to-o-n/work/uniform-phase-diagram/center/collision.md) |
| H282 | [三根非负场轴下的空间切口](work/centerlift/exit.md)，五分量以上的中心异常须由两侧都跨宏观距离且有大交叠的真实轨迹承担 | A3，E1，G6，G28，H262，H281，原单元的[实场支配](../ising-to-o-n/work/ising-ii/lorentz.md) |
| H283 | [双侧测试仅在镜面外读平方振幅](work/wall/projection.md) | H220，H261，原单元的[两端号核](../ising-to-o-n/work/xy-cft/channel/sign.md)和[管道代价](../ising-to-o-n/work/xy-cft/entropy/tube.md) |
| H284 | [紧邻两侧各读一根实轴](work/wall/split.md)，允许去掉镜面上的完整角度 | H283，[表面比较](work/interface/surface-power.md)，原单元的[接线](../ising-to-o-n/work/xy-cft/risk/wiring.md) |
| H285 | [两张带号面](work/wall/plate.md)，将符号信息移至任意远的两面，保留中间平方振幅 | H261，H283，H284，原单元的[号核](../ising-to-o-n/work/xy-cft/channel/sign.md) |
| H286 | [跨越两面的振幅链](work/wall/chain.md)，链上整批删去振幅都要付条件负对数概率的代价 | H284，H285，原单元的[接线控制](../ising-to-o-n/work/xy-cft/cofinal/bound.md) |
| H287 | [先固定有限个活跃号](work/wall/label.md)，可在单份图上选振幅链 | H285，H286，原单元的[无色记录](../ising-to-o-n/work/xy-cft/risk/uncolored.md) |
| H288 | [振幅链选点的密度](work/wall/interior.md)，在每个足够大的格块中都须留固定比例的空格 | H286，H287，原单元的[小接线](../ising-to-o-n/work/xy-cft/smoothing/pin.md) |
| H289 | [偏心六片的面对角移动](work/wall/diagonal.md)，将两面及振幅链必要条件传到偏心配置 | H260，H261，H285–H288，原单元的[偏心六臂](../ising-to-o-n/work/xy-cft/mask/twin.md)与[面对角绕行](../ising-to-o-n/work/xy-cft/pulserow/detour.md) |
| H290 | [单点倾斜下的两次单向输运](work/allowance/entropy.md)，有格条件时两端只付相对熵和一次对数 | 熵变分、一次输运对偶 |
| H291 | [对数几率的逐点位移](work/allowance/turn.md)，三、四分量零磁化点只须其中一块是圆周，即可同时压住两端 | B72，E1，H244 的转动，[角高矩](work/anisotropy/clock.md) |
| H292 | [原表两次任意偏置的超额](work/allowance/slack.md)，允许固定倍率后，对数距离超额只付整表熵乘低于任意幂的因子 | H290，H291 |
| H293 | [同阶盒内的冻结距离](work/allowance/link.md)，三、四分量零磁化发散点的原表只在冻结后稍增键，任意外半径下有超多项式小的例外概率 | A1，B72，F78，H243，H244，H257，H292，[全格识别](work/resample/mass.md)，原单元的[轴值下界](../ising-to-o-n/work/periodic-threshold/chord.md) |
| H294 | [逐段加宽的并行通道](work/allowance/corridor.md)，同条件给自由盒全部点对的逆矩，对数至多 $\exp(C\sqrt{\log R})$，含剔除端点后的全部允许矩阶 | H293，[六路分摊](work/resample/mass.md#六路分摊与逆矩) |
| H295 | [圆周多点生成树代价](work/tree/charge.md)，全部 $N\ge3$ 零磁化点用子表跨分量奇偶和实际荷源上界同时控制任意位置列 | [倍荷](work/anisotropy/clock.md)，原单元的[角源上界](../ising-to-o-n/work/os/angular.md)和[点值红外界](../ising-to-o-n/work/continuity/maximal.md) |
| H296 | [少量改键间保留整段](work/tree/route.md)，开路上需另补的分离小盒总对数半径可压至任意小比例 | H243，H295，[单段留图](work/percolation/mass.md) |
| H297 | [给定外半径的少量例外](work/tree/table.md)，允许指定盒内极稀少事件 | H290–H293 |
| H298 | [原表增强圆周的多项式负矩](work/tree/power.md)，三、四分量只在冻结后稍增键，不加易轴，普通盒每对二点同时适用，含全部小于二的矩阶 | H293–H297 |
| H299 | [用分离的方壳做内部修补](work/tree/ring.md)，低表两端上壳，壳代价可取任意大指数 | H298，[两步切割](work/percolation/mass.md) |
| H300 | [同时保留整张图中的大二点](work/tree/retain.md)，两端准许次幂距离内移动时，损失可取任意小的幂，允许两表另取低概率条件 | H295–H297，H299 |
| H301 | [原温度行和在增强圆周中保留](work/tree/response.md)，原表上只在冻结后稍增键，三、四分量平面几乎处处逐根发散，固定对的相对负矩也只有任意小幂损失 | F60，G176，H293，H298，H300 |
| H302 | [允许两端在固定邻域中选点](work/tree/seed.md)，增强圆周任意阶的逆矩均至多付多项式，按原图二点归一后为任意小幂 | H294，H296–H301 |
| H303 | [两平面的局部中性读数](work/enhancement/word.md)，四分量中外部活动词对局部中性词的协方差只付一处半径响应及对数幂 | [双角展开](work/anisotropy/replica.md)，[局部改路](work/scalar/plant.md) |
| H304 | [平面无序假设下的冻结升温](work/enhancement/shelf.md)，若真平面减弱互补块后仍无序，冻结后只增强活动块的小场磁化上界极平坦 | H256，H303 |
| H305 | [实际活动平面升温](work/enhancement/real.md)，在 H304 的假设下得真平面和原模型右邻的极小上界 | H256，H303，H304 |
| H306 | [真实两平面的半径极限](work/enhancement/interior.md)，四分量发散点在 H304 假设下几乎处处的活动平面二点及空间正则性 | H256，H304，[活动块角极限](work/disorder/four-arm.md) |
| H307 | [真平面温带的局部中性响应](work/enhancement/budget.md)，固定数目分离磁腿对局部中性测试的相对响应至多为距离负三次乘对数幂 | H303，H306 |
| H308 | [条件圆周二点的全阶正矩](work/enhancement/upper.md)，真平面无序带内几乎处处保留真实二点衰减幂 | H256，H266，H306，[角高矩](work/anisotropy/clock.md) |
| H309 | [小阶负矩](work/enhancement/lower.md)，在 H308 同一温带内几乎处处，冻结二点对数与真二点对数之差小于对数尺度 | H257，H306–H308 |
| H310 | [幂小场及易轴下的生成树](work/original/source.md)，允许同号收缩和均值，仍可在全尺度同时收取固定比例的树长 | E1，H295，[实锥荷矩](work/anisotropy/clock.md) |
| H311 | [到场路的最后一段](work/original/field.md)，大磁化事件从原表传至固定小盒，第一张表允许幂小易轴 | H296，H297，H299，H300，H302，H310，[到场路切割](work/disorder/band.md) |
| H312 | [增强圆周的任意弱势小场下尾](work/original/point.md)，三、四分量在原始表上只给条件角施加作用，小盒失败率可取任意幂 | H258 的自由截断，H311，[标记揭示](work/disorder/four.md) |
| H313 | [先按有场角律抽表再退场](work/original/sign.md)，给第一次不动抽表参数的两重记录以固定邻域下尾 | H263，H264，H266，H270–H274，H312 |
| H314 | [原温度原半径的条件易轴有序](work/original/order.md)，三、四分量零磁化发散点几乎每张平面表上，普通键全部保留原强度，只在冻结后加任意弱易轴 | A1，H269，H275 的两项退回，H313 |
| H315 | [全部绝对值对数的正场方差](work/polarlog/axis.md)，单个可见坐标先对两符号作差，隐轴和所有其它坐标都可各取对数 | [平方公式](../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md)，[两枚标记](work/center/metric.md)，[径向 Hardy](work/center/root.md) |
| H316 | [撤场保留局部权](work/polarlog/weight.md)，所有有限分量零场的对数坐标方差只读条件行和，确定斜率可用真实二点 | H315，[角高矩](work/anisotropy/clock.md) |
| H317 | [小概率事件的同时取值](work/polarlog/event.md)，允许同时选择所有坐标块，零场须支付辅助场的二次型 | H315，零场 Lee–Yang |
| H318 | [同强度转场](work/polarlog/turn.md)，任意有限 $N\ge3$ 原零磁化点，真场方向变化时半径表允许同时在两端另取小概率条件 | E1，H291 的转动，H317 |
| H319 | [整张半径表上的条件磁窗](work/enhancement/concentration.md)，H306 假想温带内几乎处处的任意固定阶矩有相对方差 $R^{-1+o(1)}$ | H306–H308 |
| H320 | [可变半径的同步正核](work/enhancement/synchronous.md)，两平面中仍可传递插入行列式 | [双角展开](work/anisotropy/replica.md)，H306 的极限 |
| H321 | [两场的角流 Gram 比较](work/enhancement/cross.md)，真实半径增量支付加权向量的二次型 | H266，H303，H305，H320 |
| H322 | [无序平面减键假设下的场幂](work/enhancement/flow.md)，四分量包括原温度点有 $h^{1/5}$ 级上界 | H256，H304–H306，H321 |
| H323 | [两枚远窗的二荷下界](work/enhancement/donor.md)，H306 中二点与盒平均同阶时 $b_R\gtrsim Rg_R^2/\log^3(2R)$ | H306，H321，H322 |
| H324 | [整张表磁窗的超多项式尾](work/enhancement/tail.md)，H306 温带内相对波动超过 $R^{-b}$ 的概率小于任意固定负幂，$b<1/2$ | H306，H308，H319 |
| H325 | [互补平面减键后的固定双端盒](work/enhancement/short.md)，四分量任意 $q>0$ 及任意阶多项式负矩 | H257，H266，H267，H309 的局部论证 |
| H326 | [真平面无序带的小窗比较](work/enhancement/meso.md)，两座任意小幂尺度的盒保留真实二点 | H306，H308，H309，H324，H325 |
| H327 | [同温冻结圆周的全范围相对矩](work/enhancement/full.md)，无序带内几乎处处保留真实幂，剥去端点后矩阶可至六以下，固定足够大的端盒可取任意阶 | H306，H308，H325，H326 |
| H328 | [条件二点的双端分解](work/enhancement/factor.md)，H306 温带内几乎处处得到同一个协变单调系数，均值一且两点误差有幂 | H306–H309，H327 |
| H329 | [一致的正负矩](work/enhancement/unit.md)，同温归一角二点有任意阶正矩与精确许可范围内的负矩，无对数损失 | H327，H328 |
| H330 | [分离磁腿的逐端分解](work/enhancement/leg.md)，所有固定阶平衡词用同一批系数，等重数乘积比较在宏观尺度保留原系数 | H306，H307，H328，H329 |
| H331 | [加列前后的预测差](work/centerlift/column.md)，若定心异常，加列余项放大或两点归一化矩阵趋近同一秩一投影 | G29，H282，[复矩阵的一列](work/disorder/plucker.md) |
| H332 | [互补预测的无权梯度](work/centerlift/rough.md)，若定心异常，对低权处先作延拓也须放大 | H262，H282，原单元的[空间角流](../ising-to-o-n/work/infrared/spatial.md) |
| H333 | [单层高频与额外记录](work/centerlift/noise.md)，三平面定心的充分条件归为单层额外互信息或同模长双副本的高频增压 | G38，G47，G56，G65，G68，G69 |
| H334 | [六次及更高谐波的二次体增压](work/centerlift/six.md)，零磁化、四分量以上。H333 的带记录幂只须严格大于 $1+33/68$ | G6，G38，H333 的应用 |
| H335 | [任意固定回路数时的精确指数](work/extremal/rank.md)，所有阶的常数损失只读分量、次数和回路数，允许指数键及热核键 | B226，D110 |
| H336 | [长臂极限](work/extremal/escape.md)，有界球谐比下只有一条块间链承担一荷，按块给比值下极限 | H335，D110 |
| H337 | [有限极小图](work/extremal/witness.md)，若精确球面指数失败，在最少回路上有正有限时间极小图，任意拆点一阶代价为零 | B226，H335，H336 |
| H338 | [球面热核的角导数比](work/extremal/force.md)，负对数角导数凹，任意晚、早时间之比随角不增 | H336 的升维公式 |
| H339 | [任意次并联和末端热演化](work/extremal/parallel.md)，二次球谐有无损的 $2N/(N-1)$ 次幂下界，包含单圈 | B226，H338 |
| H340 | [直达路和两条通场路的一点重接](work/relink/contact.md)，一次接触的分布和反向共线的首项抵消 | H239，H240，H250，H276，H279 |
| H341 | [重接处再放一枚通场腿](work/relink/tag.md)，反向共线条件半度差为正，原差除以此差趋于刚度的导数 | H340 |
| H342 | [通场腿的跳率](work/relink/clock.md)，直达路的一处变温可只求通场腿的局部导数，保留终端项 | B123，H340，H341，[逐点径向式](work/thermal/radial.md) |
| H343 | [剩余图的非负得分鞅](work/relink/score.md)，局部剩余比例的条件 Beta 律给低于 $N/2$ 次的矩界 | B36，H340，H342 |
| H344 | [两个镜面的重叠读数](work/relink/fold.md)，完整三维格每个温度均有给定其它重叠后的负例 | C14，H12，H241，H242 |
| H345 | [四端交错路由的真实指数求和](work/relink/cofactor.md)，给弱耦合范围及三阶矩阵判据 | [交错路由](work/inequality/transfer.md) |
| H346 | [同表两份梯度商](work/relink/metric.md)，三分量以上的真实磁化率温导用至多六维的向量表检验 | B252 |
| H347 | [真实平面的反射删图](work/enhancement/mirror.md)，含强平面和任意有限分量的过点面误差，四分量 H306 温带内典型表允许等比例外部删弱 | H306，H324–H326，原单元的[探针镜面](../ising-to-o-n/work/embedding/association/probe-mirror.md) |
| H348 | [固定倍数自由盒的一枚磁腿](work/enhancement/wall.md)，H306 温带内平均行误差幂小，仍用 H328 的同一端点因子 | H307，H328，H329，H347 |
| H349 | [外部任意弱端对未动盒的行比较](work/enhancement/port.md)，H306 温带内几乎处处，任意正幂历史上的同时结论 | H325，H329，H347，H348，原单元的[零背景两访](../ising-to-o-n/work/non-gaussianity/interior/trial.md) |
| H350 | [温带中的严格幂](work/enhancement/ridge.md)，在 H306 假设下每个正减键量的真实活动磁二点下界为 $R^{-2+\epsilon}$ | H306，H347，H349，原单元的[高度试验](../ising-to-o-n/work/non-gaussianity/recurrence/repeat.md) |
| H351 | [块内保留一个方向](work/centerlift/profile.md)，H333 的原互信息条件对齐次磁化的要求及依模长选方向的替代条件 | H333，H334 |
| H352 | [逐块子空间](work/centerlift/subspace.md)，三平面定心充分条件只用同记录双副本增压，可保留小幂增长的秩 | H333，H334，H351 |
| H353 | [激活三、四根轴的单步输运](work/manyaxis/step.md)，只保留该次重采的熵损失和条件单位场磁化 | H290，H291，[条件角高矩](work/anisotropy/clock.md) |
| H354 | [两个隔离事件产生的单调信号](work/manyaxis/signal.md)，控制条件磁化后得到共同旋转和三轴重采下的近不变性 | H353 |
| H355 | [任意长的互不相邻细柱](work/manyaxis/strip.md)可同时抹除，重采误差只乘截面积的指数 | H354 的重采定义 |
| H356 | [无色圈上的信号](work/manyaxis/loop.md)，三轴重采误差同时控制配色、半径补抽与单调整圈删除 | B203，H353 |
| H357 | [两平面交换及独立化](work/manyaxis/reflect.md)，对单调对数半径测试按零场圆周二点和实际导数控制一次重采的方差 | H353，H354 的记号，圆周格条件 |
| H358 | [全分量零场中隔离事件的必要条件](work/manyaxis/star.md)，以多臂大偏差去掉条件磁化假设，仍须排除近不变的单调信号 | H295，H354，H357 |
| H359 | [任意多臂球谐正谱](work/extremal/slot.md)，在一个顶点展开相邻各边，切向无迹标记在同一张方向表上读取 | H336，H337 的应用 |
| H360 | [沿热核边的离散频率](work/extremal/strand.md)，一、二荷的两端正项用删边底图的同号插入表示，给逐端一阶二阶导数比较 | H359，D109 |
| H361 | [二荷的常数项及高阶同次部分](work/extremal/flat.md)，底图真桥在第三点的时间总和以及不同桥时间的初等对称函数 | H343，H359，H360，原单元的[绝对时间](../ising-to-o-n/work/non-gaussianity/traceaxis/active.md) |
| H362 | [被动减键导数与净流](work/enhancement/cut.md)，H306 正减键区间中 $(2^{3j}g(2^j)^2)^{-1}$ 可和，且 $R^{3/2}G\to\infty$ | H306，H308，H329，原单元的[穿割](../ising-to-o-n/work/infrared/inverse.md) |
| H363 | [内壳的两支窗](work/enhancement/incline.md)，同一区间中 $2^j g(2^j)$ 可和，$R\log R\,G\to0$ | H329，H347，H362 |
| H364 | [近一次幂窗口上的成对端点](work/enhancement/twin.md)，反设 $g(L)=L^{-1+o(1)}$ 时分离一、二荷共用逐端因子 | H303，H306，H307，H323，H329，H330，H347 |
| H365 | [近一次幂窗口的分离多荷上界](work/enhancement/spacing.md)，仅用真实一、二荷的盒平均单位 | H306，H347，H364 |
| H366 | [在双流相遇处消去随机二荷因子](work/enhancement/gate.md)，二荷增长档的带权相遇比较 | H319，H328–H330，H364，H365 |
| H367 | [排除近一次幂](work/enhancement/seal.md)，若 H306 的无序带存在，连同原始四分量点也有严格优于一次的磁二点上盖 | H306，H319，H330，H364–H366，原单元的[六点交换](../ising-to-o-n/work/large-charge/chargecriterion.md) |
| H368 | [随四轴更新移动低熵律](work/manyaxis/bridge.md)，允许一列预定更新，在两端作保留未动坐标的单向耦合 | H357，H358 |
| H369 | [总强度受限的自适应角势](work/manyaxis/field.md)，全部有限分量的原零场表上同时控制全部有限次场和增边的热点数 | H295，H358 的星计数 |
| H370 | [四轴交换的平方根对数门槛](work/manyaxis/hinge.md)，分开倍率和熵条件 | H357，H368，H369 |
| H371 | [一列可见时的旋转平方公式](work/manyaxis/column.md)，给定隐藏角图上的有号二次型判据可消除 H358 的信号 | H358，球面 Bochner 公式 |
| H372 | [换边树上的尖锐二次型判据](work/manyaxis/twig.md)，常数 $2(d-1)/(d^2-2)$，只在原树点读数 | H371，原单元的[两端角核](../ising-to-o-n/work/longitudinal-zero/terminal.md) |
| H373 | [判据的增维](work/manyaxis/recur.md)，以较低维的常数给出下一维的条件常数 | H371，H372 |
| H374 | [判据的割点拼接](work/manyaxis/joint.md)，任意实交叉项，无须乘以块数 | H371，H372，[固定一根轴](work/dilation/schur.md) |
| H375 | [二维六边形的严格反例](work/manyaxis/hexagon.md)，不能从二维启动单列判据的增维 | H371 |
| H376 | [通场路的首达停止](work/relink/stop.md)，原点得分在首次到达或耗时达标时的条件差直接检验退序，无末点修正 | H239，H250，H276，H340，H342，H343 |
| H377 | [全部通场路撤去后的半径](work/relink/residue.md)，两处合计耗时的任意门槛有严格正相关首项，给原点得分响应 | H250，H276，H279，H342，H343 |
| H378 | [一层同表双副本等价于最优场](work/centerlift/single.md)，最大点横核的谱上界及单层对偶体增压 | G68，H333，H334 |
| H379 | [只试原图齐次场的磁化计数](work/centerlift/homogeneous.md)，六七分量的自由盒定心判据只在中间高度缺估计 | H334，H378 |
| H380 | [有序边缘通场路的扩散与首达](work/relink/speed.md)，靠近零磁化集时扩散常数发散，远端首达和平均访问的牛顿系数消失 | H250，H276，H376，H377，原单元的[同温红外消失](../ising-to-o-n/work/non-gaussianity/summable/uniform.md)及[布朗极限](../ising-to-o-n/work/uniform-phase-diagram/ordering/wiener.md) |
| H381 | [等磁化曲线与稀疏点阵的温度模](work/relink/level.md)，一端零磁化时任意 $\tau<7/104$，三、四分量在有序集边缘还给 H380 的幂次 | A14，H189，H190，H380，[两窗比较](../ising-to-o-n/work/periodic-threshold/factor.md)，[斜轴撤场](work/anisotropy/oblique.md)，[严格衰减输入](input/README.md) |
| H382 | [单列判据的无色圈表示](work/manyaxis/occupation.md)，有号边计数方差与逐圈和平方的比较，保留同副本扣除 | H371，[删圈形式](work/manyaxis/loop.md) |
| H383 | [逆二点阵的混合导数差](work/manyaxis/curl.md)，非高斯四阶余项可在可见轴积分后只留梯度和 Hessian 的交量 | H371 |
| H384 | [条件角度偏向](work/manyaxis/posterior.md)，给定全部互补投影后自选局部窗，逐表允许稀疏硬钉和有界总量的非铁磁改动 | H369 |
| H385 | [球谐乘法矩阵的全阶子式](work/extremal/transmit.md)，任意实际两端图，有序子式全非负，串并外接保留 | A18 的互反根逼近，B226，原单元的[二阶比较](../ising-to-o-n/work/longitudinal-zero/jacobi.md) |
| H386 | [整图匹配下的内部热核替换](work/extremal/replace.md)，三阶子式给其余所有高次球谐同一方向的比较，允许谱低处有小峰 | H385，[加直边的凸性](work/inequality/casimir.md)，H339 |
| H387 | [热核图的整数流和](work/extremal/current.md)，保留随流升维的正核，次数任意 | 球面 Laplace，H336 的平面荷读数 |
| H388 | [大次数主项及严格增量](work/extremal/tail.md)，固定热核图的二次项、一次项、对数项及有界圈格修正，三分量亦有最终单调 | H387，H386 的应用 |
| H389 | [等势面间共同转动](work/extremal/voltage.md)，任意有限热核图两组端口的共同转动可精确分出有效电阻的时间，所有阶读数同有上界 | H335，群热半群，H388 识别尖锐性 |
| H390 | [分流时的独立追加](work/extremal/shift.md)，边全长时互信息和方差填补三分量的费用等号，给相邻根比较的严格余量 | H387 |
| H391 | [不分流时的首份改道](work/extremal/bypass.md)，荷数改变一即能比较两次归一化后的指数小量 | H335，H387，H390 的费用分解 |
| H392 | [长边图的所有球谐次数](work/extremal/long.md)，三分量起回路数有界即可，不限时间比，可在任意串并外接图中作整图匹配替换 | H386，H389–H391，原单元的[次数对数凹性](../ising-to-o-n/work/longitudinal-zero/terminal.md) |
| H393 | [整批撤路与独立加路的公共代价](work/extremal/route.md)，任意分量，出流多项式系数与反推路径的熵消去两种阶乘 | H387 的平面荷记号，D98 只用于补充的余圈界 |
| H394 | [指数边弱星的全部球谐次数](work/extremal/weak.md)，不依赖回路数和点度，另有定图任意正耦合的最终严格根比较 | H386，H393，原单元的[次数对数凹性](../ising-to-o-n/work/longitudinal-zero/terminal.md) |
| H395 | [三、四分量正场点对协方差的逐项界](work/relink/orthogonal.md)，零磁化点与邻温在任意位移处的二点模可取幂小于 $7/52$ | H381，[两个平面比较](work/disorder/charge.md)及[正场横向平方和](../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md) |
| H396 | [一条通场路的两点访问次序](work/relink/sequence.md)，在有序紧温区得到全部局部耗时的联合密度和交替项的余量 | H239，H250，H276，H340，H342，H343，H376 |
| H397 | [首达后的体积得分与角积分得分](work/relink/balance.md)，对所有耗时门槛给出抵消的两个一次项 | H341，H343，H376，H380，H395，H396 |
| H398 | [同一路的离散曲率](work/relink/curvature.md)，不加腿仍可读出 H341 的三次正项 | H341，H376，H380，H396，H397，[空间差分](work/thresholdshell/elbow.md) |
| H399 | [非负横窗标准差的温度模与容量判据](work/relink/window.md)，任意支撑，任意两温幂小于 $3/52$，一温零磁化时小于 $7/104$ | H380，H381，H395 的比较，原单元的[横向投影](../ising-to-o-n/work/center-kernel/projection.md) |
| H400 | [横向核空间差分及低频谱的温度模](work/relink/weight.md)，任意固定阶 | H399，原单元的[跨空带差分](../ising-to-o-n/work/continuity/prediction.md) |
| H401 | [单路相对扣量的空间一阶项非负](work/relink/linear.md)，角积分的半径 Hessian 含直接边修正 | H242，H376，H396–H398，[能量六次幂](work/thresholdshell/specific.md) |
| H402 | [第一层严格增益和比热下界](work/relink/plane.md)，邻温一致的二阶空间矩至少为比热加一的 $19/9$ 次乘常数 | H401，[有序比热](work/thermal/smooth.md)，[一般键表](work/pressure/quarter.md) |
| H403 | [附有停留时间的无色圈](work/manyaxis/thin.md)，条件总时间后独立分色可精确还原任意轴的平方长度表 | H356，H382 |
| H404 | [连续薄化的单圈谱判据](work/manyaxis/flow.md)，积分上谱控制四轴重采，允许随体积次对数增长 | H358，H403 |
| H405 | [指定一圈及单点占用的全部特征值](work/manyaxis/palm.md)，任意图上显式给出 | H403，H404 |
| H406 | [割点拼接的单圈上谱](work/manyaxis/branch.md)，各块点数有界时与块数及深度无关 | H404，H405 |
| H407 | [固定单圈测试的薄化后条件方差](work/manyaxis/risk.md)，正时间平均后无需体积因子 | H382，H404–H406 |
| H408 | [扣除停留时间的全部波动](work/manyaxis/sieve.md)，单圈谱只余普通无色圈的来访数函数 | H403–H406 |
| H409 | [薄化中两份单圈协方差之差](work/manyaxis/bochner.md)，上谱条件可沿实际测试的条件均值来读 | H404，H405 |
| H410 | [重标少量任意长圈](work/manyaxis/paint.md)，对数长度上的单调测试在给定无色时间表后指数集中 | H370，H403 |
| H411 | [忘去时间并增删开放路径](work/manyaxis/mark.md)，只需插入的总配分有下界，允许两端点次数改变 | H356，H370，H410 |
| H412 | [额外坐标给有号二次型的平均余量](work/manyaxis/reserve.md)，矩阵可随已读表改变，至少三根另留轴给严格系数 | H371，H407 的应用背景 |
| H413 | [自洽场下三个横核](work/centerlift/ward.md)，逐点平均和再乘最优磁化后的方向相反 | G6，H378，[角模型局部导数](work/disorder/average.md) |
| H414 | [升两维后的特征多项式](work/centerlift/compound.md)，单列判据在非负窗接任意实窗时可取 $V\le2W$ | H356，H371，[升维主子式](work/inequality/erase.md)，原单元的[单侧荷对数凹性](../ising-to-o-n/work/phase-diagram/charge.md) |
| H415 | [一张短自由柱的正交稀有事件](work/centerlift/entropy.md)，允许幂次增益随宽度缓慢消失的定心判据 | G111，G112，G114 |
| H416 | [薄化与同一事件的单圈信息](work/centerlift/jump.md)，将稀有事件判据交给单圈响应 | H403–H405，H415 |
| H417 | [三层嵌套的一次熵收缩](work/centerlift/channel.md)，只在实际似然输入上检查熵损失即可推出自由盒定心 | G114，H403，H404，H415，H416 |
| H418 | [单圈熵速率的二阶式](work/centerlift/rate.md)，双圈正余项和大响应所需的总时间 | H403–H406，H417 |
| H419 | [单圈熵的停留时间比较](work/centerlift/dirichlet.md)，任意正参数以常数二消去 Dirichlet 补长 | H405，H408，H417 |
| H420 | [给定无色配对后的严格熵收缩](work/centerlift/shape.md)，系数 $k/(N-k)$，定心异常时实际相对熵几乎全由形状承载 | H356，H415，H417，H419 |
| H421 | [每个高荷位置只用一次的切换](work/enhancement/distinct.md)，真实无序带的逐项代换无需近一次幂反设 | H303，H306，H328–H330，H364，H365 |
| H422 | [普通磁化率历史控制二荷](work/enhancement/history.md)，四分量 H306 内获得二荷内向幂和同号四点估计 | H306，H321，H323，H347，H362，H367，原单元的[二荷纪录](../ising-to-o-n/work/non-gaussianity/twoplane/regular.md) |
| H423 | [全部朝向和每个分离三点的下界](work/enhancement/azimuth.md)，也适用于原格的二荷纪录 | H347，H422，原单元的[有向核移动](../ising-to-o-n/work/non-gaussianity/onset/pin.md) |
| H424 | [给定半径的四点正矩](work/enhancement/quartet.md)，同时保留两个同号距离的因子和次幂损失 | H308，H323，H329，H362，H364，H367，H422 |
| H425 | [二荷端点小邻域的平均](work/enhancement/patch.md)，超多项式集中及单点和邻域的负矩 | H308，H323，H324，H329，H362，H364，H422–H424 |
| H426 | [二荷根附近局部化](work/enhancement/focus.md)，三点的两枚普通端剥去同一份系数，剩余读数有任意阶差分界 | H306，H308，H323，H328–H330，H362，H364，H422–H424 |
| H427 | [条件二荷读数的有号磁报告](work/enhancement/filter.md)，沿磁高斯极限在半径平均前保留符号 | H421，H422，H424，H426，原单元的[有号试验](../ising-to-o-n/work/non-gaussianity/blocktilt/survival.md) |
| H428 | [内返样本中的二荷相对秩一](work/enhancement/refocus.md)，条件及真实模型各一份 | H347，H349，H422，H423，H426，H427，原单元的[平移表](../ising-to-o-n/work/non-gaussianity/selection/return.md) |
| H429 | [同表独立两桥相遇](work/enhancement/suture.md)，普通历史及非高斯极限下有 $R^3 b_R^2\ge R^{-o(1)}$，从原点起算 | H306，H324，H329，H347，H422，H424，H428 的记号，原单元的[同图合并](../ising-to-o-n/work/large-charge/twinwick.md) |
| H430 | [格距球内的整数送荷](work/loading/traffic.md)，随机选择内部点使阶乘费用按球面平均负载计算，路长损失任意小 | 独立推导 |
| H431 | [在变大球内重作双角展开](work/loading/replace.md)，内部次数大于半径乘穿出次数时可换成单点半径响应，允许固定点对角切片 | H303，H430，D72 的改路思路 |
| H432 | [多层的高次数尾](work/loading/shell.md)，活动边的上界只耗任意大于 $2/3$ 的对数幂 | H305 的单点分部，H431 |
| H433 | [四分量实际升温的磁化上盖](work/loading/slope.md)，若被动平面可严格减键而仍无序，右邻上盖 $\exp(-c b^{-p})$ 对任意 $p<3/2$ | H305，H432 |
| H434 | [线性半径空间差的全频率下界](work/relink/dispersion.md)，各有序点可取温区一致的严格 Dirichlet 下界 | H401，H402 |
| H435 | [可变长度的严格棋盘估计](work/relink/chess.md)，任意点势及扣量表，在秩三的常数球谐中直接添平方差 | H434 的问题，独立推导，H376，H377 的应用 |
| H436 | [真正访问原点部分的终时得分](work/relink/arrival.md)，三分量靠近零磁化集合时严格有利，任意分量的已用份额有同类结论 | H340，H343，H376，H380，H396，H397，[原点分部](work/thermal/radial.md) |
| H437 | [给定时间门槛下完整得分的首项](work/relink/fraction.md)，三分量取任意正耗时尾，四分量门槛大于 $1/5$，更高分量大于 $2/(N+2)$ | H343，H380，H436 |
| H438 | [同点半径得分与各阶同号荷](work/relink/self.md)，任意非齐次表二荷的时间加权平方和，退序要求非对角负部至少付 $14/71$ 倍对数 | H376，H377，H435，H436，[同号荷 Gram 阵](work/anisotropy/virtual.md)，[单点微分](work/thermal/radial.md)，[终点估计](work/anisotropy/combine.md) |
| H439 | [仅看普通圈删留后的访问数](work/centerlift/erase.md)，有限字母熵判据及不加改权限制时的反例 | H415，H417，H420，[给定访问表](work/center/visit.md)，[两平面剩余律](work/center/occupation.md) |
| H440 | [任意多组自选访问门槛的比较](work/centerlift/certificate.md)，按单份证明所需的对数费用计，不乘候选数 | H439，[分量次数](work/center/loop.md) |
| H441 | [访问数的局部奇偶补全](work/centerlift/repair.md)，允许等号和零值，依次选点的相对熵至多为常数乘平均点数 | H440 |
| H442 | [弱全分量记录恢复信号](work/manyaxis/readout.md)，高斯噪声或独立稀疏自旋，平均方差费用按读数的局部梯度计 | H315，H358，H370，原单元的[条件互信息](../ising-to-o-n/work/continuity/noisy-path.md) |
| H443 | [一根轴的对数绝对值转动](work/manyaxis/axis.md)，无额外正底，不要求测试单调 | H357，H369，H370 |
| H444 | [隔点及互补方向高斯记录](work/manyaxis/cross.md)，保持两块的反向格条件，六分量起允许在一个独立集上同时更新全部轴 | H370，H410 |
| H445 | [只给出互补普通圈的到访数](work/manyaxis/counts.md)，五分量起保有两平面单调函数的负相关和方差上界 | H356，H370，H403，H439，H444，[两块长度比较](work/center/occupation.md) |
| H446 | [固定分母的普通圈薄化判据](work/manyaxis/discrete.md)，只给出整数访问表，不需零步圈和时间 | H403，H404，H445 |
| H447 | [未动盒的带权磁行](work/enhancement/carrier.md)，小盒平均有界即可对任意弱端控制稀集损失 | H306，H324，H326，H328，H329，H348，H349 |
| H448 | [条件角双层的重叠](work/enhancement/affine.md)，扣掉二阶项后有带插入的解析极限 | H306，H328–H330，H367，H422，H427，原单元的[二点扣除](../ising-to-o-n/work/non-gaussianity/fock/tensor.md) |
| H449 | [两层折叠及分隔环](work/enhancement/rim.md)，实际平稳表上的点裂最高次数与下降关系 | H367，H422，H428，H448 |
| H450 | [非高斯部分的同号点裂消失](work/enhancement/top.md)，有限历史常数部分等价于某一固定平移上二荷损失有增量 | H422，H423，H428，H448，H449，原单元的[复返点裂](../ising-to-o-n/work/xy-cft/kelvin/orbit.md) |
| H451 | [同号团的任意阶真多点上界](work/enhancement/bundle.md)，普通历史时保留每个近二枚团的增益 | H306，H323，H362，H422 |
| H452 | [高荷角矩在半径表上的全阶正矩](work/enhancement/tangle.md)，保留 H451 的全部因子到次幂 | H329，H367，H424，H451 |
| H453 | [被动块为单个符号时的球内改路](work/loading/sign.md)，三分量的高次数尾和主动响应，另有被动边上下比较 | F205，H430–H432，[标量比较](work/axis/comparison.md) |
| H454 | [三分量的真实平面升温](work/loading/plane.md)，被动减轴仍无序时同有 H433 的上盖，三、四分量还同时控制零场冻结后的圆周磁化 | H257，H304，H305，H433，H453 |
| H455 | [三分量的局部中性测试](work/loading/triple.md)，真实减轴无序带内的半径极限、方向比较和局部响应 | H303，H306，H307，H453，H454 |
| H456 | [三分量的整表条件分解](work/loading/moment.md)，减轴带内几乎处处的全部正矩、许可逆矩、逐端分解及磁窗 | H257，H266，H267，H308，H309，H319，H324–H330，H454，H455 |
| H457 | [三分量的两个壳和](work/loading/range.md)，减轴带中每个正减量上三半幂倒数平方及一次幂归一二点均可和 | H347，H362，H363，H455，H456 |
| H458 | [三分量的两场角流 Gram 比较](work/loading/minimum.md)，取两份余量的较小者，指数精度下只损双对数 | H266，H320，H321，H453 |
| H459 | [三分量减轴带中的二荷窗下界和严格衰减](work/loading/window.md)，原发散点也满足 $G(x)\lesssim (1+\lvert x\rvert)^{-1-\epsilon}$ | H323，H347，H364–H367，H455，H456，H458 |
| H460 | [真实场上盖和逐表磁化倒数积分](work/loading/field.md)，三、四分量减键带内小场上幂严格超过五分之一，正减量处三次逆矩可积 | H322，H329，H362，H367，H433，H454，H456–H459 |
| H461 | [三分量被动符号的逐表唯一性](work/loading/bridge.md#即使给定整表被动符号的边界影响仍指数小)，正减轴时任意固定窗边界影响指数小，不要求发散 | [弱轴换色](work/axis/transverse.md)，H455 的极限 |
| H462 | [三分量的未平方真腿行列式及二荷历史](work/loading/bridge.md#三分量真实四标签)，普通历史上也有同表相遇的二荷下幂 | H347，H422，H424，H429，H455–H457，H459，H461 |
| H463 | [真实表上二荷的局部权](work/enhancement/weight.md)，同时控制一行二荷和分离三点 | H324，H349，H364，H425，H426，H447，H451，H452 |
| H464 | [在每处只使用一次二荷的乘积](work/enhancement/ledger.md)，普通腿按同一端因子定标，格胞平均后有幂次误差 | H349，H421，H447，H451–H452，H463 |
| H465 | [从活动端作一次交换](work/enhancement/single.md)，标记数不进入辅助距离的额外幂次 | H447，H452，H463 |
| H466 | [弱桥的分格时间与停后自选集](work/enhancement/mass.md)，普通历史下以二荷权衡量所选集的体积 | H348，H447，H451，H452，H463–H465，原单元的[自选体积](../ising-to-o-n/work/non-gaussianity/radius/adaptive.md) |
| H467 | [高斯磁场经验根上的联合二荷磁链](work/enhancement/spine.md)，真实分离核的混合累积量和 $2\alpha^2 G^2\le K\le4\alpha^2 G^2$ | H428，H451，H452，H464–H466，原单元的[完整磁链](../ising-to-o-n/work/non-gaussianity/branch/identity.md) |
| H468 | [给定互补到访数后两块读数的凸序](work/manyaxis/balance.md)，允许平方长度和的任意有号加权 | H370，H445 |
| H469 | [互补长度的截断对数](work/manyaxis/slack.md)，不假设来访数有上界，比较单调测试的协方差 | H370，H445，H468 |
| H470 | [给定互补次数时的体积输运](work/manyaxis/pressure.md)，按零场次数分布平均，小于体积的平均熵给平均位移消失 | H291，H445，H468，H469，[任意点集](work/sampling/sparse.md) |
| H471 | [离散薄化末端的单圈检验锥](work/manyaxis/cone.md)，非线性访问测试和真实跳跃的锥投影上谱 | H372，H382，H445，H446 |
| H472 | [一整色的次数 Laplace 读数](work/manyaxis/packet.md)，四轴余图的偶阶部分和压强 | H445，H471 |
| H473 | [任意有界度图的足够长细分](work/manyaxis/wire.md)，所有顶点的有号单列判据有严格余量 | H357，H371，H372，H374，H375 |
| H474 | [带状核的 Abel 变换](work/extremal/abel.md)，所有球谐对应一列频移，热核只须补有限个低频 | [单幂计算](work/inequality/matrix.md)，[热核正展开](work/extremal/escape.md) |
| H475 | [并联热核的全虚角估计](work/extremal/saddle.md)，任意大虚移的相对误差及离开主段的指数余量 | H474 |
| H476 | [短热核并联的精确指数与内部替换](work/extremal/short.md)，固定条数，三分量起，不限制时间比或球谐次数 | H385，H386，H474，H475 |
| H477 | [横向行列式中去掉整个电势区间](work/extremal/metric.md)，正交补有正谱恰在两端有多条简单路时 | 图上分部，[共同转动的电势](work/extremal/voltage.md) |
| H478 | [复电势单边的全域椭圆界及局部展开](work/extremal/ellipse.md)，任意大实移仍有角和横向偏离的高斯代价 | H474，H475 |
| H479 | [任意固定热核图的复电势展开](work/extremal/network.md)，横向矩阵行列式给一致主项 | H477，H478 |
| H480 | [任意固定图的短时间精确球谐定理](work/extremal/frozen.md)，三分量起，边长比有界，所有次数同时成立且允许内部替换 | H385，H386，H474–H479 |
| H481 | [普通图的相邻球谐二阶差](work/extremal/second.md)，上界为 $(M+o(1))/n$，图固定，统一于全部边强 | H393，原单元的[球谐次序](../ising-to-o-n/work/longitudinal-zero/terminal.md) |
| H482 | [固定图强耦合时关于球面谱的严格对数凸性](work/extremal/strong.md)，普通指数图，二维起，全部次数 | H386，H474，H479 的移位，H481 |
| H483 | [用条件一访本身作标记体积](work/enhancement/flank.md)，在单表的二访中扣掉纯对 | H424，H426，H428，H447，H463–H467 |
| H484 | [固定同一根时的两访与三访](work/enhancement/clasp.md)，用真图反射估计短距抵消 | H451，H464，H466，H467，H483 |
| H485 | [单表大盒的磁探针](work/enhancement/margin.md)，在内部恢复分离磁读数 | H324，H347，H451，H464–H467，H483，H484 |
| H486 | [负二荷端的复制](work/enhancement/replica.md)，先平均行再从虚轴消掉首项 | H447，H464，H466，H467，H483–H485 |
| H487 | [二荷加权终点退回实际终点](work/enhancement/terminal.md)，排除终点附近零时间 | H347–H349，H447，H463，H464，H466，H467，H483–H486 |
| H488 | [固定未动倍率的入步及壳补偿](work/enhancement/refund.md)，高斯经验根上单表的有序时间矩 | H349，H428，H466，H483，H485–H487 |
| H489 | [锥内换端与长段保留率](work/enhancement/prism.md)，在高斯经验根上可取磁化率比的平方根并付任意小幂 | H348，H423，H428，H447，H452，H463，H466，H483，H488，原单元的[长段筛选](../ising-to-o-n/work/non-gaussianity/growth/long.md) |
| H490 | [整颗活动星的高端比较](work/upgrade/switch.md)，四分量在被动减键后允许固定比例的独立删点 | H256，H305 |
| H491 | [活动星的第一次数矩](work/upgrade/moment.md)，三、四分量用角分部消掉二荷，只留两步点积 | H432，H453，H458 |
| H492 | [卷积有界的活动边及最近邻加尾](work/upgrade/tail.md)，前者能传递固定温差，后者为 $b$ 的增量只需起点处 $O(b^2)$ 的尾 | H256，H453，H491 |
| H493 | [最近邻的零场四阶协方差判据](work/upgrade/curvature.md)，若成立则减键无序传到右邻域 | H491，H492，[有序周期极限](work/thermal/casimir.md) |
| H494 | [普通长圈在低温超过树常数](work/manyaxis/bend.md)，每个维数都可严格，单步强度趋大 | H371，H372，H375 |
| H495 | [全部电阻趋零的单列最佳常数](work/manyaxis/cold.md)，主项为树常数，允许节点数受控增长 | H371，H372 |
| H496 | [不同速度强键团的收缩](work/manyaxis/collapse.md)，极限只余商图与树常数 | H374，H473，H495 |
| H497 | [加一点时不改善的必要秩条件](work/manyaxis/split.md)，逐星二阶响应至多秩二 | H496 |
| H498 | [单列上确界随点数加倍严格增加](work/manyaxis/growth.md)，只需起点严格超过树常数 | H371，H494，H496，H497 |
| H499 | [均场连接消掉一个负方向](work/manyaxis/mean.md)，保留全部原测试的横向二次型 | H371，H473，H498 的记号，原单元的[实锥稳定性](../ising-to-o-n/work/continuity/cone-source.md) |
| H500 | [逐层均场反例](work/manyaxis/hierarchy.md)，一般有限图中 $d=2,3,4$ 单列比无界，$d=5,\ldots,9$ 亦能严格超过一 | H371，H498，H499 |
| H501 | [固定度数和边强的端口模拟](work/manyaxis/degree.md)，$(D-1)m_d(B)>1$ 时单列上确界同一般图 | H500，球面单边谱 |
| H502 | [重复二点匹配的四维反例](work/manyaxis/match.md)，真实匹配的无权 Laplace 阵也可有无界比 | H371，H471，H499，H500 |
| H503 | [等长细分立方格的共同根磁化长度](work/folded/mode.md)，$d\ge4$，另有遍历态混合和单点球谐 | [根图反射](../ising-to-o-n/work/continuity/plane.md)，[条件重采](../ising-to-o-n/work/continuity/resample.md)，[淬火变分](../ising-to-o-n/work/continuity/quenched.md)，[磁化长度](../ising-to-o-n/work/continuity/sphere.md) |
| H504 | [细分周期盒的共同方向和接触面](work/folded/port.md)，根磁化在低温有正底，路内点随根选向，两块的面平均接触读出方向点积 | H503，[长路红外界](work/disorder/port.md) |
| H505 | [八份折回的格子嵌入](work/folded/tile.md)，固定长度的细分周期盒布成诱导图，六面均留可选端口 | [格路折线](work/disorder/reentry.md#周期诱导图的嵌入) |
| H506 | [一个固定低温上的三维诱导图模拟](work/folded/model.md)，$d\ge4$，非负块平均的联合律逼近任意有限铁磁图，故也有 H500 的单列障碍 | H500，H503–H505，[单路展开](work/disorder/comb.md#一条长路) |
| H507 | [一个普通端与一个任意弱端合并](work/enhancement/collapse.md)，单表上允许任意删弱外部 | H347，H422–H424，H447，H463，H466，H483，H485，H487 |
| H508 | [弱端与远窗的同号损失](work/enhancement/sprout.md)，普通历史间的固定跳步 | H349，H422，H451，H452，H464，H466，H489，H507 |
| H509 | [在两个近纪录处压低单根命中常数](work/enhancement/leap.md)，不把常数从下截到一 | H347，H349，H350，H447，H487，H507，H508 |
| H510 | [两类高度段及经验增量](work/enhancement/altitude.md)，普通历史和半次历史分开计费 | H350，H422，H428，H450，H488，H489，H509 |
| H511 | [四分量正减键处的严格三半下幂](work/enhancement/ceiling.md)，无序带中每个正减量处 $G(x)\gtrsim (1+\lvert x\rvert)^{-3/2+\epsilon}$ | H306，H329，H347，H362，H367，H429，H450，H510 |
| H512 | [三分量的严格三半下幂和逐表场的双侧严格幂](work/loading/height.md)，三、四分量正减量处均可把场指数严格夹在五分之一与三分之一之间 | H347–H350，H421–H429，H447–H452，H455–H467，H483–H489，H507–H511 |
| H513 | [同一折回图的两种邻温模拟](work/folded/adjust.md)，$d\ge4$，任意固定低温下可只改变一批指定宏观边，另有两键检验 | H503–H506 |
| H514 | [周期相邻胞的同端口长连接](work/folded/cable.md)，保持相同的前后端口及真实反射费用 | H504–H506，H513，[长路红外界](work/disorder/port.md)，原单元的[角荷下界](../ising-to-o-n/work/embedding/charge-axis.md) |
| H515 | [固定低温及任意小指定温差的周期重入检验](work/folded/reentry.md)，四分量起等价于所有有限图上两键协方差非负，仅限有空处的图 | H482，H513，H514，[胞内放大与判别](work/disorder/reentry.md) |
| H516 | [指数能量的内部均值估计](work/upgrade/elliptic.md)，截断后只损截断势的多项式 | Caccioppoli、三维 Sobolev |
| H517 | [固定边通量的格流近极小](work/upgrade/flux.md)，用连续对偶势把大流量传到内盒 | H516 |
| H518 | [两副本球内的 Walsh 精确反演](work/upgrade/walsh.md)，把每一枚高次数按流代价计入 | H431，H453，H517 |
| H519 | [高次数密度跨越超多项式尺度](work/upgrade/growth.md)，三、四分量的单星上界 | H432，H517，H518 |
| H520 | [右邻磁化比任意固定逆幂的指数还小](work/upgrade/scale.md)，仍以减互补块有零磁化为条件 | H433，H454，H519 |
| H521 | [两色的高似然同时压到四个单根](work/boundarylift/root.md)，远改图和带号面记录的必要条件 | H220，H285，H287，原单元的[异号比较](../ising-to-o-n/work/xy-cft/twoleg/link.md) |
| H522 | [从单根到改动区的实际接线链](work/boundarylift/path.md)，每个内切口均有强接线 | H521，原单元的[带标记线](../ising-to-o-n/work/xy-cft/clock/wire.md) |
| H523 | [单根等价类上的共同事件](work/boundarylift/class.md)，少数一侧要求两色均有相反的不同贯通类 | H522，原单元的[两层比较](../ising-to-o-n/work/xy-cft/stress/opposite.md) |
| H524 | [给定同一振幅重复抽自由 FK](work/boundarylift/repeat.md)，以重复穿越检验单色接线紧性 | H200，H211，原单元的[重复开闭](../ising-to-o-n/work/xy-cft/clock/double.md) |
| H525 | [可删块间的接线交比](work/boundarylift/bridge.md)，从发散接线截出任意细邻域均强接线的连通紧集 | H200，原单元的[实场交比](../ising-to-o-n/work/xy-cft/channel/sign.md) |
| H526 | [非唯一时共同横越的连通紧集](work/boundarylift/trace.md)，XY 临界无穷份仅共用振幅的普通开闭均须含该集的尺度极限 | H211，H524，H525 |
| H527 | [终端方窗的缓变权](work/enhancement/aperture.md)，任意弱端的单根常数可以无次幂误差地放大 | H324，H329，H349，H509–H511 |
| H528 | [同表两桥在两档真历史间的分离相遇](work/enhancement/link.md)，保留四分之一的二荷增量 | H422，H428，H429，H507，H508，H527 |
| H529 | [单根近纪录处的严格相对三半幂](work/enhancement/track.md)，只要求一端从普通纪录起算 | H367，H450，H510，H511，H527，H528 |
| H530 | [同表独立副本的重叠位置](work/enhancement/trace.md)，在核乘积转移中每一处付局部二阶矩 | H324，H328–H330，H528，原单元的[重叠](../ising-to-o-n/work/xy-cft/virial/overlap.md) |
| H531 | [以真核转移条件四阶亏损](work/enhancement/hinge.md)，次幂亏损的三次幂比较 | H306，H329，H530，原单元的[正交变分](../ising-to-o-n/work/xy-cft/virial/critical.md) |
| H532 | [近高斯处的同表亏损向外放大](work/enhancement/amplify.md)，要求归一亏损不比次幂更小 | H367，H530，H531，原单元的[两种重叠](../ising-to-o-n/work/xy-cft/recurrent/cross.md) |
| H533 | [首次到达次幂亏损及全部普通相对幂](work/enhancement/board.md)，四分量真减键带好参数处亏损有正底、二荷比相对幂小 | H422，H428，H450，H510，H511，H527–H529，H532 |
| H534 | [两任意弱端按命中支付一次时间](work/enhancement/harbor.md)，给出 $\sqrt R\le t\le R$ 上 $t^3b_t^2\lesssim R^3b_R^2$ | H447，H464，H483，H507，H528，H533 |
| H535 | [易面图的角比较和两种正交钉扎](work/passage/angle.md)，三、四分量钉弱轴对同向密度的抑制不超过钉正交强轴 | 原单元的[球面两荷](../ising-to-o-n/work/continuity/cone-source.md)、[相对角零点](../ising-to-o-n/work/lee/phase/angle.md)、[任意角比较](../ising-to-o-n/work/ising-ii/annulus/twist.md)，[半径极端界](work/resample/spray.md) |
| H536 | [钉被动方向分隔活动记录](work/passage/cut.md)，单向密度上界按曲率平方计，同时删两块给总变差 | H535 |
| H537 | [硬端引起的远处半径改点数](work/passage/price.md)，与多减一部分被动键的无场表比较，按真实曲率一次计 | H256，H453，H535，[保序最大耦合](work/enhancement/band.md) |
| H538 | [原表上冻结曲率紧给真实硬端曲率有界](work/passage/relay.md)，较小减量直至原温，平均或固定高分位数均可 | H535，H537，原单元的[球面源强比较](../ising-to-o-n/work/ising-ii/vector.md)、[多端角比较](../ising-to-o-n/work/lee/phase/rayleigh.md) |
| H539 | [梯度接近极大值的定量体积](work/upgrade/level.md)，用薄层截断控制连续解 | H516 |
| H540 | [近极小格流保留次数高度](work/upgrade/density.md)，把体积占比移到相邻大盒 | H517，H539 |
| H541 | [由单边起步](work/upgrade/start.md)，近极大次数的离散调和差分 | H540 |
| H542 | [保持高度到指数半径](work/upgrade/height.md)，三、四分量的双层高次数尾 | H517–H519，H540，H541 |
| H543 | [真实活动平面和原温右邻的双重指数上界](work/upgrade/double.md)，固定温差仍未知 | H454，H520，H542 |
| H544 | [双层内部换回边界带荷的真实流](work/upgrade/boundary.md)，四分量只付单层费用 | H518，原单元的[局部换位](../ising-to-o-n/work/embedding/energy.md) |
| H545 | [有界面荷密度下局部过高次数的大偏差判据](work/upgrade/cell.md)，足以处理四分量固定温差，H642 另得所需响应 | H493，H518，H539，H544 |
| H546 | [固定内偏差要求每个内切口的大配分比](work/boundarylift/hole.md)，在 XY 磁化率起点对数至少为 $(\log r)^{5/2}$ 阶 | H211，H214，原单元的[全尺度曲率](../ising-to-o-n/work/xy-cft/operator/uniform.md) |
| H547 | [停时后集中外次数表的约束](work/boundarylift/port.md)，允许少量定位点 | H546，[停时外多项式](work/radial/port.md)、[两列条件律](work/interface/posterior.md) |
| H548 | [只付所有可能外次数表的数目](work/boundarylift/support.md)，不限制停时区域直径及总出容量 | H547，[容量记录](work/radial/tilt.md) |
| H549 | [双流之并的任意有限预删点](work/boundarylift/cut.md)，以首份硬钉双角比较处理多点 | [一点例外](work/interface/dual.md)、原单元的[双角比较](../ising-to-o-n/work/ising-ii/annulus/twist.md) |
| H550 | [预删点按点对磁关联总和付费](work/boundarylift/sparse.md)，允许无穷稀疏集 | H546，H549，原单元的[串联与分片](../ising-to-o-n/work/lee/series.md) |
| H551 | [任意分量非唯一时的同向钉扎响应](work/boundarylift/pin.md)，在每个足够大环中检验 | H211，H525 的问题背景 |
| H552 | [XY 单张外壁和连续的同向钉扎](work/boundarylift/onewall.md)，内侧只在原图和删盒图中选取 | H546，H551，原单元的[带背景的移动](../ising-to-o-n/work/xy-cft/risk/background.md) |
| H553 | [非参考纯态的全部方向实际开路](work/boundarylift/ray.md)，XY 磁化率临界点在多项式尺度环内要求至少 $(\log r)^{3/2}$ 阶顶点不交路 | F8，F12，H211，H214，原单元的[两重余量](../ising-to-o-n/work/xy-cft/density/clean.md) |
| H554 | [小正场下的局部表序](work/passage/field.md)，以略多减被动键的零场表支配，任意多项式区域和预定误差幂 | H256，H306，H453，H455，H460，[易面高矩](work/anisotropy/clock.md)，[逐点保序耦合](work/enhancement/band.md) |
| H555 | [任意固定半径表上的正场角词截断](work/passage/local.md)，横向路按步有指数尾且一次场导数有界 | 原单元的[正场开路](../ising-to-o-n/work/xy-cft/arm/vacuum.md)、[逐步削弱](../ising-to-o-n/work/lee/transverse.md) |
| H556 | [真实、冻结及只对圆周求导的三种斜率](work/passage/slope.md)，按磁词期望单位有幂次误差 | H554，H555，原单元的[球面两荷](../ising-to-o-n/work/continuity/cone-source.md)、[半平面比较](../ising-to-o-n/work/lee/slit.md)，[短段变差](work/enhancement/meso.md) |
| H557 | [同表实桥对停前邻域的访问](work/enhancement/moat.md)，体积幂可接近二分之一 | H447，H451–H452，H463–H466，H533，H534 |
| H558 | [标记两侧的迟返时间](work/enhancement/ford.md)，二荷平方和增长若有平台则近标记后不再回访 | H347，H422，H447，H508，H533，H534，H557 |
| H559 | [真表上的反向配偶及二荷严格相对幂](work/enhancement/valve.md)，$Y_R\asymp R^3 b_R^2$ 且有向外严格正幂 | H429，H451，H464，H528，H533，H534，H557，H558，原单元的[两头首次入口](../ising-to-o-n/work/xy-cft/aperture/interval.md) |
| H560 | [正场的单根命中](work/enhancement/mast.md)，中间区域磁化小于弱场门槛时给出上盖 | H347，H508–H510，H527，H533 |
| H561 | [冻结表上硬边界的单点和小盒](work/enhancement/dock.md)，保留同一硬端磁化的历史上盖 | H324，H326，H329，H533，H560 |
| H562 | [原表小场的自然尺度若成立则标准柱有界](work/enhancement/beam.md)，无须真图硬端仍按零场取表 | H460，H533，H560，H561，原单元的[标准柱换端](../ising-to-o-n/work/xy-cft/comparison/entry.md) |
| H563 | [零场二荷的逐点系数](work/enhancement/fork.md)，普通和二荷可在同一位置跨副本任意次重复 | H324，H328，H329，H425，H451，H452，H533，H559 |
| H564 | [真实场的二荷定标及分离磁词](work/enhancement/spar.md)，按实际活动磁化选径，尚未求出场强与半径的反向界 | H422，H451，H460，H533，H556，H559 |
| H565 | [有场条件多点的次幂正矩](work/enhancement/rig.md)，允许非零总荷及近二枚团 | H452，H554，H555，H561，H564 |
| H566 | [在有场表使用零场的两种端点](work/enhancement/pier.md)，条件多点全阶无损及跨多项式距离的分解 | H554–H556，H563–H565，[中性预算](work/enhancement/budget.md)、原单元的[解析图](../ising-to-o-n/work/ward/flux/chart.md) |
| H567 | [三分量余轴的相对幂及二荷端点](work/loading/ratio.md)，给 H564–H566 的三分量零场前提和 H562 的移用 | H455–H459，H461，H462，H512，H527–H534，H557–H563 |
| H568 | [正场条件图的全部格胞定标](work/enhancement/shale.md)，可在真场表上直接取一、二荷均值作两种端因子 | H554–H556，H563–H567 |
| H569 | [近处交点和有限自由盒的斜率检验](work/enhancement/keel.md)，大部分点上的远距平方和小则齐次场达到自然尺度 | H460，H555，H556，H559，H564–H567，原单元的[重复配偶检验](../ising-to-o-n/work/xy-cft/surplus/local.md) |
| H570 | [单表上选出端点集](work/distant/core.md)，在多项式区域内同时使用撤场的实际长距离与带场的截断距离 | H329，H452，H456，H554，H559，H563，H566，H567 |
| H571 | [各点各自取最近距离](work/distant/nearest.md)，在同一冻结图的格距链上移动二荷的伙伴 | H570，原单元的[指定腿交换](../ising-to-o-n/work/large-charge/dipole.md)、[逐腿权](../ising-to-o-n/work/large-charge/tensorhardy.md) |
| H572 | [按平方和给二荷实场计费](work/distant/weight.md)，单表好点上的自选权，损失任意小幂 | H571，原单元的[纯二荷交换](../ising-to-o-n/work/non-gaussianity/radiallaw/charge.md)、[正场补奇偶](../ising-to-o-n/work/xy-cft/pulse/tilt.md) |
| H573 | [一枚远标记和另一座格胞的加权时间](work/distant/record.md)，用同一辅助窗保留一次 Ward 行和 | H555，H570，H571，原单元的[中间端换位](../ising-to-o-n/work/xy-cft/amplitude/face.md) |
| H574 | [按异常位置数配二次场](work/distant/exception.md)，异常比例得到可和的第四次幂 | H572，H573，原单元的[横场二次变分](../ising-to-o-n/work/xy-cft/surplus/quadratic.md) |
| H575 | [保留点间的一次和给出平方和小量](work/distant/criterion.md)，可接 H569，一次和见 H593 | H566，H567，H569 的检验，H573，H574，原单元的[六面预测](../ising-to-o-n/work/continuity/prediction.md) |
| H576 | [只有一份任意小的负匹配时仍无界](work/manyaxis/faint.md)，四分量确定矩阵的逐项余量不足 | H501，H502 |
| H577 | [正半定耦合矩阵的谱顶严格小于分量数时四轴重采有隙](work/manyaxis/margin.md)，所有平方可积测试 | H371，H444，H500 的问题背景 |
| H578 | [单列 Hessian 的符号平均及弱负部](work/manyaxis/parity.md)，用真实二次谐波范数 | H371，H414，H499，H576 |
| H579 | [非负平方窗的一元函数](work/manyaxis/ridge.md)，任意光滑函数有一致二阶余量 | H371，H499，原单元的[异轴负关联](../ising-to-o-n/work/os/vector/cluster.md) |
| H580 | [真实分量数下的一列均场极限](work/manyaxis/visible.md)，给定整列后有额外随机质量 | H499，H500 |
| H581 | [五分量复制和集体校正的统一余量](work/manyaxis/dampen.md)，逐层真实均场极限的系数为 $5/6$ | H500，H577，H580 |
| H582 | [任意确定矩阵的均场提升](work/manyaxis/matrix.md)，同一余量推广到所有确定测试 | H499，H500，H580，H581 |
| H583 | [逐层极限保留两个非负测试的符号约束](work/manyaxis/conserve.md) | H500，H502，H582 |
| H584 | [逐层极限有号测试的高维最优值及等价加强](work/manyaxis/value.md)，没有给出一般图一致上界 | H499，H500，H582 |
| H585 | [一次临界升图的全函数谱隙](work/manyaxis/liftgap.md)，允许副本数无界 | H499，H577 |
| H586 | [补对角后正半定且秩至多四](work/manyaxis/gram.md)，任意强度有一致四轴谱隙 | H371，H577，原单元的[弦定位](../ising-to-o-n/work/ising-ii/annulus/chord.md) |
| H587 | [足够弱的任意底图及任意强度非负秩一项](work/manyaxis/background.md)，谱隙仍有统一下界 | H499，H577，H586 |
| H588 | [在真实有场表上选点](work/rowfield/support.md)，允许少量例外位置组，普通行有高于平方的矩 | H328，H329，H347，H452，H554，H555，H559，H563–H567 |
| H589 | [两端外的横向核排成匹配](work/rowfield/label.md)，$M$ 次标记最多付行上盖的 $M/2$ 次方 | H588，原单元的[横向交换](../ising-to-o-n/work/xy-cft/pulse/exchange.md) |
| H590 | [核心点稀疏时间及停止后的余程](work/rowfield/sparse.md)，同时用局部尺度与全局行上盖 | H588，H589，原单元的[稀疏时间](../ising-to-o-n/work/xy-cft/pulse/sparse.md) |
| H591 | [起点加权和场路计时](work/rowfield/measure.md)，反射只在真实图同根出盒使用 | H347，H555，H564，H588–H590，原单元的[场路](../ising-to-o-n/work/xy-cft/pulse/path.md) |
| H592 | [横向二荷的次线性行和](work/rowfield/trace.md)，逐表上界 $R$ 给表与体积平均上界 $C R^{2/3}$ | H564，H588–H591 |
| H593 | [漏点任意少的一次和](work/rowfield/weight.md)，有限自由角盒逐表选点及整格平移协变两种形式 | H555，H556，H566，H588，H592 |
| H594 | [三、四分量无序带内的场定标及真实环带](work/passage/scale.md)，平均原表曲率有界传回零减量，带内好参数一臂双向定标 | H535，H538，H556，H561，H562，H564，H567，H569，H575，H593 |
| H595 | [厚层给定活动投影后的指数分隔](work/passage/belt.md)，活动记录有相对误差，全部真实记录有单向比较 | [弱轴换色](work/axis/transverse.md)，H461，H535 的角比较，原单元的[两组截断](../ising-to-o-n/work/os/cluster.md)及[单点响应](../ising-to-o-n/work/lee/response.md) |
| H596 | [真实活动硬端的局部密度](work/passage/marker.md)，有限组联合密度的乘积替换只损指数小量 | H535，H536，H538，H594，H595 |
| H597 | [真实接线的串联与弱化](work/passage/chain.md)，从原温发散得到所有环带的曲率正底 | H535，H538，原单元的[圆周串联](../ising-to-o-n/work/lee/series.md) |
| H598 | [真实小接线严格超过平方根](work/passage/wire.md)，可传回原温并带任意被动正场 | H535，H538，H594，H596，H597，原单元的[块最大相关](../ising-to-o-n/work/continuity/maximal.md)及[小接线证明](../ising-to-o-n/work/xy-cft/smoothing/pin.md) |
| H599 | [只撤内场的一荷小接线](work/flat/ordinary.md)，原表角图及其删弱图在全部多项式尺度得到普通两端的比 | H533，H560–H562，H567，H594 |
| H600 | [以当地角配分归一实现反向删边](work/flat/reverse.md)，取表平均后全格活动投影与原表的角自由盒互相连续到任意幂小的余项 | H562，H594，H599，原单元的[固定比例切口](../ising-to-o-n/work/xy-cft/stress/volume.md) |
| H601 | [两枚任意弱端命中后的实际损失](work/enhancement/reef.md)，在正密度子集上用一、二次时间比较 | H349，H423，H447，H466，H485，H507，H508，H528，H534，H563，H564，H567，H568，H571，H594 |
| H602 | [原表角图的中间正场、硬端替换及两阶接线](work/enhancement/shoal.md)，第二谐波也取得正确尺度比 | H464，H561，H562，H567，H568，H594，H601，原单元的[随机加场](../ising-to-o-n/work/xy-cft/twoleg/annulus.md)及[硬端替换](../ising-to-o-n/work/xy-cft/winding/replace.md) |
| H603 | [三向钉扎及有向密度](work/shield/orthogonal.md)，已有活动场时用指定混合曲率及总曲率控制两种极端 | H535，H536，原单元的[正背景角压强](../ising-to-o-n/work/xy-cft/risk/background.md) |
| H604 | [对数倍自然剂量在真实表上的密度](work/shield/weight.md)，允许传递非单调事件到任意幂小的例外 | H324，H329，H537，H554，H561，H567，H594 |
| H605 | [先读正场横路中段](work/shield/middle.md)，从任意两侧降到中间自由角图 | 原单元的[实色开路](../ising-to-o-n/work/lee/screen.md)及[横向 Ward](../ising-to-o-n/work/xy-cft/arm/vacuum.md) |
| H606 | [一层真实正场同时屏蔽强、弱两种边界](work/shield/ring.md)，对整个内部活动投影达到任意负幂 | H535，H594，H596，H601–H605 |
| H607 | [零场极端边界的半径差及中性差](work/shield/volume.md)，带内几乎处处达到体积倒数乘对数幂 | H256，H303，H453，H455，H594，H606 |
| H608 | [宏观内盒半径表的两向相对熵](work/shield/radial.md)，距壁正比例处对两极端得 $O_\epsilon(R^{-1+\epsilon})$，亦给两块表的总变差分隔 | H461，H561，H594–H596，H607，[有序最大耦合](work/enhancement/band.md) |
| H609 | [任意活动读数给定表的均值只需近表](work/shield/local.md)，条件方差有负幂，两份有界读数的表协方差消失 | H562，H594，H607，H608 |
| H610 | [定次重复后选一份表](work/flat/average.md)，给出磁聚点的条件矩及两侧留空的算子范数 | H319，H533，H563，H567，H594，H599，H600 |
| H611 | [固定同一外壁后的位置平均](work/enhancement/wharf.md)，保留稀释中所需的高阶均值 | H594，H602，原单元的[两端信息](../ising-to-o-n/work/xy-cft/risk/flags.md) |
| H612 | [原表上带白报告的局部预测](work/enhancement/spray.md) | H562，H564，H568，H601，H602 |
| H613 | [独立抽取小盒的普通桥回避](work/enhancement/weft.md)，允许预读给定 Lipschitz 区 | H534，H564，H568，H601，H602，H611，H612 |
| H614 | [同步撤去同类墙和独立位置的稀释](work/enhancement/net.md) | H602，H611–H613，原单元的[原格稀释](../ising-to-o-n/work/xy-cft/twoleg/design.md) |
| H615 | [定表角图的多段磁报告分隔](work/enhancement/veil.md) | H612–H614，原单元的[子间隙回推](../ising-to-o-n/work/xy-cft/transmission/notch.md) |
| H616 | [白报告的局部正交换基](work/enhancement/spool.md)，吸收单表普通端的空间波动 | H328，H329，H563，H567，H602，H610，H612 |
| H617 | [任意活动磁聚点的强预测](work/enhancement/sand.md)，定表任意远端及真实磁柱、两侧共同面芽 | H610，H615，H616，原单元的[球面投影](../ising-to-o-n/work/xy-cft/aperture/germ.md) |
| H618 | [有孔图的空间换基及内区表相等](work/enhancement/cove.md)，允许在被动同向硬壁内取真实表 | H324，H329，H600，H602，H608，H615–H617 |
| H619 | [被动硬端环的两片条件角记录用确定的磁窗分箱](work/enhancement/islet.md)，按表平均的总变差逼近 | H615–H618 |
| H620 | [被动正端的分离配分比](work/relay/price.md)，在中间厚层给定半径，再用 H608 消去四份密度 | H594，H595，H608 |
| H621 | [一道内壁把任意有号读数换成有界测试](work/relay/gate.md)，外端可移动，读数只需按多项式增长 | H536，H594，H595，H620 |
| H622 | [有限套环中选壁并开棱](work/relay/slide.md)，不对真实两块图使用删边单调性 | H599，H608，H618，原单元的[接线平方代价](../ising-to-o-n/work/xy-cft/stress/hole.md) |
| H623 | [真环内的两个有界活动读数可将一端换成有界磁窗函数](work/relay/channel.md)，替换不放大上确界 | H600，H608，H615–H619 |
| H624 | [只钉被动六开面的磁窗零响应](work/relay/move.md)，允许任意有限组分离插入 | H536，H594，H595，H620，H621，原单元的[切向谱锥](../ising-to-o-n/work/ward/flux/cone.md)及[开面移动](../ising-to-o-n/work/xy-cft/stress/door.md) |
| H625 | [单镜到完整外壁的任意幂传递](work/relay/mirror.md)，三、四分量假想带内留有任意多项式余项 | H620–H624 |
| H626 | [有限矩及位置差分的传递](work/relay/power.md)，低于三次的历史上盖足够 | H536，H595，H621，H625，H208 的[点值方法](work/scalar/transfer.md) |
| H627 | [任意远端的真实强预测与整球历史](work/relay/strong.md)，包括依赖全部真自旋的有界源 | H595，H609，H617，H626，原单元的[整面分隔](../ising-to-o-n/work/ising-ii/plane.md) |
| H628 | [穿壳单边的双向对角估计](work/stream/edge.md)，全部次数一起求和 | H303，H518 |
| H629 | [在保持正性的双副本中读指定活动键](work/stream/screen.md)，保留净流和次数 | H303，H628 |
| H630 | [只读活动次数的壳比较](work/stream/separate.md)，不限制被动荷 | H544，H628 |
| H631 | [停步权回到原半径协方差](work/stream/compare.md)，近端或绕周期时回到原二点 | H545，H628–H630 |
| H632 | [大偏移下的有向插入费用](work/stream/label.md)，用偏移箭强度的对数幂 | H545，[探针](work/disorder/probe.md) |
| H633 | [加随机绕圈的二阶费用](work/stream/loop.md)，只按重合边付费 | H632 |
| H634 | [三种斜率的稀疏横跳绕圈](work/stream/route.md)，两份独立圈的重边指数矩 | 直接构造 |
| H635 | [大三向化学势的体压强局部强凸](work/stream/strict.md)，适用于两块图和圆周 | H33，H104，H545，H632–H634 |
| H636 | [强化强凸常数及斜率读数](work/stream/slope.md)，只损化学势的固定多项式 | H635 |
| H637 | [从斜率的超水平集传到大盒](work/stream/travel.md)，只需远离原点的强凸 | H636 |
| H638 | [有指定均值的周期块](work/stream/tile.md)，有偏移的有限压强误差 | H632，H635 |
| H639 | [平滑流的真实配分下界](work/stream/fill.md)，将连续插值送回离散面荷 | H105，H632，H636，H638 |
| H640 | [给定面荷后真实流的近似对偶势](work/stream/recover.md)，保留可用于停止的概率上界 | H636，H638，H639 |
| H641 | [网格面上的净流可排除同层两种停止](work/stream/local.md)，用连续势和真实总次数 | H430，H636，H637，H640 |
| H642 | [四分量真实活动键的零场总响应无对数损失](work/stream/step.md)，以半径总响应与原二点支付 | H432，H545，H629，H631，H640，H641 |
| H643 | [四分量传递固定温差](work/stream/transfer.md)，固定正紧段上被动键的升幅足够大时控制真实体磁化 | H256，H303–H305，H642 |
| H644 | [三分量实轴的固定温差传递](work/stream/axis.md)，不假设发散 | H453，H455，H628–H643 |
| H645 | [只知各向同性无序时的被动正场](work/stream/torque.md)，取比键差更低阶的正场即无活动磁化 | A14，H643 的压强记号 |
| H646 | [保留长度的两色场路换色](work/stream/packet.md)，用二荷比扩大可撤场范围 | E1，H109，H110，H595，H645 |
| H647 | [单点易面和活动增键的固定比较](work/stream/cone.md)，可保留正的被动实场，三分量还可换被动减键 | H256，H453，H455，H641–H644 |
| H648 | [真实四轴重采的一致谱隙反例](work/manyaxis/observer.md)，任意五分量以上可将补对角后的谱顶压到 $N+\epsilon$ | H371，H499–H501，H506，H577，H580，H582 |
| H649 | [同一批坏图的单调读数仍有旋转余量](work/manyaxis/reveal.md) | H371，H499，H506，H586，H648 |
| H650 | [五至七分量的单列多项式 Hessian 严格反向](work/manyaxis/strict.md) | H371，H499，H500，H506，H582，H648 |
| H651 | [四次辅助读数使反向推广到八分量](work/manyaxis/quartic.md) | H499，H500，H506，H584，H648，H650 |
| H652 | [四根隐轴时可见表的转角方差比无界](work/manyaxis/accumulate.md)，一般有限图的非单调测试 | H506，H582，H648–H651 |
| H653 | [五至八分量只读投影长度也无界](work/manyaxis/length.md)，五六分量包括指定平面的长度表 | H648，H649，H651，H652 |
| H654 | [任意秩的临界谱顶与小量越界](work/manyaxis/ceiling.md)，补对角谱顶至多 $N$ 时全测试仍有四轴谱隙 | H577，H586，H648 |
| H655 | [用隐四轴的二点上界控制秩一增量](work/manyaxis/hidden.md)，不需弱底图展开 | H577，H586，H587，H654，原单元的[严格纵横差](../ising-to-o-n/work/embedding/association/gap.md) |
| H656 | [互补高斯记录终点的输运](work/manyaxis/uncouple.md)，单调事件的方差比较包括只剩一根轴 | H358，H370，H444，H445，H499，H655，原单元的[实场比较](../ising-to-o-n/work/continuity/real-wick.md) |
| H657 | [固定单调事件的概率并保留迹有界的观测](work/manyaxis/omit.md) | H656，原单元的[切向报告](../ising-to-o-n/work/non-gaussianity/cascade/tangentline.md) |
| H658 | [两稀有事件隔离迫使余下高斯投影按幂分离](work/manyaxis/affinity.md)，适用于实际零磁化点 | H370，H656，H657 |
| H659 | [两份终端报告之间的转场](work/manyaxis/endpoint.md)，只转动一份平面场 | H358，H656，H657 |
| H660 | [依整张可见表选权的旋转平方恒等式](work/manyaxis/adaptive.md) | H371，H500 |
| H661 | [由目标读数选权的线性解](work/manyaxis/design.md)，给实际变权的余项 | H660 |
| H662 | [同一块硬板比较两种周期](work/track/thermal.md)，真实环带直接给 $0\le n^3(p_n-p)\le C$，包括假想带的零减量 | H535，H538，H594 |
| H663 | [角柱的局部换片与热迹](work/track/corner.md)，实 Gram 绝对和，受压热迹余量为对数阶 | H535，H538，H662，原单元的[正则盖](../ising-to-o-n/work/embedding/association/regular.md) |
| H664 | [斜向三角扇区与迹范数](work/track/sector.md)，在尖角附近只付线性棱长 | H538，H662，H663，原单元的[中央平板](../ising-to-o-n/work/xy-cft/intersect/diagonal.md) |
| H665 | [非整数短时间热迹](work/track/sector.md#一点的非整数热迹)，用球面矩截断估奇异值 | 单点指数核 |
| H666 | [三、四分量带内的真实整层与磁准备](work/track/layer.md)，自由、周期、无穷柱的共同局部极限，尾平凡及一步无核 | H561，H575，H594，H595，H608，H625，H663，原单元的[整面 Markov](../ising-to-o-n/work/ising-ii/plane.md)与[实时间强实现](../ising-to-o-n/work/xy-cft/action/transfer.md) |
| H667 | [保留全部球面坐标的量子切口与单位速度](work/track/plate.md)，允许外侧任意辅助 | H662–H664，H666，原单元的[量子八点图](../ising-to-o-n/work/xy-cft/modular/quantum.md)、[四孔](../ising-to-o-n/work/xy-cft/equality/four.md)及[单位速度](../ising-to-o-n/work/xy-cft/action/unit.md) |
| H668 | [分离量子因子的共同核分解与信息夹逼](work/track/rank.md)，任意物理能量上界 $M$ 付信息 $O(1+M^{2/3})$ | H662，H663，H665–H667，原单元的[两次斜反射](../ising-to-o-n/work/xy-cft/action/rank.md)、[直接核分解](../ising-to-o-n/work/xy-cft/action/direct.md)及[信息夹逼](../ising-to-o-n/work/xy-cft/action/information.md) |
| H669 | [活动磁聚点的紧流与旋转](work/track/orbit.md)，真表极限上传递跨组配对上界及全分量词的时空标量性 | H533，H567，H610，H666，H667，原单元的[分离点旋转](../ising-to-o-n/work/os/angular.md) |
| H670 | [给定原表的双磁网 S₂ 和连续单网 S₁](work/enhancement/wave.md)，报告见[得分的假设](work/flat/jet.md#报告及假设) | H594，H602，H610，H612，H615，H616，H618，H669 |
| H671 | [真实连续场的局部得分](work/flat/jet.md)，保留两侧任意态间的算子范数 | H533，H600，H610，H670 |
| H672 | [二阶速度修正和守恒应力](work/flat/shear.md)，在任意活动磁聚点得到三次缩放、带隙连续的相对局域应力，保留迹 | H610，H669–H671，原单元的[刚性链](../ising-to-o-n/work/xy-cft/pairsector/chain.md)、[标量迹](../ising-to-o-n/work/xy-cft/pulse/trace.md) |
| H673 | [共形点的径向谱和首磁层](work/flat/radial.md)，偶能级严格超过两倍磁维数 | H306，H455，H594，H600，H602，H610，H669，假设该聚点共形 |
| H674 | [单网检出非零应力](work/flat/normal.md)，共形点有能量三的单态自旋二初级和单应力 Ward | H670，H671，H673，原单元的[面对角检验](../ising-to-o-n/work/xy-cft/stress/diagonal.md) |
| H675 | [共形点的第一内部标量](work/flat/first.md)，能量 $2\Delta<d<3$、单重、磁对投影严格正 | H328，H533，H563，H567，H610，H673，H674，原单元的[首级正锥](../ising-to-o-n/work/xy-cft/oddgain/simple.md) |
| H676 | [远端一荷分解及反号偶预测高矩](work/track/leg.md)，任意活动磁聚点均可用四项行列式和真实单镜 | H533，H567，H602，H610，H617，H625，H626，H669，原单元的[首荷单积](../ising-to-o-n/work/xy-cft/report/wire.md) |
| H677 | [平滑无迹应力的球内代表和一荷融合](work/track/packet.md)，把换根位移移至窗，避免点应力的镜奇条件 | H617，H671，H672，H676 |
| H678 | [迹二点为零当且仅当共形不动](work/track/trace.md)，能量二的守恒矢量后裔由二次散度消去 | H669，H672，H673，H676，H677，原单元的[截能生成元](../ising-to-o-n/work/xy-cft/stress/radial.md) |
| H679 | [用迹的时间导数检验角上界](work/track/axis.md)，假设角上界与局部包含且轨道闭包有一枚共形点，即得该场共形 | H672，H678，原单元的[模对数带下界](../ising-to-o-n/work/xy-cft/modular/strip.md)和[无漂移核](../ising-to-o-n/work/xy-cft/recurrent/convex.md) |
| H680 | [两个独立真球面副本上的同步正核](work/enhancement/duet.md)，保留全部半径重数和真实磁单位 | H329，H616，H617，H208 的[同步行列式](work/scalar/determinant.md)及[双角展开](work/anisotropy/replica.md) |
| H681 | [全部共形磁聚点的真球低能带](work/enhancement/hull.md)，三以下本征态不逃逸，首标量能量与正系数一致有隙 | H594，H600，H610，H617，H673，H675 |
| H682 | [活动中性词在共形纪录上的首标量定号](work/enhancement/crest.md) | H626，H627，H673–H675，H680，H681，H208 的[记录定号](work/scalar/unit.md) |
| H683 | [峰值内段的一荷向量传递](work/enhancement/rudder.md)，用磁差分的精确单位逐档消去，取内端共形的峰值列 | H533，H536，H567，H617，H626，H627，H673，H680–H682，H208 的[逐档消去](work/scalar/line.md) |
| H684 | [局部中性预测与正窗峰值列](work/enhancement/anchor.md)，假想带内的固定词有任意低于三的预测幂，内端应用另用共形 | H307，H455，H533，H567，H594，H617，H626，H627，H681–H683 |
| H685 | [向外的一维作用和被动正壁有限矩](work/enhancement/berth.md)，取外端共形 | H536，H626，H627，H681，H682，H684，H208 的[远端作用](work/scalar/remote.md) |
| H686 | [三、四分量无序减量带与两端共形 (T) 冲突](work/enhancement/estuary.md)，不要求每个场本身不动 | H533，H536，H567，H594，H598，H626，H680，H682–H685，H208 的[真实阈值](work/scalar/threshold.md)中的同步判零 |
| H687 | [在同一半径表上分开抽取的两份薄面记录](work/flat/surface.md)，表平均后的联合总变差误差 $O_\eta(R^{-1/2+\eta})$ | H266，H562，H595，H607–H609 |
| H688 | [完整自旋和逐点白报告的分离费用](work/flat/charge.md)，保留真实条件桥 | H555，H561，H595，H600，H608，H612，H613，H687 |
| H689 | [真薄壁上一荷乘积](work/flat/dipole.md)，以两张薄窗分开替换同一张表上的因子 | H306，H328，H455，H563，H595，H602，H611，H614，H687 |
| H690 | [预读薄面后的全自旋条件信息](work/flat/cmi.md)，无半径条件，分层加报告可得任意幂小量 | H608，H613–H615，H688，H689 |
| H691 | [全分量白报告、有限磁分箱和两端真记录](work/flat/white.md)，被动场极限为零 | H306，H307，H455，H595，H616，H617，H688，H690 |
| H692 | [预读后的半径幂及真量子面的分离](work/flat/guard.md)，信息密度有高于一次的矩 | H688，H690，H691，原单元的[两圈](../ising-to-o-n/work/xy-cft/guard/square.md) |
| H693 | [平面稀疏漏读、多孔及任意方向细缝](work/flat/aperture.md) | H423，H688，H690–H692 |
| H694 | [真图双白环和条件振幅](work/flat/motion.md)，补读远端给严格超过半次的幂 | H613，H666，H688–H692 |
| H695 | [真面的磁标签、量子真空聚类和孔代数](work/flat/label.md)，包括极大交换面代数、开盒循环及四孔紧群 | H666–H669，H690–H694，原单元的[运动臂 A13–21](../ising-to-o-n/work/xy-cft/armmotion/README.md)和[共尾 C23–32](../ising-to-o-n/work/xy-cft/cofinal/README.md) |
| H696 | [去掉无穷远因子与内在磁芽](work/flat/germ.md)，面片的事件域与方向无关 | H617，H666，H667，H669，H692，H694，H695 |
| H697 | [物理局域网的协变](work/flat/rotation.md)，整个圆盘外部与磁双锥的实现、紧群、推进和去缝 | H663，H666–H669，H688，H691–H696，原单元的[物理网](../ising-to-o-n/work/xy-cft/armmotion/boost.md) |
| H698 | [真实量子面的逐尺度界 L](work/flat/budget.md)，各方向周长及条带、角和闭口费用 | H662，H692，原单元的[阶梯](../ising-to-o-n/work/xy-cft/selection/bootstrap.md) |
| H699 | [真面曲边正距信息极限](work/flat/joint.md)，允许一个无穷外部，精确对偶及弧端开缝 | H668，H669，H692，H693，H695，H697，H698 |
| H700 | [物理开口、连续光面剖面及纯抛物线的对偶](work/track/light.md)，连通开区的磁实空间包含 | H666–H669，H695–H698，原单元的[近光切分](../ising-to-o-n/work/xy-cft/selection/chart.md)、[截锥](../ising-to-o-n/work/xy-cft/aperture/quadratic.md)和[提升](../ising-to-o-n/work/xy-cft/fixed/lift.md) |
| H701 | [运动管与短词递推](work/track/arm.md)，在 R 下有 $q_v(P)\ge z(P)-C v^{\log_2(7/6)}$ | H668，H692，H695，H697–H700，原单元的[实际运动表](../ising-to-o-n/work/xy-cft/armmotion/end.md)及[四步词](../ising-to-o-n/work/xy-cft/selection/pulse.md)，有限直臂与条带输入 R |
| H702 | [整轨积分与两端共形](work/track/limit.md)，在 R、S 下给 H686 所需的 (T) | H669，H679，H700，H701，原单元的[总量](../ising-to-o-n/work/xy-cft/secant/flow.md)、[射线](../ising-to-o-n/work/xy-cft/surplus/ray.md)、[角上界](../ising-to-o-n/work/xy-cft/surplus/rigid.md)，另需固定角输运 S |
| H703 | [被动正场下的反向响应](work/stream/response.md)，三分量常数，四分量按截断次数 | H555，H647，[单轴比较](work/axis/comparison.md) |
| H704 | [活动磁化的定量撤场及有序边界](work/stream/front.md)，允许活动键有任意正余量 | H303，H453，H455，H643，H645–H647，H703 |
| H705 | [弱轴实场撤去的幂模量](work/stream/modulus.md)，场压强代价的六次根，三分量允许双对数 | H321，H322，H458，H643–H645，H647，H704 |
| H706 | [各向同性零磁化开带上的临界线](work/stream/tangent.md)，区分有非零易面无序区及任意小减键均有序 | H645，H647，H703–H705，[可和邻域](work/disorder/thermal.md) |
| H707 | [四分量易面无序时被动减键的双指数余量](work/stream/reverse.md) | H432，H518，H542，H543，H647，H705，H706 |
| H708 | [无被动场时的全距离二点模量](work/stream/displace.md) | H110，H321，H395，H458，H556，H645，[场幂合并](work/anisotropy/combine.md) |
| H709 | [趋于各向同性无序集合时的统一红外消失](work/stream/slide.md)，小场小键差允许先去掉零原子 | H643，H645，H647，H708，原单元的[无序集合统一消失](../ising-to-o-n/work/non-gaussianity/summable/uniform.md) |
| H710 | [有序点的真实磁化剖面](work/approach/profile.md)，弱轴实场和易面键同阶 | H109，H380，H438，H643，H645 |
| H711 | [被动场下边界的两项积分判据](work/approach/gate.md)，把任意弱减键有序作为附加条件 | H645，H704，H706，H710 |
| H712 | [有序边界导数的有限环面能量层检验](work/approach/coarea.md) | H643，H647，H703，H704，H710，H711 |
| H713 | [受扰真场路的相对熵和扩散尺度](work/approach/entropy.md)，二点尾在 $h^{-1/2}$ 尺度紧的充分条件 | H646，H710 |
| H714 | [有序点处精确临界斜率和外侧磁化率](work/approach/slope.md)，$Q_h/h\to m/(6b_1)$ | H645，H710，H711 的记号，H713 |
| H715 | [有序点处普通键与单点易面的精确交换率](work/approach/site.md)，方向 $(v,l)$ 的斜率为 $m/(6b_1v+2a_2l)$ | H647，H710，H713，H714 |
| H716 | [隐去一个平面时单点变权交叉项抵消](work/manyaxis/cancel.md)，允许单点可见值依赖权 | H660，H661 |
| H717 | [正凹权的投影方差](work/manyaxis/concave.md)，真圆周二点只按列归一 | H357，H716 |
| H718 | [逐点直线报告、任意区间及钉扎](work/manyaxis/segment.md)，保留两事件相对概率 | H660，H661，H716，H717，原单元的[切向报告](../ising-to-o-n/work/non-gaussianity/cascade/tangentline.md) |
| H719 | [小阈值半径标记的一致单点谱隙](work/manyaxis/mask.md)，允许非单调测试 | H295，H357，H358，H717 |
| H720 | [有限差分形式的任意投影方差](work/manyaxis/difference.md)，擦除代价保留单位角二点 | H357，H660，H661，H716，H717 |
| H721 | [稀疏独立抽取完整实值投影的一致谱隙](work/manyaxis/erasure.md)，另有最大相关的幂次收缩 | H719，H720 |
| H722 | [多点非均匀权的全自旋耦合](work/manyaxis/weighted.md)，一份耦合同时控制指定目标点权 | A6，E1 |
| H723 | [稀疏抽样设计下相对熵收缩](work/manyaxis/information.md)，抽样位置可相关，给出整根自旋 | H722 |
| H724 | [钉扎若干点后单位角二点的高斯矩及行和](work/manyaxis/gaussianrow.md)，H719、H721 的均匀抽样总量放宽至 $n^{1/9}$ | H295，H499，H719，H721 |
| H725 | [逐点可见凹报告后的条件输运](work/manyaxis/conditional.md)，一个耦合下均方差大的位置稀少 | H369，H718，原单元的[单符号输运](../ising-to-o-n/work/uniform-phase-diagram/center/transport.md) |
| H726 | [指定多处真自旋后的单点预测总量](work/manyaxis/pinned.md)，支付钉扎数乘权的牛顿能量平方根 | H724，原单元的[全对齐角比较](../ising-to-o-n/work/ising-ii/annulus/twist.md)及[横向实场路](../ising-to-o-n/work/xy-cft/arm/vacuum.md) |
| H727 | [独立抽取整根自旋后的熵与方差收缩](work/manyaxis/batch.md)，均匀抽样总量可达 $n^{1/12-\epsilon}$ | H723，H726 |
| H728 | [条带率与磁矩形率的同列识别](work/flat/strip.md)，任意方向及移动格距均可用 | H669，H692，H695，H697–H699 |
| H729 | [真实有限直臂和相切条件差](work/flat/arm.md)，与 H698、H699、H728 合给 R | H669，H697–H699 |
| H730 | [移去平直管截线后的角损失](work/flat/tilt.md)，先固定割线长度再送开角至零 | H698，H729 |
| H731 | [真实量子整面的双肩输运 S](work/flat/transport.md)，$\epsilon^{1/16}\le v$ 时支付 $O(\epsilon^{1/8})$ | H698，H729，H730 |
| H732 | [三、四分量的发散点与任意弱易面有序](work/track/plane.md)，准确等价于保持活动平面、任意减弱被动块即有序。三分量亦等价于任意活动增键 | H594，H627，H647，H669，H675，H680–H686，H698–H702，H728–H731，[可和区稳定](work/disorder/stable.md)，研究证明候选 |
| H733a | [单点势区间的原格起点](work/track/site.md#零场及正场起点)，在 (B) 下取得位置、普通正矩及中性响应 | H306–H308，H321，H647，H705 的证明 |
| H733 | [固定强弱两块，改以单点势积分](work/track/site.md)，在 (B) 下取得 H594 的原表定标及普通、二荷相对幂 | H733a，H735–H738，H327–H329，H533，H554–H556，H559–H566，H594 的证明 |
| H734 | [四分量任意活动增键及单点易面判据](work/track/interval.md)，包括右孤立点，三、四分量有 $\mathcal D_N=\{Q_0=0\}$ 以及发散紧集上的 $Q_h\to0$ | H535–H538，H594–H627，H647，H662–H702，H704，H711 的边界记号，H728–H733 的证明，研究证明候选 |
| H735 | [冻结二点正矩的对数幂上盖](work/track/logarithm.md)，任意改动点集的有色路至少留下一段足够长的原路 | H306，H308，H733a，[单、双标记](work/disorder/band.md) |
| H736 | [对数大小的端盒和多项式范围内的大段](work/track/latch.md)，允许低表任意下降 $O(L)$ 点和删去 $O(L)$ 个候选点 | H307，H735，H326 的直接证明 |
| H737 | [共同平移的短跳](work/track/bypass.md)，长 $L^{1.05}$ 内的两固定盒能以任意小于指定线性费的代价接通 | H308，H326 的直接证明，H736 的记号 |
| H738 | [单点势下降事件及负矩](work/track/reserve.md)，用改动点数和低表密度直接取得 H325 所需的多项式尾 | H266 的计数，H733a，H736，H737 |
| H739 | [任意分量的活动切面及可和邻域](work/track/cut.md)，允许被动实场，小实改动及复场半径至少 $c(1+S)^{-2}$ | [原单元切面](../ising-to-o-n/work/continuity/cut.md)，[单侧荷源](../ising-to-o-n/work/phase-diagram/charge.md)，[实锥稳定性](work/disorder/stable.md) |
| H740 | [单个偶周期检验](work/track/all.md)，发散则每个大周期 $S_L\gtrsim L/\log L$，可和则所有外界内盒指数收敛 | H739，F161–F164，F185 |
| H741 | [严格易面的被动测试](work/track/cost.md)，全 $N\ge3$ 允许活动块外的局部微扰，每体积方差至多 $C\delta^{-1}t^{-2/3}$ | 原单元[投影分部](../ising-to-o-n/work/center-kernel/projection.md)、[整数荷下界](../ising-to-o-n/work/embedding/charge-axis.md)、[局部换位](../ising-to-o-n/work/embedding/energy.md) |
| H742 | [严格易面的平移不变态分类及磁化连续性](work/track/phase.md)，一般有限 $N$ 亦允许被动实场，零被动场可连续回到各向同性边 | H741，H710 的方向选择，原单元[平稳环境定理](../ising-to-o-n/work/continuity/environment.md)、[尾拼接](../ising-to-o-n/work/continuity/glue.md)、[各向同性分类](../ising-to-o-n/work/continuity/sphere.md)，研究证明候选 |
| H743 | [固定被动键的完整发散与有序阈值](work/track/boundary.md)，$N=3,4$，$h=0$，$A(\kappa,u)$ 联合连续，$\mathcal D_P$ 是其上闭区域，内部起点零磁化，出现任意正向余量即有序 | H455，H594，H647，H705，H732–H742 的证明，研究证明候选 |
| H744 | [实场方向最强时的场路熵比较](work/approach/probe.md)，步数衰减与两端任意有界测试可以同取 | H710，H713，H715 的设定，原单元[实锥](../ising-to-o-n/work/continuity/cone-source.md) |
| H745 | [步数及单点停留服从同一个极限指数变量](work/approach/tilt.md)，区分场路及活动路 | H710，H713–H715，H744 |
| H746 | [停止时间、终点与占用的联合极限](work/approach/wave.md)，$B<m$ 时低频核为 $m^2/(m-B+\rho\,\lvert p\rvert^2)$，先取体极限 | H715，H744，H745 |
| H747 | [三根空轴下的三条指定路](work/approach/triangle.md)，两处局部二荷同时保留于步数二阶矩 | [两次标记](work/disorder/interlacing.md)，[空轴比较](work/anisotropy/null.md) |
| H748 | [两根共同最强空轴的版本](work/approach/pair.md)，保留第三条连接的自配费用 | H710，H747 |
| H749 | [两根空轴及整份真实场作第三窗](work/approach/rotate.md)，各向同性时去除自配误差 | H747，H748，[同号源](work/anisotropy/harmonic.md) |
| H750 | [场路步数与实场相界宽度](work/approach/width.md)，相界过窄时中间点须破坏一致可积性，三分量有附加检验 | A11，H645，H711，H714，H745，H747，H748 |
| H751 | [真实温度微分的单根角图增益](work/approach/gain.md)，负项为到场开路过根的概率乘固定系数 | D97，F152，[过根交错](work/neutrality/interlace.md) |
| H752 | [等温零场的垂直钉根恒等式](work/approach/cavity.md)，保留同一局部场图的两种四点 | F203，H751 |
| H753 | [等温开链的线性局部作用](work/enhancement/tide.md)，两磁标签响应除以过点尺度后有光滑局部密度及 DLR 相容极限 | H680 的副本记号，原单元[倾斜](../ising-to-o-n/work/phase-diagram/tilt.md)与[开链切边](../ising-to-o-n/work/phase-diagram/reciprocal.md) |
| H754 | [向内取远窗峰值](work/enhancement/horizon.md)，仅给定一个共形聚点时可构造非零相容磁作用 | H594，H618，H627，H680–H686，[首标量](work/flat/first.md) |
| H755 | [各单点整根自旋的相对熵和](work/manyaxis/single.md)，由真实加权磁二点矩阵的范数支付 | H499，原单元[横轴奇函数](../ising-to-o-n/work/continuity/observable.md) |
| H756 | [逐步给定整根自旋后的熵收缩](work/manyaxis/successive.md)，均匀抽样总量可到 $n^{1/6-\epsilon}$ | H727，H755 |
| H757 | [一根隐轴的双号压强界](work/manyaxis/symmetric.md)，使用同一非负磁窗 | H499，原单元[正场投影](../ising-to-o-n/work/uniform-phase-diagram/center/pressure.md) |
| H758 | [至多 $N-1$ 个位置的点组熵](work/manyaxis/window.md) | H755–H757 |
| H759 | [固定一根锚点后的 $N$ 个位置](work/manyaxis/anchor.md)，区分轨道和有界连通延拓 | H755，H757，H758 |
| H760 | [共同赤道的球谐重建](work/manyaxis/equator.md)，原多项式由少一轴的投影平均恢复 | H759 的问题 |
| H761 | [容许多于 $N$ 个点的联合熵](work/manyaxis/beyond.md)，位置数 $b$ 需 $(b-N+1)_+(b-N+2)_+\le 2b$，付对数幂 | H757–H760 |
| H762 | [有固定容差的投影输运](work/manyaxis/huber.md)，以双号压强支付 | H757 |
| H763 | [一根隐轴下的对数半径奇性](work/manyaxis/radial.md) | H757，原单元[正场符号](../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md) |
| H764 | [改权的对数半径双向超额](work/manyaxis/near.md)，由原磁窗标准差乘对数幂支付 | H762，H763 |
| H765 | [一根隐轴的有限差分](work/manyaxis/signcost.md)，允许一般可见函数 | H720，H763 |
| H766 | [整根投影不同的加权代价](work/manyaxis/hamming.md)，磁窗标准差乘 $C(\sqrt D+D)$ | H499，H765 |
| H767 | [二荷窗控制角行四次方](work/manyaxis/fourth.md)，原表固定容差下的超额压到 $n^{4/5+o(1)}$ | H295，H716，H724，H766 |
| H768 | [XY 临界接线的分位数](work/rim/budget.md)，非唯一迫使每个大 $L$ 的中间段内某层有至少常数概率超过 $c\log^{3/2}L$ | H200，H201，H211，H524 |
| H769 | [正关联下删除路径族](work/rim/family.md)，非唯一时无限次重新抽取的簇各自覆盖同一跨环连续统 | H524–H526，H768 |
| H770 | [三、四分量共端点的普通指数边变分](work/enhancement/sprig.md)，有限指数图不能达到小于一的极小比值 | H337，[共端点正性](work/inequality/polar.md) |
| H771 | [固定回路数的四标记极小图](work/enhancement/twig.md)，只余正长度核，每边由可数指数卷积及热段构成 | H337，H770，[热核链](work/fieldpower/cable.md) |
| H772 | [指数链闭包上共端点的严格性](work/enhancement/rush.md)，含纯热边 | H771，原单元[两块格条件](../ising-to-o-n/work/phase-diagram/tilt.md) |
| H773 | [负极小图接标的边必须为纯热段](work/enhancement/rind.md)，用逆热方程排除零响应一侧的一阶退化 | H770–H772 |
| H774 | [按最少高斯标记紧化](work/inequality/pole.md)，有限极小图每点邻域须有补边的严格正导数 | H770 的变分思路，原单元[高斯等价定理](../ising-to-o-n/work/continuity/permanent.md) |
| H775 | [极小高斯图的分数团覆盖下界](work/inequality/clone.md)，移动测试和标记各给一个限制 | H774 |
| H776 | [加权点数下界与邻域缺边的最大割限制](work/inequality/core.md)，正偶重标记的邻居正权子图不可能二分 | H774，H775，原单元[四点图](../ising-to-o-n/work/dimer-hit/cubic/tetrahedron.md) |
| H777 | [两组键一起移动的方差](work/track/shared.md)，全 $N\ge3$，允许被动实场和强弱差为零，共同键方向零场压强梯度有 $1/5$ 连续模 | H741，原单元[对角提升](../ising-to-o-n/work/uniform-phase-diagram/arm/lift.md)和[长度积分](../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md) |
| H778 | [无隙场比较](work/track/slant.md)，固定强键改其余参数时可对活动磁化的对数积分，允许任意有限分量 | H741，H777 |
| H779 | [有序背景的分散路径](work/track/fan.md)，三、四分量，保留有限周期全局平均模平方的一倍 | H321，H322，H458，H705 |
| H780 | [定量撤去活动场](work/track/rate.md)，三、四分量在严格易面有 $1/33$，零被动场直至各向同性有 $1/102$，三分量带双对数 | H741，H778，H779，[斜轴撤场](work/anisotropy/oblique.md) |
| H781 | [两窗条件信息密度的绝对一阶矩](work/track/first.md)，任意实矩阵图保留两端所访点数的倒数，平均条件全变差无需开根 | A3，原单元[条件交比](../ising-to-o-n/work/continuity/noisy-path.md)和[两端删点](../ising-to-o-n/work/uniform-phase-diagram/arm/terminal.md) |
| H782 | [三、四分量定向态任意稀疏点阵的全变差](work/track/array.md)，撤场及联合改参均只付点数一次方 | H741，H742，H777–H781，原单元[实锥管](../ising-to-o-n/work/continuity/cone-source.md) |
| H783 | [整张偶周期上的四阶差分](work/approach/smooth.md)，远区的局部平移平均误差 | 坐标及面对角反射正性 |
| H784 | [分离两端同时保留临界包络](work/approach/double.md)，三、四分量，实际易面下两枚二荷的加权平方和，各向同性时另给步数二阶矩 | H109，H646，H747–H749，H783 |
| H785 | [逐壳二荷响应](work/approach/shell.md)，易面下 $\chi_2+\sum w_x^2/S^2\lesssim\Theta^2(\sqrt S+S^2/V)$ | H750，H783，H784 |
| H786 | [最强两轴分块](work/approach/split.md)，零被动场时以一次切口上估真活动及单点响应 | H109，H646–H647，H747，H784–H785 |
| H787 | [步数尾的单切口窗](work/approach/window.md)，任意端点分布可取的二路检验，允许正被动场 | H747，H748，H750，H784，H785 |
| H788 | [一次切口下被动读数须有异常偏置](work/approach/bias.md)，三分量用附加宽度检验 | H646，H747，H750，H785 |
| H789 | [分离两根强轴的实参数检验](work/approach/direction.md)，把 H788 换成二点和归一三点的对数响应差 | H645，H750，H786，H788 |
| H790 | [四腿对角和单点报告](work/manyaxis/reaction.md)，定半径圆周图上的磁窗下界 | H716，[角倍荷](work/anisotropy/clock.md) |
| H791 | [可预见的正交高斯报告](work/manyaxis/spectral.md)，带权角核的上谱矩及早期预测方差 | A3，H724，H767，H790 |
| H792 | [预置可见精度下的对数半径方差](work/manyaxis/incident.md)，允许各点精度不同 | H660，H716，H790 |
| H793 | [先读少量场后的双向超额](work/manyaxis/early.md)，固定容差及次幂对数质量下给 $n^{7/9+o(1)}$ | H767，H792，原单元[自适应报告](../ising-to-o-n/work/non-gaussianity/replica/weak.md) |
| H794 | [自适应平方的四点差](work/manyaxis/rectangle.md)，消去有号散度列 | H660，H790，原单元[交叉配对](../ising-to-o-n/work/continuity/cut.md) |
| H795 | [非线性散度像稠密](work/manyaxis/nonlinear.md)，在固定有限图闭合梯度选权的逼近 | H660，H661，H794 |
| H796 | [异点核的有界对角补全](work/manyaxis/self.md)，对数半径测试拆出同点一阶项 | H357，H358，H660，H794，H795 |
| H797 | [改变同点迁移率](work/manyaxis/matched.md)，把隔离问题归到一个尚缺的非线性能量界 | H660，H794–H796 |
| H798 | [共同连续统的局部维数严格大于一](work/rim/bend.md)，临界 XY 非唯一时每份共用路的局部伸长 | H769 |
| H799 | [超线性多枚振幅选窗](work/rim/window.md)，同表的全部条件二点有正底，固定位置的退火协方差矩阵有界 | H769，H798，原单元[穿带局部体积](../ising-to-o-n/work/xy-cft/column/volume.md) |
| H800 | [任意弱边的圆周加场估计](work/track/thin.md)，无下界时最近邻差加 $J_e^3$ 权，包括少量任意齐向场 | A13，原单元[两类副本的对角界](../ising-to-o-n/work/uniform-phase-diagram/arm/diagonal.md) |
| H801 | [按真实被动边缘重读整张角图](work/track/query.md)，全分量，另取统一单位角场控制表导数 | H741，H781 |
| H802 | [严格易面不靠被动正关联的撤场](work/track/step.md)，任意有限 $N\ge3$，活动磁化平方差至多 $C/\log(2+q_0^3/t)$ | H742，H778，H800，H801，原单元[双角 Gram](../ising-to-o-n/work/xy-threshold/field.md) |
| H803 | [中性词的单枚移荷](work/track/word.md)，误差中 $T$ 的幂与荷数、支撑直径同时无关 | H800–H802，原单元[有界荷换位](../ising-to-o-n/work/embedding/energy.md)、[角图抽路](../ising-to-o-n/work/xy-cft/arm/vacuum.md) |
| H804 | [活动转角平均后的多点密度](work/track/neutral.md)，直径和点数可到 $L/\log L$ 的固定小倍数，$L=\log(q_0^3/t)$ | H381，H803 |
| H805 | [稀疏远窗混合矩](work/track/ray.md)，给远窗加实场后用单轴条件符号支付无空轴的标记路 | A3，H709，H781，H782 的正场论证 |
| H806 | [全分量的定向态局部收敛速度](work/track/choose.md)，严格易面撤场和变参，固定点数下有 $L^{-1/2}$ 乘对数 | H742，H778，H781，H782 的平移方差，H802，H804，H805 |
| H807 | [磁化趋零时的场路相对熵](work/approach/cost.md)，上界 $C(q b_0+q^2\chi_2)$ 含同温二荷 | A11，H643–H647，H713，H750，H785，H787，H788 |
| H808 | [原位虚拟横轴的远段](work/approach/far.md)，允许活动磁化率无穷，另读零频原子 | H709，H713，H747，H807，[虚角](work/disorder/stiff.md) |
| H809 | [正场二荷到定向端点的相对比较](work/approach/plateau.md)，三、四分量，$h=o(M A^{(d-1)/4})$，$d>135/7$ | A14，[斜轴](work/anisotropy/oblique.md)，[场导数](work/fieldpower/thermal.md) |
| H810 | [按根的径向解析性比较两个有序实场下的真边](work/approach/star.md)，允许低场为正 | H458 |
| H811 | [有序点趋于零磁化时的易面能量](work/approach/flat.md)，同时可对有弱轴场的中间图估计相对熵 | H708，H710，H713，H786，H807–H809 |
| H812 | [两键可同时移动的范围](work/approach/scale.md)，$N=3,4$，$\Delta\beta=O(A_*^{(d-1)/4})$ 时保留原温有序及两种定向二荷的相对值 | A11，H708，H809–H811，[正交窗](work/relink/orthogonal.md) |
| H813 | [标记沿纯热臂移动](work/enhancement/ember.md)，另一点积的热导数非正，若等号则为严格局部极大 | H771，H773 |
| H814 | [无穷指数串联可用一条纯热边替换](work/enhancement/pulp.md)，保持极小比值 | H771，H773 |
| H815 | [保持回路数的纯热时间归约](work/enhancement/coil.md)，普通指数、纯热和独立热混合的全细分正关联等价 | B226，H771，H813，原单元[球谐短段](../ising-to-o-n/work/dimer-hit/cycle-limit.md) |
| H816 | [纯热共端点的严格导数](work/enhancement/flume.md)，三、四分量，另一头在删端后连通 | B226，H772，H815 |
| H817 | [仿射因子与热时间校正](work/enhancement/foam.md)，扩大核族后极小比值还可严格下降 | H773，H813，H815，H816 |
| H818 | [允许大实幂的极小图](work/enhancement/cairn.md)，仍有一致的共端点严格性 | H771，H815，H816 |
| H819 | [实幂的三阶偏离及极小图](work/enhancement/drift.md)，非退化正长臂除至多一段全取最长步 | H815，H817，H818 |
| H820 | [有效电阻补偿后的正缺陷极大图](work/enhancement/shunt.md)，所有标记热臂上另一点积均有严格负热导数 | H771，H813，H815，[移动标记](work/extremal/slot.md) |
| H821 | [单点条件的可逆单调流](work/manyaxis/characteristic.md)，全分量，另外钉扎两端时有轨线内密度公式 | F175，H357，H358，[固定根](work/anisotropy/root.md) |
| H822 | [单位角势下同号角荷](work/manyaxis/links.md)，易轴至 $c n^{-2/3}$，原零场表平均 | H295，H310，H369 |
| H823 | [整批角二点的森林估计](work/manyaxis/forest.md)，全分量，易轴至 $c R^{-2}$，线性场至 $R^{-2-\kappa}$ | H295，H310，H369，H822，[角带](work/disorder/band.md) |
| H824 | [直连子集分解](work/manyaxis/direct.md)，同时回读任意符号的角荷，树长系数独立于例外率 | H295，H822，H823 |
| H825 | [对数比行和算子的平方公式](work/manyaxis/pairflow.md)，在同一张原表上读两对轴 | F175，H792，H793，H797 |
| H826 | [对角 Hessian 的局部负项](work/manyaxis/crossroads.md)，三维原周期有正概率，未反驳积分判据 | H825，原单元[球谐次序](../ising-to-o-n/work/longitudinal-zero/terminal.md)及[交叉配对](../ising-to-o-n/work/continuity/cut.md) |
| H827 | [真实球面散度解](work/rim/radial.md)，允许 $N-1$ 根轴，用两头接到指定源的真开迹读平方 | H281，原单元[球面输运](../ising-to-o-n/work/infrared/hodge.md)与[径向积分](../ising-to-o-n/work/continuity/noisy-path.md) |
| H828 | [两臂相邻接触的逐边替换](work/rim/contact.md)，低次数时只在同点交叠付费 | H281，H827 |
| H829 | [实际柱两端的同侧返回开迹](work/rim/side.md)，自由定心异常须在同图上两侧分别有高费用 | G27–G29，H282，H827，H828 |
| H830 | [有号的二阶数据沿删槽递推](work/turn/jet.md)，允许附加方向的系数无符号 | [单根强轴齐次化](work/anisotropy/open.md) |
| H831 | [一根强轴的带记录开路矩阵](work/turn/slot.md)，对两条各自到场的腿允许在起点微分观察密度 | H830，[删槽开路](work/anisotropy/open.md)，原单元[实场标记路](../ising-to-o-n/work/continuity/real-wick.md) |
| H832 | [给记录加一次平移](work/turn/mass.md)，保留二阶导数并补齐噪声的迁移率 | H831 |
| H833 | [有真实场的单根强轴撤回一点](work/turn/leave.md)，只用给定点以外的观测预测两阶量 | H832，[一维积分](work/center/leave.md)，原单元[单符号投影](../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md) |
| H834 | [把部分真实场放到随机观测点](work/turn/sprinkle.md)，保留公共空轴，固定点列代价为场尖峰高度的量级 | H781，[二次梯度](work/center/dilate.md) |
| H835 | [斜轴观测的虚拟路下界](work/turn/diagonal.md)，用原空轴的预测误差及实场比较估计后验异常率 | H833，H834，原单元[整数荷下界](../ising-to-o-n/work/embedding/charge-axis.md) |
| H836 | [任意有限分量的易面撤场幂次](work/turn/power.md)，无被动场时到各向同性统一为 $1/56$，有被动场时另付 $(t/\delta^3)^{1/21}$ | H741，H782 的正场极限，H834，H835 |
| H837 | [全分量的定向态幂次比较](work/turn/array.md)，点数线性、间距任意，含零被动场时原模型与易面的比较 | H742，H777，H778，H781，H782，H836 |
| H838 | [以有界小补偿选择极大图](work/enhancement/brake.md)，三、四分量，每个标记热臂的一二阶有号读数可同时为正 | H771，H813，H815，H816，H818–H820 |
| H839 | [共端热时间的严格交叉响应](work/enhancement/inlet.md)，删根后连通时严格 | H771，H772，H815，H816 |
| H840 | [四分量左右转动的角流分解](work/enhancement/hand.md)，保留两块条件方差之和的表上协方差 | 原单元[平面流](../ising-to-o-n/work/dimer-hit/angle-current.md) |
| H841 | [带左扭转的半径二阶式](work/enhancement/oar.md)，允许非零旋度 | F175，H840 |
| H842 | [菱形上的径向方程反号](work/enhancement/forked.md)，排除条件点积的超模原像判据 | F175，H841 |
| H843 | [删低次后的全格球谐误差](work/manyaxis/uppermode.md)，$N\ge5$ 时去掉前三阶不再付体积 | H755，H821，原单元[多种零向量](../ising-to-o-n/work/non-gaussianity/flux/twinword.md) |
| H844 | [高阶报告的密度有界改权](work/manyaxis/evenodd.md)，无一次谐波可到 $n^{2/9-\epsilon}$ | H756，H843 |
| H845 | [整批有向与无向自旋的密度](work/manyaxis/sparseharmonic.md)，逐点撤首步抵消提取系数的阶乘 | H843，原单元[邻点移动](../ising-to-o-n/work/continuity/cut.md) |
| H846 | [相对自身边缘之积的额外矩](work/manyaxis/fractional.md)，将分批熵界改为乘性 | H727 的问题，独立概率论证 |
| H847 | [整根自旋的改权熵及最大相关平方](work/manyaxis/packetaxis.md)，独立抽取 $U$ 个点的代价为 $C U n^{-1/3}$ | H727，H756，H845，H846 |
| H848 | [按支集截断每行费用](work/manyaxis/orderedrow.md)，保留高阶球谐 | H845，[右半平面的源微分](work/sign/wedge.md) |
| H849 | [独立抽取无一次谐波的报告](work/manyaxis/axispressure.md)，无向轴或平面长度的改权熵收缩指数超过 $1/3$ | H757，H844–H848，[场幂](work/anisotropy/combine.md)、[同号二荷](work/response/cut.md)、[稀疏加场](work/sampling/sparse.md) |
| H850 | [指定开路的真实削弱自旋与切口报告](work/rim/ball.md)，删一非垂直轴时的逐点似然上界 | H827，H829，原单元[正测度分部](../ising-to-o-n/work/non-gaussianity/transport/identity.md) |
| H851 | [已知正交补后自适应补读](work/rim/gate.md)，自由定心异常所需的条件熵 | H850 |
| H852 | [弱精度下的整排中带](work/rim/sieve.md)，允许重新读出幂次多个点 | G29，H829，H850，H851，原单元[中段弱报告](../ising-to-o-n/work/longitudinal-zero/score.md) |
| H853 | [两根强空轴的三条指定路](work/turn/clock.md)，一阶条件预测的平方给上界，只读一根实际轴 | H747，H831，[一对标签](work/anisotropy/virtual.md) |
| H854 | [实际开路的大步数二阶矩](work/turn/tail.md)，异常窄度须在低精度下显著超过全图最优线性预测 | H750，H853 |
| H855 | [计时前后的削弱报告](work/turn/length.md)，相对于未削弱信号的密度平方差须超过 $c/(S L_* Q_L^2)$ | H850，H853，H854 |
| H856 | [一根只供开路使用的轴](work/coneprobe/delete.md)，稳定性归到补回一槽时的一对实 Rayleigh 差，给出三路充分条件 | H747，[两空轴的三路式](work/approach/pair.md)，原单元[波算子](../ising-to-o-n/work/continuity/cone-heat.md) |
| H857 | [补槽余量与秩二情形](work/coneprobe/rank.md)，有至多三槽时完整稳定，满秩情形尚缺 | H856 |
| H858 | [正多边形的严格反号](work/coneprobe/circle.md)，任意圈权低于一时不能用同一额外轴 | H856，H857 |
| H859 | [单端核剥去一枚因子](work/turn/pole.md)，任意有限 $N\ge3$，给定任一分块比例后的磁化各阶导数均由带场一访支付 | [端点正极点](work/inequality/ratio.md)，原单元[同向场一访](../ising-to-o-n/work/non-gaussianity/rise/pin.md) |
| H860 | [单点半径及整颗星的无对数估计](work/turn/pin.md)，三、四分量，分轴绝对值及一批同向钉扎 | H859，原单元[条件序](../ising-to-o-n/work/non-gaussianity/traceaxis/slope.md)、[局部转动](../ising-to-o-n/work/non-gaussianity/rise/pin.md) |
| H861 | [三分量在两种分块中只测符号轴](work/turn/mono.md)，整星逐色绝对响应由实际二次各向异性导数支付，两份非负同向场间无截断 | F230，H810，H860 |
| H862 | [钉根的半径分部](work/enhancement/moor.md)，余下向量场的真实键导数 | F175，H841，H842 |
| H863 | [两个条件角读数](work/enhancement/lock.md)使给定终点半径后的读数恒等于原二点 | H862 |
| H864 | [只在活动平面作终点校正](work/enhancement/pivot.md)，保留真键响应和其它半径的单调方向 | H863，原单元[两端核](../ising-to-o-n/work/longitudinal-zero/terminal.md) |
| H865 | [校正系数的统一下界及四腿余量](work/enhancement/yarn.md) | H864 |
| H866 | [终点半径磁化的正分式](work/enhancement/crown.md)，全分量凹性，三、四分量另有第二项校正的正下界 | H864，H865，[实际单端](work/inequality/ratio.md) |
| H867 | [四分量在指定的任意一处消去边缘](work/enhancement/gull.md)，允许不在测试支集 | H864，H865 |
| H868 | [正交两端的系数比较](work/enhancement/nib.md)，除最低阶与中心化费用外，所有阶给非负贡献 | 原单元[条件格序](../ising-to-o-n/work/phase-diagram/tilt.md) |
| H869 | [整表加弱高斯的熵收缩](work/manyaxis/weakreport.md)，允许按已给记录改选投影 | H442，H846，H848，H849 |
| H870 | [一根弱轴的二次和更高偶势增压](work/manyaxis/weakpressure.md)，只输入同温磁压强幂 | [场幂](work/anisotropy/combine.md)、[单点棋盘](work/anisotropy/range.md)，原单元[横向四腿](../ising-to-o-n/work/large-charge/tensorpressure.md) |
| H871 | [弱轴减键和任意矩阵键的增压](work/manyaxis/weakbond.md)，分别按标量、对称无迹、反对称收费 | H154，H190，H870 |
| H872 | [直接用原磁压强的变分值](work/manyaxis/envelope.md)，允许没有幂输入 | H190，H870，H871，[变分值](work/anisotropy/range.md) |
| H873 | [由磁压强改进独立偶报告](work/manyaxis/axisgain.md)，$N\ge5$ 时按 $(1+2\alpha)/3$ 取严格小幂 | H848，H849，H869，H870 |
| H874 | [光滑偶测试和所有无向边缘的熵](work/manyaxis/axisdensity.md)，用三次绝对值作基本势 | H755，H870 |
| H875 | [用同一支集的两个副本](work/manyaxis/overlapaxis.md)，$N\ge4$ 时独立抽取无向轴的相对熵、最大相关平方有任意 $\gamma<0.4851393\ldots$ 的收缩 | G1，G6，G38，H848，H849，H869，H873 |
| H876 | [去一次与去二次的任意信号](work/manyaxis/overlaprank.md)，后者达 $\gamma=1/2$ | G1，G38，G150，H334，H869，H875，[单点磁势](work/sampling/sparse.md) |
| H877 | [给定最低球谐阶的逐点改权熵](work/manyaxis/rankbudget.md)，$6\le d<N$ 时全格线性求和 | H334，H755，H843，H874，H876 |
| H878 | [固定窗共同反号后的方向熵](work/manyaxis/windowaxis.md)，并改进矩阵键的压强幂 | F233，H190，H758，H843，H871，H872，H877 |
| H879 | [高斯截面遗漏一根强轴](work/rim/blind.md)，异常时条件桥与两臂各自响应的二择 | G29，H829，H831，H850 |
| H880 | [补读一根实轴前的方程及位移](work/rim/score.md)，只需控制一次预测变化 | G27，G28，H831–H833，H852 |
| H881 | [补读时的一阶项](work/rim/schur.md)，只留带权混合导数 | H831，H832，H880 |
| H882 | [每次退半径时重抽角度](work/rim/refresh.md)，可按块抹去 | H827，H829 |
| H883 | [单带以外的全部角度](work/rim/plane.md)，抹去后仍须留下大响应 | H829，H852，H882 |
| H884 | [圆周图的同号荷合并](work/turn/sine.md)，非负实场方向导数，边强 $K$ 的代价为 $K+4/K$ | [双角平方](work/anisotropy/replica.md) |
| H885 | [在实际半径表上平均固定表响应](work/turn/frozen.md)，消去小半径分母，指出剩余的半径协方差 | H861，H884 |
| H886 | [圆周场偶矩响应的充分条件](work/turn/ladder.md)，四分量整星相对比较可只检验零场，条件 (A) 未证 | F230，H860，H861，H884 |
| H887 | [两根强空轴的配对分槽](work/approach/slot.md)，纯圆周固定双图重接有六点障碍 | H748，原单元[单点逼近](../ising-to-o-n/work/continuity/cone-source.md) |
| H888 | [两轴源的单个跨块元](work/approach/wedge.md)，只余二阶子式平方和的场响应 | H748，[双变量表示](work/center/product.md) |
| H889 | [逆 M 矩阵上的有向桥权](work/manyaxis/palmbridge.md)，访问量够小即可作任意多标记的两键比较 | 原单元[积和式](../ising-to-o-n/work/continuity/permanent.md)、[圈插入](../ising-to-o-n/work/longitudinal-zero/permanent.md) |
| H890 | [按首个可闭合段编码](work/manyaxis/returnblock.md)，$m$ 个共同指标的充分门槛降到 $\alpha\ge9m/5$ | H889，原单元[两圈交点](../ising-to-o-n/work/longitudinal-zero/permanent.md) |
| H891 | [标出齐次场的一枚腿](work/turn/tag.md)，两荷间的交错保留整个磁化因子，允许预读一批键及局部放大 | H629，原单元[两荷稳定逼近](../ising-to-o-n/work/continuity/cone-source.md) |
| H892 | [有场图上两块的高次数搜索](work/turn/search.md)，遇到近场先停，在实际等强点两种搜索都可用 | H641，H642，H647，H891 |
| H893 | [齐次两场之间的实际真边比较](work/turn/bond.md)，三、四分量上二荷最近邻与单点的一阶场响应同阶，热响应的绝对值也受控 | H303，H647，H810，H861，H892 |
| H894 | [二分槽图的二阶块行列式](work/coneprobe/spinor.md)，开路权精确，长圈误差只读相位，单圈图有精确式 | H856，H887 |
| H895 | [补回一处及在割点合并](work/coneprobe/branch.md)，无被动列时对每个无割点块删一处成森林的二分图，形式轴稳定 | H856，H857，H894 |
| H896 | [三次标记同时保留三份二荷包络](work/approach/triplet.md)，两根最强空轴的实际易面图，允许被动场 | H646，H784，H785，原单元[多标签交换](../ising-to-o-n/work/large-charge/labelexchange.md) |
| H897 | [步列中间时刻与两次标记的距离权](work/approach/interval.md)，允许任意 $0<\alpha\le1/2$ | H646，H785，H896，[局部度数](work/disorder/charge.md) |
| H898 | [无体积项的开路步数二阶矩](work/approach/extent.md)，两轴下 $C_\epsilon S^{2+\epsilon}\Theta^2$，附无幂损的核条件 | H750，H785，H897 |
| H899 | [先删端臂再换近端](work/approach/remainder.md)，纯圆周达到 $C S^2\Theta^2$，还缺移入三、四分量的余图比较 | H109，H646，H748，H784，H785，H787，H855，原单元[真实臂](../ising-to-o-n/work/non-gaussianity/traceaxis/active.md) |
| H900 | [一束场的圆周偶矩成组删路](work/rim/trail.md)，小总强度及零值传播 | H884，H886 |
| H901 | [两端串接图的偶矩响应](work/rim/chain.md)，允许各段强度任意，场只在段间点或旁支 | H886，H900，[单端角核](work/inequality/ratio.md) |
| H902 | [一列同号荷的增场响应](work/enhancement/fold.md)，归到实坐标单项式和成对测试 | H884，原单元[振幅格条件](../ising-to-o-n/work/os/vector/cluster.md) |
| H903 | [按含试加键的路估计](work/enhancement/tusk.md)，与块外图无关，桥不限制强度 | H884，H886 |
| H904 | [按含试加键的块内回路数估计](work/enhancement/arch.md)，允许长链 | H886，H903，[角核](work/inequality/ratio.md) |
| H905 | [十个位置的二分槽图](work/coneprobe/mesh.md)及[整数递推](work/coneprobe/mesh.py)，反驳放开正半定后把删一处剩森林放宽为剩一圈 | H856，H894，H895 |
| H906 | [热核负根的速度次序](work/manyaxis/heatroot.md)，固定角匹配容许仿射收缩及较高维热演化 | H336，H338，H339 |
| H907 | [角匹配对正混合和降维封闭](work/manyaxis/heattree.md)，给出热核时间和角位置的全阶子式 | H338，H339，H906 |
| H908 | [逐阶升维的匹配](work/manyaxis/heatslot.md)，容许直接加指数边，任意阶球谐的对数关于 Casimir 凸 | H336，H339，H386，H906，H907，[加直边](work/inequality/casimir.md) |
| H909 | [双副本的奇重链并接一条边](work/manyaxis/oddbridge.md)，满足四线替换条件 | [四线拆点](work/inequality/cut.md)，[双谐计算](work/inequality/jack.md) |
| H910 | [实际余图上的两项超额](work/approach/cleared.md)，只需处理远离整条已走臂且余图带宏观外腿的响应过大的部分 | H784，H896–H899，H855，[局部输运](work/sampling/sparse.md) |
| H911 | [沿割点传播圆周偶矩判据](work/rim/joint.md)，任意多有界段串接，允许场贯穿全图及任意附图 | H886，H900，H901 |
| H912 | [场腿沿普通路移动](work/enhancement/reed.md)，沿路强度控制二点响应 | H884，H886，H902 |
| H913 | [真实次数上的删路和可指数大](work/enhancement/pinwheel.md)，即使测试是真边且 (A) 成立 | H886，H900 |
| H914 | [四分量本点实场响应和有界测试](work/rim/pin.md)，固定绝对纵坐标并比较符号的条件协方差 | H860，H861，[双副本正性](work/anisotropy/replica.md) |
| H915 | [只留开路的四点模型](work/coneprobe/empty.md)，一个实特化的判别式为 $-64$，可用维数多项式的零次项读取 | H856 的记号 |
| H916 | [正多边形分组](work/coneprobe/polygon.md)，正定且有非负平方根分解、逆阵非对角非正和正行和仍不足以保证任意表形式轴稳定 | H856，H858，H915 |
| H917 | [四个零方向的定长反例](work/coneprobe/cross.md)，单位圆周图上每个位置只有一份源，形式轴允许四个非负窗仍可反号 | H915，H916 |
| H918 | [非齐次三维格上的四窗反例](work/coneprobe/square.md)，任意固定正易面差比例，用强边及无源叶点传递 | H917 |
| H919 | [带源叶点的有效符号](work/coneprobe/three.md)，形式轴的三个非负窗即使沿同一直线也可有非实根，未排除有限阶三路比较 | H915，H917，H918 |
| H920 | [四分量有界度的整星比较](work/enhancement/peel.md)，靠固定一根纵坐标后逐对剥腿，付真实二阶响应，无需 H886 的一般图条件 | H861，H914，[双副本正性](work/anisotropy/replica.md) |
| H921 | [多项式整星比较](work/enhancement/powers.md)，三、四分量允许任意非负系数纵坐标多项式，常数只读本点次数及本点作用 | H920 |
| H922 | [多点长度和条件核](work/enhancement/sleeve.md)，本点全阶导数、真边传递及任意多处长度按总改变量比较 | H256，H920，H921，原单元[振幅格条件](../ising-to-o-n/work/os/vector/cluster.md) |
| H923 | [邻点上一次协方差及半径响应](work/rim/neighbor.md)，四分量，两点场的代价可指数 | H914，[双副本正性](work/anisotropy/replica.md) |
| H924 | [两块任意混合角词的场协方差](work/rim/source.md)，先沿生成树逐点加场再合两块 | H914，H923 |
| H925 | [预读近场与近端](work/rim/tag.md)，普通块键可先放大，仍可只付本点半径响应 | H891，H914，H923，H924，[预读](work/stream/screen.md) |
| H926 | [非齐次场下的周期逐边比较](work/rim/edge.md)，以无场搜索另证四分量任意有界同向场间的上下比较 | H641，H642，H892，H893，H923，H925 |
| H927 | [有限批硬钉到纵轴的两个端点](work/rim/freeze.md)，保留各处的符号变量，允许高次外腿 | H914，H920，H923 |
| H928 | [局部坐标字按奇偶比较](work/rim/parity.md)，四分量的纵向高次外腿，钉完后只用符号边 | H914，H924，H927 |
| H929 | [四分量完整局部边缘的响应](work/rim/marginal.md)，纵向外腿任意高次，常数只随局部连通点数指数增长，偶测试只付本点二阶响应 | H914，H923，H928 |
| H930 | [三、四分量的森林偶次纵坐标字](work/enhancement/lace.md)，在每树上反向补偶次再读边积，允许树间任意距离 | H920–H922，另法见 H928–H929 |
| H931 | [每树至多一枚纵向奇偶标记](work/enhancement/frond.md)，允许同时改变整批纵场，稀疏的偶次改动只付总量 | H928，H930 |
| H932 | [只读最强轴以外投影后的两点上界](work/approach/screen.md)，按每份记录只付边界点数二次乘边界和 | F126，H910 的余图设定 |
| H933 | [负端次数的超几何串联](work/manyaxis/heatcount.md)，匹配凸序及外接时的尾平均阈值 | H385，H386，H474，H908 |
| H934 | [任一次数重启的热核幂界](work/manyaxis/harmonicjoin.md)，允许串联和总相邻比至多 $1/(2e)$ 的多次并联，三分量可取 $1/(2\sqrt3)$ | H392，H908，[直接边](work/inequality/casimir.md) |
| H935 | [给定角图的一整行与场腿标记](work/stream/row.md)，四分量预读被动块时，一枚被动场腿就能支付整行，允许共同固定被测半径 | H555，H629，H703，H925 |
| H936 | [弱块的有限尺度搜索](work/stream/brief.md)，用等强模型的斜率标尺，四分量被动场及易面差共同趋零时的无损反向比较 | H629–H631，H641，H642，H647，H703，H892，H935 |
| H937 | [任意固定对数幂及零场有限周期](work/stream/stroke.md)，相界斜率受常数控制，实际磁化可按任一预定指数精度作反向转移 | H636–H642，H647，H711，H742，H836，H935，H936 |
| H938 | [等强实验保留对数精度](work/stream/surplus.md)，反向整边比较适用至双重指数的场深度，零被动场磁化转移也只余双重指数 | H636，H637，H640，H641，H937 |
| H939 | [由远到近抽取两份半径表](work/stream/inward.md)，允许零被动场，以尚未揭示的盒子保留整份外腿响应及弱轴指数界 | B72，H535，H555，H595，H935，[弱轴换色](work/axis/transverse.md) |
| H940 | [四分量弱块总响应的统一反向比较](work/stream/full.md)，两块同向实场均可为零，允许任意阶活动角词，常数不读次数、体积及强弱差 | H641，H642，H647，H935，H936，H939 |
| H941 | [整段相界的统一斜率](work/stream/graph.md)，三、四分量减弱被动键与加单点易面有无余项的双侧磁化比较，含正场及零场 | H642，H644，H647，H711，H742，H743，H940，[单轴符号](work/axis/comparison.md) |
| H942 | [易面差控制被动场导数](work/stream/weak.md)，三、四分量固定表同路权，真活动角词的场响应代价至多 $\min\{h^{-1},\delta^{-3}\log^3(e/\delta)\}$ 倍单点易面响应 | H555，H935，H939，[单轴符号](work/axis/comparison.md) |
| H943 | [相界收拢的幂界](work/stream/quartic.md)，两种相界关于 $h$ 的共同模为 $C x^{1/4}\log^{3/4}(e/x)$，从发散到可和的正向斜率积分下极限系数至少 $1/4$ | H645，H647，H711，H742，H743，H941，H942 |
| H944 | [未变动环带内的局部测试和一枚磁腿](work/approach/collar.md)，以实际行上的磁腿均值为上盖，允许旧臂任意重访 | B72，E1，H306 的位置比较，H896，H910，H932 |
| H945 | [真余图内的全部自旋联合逼近](work/approach/inside.md)，三、四分量在完整盒内对参考态有总变差幂上界 | E1，H910，H944 |
| H946 | [磁点差分的完整盒壁预测若成立](work/approach/predict.md)，H910 只须检验余图的普通行和 | H899，H910，H944，H945，另需 (P) |
| H947 | [按时间间隔选取距离损失](work/approach/loss.md)，步数二阶矩上界改善到 $C\theta^2 S^2 e^{C\sqrt{\log(2+S)}}$ | H896–H898 |
| H948 | [任意内盒事件保留远端磁行](work/approach/density.md)，允许外腿有一部分进入盒内 | H944，H945 |
| H949 | [指定臂历史放大远二点的例子](work/approach/comb.md)，任意小被动正场、键差至多小常数倍场平方，三维诱导图上不能逐历史作统一比较 | H645，H855，H899，H910 |
| H950 | [单端点受限的两次真切口](work/approach/reach.md)，任一真端点距标记对至多固定倍标记间距时不损失幂 | H750，H784，H785，H787，H896，H897 |
| H951 | [续路改权与正反三时刻计数](work/approach/age.md)，远超二荷包络单位的长尾要求终点邻居的余图行和超过实际路长，首次倍增本身不足以启动 | H646，H750，H855，H950 |
| H952 | [有号磁窗按真实方差归一](work/manyaxis/shadow.md)，$m$ 点支集付 $C_d m^3\sqrt p$ 的 $p$ 阶范数费用 | H371，H579，原单元[角核对数凹性](../ising-to-o-n/work/longitudinal-zero/terminal.md) |
| H953 | [两处负系数的四阶矩](work/manyaxis/twonegative.md)，$d\ge4$，正系数数目任意 | B150，H28，H371，原单元[荷源](../ising-to-o-n/work/continuity/cone-source.md) |
| H954 | [多锚点的角体积](work/manyaxis/anchorvolume.md)，以割和生成树支付配分比并比较空轴 | B150，H953 |
| H955 | [多锚点的同向补偿](work/manyaxis/sentinel.md)，读单侧荷 Hessian | H954 |
| H956 | [有号实窗较少一方至多 $d-2$ 点](work/manyaxis/fewsigned.md)，按实际方差有统一四阶界 | H371，H579，H952–H955 |
| H957 | [正负各一秩的单列余量](work/manyaxis/twoplane.md)，$d\ge4$ 时支集费用为多项式 | H414，H952 |
| H958 | [小分隔集上的异号二秩](work/manyaxis/isthmus.md)，删去至多 $d-2$ 处后各分量各取一根非负窗，任意实组合有统一余量 | H952，H954–H957 |
| H959 | [局部任意 Hessian 的单列算子估计](work/manyaxis/localhessian.md)，在三维 $o(\sqrt{\log n})$ 盒内费用 $n^{o(1)}$ | H371，H383 |
| H960 | [分离多窗的完整自旋测试](work/rim/cluster.md)，二至四分量，每窗只留至多一枚奇标 | H921，H922，H924，H927–H931 |
| H961 | [XY 任意多处无号开闭和振幅记录](work/rim/record.md)，局部全图接线也只付二阶响应之和 | H960，[整表耦合](work/xy/envelope.md) |
| H962 | [临界 XY 自由参考态的远截层](work/rim/trace.md)，读两色开闭、振幅及有限批真自旋，内窗报告的总变差幂界 | A8，H929，H960，H961 |
| H963 | [保留被动场的四种交比](work/screen/exchange.md)，强场代硬钉，活动两组的真实转角乘对数平方同时支付四种硬端 | B72，H535，H536，原单元[两荷源混合导数](../ising-to-o-n/work/center-plane/charge.md)、[两块场单调](../ising-to-o-n/work/ising-ii/vector.md) |
| H964 | [分离角曲率的稀疏改点](work/screen/trim.md)，先把被改边两端合到近组，再从远组切到全批改点，指定三端只需三个单调量 | H535，H561 的割边，原单元[相位比较](../ising-to-o-n/work/lee/phase/rayleigh.md) |
| H965 | [已有被动场的真实环带](work/screen/period.md)，在较高单点势的原表角环与单点幂输入下，先压到对数，继而得到常数上界 | H537，H538，H963，H964，另需 H562 型输入 |
| H966 | [硬端改图上三个转角量共同集中](work/screen/threshold.md)，两种极端均保留任意对数幂的指数尾，允许中间另加小场 | H266，H324 的短段，H963–H965，另需 H561–H562 型输入 |
| H967 | [固定角图上的多圈穿越](work/screen/crossing.md)，条件第二色开边由两侧全钉第二色上盖，同号异号差按指定混合转角支付 | H535，H964，符号随机簇 |
| H968 | [正被动场下通过多层小场屏蔽硬壁](work/screen/ring.md)，零活动场两极端在中心的半径差至多体积倒数乘对数幂 | H602，H605–H607 的几何，H942，H963–H967，需原表穿越 |
| H969 | [正场被动层的确定分隔](work/screen/gap.md)，给定任意表仍保留边和场的截断指数界以及真实读数单向密度比 | H555，H595，H942 |
| H970 | [正被动场下的整盒两向熵及常数硬端交比](work/screen/density.md)，包括同阶周期上的整层及真空热迹上界 | H561–H562 型原表输入，H608，H620，H965，H966，H968，H969，[热迹](work/track/thermal.md) |
| H971 | [正被动场下的单点势反设和普通绝对幂](work/screen/base.md#参数导数)，两枚局部窗只需用磁矩配对的高斯上盖 | H308，H319–H329，H362–H367，H455–H460，H705，H735–H742，H941，H969 |
| H972 | [保留表协方差的三分组行列式](work/screen/minor.md)，只将较远一侧双窗平均，近侧舍去零比例位置，得到二荷历史所需的一次尺度比 | H319，H324，H422，H462 的证明，H971，原单元[真腿矩阵](../ising-to-o-n/work/non-gaussianity/newton/minor.md) |
| H973 | [另有被动场时的两种相对幂](work/screen/base.md#二荷历史)，单点势开段反设下，活动零场普通和二荷的向内指数都严格小于三半 | H512，H533，H559，H567，H971，H972 |
| H974 | [正被动场下的真实齐次场定标](work/screen/scale.md)，给定表先撤场再右移单点势，补出 H965–H970 所需的原表输入 | H554–H567，H569–H594 的条件角证明，H602，H971–H973，真环带再用 H965 |
| H975 | [片状背景下的换缝](work/screen/seam.md)，先钉过的片附近只用裸角费用，真实热余量 $o(d)$ 及棱长费用保持 | H662–H665 的几何，H963，H965，H970，H974 |
| H976 | [被动场下的真实小接线](work/screen/wire.md)，在两个端点间完整钉一个中间环，使内外密度代价各只计一次 | H596–H599，H602 的角图估计，H970，H974 |
| H977 | [正被动场的整球预测](work/screen/predict.md)，真记录仍可读全部自旋，保留磁窗分箱及固定中性词的幂 | H609–H627，H684 的证明，H968–H976 |
| H978 | [活动两色的厚层白报告](work/screen/noise.md)，保留任意真预读，标记穿越每次触层付弱强比 | H688，H690，原单元[平均标记路](../ising-to-o-n/work/continuity/noisy-path.md) |
| H979 | [正被动场下的完整真记录条件信息](work/screen/report.md)，稀释及回推的白报告只读活动投影，真端始终读全体坐标 | H687–H690 的证明，H968–H970，H974，H977，H978 |
| H980 | [正被动场下的真实物理局域网](work/screen/net.md)，白报告和磁准备在活动平面，全量子层仍读完整球面 | H666–H669，H691–H697 的构造，H970，H973–H979，真缝另需 H698 型逐尺度熵 |
| H981 | [单点势反设的两端共形及峰值矛盾](work/screen/orbit.md)，固定 $h>0,\ J>K>0$ 时从活动发散出发任意增大易面势即有序 | H675–H686，H698–H702，H728–H731 的证明，H963–H980，研究证明候选 |
| H982 | [三、四分量所有固定被动场的活动相界](work/screen/graph.md)，活动发散和有序起点相同，任一发散点减小正被动场即有序，等强端另列 | H739–H743，H941–H943，H981，研究证明候选 |
| H983 | [多枚分离双荷的图上盖](work/approach/diagram.md)，固定阶数，每枚取一份二荷包络 | H646，H783–H785，H896 |
| H984 | [真实路的有序时刻及前缀选择](work/approach/ramsey.md)，若终点余图行和有任一 $1+\delta$ 矩上盖则步数有全阶矩上盖 | H897，H951，H983 |
| H985 | [末段单独带弱键衰减](work/approach/discount.md)，给各阶路长的指数截断矩 | H645，H750，H897，H951，H984 |
| H986 | [在首次倍增上用改权的 Jensen 式](work/approach/logwidth.md)，四分量有宽度的对数改进 | H645，H646，H711，H713，H750，H785，H951，H985 |
| H987 | [单强轴的近似荷交换](work/approach/asymmetry.md)，允许一枚远腿 | [实交错](work/disorder/interlacing.md)，原单元的[多标签交换](../ising-to-o-n/work/large-charge/labelexchange.md) |
| H988 | [一根最强空轴的整条真实路长](work/approach/strong.md)，近各向同性点 $N\ge3$ 时仍保留二荷包络 | H109，H646，H784，H831，H855，H987 |
| H989 | [沿两根活动轴分开键强](work/approach/splitwidth.md)，三分量得与四分量相同的对数宽度下界 | H645，H646，H750，H789，H986，H988 |
| H990 | [切向高斯报告重新选像空间](work/manyaxis/lastreport.md)，保留 $k$ 项均值，剩余精度秩至多 $k$，两事件比只需一维 | H656–H658 |
| H991 | [终端实场直线的斜率](work/manyaxis/fieldline.md)，两份条件角核乘积支付 | H357，H468，H656，H659，H990 |
| H992 | [保留两事件的全局仿射直线](work/manyaxis/fiber.md)，附四根轴的条件导数 | H357，H370，H658，H718，H725，H990 |
| H993 | [XY 冻结接线的整圈微分检验](work/rim/orbit.md) | H200，H211，H546 |
| H994 | [事后选取环带两侧的隐藏方向](work/rim/choice.md)，非唯一时自由环上全角同时大接线的必要概率 | H200，H993，[空带转角](work/interface/gap.md) |
| H995 | [XY 远端符号律的两色局部变化](work/rim/gateaux.md)，在同一振幅上控制两份变化的乘积 | 原单元[两色交比](../ising-to-o-n/work/xy-cft/clock/double.md) |
| H996 | [稀疏点上的任意时间振幅拆分](work/rim/separate.md)，可取盒外条件下的独立复制 | H995 |
| H997 | [同时拆分整批小盒的两色振幅](work/rim/island.md)，保留其余振幅及远端完整自旋，不付每盒点数 | H995，H996，原单元[同号接线](../ising-to-o-n/work/xy-cft/clock/wire.md) |
| H998 | [整星比较允许任意纵向正系数作用](work/enhancement/garland.md)，读本点作用的总次数和强度 | H920–H922，H930 |
| H999 | [两块有正场时以端点磁化支付整边](work/enhancement/traverse.md)，允许不同块强度任意排序，付相应正场下界的逆三次方 | H884，H902，H912 |
| H1000 | [反对称角 Gram 的重复使用](work/enhancement/stride.md)，任意整数荷的差行列式平方受两份响应之积控制，允许增大中性窗 | H307，H321，H453，H455，H626，H627，H669，H675，H684–H686，H702，[两块副本](work/anisotropy/replica.md) |
| H1001 | [单点势段收缩时的两种尺度](work/enhancement/stair.md)，反设增强后磁化小于任意固定伸展指数，取得有限尺度起步 | B23，H306，H307，H538，H562，H647，H705，H733，H734，H740，H742，H743，H1000 |
| H1002 | [收缩段的正矩和小窗](work/enhancement/rung.md) | H308，H326，H733a，H735，H1001，[角高矩](work/anisotropy/clock.md) |
| H1003 | [收缩段的负矩](work/enhancement/slat.md) | H307，H327，H736–H738，H1001，H1002 |
| H1004 | [微小磁化下的方向混合误差](work/enhancement/mist.md)，在有限窗上费用至多常数倍点数乘磁化平方根 | H429，H742，H1001 |
| H1005 | [有限尺度端因子与固定磁词](work/enhancement/hoist.md) | H307，H319，H327，H328，H330，H364，H421，H1000–H1004 |
| H1006 | [收缩段两个普通绝对幂](work/enhancement/mantle.md) | H323，H347，H362，H364，H366，H367，H453，H1001，H1004，H1005 |
| H1007 | [有限尺度普通历史与二荷正负矩](work/enhancement/embank.md) | H347，H422–H425，H429，H462，H508，H527，H528，H1002–H1006 |
| H1008 | [自由盒的行和与亏损放大](work/enhancement/lantern.md) | H324，H327，H347–H349，H447，H530–H532，H1001，H1003，H1005–H1007 |
| H1009 | [普通端的慢截断与有号报告](work/enhancement/lattice.md) | H422，H423，H426，H427，H448，H1005–H1007 |
| H1010 | [收缩段的高荷正矩和格胞读数](work/enhancement/pallet.md) | H321，H422，H451，H452，H463，H464，H507–H509，H1005，H1007–H1009 |
| H1011 | [收缩单点势段的普通和二荷相对幂](work/enhancement/turn.md) | H347，H428，H449，H450，H465，H466，H483，H485–H489，H510，H511，H527–H529，H533，H534，H557–H559，H567，H1001，H1002，H1005–H1010 |
| H1012 | [收缩段齐次场及两荷的分解](work/enhancement/loft.md) | H307，H554–H556，H563–H566，H733，H1001，H1002，H1005–H1007，H1010，H1011 |
| H1013 | [端因子没有统一矩时的加权斜率](work/enhancement/sandbar.md) | H569，H1005，H1011，H1012 |
| H1014 | [两张近势表夹住真场下的弱端时间](work/enhancement/bracket.md) | H324，H349，H426，H447，H463，H464，H485，H507–H509，H527，H534，H591，H1001，H1008，H1010–H1012 |
| H1015 | [按普通端质量选择有场点集](work/enhancement/panel.md) | H347，H588，H1005，H1007，H1011–H1014 |
| H1016 | [四点偶环的实号一访](work/approach/scalar.md)，增加一处半径会降低另一处时间权，不能直接移用四分量证明 | H131 的问题，原单元[公共染色](../ising-to-o-n/work/non-gaussianity/traceaxis/color.md) |
| H1017 | [在被动圆周内再切一次](work/approach/prefix.md)，三、四分量可和点 $Q_0\gtrsim(S L_*)^{-1/2}$ | A11，H645，H747，H750，H951，H989 |
| H1018 | [任意非齐次变键的格林核](work/approach/sandwich.md)，三、四分量的可和分支在有限端点处满足 $S L_*\gtrsim \operatorname{dist}^{-2}$ | H131，H646，H747，H1017 |
| H1019 | [带场宽度与衰减段上的位移](work/approach/budget.md)，两段点对的位移集中量由 $S L_*$ 与磁压强支付 | A11，H989，H1017，[同号稳定偏导](work/anisotropy/harmonic.md) |
| H1020 | [任意分量的同窗三访](work/targetclock/ramsey.md)，两根最强空轴下按时间顺序找同档标记，以次幂损失恢复一访矩阵乘积 | H131 的切口，原单元[一访矩阵](../ising-to-o-n/work/non-gaussianity/traceaxis/active.md)、[锥管逼近](../ising-to-o-n/work/continuity/cone-source.md)，[同号稳定偏导](work/anisotropy/harmonic.md) |
| H1021 | [同窗的一访算子与任意固定阶时间矩](work/targetclock/sequence.md)，按同档完全子图同时计交替的二荷 | H1020 |
| H1022 | [齐次偶周期的全部路长矩](work/targetclock/volume.md)，两根等强最强空轴时 $\mathbf E(1+D)^p\lesssim_p S_+^{o(1)}\ell(S\ell)^{(p-1)/2}$，无体积损失 | H128，H739，H1020，H1021 |
| H1023 | [小一访质量截断及三分量真调温](work/targetclock/operator.md)，任意两外窗算子比较，三分量获得 H132 两个窗口乘次幂小量 | H132 的初始量，H1020，H1022，原单元[带标记半径导数](../ising-to-o-n/work/non-gaussianity/traceaxis/slope.md) |
| H1024 | [场在较强块的两次切口](work/approach/align.md)，三、四分量有实场时的非齐次磁化窗口 | A11，H713，H747，H750，H785，H1018 |
| H1025 | [零磁化点两侧和易面方向](work/approach/nearzero.md)，三、四分量磁化连续模的幂可取任意 $p<7/121$，二点核为两倍指数 | A11，A14，H708，H714，H989，H1024 |
| H1026 | [只留一根最强空轴的全部时间矩](work/approach/solo.md)，用同一终点窗的微场及指定通场腿 | H830，H831，H988，H1020–H1022，[实源删槽](work/anisotropy/open.md) |
| H1027 | [真实被动场下的几何平均宽度](work/approach/geometric.md)，三、四分量 $Q_h\gtrsim e^{-C\sqrt{\log(2+S)}}/\sqrt{S L_*}$ | A11，H645，H750，H989，H1022，H1026 |
| H1028 | [零磁化线的相界下幂](work/approach/gatepower.md)，三、四分量 $Q_h\gtrsim_\alpha h^\alpha$ 对每个 $\alpha>64/71$，退序必要积分下界提高到 $7/71$ | A14，H711，H1027 |
| H1029 | [余图乘积的两枚外腿](work/screen/pair.md)，由两边差分归到各自的一次壁预测 | H713，H747，H783，H784，H896，H899，H910，H945，H946 的条件归约 |
| H1030 | [局部差分的各阶矩](work/screen/filter.md)，把壁端代价进一步归到一阶绝对预测 | H307，H944，H945，H948，H1029 |
| H1031 | [厚环条件符号行的分散](work/screen/spread.md)，一访超额的充分条件，条件待证 | H946，H1029，H1030，原单元[条件比较](../ising-to-o-n/work/embedding/association/gate.md) |
| H1032 | [弱报告上原桥后验的漂移差](work/screen/dose.md)，一访超额的另一充分条件，条件待证 | A3，H946，H978，H1029，H1030 |
| H1033 | [XY 任意预读振幅后的新增费用](work/rim/reveal.md)，平均控制到一色远端的影响 | H995，H997 |
| H1034 | [逐点恢复共同振幅](work/rim/account.md)，整盒的两色联合律总变化及同号概率权望远镜式 | H997，H1033 |
| H1035 | [相对两色的条件联合误差](work/rim/opposing.md)，一色局部开边和另一色远端真号 | H928，H961，H1033 |
| H1036 | [逐批揭开时留空圈](work/rim/aperture.md)，两色相对密度误差有四份小接线幂 | H1033，文内所引原单元有序壁比较 |
| H1037 | [部分振幅未读的四号约束](work/rim/relay.md)，两枚二值变量关联及翻转一色后的可解概率 | H996，H997，H1033，H1034，[接口秩](work/interface/rank.md) |
| H1038 | [截取普通端质量后的横向核匹配](work/enhancement/quota.md)，以下至 H1052 均在 H1001 的收缩势段反设下推进，未闭合定量下界 | H589，H590，H1015 |
| H1039 | [加权横向行和及稀疏余程](work/enhancement/raft.md) | H590–H593，H1005，H1011，H1012，H1014，H1015，H1038 |
| H1040 | [加权远对平方和及齐次场的尺度](work/enhancement/oath.md) | H555，H570–H575，H1001，H1003，H1010–H1014，H1039 |
| H1041 | [有限尺度的标准柱、硬端曲率和一臂](work/enhancement/gallery.md) | H560–H562，H594–H598，H603，H734，H742，H1001，H1002，H1004，H1006，H1011，H1040 |
| H1042 | [同表全部小胞扣除端因子](work/enhancement/vault.md) | H464，H563，H565，H566，H568，H602，H1001，H1005，H1010–H1012，H1041 |
| H1043 | [以二荷质量选标记并用普通质量测损失](work/enhancement/jetty.md) | H423，H447，H466，H485，H507，H508，H534，H601，H1010，H1011，H1042 |
| H1044 | [原表小接线及真图屏蔽](work/enhancement/narrows.md) | H602，H604，H606–H608，H611–H614，H670，H1001，H1005，H1010，H1012，H1041–H1043 |
| H1045 | [内区归一白报告和真实磁窗](work/enhancement/strand.md) | H307，H600，H615–H619，H670，H742，H1001，H1004，H1005，H1010，H1011，H1042，H1044 |
| H1046 | [真壁下磁字的有向图展开](work/enhancement/arbor.md) | H307，H536，H595，H614，H689，H690，H1011，H1041 |
| H1047 | [真实远端及薄片传递](work/enhancement/corridor.md) | H538，H595，H596，H609，H620–H627，H666，H687，H742，H1001，H1041，H1044，H1045 |
| H1048 | [真实报告与完整预读的分隔](work/enhancement/oriel.md) | H595，H612，H613，H688–H690，H692，H694，H742，H1001，H1005，H1042，H1044，H1046，H1047 |
| H1049 | [辅助微正场的物理实现](work/enhancement/buffer.md) | H535，H555，H595，H596，H602，H605，H606，H666，H688，H690–H692，H694，H695，H734，H781，H782，H1004，H1014，H1040–H1044，H1047，H1048 |
| H1050 | [短宽度角柱和整面速度](work/enhancement/gantry.md) | H662，H663，H665，H667，H668，H1041，H1049 |
| H1051 | [周长系数可变的逐尺度预算](work/enhancement/landing.md) | H692，H698，H1049 |
| H1052 | [正距熵和固定开角输运](work/enhancement/sluice.md)，记录尚缺的共同实现与峰值反证 | H610，H666，H669，H672，H678，H680，H683–H686，H692，H693，H695，H697，H699，H701，H702，H728–H731，H1000，H1001，H1005，H1045，H1047，H1049–H1051 |

## 尚未闭合的目标

| 目标 | 可从哪些结果接续 | 仍须证明 |
| --- | --- | --- |
| $\beta_*=\beta_c$，$N\ge3$ | B3，B4，B24–B26，B38，B43–B47，B55–B57，B60–B65，B69–B72，B76–B79，B84–B88，B104–B106，B110–B126，B133–B150，B156–B175，B222–B236，F59–F65，F71–F82，F91，F92，F99–F106，F110–F152，F157，F162–F182，C2，C6，C10–C23，D96，D97，H7–H51，H82–H89，H139，H222–H225，H243–H249，H256–H258，H263–H275，H290–H330，H335–H339，H347–H350，H353–H375，H382–H394，H403–H412，H414，H421–H433，H442–H512，H516–H520，H527–H545，H554–H767，H770–H797，H800–H824，H830–H842，H853–H868，H870–H872，H878，H884–H951，H963–H989，H998–H1032，H1038–H1052。XY 另有 H208 研究证明候选 | 最近邻响应下界或有限程增键缩回最近邻。不能先设发散区间连通 |
| 排除重入 | A1，B3，B6–B8，B11，B14，B30–B33，B40，B42，B50，B52，B54，B89，B94–B100，B143–B157，B166–B197，B214，B217–B221，B230，B233–B235，F129–F138，F146–F152，F167–F175，C4，C6，C7，C19–C21，D97，H7–H16，H139，H216，H217，H226–H242，H250，H251，H254，H255，H276–H280，H340–H346，H376，H377，H380，H381，H395–H402，H434–H438，H513–H515，H703–H715，H732–H753，H770–H789，H800–H821，H830–H842，H853–H868，H884–H951，H963–H989，H1016–H1028 | 一般 $N$ 的共线短长键检验 H238、单侧预测 H242 或条件符号簇 H251 需控制相应温度积分，或直接比较真实记录。XY 已有 |
| 任意临界 Gibbs 态唯一 | E2，E3，F4–F16，F22–F24，F30–F37，F41–F45，F49–F58，F65–F70，F153–F166，G105，H200，H201，H211–H215，H218–H221，H259–H261，H283–H289，H521–H526，H546–H553，H755–H766，H768，H769，H781，H790–H799，H821–H826，H843–H849，H859–H861，H869–H878，H914，H920–H932，H952–H962，H990–H997，H1033–H1037 | 排除固定点偏差或异号无穷簇冲突。不能先设平移不变 |
| $5\le N\le7$ 自由盒定心 | A2，G12–G23，G26–G118，H262，H281，H282，H331–H334，H351，H352，H378，H379，H413，H415–H420，H439–H441，H827–H829，H850–H852，H879–H883，H952–H959，H990–H992 | 排除无色配对记录过多的似然信息，或提高放大偏移允许范围或增强平面合并的收益 |
