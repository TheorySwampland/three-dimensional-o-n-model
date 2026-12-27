# 两种接合的协方差与齐次磁化

三维最近邻铁磁 XY 在 $\beta_\chi$ 的零场自由态，研究推导待复核。W 指[非零全格距磁极限](../normalization.md)。采用一荷和二荷的点单位 $a_s,b_s$，$h_s=1/(s^3 a_s)$。齐次正场下两项磁化为 $m=M(h)$ 和 $U=U(h)$。令 $s=s(m)$ 满足 $m\asymp a_s$ 且 $m\le\epsilon_0 a_s$，$q=hms^3$。

| 编号 | 结论 | 依赖与适用范围 |
|---|---|---|
| S1 | [两种接合的差](response.md)在 $q\to0$ 时使 $h\partial_h\log U\to0$ | W 及[横向二荷平方和条件](response.md)。用[纯荷匹配](../pulse/matching.md)、[同终点消失](../conductance/alternate.md)、[交点总时间下尾](../antibubble/tail.md)、[跨层接合](../conductance/crossing.md)和[开迹条数投影](../conductance/variance.md) |
| S2 | [略降场强](selection.md)后 S1 排除 $q\to0$，得 $M(h_s)\asymp a_s$、$U(h_s)\asymp b_s$ | W、S1、[横向二荷行和上界](../pulse/bound.md)、[二荷定标](../arm/calibrate.md)、[小场幂](../../large-charge/pinnedcharge.md#两个直接推论与限制) |
| S3 | [任意一组场端的内区响应](local.md)按重复配偶与两种接合的方差计费。齐次情形可另证 S1，省去分支下尾和同终点消失 | 有限图。[交点二次式](../conductance/square.md)、[混合矩](../conductance/crossing.md)、[右半平面](../../lee/slit.md)，S1 的同号三条开迹恒等式和二次系数 |
| S4 | [负纵向平方下的横场二次变分](quadratic.md)允许把二荷加到普通横腿上。中介端费用另付一次接合，旋转有显式接触项 | 有限图。[协方差比较](../../continuity/real-wick.md)、[普通两腿](../arm/pairing.md)、[振幅格条件](../amplitude/ward.md) |
| S5 | [两座体窗的远距二荷平方和](distance.md)比单盒单位多距离比的 $4\Delta-\eta$ 次幂。允许非平移不变的纵场 | W、S4、[二荷改权](../pulse/tilt.md)和[一枚远端](../../large-charge/onefar.md)。需所列局部矩及普通近邻窗下界 |
| S6 | [只算所动场端的剂量](window.md)时，半径比平方的预算仍使内区二荷响应均方趋零 | S2、S3、S5、[内区局部矩](../pulse/local.md)。完整 $Q_{10R}$ 内的场至多 $C/(s^3 a_s)$、$W_R\lesssim a_s$ |
| S7 | [角斜率与实际贯穿](angle.md)。两组场端之间的贯穿删路后，同点二荷的平均损失不超过该点的平均实际时间。另有贯穿交点和条件协方差的精确分解 | 有限图。[同点实路](../arm/pairing.md)、[双层贯穿](../amplitude/share.md)、[四腿补配](../conductance/contact.md) |
| S8 | [带荷分配](allocation.md)。任意带号词在一组角速度下的余图损失等于实际分配方差减去双层条件均值方差。分处两点的同号、异号矩损失都由两腿各去一端的质量控制 | 有限图。[全部场端计费](../wire/marker.md)、[有荷流模长支配](../charge/domination.md)、[有号二次变分](../arm/pairing.md)。两腿应用要求所选两组覆盖全场 |
| S9 | [纯二次场的局部二荷上盖](neutral.md)。在一荷二点有零场量级上界、二荷磁化为弱量时，所有固定分离词按各自单位控制 | W、[弱磁化平面](../amplitude/layer.md)、[同表双标签交换](../../non-gaussianity/radiallaw/charge.md)、坐标及面对角反射 |
| S10 | [同一条迹的两处转向](turn.md)。$0\le\lambda\lesssim 1/(s^3 b_s),\ 0\le h\lesssim1/(s^3a_s)$ 时，全格齐次混合场的二荷、一荷磁化及单位点增压分别至多 $C b_s,C a_s,C/s^3$。纯二次场在天然剂量达二荷及增压的同阶下界 | W、S2、S9、[纯二次场的熵估计](../pulse/entropy.md)、[三点下界](../../embedding/association/harmonic-bridge.md)、[局部倾斜](../pulse/tilt.md) |
| S11 | [齐次场横路的全程指数矩](range.md)。访问的不同 $s$ 格盒数及累计时间除以 $\Gamma_s$ 联合有指数上界。时间指数减一以后，同根路付 $b_s$，一般端对付 $b_s/d_{\min(s,1\vee\lvert x-y\rvert_\infty)}$ | W、S10、[多盒激活](../pulse/alltime.md)、[柱曲率](../comparison/entry.md)、[固定剂量](../twoleg/grid.md)、[局部横色穿越](../screening/single.md) |
| S12 | [纯二次场及混合场的弱轴](mass.md)。$0\le h\lesssim h_s,\ 0\le\lambda\lesssim 1/\Gamma_s$，若有一项达到同阶，横向指数质量为 $1/s$ 量级，横向磁化率为 $s^3 g_s$ 量级，仍有 S11。二次场下的局部 FK 穿越在给定外表后按 $R/s$ 指数衰减 | W、S10–11、[纯二次熵估计](../pulse/entropy.md)、[时间下尾](../screening/time.md)、[正交端](../smoothing/orthogonal.md) |
| S13 | [有场完整偶极](dipole.md)。混合场二荷磁化至多 $\epsilon_0 b_s$ 时，局部二荷二点和任意固定分离词可按二荷历史上界估计。只要求零场的跨中心普通直配小 | 无 W。S9、[补奇偶](../pulse/tilt.md)、[短偶极](../../non-gaussianity/radiallaw/charge.md)及[零场轴值](../../continuity/prediction.md) |
| S14 | [含一次场的四腿转向](branch.md)。S13 条件和一荷单盒均值上界下，$U/b_s$ 由任一同号二点 $\langle z_x z_y\rangle/g_s$ 的 $1-1/p$ 次幂控制，要求距离与 $s$ 同阶 | 无 W。S10 的双份迹、S13、[合格壳三点](../../embedding/association/harmonic-bridge.md) |
| S15 | [二荷纪录的混合场压强](record.md)。二荷历史落差有界的全部半径，可得 S10 及双剂量趋零时两种磁化一致趋零的相对估计 | 无 W。S13–14、[全部一次场纪录](../operator/uniform.md)、[分盒熵测试](../pulse/entropy.md)、[振幅](../amplitude/patch.md)及[锥稳定性](../../continuity/cone-source.md) |
| S16 | [强轴自发磁化](order.md)。任意正二次场有 $m_+(\lambda)>0$。若 $G_0(x)\gtrsim (1+\lVert x\rVert)^{-p}$，则 $m_+(\lambda)\gtrsim\lambda^{p/(4-2p)}$ 于小场。另在 W 下 $m_+(1/(s^2g_s))\gtrsim a_s$ | 无 W 的部分用[三半下界](../axis/strict.md)、[实锥](../../continuity/cone-source.md)和有限图行列式。另一个剂量下界用[正规变化](../normalization.md) |
| S17 | [振幅增序下的高阶响应](moment.md)。根处纵腿与任意固定偶数枚普通窗腿的协方差可按二枚腿的响应计费，只损任意小幂。带额外一枚二荷时另付磁化的相对对数 | W、S10、[混合一荷核](../pulse/alltime.md)、[补奇偶](../pulse/tilt.md)及[振幅格条件](../amplitude/patch.md) |
| S18 | [强轴二点远处起伏](spread.md)。若归一二荷行和有界，远盒平均的强轴协方差随半径比的负幂下降，幂次严格超过 $2\Delta$ | W、S10、S16–17、[双份内积](../erasure/maximum.md)、[盒熵](../pulse/entropy.md)及[合格壳三点](../../embedding/association/harmonic-bridge.md) |
| S19 | [自然剂量的强轴自发磁化](strong.md)。$\lambda\Gamma_s\asymp1$ 时 $m_+(\lambda)\asymp a_s$，自发磁化指数为 $\Delta/(3-D_2)$ | W、S10、S16–18。先取自由穷竭再让正一次场趋零，未假定二次场轴处压强可微 |
| S20 | [全部半径的易轴尺度](full.md)。无 W，$\lambda\Gamma_s\asymp1$ 使 $m_+(\lambda)\asymp a_s$。$h/H_s+\lambda\Gamma_s\asymp1$ 时弱轴质量 $\asymp1/s$、横核行和 $\asymp s^3g_s$、二荷 $\asymp b_s$、单位点压强 $\asymp s^{-3}$ | [全尺度单位](../operator/field.md)、S15–19 的全尺度代换、[短时下尾](../screening/collar.md)及[单路改权](../pulse/alltime.md) |
| S21 | [零场聚点内在的混合压强](bulk.md)。截断盒的归一增压误差按逆边长下降。正一次场下，两场的局部联合律及压强偏导也由同一零场律决定 | 无 W。S20、[全尺度联合场](../operator/field.md)、[外表密度](../operator/bulk.md)和[全正壳压强](../screening/wall.md) |
| S22 | [二荷磁化的取等](equal.md)。两组有序齐次混合场下若二荷磁化只差 $o(b_s)$，则全部归一偶磁矩之差趋零。若一荷也取等，奇、偶次数均可用 | 无 W。S17、S20–21、[反号降阶](../pole/lower.md)、[逐点权](../row.md)和[一轴振幅](../operator/axis.md) |
| S23 | [纯二次场轴的右导数](edge.md)。零场聚点决定正侧的归一自发磁化及局部联合律，只可能在右导数关于二次场的至多可数间断处例外。零一次场自由态给两侧等权混合。W 下所有正剂量的极限振幅均存在 | S18–22、[点单位正规变化](../pole/harmonic.md)仅用于 W 后的精确幂 |
| S24 | [间断的切向压强](tangent.md)。$q_\Phi$ 间断等价于纯二次压强不可微。间断迫使同二次剂量下存在正一次场对，使归一磁化增量 $A\to0$，归一二荷增量至少是 $A\log(1/A)$ 的固定倍 | S20–23、[反射预测](../../continuity/prediction.md)及右半面解析性。尚未排除间断 |
| S25 | [任意外角与小盒四荷](guard.md)。弱的一、二次场可填至外壁。内部局部窗有自然指数矩，在任意更小盒先平均真二荷再平方，其条件均值仍按外半径的 $b_r^2$ 计 | S20、[两端接线](../aperture/kernel.md)、[共同旋转](../wire.md)和[全正壳增压](../screening/wall.md) |
| S26 | [两表的全正角密度比](ratio.md)。同二次场下 $B\lesssim_\epsilon A^{1/2-\epsilon} D_*^{1/2+\epsilon}$，其中 $D_*$ 为一次剂量差加一盒全正角密度相对差。若轴上有间断，后者至少达到 $A\log^{2-\eta}(1/A)$ | S20–21、S24–25、[有序振幅](../amplitude/patch.md)及[补奇偶标记](../pulse/tilt.md)。尚缺相对差上界 |
| S27 | [一张壳的总变差](variation.md)。S26 的 $D_*$ 可换成壳上总变差加剂量差 $E$，上界改为 $B\lesssim\sqrt{A E}\,\log^{5\beta_0/6}(2+E/A)$，$\beta_0<3/4$ | S25–26。间断迫使总变差至少达到 $A\log^2(1/A)$ 除以一个双重对数幂，尚缺反向严格改进 |
| S28 | [伸缩不变律的直臂平衡](balance.md)。任意伸缩不变概率下 $\int\alpha=\int z$，二进割线的平均损失可和。几乎每条轨道可任意早晚选一处有正权积分精确取等的场 | 无 W。[直臂极限](../selection/contact.md)、[正反两向输运](../selection/near.md)及[固定开角估计](../secant/local.md)。含 W 时有 $\alpha=z$ |
| S29 | [一段向前运动中的多点改动](packet.md)。长词 $X^n Y^{2n}X^n$ 首段中部同时抬高任意多个小平台，按全长计的有号费用增量至多 $C\sqrt\epsilon/R$ | 无 W。[单侧积分](../screening/rail.md)、[交叉增量](../armmotion/balance.md)和[脉冲间隔](../armmotion/period.md) |
| S30 | [一份低费试验](trial.md)。把首段以后的全部运动臂放入探针，在首段选一点加给定帐篷。若 $\alpha_R=z_R$，按步长正幂达到零费 | S29、[实际运动表](../selection/pulse.md)、[运动管](../armmotion/tube.md)、[带帽对偶](../pulserow/capped.md)、[相对闭性](../pulserow/complement.md)和[内矩阵](../screening/matrix.md) |
| S31 | [物理网射线等式](ray.md)。在任一伸缩不变概率支集上，真截锥与任意正高度的管生成同一代数 | S28、S30、[真实物理群律](../armmotion/boost.md)、[物理剖面](../pulserow/profile.md)和 Ising 的通用四角模群定理。使用同一实际运动表 |
| S32 | [不变律支集的共形性](rigid.md)。在所有倍率斜率取等的轨道上，轴二点给连续严格单调量，任一正时间步取等则伸缩不动、全部磁矩共形。任一伸缩不变概率的整个支集都取等 | S31、[圆盘四角](../armmotion/end.md)、[物理角高度](../fixed/height.md)、[轴窗判据](../fixed/axis.md)、[全词判据](../fixed/word.md)、[平静轨道](../screening/gap.md)。尚未排除不同磁维数间的单向过渡 |
| S33 | [真面量子算子的有界局部代理](proxy.md)。任意原格方片上的量子收缩在给定面圈和三维整壁后用两边同一条件振幅，远端一阶配对误差保留原开孔的幂次 | [开孔真面 (1)](../twoleg/raw.md)、[真面振幅](../hitting/margin.md) |
| S34 | [原格量子奇算子的一荷首项](leg.md)。真空波函数对所有远处真角的预测有共同线性系数，$L^{1+\delta}$ 误差比一荷单位另小固定幂。也给两端任意经典高矩读数版本 | S33、[真实首荷](../aperture/principal.md)、[接线谐波](../aperture/kernel.md)，均无 W |
| S35 | [聚点的实际局部系数](coefficient.md)。正规泛函由一枚远磁窗的比值唯一确定，局域模速度可用共同系数替换。若物理整网有几何伸缩，则热磁点按精确幂变换 | S34、[原格局域实现](../comparison/tilted.md)、[真实热隙](../stress/heat.md)。伸缩应用再用[物理网伸缩](../fixed/scale.md)及[真面磁迹](../armmotion/velocity.md) |
| S36 | [单点任意进位](digit.md)。驻定形式后验在任意位置上，积分掉所碰输出后保留任意能量下界的衰减。保留该输出时可取 $d<\beta=-\log_b\kappa$ | [未读中央](../relative/lift.md)、[单点条件消去](../relative/formal.md)、[根外球面](../modulus/packet.md)、[平移商](../weakform/digit.md) |
| S37 | [驻定标记的连续位置](position.md)。任意层积分掉所碰输出后在格胞内 $C^\infty$，全读数在未读开集同样光滑，低层还可全空间 $C^{\beta-\lambda-\epsilon}$ 延拓，逐阶导数是升层标记 | S36、[空格的实际代表](../modulus/hole.md) |
| S38 | [整格窗的位移标记](wave.md)。立方及内部有限群不变的 $0<\lambda\le3$ 层在全空间有 $\mathcal S_\infty$ 值分布，作用于 $\sigma>\lambda-\beta$ 的 Hölder 窗。非零频率按 (3) 精确更新，能量三的整格积分就是正式中心代表 | S36–37、[正式整格谱](../relative/variation.md) |
| S39 | [真角穿面的条件信息密度](seam.md)。预读有限张 Lipschitz 图固定宽度邻域中的任意点表，间隙 $r$ 处有 $E\exp(c\lvert i\rvert)\le\exp(C(R/r)^2)$ | 无 W。[局部条件信息上盖](../guard/square.md)、[固定比例删边](../stress/volume.md)与[标准柱曲率 H](../column/history.md)。只要求间隙的内部完整 |
| S40 | [预读后的条件秩与真面切口](row.md)。固定比例的条件联合律有任意阶秩幂，对调条件行的 $L^1,L^p$ 后只损任意小幂。真面切口对整壁及其余全部面角的预测同真空波函数相差 $O((h/l)^{1+\eta})$ | S39、[保留第一处低秩](../twoleg/segment.md)、[再访开孔](../twoleg/raw.md)、[两侧矩阵元](../twoleg/slit.md)，首项再用 S34 |
| S41 | [半壁乘积检验](sign.md)。任意量子切口对正距联合记录的总变差平方按允许共用余面角的两端乘积检验计费。允许任意固定几何点组 | S40、[对角积分](../twoleg/slit.md)与[高斯取号](../channel/round.md) |
| S42 | [双端联合量子切口](plate.md)。每端固定 $m$ 孔和一枚联合量子收缩，中面小事件的代价至多 $C_m P(E)^{1/2}$ 加两侧 $\sum_i(r_i/l)^{4\gamma}$ 的乘积乘 $C_m$ | S41、[双端双低](../density/hole.md)、[真壁迹类](../twoleg/matrix.md) |
| S43 | [允许全部余面控制](control.md)。任一非磁热向量的模方同真空律忽略一个小孔后的亲和度至多 $C(r/s)^{4\gamma}$。同一事件可同时容许任意一片丢失 | S42、[中面稀有事件](../operator/annular.md)、[两孔坐标](../armmotion/product.md)。尚不能一次丢掉整组 |
| S44 | [两组孔的条件独立误差](ribbon.md)。薄带或均匀多孔 $X\cup Y$，两端有固定间隙 $10l$，条件互信息与重抽的平方 Hellinger 距离至多 $C\max(\lvert X\cup Y\rvert,h^2) (h/l)^\epsilon/l^2$ | S39–41、[半壁振幅](../guard/amplitude.md)、[多孔再访](../clock/strip.md)。无 W，控制极限真律零区及共同标签熵 |
| S45 | [任意多互离孔的量子联合律](spaced.md)。给定同一真实余面，间隔 $20l$ 的 $N$ 只 $h$ 孔的经典及量子总相关至多 $C N(h/l)^{2+\epsilon}$，任意纠缠收缩对各孔条件根之积的误差按平方根计 | S39–41、S44、[多孔再访](../clock/strip.md)、[纯态熵](../guard/tail.md)。无 W，单片估计允许其它孔铺满无界外部 |
| S46 | [多个局部对称的联合信息](twirl.md)。孔盘半径比 $s_i$，独立选各孔群元的 Holevo 信息至多 $C\sum_i s_i^{4\Delta_2}$。联合态变化至多此量开根。单孔任意效果有相对比较和任意幂加性尾 | 伸缩不动场。[带权矩阵](../membrane/quarter.md)、[远端低能表](../cofinal/filter.md)、[非磁荷隙](../pairball/charge.md)、[径向热迹](../copy/purity.md)。保留共同正距 |
| S47 | [小盘的测量和制备](prepare.md)。半径比 $s_i$ 的多盘与远端的联合态离全可分态至多 $C_P\sum_i s_i^P$，$P$ 任取。预定多只非平凡荷槽可乘开各自衰减 | S46、[低带右逆](../copy/frame.md)。伸缩不动场，各扩大盘互离。制备态不要求磁性 |
| S48 | [低能测量的平方费用](soft.md)。任意耦合读数的截带误差按各槽信号强度的平方和开根计。局部互离网加固定外环时，只读随机保留的扩大盘的有限磁测量号即可恢复角分割 | S46–47、[一窗加外环](../clock/fence.md)、[稀网](../operator/cantor.md)。伸缩不动场，尚有外环 |
| S49 | [同号外积的二荷与单态比较](wedge.md)。第一荷第二能量 $2(\Delta+M_1)>\Delta_2+d_\varepsilon$ | [半和差 Gram](../report/wire.md)、[同步重叠](../oddgain/neutral.md)、[两次通量](../oddgain/fixed.md)、[首单态](../oddgain/simple.md)、[全部偶层](../operator/mirror.md)。伸缩不动场 |
| S50 | [每个整数荷的严格外积界](double.md)。全部 $k\ge1$ 有 $2(L_k+M_k)> L_{2k}+d_\varepsilon$ | S49、[各荷严格凸](../surface/curvature.md)、[正腿位置导数](../oddgain/strict.md)。同一纯磁径向空间 |
| S51 | [给定稀网的大协方差门槛](posterior.md)。小片半径 $r$，内外给定协方差超过任意固定正数的概率至多 $C_{b,\delta}r^b$，任取 $b<2\Delta$。同一上界传到[连续后验原子](../clock/atomic.md)所需的固定读数 | S40、[绕行代价](../operator/escape.md)、[两道壳](../operator/twin.md)、[分段分隔](../twoleg/ramp.md)、[面角投影](../fixed/footprint.md)。任一聚点有统一 $b>1$ |
| S52 | [出框再回的二荷费用](return.md)。近端距 $l$，普通桥出半径 $R$ 的质量至多 $C g_l b_R/b_l$。S51 的阈值概率可取任意 $b<\Delta_2$，包括 $b>2\Delta$ | S51、[混合触面](../../embedding/association/probe-mirror.md)、[接线二荷](../aperture/kernel.md)、[固定场二荷率](../pairball/charge.md)。前项为原格 |
| S53 | [整块中面和内侧真角](inside.md)。只测半径 $R$ 的中面与测整面相比，半径 $s$ 内双侧全部真角的后验全变差均方至多 $C_\varepsilon(b_R/b_s)^{1-\varepsilon}$ | S40、S52、[半壳分隔](../twoleg/raw.md)。无 W，$s\ge\sqrt R$ |
| S54 | [一次换尺度的校正](drain.md)用有限枚等时线性磁窗的三角多项式消去法反射偶读数的慢分量，剩余整壁预测只付二荷比的平方和任小幂损失 | [轨道端点](../screening/gap.md)、[不动性](../pairsector/flat.md)、[法反射偶带](../operator/fold.md)、[两荷重接](../screen/pairflag.md)、[六臂传递](../screen/crossbox.md)。足够小的固定物理尺度 |
| S55 | [多层校正的真条件核](bank.md)对全部测试同时成立，变差在外部实际律下保留任意固定阶矩，系数按真实边缘有二阶小量 | S54、[真盒预测](../aperture/kernel.md)、[位置平均](../channel/power.md) |
| S56 | [旧读数的局部似然](grove.md)用最近邻有向森林计数，允许任意中心化有界函数，试读的新平面线性窗可重叠 | [真盒预测](../aperture/kernel.md)、[分片删边](../stress/volume.md)、[公平号幂矩](../fractal/buffer.md)。原格 |
| S57 | [两维平面上的间隙和计数](fleet.md)按实际二荷比选取网宽和保留概率，给 S56 所用严格余量 | [两阶增长](../aperture/kernel.md)、[互离网及周期删带](../clock/limit.md)、[分档计数](../fractal/thin.md) |
| S58 | [逐个真角表换成一枚磁窗位](exchange.md)控制有限远字母互信息，剩余分支只留真实壁的法反射轨道 | S55–57、[平方响应比较](../transmission/compare.md)。先送格距 |
| S59 | [任一磁聚点的局部等时线性迹](trace.md)给每个开片 $\mathcal J(O)=\mathcal T(O)$ 及整面线性迹分隔 | S58、[实际二荷及删带网的恢复](../clock/limit.md)、[面角投影](../fixed/footprint.md)。不要求聚点不动，未排除非磁物理荷 |
| S60 | [一张平面的标量投影](slice.md)用 $\cos(\lvert x\rvert^2)M^1+\sin(\lvert x\rvert^2)M^2$ 的分布决定任一磁聚点。允许限制在支撑维数小于二的固定有限能量测度 | S59、[物理网内在性](../cofinal/intrinsic.md)、[逐点解析延拓](../operator/plane.md)、[全尺度上幂](../fixed/continuous.md)。未要求聚点伸缩不动 |
| S61 | [远半空间的负对数尾](support.md)。紧处正权只需完整自由参考一阶有界，远端全真角即有两向一致绝对连续。投到磁空间严格正 | [壳预测尾](../screen/low.md)、[二荷平方](../screen/pairflag.md)、[真盒预测](../aperture/kernel.md)、[右半平面传递](../entropy/reverse.md)。未处理两端同时删弱的共同零集 |
| S62 | [量子插入后两盖的预测相位](clash.md)。$r\le u/8$，原律两盖判得同相，零时两孔同时作相反荷插入后相差 $\chi(V)$，误差均为 $O(e^{-c/u})$ | S40、[两盖](../armmotion/lid.md)、[单次概率](../armmotion/single.md)、[两侧相位](../hitting/label.md)、[保正实现](../fixed/bright.md)。只给零时插入 |
| S63 | [薄长方壳的预测](spreadcap.md)。S62 的指数误差可放大至 $r\le c_*\sqrt u$ | S39、S40、S62。半径不同时仍按两孔较大者计 |
| S64 | [只给本孔固定方环和一张盖](outercap.md)。第二量子端允许整个固定方框外，仍有 S63 的指数误差及[有序核](outercap.md#有序核)统一收缩 | S40、S62–63、[双盖](../armmotion/lid.md)、[有限盖分箱](../armmotion/travel.md) |
| S65 | [两道竖壁后只留一张平盖](skirt.md)。S64 的 $r$ 可固定，$0<r<1/32$，仍有 $O(e^{-c/u})$。式 (6) 给已读真角切出的任意分支上的单段分隔 | S64、[半壳精确读取](../armmotion/hemisphere.md)、[薄板](../armmotion/lid.md)、[单段 (4)](../twoleg/ramp.md)、[半层长走](../twoleg/raw.md) |
| S66 | [两枚荷同时抬高](corridor.md)。内端半径 $s\le c_*\sqrt u$ 时两端同时抬到 $u/2$，仍见 $\chi(V)$ 且相位误差 $O(e^{-c/u})$，此时两端间整条直线距所有角读数至少 $u/2$ | S39、S65、[两侧积分](../twoleg/slit.md)、[移动插入](../armmotion/travel.md)。固定支撑时可抬到 $c_*u^2$ |
| S67 | [两端固定的廊与单删律的共同读数](pocket.md)。远离插入处收缩盖距，两个固定端仍保持 S66 的冲突。若不动场有额外物理荷，则只切一内盒的对称律下，存在上下两半都能预测的零面号，半宽 $L$ 的零面框内误差至少 $c e^{-CL}$ | S65–66、[单删外部](../armmotion/outer.md)、[半侧绕行](../pulserow/detour.md)、[单侧权](../density/tail.md)。未排除这样的号 |
| S68 | [水平通道内的公共角表](splice.md)。一次挖一孔，用与孔内量子代数对易的一列等距保留方环预测 | S67、[单删外部](../armmotion/outer.md)。尚未把不同小孔的等距列合并 |

S1 至 S10 的推导没有使用标准柱曲率或固定剂量正场检验。S11 与 S12 使用了这两项由 W 推出的结论。S2 不直接涉及横向二阶矩长度，也没有把有限场上界传到全正边界。S5、S6 中的磁化指数用 $2\Delta$ 表示，避免与本页的正场参数 $q$ 混用。
