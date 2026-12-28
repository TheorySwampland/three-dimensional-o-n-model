# 三维自由 XY 的结果与依赖

**[X1462 的候选证明](uniqueness.md)给出临界自由磁场唯一性 W，待独立复核。** [同一热律的两幂矛盾](infrared/magnetic.md)给严格正缩放质量，[有限剂量中带](temperature/window.md)排除三次额外正底，于是可用 [X1304](arrival/select.md)。[主线依赖图](uniqueness.md#依赖次序)另列这三条线的先后。下面各编号保留形成时的局部条件和缺口。

**平面比较的适用范围。** X26 的固定矩形上盖完整条带率的原证撤回。X484 已由[带保护的四项切分](guard/strip.md)恢复该方向，X485 得到一致的方环上盖。X500 识别轴向两率，X502 由[切开斜矩形](comparison/tilted.md)识别任意方向的两率。X560、X592–594 已补 X245 运动表的输入。X243 的[异侧薄带](selection/same.md)式 (7) 也有链式方向问题。X372–373 已用[阶梯转矩](selection/torque.md)独立恢复 X244、X278–279 的消角和有号比较，并给角档求和。X473 又以[异侧长斜翼](selection/band.md)恢复 X243 所需的异侧平均小量。X284、X304 的更快下降及 X318 的正幂仍暂停。X305 所用加权费用未证，X427 已绕过这项。下表保留相关原尝试及条件，采用新证明时按 X372–373 的速率和上游。

固定零场最近邻铁磁模型在磁化率端点 $\beta_\chi$ 的全格自由态。不识别 $\beta_\chi$ 与磁化阈值。除注明的已有定理外，以下均为研究推导，待复核。**X1081 已得[全部磁聚点非高斯共形且角势相同](equator/global.md)，原格速度平方可积。较早的选择判据中，[X1140](renewal/rank.md) 和[镜像归纳](extended/simple.md)已排除磁三次秩一且无非磁三次正底的聚点发生穿越。其余可达秩判据见 [X1060](witness/choice.md) 及 [X1077](occupation/active.md)。[X1093 的单点条件](packing/depart.md)另从完整三次层的三四点张量给出 W。X575–577、X599–601 已有逐聚点应力、同区从属与单应力分布 Ward 式。**

**选择进展。** [X1304](arrival/select.md) 将缺口缩至每一聚点都有非磁物理荷底能恰好为三。任一聚点不具此退化时，由[真实一步的相对漂移](arrival/path.md)和[解析相对配对](transport/force.md)给 W，对称磁三次重数任意。此前 [X1159](transport/order.md) 和 [X1160](transport/patch.md) 给解析控制与二重磁中心的单点检验。[X1168–1174](transport/restrict.md) 使小连通聚点集落在光滑驻定解析图上。[X1194–1195](transport/force.md) 给形式漂移的解析替代。无非磁三次正底时，[X1207](analytic/measured.md) 在两次真实访问之间保持正配对，[X1210](analytic/whitney.md) 给任意有限阶的换基。

[X1317](activation/visible.md) 进一步把单点条件放宽到每条三次非磁正底轨道自身能生成更低的非磁荷。反复穿出要求在真实访问中由高壁值读到三次正底，并且存在[至多两处集中的高比样本](analytic/twotrace.md)。[X1312](sixshell/summation.md) 给任意物理荷下只改进一个最高矩的充分条件。

[X1391](flux/torsion.md) 排除了无穷阶物理荷。若 W 失败，反例峰上三次正底所生成的群必为有限群，阶数及其中全部底能在各聚点上一致有界。准确定标后的[实际磁漂移](closure/beta.md)与[非磁壳速度](closure/speed.md)均已读到二阶，该路线自身没有控制有限阶荷下的累积位移。X1462 排除了相应正底。

[全列选择的粗图](rigidity/README.md)记录已迁移的分工。[X1219–1220](rigidity/dissipation.md) 合用弱原函数和角势平方尾，只在速度低于到真实聚点集距离的预定幂时需要新的端点控制。这里要求没有非磁三次正底。

**驻定参照。** [X1248–1249](realization/README.md) 把通过真实聚点的收敛驻定弧实现为反射正的磁概率场。[X1257](frontier/README.md)、[X1266–1269](tag/README.md) 进一步得到同一报告的整圈分隔，连接[方盒与球面芽](analytic/openring.md)。[X1291](tag/forest.md) 将真实正试验的精度提升到增长盒，[X1295](joining/compare.md) 得强距离上盖，[X1300–1303](arrival/README.md) 给极小漂移的相对精度。

按编号前后排列有向无环图。每行的箭头从「上游」各项指向本行，只列本表所用的主要数学输入，细部见各行链接。「外加条件」写明该行结论适用的情形，条件判据本身不证明条件成立。沿用上游的证明方法时以本行所列适用范围为准。几种证明分行列出。

* $z_x=s_x^1+\mathrm i s_x^2$，$G(x)=\langle z_x\bar z_0\rangle$，$K(x)=\langle z_x^2\bar z_0^2\rangle$。$X_R,Y_R$ 依次是两核在半径 $R$ 格盒上的和，$a_R=X_R/R^3$，$b_R=\sqrt{K(Re_1)}$，$d_R=b_R/a_R$。$p_-,p_+$ 为 $\log_R X_R$ 的下、上极限。
* **W** 表示某个确定性正标量单位下有非零全格距弱极限。**S** 表示一条非高斯伸缩协变磁场子列，无接触项，复二点为 $\lvert x\rvert^{-q}$，$q=2\Delta\in(0,3)$。**C** 在 S 上要求所有磁矩满足标量共形律。两种子列条件本身都未指定格点的整个过去。
* **H** 表示[标准柱曲率界](../os/vector/twist.md)，**U** 表示[固定剂量正场检验](winding/replace.md)。按 X361–368，H 与 U 均已有不假定 W 的原格推导。下表保留旧证明各自的输入及历史反设。将 W 在别处的用途移除需要单独的论证。

## 非高斯与尺度

| 编号 | 结论与推导 | 上游 | 外加条件 |
| --- | --- | --- | --- |
| G1 | [紧性与接触分解](../os/field.md)、[四阶判别](../os/gaussian.md)、[聚类](../os/cluster.md)、[时间延拓](../os/time.md)和[分离点解析核](../ward/flux/chart.md) | 格点反射、磁矩界 | 无 |
| G2 | [已有定理](../non-gaussianity/README.md#当前结论)给同一子列上的非零非高斯场、Wightman 重构及严格四窗亏损 | [证明入口](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/3d4a9c060eb9c0616d7eec50ee7ea73653be00c3/research/xy-non-gaussian/work/ROUTE.md) | 无 |
| G3 | [反射](../os/reflection.md)与[严格上幂](../large-charge/magneticpower.md)给 $4/3\le p_-\le p_+<2$、$p_+\ge 3/2$ | [红外比较](../infrared/scale.md)、格点开迹 | 无 |
| G4 | [非高斯正频率](../non-gaussianity/selection/density.md)、[严格复返指数](../non-gaussianity/recurrence/strict.md)及[全部前缀](../non-gaussianity/recurrence/window.md)。可选同一双向复返场，两端盒指数在 $(1,2)$ | G1、G3、[首越估计](../non-gaussianity/growth/README.md) | 无 |
| G5 | [正归一化的分类](normalization.md)。任一非零弱子列极限是某个方差单位聚点的正倍数。所有这些极限仅差正常数等价于 W | G1、G2 | 无 |
| G6 | [伸缩与单层磁迹](normalization.md)。探针单位全矩收敛、非高斯重构、S、$p_-=p_+=3-2\Delta$ 和 $1/2<\Delta\le3/4$ | G3、G5 | W |
| G7 | [磁化率计环](stress/mass.md)给[奇磁词的远腿投影](stress/fusion.md)，在 C 下最低奇层恰一份内部向量 | G1、[奇词](stress/odd.md) | G4 的复返场或无接触幂核。径向结论需 C |

## 同号点裂与幂次

| 编号 | 结论与推导 | 上游 | 外加条件 |
| --- | --- | --- | --- |
| F1 | [两荷源](source.md)、[双腿点裂](endpoint/square.md)与[所有同号点裂](drift/collision.md)。未另乘放大因子的碰撞常数共用一份 Lee–Yang 乘积 | G1 | 点裂取 S |
| F2 | [交换远腿](endpoint/leg.md)使[最高荷有限](endpoint/degree.md)，得到[最高次整除](kelvin/top.md)和[强降阶](kelvin/descent.md) | G7、F1 | S |
| F3 | [互补正端](endpoint/transfer.md)、[每组抽一环](endpoint/sample.md)、[小块剂量](kelvin/dose.md)、[实色删路](endpoint/finite.md)与[开迹尾](endpoint/perturb.md)推出[只留一次](kelvin/one.md)。所有 $k\ge2$ 同号碰撞态为零 | F2 | S。无需原列历史幂界 |
| F4 | [复返远腿](drift/recurrence.md)、[两列返回半径](drift/high.md)和[复返转移](endpoint/recurrent.md)将 F3 推广至[任意倍率二不变概率](kelvin/orbit.md)几乎处处的非高斯样本 | G1、G7、F1 至 F3 的点裂及转移论证 | 无需样本伸缩协变 |
| F5 | [端点磁腿](endpoint/fusion.md)与 F3 冲突，故[严格磁维数](endpoint/strict.md) $1/2<\Delta<3/4$，分片二点局部强 $L^2$ 收敛 | G6、F3 | W |
| P1 | [两个历史最大值](drift/ratio.md)和[远标后的近标](drift/visits.md)把真二荷缺少幂降化为复返场中非零双腿碰撞，故[$d_R\lesssim R^{-\delta}$](drift/power.md)，$p_+>3/2$ | G3、G4、F4 的有限历史情形、[折叠](../large-charge/foldcharge.md) | 无 |
| P2 | [全方向三点](drift/cone.md)满足 $\langle z_x^2\bar z_u\bar z_v\rangle\lesssim (1+\min(\lvert x-u\rvert,\lvert x-v\rvert))^{-\epsilon}G(x-u)G(x-v)$ | P1 | 无 |
| P3 | [每段前缀的纪录](drift/record.md)给 $\max_{r\le R}X_r/r^{3/2}\gtrsim R^\epsilon$ 及平方泡图正幂下界。[浅层权](drift/shallow.md)另给 $G(x)\gtrsim(1+\lvert x\rvert)^{-2+\kappa}$、$p_-\ge 2p_+/(2p_+-1-\kappa)$ | G3、P1、P2 | 无 |
| P4 | [全阶 Wick 误差](kelvin/tree.md)为 $O_k(R^{-2\sigma}X_R^2/R^3)$，允许分离点和重叠体窗。每条非高斯实现列上 $X_R\gtrsim R^{3/2+\sigma}$ | G1、P2 | 无 |
| P5 | [单面](drift/image.md)及[矩形镜像](drift/box.md)计算留域普通桥和自由矩形二点的共同极限。另有[变动区域夹逼](drift/domain.md) | G1、P2 | 某固定 $\sigma>0$ 下 $R^{-\sigma}X_R^2/R^3\to0$，取分离核收敛子列 |
| P6 | [三半以上的频率](slope.md)给每一前缀极限 $E(\lambda-3/2)_+\ge e>0$，原格历史指数超过三半的纪录有正下密度。$\lambda$ 为二进盒增量的不变条件均值 | G4、P3 | 无 |
| P7 | [普通与二荷纪录互传](winding/record.md)。若 $\limsup\log_R Y_R>0$，有非高斯且二点局部强 $L^2$ 的同一实现列。另一[同列判据](slope.md)使用 $\lambda$ 的离散程度 | G1、P1 的历史比较、P6、[二荷判据](../large-charge/chargecriterion.md) | 两个充分条件任选一个。第一项已由 P36 满足 |
| P8 | 由 $p_+>3/2$ 直接得 F5 的严格上界，再用正规变化及 F3 得其余结论 | G6、F3、P1 | W |
| P9 | [弱外端偶极界](virial/dipole.md)及[停后小集](virial/adaptive.md)使[非高斯与超一次全历史](virial/record.md)在同一批二进尺度有正下密度。可同时取复返场和非高斯原格单层磁迹 | G4 的长短段、[裂腿](pole/split.md) | 无。历史指数为 $1+\eta$，未达 $3/2$ |
| P10 | [末端二荷费用](virial/charge.md)、[全历史荷比幂降](virial/slope.md)和[正密度复返](recurrent/power.md)给 P9 的正密度子集上 $R^3 K(Re_1)\gtrsim1$，故 $Y_R\gtrsim\log R$。若 P7 的同列结论失败，必有 $Y_R=R^{o(1)}$ 且 $Y_R/\log R\to\infty$ | P1、P7、P9 | 无 |
| P11 | [正场同号响应](amplitude/source.md)给邻点 $\langle z_i z_j\rangle_h\lesssim M(h)^{2+\eta}$。由[横向核削弱](amplitude/thermal.md)得 $M(h)\gtrsim h^{1/(3+\eta)}$、$\chi(\beta_\chi-t)\gtrsim t^{-1-\kappa}$，$\eta,\kappa>0$ | P2、P3、[交替环](amplitude/cycle.md) | 无，指数存在性另问 |
| P12 | [原格单层局部三次复原](virial/plane.md)在平面盒和单位下逼近磁窗，同时压低真实一步的均方变化 | G7 的两端格点估计、G3 | 无，联合非高斯实现可取 P9 |
| P13 | [实源最佳分区](kelvin/bond.md)。给定实源 $f$，逐点减半径、逐边减耦合及逐腿减幅后，二次型最大值恰为 $\max_D[G^D(f_+,f_+)+G^{D^c}(f_-,f_-)]$ | [普通桥](../non-gaussianity/interior/damping.md)、[同号 Gram](../embedding/gram.md) | 零场任意有限铁磁 XY 图 |
| P14 | [多张薄板](kelvin/barrier.md)可同时只留严格负幂比例的点而保留远窗二点。[大横截面一刀](axis/layer.md)使多质量时的留域上界严格小于分区上界 | P3、P5、P13 | $D_R=X_R^2/R^3$ 小于指定正幂，后一项另需分离核谱至少两个质量 |
| P15 | [任意删边图的共同浅层表](axis/hole.md)与[各宽度的加权分区](kelvin/weighted.md)使[整外壳](axis/mask.md)满足 $\sup_{\lvert x\rvert_\infty\ge R}G(x)\lesssim a_R R^{-\tau}\sqrt{D_R}$，$\tau>0$ | P2、P3 的浅层估计、P13 | 无 |
| P16 | [对倒数求和](growth.md)得所有 $R$ 上 $X_R\gtrsim R^{3/2+\tau}$。特别 $3/2<p_-\le p_+<2$ | P15、G3 | 无。由此 P5、P14 中的低振幅条件取足够小指数时只能在有界尺度上成立 |
| P17 | [一枚远端](axis/remote.md)给 $R^{3/2}g(R)\sqrt{Y_R}\gtrsim1$。[极大图的整行势](axis/collar.md)另给 $G(x)\gtrsim(1+\lvert x\rvert)^{-3/2}\log^{-9/2}(2+\lvert x\rvert)$ | P13、P15 的首停，$g(R)=G(Re_1)$ | 无 |
| P18 | [四窗亏损](virial/four.md)、[按距离合并](virial/join.md)、[局部三次幂](virial/critical.md)及[稀疏窗](virial/thin.md)给高斯聚点的重叠一阶正性 | G1、[一次折叠](../ising-iii/vector.md)、F1 | 同窗相对亏损 $d(R)\to0$ 且 $X_r/X_R\lesssim(r/R)^{3-\rho}$ 于 $r\le R$，$1<\rho<3/2$ |
| P19 | [同组扣除](virial/resolvent.md)及[正测度分解](virial/subtract.md)后，以[跨组系数](recurrent/cross.md)、[接触分解](recurrent/boundary.md)、[薄球壳](recurrent/star.md)和[两座小球](recurrent/chain.md)消去全部接触。于是[亏损的尺度比较](virial/spread.md)给 $\limsup d(\lfloor tR\rfloor)/d(R)\lesssim t^{3-2\rho}$，固定 $0<t<1/4$ | P18 | 同 P18。尚未排除这样的高斯序列 |
| P20 | [折叠三点](axis/red.md)、[两面拼接](axis/join.md)、[整路浅停](axis/strict.md)给某个 $\delta>0$ 下每个格点 $G(x)\gtrsim(1+\lvert x\rvert)^{-3/2+\delta}$ | P2、P13、P17 的厚环 | 无 |
| P21 | [同图近接](drift/near.md)与[固定支撑的边次数尾](drift/multiplicity.md)使独立两桥以四阶亏损以上的质量同时在所有 $\lvert v\rvert\le R^\kappa$ 位移有至少 $\kappa\log R$ 个不同交点，允许幂小误差。得到 $Y_R\gtrsim(\log R)^2$ | P9、P10 的一访与真四荷 | $Y_R=R^{o(1)}$ |
| P22 | [首次一批接触](first.md)按一条桥的时间排序，同时在所有小位移下缩到同一盒中。另见[内部时段](virial/interval.md)和[任意次的多点估计](axis/pack.md) | P20、P21、[同侧锚](../large-charge/pointmirror.md) | P21 的条件、超一次全历史。首批按时刻对计，可重复 |
| P23 | [逐轴加权点表](axis/weighted.md)、[一根轴上的三段成圈](drift/fiber.md)和[短段排除](drift/short.md)给任两相距至少 $R^\theta$ 的交点在两条桥上都隔了至少距离的 $3/2-\nu$ 次幂步 | P21 的一访、[二访](drift/triangle.md)、[管道高阶矩](drift/tube.md) | $Y_R=R^{o(1)}$，任意固定 $\theta,\nu>0$，除幂小质量 |
| P24 | [完整的历史增益](virial/long.md)、[单路删除](virial/gap.md)和[相遇的局部时段](axis/local.md)给[超对数个交点](drift/many.md)。在联合纪录上 $R^3 K(Re_1)/\log R\to\infty$，全半径 $Y_R/(\log R)^2\to\infty$ | P20、P22、P23、[两侧裂腿](virial/envelope.md)、[联合纪录](virial/slope.md) | $Y_R=R^{o(1)}$。乘积界用固定段数和超一次历史 |
| P25 | [时刻直径的稀疏叶](leaf.md)。只需对 $o(\log R)$ 个有点壳的指定表得一项幂小估计，就能排除二荷和的次幂增长 | P16、P21、P24 的长度表 | 组合选取无条件。尚缺段数增长时的统一费用 |
| P26 | [多偶极](virial/size.md)、[变动步数](virial/length.md)及[变长乘积](virial/variable.md)先给 $Y_T\ge\exp(c(\log T)^{1/3})$，再由[开缝](drift/window.md)给[平方根对数下界](drift/root.md) $Y_T\ge\exp(c\sqrt{\log T})$ | P9、P16、P24、P25、[可变阶磁响应](drift/response.md)、[三角成圈](arm/cycle.md) | 无，所有充分大半径。P25 的统一费用已付到此精度，正幂见 P36 |
| P27 | [任意时间矩形](drift/patch.md)、[局部有序交点](drift/order.md)、[近宏观平移](drift/carry.md)、[交替相遇](drift/alternating.md)。在联合纪录上，全部 $\lvert w\rvert\le R^{1-\theta}$ 的平移同时有超对数个交点的质量至少为四阶亏损减幂小量 | P21、P23、P24、[局部长度表](axis/gap.md) | $Y_R=R^{o(1)}$，任意固定 $\theta>0$ |
| P28 | [径向阶乘](virial/radial.md)、[两路位置和](virial/position.md)、[实际停留切口](virial/clock.md)消去稀疏壳条件下的排列和度数损失 | P25、P26、[实际时间](../non-gaussianity/interior/damping.md) | 接续 P26，仍有各个标记的振幅损失 |
| P29 | [固定标记密度](virial/density.md)、[有效半径](virial/effective.md)与[任意半径的变长荷表](virial/general.md)。每个增长段上负二荷数有固定上界时，去掉 P28 的合格半径限制 | P28、[四腿信号](virial/signal.md) | 按该页的径向间隔和标记数。尚未去层内限制 |
| P30 | [单圈末尺度](winding/mass.md)和[二荷白噪声](winding/white.md)。若 $R^{3/2}b(R)/\sqrt{Y_R}\to0$，真二荷用 $\sqrt{R^3Y_R}$ 定标后与所有磁场聚点独立且高斯 | [二荷闭圈](../large-charge/chargecriterion.md)、G1 | 仅需所写振幅条件，无需 W |
| P31 | [多个可选切口](virial/choice.md)。对两条独立普通桥，稀疏相遇表上各切口选择数的加权期望满足统一上界 | P29、[两路费用](virial/balance.md) | $Y_R=R^{o(1)}$ 的非高斯纪录，仍须占据下界 |
| P32 | [普通桥分离切口](drift/barrier.md)给所有半径的 $b_R\gtrsim R^{-2}\log^{-A}(2R)$ | [真点镜](../large-charge/pointmirror.md)、格点开迹 | 无 |
| P33 | [指定环带交点](axis/annulus.md)。两条独立普通桥或无限臂在 $Q_R\setminus Q_m$ 至少 $c\log(R/m)$ 个交点，例外概率至多 $C(m/R)^\eta$ | [内部标记](axis/marked.md) | $R$ 取正下密度集，起点相距至多 $m$ |
| P34 | [根闭迹中途停止](arm/free.md)给任意充分稀疏的预选二进半径表上的标记普通桥占据指数下尾 | [任意选层](arm/arbitrary.md)、[弱腿传递](arm/inherit.md) | W，指定起图完整邻域及两条弱腿初值。无需 H |
| P35 | [联合纪录下尾](arm/joint.md)在正下密度的二进尺度中允许预选任意充分稀疏子表，保留 P34 的指数下尾 | [随机留锥](drift/aperture.md)、[根内暂停](arm/pause.md)、[行和串接](arm/stitch.md) | 无 W 或 H。测量位置和起图按该文所列 |
| P36 | [任意选层的相遇费用](endpoint/cost.md)、[母尺度](arm/ledger.md)、[整团首段](endpoint/power.md)给正下密度的二进半径上 $R^3 b_R^2\ge R^\eta$，且全部充分大半径上 $Y_R\ge R^\nu$，$\eta,\nu>0$ | P35、[两档迟返](endpoint/pairing.md)、[打包](endpoint/sequence.md)、[反向配偶](virial/couple.md) | 无。故 P7 的第一项成立 |
| P37 | [长区间的增量](endpoint/increment.md)。对预选指标占比至少 $\gamma>0$ 的任意区段，相遇费用的负对数至少线性增加，允许固定加性误差 | P36 的选层与母尺度、[单侧时间](endpoint/clock.md) | 无。由费用转回壳比需左端为保留指标 |
| P38 | [固定普通桥切口的停后小集与短偶极](arm/sparse.md)。从到达时停止到标记的规范占时受所选体积分数的正幂控制，原两端允许重合 | [近距表](axis/cell.md)、[保留配偶](pressure/mass.md) | $X_l/X_R\lesssim(l/R)^{1+\alpha}$，$0<\alpha<1$。停止不读切口 |
| P39 | [任意整数荷的穿面净流](kelvin/plane.md)。源与反源可逐样本耦合，穿面平均净流的绝对值之和至多为源总变差的一半 | [双角穿缝展开](kelvin/seam.md) | 零场铁磁镜像有限图，无固定点，仅镜点之间有跨边 |

P4 约束一枚根上的盒和，P6 控制一批根的整个历史。两个正密度集合未必相交，P7 第一项由下述 P36 独立得到。

## 真二荷与二团融合

称半径 $R$ 为二荷近纪录，若某个固定 $3/2<\rho<3$ 有 $\max_{j\le R}(j/R)^\rho b_j\lesssim b_R$。$Z(f)$ 表示概率窗下的复磁场。

| 编号 | 结论与推导 | 上游 | 外加条件 |
| --- | --- | --- | --- |
| D1 | [原格裂腿](pole/split.md)与[历史比较](pole/history.md)使每个半径成为近纪录，$c r/R\le d_R/d_r\le C$。所有磁场聚点非高斯等价于比值有一致正幂上界 | G1、P7 的纪录传递、F4 | $X_r/X_R\lesssim(r/R)^{1+\eta}$ 对所有 $r\le R$，$\eta>0$ |
| D2 | [一端真二荷](pole/exponent.md)和[独立宽度的两团](exact.md)。两正腿、两负腿分别在间距 $R$、宽 $r,s$ 的正窗时，原格四点窗平均 $\asymp b_R^2/(d_r d_s)$ | [两尺度反换](endpoint/fusion.md)、[多标矩](endpoint/moment.md)、D1 的裂腿估计 | $r,s,R$ 三个二进近纪录，窗有正内盒，$64\max(r,s)\le R$ |
| D3 | [二荷指数](pole/exponent.md)存在，$K(x)=\lvert x\rvert^{-2D_2+o(1)}$，$2\Delta<D_2=2\Delta+\alpha\le3/2$。长区间上 $d_R/d_r=(r/R)^{\alpha+o(1)}$ | G6、D1、D2、[一访平方和](../embedding/association/arm-square.md) | W |
| D4 | [连续场双端](exact.md)在固定正距处，宽度 $u,v$ 独立，四点正窗平均 $\asymp(uv)^\alpha$。上界允许每腿定点 | D2、D3 | W |
| D5 | [双荷 Gram](pole/gram.md)使[单端四点首项](pole/asymptotic.md)精确存在，$\epsilon^{-\alpha} F(\epsilon A,B)\to\lvert a_1-a_2\rvert^\alpha h(B)$，不假设共形 | D3、D4 | W，另一端保持分离 |
| D6 | [各整数荷扇区的径向谱底](convex.md)由同号纯磁词决定，$L_{k+1}+L_{k-1}\ge2L_k$。若 $k\ge2$ 且 $L_k=k\Delta$，则该点没有谱原子 | G1、G7 的径向构造、F3 的点裂、[共同背景折叠](../embedding/association/harmonic-fold.md) | 无接触纯幂二点、全分离核共形，$1<q<2$。仅谱原子排除用 F3 和非高斯 |
| D7 | [两团反号上界](pole/neutral.md)及[双端强点裂](pole/strong.md)给 $\Psi=\lim_{h\to0}\lvert h\rvert^{-\alpha} Z(x)Z(x+h)$ 的反射向量与正二点 $c_2\lvert x-y\rvert^{-2D_2}$ | D3 至 D5、[六面预测](../continuity/prediction.md) | W |
| D8 | [任意多槽强插入](several.md)。$\Psi,\bar\Psi$ 与普通磁腿的分离混合核各自独立缩宽，含所有中心导数。若另有 C，则 $\Psi$ 为标量初级 | D7、[反射折叠](../embedding/association/harmonic-fold.md) | W，无需 H 或 C |
| D9 | [一条增长纪录上的二荷初级](primary.md)使 $D_*=q+\alpha$ 成为二荷最低能量本征值，$0<\alpha\le1$，$L_k\ge k\Delta+(k-1)\alpha$。若另有 W 则 $D_*=D_2$ | D2、D6、P9 的历史类型 | C，$1<q<2$，实现母尺度有超一次全历史。若只取 S 则仍有双窗幂律比较 |
| D10 | [单格真二荷](pole/harmonic.md) $z^2/b_N$ 的分离混合磁矩也沿全格距收敛，反射向量等于 $\Psi/\sqrt{c_2}$，$b_{Nt}/b_N\to t^{-D_2}$ | D7、D8、[真中介](pole/pinned.md) | W |
| D11 | [任意中间尺度同时点裂](pole/mesoscopic.md)给出真二荷在原格上的融合系数 | D10、[跨尺度比较](pole/interval.md) | W，团宽趋无穷且与宏观尺度比趋零 |
| D12 | [各自按最近距离定标的多点界](row.md)允许一荷、二荷任意碰撞 | [行和](../embedding/association/harmonic-row.md)、[六面预测](../continuity/prediction.md) | 二荷全尺度近纪录和两核固定倍率可比，W 足够 |
| D13 | [欧氏随机分布与混合全矩](integrated.md)。$D_2<3/2$ 时真二荷由普通磁场的局部平方在 $L^2$ 中给出。取等时按盒方差单位是独立复白噪声，按分离单位不紧 | D7、D10、D12 | W，尚未排除取等 |
| D14 | [高次谐波的独立白噪声](white.md)。$d$ 维坐标子格上最低绝对荷至少 $d$ 的任意局部平方可积函数，按体积平方根定标得联合白噪声，与任意体积或平面磁场聚点独立 | G1、G3、P3、D13 的最近点图计数 | 无。$d=1,2,3$ 均适用，不用 D13 的全列假设 |
| D15 | [差荷行列式](surface/determinant.md)给荷 $k$ 的次低变分能量 $M_k$ 满足 $0\le L_{k-1}+L_{k+1}-2L_k\le M_k-L_k\le1$。严格凸处必有单重标量基态 | D6、[双副本定向](../switch/identity.md) | 有限图行列式无附加条件。谱结论同 D6 的凸性，允许高斯 |
| D16 | [纯荷与混合荷的有序 Gram 比较](surface/simple.md)给每个荷的谱底投影秩至多一。非零时必为标量初级 | D6、[定向数内积](pole/gram.md) | 同 D6 的凸性。无需应力 |
| D17 | [全同四簇界](surface/congruent.md)与[相邻底层的伸缩通量](surface/atom.md)排除弱零，故所有荷的谱底均实现且相邻层磁矩非零 | D6、D16、[单应力 Ward](stress/diagonal.md) | C，$1<q<2$，$B>0$。未排除余谱从上方累积 |
| D18 | [三荷等号的消失](pole/equality.md)与[一对普通插入](pole/bridge.md)给 $\gamma_R=\sqrt{\langle z_0^3\bar z_{Re_1}^3\rangle G(Re_1)}/b_R^2\to0$。由[壳卷积下界](pole/peak.md)得 $R^3 b_R^2\to\infty$ | D9、D10、[三荷裂腿](virial/split.md) | W、C。仍容许 $D_2=3/2$ 时有慢变因子 |
| D19 | [二层伸缩通量](surface/stress-gap.md)给 $L_3>2L_2-\Delta$，二荷余谱与底层有严格正隙 | D15、D17、D18 | W、C、$B>0$ |
| D20 | [局部扭角](pole/atom.md)及[一项局部事件](pole/indicator.md)也给 D17。用[实色近对](surface/color.md)、[开迹高次尾](surface/tail.md)和[单块微扰](surface/buffer.md)得 $L_2>2\Delta$、$L_3>2L_2-\Delta$ | D6、D15、D16、[相邻层](surface/atom.md) | C，$1<q<2$，荷一至三底层实现且相邻磁转移非零。$B>0$ 或该文的流检验均足够，无需 W |
| D21 | [尺度差分](endpoint/shelf.md)与[有序的两个时刻](endpoint/gap.md)给 $L_3>2D_2-\Delta$，二荷余谱与底层有正隙 | D9、D15、D18、[三荷移带](pole/shift.md)、[柱上四荷](endpoint/weighted.md) | W、C，无需 H 或 $B>0$ |
| D22 | [全正边界与本荷二点](crown.md)。前 $j=1,2,3$ 荷的任意边界中心预测最大值在 $\sqrt{k_j(2R)}$ 与 $C\sqrt{k_j(cR)}$ 间，$k_j$ 表该荷的轴二点 | D10、[实际配对](../dimer-hit/chain.md)、[辅助方向](virial/third.md) | W、H，无需共形或三荷倍增 |
| D23 | [原格小盒的荷衰减及迭代](third.md)得 $k_3(n)\lesssim_\epsilon n^{-2L_3+\epsilon}$、$\gamma_n$ 严格幂降、$2\Delta<D_2<3/2$。D13 中只剩局部平方 | D18、D21、D22、[双切报告](smoothing/report.md) | W、C、H、[匹配环检验 (3)](stress/gate.md)。后两结论也可用 W、H 和单倍率的荷三比较 |
| D24 | [中间加正场](wall.md)以一项标量压强差替换 D23 的匹配检验 | D21、D22、[任意背景混合压强](../ising-ii/weak.md) | W、C、H、双端混合压强 (1)。横向核检验 (2) 足够 |
| D25 | [真三荷与物理流](pole/bond.md)的分离联合核、图范数实时间逼近与重构，可保留三荷在磁子空间外的成分 | D22、[整板估计](stress/sandwich.md)、[体积净流](smoothing/volume.md) | W、H，三荷平方根有指数小于四的向内比较纪录 |
| D26 | [一枚真三荷的磁径向投影](visitor.md)只含能量 $\le p$，$p<L_3$ 则全部单次插入对磁词消失 | D21、D25、[外部通量](stress/visitor.md)、[径向截断](stress/energy.md) | W、C、H、$B>0$、D25 的纪录指数 $p<4$，无需匹配环 |
| D27 | [多端分解](pole/factor.md)与[独立的欧氏场](pole/random.md)。若 D26 下 $D_2=3/2$，则必可从原格同时构造与磁场独立的非高斯一荷随机分布 | D18、D26、[壳卷积](pole/peak.md) | W、C、H、$B>0$。只得必要条件。分解本身仅需 W 及三荷不可见 |
| D28 | [热迹和能带](screen/trace.md)给 $\log\operatorname{Tr} e^{-tD}\asymp t^{-2}$。另有[固定荷计数](../../../particle-vortex-duality/work/shell/count.md)和[高荷能量](../../../particle-vortex-duality/work/shell/spectrum.md) $L_k\asymp k^{3/2}$ | D6、[真实局部单位荷](../../../particle-vortex-duality/work/shell/local.md) | 共形子列 $1<q<2$。热迹上界和能量下界需该列向内正比例好柱条件 (P)，另两个方向无需柱条件 |
| D29 | [两种流的短边角项](surface/curvature.md)使所有荷 $k\ge1$ 都有 $0<L_{k+1}+L_{k-1}-2L_k\le1$，且该差给本荷余谱间距下界 | D15 至 D17、D20 的实色近对、[内部流](pole/current.md) | C，$1<q<2$，$B B_J>0$。可用 $B>0$ 与 H 经[原格单流](../../../particle-vortex-duality/work/radial/weak.md)得到 |
| D30 | [同号托勒密不等式](surface/ptolemy.md)与[短边第一角模](surface/single.md)以应力信号单独给 D29 的全部谱结论 | D15 至 D17、D29 的微分式 | C，$1<q<2$，$B>0$。无需 $B_J$、H、W |
| D31 | [正场穿越](pole/crossing.md)、[簇的覆盖](pole/cover.md)及[真实横向质量](pole/field.md)。若 $\liminf_R R m_T(1/(R^3\sqrt{G(Re_1)}))>0$，则排除 D27 的端点 | D26、D27、[横向轴质量](../lee/slit.md) | W、C、H、$B>0$，所写临界小场质量下界尚缺 |
| D32 | [临界小场的部分频率](pole/density.md)。$y=D_2$，$h=\Delta$，若 D31 中 $Rm_T$ 在二进上密度超过 $(y-h-1/2)/(L_3-y-1/2)$ 的位置有正下界，得 $y<3/2$。下密度版本还给 $\gamma_R$ 严格幂降 | D26、D27、D31 | W、C、H、$B>0$，该频率尚缺 |
| D33 | [正场混合正弦](sine.md)的同一质量与[一条普通桥两端的长尾](bridge-tail.md)。若三荷不可见，两侧近区二荷余图读数各自一阶趋零，同时在任意大阈值上仍有正乘积平均 | D27 的分解、[横向实色路](../lee/screen.md) | 正弦比较只需有限铁磁图、非负同向场。长尾需 W 及 D27 的不可见列 |
| D34 | [远区磁矩](passive.md)与[近路贴靠](smoothing/shadow.md)。在 D33 的五路配对下，删完整组路后固定分离的普通磁词不受影响，近路若进入中段只能贴近直通路 | D33、[真空中的配对](../dimer-hit/chain.md) | D33 另加 C，贴靠另需 H。先送格距再缩近区，尚未排除稀有直通路 |
| D35 | [可见荷的外部变分](erased.md)。任意固定 $k$，用一枚真 $k$ 荷对远处 $k$ 条分离负磁腿的配对作单位，剩余振幅律给外部磁窗的 $k$ 次导数表示 | [普通开迹](../non-gaussianity/traceaxis/active.md)、[远腿比较](pole/signal.md) | 有限图表示无附加条件，极限估计用 W |
| D36 | [一个净荷一的壳测试](blind.md)即得 D23 的三荷上幂与二荷严格端点 | D21、D26、[四臂尾](screen/low.md) | W、C、H、$B>0$，该项测试未证 |
| D37 | [任意子表的占据下尾](arm/arbitrary.md)与[独立桥同步](endpoint/packet.md)给 $2\Delta<D_2<3/2$，D13 仅剩局部平方 | D26、D27、[首个共同尺度](endpoint/synchronize.md) | W、C、H、$B>0$，不需另加匹配或压力条件 |
| D38 | [双副本的中性严格隙](pole/gap.md)与[一荷次能](pole/excited.md)。荷零内部反射偶去真空谱底严格大于 $D_2$，$M_1>D_2-\Delta$ | D10、D15、[中性下界](endpoint/parity.md)、[单流](pole/current.md) | W、C、H、$B_J>0$ |
| D39 | [一次正场](surface/warm.md)给 H。[多座硬盒](winding/crown.md)及[移动同号团](winding/group.md)给任意固定荷的全正壳幅度、真反射范数与分离磁腿等价 | [同号硬端替换](winding/replace.md)、[模板传递](winding/template.md) | H 的推导只需文章的整格正场小门槛。全部荷比较用 W 和自由环正场压强检验 |
| D40 | [真格点谐波](harmonic.md)。所有固定整数荷 $u_k(n)=\sqrt{E[z_0^k\bar z_{ne_1}^k]}$ 正规变化于 $-L_k$，单位谐波全部联合分离核及差商全列收敛到同一磁径向空间中的单重底层初级，且 $D_2<3/2$ | D16、D20、D21、D39、[真端降能](surface/descent.md)、[有限带](stress/volume.md) | W、C、H、[单盒磁分箱恢复 (P)](entropy/grid.md)。另有[只取单端磁投影](surface/all.md)的证明，以 $B>0$ 和[整格正场](wall.md)代替 H 与 (P) |
| D41 | [两硬壳的传递](wire.md)及[一维近似](fused.md)。每个非零荷的任意有界 $Q_r$ 读数有唯一的中心谐波系数，尺度 $n$ 的相对预测余量有任意小于本荷底隙的正幂降 | D40、[小接线](smoothing/pin.md)、[壳预测尾](screen/low.md) | W、C、H、单盒 (P) |
| D42 | [真角律的全变差展开](record.md)。各固定非零荷在多盒上按中心核乘局部系数测度分解。两盒的完整律去独立项后以一荷及其共轭为首项，其余有统一相对幂降 | D41、[中性底界](endpoint/parity.md)、[任意低次插入](stress/polar.md)、[六面传递](screen/crossbox.md) | 同 D41。盒半径可各自变化 |
| D43 | [标记相遇](endpoint/coincidence.md)。仅 W 即得 $1<2\Delta<D_2<3/2$。D13 只余局部平方，二点碰撞带可取任意小于 $3-2D_2$ 的正幂降 | D10、P34、[首达前占据](endpoint/arrival.md)、[相遇集打包](endpoint/packing.md)、[首段内的相遇团](endpoint/chronology.md)、[配偶标记](virial/couple.md) | W。无需 C、H、$B>0$ 或匹配检验 |
| D44 | [同列联合重构](companion.md)。正下密度二进纪录同时给非高斯磁场、真二荷与每个固定半周偶局部读数的欧氏联合聚点、全矩及共同 Wightman 重构。磁二点局部强 $L^2$ 收敛，可取双向复返 | G1、P7、P36、D14、[局部指数矩](channel/double.md) | 无。普通、二荷盒和的同列向内幂为 $(3+\epsilon)/2,\epsilon$ |
| D45 | [中介比较](drift/mediator.md)与[局部二次恢复](drift/visible.md)给[同一磁场律上的唯一性](drift/intrinsic.md)。两份相同磁场律共用一组局部二次读数恢复真二荷 | D2、D44 的紧性、P7 的双向传递 | 两列都满足 $a_l/a_R+b_l/b_R\lesssim(R/l)^p$，$1<p<3/2$，两场按轴定标。无需复返。没有判定磁场律唯一 |
| D46 | [不需流的中性偶严格隙](pole/anisotropy.md)、[荷一第二能级](pole/translation.md) | D6、D10、D16、D38 的双副本比较、D43 | W、C，磁径向有界能带有限维 |
| D47 | [两端中性角](thermal.md)。任意两枚固定半径、单位有界的内部 $O(2)$ 不变读数，平移到距离 $n$ 的协方差一致为 $o(b_n^2)$，体积和的方差为 $o(n^3Y_n)$ | D43、D44 的局部矩界、D46、[固定词定标](pole/fixed.md)、[半周商](channel/quadrupole.md) | 同 D46。不使用磁恢复或应力，尚无严格幂增益 |
| D48 | [偶部与反交换转移](pole/rates.md)给[荷一严格余项](pole/angle.md)。每色奇磁词去掉一腿后衰减指数严格高于 $D_2-\Delta$ | D43、D15 的行列式、[可见磁混合](entropy/density.md) | W 及好柱尺度正上密度。无需 C |

D3 单独尚允许次幂漂移与 $D_2=3/2$。D43 进一步排除后一等号。D4 的双边常数经 D5、D7 提升为唯一的融合系数，D10 将其与单格真二荷的放大极限识别。

## 从格点取条件共形子列

以下 C1 至 C4 不以磁场已经伸缩协变为起点。不同阶的格距抽样须按各判据的量词选取。

| 编号 | 结论与推导 | 上游 | 外加条件 |
| --- | --- | --- | --- |
| C1 | [有号平均反演](average.md)。每一 $4m$ 阶前缀平均核反演协变可恢复组成场至 $2m$ 阶的协变。由[前缀选择](prefix.md)可取同一非高斯 C，$1/2<\Delta<3/4$ | G1、G4、F3、[端点频率](endpoint/frequency.md) | 对无界多个 $m$ 有平均反演式 (2)，各阶可选不同前缀和候选维数 |
| C2 | [指定候选维数](slope.md#与有号反演合用)还能保留原格二点局部强 $L^2$ 和每个 $\sigma<3-2\Delta$ 的历史上界 | C1、P6 | C1 中指定 $d_N=(3-\log_{2^N}X_{2^N})/2$ |
| C3 | [单枚切向频率](surface/recurrent.md)逐阶恢复伸缩及特殊共形微分式。另可用[角帽与平面迹范数](virial/lattice.md) | G1、G4 | 复返列上的单频小量，或角帽迹范数界 |
| C4 | [远方副本均值](recurrent/mean.md)逐阶恢复伸缩律。[一枚轴窗的实投影](modular/causal.md)可从轴二点平均及原倍率高阶读数推至共形 | G1、G4 | 相应几何导数下界或实投影检验 |
| C5 | [嵌套预测](prediction.md)加[分数次生成](fractional.md)。对球内外真磁记录间的预测算子取[绝对值内积](coboundary/polar.md)，任一固定外小球上伸缩导数的反对称部分有界等价于 C | G1 | S，$1<q<2$。尚待证明有界 |
| C6 | [同步有限层](layer.md)和[短步阈值](virial/threshold.md)给 C5 的分层检验。另有只用至多 $2m$ 阶正向磁矩的[半正定矩阵判据](surface/matrix.md) | G1、C5 的预测构造 | S，$1<q<2$。需层交换小量或矩阵可行性 |
| C7 | [一枚磁腿双向预测取等](surface/schur.md)给六点及以下共形与[任意阶的单腿 Laurent 展开](surface/orbit.md)。另加[平面预测误差零](surface/plane.md)即得所有阶 | C5 的极分解 | S，$1<q<2$。仅需单轴上有内聚点的半径集检验双向预测 |
| C8 | 单腿展开传至[实时间管域](mirror/tube.md)、[类空内腿](mirror/spacelike.md)和[逐质量联合延拓](mirror/shell.md)。[类空增长](mirror/growth.md)或[模谱正尾](mirror/hardy.md)可补足共形 | G1、C7 的展开 | S，$1<q<2$。单腿展开及所列附加界之一 |
| C9 | [复环带](mirror/annulus.md)使 C7 的单腿展开本身足以推出 C。另一前件只要求双锥内两两类空磁词的一次投影仍属该双锥实一次空间 | G1、C7 的展开、C8 的管域 | 展开版需 S，投影版只需相应无接触二点。均取 $1<q<2$ |
| C10 | [有限射线交替和](surface/gap.md)取半径 $2$ 至 $4$，平面反射自动给指数底数 $\le1/3$，逐阶逐表严格改进即可推出 C | G1、C9 | S，$1<q<2$。严格改进未证 |
| C11 | [对数尺度高斯平均的单腿延拓](mirror/logarithm.md)直接从复返场给全阶共形，得以逐阶选择平均 | G4、C9 | 二点的平均远端归一极限为正，每阶在正测度实内点表上有指定跨零延拓 |
| C12 | [一张平衡荷表](mirror/charge.md)的对数尺度平均单外腿展开恢复该阶及以下的共形律，包括纯幂二点 | G4、C11 | 只用该阶正测度点表上的同一双向展开 |
| C13 | [至多三腿的径向空间](mirror/six.md)和[近等时延拓](mirror/slab.md)由六点以内共形及应力信号推出全阶共形 | G1、G7、[面对角模板](stress/diagonal.md) | 二、四、六点共形，$1<q<2$，四腿自旋二系数 $B>0$ |
| C14 | [四点局部向量](mirror/four.md)、[转动](mirror/rotation.md)、[各向同性](mirror/isotropic.md)、[散度](mirror/gradient.md)及[标量余项](mirror/scalar.md)删去 C13 的六点要求 | G7、C13 的延拓 | 只需无接触纯幂二点、四点共形，$1<q<2$，$B>0$ |
| C15 | [伸缩遍历律的平均四点](ergodic.md)使整份概率集中于一条非高斯共形磁场律，实际格点可实现 | G1、G7、C1 的双团论证、C14 | 倍率二遍历，平均四点反演协变，$1<q<2$，平均核 $B>0$ |
| C16 | [相邻差商同号计数](surface/count.md)可压成[一次抽取的非负外场](surface/source.md)下两枚原格自旋的检验，几乎处处零一二分 | G4、[相位传播](surface/propagation.md)、C9 | 振幅同时返回的典型样本。需同号比例的正下界 |
| C17 | [截断镜奇读数](concentration/clamp.md)使非共形报告的双向相对熵至少为 $c/r$。[分层实标记](concentration/detect.md)用一项相邻尺度风险的小量给共形 | G1、[有界谱](packing.md)、[信息迭代](concentration/fisher.md) | S，$1<q<2$。需一向熵 $o(1/r)$ 或指定风险消失，无需 H |
| C18 | [真实报告的重合](concentration/power.md)在非共形时至多 $2\exp(-c r^{-\alpha})$，某个 $\alpha>1/2$。另有[每格一个镜奇噪声位](concentration/letter.md)的定性判据 | C17 的读数、[镜奇谱](packing.md) | S，$1<q<2$。前者给必要后果，后者仍需指定的一次风险小量 |
| C19 | [乘积核与逐份纯幂](coboundary/hankel.md)、[近正四面体换边](coboundary/tetrahedron.md)。只验平均实分量 $1221$ 四点一次指定方向比较，无需绑定位形的场强或候选指数 | G4、G7、C15 | 一份非高斯倍率二遍历律，$1<p<2$，近正四面体比较及 $B>0$ |
| C20 | [逐份通量投影](mixture.md)允许非遍历。存在 $b\ge0$、$\int b=1$，几乎所有 $b>0$ 的样本共形且 $B_P=b(P)B$ | C14、C15 的直积分、D15 的行列式 | 倍率二不变、共同纯幂 $1<q<2$、平均四点共形且 $B>0$。另需平均荷二隙及剪切各有界能带有限种能量 |
| C21 | [两枚通量腿之差](coboundary/wick.md)、[同号热夹](coboundary/twin.md)及[固定球面伸缩通量](coboundary/vanish.md)消去正交余量。C20 的结论不再需要两项谱条件 | C14、C20 的带权 Ward、[同号点裂](kelvin/orbit.md) | 倍率二不变、共同无接触纯幂 $1<q<2$、平均四点共形且 $B>0$ |
| C22 | [仅两项平均四点检验](coboundary/filter.md)给正概率的原格非高斯共形场，$1<q<2$ 且各有非零应力。无需先选指数、排除接触或假定遍历 | C19 的换边、C21、[双腿能量投影](mirror/six.md) | 同一倍率二不变律。近正四面体的 $1221$ 一向换边和三个相邻二进倍率的剪切组合 (1) 为正 |
| C23 | [一枚反演奇腿](coboundary/parity.md)消掉全部反演缺损，给[两层正耦合的一阶响应](coboundary/coupling.md) $V_{bb}$ 判据 | G1、G4、[分离紧片](average.md) | 单一格距聚点上的一奇其余偶矩为零。非高斯严格复返列可只验该响应的最小值下极限为零 |
| C24 | [正二次型的稀疏行配分与倒序相对熵](arrow.md)。一张二进前缀每行随机一对窗、回答一位即可选出非高斯共形子列 | G1、P9、[两图二点差](../non-gaussianity/newton/duhamel.md) | 含窗号的表相对于倒序反演表有次线性的加性变分值 (3)。整表相对熵次线性足够 |
| C25 | [一枚反演奇窗乘总磁化的符号](coboundary/imbalance.md)。反演不变小球中，正双窗的首绝对矩相对响应在同一前缀平均下极限非负，给经验支撑上逐份全阶共形及非高斯共形子列，$1/2<d<3/4$ | G1、G4、C23 的一奇腿、[绝对矩](coboundary/absolute.md) | 取候选维数 $0<d<3/2$。可限制到[真磁标记的小扰动](coboundary/germ.md)，仍缺该不等式 |
| C26 | [一参数的一位报告](coboundary/binary.md)。实际同份自旋样本的两窗翻号概率，按 (3) 的前缀条件即给非高斯共形子列 | C25 的逐份识别、[翻号](coboundary/bit.md) | 候选维数允许随前缀取定，概率条件待证 |

## 全格距与其他正单位

| 编号 | 结论与推导 | 上游 | 外加条件 |
| --- | --- | --- | --- |
| U1 | [直接首根判据](pole/direct.md)。W 等价于每对非负紧支光滑荷源的首个负根的负倒数有全格距极限 | G1、G2、G5、F1 的两荷源 | 无。尚未证明首根收敛 |
| U2 | [首根反演](pole/inversion.md)等价于 C，可限于[远离极点的一只球](pole/ball.md)。联用 U1 得[唯一共形极限和全部竞争单位分类](transfer.md) | G5、G6、U1 | 反演判据在 S 下。全列结论需首根收敛及反演比较 |
| U3 | [有限首参数](finite.md)、[固定两色区域](pole/binary.md)、[单一剖面](pole/profile.md)和[有限分离点标记](kelvin/marked.md)缩小测试族。另一[近零非实根计数](zeros.md)允许多格距合测 | G1、G5、F1、U1、U2 的首根识别 | 各自要求表中指定的跨格距比较或根计数 |
| U4 | [真整层预测](axis/plane.md)中 $2nP_n$ 有极限等价于二点正规变化和纯幂分离核。可用[单对实窗](axis/single.md)或[无权正和](axis/trace.md)检验。[对数下界](axis/lower.md)已得，系数未闭合 | G1、G3、P1 | 二点判据不蕴含高阶唯一性 |
| U5 | [任意秩等式场可数性](isolation/countable.md)结合聚点连通性给 W | G5、[有噪格胞](exit/noisy.md)、[三维共振](isolation/resonance.md) | 所有聚点共形、有限谱带有限维、短表余量与维数三三点检测 |
| U6 | [字典序首行下界](isolation/line.md)排除[整球单侧超快预测尾](exit/self.md)作为 U5 的输入。双侧及内点问题未决 | G7 | C，$1<q<2$ |
| U7 | [半径几何平均的对合](coboundary/radius.md)和[仅取一条普通边作分母](coboundary/bare.md)。同一 $2m$ 阶在两格距间的单侧通过率严格超过一半，给出全列至本阶收敛并共形 | G1、G5、G7、P8 | 公式 (1) 的双格距极限条件。无界多阶时等价于全列非高斯共形及竞争单位分类 |
| U8 | [固定径向窗](coboundary/sphere.md)与[一次两层响应 (4)](coboundary/coupling.md)，分别给无界多阶及一次方向导数的全列共形充要判据 | G5、C23、U7 的配对识别 | 各文所列的角帽比较或正耦合响应 |
| U9 | [任意倍增表的倒序](arrow.md#判据)。逐行加法的熵变分值为 $o(N)$ 等价于全列共形及任意正单位分类 | G5、C24、U2 的全列分类 | 对全部倍增半径表，参数由一对方差自选 |
| U10 | [固定主窗加小增量](pole/bounded.md)的首参数识别另有[单侧同号平方](affine.md)证明。只要一份聚点的平方零值，在一个窗处首根就须单重，能传给任意另一份聚点 | G1、G4、F4、U1 的二点恢复 | W 的等价判据，不假定首根简单或伸缩 |
| U11 | [小球里的绝对磁化](coboundary/zonoid.md)。实双窗首绝对矩与同球固定窗的比值逐窗收敛等价于 W | G1、G5、[正源的第一绝对矩](coboundary/absolute.md) | 双窗各分量均非负，合起来非零 |
| U12 | [一元根图](splice.md)在固定主窗小正增量上得到 U10 的可见首根，不需预先的单侧平方 | G4、U1 的二点恢复、[无穷远响应](pole/deficit.md) | 与 U10 同一判据 |
| U13 | [解析曲线上的翻号概率](coboundary/binary.md)的两格距版本及[单轴配对的一次导数](locality/signal.md)分别等价于全列共形及正单位分类 | G5、U2、[磁窗识别](coboundary/bit.md) | 前者用候选维数，后者不预设维数 |

## 原格转移和热迹

| 编号 | 结论与推导 | 上游 | 外加条件 |
| --- | --- | --- | --- |
| L1 | [斜转移](modular/tilt.md)、[轴向锐界](modular/sharp.md)给[完整低能谱锥](modular/vector.md)及[面对角时间版](modular/diagonal.md)。全反射空间上充分低能满足 $\lVert p\rVert\le(1+\eta)E$ | 格点反射正性 | 任意 $\eta>0$，不需标度场 |
| L2 | [磁楔任意酉的原格半面强实现](action/half.md)，速度常数一。可用自由盒的一份面 | G1、[实磁代数](modular/local.md) | 连续二点双端幂上界，含 G4 复返场和 $1<q<2$ 的 S |
| L3 | [完整低能带的偶磁夹心](recurrent/pair.md)有额外幂降。[两远腿四点和](recurrent/collision.md)在同一非高斯复返样本上给团径与间距之比趋零时的小量 | P2、L1、F4 | 第二项需相应同列复返条件 |
| L4 | [单侧磁窗带界](charge/band.md)及[反向缝小能隙](charge/finite.md)。若柱曲率有无界纪录 $T$，在规定磁源上至少 $cT$ 次奇偶等权发生在 $Rm_1\lesssim T^{-1/10}$ | G1、[斜率](charge/slope.md)、[定角越过](charge/fixed.md) | 反设的必要后果，未排除无界纪录 |
| L5 | [对数荷尾](charge/sparse.md)检验二进平均柱曲率，导向[条带热迹](charge/strip.md)及[角域熵](entropy/mean.md)。另见[周期双消边](winding/read.md) | [柱角矩](charge/mean.md)、有限图反射 | 需相应荷尾或平均界 |
| L6 | [横向核性](action/rank.md)。整板转移在能量精度 $L$ 上可由 $\exp(C L^{(2+\gamma)/(3+\gamma)})$ 个坐标控制 | [整板拼接](action/width.md)、[平面核](energy/plane.md) | 选定尺度 $n$ 上 $\max_{m\le n}(m/n)^\gamma\Pi_m$ 有界，$m$ 二进，$\Pi_m=\log Z(m,m,m)-p m^3$ 为周期压强余项 |
| L7 | [实色正交比较](arm/orthogonal.md)和[正场刚度](intersect/stiff.md)给 $\rho(h)\lesssim h^a$、$\mathcal T_R\lesssim R^{1-\delta}$，$a,\delta>0$ | G3、[刚度](../lee/stiffness.md) | 无。仍弱于 H |
| L8 | [四孔反射](equality/four.md)、[开口时间段](action/defect.md)、[量子八点图](modular/quantum.md)给真平面上小方窗对整个补因子及辅助空间的[单位传播速度](action/unit.md)。低能双投影与高斯时间平均后，锥外交换子范数指数小 | L7、[内积界](modular/array.md)、[同层取样](modular/touch.md) | 无 |
| L9 | [正则算子强实现](action/compact.md)、[磁矢量的经典面制备](action/source.md)、[紧矩形的全部类空方向](equality/box.md)和[内外对偶](modular/duality.md) | L1、L2、L8 | 真面制备无附加条件，磁代数实现按 L2 的条件 |
| L10 | [共同局部时间生成元](energy/generator.md)。闭对称 $T_r$ 受 $(1+rH)^4/r$ 控制，产生内双锥磁代数的物理时间导数，与外面因子对易 | L6、L8、L9、[正时间核分解](energy/warm.md) | 带权压强条件的磁复返列。未得可加密度 |
| L11 | [任意空间权的单侧磁矩](charge/riesz.md)给 $\lVert M_f^k\Pi_E\rVert^{2/k}\lesssim k A_f+E D_f$，$A_f,D_f$ 分别为仅在本层和沿时间求和的绝对二点型 | G3、L4 的投影 | 任意有限自由横截面 |
| L12 | [内外联合矩阵的核分解](action/uniform.md)、[任意严嵌套矩形](action/direct.md)、[自伴局部酉群](energy/flow.md)和[两份正能量](energy/split.md)。$RH$ 加常数可在每个固定物理能带上一致写成内外两项加趋零误差，控制全部输出 | L6、L8 至 L10、[联合交换子](intersect/rectangle.md) | 带权压强条件。正能量二分不要求磁场极限 |
| L13 | [整面差荷行列式](surface/exterior.md)和[含辅助空间的投影](surface/contraction.md)。偶词去均值及奇词去远腿的转移范数分别有 $O(b_R/b_M)$、$O(\sqrt{a_R/a_M}\,d_R/d_M)$ 界，给[复返场高阶差商改进](surface/power.md) | P10、G7、D15 的翻转法、L3 | 无需 W，选正密度母尺度 $R$ 和二荷近纪录 $M$ |
| L14 | [一份真实局部酉群](modular/flow.md)同时逼近全部内算子的短时演化，固定原始低能带内误差 $e^{-cR^\sigma}$，允许任意参考系统。见[联合位移](modular/jointflow.md)、[分离矩形](intersect/separate.md) | L8、[矩形二分](modular/partial.md) | 无需压强余项有界。输出未要求在固定物理带上 |
| L15 | [两份真正局部的正能量](modular/clip.md)。$0\le T_R,S_R\le CR$，其和在固定原始带上逼近 $RH+bp_R$，控制全部输出 | L14 的二分、[正序估计](modular/order.md) | 保留压强代价 $p_R$。不预设一致有界 |
| L16 | [局部升能空间](energy/raising.md)及[升高的能量窗](energy/bandwidth.md)给各开集的正能量，谱函数可由原格实现 | L15、[全量子报告](action/direct.md) | $RH/R^\kappa$，$1-\delta_0<\kappa<1$。尚非固定物理尺度 |
| L17 | [逐边熵公式](action/edge.md)和[面积律](action/area.md)。任意原始低能带内，坐标多边形熵等于各边窄带互信息之半的和加 $O(R^{1-\kappa})$，有界参考也允许 | [窄隙互信息](action/narrow.md) | 无需压强上界，边按固定网格分段 |
| L18 | [两层酉的重叠](action/fidelity.md)、[低能等距](modular/relay.md)及[四维参考的正测试](intersect/readback.md) | L17、[带内归一](modular/normalize.md) | 前项为熵不等式。将整补区并入同一低能交织仍缺滤波后的正测试 |
| L19 | [逐荷的板插入](charge/harmonic.md)、[中性偶部](charge/neutral.md)、[两色奇部](charge/chiral.md)给固定物理能带内任意单位向量的半径 $r$ 小窗角分布到真空的总变差 $\lesssim (r/R)^\sigma$，$\sigma>1/2$。半周不变读数指数加倍 | [真实振幅](entropy/tube.md)与[异色同时伸展](entropy/cross.md) | H，仅中央真角层。同荷奇偶性的向量也有加倍界 |
| L20 | [切口圆柱的中线](kelvin/cylinder.md)。全空间联合谱有 $\cosh E+\cos p_x\ge4\sqrt{1+\sin^2(p_y/2)}-2$ 及其换轴式，故 $\lvert p\rvert\le E(1+CE^2)$ 于 $E\le1$ | [粗谱锥](../ward/flux/cone.md)、[斜镜](modular/tilt.md) | 平移混合的零场最近邻各向同性全格自由态，含 XY 与 Ising |
| L21 | [原格量子边缘](modular/contig.md)。分离有界矩形中真空联合态与边缘乘积双向一致绝对连续，可作联合量子测量 | L12、[局部真空](modular/reset.md) | 带权压强界 |
| L22 | [复转角](kelvin/radial.md)及[横向动量宽度](kelvin/aperture.md)使 $G(x)-g(\lvert x\rvert)$ 为 $O_\epsilon(\lvert x\rvert^{-3+\epsilon})$，任意固定阶格点差分再降同阶。另有[整层 Yukawa 叠加](kelvin/yukawa.md)和[逆核分解](kelvin/inverse.md)，逆核余项三阶矩绝对可和且逐层零和 | L20、[能量矩](../ward/flux/cone.md) | 无。磁单点旋转界同样适用 Ising |
| L23 | [真流二点](kelvin/transverse.md)、[低频正谱](kelvin/flux.md)、[任意三角形](kelvin/triangle.md)。真角流配两磁腿的全方向旋转误差 $O(R^{-7/2-\delta})$，$R$ 为最小边，固定阶差分再降同阶 | L20、L22 的复转角、[中间算子](kelvin/middle.md) | 无。未得两流的四次幂上界 |
| L24 | [内外两组能量动量](energy/constant.md)在全部低能输入上以伸缩指数精度拼回格点生成元。由[矩形环](energy/ring.md)给[移动的积分 Ward](energy/ward.md)和磁平移 | L14、L15、[真实磁酉](energy/radius.md) | 内外能量保留带权压强余项。积分式取 G4 的非高斯复返磁极限，不需共形或一致热迹 |
| L25 | [高频磁包](surface/ballistic.md)与[光锥边缘](surface/half-wave.md)。在固定能动量差轮廓下，局部能量动量在单磁腿空间按半波传播读出，误差控制全部输出 | L24、[物理带](energy/bandwidth.md) | H 及幂律磁二点和相应局域磁代数，先送格距再升频，尚未给低能局部应力 |
| L26 | [全部四磁点](kelvin/magnetic.md)固定分离比下的格点正交旋转误差 $O(R^{-7/2-\delta})$，任意阶位置导数再降同阶 | G3、L20、[复角换序](kelvin/splice.md)、[多端](kelvin/fan.md) | 无。取快速下降实插值 |
| L27 | [带形截断](kelvin/line.md)与[八阶磁旋转](kelvin/eight.md)给固定形状四、六、八点按盒单位的相对旋转误差 $O(R^{-1-\delta})$、$O(R^{-1/2-\delta})$、$O(R^{-\delta})$ | L26、[低能谱锥](modular/vector.md) | 无。相对量用 $a_R^{k/2}$ 作分母 |
| L28 | [单层旋转的能量律](mirror/jumps.md)。真层上的光滑转角在固定低能带内有同一格步能量律，时间间隔可至格步数的小正幂 | G3、[水平相位](mirror/wafer.md)、[能量律](mirror/levy.md) | 无 |

## 从删边到应力和 Ward 恒等式

本节 **J** 指[齐次 Poisson 真报告的匹配单环检验](separated/palm.md)。**B** 指[面对角模板](stress/diagonal.md)的四磁腿自旋二读数。

| 编号 | 结论与推导 | 上游 | 外加条件 |
| --- | --- | --- | --- |
| T1 | [小洞删边](stress/hole.md)和[接线严格幂](smoothing/pin.md)给 $T(Q_s,\partial Q_R)\lesssim(s/R)^{1/2+\epsilon}$。[两片比较](smoothing/pair.md)给[内域互相一致绝对连续](smoothing/box.md) | [扭转](../os/vector/twist.md)、[删边](../ising-ii/annulus/twist.md) | H |
| T2 | [原格外幂](smoothing/visible.md)给[真场的离散伸缩展开](separated/spectrum.md)。[偶通道](separated/even.md)扣掉常数后严格高于 $q$ | G7、F3、[双线性展开](smoothing/hankel.md) | S，$1<q<2$，H。固定磁词的偶部 $o(s^q)$ 无需 H |
| T3 | [局部速度响应](separated/response.md)抽取[非零带迹应力](separated/tensor.md)，对称、分离守恒、有平移 Ward 归一。可换为[每格四值报告](separated/symbol.md) | T2、[单根展开](separated/palm.md) | S，$1<q<2$，H 及 J 或对应四值检验 |
| T4 | [多槽分离核](stress/trace.md)、[重叠磁窗的单应力 Ward 等式](stress/affine.md)、[可见三阶系数中的唯一性](separated/unique.md)及[严格正自旋二信号](separated/curl.md) | T3 | T3 的前提 |
| T5 | 共形缺损是[迹的一阶矩](separated/moment.md)。全磁共形等价于[镜像纯迹二点系数](stress/scalar.md) $A=0$ | T3、T4 | T3 的前提。零值未证 |
| T6 | [稀疏报告](separated/critical.md)只验特殊共形得分的根梯度或[一位符号的条件得分](separated/bit.md)即得共形 | T2 | S，$1<q<2$，H，根平均差 $O(M^{-\rho})$，$\rho>q$ |
| T7 | [两份真实样本的单环条件](screen/poisson-grid.md)同时给共形及[非零自旋二投影](screen/poisson-stress.md) | T2 的删边比较 | S，$1<q<2$，H 和该文单环检验，区别于 J |
| T8 | [径向谱带](stress/radial.md)给[六对面对角模板](stress/diagonal.md)的单、双分离极限。若 $B>0$，得单应力 Ward 等式和 $C_T=9\Delta^2/(64\pi^2 B)$ | G1、G7 | C，$1<q<2$。原格模板半径按格步可增长 |
| T9 | [径向能级数](stress/volume.md)有指数上界。[多应力模板](stress/multiple.md)可各自独立缩宽 | T2 的外幂、T8 | C，$1<q<2$，H。多槽本身只需偶谱有界能带有限维，标准单位仍需 $B>0$ |
| T10 | [固定格步模板](stress/fixed.md)及[内切口尾](stress/trim.md)给多槽和磁窗 Ward。仅问分离核可用[两侧留白算子界](stress/time.md)替换自由预测和柱曲率 | T1、T8、[单轴比较](stress/axis.md) | W、C、$B>0$、反射检验 (R)。完整版本另需 H 与盒预测 (P) |
| T11 | [共同背景](stress/background.md)和[偶词整层估计](stress/even.md)。尺度 $M$ 上归一偶磁词扣均值后，两侧留 $L\ge4M$ 步的转移范数至多 $C b_L/b_M$ | D1、D10、[原格整层](stress/sandwich.md) | W，无需 H、C |
| T12 | [自由薄层](smoothing/strip.md)的相关长度至多是厚度的常数倍，允许斜薄层之并和任意子图。[局部和](smoothing/sum.md)给[逐点换形的镜奇读数](smoothing/parity.md)体积级亚高斯矩 | T1、[镜奇性](../ward/parity.md) | H，无需 W、S |
| T13 | [实际角流的条件预测](channel/current.md)、[远场流压强](smoothing/amplify.md)、[两流逐点四次上界](smoothing/volume.md)及[周期正弦模](smoothing/torus.md) | T1、[按绕线距离分块](smoothing/linking.md) | H。由[二进前缀](smoothing/prefix.md)和[带权流](smoothing/weighted-flow.md)可在向下平均有界的尺度使用局部版 |
| T14 | [单孔磁制备](stress/landing.md)和[两侧滤波](stress/bilateral.md)给固定一圈的重叠磁窗 Ward。由[六面消失](stress/door.md)和[自由盒递推](stress/gate.md)从单轴真空读数同时恢复整层及预测界 | T8、T10、[整板](stress/sandwich.md) | W、C、$B>0$、固定环的 (R) 及整层板界。后者可由 H 和匹配检验给出 |
| T15 | [条件对数矩的迭代](channel/strict.md)。任意固定范围的内部不变无迹二阶张量，给定全部远部后的 $d$ 阶位置差预测在每个固定 $L^p$ 中为 $O(R^{-3/2-d-\kappa_p})$ | [无迹模板的尾](channel/tail.md)、T12 | H，无需磁场极限 |
| T16 | [非零荷流的相位支配](charge/domination.md)及[锐角扇区的 Hessian](charge/acute.md)。指定任意散度和实偏移后，全部流协方差不小于真空协方差 | [双角正性](../ising-ii/annulus/twist.md) | 任意有限铁磁 XY。锐角比较限端角振幅至多 $\pi/2$ |
| T17 | [带接触的流源](screen/source.md)、[薄层反射](screen/slab.md)、[联合旋转](screen/rotation.md)、[高阶分布](screen/diagonal.md)、[共同重构](screen/reconstruction.md)。从任一磁收敛列再取原格内部流与磁场的共同 Wightman 极限，磁二点有非接触部分则流非零 | G1、T13 | H，无需 C、W 或应力。磁词空间内的可见性另见[奇数环的检验](screen/readout.md) |
| T18 | [六条短方臂](screen/crossbox.md)把单镜消失传至整壳，得[任意幂的预测比较](stress/gate.md)。[反足二磁腿定标](stress/meter.md)及 T14 从固定轴 (R) 到完整核不再要匹配报告 | T12、[细棱删边](smoothing/pin.md)、[六面迂回](stress/door.md) | 预测比较只需 H。定标另用 W、C、$B>0$ 和该页单轴六次上界 |
| T19 | [固定盒的外球界](stress/cap.md)、[双向绝对连续](stress/outside.md)和[两张真壳的共同事件](stress/common.md)，把一圈 (R) 压到一对反足磁腿和两壳不能读出共同非平凡事件 | T18、[应力填充](stress/packing.md)、[匹配下的真空外壳](stress/vacuum.md) | W、C、H、$B>0$，共同事件判据仍用匹配 |
| T20 | [穿越后合并](stress/merger.md)、[异号贯通](stress/opposite.md)和[共同事件三次曲率代价](stress/third.md)压低 T19 所需排除的事件的少数侧概率 | [未标号交比](stress/label.md)、[小接线](smoothing/pin.md) | H。固定大倍率时尚可有正概率 |
| T21 | [不可见部分的次数与伴随](stress/grading.md)、[维二向量分类](stress/class.md)及[两切消去](stress/closure.md)给 $m_n(X)=O_\epsilon(n^{-3+\epsilon})$。对一圈，(R) 等价于反足三点 $L_X(n)$ 趋于正常数 | T14、T18 至 T20、[磁外部零值](stress/vacuum.md) | W、C、$B>0$、H、[匹配环 (3)](stress/gate.md) |
| T22 | [统一空隙](stress/gap.md)和[固定格步](stress/ratio.md)。两个立方无迹型各有固定六对模板 $U$，以最终为正的慢变三点 $w(n)$ 定标，$-n^3 U/w(n)$ 给全部分离核、位置差商及重叠磁窗单应力 Ward。同型内部单态固定局部 $X$ 减唯一 $\lambda_X U$ 后有共同严格 $3+\eta$ 幂降 | T21、[反足六对](stress/diagonal.md) | 同 T21。未证 $w$ 趋于正常数，未定最近邻 $\lambda$ 的严格正性 |
| T23 | [任意增长的模板宽度](stress/moving.md)。$R\to\infty$、$R/n\to0$ 时用 $-n^3 w(R) U_R/w(n)$，得 T22 相同的全部极限 | T22 | 同 T21，两型可用不同的 $w$ |
| T24 | [贴壁切盒](channel/rim.md)、[复零点间隙](channel/disk.md)及[形变补偿](channel/thermal.md)。距盒正比例处给定全部真角，在任意固定复紧集及各阶导数，$1/n$ 的二阶无迹扰动与 $1/n^2$ 的一般偶扰动扣除三阶以内指定接触后不改磁窗配分 | T12、T15、[有壁的预测](channel/collar.md) | H，任意位置依赖的固定半径有界模板，未达常量应变 |
| T25 | [独立横移薄层网](stress/shift.md)与[单流唯一性](stress/onlycurrent.md)。内部行列式守恒极向量单重，真实流与双磁规范流在全部混合分离核及差商一致，轴向负二点系数为 $1/(16\pi^2 B_J)$ | [单盒极向量](stress/polar.md)、T9 的多槽差分、[点式流模板](../../../particle-vortex-duality/work/radial/template.md) | W、C、H、[单盒 (P)](entropy/grid.md)。不需另加 $B>0$ |
| T26 | [两尺度速度响应](separated/sensor-tensor.md)及[刚性后的完整 Ward](separated/sensor-ward.md)给 T3 至 T5，包括重叠磁窗、带迹应力的唯一性及精确伸缩，共形时自动 $B>0$ | T2 的有限秩、[裁剪](screen/crop.md)、[平滑通道](separated/sensor.md) | W、H、单盒 (P)。尚未排除非零迹 |
| T27 | [单盒到固定格步](stress/singlebox.md)给 T22、T23 的全部结论。另有[两个极向量扇区的固定精度检验](stress/threshold.md) | T18、T22、T23、T26、[任意低次插入](stress/polar.md) | W、C、H、单盒 (P)。以固定精度检验代替 (P) 时另需 $B>0$ |

## 屏蔽检验的局部输入

| 编号 | 结论与推导 | 上游 | 外加条件 |
| --- | --- | --- | --- |
| R1 | [相邻层差](virial/noise.md)受单层加噪后的条件方差控制 | 转移的高斯分解 | 有限截面平稳柱 |
| R2 | [逐点删减](risk/energy.md)、[报告正负矩](channel/erasure.md)及[两线分色](channel/parity.md)控制真实前缀。[反向分色](risk/opposition.md)给直接迁移正关联的障碍 | 格点磁链、反射和实色展开 | 各自的剂量与几何范围 |
| R3 | [红外信息界](risk/infrared.md)、[稀疏问询](risk/dilute.md)及[确定二值函数](risk/code.md)将高斯表的平均条件总变差与条件互信息转到稀疏表 | G6、P8、[逐格交换](risk/interchange.md) | W，端与报告区域的互信息增长指数小于 $2-\Delta$ |
| R4 | [同场镜像重叠](channel/overlap.md)有任意正剂量的指数矩，给[共享报告](entropy/shared.md)的固定精度上界 | G6、P8、[严格尾界](arm/power.md) | W |
| R5 | [固定门槛](smoothing/threshold.md)及[有限有噪掩膜](smoothing/mask.md)将尺度迭代输入压到一次平均条件总变差 | [单环比较](smoothing/report.md) | H 及相应磁场、测量前提，门槛未证 |
| R6 | [确定 Boolean 表](risk/packet.md)只公开 $O(tL^3/X_L)$ 位，即可在内外条件总变差中替换整份磁高斯表，误差有严格负幂 | R2、[交错号](../embedding/association/bit.md) | 无，$1\le t\le L^{1/42}$ |
| R7 | [一侧全部真记录下的后验替换](entropy/known.md)保留固定有限份后验样本。另有[截断格缝](entropy/gap.md)给连续壳分隔和真面等距性 | R2、R4 的矩估计、T1 的比较 | 前者需超三半全历史，无需 H。后者用 H、W 及两立方体检验 |
| R8 | [正场局部差的横向矩控制](pressure/transverse.md)允许盒内任意有界函数。[单点多项式红外界](channel/polynomial.md)另适用于任意固定有限 $N$ | 有限图副本展开、反射正性 | 前者正场 XY。后者平移不变 Gibbs 态，扣除平移不变条件均值 |
| R9 | [任意尺度的局部窗和](smoothing/cloud.md)与[跳过近平台的频带分解](smoothing/signed.md)给任意有限有号向量源 $\log E\exp S\lesssim E S^2$，保留真实协方差 | T1、T12、[普通相对上幂](smoothing/scale.md) | H，原格成立，无需磁指数 |
| R10 | [固定盒内交错号边缘](risk/tile.md)只作有限张掩膜的两带门槛检验即可给四值匹配 | R5、[无跨窗报告](risk/ring.md)、T3 的测量构造 | S、H、该文固定门槛，未证明门槛成立 |
| R11 | [给定整表的后验均值](isolation/localmean.md)及[全后验矩迭代](isolation/iterate.md)给点值与自然盒协方差的各阶矩 | [局部熵](isolation/volume.md)、[原格报告](exit/noisy.md) | 取 C，$1<q<3/2$。未得所有尺度累积衰减 |
| R12 | [类空等时消矩](isolation/spacelike.md)、[先截裁后求差](concentration/trim.md)及[二进方窗](concentration/dyadic.md)给 $\sqrt t\Phi+W$ 对白噪声在边长 $L$ 盒上的相对熵 $\le C L^3t^{3/(3-q)}$，点预测二阶 $\le Ct^{q/(3-q)}$ | G1、[原格能带](recurrent/sandwich.md) | S，$1<q<3/2$。无需 H、W 或反演 |
| R13 | [预测 Hölder 界](isolation/holder.md)、[四阶重构](concentration/reconstruct.md)及[任意阶的局部空间平方](concentration/sobolev.md)，适用全部降级表 | R12、[后验副本](concentration/replica.md) | 同 R12。空间正则指数任取 $0<\eta<3/4-\Delta$ |
| R14 | [原格投影格网](concentration/grid.md)、[任意碰撞](concentration/intersect.md)与[逐胞报告](concentration/cell.md)。真实有界局部读数的白噪声外报告预测，有任意阶原格平移差商 $L^p$ 界 | [共同差商](concentration/grid.md) | 单盒二点平方界。无需收敛或 H，不包含无遮掩的全部外角 |
| R15 | [完整内端](concentration/full.md)把 R14 升至先见外表再选内端真角测试，亦适用于稀疏真角报告 | R14、[两份条件样本](concentration/joint.md) | 同 R14。未得不加噪的完整外端 |
| R16 | [封闭分隔壳的低秩近似](concentration/rank.md)与[旋转光滑性](concentration/turn.md)。对伸缩磁场由[联合密度](concentration/expansion.md)得[开方密度及熵](concentration/hellinger.md)的任意阶展开 | [双权分解](smoothing/collar.md)、[磁谱](separated/critical.md) | 低秩格上界仅用 H。伸缩展开另用各文的场条件 |
| R17 | [单轴真角接线](risk/wiring.md)、[加读另一色开边](risk/uncolored.md)及[截断同色多簇](risk/truncated.md)，给远端自由改图下单色联合记录的双向逐点界 | [横色下界](risk/axis.md)、[垂直向钉扎](../ising-ii/prism/hyperplane.md) | 有限零场铁磁 XY。环上 $\exp(-c k^{3/2})$ 多簇尾另需 H |
| R18 | [闭合立方壳](entropy/close.md)。一对镜像真盒的 (P) 已等价于任意闭合壳的完整有号屏蔽 (S) | T18、[连续磁分隔](entropy/domain.md)、[内侧转移](screen/inside.md) | W、H。尚未证明 (P) |
| R19 | [稀疏真角](concentration/screen.md)替代高斯表，给 R18 中 (S) 积分后的后验乘积 | R14、R15、P8 | 只需 W，未把绝对值放进报告积分内 |
| R20 | [定量短方臂](concentration/wall.md)和[整盒差商](concentration/wall-motion.md)。完整真盒给定远处全部真外部的条件律有任意阶格步位置差分的 $L^p$ 总变差界 $O_{k,p}(R^{-k})$ | T18、R15 的逐位置处理 | H，无需 W、真磁报告或加噪 |

## 磁场唯一性与共形性的原格比较

此处将直接影响两个目标的原格输入放在一起。各表中的磁场单位以链接内定义为准，特别是有些二阶估计用 $\sqrt{a_R}$ 作单点磁单位。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1 | [任意两端并联或逐段增强](deficit/terminal.md)及[有旁路的内桥](current/bridge.md)使逐点四阶亏损不减。[三副本标边](current/marker.md)给一般导数，[四副本的标边块](deficit/bundle.md)允许任意多条内部不交的并行路上带标号 | [定向计数](../switch/identity.md)、[相对转角](../lee/phase/angle.md) | 有限零场铁磁图。逐编号图的块限制不可当作原图限制。任意内边的比较仍缺 |
| X2 | [首越](endpoint/landing.md)与[两次换端](endpoint/bridge.md)的行和比较推出[全区间超三半增长和一致非高斯](endpoint/uniform.md)。相遇步骤可换为[真角预测](endpoint/projection.md) | [长段的真余图](endpoint/band.md)、[指定环](endpoint/annular.md)、[不变表](kelvin/orbit.md) | 三处实际行和比较仍缺。预测版同样需首越输入 |
| X3 | [整层预测振幅区间](arm/prediction.md)容纳全部相对增长指数的正弦像 | [白化层差](axis/current.md)、[残差](axis/plane.md) | 无 |
| X4 | [二荷纪录](winding/prefix.md)给正下密度原格尺度上的面、体磁窗严格次二次增压。[真半空间的预测](winding/mirror.md)和[单层真实边缘](winding/second.md)给带噪磁报告密度二阶及全部负矩 | P36、[面窗折扣](arm/fold.md)、[双层匹配](winding/rung.md) | 无 W、H。W 时适用全部大尺度 |
| X5 | [体积报告](winding/gram.md)及[单层报告](winding/layer.md)的反射预测算子在给定磁收敛列后有迹范数及熵收敛。单层允许共同角度的指数权 | X4、[单层混沌](winding/mask.md) | 上述半径、固定噪声精度 |
| X6 | [整层上逐点函数的和](winding/additive.md)的预测谱及[一荷的撤噪声误差](winding/resolve.md)。真实线性预测迹差 $\lesssim t^{-1/3}\log^2(2+t)$ | [整层差](kelvin/yukawa.md)、[平面预测](../continuity/prediction.md) | 全部半径，无 W、H。只限逐点函数和 |
| X7 | [真实复热隙磁词](stress/heat.md)与[实磁窗酉的局部实现](stress/unitary.md)。[局部角矩阵转置](arm/transpose.md)、[整片改接](arm/seam.md)给远端磁测试下的奇部小量 | [原格单位速度](energy/radius.md)、[逐处揭露](arm/reveal.md)、[镜奇散点](arm/scatter.md) | 原格无需假定 W、H。指数的磁空间强收敛仍用连续二点双端幂 |
| X8 | [两臂起步](action/start.md)、[平行端互补](modular/complement.md)、[圆角变分](modular/fillet.md)与[双半径角输运](modular/angle.md)，按实际压强计费。[多边形比较](action/polygon.md)控制短臂损失 | [平带均值](modular/mean.md)、[角力平衡](modular/force.md)、[有号代价](modular/variation.md)、[顶弧](action/crown.md) | 转动和格胞平均。无条件有限前缀版不要求 H，尚缺闭合伸缩选择的下界 |
| X9 | [完美族上的三点穿越](isolation/passage.md)及[实际峰的横向条件](isolation/transverse.md)削弱等式场孤立性要求 | [伸缩流](isolation/flow.md)、[晚期访问](isolation/visit.md) | 等式、平静窗口、峰处展开等输入按各文，原格上未闭合 |
| X10 | [整条后验协方差与创新](isolation/trajectory.md)由原格逐点高斯实验传到极限。扣掉匹配高斯后取 Hilbert–Schmidt 范数 | [匹配白化](pressure/matched.md) | 同一磁收敛列及所列二点上盖，允许平方核发散 |
| X11 | [连续分歧段](isolation/excursion.md)、[首入回溯](entropy/arrival.md)与[先选外角](entropy/prior.md)给[一张固定满表的磁共形判据](entropy/full.md) | [消边](entropy/port.md)、[块壁权](entropy/taper.md)、[三盒](entropy/inner.md) | 无接触伸缩列，$1<q<2$。截断版无需 W、H，满表的固定盒小量仍缺 |
| X12 | [折线表](coboundary/facet.md)及[稀疏横截面](coboundary/cantor.md)上，非共形必有一档实际未变形的梯度增益。[单轴后验](coboundary/transverse.md)给[逐数据响应](coboundary/dose.md) | [曲面延拓](coboundary/terrace.md)、[矩形](coboundary/patch.md)、[单轴](risk/axis.md) | 梯度判据用无接触伸缩列，$1<q<2$。未取得反向上界 |
| X13 | [交替实轴](coboundary/stripe.md)恢复两色报告。[真镜像曲面](coboundary/curved.md)共同变形的[反演差](coboundary/variation.md)有固定阶导数，可用有限两侧事件检出非共形 | X5、X12 的曲面及非解析性 | 曲面用 S、$1<q<3/2$、原格二点上盖幂 $p<3/2$，W 足够。无 H。格距和变形量的极限有次序 |
| X14 | [任意混色的两侧热隙镜奇增益](kelvin/sandwich.md)给[非共形白噪声报告重合上界](kelvin/overlap.md)，负对数有严格超过 $3/5$ 的幂 | [镜奇形状](kelvin/shape.md)、[条件压力](kelvin/pressure.md)、[高度熵](kelvin/height.md) | 无接触伸缩列，$1<q<2$，仍缺重合下界 |
| X15 | [四点正积分](stress/regge.md)的端点质量精确给出 $256 B/9$，可由[原格两种磁点次序](stress/timelike.md)的平方差读取 | X7、[四分之一圆和式](stress/contour.md) | 无接触纯幂二点、$1<q<2$ 及分离四点共形。一般情形未推出 $B>0$ |
| X16 | [单侧伸缩与薄壳](separated/sensor-face.md)将迹改写成[三个平面扇区的交错量](separated/sensor-cycle.md) | T26、[条件协方差的流](separated/sensor-flux.md)、[分块外微分](exit/stokes.md) | W、H、单盒 (P)。必须保留局部截断 |
| X17 | [固定伸缩系数的弱矩界](hodge/band.md)及[三形式到四形式的谱隙](hodge/cycle.md)。若不共形，在一批概率有幂下界的稀疏表上，整个振幅区间的谱隙都小于预定负幂。[后验导数](hodge/slope.md)只看最低的一对奇向量 | X16、[真场谱](separated/spectrum.md)、[小盒替换](screen/channel.md) | X16 的前提。窗族可依赖所选幂，所需谱隙下界仍缺 |
| X18 | [双镜整移](coboundary/period.md)和[三腿抽取](coboundary/grid.md)用每胞两个确定位置的真号乘积恢复体积特征函数及固定阶导数，误差 $O(R^{-1/6})$。隔隙面对真过去的条件预测误差 $O(R^{-1/12})$ | [单腿双镜](concentration/point.md)、[奇读数](entropy/sign.md)、[实色路](../dimer-hit/chain.md) | 全部大半径，胞边长 $\asymp X_R^{1/3}$，无 W、H |
| X19 | [一次反演响应](coboundary/column.md)及[二进求和](coboundary/summation.md)。响应趋零给每份聚点共形，绝对可和给 W、共形及任意正单位分类。后一条件下，固定候选维数时纯幂单位有非零全极限，逐级选择时等价于有号级数收敛 | X18、[分离解析](../ward/flux/chart.md)、[单位分类](transfer.md) | 维数取自 $(0,3/2)$ 的固定紧区间。W 加共形只推出按真实维数的响应消失，未推出可和 |
| X20 | [真号整表的阶乘余量](coboundary/tape.md)及[与两色白噪声的双向转读](coboundary/shuffle.md)面对同一真过去有二进可和误差。[按割距插值](coboundary/branch.md)给[整表一格位移的二次余量](coboundary/motion.md) | X4、[正场压强](arm/spread.md)、X18 | 文中增长纪录，或 W 下全部大半径。固定强度和正距离 |
| X21 | 只在[普通增长纪录](coboundary/record.md)上作真号表的一格反演比较。纪录若在下档中断，某一共同事件的两侧概率差至少 $c/R$。只在纪录上的归一化差趋零即给全部聚点共形，可和即给 W | X19、X20、[盒和下界](growth.md) | $X_R/R^{3-p}$ 的严格二进纪录无界，$1<p<3/2$，维数在 $(0,p/2)$ 的固定紧区间。尚缺实际差的上界 |
| X22 | [非共形重合上界](kelvin/decision.md)经[高斯先验](kelvin/prior.md)、[容量障碍](kelvin/obstacle.md)改进到[二重对数损失](kelvin/rough.md) | X14、[低频控制](kelvin/energy.md) | X14 的前提。无需 H 或 W，重合下界仍开 |
| X23 | [两网格反演](kelvin/blind.md)允许看设计后选择相对单位及维数。无 W 时扩充表的[重合负对数严格超一次](kelvin/superlinear.md) | [宏观相似律](kelvin/thin.md)、X22 | 不限两原格距的比例。单独排除超一次损失尚不足以给共形 |
| X24 | [真单层局部函数和](winding/neighborhood.md)、[固定分窗多线性词](winding/word.md)和[所有互离点对的二次词](winding/square.md)的无噪预测谱。二次词平方奇异值至多 $C e^{-c j^{1/4}}$ | X6、[近零系数](winding/annular.md)、[迹类正则性](winding/inverse.md)、[双切口](winding/slice.md) | 二次词在每对内相距至少 $cR$，对间可重叠。全部半径，不假定 W、H。任意整层函数尚开 |
| X25 | [两端场的配偶与开迹](conductance/partner.md)、[齐次场的频率比较](conductance/frequency.md)及[贯穿消圈后的真余圈](conductance/spine.md) | [固定端双流](../large-charge/ghost.md)、[简单路枚举](../ising-i/injection/spine.md) | 后者在固定方向表下逐配对成立。标准柱 H 仍缺 |
| X26 | [长条分割](modular/partition.md#分成保留段)的链式上界撤回。[固定矩形与条带率](modular/rate.md)只保留 $J/D^2\le R i+O(D^{\rho-1}V^\sharp)$。[互信息极限](action/information.md)、[真能带纯度](action/purity.md)及[同一测区的混合对偶](action/refine.md)用于互补读数 | X8、[局部正能量](modular/clip.md)、[秩一记录](action/record.md) | 条带按转动平移平均及真压强计费，连续识别另需输入 |
| X27 | [一坐标和另一色符号奇偶](action/sign.md)给[完整两点记录的条件互信息](action/pairing.md)上界 $C G(i,j)$ | [同轴背景](../ising-ii/signed.md)、[实色配对](../os/cluster.md) | 先前任意同类测量，按其真实记录平均。尚未去掉大面片的求和费用 |
| X28 | [格差次高斯](arm/gradient.md)经[逐键移动](arm/volume.md)、[少量任意改接](arm/island.md)推出[全格改强](arm/extent.md)不改变磁窗的非零极限及正单位分类 | [镜像响应](arm/background.md)、[单键位移](arm/marker.md) | 增量是同轴键流的格散度，满足该文局部平方和的弱幂界，改后仍铁磁 |
| X29 | [有噪声整球](endpoint/noise.md)、[独立稀疏真角](endpoint/gate.md)预测保留实际远腿。[终点首入后](row/after.md)与[遍历段的迟返](row/return.md)消去 X2 的第二次换端条件。 | X2、[多副本](endpoint/replica.md)、[高频角短圈](endpoint/loop.md) | 稀疏读数用文中的普通历史和小剂量。X2 尚缺首越平均和首入 |
| X30 | [环上两弧的比较](current/cycle.md)、[闭合三段](current/close.md)、[对边](current/opposite.md)及[弱圈仙人掌图](current/cactus.md)的四点删边。[谐波行和](current/row.md)加强[嵌套串并联](current/frequency.md) | X1、[单支热平滑](current/heat.md) | 按各图的边及标号范围，一般图仍缺 |
| X31 | [二荷单位的实际剂量](zero/dose.md)及[两份振幅的符号比较](zero/sign.md)给任意删边的熵判据。原磁场联合高斯时，[两轴异向的小扰动](zero/axis.md)保留高斯性 | [权上盖](zero/envelope.md)、[正交 Wick 比较](thermal.md)、[零点锥](../continuity/cone-source.md) | 真实有孔图。两轴扰动的二范数乘 $\sqrt{Y_R}$ 足够小，降低的边强原有统一正下界 |
| X32 | [两层共同分支](zero/component.md)的整支删除使正交亏损平均不增。[轮流清扫](deficit/wave.md)中单枚命中矩阵半正定，两枚并事件已有负方向 | X31、[实色时间](drift/colour.md) | 有限图。未排除全历史平均后的有号比较 |
| X33 | 由[整组后验的势变形](entropy/sweep.md)及[两份高斯的转动](entropy/rotate.md)，[一只自由盒的匹配检验](entropy/free.md)足以给磁场共形，不指定外角。[真角桥](entropy/bridge.md)还给远端相对密度的任意幂截断 | X11、[块端消元](entropy/port.md)、[壁权](entropy/taper.md) | 共形用 H 及无接触伸缩列，$1<q<2$。截断需各通过壳都满足门槛。实际单盒小量仍开 |
| X34 | [前后格距折扣](isolation/discount.md)、[样条报告](isolation/spline.md)和[一次原格余差](isolation/shift.md)给[秩一时的全列选择](isolation/criterion.md)。[弱矩版](isolation/weak.md)允许用 X33 的真实自由盒 | X9、X33、[反向一次比较](isolation/barrier.md)、[合并外沿](isolation/cap.md) | 角势三输入、指定开片的基场和维三标量响应秩条件、匹配及交叠区原函数等按各文。未闭合 |
| X35 | [接线反馈](separated/plate.md)给自由薄层指数衰减，允许在匹配保护圈中挖平板、球壳、细管和缓变漏斗 | [小接线](smoothing/scale.md)、[横色桥](arm/vacuum.md) | 薄层用 H。应用于稀疏表还用 W、单盒 (P)，须有文中穿越长度余量 |
| X36 | [确定频带表](hodge/fixed.md)与[每格一位](hodge/bit.md)的确定试验。非共形时，任意大盒的[三到四次交错差矩阵](hodge/cube.md)的非零最小奇异值比每个负幂小。[少看三位的后验方差](hodge/posterior.md)沿翻号积分必快于对数增长 | X17、[三扇区](separated/sensor-cycle.md) | W、H、单盒 (P)。表的设计与幂次无关，先送原格距。缺反向界 |
| X37 | [每点一枚弱信号](witten/thin.md)及[扩大表](witten/pack.md)，可在[真读数的整球](witten/tube.md)取微分上确界。逆向凸输运只检验[四坐标改值](witten/four.md) | X17、[四阶主子式](witten/minor.md) | X16 的前提。实际改值后是否仍避开低概率开集待证 |
| X38 | [单位方圈旋度](stress/curl.md)在正下密度的二幂有六次下界。[方形两种对角差](stress/square.md)给分离四点共形升至全阶的原格检验 | X15、[短时磁对](stress/trigger.md) | 单位方圈下界不要求共形。升阶用纯幂二点、$1<q<2$ 和四点共形，跨宽度比较仍开 |
| X39 | [独立换块](entropy/switch.md)允许任意字母表。[只读每块磁窗的方向](entropy/compass.md)时，单份自由盒的匹配门槛能在精度之前选定 | X33、[整圈转动](locality/orbit.md) | H，伸缩协变列，无接触且 $1<q<2$。未证实际门槛 |
| X40 | [中间壳的有界读数](witten/proxy.md)给[从远到近揭示](witten/reveal.md)的多点预测界。取样间距 $M$，窗宽 $\sqrt M$，强度 $a$，各端可取互离半径，至自然半径 $(M^{3-\kappa}/a^2)^{1/(3-2\kappa)}$ 的小常数倍 | [可见场](smoothing/visible.md)、[预测谱](witten/proxy.md) | W、H，$1/2<\kappa<\Delta$，固定端数和矩阶。任意确定子表，不用单盒恢复。超过自然半径的衰减仍缺 |
| X41 | [近对收缩](winding/contraction.md)、[真方差](winding/pair.md)给[单盒全边界二次词](winding/boundary.md)和[任意两点偶函数之和](winding/even.md)到真半空间的预测迹及磁恢复 | X24、[条件磁矩](winding/moment.md)、[局部测试](winding/bath.md) | W、H。未覆盖随格距增加次数的一般真边界读数 |
| X42 | 非共形时，[确定光滑表](kelvin/bilateral.md)的真实重合至多 $2\exp(-c/s)$，进一步加噪后的表有同阶双向估计 | X22、[共同势](kelvin/common.md) | 无接触伸缩律，$1<q<2$。下界只适用于降级表 |
| X43 | [第二区块行](coboundary/matrix.md)在纪录中断时有任意多对非零谱量。[一格反演的有号累加](coboundary/chord.md)把选择和共形联系到实际长区间的秩 | X18–X21、[一格倒像](coboundary/grain.md)、[矩阵](coboundary/spectrum.md) | 纪录检验有候选维数范围。未证秩上界 |
| X44 | [两侧分别中心化](coboundary/paired.md)后，[共同平移差](coboundary/offset.md)按迹范数归到两端真过去的预测核，误差与区间长度无关 | X43、[平移交换子](../ising-ii/mesh.md) | 无需纪录、W 或 H。共同平移不变的部分仍须控制 |
| X45 | [平滑位置报告](isolation/position.md)与[同宽比较](isolation/integral.md)把[任意秩的选择](isolation/rank.md)降到等式场各自的一列[普通匹配](isolation/single.md)和极限场上的原函数 | X34、[维三共振](isolation/countable.md) | 角势输入、三点识别、匹配及极限场上的谱隙仍是条件 |
| X46 | [圆周扫掠](modular/anchor.md)按实际压强给[固定开角上界](modular/top.md)。[单臂矩阵](modular/matrix.md)及[直臂接触](modular/contact.md)把保留项下界接到连续磁测试 | X8、X26 的互信息极限和互补读数、[强实现](action/compact.md) | 上界无需磁识别。下界保留实现列及磁代数条件，尚缺与真条带率的比较 |
| X47 | [整数角动量记录](action/flow.md)的换向给两片总变差界，[反复换向](action/iterate.md)给互信息上界。[分段四孔权](action/duo.md)控制任意远测量后分离磁腿的平方均值 | X27、[错层取样](action/moving.md) | 实际测量，互信息的对数估计有小量前提 |
| X48 | [原格预解式](arm/resolvent.md)经[复相位](arm/phase.md)、[横距矩](arm/between.md)给[未滤波的实时间比较](arm/time.md) | X28、[单角比](arm/ratio.md)、[横键](arm/horizontal.md) | 固定原格带。整体低能臂的比较仍缺 |
| X49 | [两种穿层时间](endpoint/plate.md)和[长区间](endpoint/flat.md)刻画指数二附近的历史。[一访商](endpoint/quotient.md)控制[指定外半径的臂](endpoint/localarm.md)。[首次入盒](row/entry.md)后，[放回实桥](row/join.md)的[开边增量](row/edge.md)可由同号远腿控制 | [原格命中](endpoint/power.md)、[删时](row/loss.md) | 首入用普通超一次历史，增量在命中的长段。任意相对尺度上的增长仍缺 |
| X50 | [保留背景删一枚圈](current/background.md)给有向秩一损失及四点亏损控制，[多枚同向偶极](zero/ordered.md)给小亏损时全程上升的上界。[行停止](current/flow.md)在小亏损时给预解式比较 | X30–X32、[有向核](current/frequency.md) | 有限图，保留整数背景。未控原图中删圈的越界 |
| X51 | 在[直线两端](separated/sensor-line.md)比较三扇区，接合时只用三根速度。逆向输运的改值只需考察[局部凸包](witten/hull.md)及[一次平移](witten/jump.md) | X35–X37、[改值](witten/fiber.md)、[球平均](witten/average.md) | W、H、单盒 (P)。仍缺接合路径或改值后的下界 |
| X52 | 一侧各分量跨到分隔集的耦合各为秩一时，[正补偿](saddle/branch.md)在分隔集上同时上下比较任意非负远源，并给正二次响应 | [二元铅笔](../large-charge/obstacleloss.md) | 有限图。另一侧任意，一般分隔集尚缺 |
| X53 | [一次方形接线](stress/incidence.md)的两种对角位置读数有[原格比较](stress/balance.md)，另有[双极限中的位置相关](stress/angle.md) | X38、[两层剪切](stress/shear.md) | 双极限采用文中非高斯四点假设。未证四点共形 |
| X54 | [格点复旋转](coboundary/rotation.md)与[固定剪切](coboundary/shear.md)给[全部固定阶](coboundary/vertical.md)在每个整数半径的盒单位上的旋转误差 $O(R^{-\xi_n})$。由此 [X44 的任意方向平移差](coboundary/transversal.md)不再要求左端是纪录 | [低能谱锥](kelvin/cylinder.md)、[两枚中点](../os/angular.md)、[磁核格差](../ward/flux/chart.md) | 无 W、H。最短点距至少 $R^{1-\epsilon_n}$，常数和指数可依赖阶数。反演差的平移不变部分仍开 |
| X55 | [原格逐点揭示](witten/lattice.md)、[错配漂移](witten/mismatch.md)在[两个格距的任意掩膜](witten/mesh.md)下给小盒条件似然的全部固定正负矩。[局部擦除](witten/erase.md)在两份后验上给事件双向 Hölder 比较 | X40 的换根方法、[全正边界](../large-charge/arm.md)、[任意相位](../ising-ii/annulus/twist.md) | 只用盒磁单位的上幂小于 $3/4$ 和全正单臂不大于常数倍盒磁单位，W、H 足够。模型外部先验须在看数据前选定 |
| X56 | [真实终端的平方信息](tilt/information.md)控制两端磁响应。若单盒 (P) 失败，可取[两枚私有端位](tilt/bit.md)，在[典型半径](tilt/step.md)先读稍小磁盒，此后所加薄壳报告对两端联合信息的代价为 $O(h)$，两位仍有正的平均条件协方差 | [内盒的条件密度](pressure/box.md)、[单盒投影](entropy/grid.md) | 端位结论只需 W。壳宽 $h$ 固定后先送格距。报告总精度可依赖 $h$，先于格距选定 |
| X57 | [预先取端号](pin/bit.md)双向比较总变差与预测方差。[有限行的内端取样](pin/table.md)同时保留端号及磁响应 | [单端风险](pressure/sparse.md)、[真内盒熵](risk/dose.md) | 前者为一般有限试验。后者用 W。不控制所有端角的交比 |
| X58 | [两点比和方向夹角](tilt/small.md)给最坏方向响应的一阶损失。[两方向的单片弱报告](tilt/shell.md)使任意远磁腿按原二点严格打折。另有[同轴报告的创新](kelvin/innovation.md)及[真实阶跃平面](gradient/plane.md)的定精度估计 | [实色配对](../continuity/cut.md)、[差向交换](../large-charge/dipole.md)，X56 的噪声平均 | W，无 H。单片折扣未扩到已有任意背景的多片 |
| X59 | [真实前缀标记](paths/mark.md)接[一枚远根](paths/root.md)，不再错配生成和推断的掩膜。[稀疏子表](paths/small.md)的非线性误差有可加上界 | X18、[整表阶乘余量](coboundary/tape.md)、[树边插值](coboundary/branch.md) | 远根极限用 W。未控完整历史下同一根的响应 |
| X60 | [逐路补充记录](marked/line.md)保持一次条件均值，把任意向量场降为铁磁符号及[方向代价](marked/turn.md)。[差角开迹](replica/trail.md)和[四副本](replica/power.md)在似然幂权下控制轨迹筛选 | [实向量 Wick](../continuity/real-wick.md)、[标记路](../continuity/noisy-path.md)、[双份时间](separated/erasure.md) | 有限图。尚未排除缓慢转向，亦未从幂权得到大带上的实际平均 |
| X61 | [单轴正场替换](erasure/positive.md)给外部有号同轴场的横簇[命中转体积](erasure/contact.md)和[质量矩](erasure/mass.md)。[穿越簇下尾](erasure/thin.md)及[振幅混合](erasure/radius.md)给[已知两色开闭时的标记阈值](erasure/belt.md) | [弱正场](winding/replace.md)、[次幂代价](smoothing/graded.md)、[多簇](risk/truncated.md) | W、H 给次幂损失，常数版另用正场压强条件。标记阈值须给带内全部开闭，未得到两份向量后验的交换簇比较 |
| X62 | [无放回逐片增加精度](report/sample.md)给 $k$ 片的匹配信息代价 $O_\epsilon(k/M^{1-\epsilon})$，$M$ 为候选片数。[整层重叠磁报告](ports/band.md)的非线性投影可按面平均。[真磁窗](ports/gram.md)可去掉追加噪声 | X56、[局部差分](ports/difference.md)、[条件密度](ports/density.md) | W、H。固定秩追加噪声与两枚端位只用 W。仍未覆盖整层任意真角函数 |
| X63 | [稀疏表预测](fractal/reveal.md)给[真角与高斯的比较](fractal/compare.md)，误差按抽取率的平方和及到真端的距离计。[多份后验](report/history.md)、[全部前缀](report/maximum.md)、[自选次序的熵链](report/clock.md)均可检验 | X55 的换根方法、[单点替换](risk/dilute.md) | 全正单臂上界 $W_l\lesssim l^{-b}$，$1/2<b<3/4$。体积内可抽 $R^d$ 点，$d<3/2$。随格距增长的精度还不能用于 X56 的固定精度极限 |
| X64 | [共同内积](replica/mean.md)与[球面权](replica/weight.md)给[可见空间的任意中圈插入](replica/space.md)。[两道有限磁报告](replica/filter.md)逐输出将指定低谱压成秩一，固定倍率迭代后内外全部磁记录的条件总变差小于任意预定幂 | [删边权](smoothing/collar.md)、[空环谱](separated/spectrum.md) | W、H，无 (P)。须用特殊的双圈联合通道，各圈间有空白。未证明加读中间报告后仍有同一结论 |
| X65 | [固定强度的体积梯度](gradient/generator.md)与局部特殊共形漂移的配对按 $M^{7/2}R^{\Delta-1}$ 衰减。[完整位置得分](separated/sensor-fisher.md)按速度的平方和估计 | [精度层](gradient/layer.md)、X58、[逐点位置](separated/sensor-shift.md) | 前者用 W，$M$ 是裁剪半径。后者接 X40 的稀疏表。可逆生成元的末端项仍缺 |
| X66 | [单列有界柱](winding/span.md)已给全部格距的全边界二次预测迹。[跨频累积量](winding/cumulant.md)、[频带分解](winding/packet.md)给[任意有限组有号窗](winding/profile.md)的联合极限和[非线性检验](winding/probe.md) | X41、[真方差下界](winding/return.md)、[低谱局部化](winding/peak.md) | 二次预测迹用 W 和柱曲率下极限有限。有限组真方差有界的线性窗分解仅用一条磁场收敛列。仍缺一般 (P) |
| X67 | [短域实轴表](entropy/walsh.md)和[整张真过去加稀疏真角](entropy/fourier.md)条件下，多枚未读点的中心化乘积有全部固定矩的预测界。[给出振幅后](kelvin/frozen.md)另有固定未读根的符号响应界 | X40、X58、[单点平移](../ward/flux/chart.md) | 真角版用 W 和 $(R/g)^3\le R^{q'}$，$1<q'<2\Delta$。符号响应界尚未计入振幅间的相关 |
| X68 | [任意奇数枚混色磁腿](atlas/odd.md)对真半空间有镜奇增益。[复角频率](atlas/circle.md)和[球谐估计](atlas/sphere.md)在分离的原格反演响应中留下零阶和一阶球谐 | X54、[二项式自旋](coboundary/binomial.md) | 球谐估计要求内外半径比的倒数至多为格长的小幂。低频未消去 |
| X69 | [四点的逐边比较](stress/chord.md)在原格给出单侧误差。[对边积之比趋零](stress/apex.md)时，最坏的四点相对反演误差由同号融合三点读数的振荡给出 | X38、X54、[真二荷极限](pole/harmonic.md) | 极限应用 W。三点的振荡与内部误差尚缺控制 |
| X70 | [两角补偿](saddle/acute.md)将两出口的放大常数降到 $4/3$。[单点任意多出口](saddle/site.md)用入射边能量得到 $9/7$ | X52、[直角补偿](saddle/pair.md)、[首达测度](../large-charge/firstsurface.md) | 零场有限图。未证一般的正源分隔估计 |
| X71 | [异强场的交替圈](antibubble/cycle.md)与[正场响应区段](antibubble/scale.md)将齐次场过强归到重复配对的时间差。[两条不同开迹](conductance/contact.md)可计全部带标交点 | X25、[同场配偶](../lee/partner.md) | 时间差上界无需 W。仍缺实际配对中条件方差的下界 |
| X72 | [保留时钟](current/clock.md)后可在给定历史时略去部分选根。[首次穿镜](current/crossing.md)及[补回外部](zero/exterior.md)控制删圈的外部损失。[小圈同时占两片](zero/light.md)改进[可用的上界](zero/limited.md) | X50、[已有有向单圈](separated/erasure.md)、[固定势稳定](separated/stability.md) | 补回有界版需 Wick 子列及两项平方控制。一般余图外部未处理 |
| X73 | [接近真实横簇](arm/vicinity.md)、[同号局部双腿合并](fractal/diagonal.md)和[保护小盒](fractal/protect.md)把命中估计接到有外部削弱的图。[条件开边](row/prefix.md)控制余图外邻的前缀费用 | X49、[背景二访](../switch/background.md)、[横簇](arm/cluster.md) | 合并用 W，保护用 H。两硬端间的无标记贯穿仍待处理 |
| X74 | [一排长平带](modular/shelf.md)把公共弧费用压到二次，给[一般长度割线](modular/secant.md)的下估计 | X46、[正多边形](action/polygon.md) | 按实际压强计费，仍缺与完整条带率的比较 |
| X75 | [球面上一枚四面体](isolation/star.md)经[全尺度原函数](isolation/fifth.md)、[稀疏求积](isolation/scatter.md)和[逐坐标同伦](isolation/binary.md)，将任意秩选择的谱条件降到[每点一位的原格表](isolation/symbol.md)的一个奇值 | X45、[完整极点](isolation/period.md)、[扩大表](isolation/enlarge.md)、[有限交错差](hodge/cube.md) | H、非高斯共形基场、有限能带、每场一列匹配、维三三点识别及角势等仍按文中前提。所需奇值下界未证 |
| X76 | [偏移镜面](fold/offset.md)使单色高斯报告的任意有界偶读数对重叠的双色磁测试及远半空间有 $O_\epsilon(b^B s^{q+1-\epsilon})$ 镜奇增益，$b$ 是小端相对强度 | [镜面覆盖](fold/cover.md)、[正源交换](fold/switch.md) | 一列无接触、非高斯伸缩极限，$1<q=2\Delta<2$，不用 H 和 (P) |
| X77 | [字典序格窗](gradient/cell.md)把特殊共形响应归到[两枚磁窗](gradient/ward.md)在实际前缀下的条件协方差。[分区单色](gradient/color.md)去掉 H。白噪声下有[得分](gradient/fisher.md)及[点导数](gradient/point.md)多项式界 | X65、X76、[格窗求和](separated/laplace.md) | 分区版只用 W，仍须证明两种顺序下足够高的固定幂衰减 |
| X78 | [多点预测](entropy/batch.md)允许自然强度表[紧贴真过去](entropy/coast.md)。[自然点距的真角](entropy/natural.md)可与有间隙的真过去合用。[双根](entropy/residue.md)的裸二点扣除有正幂余量 | X67、[指定点](entropy/marked.md)、[三角谐波](entropy/ternary.md) | W。报告只在有界个自然体积内 |
| X79 | [真空二点的局部扣除](witten/pair.md)接[任意掩膜后验](witten/posterior.md)。[两条跨越配对](witten/even.md)把中心化半周偶部的整盒伸缩幂提高到真二荷指数 $D_2$，包括中性 | X55、[单镜起步](witten/propagate.md)、[真盒伸缩谱](separated/spectrum.md) | 整盒表述用 W、H，不要求 (P) 或共形 |
| X80 | [普通桥穿壳时间](fractal/transit.md)在 $R^{3-D_2-\epsilon}$ 以下的质量为伸展指数小。[双分量高斯或真角](fractal/screen.md)的逐点剂量至少 $R^{-(3-D_2)+\epsilon}$ 即屏蔽整份真端。也可[逐片稀疏化](fractal/mesh.md)或[分档取样](fractal/tree.md) | X73、[二荷严格端点](endpoint/coincidence.md)、[真实标记路](../continuity/noisy-path.md) | W、H。剂量比固定宏观强度多出 $R^{D_2-q+\epsilon+o(1)}$ |
| X81 | [内壁和磁窗的三字母报告](replica/block.md)使整盒的[外部信息](replica/entropy.md)按严格高于 $D_2$ 的幂衰减。另可用[单个线性磁窗](transmission/magnetic.md)双向比较真盒传递的信息，误差另付外壁 | [单点定标](replica/root.md)、[信息比较](transmission/compare.md)、X64 | W、H。内外比至少是外半径的固定正幂。外部可含任意旧资料，空带内不可已有报告 |
| X82 | [间隔真角](replica/point.md)可在混合表中按二荷平方误差换为稀疏线性磁窗。由[弱窗接力](fractal/README.md)及[多带前缀](fractal/band.md)，只读 $O(R^d)$ 枚中间尺度磁窗即使真端条件互信息按负幂趋零 | X63、X80、[真角外部差分](channel/mesoscopic.md) | W、H。$d$ 略大于 $D_2$。宏观总精度仍随格距增长 |
| X83 | 任意[开片](separated/patch.md)张满[有限谱矩阵](separated/socket.md)。[两侧校正](separated/relay-fixed.md)允许中圈保留任意记录，且三处各自有[平滑速度界](separated/relay-smooth.md) | X64、[中圈插入](separated/relay.md) | W、H，无 (P)。两段间隙配套校正，尚未接到平铺格窗 |
| X84 | [一张面自适应跳位](tilt/adaptive.md)可读几乎所有无标号振幅及两色开闭。[薄层删场](tilt/thin.md)使其与远真角和贴面白表的联合记录渐近独立 | X56、[整块揭露](tilt/block.md)、[分位数扰动](tilt/quantile.md) | 揭露用 H，联合版加 W。开闭不带簇号，未给全角条件分隔 |
| X85 | [逐点弦长](pin/window.md)的无场最坏协方差由固定方向线性磁窗达到。[任意秩加噪表](pin/vector.md)在真钉扎和高斯历史下估计与外端的总变差。[整块交换](marked/swap.md)可用交换前的两份余图 | X57、X60、[两组实源](screen/mixed.md) | 有限图。仍须计入各点振幅及噪声代价 |
| X86 | [固定秩无噪声读数](winding/measurable.md)使单盒检验在六面线性测量的任意有界函数上成立。[滤波表](winding/filter.md)及[局部非线性和](ports/whole.md)处理另两类测量 | X62、X66、[局部正则化](winding/regular.md)、[整层投影](ports/band.md) | W、H 足以用于固定秩结论。仍缺任意秩非线性读数 |
| X87 | [正场穿带](arm/annular.md)在 $s\log(2+s)$ 的长度上指数屏蔽。[硬孔转角](arm/turn.md)及[体窗上盖](erasure/weak.md)把给定外部时的[横簇质量](arm/chamber.md)压到路径接触 | X61、X73、[多处必经盒](report/pivot.md) | W、H，要求同轴非负场。另有无 H 的[弱端时间矩](wire/pair.md) |
| X88 | [确定格表](isolation/common.md)同时承载共形和唯一性所需的外微分。[平均删位](isolation/erase.md)、[四阶估计](isolation/fourth.md)将奇值要求归到[一次随机揭露](isolation/budget.md)的预算，允许[稀有例外](isolation/exception.md) | X75、[给定真场的次数](kelvin/walsh.md)、[早段估计](isolation/early.md) | 保留两处各自的其余条件。尚缺大前缀远处的有号协方差算子界 |
| X89 | [双锥角差](coboundary/packing.md)沿[移动磁词](coboundary/moving.md)有大范围下界。[截锥谱序](coboundary/order.md)与[实投影](coboundary/hardy.md)使[一枚正欧氏时间点](coboundary/heat.md)的两次实投影上界足以推出共形 | [截锥几何](coboundary/parabola.md)、[质量乘子](coboundary/multiplier.md)、[模带](modular/strip.md) | 无接触纯幂二点，$1/2<\Delta<1$，无需高阶尺度律。所需上界尚缺 |
| X90 | [角动量碰撞](action/circuit.md)与[模四测量](action/quarter.md)检验真实平面上的缺口。[逐点相位](action/rotation.md)受多档二次量约束。[批量检验](modular/batch.md)接[近光模能量](modular/graze.md) | X74、[时间零平面](../ising-ii/plane.md)、[压强均值](entropy/mean.md) | 碰撞为有限图。近光结论用 W 及压强前缀均值，未给截锥的投影上界 |
| X91 | [真格类空消去](atlas/layer.md)给[辅助质量的抛物面支撑](atlas/parabola.md)。[六条平方边](stress/domain.md)上可独立考察[短边的类光导数](stress/lightcone.md) | X54、X69、[交叉谱](atlas/lattice.md) | 辅助支撑无须 W，短边极限使用 W，仍缺贯穿与低频控制 |
| X92 | 在高斯备选列上，两层真空的[宏观圈逐圈相同](zero/match.md)，连[访问次序](current/order.md)也受限。[各开迹的占据](zero/remainder.md)与余圈独立 | X72、[小圈时间](zero/dust.md)、[宏观密度](current/density.md) | 匹配用高斯、盒内二点强 $L^2$ 与指定小胞条件。未排除高斯备选 |
| X93 | [真实余图的面条件](row/surface.md)同时处理首越和首入。[首越后的一跳](endpoint/flight.md)在边界高斯备选列可直接考察 | [首入](row/pass.md)、[占据](endpoint/occupation.md)、[长区间备选](endpoint/flat.md) | 未证面条件。首越后一跳使用二次普通历史和极限二点的全空间比较 |
| X94 | 以[开迹总数投影](conductance/variance.md)及[删圈亲和度](antibubble/affinity.md)检验齐次场下的交点损失。另一端可在[顶点覆盖](saddle/cover.md)外用[有限个非负高斯方向](saddle/gaussian.md)补偿 | X70、X71、[单点交叉接合](conductance/contact.md) | 有限图，仍缺无界秩比较及临界正场上界 |
| X95 | [两色有序耦合](paths/color.md)使[高频差](paths/rigid.md)的要求放宽。[任意后选两端的子式](kelvin/minor.md)按严格超一次幂控制平均秩一余项 | X59、[条件符号](kelvin/soft.md)、[无标交比](channel/neutral.md) | 前者要求符合给定正性的两律耦合，后者要 H、全部振幅及端内开闭。均未给无条件两律耦合 |
| X96 | [完整壁的间歇试读](fractal/block.md)与[逐带撤剂量](fractal/series.md)使[中等精度壳](fractal/near.md)在磁化率单位只需对数幂的精度。两端取全部真角 | X73、X80–82、[缓冲区](fractal/buffer.md)、[小盒中等剂量](arm/nearly.md) | W、H。误差为对数负幂，精度仍随格距改变 |
| X97 | [逐层回推](tilt/iterate.md)使精度与格距无关，给单盒磁恢复 (P)。由[两道硬端](transmission/radius.md)得 $\lambda_2=D_2$ 和一荷硬端的两侧倍率 | X79、X96、[端点补读](tilt/gaussian.md)、[固定剂量的长度比](marked/slab.md) | W、[固定剂量正场检验](winding/replace.md)，后者已给 [H](surface/warm.md)。精度与误差仍有关 |
| X98 | 通过[预置白表](fractal/white.md)、[补壁](fractal/fill.md)和[整壳积分](fractal/fisher.md)，可按[尚存的条件信息](fractal/gain.md)计费。[独立分段](fractal/cascade.md)得任意负幂，亦适于[外部删边](fractal/local.md) | X96、[带壁单根](witten/lattice.md)、[终端等距](tilt/information.md) | W、H。比值 $N$ 至少为格半径的对数幂，精度只需 $N^{D_2-2\Delta+\epsilon}$ |
| X99 | [贴着真角边缘的两张白表](separated/raw-touch.md)在任意预置白表下以普通桥回避计费。[局部密度](separated/raw-density.md)允许另有交错的稀疏真角 | X80、[外壁](separated/raw-wall.md)、[最近真角](separated/raw-needle.md)、[稀疏真角](separated/raw-screen.md) | W、H。贴边的代价依赖已知集合的外邻域体积，交错的点表另有间距限制 |
| X100 | [信息密度矩](transmission/cost.md)和[穿带已知真角](transmission/plate.md)使[两端补读](transmission/notch.md)允许已知真角和白表横穿两端。[多层分隔](transmission/ramp.md)在格距无关的精度下给全真端误差小于任意指定负幂 | X97–99、[薄片接线](separated/plate.md) | W、固定剂量正场检验。已知真角为固定个轴向长方体。各带强度独立微调后取平均，尚无统一强度结论 |
| X101 | [一枚磁字母](replica/letter.md)、[稀少真壁](replica/mixed.md)和[弱磁读数](replica/weak.md)用有限磁词支付整盒信息。[原格壁两侧都有白表](tilt/halo.md)时也有相应的多项式预测差版 | X79、X81、[真端谱](separated/raw-wall.md)、[消矩信息](replica/detail.md)、[去首荷](witten/gap.md) | W、H。极限磁盒或先固定长度比和剂量再送格距。后一个真角版本要 (P) 及局部小精度 |
| X102 | [真实条件变差的放大](gradient/tower.md)及[局部得分梯度](gradient/local.md)只须定性单段小量。在 (P) 下，[随机留孔](gradient/mask.md)直接给两端白表任意幂。[第二轮双根](gradient/cross.md)与[第一轮配对](gradient/latent.md)保留真实保护带 | X101、[截断秩一核](gradient/chain.md)、[磁盒回避](gradient/avoid.md)、[运动得分](paths/motion.md) | W、H。放大用文中单段条件。随机留孔及两轮用 (P)，还缺第一轮得分给定真场后的均值估计 |
| X103 | [小孔两侧加读](gradient/perforate.md)后，按两份独立标尺交替升阶，[整盒特殊共形 Fisher 信息](gradient/volume.md)至多为体积阶，含全部边缘 | X102、[多项式漂移](paths/motion.md) | W、H、(P)。保留随机空胞表，未给共形所需的配对小量 |
| X104 | [原格真角覆层](isolation/atlas.md)、[独立层和共同创新](isolation/fork.md)及[后验速度矩](isolation/bootstrap.md)把[三扇区迹](isolation/trace.md)所需的估计降到[逐点白表同层匹配](isolation/full.md)。允许[逐带独立强度](isolation/mark.md)，由此可[直接给共形](isolation/sector.md) | X88、[三形式](hodge/cycle.md)、[储备高斯](isolation/noise.md)、[分歧计数](isolation/visit.md)、[投影](isolation/project.md) | W、H、(P) 和所列局部条件总变差门槛。X100 给胞宽任意负幂，但门槛本身也依赖胞宽，尚未达到 |
| X105 | [原格差分](paths/lattice.md)和[平滑投影](paths/slide.md)给白表运动得分以多项式界，公共平移得分有严格负幂。[临界迹](paths/critical.md)趋零的表仍能从三次项[恢复全部磁窗](paths/moving.md)，并检验[特殊共形响应](paths/probe.md) | X78、[两根估计](entropy/long.md)、[三窗](paths/stencil.md)、[真实运动](paths/motion.md) | W。原格转动与伸缩得分尚无相同速率 |
| X106 | [固定旋转方向](fold/axis.md)可用每格一次实观测检验共形。[稀疏一位表](fold/letter.md)经[动窗融合](fold/fuse.md)把非共形传到[宏观相隔两根的条件交比](fold/coin.md) | X76–77、[弱色估计](fold/shape.md)、[白表得分](concentration/score.md) | W。后一检验不须揭露顺序，仍缺原格实际比较 |
| X107 | [整表的三次以上余量](entropy/third.md)及[给一侧真端](entropy/shade.md)的消矩估计控制与同协方差高斯的相对熵。另可在[交错真角和白表](separated/raw-mixed.md)中[单针换成有号磁窗](separated/raw-window.md) | X78、X99、[二点的长平移](entropy/radon.md)、[侧向估计](entropy/deck.md)、[孤立真根](replica/point.md) | 前者只需 W，间距与剂量依该文选择。单针比较另加 H、稀疏指数 $D_2<d<3q/(1+q)$ |
| X108 | [固定三次预测](ports/cubic.md)保留四阶累积量的熵主项，给出[局部四次参考](ports/quartic.md)。一组[纯四阶导数](ports/corner.md)还区分开壳条件独立和平板预测等距 | [消矩几何](ports/ratio.md)、[带根条件张量](ports/cluster.md)、[平移高矩](winding/translate.md) | W、H，高消矩且与外端有文中间隔。纯导数仅为辅助高斯模型，非 XY 反例 |
| X109 | [去首荷](witten/gap.md)及[整张白表](witten/reading.md)给完整真外壁下的[二阶余项](witten/density.md)。[一次两维后验](witten/statistic.md)保留对任意外部历史的条件信息至 $O(B^{-2(D_2-\Delta)})$ | X79、X81、[真角谱](separated/raw-wall.md)、[混合输入比较](transmission/compare.md) | W、H。先固定倍率 $B$ 及剂量再送格距，不要求 (P) |
| X110 | [自由硬角的非首谐波](winding/sector.md)按精度多项式上盖。[单盒信息](pin/single.md)可在强白表上[按位置平均](pin/average.md)，也允许[交错稀疏真角](pin/interleave.md) | [任意壁角](winding/axial.md)、[自由角](winding/stellar.md)、[固定位置预测](witten/lattice.md) | W、H，平均版有长度比及强度平均条件 |

## 普通桥的命中与正场检验

本节的 $g_r$ 是复点积轴值，$a_r=\sqrt{g_r}$ 是一荷磁单位，$\Gamma_r=r^3 b_r$ 是二荷时间单位。沿用 [W、H](#三维自由-xy-的结果与依赖)。**U** 记[有限自由环的固定剂量检验 (1)](winding/replace.md)，**$\Lambda_L(r)$** 记[外部可任意削弱时的普通桥命中常数 (1)](wire/hard.md)。$\Lambda_{\le t}$ 表固定 $L$ 下至半径 $t$ 的上包络。$H_0$ 表以 $\Gamma_r$ 除过的十倍盒停留时间积分，按未归一桥计。以下仍为研究推导，待复核。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X111 | [双弱端高矩](wire/pair.md)与[一访的空间分布](wire/root.md)给[相对低阶矩](wire/low.md)和[双窗磁损失](wire/loss.md)。归一时间 $Z$ 有 $\int Z^p\lesssim_p\int Z$，$p>1-\kappa$，某个 $\kappa>0$ | [双窗合并](fractal/diagonal.md)、[单端低阶](wire/anchor.md)、[严格二荷指数](endpoint/coincidence.md) | W。小窗留足完整邻域，不要求外端有绝对下界 |
| X112 | [先抽场路的保护](wire/field.md)允许把 X111 用于带非负纵场的横向路。[加一枚同向窗](wire/dose.md)使真实横向核的下降至少为归一一访乘剂量平方的常数倍 | X111、[正交场切线](arm/orthogonal.md)、[真实横路](arm/vacuum.md) | W，保护率有正下界，后一项还需当前磁化充分小。H 和适当局部场上界足够 |
| X113 | [中间正场的换端剂量](arm/nearly.md)至多 $(\log(2+r))^{2+\epsilon}$。[普通桥](fractal/series.md)给 $\Lambda_L(r)$ 的对数幂上界。[最大子盒时间](kelvin/budget-hit.md)给常数上界的充分条件 | X87、X111、[多窗接触](arm/array.md)、[删圈保护](fractal/protect.md) | W、H。充分条件可用相对矩阶 $p<1/(3-D_2)$，X111 暂未达到 |
| X114 | [逐档正锥占据](arm/cone.md)及[完整窗到弱端](arm/weakcone.md)给端部的真实时间幂下尾。[单侧迟返](arm/weaktail.md)在任意删弱外图只付一次对数幂，[未动管](arm/onepanel.md)允许预读前段后再测一层 | X111、X113、[固定端](arm/fixed.md)、[三点下界](amplitude/point.md) | 最初两项只用 W。迟返及有场或薄层应用加 H。未由带标记下尾得到全部贯穿的下尾 |
| X115 | [两臂共同命中](kelvin/twin.md)及[多盒](kelvin/constellation.md)在时间切口的两侧保留一份外端联合响应。[两枚辅助角](report/terminal.md)与[共同场点](kelvin/field-cut.md)处理同场的两个指定配对 | [普通桥多盒访问](report/route.md)、[硬端换窗](wire/hard.md)、[先到场点](pressure/ghost.md) | 共访幂用 H，时间单位及普通内点的额外一荷因子加 W。两条路径须保留真实配偶 |
| X116 | [按同向响应选阶](marked/aperture.md)和[逐层选盒](marked/layers.md)给一荷硬端换窗费用 $\lesssim_\epsilon\Lambda_{\le\theta r}^{1/2+\epsilon}$。[依次保留两条横路](tilt/mixed.md)给 $C_{Q_r}(x+y)\lesssim_\epsilon\Lambda_{\le\theta r}^{1+\epsilon}H_0$ | X112、X115、[高阶接线](smoothing/ladder.md)、[硬端换窗](wire/hard.md) | W、H，固定 $\theta>0$ 和充分大的完整邻域。双端幂若严格低于一即可在纪录上吸收 |
| X117 | [未钉端分别停下](erasure/stop.md)给[整端号表的条件总变差](erasure/pair.md)。[两处正场的互配](erasure/mixed.md)、[强轴多盒访问](report/orthant.md)和[初入余图](erasure/entrance.md)允许每端取一次 $\Lambda_{\le\theta r}$ | X61、X95、[未标号两端](kelvin/paired-end.md)、[有孔壳](report/cut.md)、[普通换端](wire/hard.md) | W、H。保留全部振幅和文中的实际同色记录，未得任意后验比较 |
| X118 | [逐层逐窗加场](screening/layer.md)给带宽 $R$、中间场 $(r^3a_r)^{-1}$ 下的透射上界 $C\exp[-cR/(r\Lambda_L(r))]$。在 W 下，U 等价于 H 和 $\sup_r\Lambda_L(r)<\infty$ 同时成立 | X112、[正场推柱曲率](surface/warm.md)、[两腿硬端替换](winding/replace.md)、[双腿合并](fractal/diagonal.md) | 指数界用 W、H。等价式未证明任一侧 |
| X119 | [未作时间加权的单环检验](screening/time.md)。在 W、H 下，U 等价于两端同强硬化、带内无场的横向贯穿在 $\Gamma_R$ 单位无零时间原子。成立时弱端也有相对伸展指数下尾 | X118、[中间场总时间](axis/transit.md)、[删圈保护](fractal/protect.md)、X111 | 先送端强，后送盒宽，再缩短时间门槛。无标记下尾仍缺 |

## 从同一份报告到共形响应

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X120 | [有限自由图的分隔](transmission/finite.md)允许先删远边，在各自参考盒中得任意指定负幂。不同半径的互离盒在同一真样本上有局部误差乘积界 | X100、[有限图的局部稀释](fractal/local.md)、[分支删边](../ising-ii/annulus/twist.md) | W、U。私有壳参数独立。未涵盖嵌套盒或多时刻分别后验补样 |
| X121 | [同一张近常数平稳精度表](paths/height.md)在各尺度有任意次幂分隔。[局部卷积](paths/shrink.md)只改得分中被微分的信号，[整区增读](paths/increment.md)及其固定阶数据导数可裁去远报告 | X98、X100、X105、[两根估计](entropy/long.md) | 卷积仅用 W。分隔和裁剪用 W、H 及文中对数长度比，W、U 下可先送格距。按计划平均 |
| X122 | [恒定振幅整盒](gradient/uniform.md)的特殊共形得分满足 $\|S_N\|_p\le C_p N^{3/2}$，允许整张表任意线性收缩后加噪 | X103、X121、[逐次升阶](gradient/volume.md) | W、U。降级只传递得分上界，未消去第一轮得分与真磁词的配对 |
| X123 | [确定稀疏真角](winding/needle.md)可与整张白表同时用于[预测外壁的高次谐波](winding/porous.md)，保留原有精度幂 | X110、[同号导数正权](winding/polar.md)、[错配预测](witten/mismatch.md) | W、H，间距至少 $c\chi_r^{1/3}$。未给反向下界 |
| X124 | [三维消矩](entropy/axis.md)在每轴次数均小于固定数的矩为零时，给整表与同协方差高斯的熵界 $C n\lambda^{3+\epsilon}$ | X107、[一侧资料](entropy/shade.md) | W。同一尺度，旧资料满足文中单侧反射与间距条件 |
| X125 | [稀疏整角表](fold/raw.md)的[一格位移](fold/step.md)与[后验磁根](fold/root.md)给[两枚原格自旋的反演检验](fold/angle.md)。可在同一份基准数据上求导 | X20、X106、[星形覆盖](channel/angle.md) | W。非共形时有宏观分离的两根检出响应。未给响应消失 |

## 全格距选择的几何与等式场

沿 [Ising II 主定理](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/UniqueLimit.lean#L29)区分三步。平面几何给可用于选择的角势，角势斜率接近零时要识别磁极限，等式场的比较负责排除晚期访问不同极限。下表不以 W 作为选择 W 的输入。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X126 | [同高延伸](secant/extension.md)将直臂割线减完整条带率下界到正多边形扣周长的导数和两份非负条件互信息。[双向删角](secant/round.md)给任意平滑时间窗上的幂次余项 | X8、X46、X74、[长平带](modular/shelf.md) | 原格，按实际压强计费。正多边形的末端负部尚未消去 |
| X127 | [两份零点质量](secant/limit.md)在任何局部有界或按压强归一的根列上相同。若直臂总量已同完整条带率平衡，有限割线的极限差恰为零角原子的负值 | X126、[条带率紧性](modular/selection.md) | 先固定臂长取列，再缩短。总量平衡和原子的消失仍须证明 |
| X128 | [随局部压强选择开角](selection/transport.md)用同一物理时间窗和固定相对臂长给斜率下界，误差在晚期时间轴上一致小 | X74、[角输运](modular/angle.md)、[幂平均](modular/variation.md) | 该文的平滑压强包络有限。尚未证明割线在长时极限能支付全部条带率 |
| X129 | [同一物理试验](selection/endpoint.md)在割线下极限非负及共终上界下选到斜率趋零的轨道点。固定平静窗只须比较同场的端点 | X128、[角势正部](modular/top.md)、[访问条件](isolation/passage.md) | 包络及两个上游条件。取得 W 还需取等推出伸缩、同场端点比较、等式族的局部条件 |
| X130 | [带附加限制的相对配对](relative/README.md)给真实访问的两端比较。解析配对的存在性可用一个有限阶线性系统检验，另有固定两点的充分条件 | X9、[双向降维](isolation/reduction.md)、[加权原函数](isolation/weighted.md)、[Ising 实际配对](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/Report/Spatial/ActualRelative.lean) | 局部解析坐标、峰估计及驻定方向的配对等依原文。阶数依赖局部函数。未证 XY 实际互易 |
| X131 | [相邻三次的谱配对](relative/comparison.md)用基场的有限截止滤子给邻场的能量一阶位移矩阵及严格高于一次的二阶泄漏上界 | X45 的[位置割线](isolation/rank.md)、正矩阵测度 | 有定量割线展开。无需邻场谱隙，识别全带分裂时要求带秩不变。未排除多个能级的共同核 |

## 高斯备选与完整面

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X132 | [重配开迹的同步](endpoint/opposite.md)与[有势次序](endpoint/openorder.md)无需局部平方及普通历史。[余圈消去](endpoint/openmixed.md)、[四实色开链](endpoint/openmatrix.md)及[同向跨盒计数](endpoint/openmany.md)给有限时标和跳跃约束 | X92 的[余圈方法](zero/remainder.md)、[固定剂量](separated/stability.md)、[分离标记](endpoint/openrest.md) | 无接触、四磁 Wick 列。后组用某个正的普通历史指数，跳跃计数须共用同一乘积表。未证整条开迹为 Markov 或无跳跃 |
| X133 | [多帽交叠正性](current/cell.md)及[双面延拓](current/interval.md)给[六面直棱柱](current/cap.md)。取[同向附加窗](current/outer-probe.md)并按最后越界轴移入，得[全部盒外的有号预测](current/outer.md) | [镜合迹](zero/boundary.md)、[内图读数](current/cut.md)、[移入一帽](current/activate.md)、[分离解析图](../ward/flux/chart.md) | 磁高斯列，实际格胞二点平方局部有界，允许平方接触。中心测试非负，无须假定削弱图也是高斯 |
| X134 | [平面及两平行面](zero/local.md)上的有号预测允许实际二点平方和无界 | [分离矩](zero/pair.md)、[混合核](zero/mixed.md)、[正剂量延拓](zero/continuation.md) | 磁高斯列、任一正普通历史指数和极限二点局部平方可积 |
| X135 | [两根分开及逐图重选](row/adjust.md)保留真实余图的删点费用。[细线首达表](row/branch.md)排除任意切口直接沿用旧表 | X93、[顺序擦环](row/online.md)、[探针损失](row/drift.md)、[首达表](saddle/dispatch.md) | 未控制正系数重选的费用。完整立方体面的补偿仍开 |

## 一枚弱外端

对在 $Q_{4s}$ 内完整、外部可任意删弱的有限原格子图，令 $M_1(s)$ 为[单根硬端比较 (1)](screening/single.md#单根条件)的最小常数，$M_{\le s}$ 为其上包络。以下 $a_s^2$ 为全格轴向复点积，$\Gamma_s$ 同 X111。所有等价结论均固定 W、H。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X136 | [横色簇的逐盒质量](screening/single.md)将中间同向正场的屏蔽长度压到 $CrM_{\le r}$。U 等价于 $\sup_s M_1(s)<\infty$ | X117–118、[真实簇的体窗](arm/chamber.md)、[穿壳链](arm/annular.md) | W、H。每个小盒内只撤当地弱场，不能直接增大带有三个场标的全部内边 |
| X137 | [场路和真空圈的联合预删](pruning/field.md)保留删除记录。在远处时间势下，从任意弱点接到实际场的横路命中小盒，只须用一次 $M_1$ 换成同场横向核 | X112、[条件删圈](winding/soup.md)、[相位曲率](../lee/phase/rayleigh.md) | 预删恒等式为有限图，局部保护和换端按该文的假设 |
| X138 | [先后改两条真实横路](pruning/transfer.md)给 $\Lambda_{\le R}\lesssim_{\epsilon,\theta} M_{\le\theta R}^{2+\epsilon}$ | X111、X113、X115、X137 | W、H，固定 $\epsilon,\theta>0$。同 X116 的反向比较仍不足以闭合 |
| X139 | [一端完整的普通桥](pruning/window.md)以远离完整内窗的一道厚带作时间检验，$M_1(s)\le C(1+t)+C P_s(t) M_1(\lfloor\eta s\rfloor)$。在固定 $t$ 上越过一次门槛，即得 U | X118–119、X137–138、[内窗下界](arm/point.md) | W、H。$P_s$ 按本图二点除过，须对任意弱外端一致。X114 的端部正锥仍有内半径误差 |
| X140 | [同号实际配偶的一访](aperture/visit.md)给外环时间加权误差的严格次一次幂。原场另加按弱端二点安排的一组外环场 | X112、X115、X116 的[相邻阶费用](marked/aperture.md) | W、H。保留小窗处弱响应。无时间权时还缺下尾 |
| X141 | [两团分离预测](twoleg/shell.md)保持同一份双弱端响应。[不同宽度下的选阶](twoleg/balance.md)将命中比较化到自由小盒预测及全格磁窗的三项比值 | X115–116、[单份桥插入](marked/packet.md)、[分离盒](screen/period.md) | 分离估计用 H，选阶加 W。尚缺两团反射配对下界及相邻阶分离 |
| X142 | [高阶同号腿的加入比](column/packing.md)给弱磁化区荷数的负幂。用[单份实色路的边标记](column/edge.md)得互异贯穿路的阶乘矩 | [同号比](axis/shift.md)、[同号合并](amplitude/split.md)、[二荷指数](pole/exponent.md) | 标记恒等式为有限图。加入比用 W、文中局部上盖，无 H。贯穿条数尚有 $s^2 b_s$ 的幂损失 |

## 第一轮得分和三形式

以下为给定 W 后的共形路线。[三扇区](isolation/sector.md)和[薄格网](membrane/grid.md)用不同办法处理同一次全表响应。符号 U 同 X118。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X143 | [薄立方壳](membrane/shell.md)的真端条件互信息至多为面片数乘壳厚的任意负幂。[平面邻域上的得分](membrane/area.md)给面积与厚度的乘积上盖 | X120–122、[增读微分](gradient/cross.md) | W、U。先送格距，保留计划平均。得分的几何范围按各文 |
| X144 | [薄格网](membrane/grid.md)把第一轮的 Ward 配对移到体积分数 $O(N^{-1+\epsilon})$ 的表，误差 $o(N)$。[盒维小于二的磁迹](membrane/trace.md)可以无噪读出并有有界得分 | X143、[伸缩展开](separated/spectrum.md)、[二点闭包](locality/smooth.md) | W、U。格网剩余配对仍开。无噪声估计未达[单点芽](locality/tip.md)的上盒维数二 |
| X145 | [奇磁镜奇](mask/odd.md)对整壳外部得无对数的 $\Delta+1$ 指数。[接触区](mask/contact.md)改善格网厚度范围，[共用保护表](mask/splice.md)允许精确交换两份补样 | X143–144、[镜奇推开](smoothing/visible.md)、[固定奇磁词](atlas/odd.md) | 首项仅需 H 和无接触纯幂伸缩场，$1<2\Delta<2$。应用用 W、U，仍余共用表得分 |
| X146 | [单位体积 Fisher 信息](membrane/density.md)有极限 $\rho$，恒定精度 $u$ 时为 $u^{1/(3-2\Delta)}\rho$。C 等价于 $\rho=0$，也等价于一枚半空间加读的磁根预测导数为零 | X122、X143–144、[平稳计划](paths/height.md)、[白表增根](gradient/cross.md) | W、U。尚未把体积上界改成严格小量 |
| X147 | [分层合并](isolation/forest.md)给按连通集同时舍去的粗胞数 $O(m+\sum_i\#T_i/L)$。[多时刻后验](clock/handoff.md)只在早一层的外表保留删边似然 | X120、[精度时钟](isolation/mark.md)、[高斯桥熵](exit/clock.md) | 几何本身无场论输入。后验应用用 W、U。仍须控制各时刻外似然的乘积 |
| X148 | [联合抽源](operator/collective.md)及[有号传播](operator/propagate.md)把强指数矩限于成团相关。[真实方向矩](operator/direction.md)给[对数损失版](operator/sparse.md)的第一项 | [分歧数](isolation/visit.md)、[多位置估计](isolation/pilot.md)、X120 | 传播为条件推论。仍缺跨时超额和成团相关的界。[有界度单位圆例子](operator/tree.md)说明抽象失配与局部方向界不足以给单时刻任意指数矩，边势不同于 XY |
| X149 | [局部双向抽样](sampling/kernel.md)允许分次越过固定幂的精度比。[高频补表与公共面](sampling/mesh.md)把三扇区移到[整胞改值的三余链](sampling/bridge.md) | X100、X120、[三扇区](hodge/cycle.md)、[高频投影](isolation/project.md)、[有界数据改值](witten/tube.md) | W、U，由 X97 有 (P)。若非共形则底表有非零配对及任意小的四维余项。尚未消去底表 |

## 平静窗口的取等与访问

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X150 | [正多边形变分](selection/polygon.md)、[尖端两点](selection/corner.md)与[凹凸角截断](secant/corner.md)给[方环恒等式](secant/ring.md)。平均条带与有限割线的差为闭口条件信息的增长率除以 $2\pi$ 加近展开角右导数的两倍 | X126–127、[前缀极限](selection/prefix.md) | 压强前缀均值下极限有限。两项均非负，未证明消失。近展开角只余一端与顶点距离相对趋零的情形 |
| X151 | [一枚指数核](selection/window.md)上的平均负部检验给同一非高斯复返场上的平衡、零角无原子、角作功消失和一列平静窗 | X150、[复返实格距选择](modular/selection.md) | X150 的前提，检验未证。有号平均相等仍需排除局部抵消。未得到全列 |
| X152 | [未来侧的包络](selection/transport.md#用未来一侧的稀疏读数给共同上界)只需稀疏有界中心。[同场势差](selection/endpoint.md#同场的势差只需遗漏任意小的一列数)可容许非零极限，只须遗漏趋零的一列实数 | X128–129、[完美子集](isolation/passage.md) | 仍需角势斜率下界、有界偏移稳定及同场端点与访问输入。未推出实际势差有空隙 |
| X153 | [平静轨道的过去](fixed/past.md)将伸缩识别限于白噪声不在过去闭包的场。[三档半径](fixed/kernel.md)按未来单侧反演，使平静窗的一套试验给每个半径的有限磁读数预算 | X128–129、[直臂接触](modular/contact.md) | 第一项保留非白不动场、端点及访问条件。第二项按该文的平静列、条带费用及强实现。尚缺同一网络上的饱和与取等 |
| X154 | [两次局部重抽](relative/band.md)把有号分隔接到真实两盒的强核。[方差校准的有限字母更新](relative/step.md)在邻近等式场的访问中给出端点的弱拓扑表示 | X130 的目标、[匹配白化](pressure/matched.md)、[分离核](pressure/kernel.md)、[最低磁层](stress/fusion.md) | 用各实现列的二点上盖、局部重抽及基场的共形和谱条件。此处不能预设 W。仍缺解析坐标和驻定互易 |
| X155 | [树上两团分离](current/outer-tree.md)给[完整盒外的有号预测](current/outer-local.md)，原格平方可无界。[少读一个外球](current/outer-gap.md)在非单质量时给固定正窗的严格差及首次出盒余图上的响应反转 | X133–134、[逆核分解](../non-gaussianity/branch/short.md)、[正障碍](../large-charge/positiveobstacle.md)、X135 | 磁高斯列，有正普通历史幂且极限单色二点局部平方可积。未把一般体积损失小量传到预先未知的停点行 |

## 单侧前缀与同号磁团的宽度

这里 $a_s=\sqrt{G(se_1)}$ 采用各文的点单位，$\Gamma_s=s^3 b_s$。U 仍是 X118 的自由环固定剂量检验。硬端费用 $M_1$ 见 X136。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X156 | [半盒判据](screening/half.md)把 U 化为中心一根的比较。只在一侧删弱，缺点集的盒覆盖指数严格低于二、点数为 $o(\Gamma_r)$ 时，撤场体窗响应相对硬壳磁化不能趋零 | X111、X115、X136、[实际前缀](erasure/entrance.md)、[首入分布](report/orthant.md) | W、H。用同图撤场二点，缺点可以贴到中心的邻点。未取得下界 |
| X157 | [首入面](screening/face.md)与[硬壳增长](screening/growth.md)在同一前缀上给贴面覆盖指数小于一、局部稀疏和一整段二进层体窗亏损之和趋零。硬壳响应相对原场余程至多为半径比的 $2-\Delta+\epsilon$ 次幂乘常数 | X156、X111、[入面重拼](erasure/entrance.md) | W、H 且 U 失效的纪录反例。体窗平均小损失尚未传给指定入口那一行 |
| X158 | [按场压强损失排序](aperture/factorial.md)给同一普通桥触及多座盒的阶乘矩，多档数目按倍率负二次加权可取任意指数矩 | [实色路](arm/vacuum.md)、[串联](../lee/series.md)、[小接线](smoothing/pin.md) | 排序为有限图，覆盖数的幂用 H。两端另取磁单位用 W |
| X159 | [同号接场后留下的余图](pruning/residual.md)在 U 失效时可同时有正硬端曲率、任意幂小的体窗磁化及覆盖指数小于二的污染。臂数至多是所测倍率的任意小正幂 | X116、X118、X137、X158、[活动腿](report/gate.md) | W、H。U 成立则连同类确定余图也排除。正曲率不能直接换成未删图的响应 |
| X160 | [单面时间的相对高矩](hitting/plane.md)、[前缀的局部损失](hitting/history.md)及其[阶乘矩](hitting/budget.md)给[停后返回](hitting/return.md)。[变宽的管](hitting/tube.md)使截断后的条件均值有全部逆矩 | X111、X114 的完整管、[余图损失](row/loss.md)、[切开](arm/pause.md) | W，无需 H。给定到达步前缀，时间包括以后的所有返回。没有给首次穿越的下尾 |
| X161 | [任意弱外根的全阶格差](interior/regular.md)与[逐点时间](interior/visit.md)只付 $M_1(s)^\epsilon$。[逐档单侧下尾](interior/cone.md)及[固定点首达前缀](interior/prefix.md)以相同代价给真实首达前的下尾与单臂全变差逼近 | X111、X114、X116、X136、[全格单臂](amplitude/fresh.md) | W、H。多档下尾有内半径截止，指数不依赖 $\epsilon$。X139 仍要求离端整带 |
| X162 | [同号磁团逐腿换宽](twoleg/width.md)及[共同镜距](twoleg/height.md)把[双腿插入](twoleg/insert.md)化成同一镜面上的范数比与夹角，允许两团的宽度不同 | X113、X116、X141、[整数背景的大集合](winding/quorum.md) | 逐腿只需 W，插入加 H。还需异宽单位向量内积有下界，且相邻阶有足够差额 |
| X163 | [夹角与增量](twoleg/angle.md)用差荷行列式沿宽度传递。若各固定阶反射范数的相邻比有联合主幂，则 $\sup_s\Lambda_L(s)<\infty$，从而 U | X162、[角差谐波](smoothing/ladder.md)、[行列式](surface/determinant.md)、X118 | W、H。宽度比只需增至多对数。固定倍率先取极限还没有给该联合主幂 |

## 只留一组平行板或一条改值路径

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X164 | [两板之间的切向裁剪](membrane/slab.md)将 X144 的三向格网改成[一族平行板](membrane/plane.md)，可带外框。带框时只剩单板和相邻两板的交错和 | X143–144、[硬角旁两张白表](separated/raw-touch.md)、[薄层](separated/plate.md) | W、U。整组可以撤框，单项还须给定同一外框 |
| X165 | [单张板的法向得分](mask/plane.md)与宏观磁词的配对多出厚度比的平方根。若板数与厚度之积至多 $N^{1/2-\delta}$，可消去不带框的全部单板项 | X143、[整层 Markov 性](../ising-ii/plane.md)、[镜面预测](separated/plane.md) | 真磁镜奇读数只需无接触的幂二点及相似律。带噪应用用 W、U。没有消去两板相互作用 |
| X166 | [交换真磁场的局部内核](mask/slow.md)将第一轮配对限制在平均条件投影 $K$ 的 $1-K\le N^{-2+\xi}$ 谱段，$\xi$ 可任意小 | X97、X144–145、[真磁开带分隔](entropy/domain.md) | W、U。测试窗互离。尚需慢谱上的配对小量 |
| X167 | [一轴绝对值和任意弱白表](operator/axis.md)恢复两色磁窗。连续极限只需一色白表和与该色不共本征轴的二荷分量。[振幅给定后的协方差](operator/posterior.md)在真实白表上有 Hilbert–Schmidt 小量 | [真二荷反号降阶](pole/lower.md)、[联合磁矩](integrated.md)、[密度导数](isolation/likelihood.md) | W。仍保留振幅信息，不是单色白表本身的恢复 |
| X168 | [两个互斥稀疏集](operator/selection.md)保留两色磁窗，白表精度省严格幂。[全图无标号簇](operator/divide.md)的恢复阈值为 $vN^3\sqrt{G(Ne_1)}\to\infty$。[局部开闭](operator/cluster.md)可替换真实后验协方差的两端 | X167、[六点交换](pole/gram.md)、[截断簇数](risk/truncated.md)、[穿越体积](erasure/thin.md) | W、H。阈值必要性只用 W。无标号分区须包括所读点在全图的连接 |
| X169 | [同档高水平外似然](clock/level.md)足以给多源传播所需的跨层超额估计，严重度 $n$ 时每层只开至多 $n/\log^B n$ 个孔 | X147–148 | W、U。同一高水平在多层同时超标的频次与成团相关都待控 |
| X170 | [单边提升](sampling/lift.md)在改变分格时与边界交换，仍只用固定条边。[同一末点](sampling/path.md)把共形归到一条有序路径的条件核变差权。[单步](sampling/edge.md)有任意预定多项式空间衰减 | X149、[平稳计划](paths/height.md)、[多区域估计](exit/many.md) | 提升为有限核恒等式。共形应用用 W、U，路径总权某个 $p>1$ 阶的多项式界未证 |

## 从质量算子和光面能量到共形性

以下以 $\mathfrak B,\mathfrak C$ 表[正半径算子笔](modular/pencil.md)的线性项和常数项。它们在原文记作 $B,C$，与四点应力系数、共形目标分开。下列推导在 W 下进行，无需先有 U。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X171 | [外楔交的解析嵌入](atlas/causal.md)在正半径上有[二步虚移式](atlas/pencil.md)。[一次项](modular/shape.md)保持标准化的光面能量分布 | X89、[光面测度](action/moment.md)、[精确速度](action/speed.md)、[闭算子笔](modular/pencil.md) | W。只给形式交换。一次磁空间可能在零半径有投影 |
| X172 | [贴边质量窗](atlas/edge.md)及其[全部形状](atlas/limit.md)测到[整锥模谱偏移](atlas/cone.md)。[逐频下界](atlas/lower.md)给非共形时每个质量频率上至少 $c/(1+\lvert\tau\rvert)$ 的缺损 | X171、[质量高频](coboundary/mellin.md)、[整锥分解](modular/cone.md) | W。真实内截锥与外楔交的极限未必相同 |
| X173 | [圆周能量](atlas/detector.md)与[角能量及模谱的联合律](atlas/spectrum.md)给每个形状事件的详细平衡。[双磁腿](coboundary/atom.md)可在能量形式的对偶上定位 | X171–172、[光面贴近](action/contact.md)、[模漂移](modular/drift.md) | W。前项在外楔交极限的标准部分上，双腿定位未给 Hilbert 空间本征向量 |
| X174 | [混合交换子](action/diagonal.md)及[有限光面段](modular/segment.md)给[单点场的向量性](atlas/vector.md)。加[二进压强均值](modular/density.md)后，零半径标签空间有限维且只含零质量 | [单点高斯场](modular/weyl.md)、[几何模作用](action/pair.md)、[原格压强](entropy/mean.md) | 前项可用无接触纯幂二点与该文磁网假设。后项用 W 与压强前缀均值界，H 足以给此界 |
| X175 | [带频率权的逼近](modulus/approximation.md)用一次向量的零半径投影及 $\mathfrak B$ 上盖整锥缺损。[Gamma 商](modulus/gamma.md)和[实边谱隙](modulus/gap.md)给强交换时偏移与一次项的谱关系 | X171–174 | 逼近只用 W。谱隙论证还需强交换及一次无零径漏失。下文另行处理零径 |
| X176 | [单点高斯空间上的漂移](modulus/dilation.md)只伸缩横坐标。[正半径上的强极限](modulus/sum.md)使各标签的伸缩谱相加。零径有正质量分量时，$\mathfrak B/2$ 必有覆盖实轴的绝对连续谱 | X171、X174 的高斯场、[倒置振子](modular/oscillator.md) | 漂移用 W。后两项还需[算子核心条件](modulus/sum.md#附加的算子条件)，未假定整个理论都由高斯场生成 |
| X177 | [远置的楔算子](modulus/spectator.md)把正半径紧段上保持质量形式，提升为与质量全局强交换 | X171、[横向聚簇](modular/fiber.md)、[质量的有限传播](modular/pencil.md) | W，限于该文规定的保真空及光面变量的楔自同构 |
| X178 | [两个充分条件](modulus/criterion.md)分别推出全阶共形。其一为 $\mathfrak B$ 在 Hilbert 范数中有界，其二为 $\mathfrak B,\mathfrak C$ 有满足共同域约定的强交换自伴实现 | X175–177 | W。无需压强界、正场检验或谱隙。两项均未从 W 得到 |

## 平静轨道上的一枚轴窗

这组不以 W 为前提。「平静」按角势在越来越长的访问段上的条件定义。轴窗的角上界、端点及访问假设都是尚待验证的选择输入。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X179 | [相切圆帽的替换](secant/cap.md)与[单臂作功](secant/work.md)给[双肩公式](selection/work.md)。条带缺额 $x-y=n_*+p_*$，$2\alpha=p_*+j_0$。平衡使方环闭口和双肩力的平均增长率都为零 | X150、[轮廓变分](modular/fillet.md)、[局部费用](selection/polygon.md) | 局部式为原格。平均取压强前缀均值有界的长前缀。零角质量 $j_0$ 仍须消除 |
| X180 | [快速缩角](selection/disk.md)使实角势及随动斜率都可改用圆盘余项，弧长仍按幂增长。在固定臂长割线下界及圆盘共终上界下可取平静段，消去短臂损失 | X126–129 的选择、X153、[半圆盘](modular/trapezoid.md) | 缩角估计不要求压强均值。另需圆盘的同场端点比较，不能套用固定实角的结果 |
| X181 | [直臂熵的凹极限](fixed/pulse.md)满足 Ising 的有限直臂律。可将脉冲增长改成两条八段路径的单边比较 | X153、[Ising 直臂](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/SweepArm.lean) | 同一移动半径抽取，饱和还需运动臂、反向替换的局部性及八段符号 |
| X182 | [任意聚点的整向量](fixed/entire.md)给 Gevrey 阶 $1<\sigma<2$ 下的 $n$ 点词界 $C^n(n!)^\theta$，$\sigma/2<\theta<1$。磁酉与伴随可在原格局域强实现 | G1、X7 的热隙估计、[词的重构](../os/time.md) | 方差单位下任意聚点，允许二点混合接触，不必已有两端严格幂 |
| X183 | [单轴窗读数](fixed/axis.md)给全部聚点上的连续有界量，角上界下沿伸缩严格增加，例外只有纯白及无接触纯幂二点。[全词的同一窗](fixed/word.md)在 $1\le2\Delta<3$ 给纯幂场的共形性 | X182、[轴谱](modular/axis.md)、[单窗正差](modular/one.md)、[类时相位](modular/phase.md) | 前者只需一次空间 (2) 的单侧极限，后者在 $1<2\Delta<3$ 要求全词 (1) 的 $O(a^{-1/2})$ 余量。两项的实际输入见下文共形不动场一节 |
| X184 | [两次排除下降](fixed/order.md)只在真正伸缩不动场上要求同场端点和局部访问。结合 X183 得 W 和全阶共形的条件路线 | X129、X152、X183、G2、[完美集访问](isolation/passage.md) | 要求整段平静集上的两项轴窗输入及该文的势函数、端点和访问条件。允许非复返过渡 |
| X185 | [一只镜像盒的奇分量](relative/step.md#一枚奇分量就足够)可给实际尺度步。[基准实后验](relative/chart.md)把解析紧更新限于一张边界的累积量，实际访问只在入口要求强规格 | X130、X154、[Ising 实际更新](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/Report/PolymerActual.lean) | 保留共同谱隙、零阶相容性等条件。辨认同规格终点可另给反向后验误差。未证原格后验估计、单位圆谱分类及驻定互易 |
| X186 | [预定格点起点](current/outer-point.md)仍有正体积比例的终点给余图行反转。[厚壳弱报告](current/outer-signal.md)在每个紧内点上严格胜过任意漏一只盒外球的线性预测 | X155、[有噪预测](../continuity/noisy-path.md)、[预测的 Ward 式](../continuity/predict-ward.md) | X155 的高斯备选列且磁谱非单质量，报告强度 $A/R$ 中 $A$ 充分大。尚未排除这些列 |

## 从 W 探索柱曲率

采用 W 及轴上点单位 $a_s^2=G(se_1)$，这一组尚不要求 H。前五行中，$h$ 为齐次正场，$m=M(h)\asymp a_s$，$m\le\epsilon_0a_s$。$U_h=E_h z_0^2$ 是二荷读数，与正场检验 U 分开。写 $q_h=hms^3$，$\chi=m/h$。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X187 | [实际交点的总时间](antibubble/tail.md)、[四次交替](conductance/alternate.md)和[分支下尾](conductance/branch.md)控制交点的四条分支。过大磁化率下，两次配对的同终点量趋零 | X71、X94、[同盒两迹](conductance/block.md)、[净荷](pressure/net.md) | 四条分支各自的下尾无需 $q_h\to0$，同终点消失需要 |
| X188 | 按条数抽场端开迹，[归一总时间](antibubble/exponential.md)趋均值一的指数分布。[同一标号的两次配对](antibubble/difference.md)在相同配偶下时间差趋零，配偶不同时为双边指数 | X71、X94、[配偶概率矩](../lee/partner.md) | 平方和小量，$q_h\to0$ 足够。时间差取磁化斜率的聚点，未定两条时间的联合律 |
| X189 | [横向余量](conductance/excess.md)给 $\Theta_h=hm\sum_i E_h[\sin(2\theta_0)\sin(2\theta_i)]/U_h^2\ge4$。磁化对数斜率有正下界时严格超过四。[同层和跨层接合](conductance/crossing.md)在 $\Theta_h$ 有界时二次接近 | X187–188、[远端响应](antibubble/remote.md) | $q_h\to0$。尚未由接合量的比较消除严格超额 |
| X190 | [纯荷匹配](pulse/matching.md)与[纵向中心化](pulse/center.md)处理双层耦合。[实际交点的两条交替弧](pulse/arc.md)都趋长，且[加铁磁竖边的同点二荷](pulse/vertical.md)横向解耦 | X187–189、[单层配对](arm/pairing.md)、[逐段撤边](../dimer-hit/bulk.md) | 匹配为有限图。交替弧和解耦用 $q_h\to0$，竖边强度乘 $\chi$ 限在 $[0,1)$ 的紧子集 |
| X191 | [单端交换](pulse/exchange.md)在任意余振幅上处理稀疏时间。[一份实色场路](pulse/path.md)在按时间取样后，总时间均值至多 $C U_h/(hm)$ | [场端分数阶时间](conductance/duration.md)、[实际标记](arm/pairing.md) | 同上齐次场，$q_h\le1$。与 X188 的两份图不同，还缺根圈贡献 |
| X192 | [同号多项式的真空范数](column/norm.md)和[无界曲率纪录的低能投影](column/projection.md)排除一类低能见证。荷 $k\asymp T$、能量 $\le Ck/R$ 时，相对投影范数至多 $e^{-c k\log k}$ | X142、[单臂](charge/soft.md)、[留盒二点](arm/transfer.md)、[柱传递](../lee/spectrum.md) | $T$ 为标准柱曲率的无界纪录。稀疏表用 W，整层另需尺度 $R/T^{1/3}$ 附近的单侧齐次磁化输入 |
| X193 | [两组场的开路计数](column/terminal.md)用撤去一侧后的同号矩上盖下降阶乘。[一层真实场](column/field.md)在一段剂量范围保留 X192 的低能上界 | X142、X192、[逐荷鞍点](../large-charge/terminal.md) | 计数在有限图。自然剂量结论保留 X192 的齐次磁化条件 |
| X194 | [分散面窗](column/plane.md)给各阶矩，允许[非负径向级数](column/radial.md)上所有剂量保留 X192 的界。[混合腿](column/mixed.md)可加 $o(k\log T)$ 枚反号腿 | X192–193、[硬层归一化](../lee/spectrum.md) | 混合真空范数下界仅需 W。整带分散估计另用全尺度齐次磁化上界。尚未得到相对中性压强的反向谱权 |
| X195 | [低能带间的同号算子](column/spread.md)控制平稳双流在逐层变化的预定集合上的到访。附加齐次磁化输入后，面层平均点数为 $o(T^{1+\alpha/3}/a_{R/T^{1/3}}^2)$ 时到访的平均比例趋零 | X142、X192、[两层反转](../large-charge/spread.md) | W 及该文的无界纪录条件，$\alpha$ 为同号增益指数。双流与 X193 的单份场路不同 |

## 硬接线与全格磁团的指数比较

这一组在 W、H 下进行。$p_j$ 指伸缩场中 $j$ 枚同号磁腿缩成一团的主幂，$\lambda_j$ 指两道硬接线的第 $j$ 角谐波在原格上的最优一致衰减指数。两者极限次序不同，$\lambda_0=p_0=0$。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X196 | [面窗与体窗的首达前缀](interior/window.md)按真实响应加权后，单臂全变差误差没有 $M_1^\epsilon$。[迟返及首达前时间](interior/return.md)同样无损 | X111、X114、X161 的换端、[全格迟返](amplitude/first.md) | 固定起点版本仍可有 $M_1^\epsilon$。有内径截止 |
| X197 | [变宽的管与一枚磁腿](hitting/ray.md)、[近端时间标记](hitting/mark.md)在场矩的相邻阶选择中给任意远区概率窗的严格幂增益。[整带时间趋零](hitting/quiet.md)时，内部小盒的任意固定正比例磁损伤数也趋于零 | X140、X158、X160–161、[单盒预删](kelvin/budget-hit.md) | 前者的幂依赖固定阶数。后者先固定分盒倍率取短时间极限，再增大倍率。没有排除零时间的路 |
| X198 | [同号磁团的主幂](multiplication/exponent.md)在全部整数荷上存在，凸且超线性，$p_1=\Delta,p_2=D_2$。[中介窗](multiplication/lower.md)给伸缩场中每阶的双向常数比较和原格同号窗的一侧下界 | X162、X163 的夹角、[真实定向数](pole/gram.md)、[多端消根](smoothing/hankel.md) | 不要求共形。未给原格联合极限的反向上界 |
| X199 | [原格夹角损失的尾和](multiplication/transfer.md)若一致小，单阶有联合正规变化。[同一纪录上的宽度轮廓](twoleg/profile.md)给 U 失效的必要接触，每个充分高的固定阶都须有相邻比至多为倍率对数的时刻 | X113、X162–163、X198 | 只需一阶 $\lambda_j/j-\Delta>100$ 的相邻比统一快于对数即可得 U。尚未取得 |
| X200 | U 失效时，[重设硬壳](aperture/charge.md)与[首入避让](interior/entrance.md)给 $\lambda_{j+1}\le p_j+2-\Delta-\kappa$，某个固定 $\kappa>0$。[命中反向](screening/charge.md)与[中性两窗](screening/neutral.md)给 $\lambda_{j+2}\le p_j+2$ | X156–157、X196、X198、[两窗位置比较](comparison/lag.md#两种磁窗与原格接线) | $j\ge1$。只在固定倍率取磁矩极限。首入的软二点增益要求先切到同阶距离 |
| X201 | [平移磁团的镜面行列式](comparison/lag.md)给 $0\le d_{j+1}-d_j\le1$，$d_j=p_j-p_{j-1}$。U 等价于所有 $\lambda_j=p_j$，亦等价于 $\liminf_j (p_j-\lambda_j)/d_j<2$ | X198、X200、[两端软替换](wire.md#各换一端)、[差荷行列式](surface/determinant.md) | 不用反演。失败时 $p_j-\lambda_j\ge2d_j-3$ 对每个 $j\ge3$ 成立，差必趋无穷 |
| X202 | [移动中窗的多枚磁腿](aperture/slope.md)使 $\lambda$ 的下凸包按重数保留全部磁团增量。若只有[有限个额外斜率](comparison/extra.md)，数为 $r$、和为 $S$，则原指数最终满足 $\lambda_{j+r}=p_j+S$ | X198、X200–201、[硬端上的普通腿](report/increment.md) | U 失效必有至少两枚额外斜率。恰有两枚时 $S\le2$。未排除有限或无限的额外斜率 |

## 齐次小场的磁化尺度

以下只假设 W。仍取 $a_s^2=G(se_1)$、$b_s^2=K(se_1)$，$h_s=1/(s^3a_s)$，$U(h)=E_h\cos 2\theta_0$ 表齐次场下二荷磁化。$q_h=hM(h)s^3$，$\Theta_h$ 见 X189。X203–206 中取 $M(h)\asymp a_s$、$M(h)\le\epsilon_0 a_s$，$\epsilon_0$ 是固定小常数。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X203 | [两弱端的标记交换](pulse/pair.md)与[稀疏时间](pulse/sparse.md)将任意余图上的实桥时间归到低磁化体积、二点受损体积及三项指定配偶余量 | X191、[带标记的两端换序](../non-gaussianity/fourarm/pair.md)、[二荷严格上端](endpoint/coincidence.md) | $q_h\le1$。选阶使用 $2\Delta+D_2<3$ 的严格余量 |
| X204 | [普通桥与根圈的两种停时](pulse/damage.md)控制加权损失。结合[真实单桥的各阶时间](pulse/path.md#任意固定阶矩)与[根圈的吸收](pulse/bound.md)，得 $\Theta_h\le C$ | X191、X203、[同根触面](../continuity/real-wick.md)、[点积差](../lee/energy.md) | $q_h\le1$。先在固定场取周期极限。得到常数界，未取到四的等号 |
| X205 | [同层与跨层接合的方差差](surplus/response.md)在按 $\Theta_h$ 控制后，检验两层的重复配偶数，得到 $h\,\partial_h\log U(h)\to0$ | X187、X189、X190 的纯荷匹配、X204、[计数投影](conductance/variance.md) | 假定 $q_h\to0$ 的反例列。无需一荷磁化斜率有正下界 |
| X206 | [降场选择](surplus/selection.md)排除 X205 的反例列。$M(h_s)\asymp a_s$、$U(h_s)\asymp b_s$，两种齐次磁化的对数指数分别为 $\Delta/(3-\Delta)$、$D_2/(3-\Delta)$ | X205、[二荷定标](arm/calibrate.md)、[齐次小场幂](../large-charge/pinnedcharge.md)、[正场次可加](../lee/response.md) | W。X192–195 中齐次磁化的单侧条件随之满足。未给横向指数质量或硬壳响应 |
| X207 | [强场压强及最优积分上盖](comparison/source.md)在体磁场和单面磁迹上只需 W。对 $n=3,2$ 及 $\rho=n/(n-\Delta)$，有 $\log E e^{\Phi_n(f)}\le c_n\int\lvert f\rvert^\rho$，放大窗值后主项即右侧 | X206、X194 的[面场](column/plane.md)、[同向及转角](screen/tail.md)、[正场响应](../lee/response.md) | 允许 $L^\rho$ 双色窗。有限张不同面的主项可相加。未交换全格热力学极限与格距极限 |

## 一片光面上的高能检验

仍用 X171 的正半径形式 $\mathfrak B,\mathfrak C$，对应各文的 $B,C$。以下只以 W 为磁场前提。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X208 | [光向复制](copy/pair.md)将一组楔内移同时变成张量幂。[有限传播](copy/window.md)把光面读数开盒内的闭条件传到任意多份 | X171、[楔的光向谱](modular/fiber.md)、[光面热比较](action/cost.md) | 保真空且与光向动量交换。未要求一次形式有算子实现 |
| X209 | 在[一片开形状](copy/shape.md)上限于 $\mathfrak C[w]\le T^2$ 的单位向量。若 $\sup\lvert\mathfrak B[w]\rvert=o(T)$ 沿某列成立，便有全阶共形。[切开](copy/cut.md)和[动量积分](copy/focus.md)允许只在宽 $r_T\to0$、$Tr_T\to\infty$ 的一组指定读数邻域检验 | X171、X178、X208、[精确速度](action/speed.md) | 邻域中心满足该文的内点条件。未取得局部小量 |
| X210 | [弱交换子](weakform/operator.md)的形式上界给自伴核心。若对 $\mathfrak C$ 的相对形式界为零，则[质量形式](weakform/mass.md)与相应楔自同构全局强交换，故得共形 | X171、X176–178 | 只在 $\mathfrak C$ 的有界谱带上检验，常数须可统一。尚缺交换子估计 |
| X211 | 取 $H'=P_u$、$Q=P_{y^2}$，[二阶差](weakform/curvature.md) $Q[H'\xi]-\Re\langle(H')^2\xi,Q\xi\rangle$ 与 $H'[\xi]$ 之比的下确界，可只在一个光面小盒的高均值能量上读取。若至少为一，则得共形 | X171、X208、[图差](coboundary/mellin.md) | 指定非空谱盒。无需先给算子核心，单侧下界未证 |
| X212 | [漂移的对数平均](modulus/average.md)在弱极限保持全部形状谱。[角能量与零径的总和](modulus/sumrule.md)给出形式积分有限的充要条件 | X171–173、X176、[楔的区域包含](modular/drift.md) | 弱极限未必酉。总和等式允许两边无穷 |
| X213 | [形状测量](modulus/resolution.md)及[逐输出选相位](modulus/phase.md)用整档平均实方向误差和零半径漏失读出外楔交的贴边损失。两项趋零即得共形 | X171–173、X175 | 形状平方分割的总梯度有频率预算。无需图范数误差，仍缺实方向逼近 |

## 真面配对与两腿空间

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X214 | 在原格给定一张真整面后，$R^2$ 个贴面磁窗的[条件协方差算子](mask/covariance.md)期望范数至多 $C_\epsilon R^{3/4+\epsilon}$。[增读远表](mask/far.md)使单个局部预测的平均变化至多 $C_\epsilon R^{-9/8+\epsilon}$ | X111、[平板串联](separated/plate.md)、[真角旁的白表](separated/raw-touch.md) | W、H。报告为相对距离 $R$ 的逐点白表或法向分离时的真角，保留整面条件 |
| X215 | [源板抽样的双向条件增量](mask/current.md)与[平移公共外框](mask/frame.md)使单板项之和为 $o(N)$。每条缝只用同一份两真面反对称核，配两侧磁词的交错乘积 | X164–165、X214、[镜面预测](separated/plane.md) | W、U。核可先于测试选定。在含源的两侧上的有号总和仍须压到 $o(N)$ |
| X216 | [每格一枚互离窗](membrane/point.md)及[每格一位](membrane/bit.md)检测第一轮响应。非共形时一位表的 Fisher 信息为 $m^{(3-\beta q)/(3-q)+o(1)}$，$q=2\Delta$，窗宽 $m^{-\beta}$。[临界剂量](membrane/walsh.md)与整盒白表得到同一常数 | X122、X146、X164、[打包](packing.md)、[全阶位置差](gradient/regular.md) | W、U。间距 $1/m$，一位版 $1<\beta<3/q$，常数比较取足够小的对数幂剂量 |
| X217 | [两磁窗的 Casimir 余弦传播](pairball/wave.md)使平移端点泛函在一段非零时间上保持常值 | [原格平移检验](energy/casimir.md)、X7 的热隙 | W、H、分离四点共形。有效时段受两磁窗的可移动范围限制 |
| X218 | [平面最低权分解](pairsector/plane.md)把带迹应力与两磁腿的混合三点写成[双变量指数和](pairsector/endpoint.md)。一枚单侧极限归一化后仅取零或一，取一恰为 C | X97 的单盒条件、[带迹应力](separated/sensor-ward.md)、[四点升级](mirror/scalar.md)、[外幂](stress/volume.md) | W、H、(P) 及分离四点共形。不使用高阶反演。未排除零值 |
| X219 | [平面 Gram](pairball/plane.md)给混合系数的二进块上界。[实线段条件](pairsector/segment.md)与[一枚平移通量](pairball/flux.md)给原函数的 $q\,t\log(t)/(2\pi)$ 项 | X218、[刚性通量](separated/sensor-ward.md) | 同 X218。两文的原函数相差一个总负号。未将对数系数传到单侧极限 |

## 单尺度的平面比较和实际访问

这一组不预设 W。仅在所列估计中使用压强及其提供的有限代数逼近。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X220 | [交替凸凹条带](cofinal/strip.md)按弧长支付直条带熵率。[相切盘](cofinal/board.md)将圆盘扣周长余项上盖为本盘与同排分离圆盘的互信息 | X8、[平面熵率](modular/trapezoid.md)、[两张稀疏网格](../ising-ii/area.md) | 原格转动、平移平均。无需压强均值 |
| X221 | [一次加倍](cofinal/trace.md)及[单一周期尺度](cofinal/scale.md)使无界多边长上零绕数概率的一致正下界足以给 X180 的圆盘共终上界 | X220、[周期绕数](../ising-ii/winding.md)、[热隙坐标](action/direct.md) | 还缺该概率下界或一列有界压强余项 |
| X222 | [同向相切](secant/join.md)和[单边截角](secant/line.md)给[尺度和角的联合极限](secant/delay.md)。令 $u,v$ 分别为长度和角倒数的归一对数，则零角部分由 $u+v\le1$ 的质量经 $(u,v)\mapsto(u+v,v)$ 给出 | X150、X179、[角力](modular/force.md) | 前缀均值在所选末端有界。按极限前的时刻切分。未证零角部分消失 |
| X223 | [接触代数上的有限输出](fixed/matrix.md)给链式公式及四模上盖。[一侧预算](fixed/transfer.md)把有限臂试验接到同一份熵差 | X153、X181–182、[带权压强下的逼近](equality/phase.md) | 接触代数需沿实现列的带权压强或局部有限矩阵逼近。传递另需局部弱取等及正确的试验下界 |
| X224 | [半面薄口](armmotion/window.md)给厚宽比乘局部费用的条件信息上界。[固定横宽的长词](armmotion/growth.md)足以消去 X181 的八段差 | X181、X223、[凹凸角](secant/corner.md) | 原格薄口按方向和格胞平均。连续应用及长词还需弱定位、局部费用、续臂单调与实际切口条件 |
| X225 | [有源半群](fixed/source.md)给磁场的能量带算子界。[虚源补偿](fixed/contact.md)在任意方差单位聚点上给 $\lvert E e^{i\Phi(f)}\rvert\le e^{-c_0\|f\|_2^2/2}$ 及有序矩阵收缩 | G1、X182 的反射空间、[接触分解](../os/field.md) | 能量带界用分离二点的远端可积性。虚源界无需此条件，$c_0$ 为二点接触质量。未断言可分出独立白噪声 |
| X226 | [一次访问内的端点](selection/endpoint.md#只比较一次访问内的端点)只须比较整段留在邻域中的两时刻。[细盒压强相消](relative/pressure.md)给同规格辨认的实方向检验 | X184–185、[完美集访问](isolation/passage.md) | 仍要局部访问条件。压强法的平均一阶版要求更新导数没有体积本征值 |
| X227 | [高斯格胞的增益与终点](relative/gaussian.md)给另一种实际尺度步。用远壳和铁磁增边，连续同规格可辨认两份等式场 | X130、[格胞精确求和](isolation/adaptive.md)、[接线损失](stress/hole.md) | 终点需 H 或两条实现列上的小接线趋零及根条件的连续版本。仍缺实际强坐标、单位圆谱分类与互易 |

## 带权真壁与逐胞改值

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X228 | [振幅和白表共享的信息](operator/information.md)至少按格长正幂增长。给全图无标号簇时，信息量与 $(N/R)^3$ 同阶，$v V_R\asymp1$。连续二荷一色与白表一色的联合律和边缘乘积互相奇异 | X167–168、[白表矩](arm/moment.md) | 离散量级用 W、H。连续奇异性只用 W，方向取该文的非退化组合 |
| X229 | [两道真壁](operator/wall.md)背向各切一次，在同一权空间给出逐荷 Hilbert–Schmidt 估计。首荷以两枚真磁腿投影后，在多对数倍率上有幂降。[多壳筛位](operator/detect.md)的漏失均方误差至多 $\exp(-c\log N/\log\log N)$ | X168、[硬端模板](report/wire.md)、[两次切口](smoothing/collar.md) | 逐荷估计用 H，磁归一与筛位加 W。另有 U 时筛位有严格幂降 |
| X230 | [真壁二阶子式](operator/minor.md)给出 $\lambda_j<p_j\Rightarrow\lambda_2+\lambda_{2j}\le2(\lambda_j+p_j)$ | X198、X229、[单镜面到壳](screen/crossbox.md) | W、H。对删弱图另有同图子式平方和界 |
| X231 | [多尺度四臂的指数矩](density/forest.md)给[共同删边图的密度插值](clock/patch.md)，改动数的局部增长维数不超过 $2\gamma$ 时，远真角边缘有逆密度 $1+\epsilon$ 阶矩 | [多处四臂](charge/core.md)、[小接线](smoothing/pin.md)、[删边比较](smoothing/collar.md) | H，$\gamma>1/2$ 为小接线指数。每片最细改动需有界，尚未覆盖完整二维切口 |
| X232 | [多源预算](operator/sparse.md#多源只需检查到对数幂)只需在严重度 $n$ 上测至多对数幂个源。[星形链](sampling/star.md)擦去旧胞后单次移动在二阶收缩，[逐胞填充](sampling/chain.md)只检验四维上端及一阶面 | X169–170、[多段分隔](transmission/ramp.md) | 星形链为有限表。共形应用用 W、U。尚缺跨层保留保护圈的分支数及所弃移动误差 |
| X233 | [相邻阶增量保序](twoleg/order.md)、[局部计时](twoleg/local.md)及[混合两窗](twoleg/mixture.md)把坏纪录的夹角损失限到有限个折点。[共同背景](operator/corner.md)给单次改腿的内积下界 | X162、X198–199、[双向定向数](pole/gram.md) | 保序为有限图。坏纪录分析用 W、H。仍须在多次换向后保持足够大的内积 |

## 稀疏环与多根同时命中

以下以 W、H 为共同前提，只用到其中一项时另列。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X234 | [两端同弱的余图](pruning/bilateral.md)和[最佳分区](pruning/dilute.md)表明，U 失效会产生稀疏诱导环。每个位置的保留概率上界趋零，每一实现的硬端响应都至少为同一个正数 | X159、[最佳分区](kelvin/bond.md)、[两枚幽灵](../lee/phase/angle.md) | 先定稀疏度再增大格长。没有给稀疏度相对格长的固定幂 |
| X235 | [Ising 断开代价的分数打包](pruning/packing.md)给定振幅时适用于各色。X234 的图必须在两种振幅律下给出很不相同的传递 | X234、[条件符号](../embedding/gram.md) | 打包为有限图。按全图断开条件取振幅，与诱导图自身取振幅，二者还需比较 |
| X236 | [内点与平均的尺度比](interior/growth.md)无统一常数时至少有对数增长。[实际路的连通子集](interior/arc.md)在删弱图上仍有严格超一次的覆盖下界 | X158、X161、[尺度比](saddle/average.md) | 覆盖只用 H，排除一份按硬端计的伸缩指数小量 |
| X237 | [同图多根命中](screening/multiple.md)以 $\lambda_{2k}$ 以下任意幂控制 $k$ 条指定路共同进入一盒的质量。[独立平移拼接](screening/translate.md)使完整盒中实路的覆盖数在三半维单位有一致下尾 | X115、X200、[高阶接线](smoothing/ladder.md)、[接线保护](stress/hole.md) | H。另有 W 时可在多根命中中保留净 $j$ 荷，指数改为 $\lambda_{j+2k}$。三半仍小于 $3-D_2$ |
| X238 | U 失效时，[三半覆盖](screening/area.md)及[任意多荷的升阶](aperture/multiple.md)合入[同一根的行和](aperture/cover.md)，给 $\lambda_{j+b}\le p_j+\Delta+(3/2-\Delta)(b-1)^2$，$j\ge0,\ b\ge2$。[同一缩点的多条路](aperture/short.md)可同时有零时间原子 | X198–202、X230、X237、[预删](pruning/field.md) | 所加荷数任意固定。只增加一荷时有 $\lambda_{j+1}\le p_j+3/2-\Delta$。仍允许无限多个额外斜率 |
| X239 | [每一高荷的二次差额](comparison/extra.md#多荷增量迫使每一高荷都有二次差额)给 U 等价于硬端下凸包只多有限个斜率，亦等价于 $\liminf_j(p_j-\lambda_j)/d_j^2<1/[4(2-\Delta)]$ | X201–202、X238 | $d_j=p_j-p_{j-1}$。还没有上盖指数差额 |
| X240 | [典型中介窗](hitting/median.md)允许任意删弱图中的同号团作乘积下界。[两窗间的中介](twoleg/mediate.md)给折点两侧的夹角费用上界 | X198、X233、[整数背景](winding/quorum.md) | 前者仅需中介窗的二点及行和条件。后者未给跨过所有折点的内积下界 |
| X241 | U 失效时，[任意强的标度场柱](multiplication/cylinder.md)仍有横向响应下界 $c\exp(-Cn/R)$，同一列半宽 $6R$，全部 $n\ge4R-1$。[多段同时拉长](multiplication/stretch.md)可一次支付全部接缝 | X118、[背景纵场](risk/background.md)、[同向压强](../lee/phase/angle.md) | 拉长只用 H 及切口两侧的平直对称条件。宽度列随场值选择 |
| X242 | [同时反转末段](column/suffix.md)给带标号的平稳贯穿迹联合落点上界及中段长度几何平均的指数上尾 | X195、X206、[边副本](../large-charge/trajectory.md) | W、假定无界柱曲率纪录。不是 H 下的断言 |

## 零角、平带和单柱检验

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X243 | [跑道横向变分](secant/stadium.md)将删角成本的主比率改为截角除以相对臂长。**异侧项撤回。** [同侧薄带及异侧分离](selection/same.md)给出的条件信息在长前缀平均中是相对厚度的小量 | X126、X179、X222、[水平力](modular/force.md) | 原格平均。第二项用压强前缀均值下极限有限，按该文共同选取末端 |
| X244 | [拉开两个相反折点](selection/straight.md)消去近展开角的右导数 $\alpha$，因此 $j_0=p_*=0$，剩下 $x-f(0+)=x-y=n_*$。可简化[单核负部检验](selection/window.md) | X150–151、X179、X222、X243 | 同一批有界均值前缀。方环闭口的增长率 $n_*$ 仍开。尚未转成全部晚期窗口的下界 |
| X245 | [重复一段配平脉冲](armmotion/period.md)用端点的次线性费用替代大、小横宽的可和条件。[平带下界](armmotion/line.md)可只在一列宽 $D$ 长 $D^2$ 的两磁矩形上检验 | X181、X223–224、[Ising 平带](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Short/Line.lean#L19) | 各保留该文直臂及局部性条件。平带还需同列费用和磁侧信息下界 |
| X246 | [半轴的实投影](fixed/projection.md)及[非幂二点的外因子](fixed/outer.md)将二点谱形状和全词共形识别合并为一枚轴窗的无增益及非饱和条件。[原格的一根正时间柱](fixed/resolvent.md)给有限 Gram 版本 | G1、X182–183、[过去锥相位](modular/causal.md) | 先取格距再精化。距离条件本身未证，只决定分离数据。要取伸缩场还需处理接触质量 |
| X247 | [高斯报告的相对熵密度](relative/gaussian.md#稀疏格上的相对熵密度)严格区分不同伸缩场，至少有一个方向为正。也可只比较[两份实际历史的得分](relative/gaussian.md#只比较两份实际历史上的得分)。实际强规格可自行给出远壳上界 | X227、[有限盒增边](stress/hole.md) | 熵法只需 H 或同列远壳磁化条件，得分法保留该文的维数界。实际强规格的条件尚未得到，不能从有限盒高斯积分的解析性直接外推 |

## 光面读数中的两种低频检验

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X248 | [质量嵌入的零频](copy/zero.md)若在一列实频率趋零时无零径漏失且常数项能量下极限至多 $(3/2-\Delta)^2$，就有 C | X171–172、X174 | W。H 足以给无漏失，能量条件尚缺。另有预解式的反向谱条件 |
| X249 | [远端二次矩](copy/escape.md)将 X209 限到任一固定整数荷。只要一次项在一片开形状的一荷扇区中相对常数项的形式域为紧形式，即得 C | X208–209、[内部对称性](../os/field.md) | W。尚未排除高能量向量在远端保留正二次矩 |
| X250 | [整片的能量界](weakform/energy.md)只要求弱交换子有有限相对界。[原点的磁场共轭](weakform/scalar.md)仍给维数 $\Delta$ 的 Lorentz 标量，各场相互强局域，楔代数不变 | X208、X210、[平衡能带](coboundary/boundary.md)、[单点向量](atlas/vector.md) | W 及有限相对界。尚未证明新点场必是原磁分量的线性组合 |
| X251 | [单点高斯场与面压强](modulus/chaos.md)给零径漏失的必要条件。真实奇数原子数 $n\le N$ 中有投影的各阶，其 $1/n$ 之和至少为 $\tfrac14\log N-O(\log\log N)$ | X176、X207 | W。未排除这批高次形状 |
| X252 | [实虚方向 Gram](modulus/rank.md)、[严格低谱的算子范数](modulus/band.md)与[分片取相位](modulus/real.md)给两套低谱检验。后者只在一片开形状上按 $1/T$ 分割，要求常数项谱 $\le T^2$ 的单位向量逐输出选相位后的虚部平方和一致趋零 | X209、X212–213 | W。Gram 极限要求标准部分占满，末项判据不要求此条件。逼近未证 |

## 阶梯面的缺口和应力的旋度

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X253 | [停后硬壳积分](mask/prefix.md)及[再访同一面](mask/return.md)给普通桥的穿面点直径的严格幂下尾。[真面漏孔](mask/hole.md)在尺度比 $r/N$ 上，两侧磁词的条件协方差绝对均值至多 $C(r/N)^{2+\delta}$ | X118、X136、X157–158、X160、[条件普通桥](separated/aperture.md) | W、U。允许贴面磁词和事前指定的额外真角及白表。单平面漏孔时预测的二阶范数误差至多 $C(r/N)^{1+\delta/2}$ |
| X254 | [双板阶梯的扫描](membrane/front.md)将有框两板得分与单板得分半和之差分解成正反两组鞅差 | X164、X215、[增读](paths/increment.md) | W、U。相反的两处缺口须有切向余量。X253 还未控制增量乘一侧预测变化的有号总和 |
| X255 | [高低两权相位](pairsector/phase.md)和[两条割线](pairsector/cut.md)将碰撞的高角频率写成相位加权和。[物理螺旋度](pairball/helicity.md)与[多种步长](pairball/mesh.md)给高低权块上混合系数平方和的 $N/M$ 增益，$M\ge N$ | X218–219、[双腿平面空间](pairsector/plane.md) | W、H、(P) 及四点共形。未在一般高阶磁词上使用共形作用 |
| X256 | [旋度核](pairball/curl.md)提升高低权增益。[原函数的两段常值](pairball/period.md)在 $B=0$ 分支给[单条割线的通量必要式](pairsector/angle.md)，加权虚部极限为 $-q/16$ | X218–219、X255 | 同 X255。$B$ 是四磁腿自旋二信号。尚未排除该非零积分 |

## 一只均匀正场和两点接线

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X257 | [自由环与横向质量](operator/mass.md)给 U 等价于 $\liminf_r r m_T(h_r)>0$。有正上 Banach 密度的好档时，同一串半径上的任意固定倍率可得自由环检验 | X118、[横向奇谱](pole/field.md)、[正场混合压强](../lee/phase/angle.md) | W、H，$h_r=1/(r^3a_r)$。$m_T$ 是指数衰减率。X206 没有控制这一质量，固定倍率尚未覆盖逐层回推的全部深度 |
| X258 | [同时缩片的行和](pruning/row.md)与[接线端的加权和](comparison/weight.md)只在非对角项支付两片单独接线的读数，另付最大权平方。星形图表明一般不能改成最大行和乘常数 | [普通桥停时](pressure/ghost.md)、[逐片串联](separated/plate.md)、[实际配对](stress/ring.md) | 有限铁磁图。加权和的根为单点或根对全体片的接线响应足够小 |
| X259 | [稀疏图上的端荷](pruning/current.md)可与任一份平移图外的全部净流渐近独立 | X234、[全对齐比较](../ising-ii/annulus/twist.md) | W、H 且 U 失效。对多份补图分别独立，未得同时独立 |
| X260 | [多种宽度的同号窗](twoleg/reflection.md)可逐腿换位置。[局部加场的相对费用](twoleg/external.md)对总剂量只付多项式。[共同磁腿的夹角](aperture/angle.md)使一枚改宽的归一反射内积至少为一荷单位之比乘常数 | X162、X233、X240 的窗比较、[折点内积](operator/corner.md) | 磁窗比较用 W。仍须在多处方向变化时保留总配对 |
| X261 | [短时余图的多尺度磁矩](hitting/chain.md)允许路后选择中心，给[实际场路的小盒时间最大值](hitting/maximum.md)相对于弱根撤场响应的 $K^{-(3-D_2)+\epsilon}$ 上界，低于 $u$ 的归一时间一阶积分至多 $C_\epsilon u^{1-\epsilon}$ 乘同一响应 | X197–198、X240、[时间标记](wire/loss.md) | W、H。后两式先固定倍率 $K$ 或阈值 $u$ 再送格距。未在命中时排除零时间原子 |

## 实角删边和白表上的单纯差分

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X262 | [真外角的连续增边得分](density/score.md)在局部预算有界时给逆密度 $1+\epsilon$ 阶矩。预算中可用 $b_l$ 乘每个半径 $l$ 盒的总增量。[单轴的能量差](density/clean.md)允许逐片改用中性单位 | X231、[单轴记录](risk/uncolored.md)、[二荷单位](endpoint/coincidence.md) | H。使用 $b_l$ 时另需 W。中性单位只比同一图上的全正和自由能量 |
| X263 | [有限张平面删弱](density/plane.md)时可共用一个随机纵场作环检验。[整面同步增边](density/integral.md)时每片的能量差预算积分一致有界 | X118、X262、[薄层](smoothing/strip.md)、[回避](smoothing/linking.md) | W、U。尚缺将各片的上确界移到积分内，或直接控制失败计数的加权积分 |
| X264 | [高水平局部化](clock/local.md)只用多项式半径内的白表。[按孔分组消去一层](sampling/erase.md)在真实二阶空间收费，[双弱振幅](sampling/weak.md)来自两次增读 | X169、X232、[局部核](isolation/visit.md)、[方向矩](isolation/pilot.md) | 局部核与收缩同伦为有限表。白表应用用 W、U，跨层仍有内孔和保环条件 |
| X265 | [单纯差分](sampling/simplex.md)在同真场的四份和五份符号表上计算。交错函数的隐藏均方上界 $1/4$ 若有多项式余量，即得 C。[互异行的同伦](sampling/row.md)在扩充的表上双向比较立方差分与单纯差分 | [每格一位](hodge/bit.md)、[分离迹判据](separated/sensor-ward.md) | W、H、(P)。商空间的谱隙未证，扩表同伦本身只需给定隐变量后的积律 |

## 非均匀纵场下的方差费用

下表用 $J=R/s$，$h_s=1/(s^3a_s)$，$W_R$ 为距硬正边界 $R$ 的中心磁化，$U_i(h)$ 为二荷磁化。局部场条件为完整 $Q_{10R}$ 内 $0\le h\le C h_s$ 且 $W_R\le C a_s$。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X266 | [只在改变的场端计费](surplus/local.md)的二荷导数由接合方差与重复配偶控制。[横场二次变分](surplus/quadratic.md)允许在负纵向平方倾斜下同时使用一荷和二荷腿 | X205 的开迹恒等式、[横色配对](arm/pairing.md)、[二次式](conductance/square.md) | 有限铁磁图。两种变分的接触项不同 |
| X267 | [内区磁矩](pulse/local.md)和[真路上倾斜](pulse/tilt.md)控制[两座远窗的二荷平方和](surplus/distance.md)。[删场的均方响应](surplus/window.md)除以 $b_s$ 后至多 $C_\eta J^{-\Delta+\eta}\mathcal A^{1/4}$，其中 $\mathcal A=\sum_x d_x m_x(h)$，$0\le d\le h$ | X206、X266、[一枚远端](../large-charge/onefar.md) | W 和局部场条件。$\mathcal A=O(J^2)$ 时已有严格幂余量。也可测沿 $d$ 的导数 |
| X268 | [全格补场](pulse/budget.md)把 X267 的均方根上界换成 $C_\eta J^\eta(\mathcal A/J^3)^{1/16}$。另有[内区的两次计时](pulse/row.md)可用于任意小的场下界 | X204、X206、X267、X191 | 第一式为全格图，$d$ 支在 $O(J^3)$ 个 $s$ 盒内。取消支撑条件时将 $m_x$ 换为 $m_x+a_s$、幂次换为 $1/10$。计时式要求内区一荷下界 |
| X269 | [加回真实贯穿后的簇合并](column/merge.md)允许见整条路和余振幅后逐壳择窗。无界柱曲率纪录 $T$ 下，$J=T^{1/3}$、$s\asymp R/J$ 时，壳平均根簇质量相对 $a_s$ 的二次矩至多 $C(1/L+L^4/J)$ | X192、X206、[两端 Ward 分解](amplitude/ward.md)、[局部接合](arm/vicinity.md) | W。$L$ 是壳数。要推出 H 仍缺对一条真实路的沿线接合下界 |
| X270 | [内区补场与逐对撤除](pulse/volume.md)消去 X268 的 $J^\eta$ 损失。对 $O(J^3)$ 个 $s$ 盒支撑，全格上的均方根响应除以 $b_s$ 后至多 $C(\mathcal A/J^3)^\nu$，某个固定 $\nu>0$ | X267–268、[非均匀倾斜](pulse/tilt.md)、[计时的补场版](pulse/row.md) | W 和同一局部场条件。取消支撑条件仍可将 $m_x$ 换成 $m_x+a_s$。没有在此预算内计入硬正面 |
| X271 | [两处硬孔](column/contact.md)按体窗质量与内孔接触权的乘积抽簇。无界纪录上至少有一处接触权几乎都大于 $J^\nu$，任意 $\nu<\Delta/(2+2\Delta)$ | X269、[线场](channel/filament.md)、[余图补开](arm/tunnel.md) | W。若能对这批孔控制接触权二阶与一阶的比即可排除，尚无所需的增长上界 |

## 子图的稀疏性和余图的磁腿

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X272 | [整数高斯流的相位信息](screening/theta.md)在任意有限图给逐边分数打包。若在有界全图曲率下子图曲率的正下界传给相位边缘的 Fisher 信息，则 W、H 推出 U | X234、[断开费用](pruning/packing.md) | 由平行边束取 XY 极限。信息下界已给秩一子格，一般秩尚缺混合比较 |
| X273 | [混尺度覆盖](hitting/content.md)给硬端曲率正下界所需的任意 $d<2$ 的 Frostman 质量。允许在预删处的固定宽邻域外取支撑 | X234、[平滑体积流](smoothing/volume.md) | 曲率覆盖只用 H。反设应用用 W、H 且 U 失效。保留磁窗的分区可以依赖所测分散表 |
| X274 | [首入小盒的方向](multiplication/outlet.md)允许在负半面有损伤的弱根上，切到小盒后仍向正半面传递一份固定比例的硬响应 | X156–157、[路后换端](erasure/entrance.md) | W、H 且 U 失效。小盒宽度可取任意小的固定比例，正向距离可依赖该比例 |
| X275 | [体窗同位二荷](interior/fusion.md)和 $j$ 条普通腿一起有 $p_{j+2}$ 的上界。[时间标记](interior/mark.md)保留大荷响应时有任意幂稀少性。[联合倍率](interior/uniform.md)改用同宽镜窗并选择镜距 | X162、X198、[真二荷识别](pole/harmonic.md)、[共同背景](../embedding/association/harmonic-fold.md) | W、H。首项先固定倍率。末项只用一个增量，允许逐点标记，荷数随幂次选择 |
| X276 | [远团的导数公式](twoleg/derivative.md)把同号背景下的一枚局部光滑函数化为实路余图上的有限阶导数积分。扣 $k$ 条路后同起点窗二点的余图均值至少为原值的 $1/(k+1)$ | X260 的[同号扣路](twoleg/external.md)、[配偶换序](../os/vector/suffix.md) | 有限图。未将带同号背景的读数当作正泛函 |
| X277 | [好质量尺度的提取](operator/density.md)只要求在一列末档 $b$ 前的 $c\log b$ 个二进档中，正比例满足 $r m_T(h_r)\ge\lambda$，即可沿同一子列取得 (P)、穿带分隔及任意多盒的乘积估计 | X257、X120–122、[对数换端](fractal/series.md) | W、H。该条件仍缺，未要求全尺度 U。仅有正上 Banach 密度时尚未取得所需的深度 |

## 原格直臂余量与周期纯化

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X278 | [两侧薄带](selection/same.md)、[相反折点](selection/straight.md)与[直臂作功](selection/tip.md)将角宽 $v$ 的预算压至 $C P_k(1+\lvert\log v\rvert)^{-q}$，$q=(1-\sigma)^3/64$ | X243–244 的几何、[单侧转动](secant/line.md)、[等半径变分](secant/work.md) | 现对每个原格前缀成立，除数为实际费用 $P_k$。识别普通时间均值仍需选列 |
| X279 | [有号比较](secant/balance.md)在任意长 $m$ 的可测末端集上，将 $\int_0^t(F_v-X)$ 与 $-N(2e^t)/(2\pi)-D_*(1)/\pi$ 的平均绝对差控制到 $O(P_k[m^{-q/(1+q)}+(1+\lvert\log v\rvert)^{-q}])$ | X278、X150 的[方环](secant/ring.md)、[相切圆角](secant/cap.md) | 原格。$N$ 是闭口条件信息。尚须从有号前缀转到局部时间窗 |
| X280 | [四个象限的精确自由边缘](secant/period.md)可同嵌入一份周期纯态。[后选熵](secant/tail.md)使[整周期带的闭口](secant/transfer.md)在合适的周期上为 $o(\log n)$ | [空间棋盘](../ising-iii/tile.md)、[窄隙](action/narrow.md)、[方块分数幂](action/volume.md)、[真实平面](../ising-ii/plane.md) | 纯化及后选界无压强均值条件。小量用 $\liminf P_k/k<\infty$。X279 的方环有内孔和外区，还不能作整带处理 |
| X281 | [圆盘的三方上界](cofinal/credit.md)扣去一次交叉行。[正场反射缝](cofinal/field.md)在周期压强发散时给[小片远臂](cofinal/patch.md)，三盒中有一盒的自然尺度横片到对面失败率至多 $\exp(-cQ^{1/3})$ | X220–221、[反射缝](../walsh/finite/route/torus.md)、[纵横比较](../lee/partner.md) | 原格，$Q=n^3 h M(h)$ 取周期压强余项之半。尚未排除此种高概率连接 |
| X282 | [贴楔薄口](fixed/edge.md)的条件信息消失只需固定深度有一次有限初值。保持底片的双副本交换给能量型充分条件 | X224、[有限输出](fixed/matrix.md)、[楔推进](action/pair.md) | 取磁代数的紧内有限矩阵逼近和薄口递降条件。初值及该交换尚未得到 |
| X283 | [真实格胞截面](relative/section.md)用有限表上的预测和两向对数似然取实际坐标。可只在真实尺度步上作余差比较 | X130、X227、X247、[格胞求和](isolation/adaptive.md) | 仍缺错配预测收敛、实际余差、谱分类、严格正性和互易 |
| X284 | **下降率待补。** [转动远翼的两次比较](selection/shift.md)把 X278 的右端提高到 $C\exp(-c t^{1/3})P_{k+\lceil C t^{2/3}\rceil}$，$t=1+\lvert\log v\rvert$。允许在选出的前缀极限作角上的任意对数幂求和 | X278、[两肩截角](secant/cap.md)、[前缀选择](selection/prefix.md) | 原格，向后多取一段压强预算。没有断言任意一次晚期访问都有该上界 |

## 正振子的低谱与磁点迹

这里假设 W。以下 $C$ 在算子式中专指[正半径算子笔](modular/pencil.md)的常数项，$b=B/2$，$d=\Delta-1/2$。量子场结论均指全部磁矩的共形协变。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X285 | [质量乘子](weakform/radial.md)给[原点响应](weakform/response.md)，一次压缩系数 $c'(0)=-\int K_d\rho/4$。若 $c'(0)\ge0$ 且 $\rho\ge0$，则得共形。另有[局域性](weakform/local.md)检验和[抽象两份径向质量](weakform/product.md)的例子 | X171、X173、X210–211、X250 | 弱交换子有有限相对界。两个符号未证。例子没有构造磁局域网 |
| X286 | [零端复频](modulus/indicial.md)及[保持磁迹的滤波](modulus/filter.md)把磁点乘数的非平凡性限于一片紧频窗。[容量下界](modulus/capacity.md)排除仅有可数障碍的情形 | X171、X250 | 有限相对界及磁点共轭后成比例。无零径漏失时可去单点伸缩的例外，未排除连续障碍 |
| X287 | [正振子](copy/oscillator.md) $K_*=\mathsf M^2/4+R^2$ 用物理质量和外楔交半径。只要一枚磁点真空标签 $\gamma$ 在 $[0,d)$ 上无谱，即得共形 | X171–172、[逐频下界](atlas/lower.md) | 只用 W 作归约。允许零半径部分，未要求 $K_*$ 是离散谱 |
| X288 | [热乘积](copy/drift.md)与[原点检验](copy/source.md)可改用[随时间变化的高斯权](copy/bottom.md)。由 $\lvert i\{b(w,Cw)-b(Cw,w)\}\rvert\le (3-2\Delta)C[w]+K_1\|w\|^2$ 得 X287 的无低谱，故共形 | X210、X250 的物理能量界、X287 | 只在 $C$ 的有界谱段并上取统一 $K_1$。低谱恢复只用局部零能方程，无须指定原点作用。该弱交换子界仍未取得 |
| X289 | [预解式的低谱方程](copy/harmonic.md)与[高斯权伸缩](copy/curvature.md)允许把 X211 的单侧下界从一降到 $d$。任一非空光面开盒中一列高能档的下确界上极限达到 $d$ 即得共形 | X211、X287、[光面有限传播](copy/window.md) | W。无需 X288 的双侧界。利用 $d<1/4$ 可统一用 $1/4$ 检验，仍缺该方向的曲率下界 |

## 端点预测、长窗与多根阵列

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X290 | [周期高斯桥](screening/bridge.md)及[半格采样](screening/sample.md)将 X272 的切平面号化为同一后验协方差平方的两种平均。[半圈检验](pruning/parity.md)可只测一个奇偶字符 | X272 | 有限维。尚缺连续平均与离散平均的次序，半圈版本仍需后验余弦比较 |
| X291 | [复高斯边观测](comparison/phase.md)在原始 XY 图上直接给 $\sum_D w_D E\lvert E[X(\alpha)\mid Z_D]\rvert^2\le C\mathcal T_E$。给定双份角后只对虚部作正交分解。[单张真角](pruning/posterior.md)的两种条件余弦协方差非负即给子图二点平方下界 | [端荷展开](pruning/current.md)、X234 | 打包适用于任意有限铁磁图。森林已有协方差号。若全环中对稀疏子图取得预测下界，则 W、H 推出 U。未假定全环与子图端荷饱和 |
| X292 | [逐条配偶](twoleg/stieltjes.md)后，同起始窗的余图配分均值相邻比为平方场强的 Stieltjes 变换，测度支在零到原始二点之间 | X276、[多元稳定性](../large-charge/uniformtilt.md) | 有限铁磁图。尚未控制零点附近的谱质量 |
| X293 | [镜距与宽度的二维轮廓](aperture/rectangle.md)在严格间隙内有零矩形交叉差。[纪录下整段的横向质量](aperture/mass.md)在 $M=\Lambda_L(s)=\Lambda_{\le s}$ 足够大时给 $r m_T(h_r)\le M^{-\delta}$，同时 $\Lambda_L(r)\ge cM^\delta$ | X162、X198、X257、[局部计时](twoleg/local.md)、[外壳分片](winding/crown.md) | W、H，$sM^{-B}\le r\le sM^{-A}$，任意 $0<A<B<1/[3(2-D_2)]$。长窗结论不依赖二维轮廓 |
| X294 | [逐段收窄](multiplication/taper.md)、[斜切伸长](multiplication/hinge.md)和[分散弱根阵列](multiplication/array.md)给[任意荷增量](multiplication/cone.md) $\lambda_{j+k}\le p_j+Ck^{3/2}$，共轭差 $D_*(\theta)\gtrsim\theta^3$，不超过 $\theta$ 的额外斜率至少有 $c\theta^2$ 枚 | X198、X241、X274、[重数](aperture/slope.md) | W、H 且 U 失效，$C$ 与 $j,k$ 无关。尺度倍率以外的常数可以依赖荷数。仍须排除这一额外重数 |

## 薄集上的真磁场与条件余链

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X295 | [穿面散布](mask/scatter.md)后，可将[两排短竖墙](membrane/comb.md)稀疏到[切向投影互离的小片](membrane/crown.md)仍保留有框双板的第一轮主项 | X253–254、[公共框](mask/frame.md)、[外真角](mask/far.md) | W、U。尚须估计小片间的有号配对 |
| X296 | [穿面集的正维质量](mask/tree.md)给[随机薄集](mask/cantor.md)上的磁场芽恢复。对每个预定 $A$ 可取 $\theta>0$，$k$ 份上盒维数至多 $2-\theta$ 的计划之并，对一侧磁词的整面预测误差为 $O(k^{-A})$ | X295、[多盒单面](entropy/grid.md)、[开带分隔](entropy/domain.md) | W、U。保留选集计划，在有界区域量上盒维数。全部 $k$ 的事件域之并生成整面芽 |
| X297 | [整串白报告](mask/tail.md)在任一上盒维数小于二的紧集上实现磁场芽。[单档得分](membrane/germ.md)强收敛并按包含关系作条件投影。[跨参数版本](mask/version.md)选出与局部共形换元相容的共同 Borel 代表 | X120–122、[薄壁](membrane/area.md)、[局部得分](gradient/uniform.md) | W、U。平面上的法向得分为零，靠近平面时目前只给定性小量。一般零概率事件未作跨律识别 |
| X298 | [一份图标签](clock/label.md)与[逐层留孔](clock/nest.md)把多时刻小孔比较归到对数似然在 $[n/2,n]$ 时一份白表上的标签相关。[两组异号簇](density/sign.md)在有隙分隔时有相对同号的乘性下界 | X231–232、X264、[整色及开闭](risk/uncolored.md) | 报告应用用 W、U。标签尾已得任意负幂，还缺所需近指数界。异号簇比较的带须离开已读区 |
| X299 | [每胞保留一份报告](sampling/resident.md)把共形归到[本胞至多五份副本的单纯同伦](sampling/column.md)。[实读护带](sampling/buffer.md)给后验协方差对数上界，故[单胞原函数](sampling/cone.md)在新自然盒数为 $o(\log M)$ 或新精度为旧表的 $o(1/\log M)$ 倍时有界 | X149、X264–265、[条件分歧](isolation/visit.md) | W、U。不须多层似然检验。共同的二阶和四阶费用尚未扩到全程所需的增精度范围 |

## 单向角曲率和四点的旋度势

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X300 | [一片开形状](weakform/block.md)上对光滑向量的单侧 $F=i[b,C]\le K C+K_0 I$ 与[全域反向曲率](weakform/shape.md) $\mathcal R\ge (1-K/2)H'$ 等价。[逐频还原](weakform/return.md)可将右端换成 $K\inf_\tau A_\tau$，消去 $K_0$ | X171、X211、X289 | W，$H'=P_u$，$C$ 是算子笔常数项，$K\ge0$。只须 $K\le3-2\Delta$。未取得此界 |
| X301 | [热轨道检验](modulus/orbit.md)只测一枚真磁点的预解向量，要求相对曲率不足 $d$ 的正差平均消失。另可给[某个整数次的单侧界](modulus/power.md)，从局部高次方程退回零能 | X287、X289 | W，$d=\Delta-1/2$。两种检验各自充分。按 $m$ 次折算的 $d/m$ 不能直接用作一次下界 |
| X302 | [反足点的球柱谱](pairball/packet.md)及[全自旋单位窗](pairball/belt.md)给初级系数 $\sum_{\lvert d-E\rvert\le1} b_{d,j}^2/(2j+1)\lesssim E^{2\Delta-2}(1+E-j)^{2\Delta-5/2}$，$0\le j\le E$。[垂直后裔](pairball/reduction.md)另给扭率相位增益 | X218、[两磁腿空间](pairball/plane.md)、X256 的两权余量 | 此处 $d$ 改指初级维数。单位窗用四点共形、有界能带有限维。相位增益另取 $B=0$ 分支的扭率隙 |
| X303 | [大圆](pairball/arc.md)、[拟光向](pairsector/profile.md)与[螺旋度二](pairball/polar.md)给旋度势的边值及首项控制。[Casimir 方程](pairsector/casimir.md)的[显式解](pairsector/legendre.md)使乘 $(a^2-c^2)^3$ 后的角积分只留自旋二和四，$a\downarrow1$ 时应趋于 $(32/35)2q/\pi$ | X255–256、X302、[单腿融合](separated/sensor-ward.md) | W、H、(P)、四点共形、$B=0$，$q=2\Delta$。每份固定家族可取端点，尚不能与求和交换 |

## 平静轨道的下降、投影和实际坐标

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X304 | **下降率待补。** [同一凸帽上的短边](secant/sector.md)和[角误差求和](selection/shift.md#直臂和力可省去全部额外级数)把 X279 的平均误差压到 $C P_k[m^{-1}+\exp(-c\lvert\log v\rvert^{1/3})]$。压强多项式增长时[随尺度缩角](selection/disk.md#切点高度仍趋无穷的开角)可使切点高度仍发散 | X278–279、X284 | 有号上界为原格，直臂及力不再向后多取压强。尚缺闭口增长及全部晚期窗口的下界 |
| X305 | [下降中选时刻](selection/good.md)只在局部角预算有界的平静中心比较同场的固定角端点，不另要求每段平静窗中有良时刻 | X226、X304、[完美集访问](isolation/passage.md) | $P_k=O(k)$，盘势负变差在二倍时段上一致绝对连续，另有该文的平静识别、势差和完美集条件。更新版由 X427 给出 |
| X306 | [磁矩形的平带率](armmotion/rate.md)存在，递减凸，磁空间非平凡时严格正。可用[三楔交的一份有限读数](armmotion/probe.md)对两楔的信息差表示，两侧弱磁压缩后有同一条带率 | X245、[加权压强](modular/mean.md)、[有限输出](fixed/matrix.md) | 任意实现列上有同列带权压强界。尚缺原格角预算到该内禀率的比较 |
| X307 | [两次实投影](fixed/half.md)的和不超过热准备本身的平方范数，即有整段平静场上的严格单调量。可只测[两列热导数](fixed/packet.md)，或只测[一个窄能窗](fixed/poisson.md)负余量的积分。取等场伸缩不动，非白时全词共形 | X182、X246、[严格单调量的选择](fixed/order.md) | 方差单位任意聚点。原格平静到投影上界尚缺。全列仍需势、同场端点和局部访问输入 |
| X308 | [全部有限盒的对数密度坐标](relative/metric.md)给实际增益、后验割线、逐固定盒的紧性和任意指定有限维切空间的正定配对 | X227、X283 的[有限割线](relative/section.md)、[逐盒折扣](isolation/discount.md) | 已不要求错配预测极限、H 或 W。实际选择还须一次大盒相对尾或逐盒相对步长、有限投影漂移及互易 |
| X309 | [正场分段平方和](cofinal/square.md)在无界二进压强纪录 $A_n$ 上迫使至少 $c A_n$ 条[短的奇绕圈段](cofinal/fast.md)以固定正概率同时出现，厚 $n/4$ 内的原始访问次数各至多 $C\chi_h$ | X281、[有场稀释](../walsh/finite/route/thinning.md)、[两片访问](../walsh/finite/mass.md) | 无需 W，$\chi_h$ 为所选周期盒的横向磁化率。还须排除这样的圈族 |

## 在同一环上分辨柱曲率和正场检验

沿用 $a_s^2=G_\infty(0,se_1)$、$b_s^2=K_\infty(0,se_1)$ 及 $\Gamma_s=s^3b_s$。在 X310–311 中只假设 W。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X310 | [带场单根](column/annulus.md)将 U 等价为 $a_s K_{u+v}(x,v)\le C K_{u+v}(x,F_s)$。$x$ 在 $\partial Q_{3s}$，内外两端 $v,u$ 均硬正钉，$F_s$ 是两端间一张固定体窗 | X136、X206、[保护后命中](screening/layer.md)、[全场一访](wire/field.md) | 内端 $Q_s$，外端 $Q_N^c$，$N\ge4s$，可在 $Q_{3s}$ 外删弱。常数一致先推出 H。未得此界 |
| X311 | [实际时间的同环判据](column/clock.md)令 $E(t)$ 为贯穿路在中环时间不超过 $t\Gamma_s$ 的未归一质量的上极限。H 等价于某个 $t>0$ 有 $E(t)<\infty$，U 等价于 $E(0+)=0$，还等价于允许保护盒外有正纵场的命中常数有界 | X118、X206、X310、[硬端时间](screening/time.md)、[二荷定标](arm/calibrate.md) | 先硬化再增大半径。无界纪录时总时间积分至多 $C_\epsilon\Gamma_s T^{D_2/3+\epsilon}$，总质量至少 $cT$。未将均值界改成无原子 |
| X312 | [带场合并恒等式](column/excess.md)用真实同号两腿控制贯穿簇在两座自适应小窗的接触，窗宽下探至 $s J^{-\zeta}$，$\zeta<1/(2-D_2)$ | X269、X271、[前段补开](row/prefix.md)、[磁矩标记](wire/marker.md) | W 及柱曲率无界纪录，$J=T^{1/3}$，$s\asymp R/J$。未获无条件接触权上界 |
| X313 | [带荷角速度](surplus/allocation.md)将标签余图损失分解为分配方差减双层条件均值方差。[同点二荷](surplus/angle.md)损失不超过实际时间。[两组场端的重复配偶](pulse/route.md)方差由两组间横向贯穿量支付 | X266、[双层贯穿](amplitude/share.md)、[端荷模长](charge/domination.md)、[二分匹配](../sector/matching.md) | 有限图。两腿损失的比较要求两组覆盖全场。重复数还可留第三组场 |
| X314 | [单环的混合压强](operator/pivot.md)有 $cT_r(w)^2\le F_r(w)\le 2\log(2) T_r(w)$。一次小压强已给横向指数质量下界。[平均剂量](aperture/average.md)允许对任意 $1<p\le2$ 以 $L^p$ 平均代替最大场强，代价 $p-1$ | X257、X293、[横号](smoothing/mass.md)、[纵横比较](../lee/partner.md) | H。W 下 X293 的整段半径、所有该文的对数加权预算内的非均匀场都须有压强正下界。未得首次小压强 |
| X315 | [两种高荷的三半主幂](multiplication/power.md)给 $c j^{3/2}\le\lambda_j\le p_j\le C j^{3/2}$，且 U 等价于 $\limsup_j\lambda_j/p_j=1$ | X198、X294、[逐壳估计](../../../particle-vortex-duality/work/shell/charge.md)、[中介](hitting/median.md) | W、H。尚未将两个主幂的最高阶系数作同一物理读数 |
| X316 | [逐径首达](hitting/radial.md)与[逐路分散](interior/content.md)使正接线的删弱环支持 $1+\sigma+\xi$ 阶 Frostman 概率，$\sigma>0$ 固定、$\xi<\lambda_2$。点数至少 $c l^{1+\sigma}/b_l$ | X236、X273、[小硬端](smoothing/ladder.md) | 逐路只用 H，合成用 W、H。已严格高于二维，未到体积阶 |
| X317 | [只读边观测的半径](pruning/radius.md)得到铁磁细分图，半径分布满足 FKG，增边给原半径的随机支配 | X291 | 有限图。剩余固定半径下的半边角差协方差未定号 |

## 平面主项和单个复热准备

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X318 | **下降率待补。** [近展开角的收缩](selection/power.md)把 X284 的前缀费用改进到 $C b^\rho P_k$，$\rho>0$。[全部短边的求和](secant/sector.md)将 X304 的有号误差进一步压到 $C(m^{-1}+v^c)P_k$ | X278 的薄带和双折点、X284 的[两翼选线](selection/shift.md)、X304 的凸帽 | 原格，无压强均值前提。误差在初始时刻到所选末端的积分中，仍缺所有晚期窗口的比较 |
| X319 | [全时间柱](secant/slab.md)在四个周期象限精确保留自由角过程，每步相对熵至多 $\delta_n$。[多时量子词](secant/word.md)在同一周期低能态上同时逼近一象限内的全部 $m$ 步收缩词，误差 $O(\sqrt{m\delta_n})$ | X280、[空间复制](../ising-iii/tile.md)、[热迹](../ising-ii/thermal.md) | 原格。$\delta_n\le\Pi_n/n$，量子版要求 $m\delta_n$ 小。两种态分别构造，未识别跨象限的物理信息 |
| X320 | [物理平带率](armmotion/physical.md)与 X306 磁平带率之差是[单侧磁条件期望](armmotion/residual.md)的每长度相对熵，非负且随间隙不增 | X182、X306、[局部分离](action/information.md) | 同列带权压强界、分离核性。先按同一超滤取格距极限，再送矩形长深。尚未证明余项为零 |
| X321 | [整块微移](cofinal/shift.md)与[非负加边](cofinal/gain.md)给磁平方和严格幂增益。X309 的[奇绕圈段](cofinal/light.md)访问次数可降至 $C\chi_h A_n^{-\epsilon}$，仍至少有 $cA_n$ 条 | X281、X309、[有号两腿](arm/pairing.md) | 假定周期压强余项有无界二进纪录。可取零场或所选正场，尚未排除 |
| X322 | [有号窄窗](fixed/signed.md)可进一步换成[一枚复热准备](fixed/quarter.md)。取 $x=(1+e^{i\pi/4}H)^{-3/2}\phi^1(0)\Omega$。每一整段平静场若有 $B_{E_-}(x)\ge\|x\|^2$，即给严格单调量及非白不动场的全阶共形 | X182、X246、X307、[复时间热隙](stress/heat.md) | $H$ 为时间能量。$B$ 是实图预解式的分数次积分。可逐次只加一个自伴磁词。此不等式、X307 中的实际势、端点和访问条件仍缺 |

## 无界柱纪录的必要情形与有限图比较

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X323 | [只测一张中面](column/middle.md)。两端硬正的自由侧壁柱中，按总质量抽一条真实贯穿，先送横宽到无穷。中面平均时间有 $cR^2 b_R$ 的下界等价于 H | X206、X311、[两端分配](arm/pairing.md)、[平板密度](../large-charge/slab.md) | W。可以换成不同访问点的数目，所需下界未证 |
| X324 | 柱曲率无界纪录迫使[内区少量振幅损伤](column/blemish.md)的普通桥命中常数有幂损失。另有[首入后的单侧孔](column/front.md)，一串尺度上的入口行和与支撑同时异常小 | X271、X311–312、[交换场路次序](pole/unmarked.md) | W。前者没有纵场，损伤小于局部二荷时间单位。后者有完整正半盒。尚未取得所有子尺度上的完整性 |
| X325 | [共边合计流上的荷交换](interior/current.md)对任意双背景给出二阶上界。几乎保留自由二点时，[两图的有向线积分](interior/dense.md)在互离光滑测试上的差有平方和界 | [双定向](../switch/identity.md)、[体积流](smoothing/volume.md)、X316 | 荷交换为有限图，线积分用 H。共边的原图归属须隐藏 |
| X326 | [单张角实验的后验正弦](pruning/sine.md)无需 H 即有分数打包。加入 H 后，[两端角的共同平移](pruning/reflection.md)可同时控制全部非零总荷谐波 | X291、[端角零点](../lee/phase/angle.md) | 打包只在同一真角先验上。未直接比较两个图的预测 |
| X327 | [单环只付总量](operator/average.md)把 X314 的平均剂量降到一次。$F_r(w)$ 小于固定门槛就有 $r m_T(C r^{-3}\sum_i w_i)\ge c$ | X314、[三组 Rayleigh](../lee/phase/rayleigh.md) | H，允许中间非负纵场任意集中 |
| X328 | [固定剂量与送硬的实倾斜](multiplication/bias.md)分别给同号磁团指数及硬接线指数的共轭函数。有限场剂量乘积只按对数速度平移倾斜参数 | X198、X315、[指定跨配偶](stress/ring.md)、[纯虚增压](../lee/potential.md) | W、H。硬端内层取上极限。固定剂量时先送格距再增大倍率 |

## 首次磁矩损失与正场比较

**以下 X329–331 合并了原来分开的 H、U、(P) 三步。** 原格推导待复核。上文各项的局部缺口按原有路线保留。X329 排除的是 W、H 都成立时 U 失效的分支，未排除柱曲率本身无界。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X329 | [首次磁矩损失](twoleg/clock.md)给 $\sup_s M_1(s)<\infty$。把多次首入改接到同一体窗，以有场磁矩损失为共同停止量。[停后整列窗](twoleg/clock.md#停止以前选出的整列窗只付一份损失)按双副本一访、二访计费 | X111、X156–157 的纪录和几何、[有孔壳](report/cut.md)、[带号损失](aperture/charge.md#前缀上所有固定比例的磁矩)、[定向数 Gram](pole/gram.md)、[开迹](../switch/background.md) | W、H。小接线指数 $\gamma>1/2$、$1<2\Delta<3/2$。先定层数倍率和损失门槛，再取纪录极限。无需高荷斜率或正场检验 |
| X330 | **W 下 H 与 U 等价。** 有 H 时，普通桥命中常数一致有界，齐次场 $h_s$ 的横向指数质量至少 $c/s$，每一荷都有 $\lambda_j=p_j\asymp j^{3/2}$ | X329、X136、X118、X257、X201、X315 | 推 H 仍需控制 X310–311 或 X323 的任一条件。未将零场命中界单独当作 H |
| X331 | W、H 给单盒磁恢复 (P)、穿带真角及白表的多段分隔、[非零带迹应力和单插入 Ward](separated/sensor-ward.md)。[分离迹二点](separated/sensor-ward.md)若消失就得到 C | X330、X97、X100、X120、X122、[带迹应力](separated/sensor-ward.md) | 多段分隔保留原来的强度微调和几何条件。尚未消去迹或第一轮共形得分。未从 W 得到 H |

## 从磁场全列收敛到正场比较

这里把 X329–331 的两个前提减到 W 一项。**H 和 U 现在都是 W 的推论，研究证明待复核。** 表中原先以 W、H 或 W、U 为前提的正面结果均可沿这条链使用。先前假设 W 成立而 H 或 U 失效的必要情形保留为方法记录。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X332 | [到全部场端的局部命中](twoleg/grid.md)在完整的 $Q_{Ls}$ 内无场、外部任意删弱，且 $Q_{3s}$ 上磁化至多 $f\le a_s$ 时，给 $\mu_{xh,h}(\text{命中 }Q_s)\le C fG(x,F_{3s})/a_s^2$。任意弱外根，$G$ 用同图撤场核 | X111、[配偶损失](aperture/charge.md#前缀上所有固定比例的磁矩)、[定向数 Gram](pole/gram.md)、[任意图的删路损失](wire/anchor.md)、[双副本开迹](../switch/background.md) | 只用 W。与 X329 共用磁矩损失时钟，按累计网格权截断，停后在三维用次一次的加权行和。没有使用 X329 的 H 依赖或单臂估计 |
| X333 | **W 推出 H**。[从柱纪录到一枚弱场根](comparison/entry.md)在 $T=J^3$ 的无界纪录上，以 $s=\lfloor R/J^{1+\epsilon}\rfloor$ 的网格，先进入扩大盒再撤场，迫使 X332 的常数至少为 $c(a_s/a_{\lfloor R/J\rfloor})^2\to\infty$ | X332、X206、[单臂的补场式](column/projection.md#用有限场改善单臂)、[柱端分片](column/annulus.md#一次求和给-h)、[逐路截断](screen/ground.md#只对横向曲率逐路截断) | $0<\epsilon<1/2$。计入从外端回到外端的路线，整体用 Ward 及一圈网格中心的覆盖。没有先假设全正边界的自然尺度上界 |
| X334 | **W 推出 U、(P)、多段分隔及带迹应力的单插入 Ward**。另有全部半径的普通桥命中界、齐次横向指数质量下界、硬端与同号磁团的逐荷指数等式 | X333、[小盒覆盖分隔面](twoleg/grid.md#加柱曲率后返回硬端)、X136、X330–331 | 返回单根的步骤可独立于 X329。W 仍须从原格得到，未证明迹二点为零或一般的共形恒等式 |

## 两面之间的反对称型与共同的后验抽样

X334 后本节的 W、U 可合为 W。各项仍保留原文的空间余量、精度与参数约定。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X335 | [两图错配的局部似然](clock/mismatch.md)在 $m$ 个自然盒上有 $e^{C_Km}$ 的任意固定阶矩，可同时改报。[密度势](density/potential.md)以同一有界递增势控制所有外角的归一密度导数 | X262、X298、[先导条件](isolation/pilot.md)、[固定外点](exit/pinning.md) | 错配用 W、H。导数界尚未控制归一密度很小时的逆矩 |
| X336 | [截断一次入边](sampling/cut.md)与[小固定比例增读](sampling/step.md)给六倍降级同伦，[五次降精度](sampling/lower.md)可填充 X299 的一次移动 | X264–265、X299 | 一层精度增量与旧精度之比须足够小，尚未控制任意幂的总增幅 |
| X337 | [立即补出标记的分歧耦合](sampling/probe.md)有指数尾，[混合报告](sampling/mix.md)对真实标记分布有密度矩。[共用次序与种子](sampling/common.md)时删面严格相容，少量预定胞改值的影响域有接近指数的尾 | X120、X299、[分歧探索](isolation/visit.md) | 实读保护带。首种耦合依赖两份输入，共同抽样尚未给相同的真指数尾 |
| X338 | [曲面选点](mask/surface.md)与[稀疏闭面](mask/separator.md)把条件互信息压至 $C_a k^{-a}$。[四项得分差](mask/junction.md)可配额外的薄集。用[邻环分隔](mask/collar.md)后，[固定参数的四项差](mask/strong.md)在真实样本上有 $L^p$ 任意幂小量 | X296–297、[真角旁的噪声壳](separated/raw-touch.md)、[薄壳四项差](membrane/shell.md) | 取正 Lipschitz 径向图等闭面，稀化维数随误差要求选取，保留原文的间隙条件 |
| X339 | [薄层趋向平面](membrane/rate.md)时法向 Fisher 信息至多 $C_\epsilon\delta^{2-d-\epsilon}$，$d<2$。[单板精确面积界](membrane/normal.md)为 $C P^2 w/\lambda$ | X297、[白报告尾](mask/tail.md)、[镜奇方差](packing.md) | 前者有统一覆盖常数，后者是半径 $P$、半厚 $w$、自然长度 $\lambda$ 的白表。估计只在法向使用 |
| X340 | [两个平面芽](membrane/form.md)给法向双线性型。对[整面预测](membrane/limit.md)有 $B_{s+t}(f,g)=B_s(f,P_tg)+B_t(P_sf,g)$，其中 $P_t$ 是法向平移半群 | X295–297、X339、[整面后的远表](mask/far.md) | 先在固定正间距扩框。对紧片有平移模量界，未给整面二阶算子界 |
| X341 | [无穷小项](membrane/generator.md) $D=\lim_{s\downarrow0}B_s/s$ 在平移光滑预测上存在，反对称、切向平移及伸缩不变。沿缝积分得全阶 Ward 导数，**C 等价于 $D=0$** | X340、[相邻两面](membrane/plane.md)、[同一变形的闭包](locality/smooth.md) | W。未证明该反对称型消失，尚不能假设有有界算子实现 |

## 单磁腿的半周误差和楔位移

用 $d=\Delta-1/2$ 和 X287 的 $K_*$、$\gamma$。本节取 W，使用压强前缀的部分另由 X333 和[压强均值](entropy/mean.md)供给。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X342 | [正振子磁迹](weakform/strip.md)乘 $(\sinh z)^d$ 后在 $\lvert\Im z\rvert<\pi$ 偶解析。[带正权的谱和式](weakform/lattice.md)精确配平 $d$ 下的谱及 $d$ 上偏离 $d+2\mathbb N$ 的谱 | X171、X287 的坐标、[局部半径截断](copy/harmonic.md) | 无曲率前提。两项之一消失即得共形，未排除低谱和格外谱同时存在 |
| X343 | [半周误差](weakform/period.md)在非共形时每个充分大 $T$ 都满足 $\|K_*(1+K_*/T)^{-m}(e^{i\pi(K_*-d)}-1)\gamma\|^2\gtrsim T^d$，$m>1+d/2$ | X342 | 若高谱的磁点支撑距 $d+2\mathbb N$ 为 $o(1/\lambda)$，即得共形。未得这一精度 |
| X344 | [热轨道的两个余弦](modulus/wave.md)或[固定一个余弦](modulus/ray.md)给振子谱底检验。[一枚质量窗](modulus/tail.md)也足够，只需检验该文低温尾的指数及系数 | X301、[质量嵌入](atlas/causal.md)、[质量局域](weakform/local.md) | 余弦差是有界乘子，曲率仍用形式读取。几种热尾均未由 W 给出 |
| X345 | [高次负增长](modulus/amplification.md)表明若一次曲率有严格正下界且不共形，高次比值下确界必指数趋于负无穷。[精确指数](modulus/transfer.md)等于对数能量耦合宽度的一半 | X301、[光向复制](copy/pair.md) | 精确等式另用一次曲率双向界。尚未取得所需一次下界或耦合宽度 |
| X346 | [逐段移动的恢复代价](copy/loss.md)上盖两整楔的联合响应。[平稳极限](copy/stationary.md)迫使单向能量收缩群有非真空固定分量。[指定剖面的交织](copy/implement.md)使整楔的 Bures 距离平方至多 $Cwm/(b\sqrt{ab})$ | X174 的压强条件、X333、[光面测度](action/moment.md)、[局部核性](equality/phase.md) | 位移长 $w$、高 $m\le b/8$，两楔间距 $a,b$。平稳极限需保真空、保右楔及光面位移，收缩假设未证。交织可为收缩 |

## 四腿条件的平移通量

下表取 W、分离四点共形和 $B=0$ 分支。所用 H、(P) 由 X334。$q=2\Delta$，$d$ 为初级维数，$j$ 为自旋。

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X347 | [轴上导数](pairsector/slope.md)及[球面上的波动式](pairsector/wave.md)把旋度势的端点条件改写为七维球平均。[轴上的非切向极限](pairball/axis.md)可对固定自旋取绝对收敛 | X302–303、[首项归一化](pairball/polar.md) | 球面式只在给定开片使用。没有把逐家族导数直接与端点极限交换 |
| X348 | [相邻自旋的双余弦式](pairball/diamond.md)和[双角原点](pairsector/origin.md)给 $-q/\pi=\sum_{d,j}\alpha_{dj}P_{d-2}'(0)P_j''(0)$，绝对尾为 $o(L^{q-2})$。[Beta 权](pairball/beta.md)可改测类时相位 | X347、X303 | 和式有号。若全部 $d-q$ 为偶整数则排除该分支。一般情况还缺相位抵消 |
| X349 | [抽象自旋二例子](pairsector/example.md)用快降有号系数同时满足上述开片及端点通量 | X348 | 只限制由谱上盖及局部等式推导的路线。没有实现四点交叉或真实共同应力 |

## 中面给定后的真角比较和法向交换子

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X350 | [扣除闭面各自的得分](mask/interaction.md)有强极限。[多张平面上的任意紧片](mask/patch.md)有联合芽得分，各紧子片投影相容，其 $L^p$ 界为 $C_{p,\epsilon}\sqrt n\,s^{-\epsilon}$ | X338–340、[整层取交](mask/cantor.md#取交) | W。平面取法向，$s$ 为最小层距，$n$ 为层数。闭面没有假设单面的得分极限 |
| X351 | [等时磁多项式](membrane/equal.md)上有 $B_s=sD_{\rm mag}+O(s^{1+\gamma})$，$\gamma<2-2\Delta$，双交换子为零。[外部磁词的混合交换子](membrane/mixed.md)在四阶起均为 $o(s)$ | X340–341、[单层差](mask/current.md) | W。等时磁迹未必生成整面芽。外部词的三阶直接估计要求 $2\Delta<4/3$ |
| X352 | [贴面磁词](mask/entry.md)的条件协方差平均绝对值至多 $CR^{-2}\log^M R$。[双白环](mask/buffer.md)允许两端改为任意真盒读数，衰减为 $R^{-2\Delta+\epsilon}$，可共同使用已知真角 | X334、[真面条件协方差](mask/covariance.md)、[真角旁的多段分隔](transmission/ramp.md) | W。后者给有限个真角长方体后使用，控制固定高矩。在夹层内加真盖还有任意快降 |
| X353 | [给定完整中面和邻片](comparison/cap.md)后，邻面整层预测截到半径 $R$ 的一阶误差为 $O(\sqrt s R^{-1-\alpha})$。[双面投影后再读盖](comparison/cap.md#投影以后再读盖)亦得同阶界 | X352、[远白报告](mask/far.md)、[夹层串联](membrane/slab.md) | W。$R\ge s^{-\eta}$，$\eta>0$ 固定。条件于局部片后用 Hellinger 及稀疏二进表。先固定几何取原格上极限 |

## 普通单根的整段损失和二荷增长历史

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X354 | [齐次磁化的两种单位](aperture/history.md)及[增长历史下的单根命中](column/history.md)使二荷盒和 $Y$ 的全尺度正下幂足以给 H。[两硬壁间的纵场](aperture/singular.md)还允许能量指数大于 $2\Delta$ 的奇异测度 | X206、X332–333 的原格部分、[局部二荷斜率](surplus/local.md)、[楔内增边](winding/record.md) | 第一项无需 W。[多层稀疏环](screening/sparse.md)只在 W 且 H 失效的反设下作中间比较。奇异场使用 W、H。单根在弱磁区以 $fG(x,F_s)/u_s$ 为单位，$u_s=X_s/s^3$ |
| X355 | [单个二荷增长纪录](column/record.md)及[两个近纪录](column/pair.md)给完整窗上的磁矩损失。[跨尺度比较](twoleg/jump.md)得 $A_L(s)\lesssim\max\{(s/t)^6,(t/s)^{1/6}A_L(t)\}$ | X332 的网格、X354 的局部比较、[非高斯点裂](kelvin/orbit.md) | 原格。$A_L$ 是单根命中常数。小端 $t$ 要求二荷纪录或近纪录对的荷比下降。大端可任意 |
| X356 | [首越筛选](column/height.md)给所有尺度 $A_L(s)\lesssim_\epsilon s^\epsilon$，在普通超一次历史起点后只损尺度比的小幂。[后缀选档](twoleg/density.md)得 $A_L(2^n)\lesssim_{\epsilon,\sigma}2^{\epsilon D_n^\sigma}$，$D_n^\sigma$ 是 $Y_{2^n}/2^{\sigma n}$ 距过去最大值的二进对数差 | X355、[长段保留率](virial/record.md)、[前缀选档](winding/prefix.md) | 原格，$0<\sigma<1$。二荷增长纪录上及其固定倍率的一致常数无需 W |
| X357 | [弱根线性化](screening/linear.md)和[同图两条同号腿](screening/joint.md)将一根换为两枚任意弱根。单个二荷增长纪录上，普通桥命中常数 $\Lambda_L$ 一致有界 | X355–356、[第二次配偶](recurrent/stopping.md) | [两弱端的时间比较](aperture/thin.md)另保留稀疏集增益。乘积比较在任意尺度只损任意小幂，同图比较可按 $D_n^\sigma$ 计费 |
| X358 | [乘积命中](aperture/product.md)及[概率势的大窗分类](screening/potential.md)与[两端首次入口](aperture/interval.md)给三项等价条件。普通盒和 $X$ 全尺度超三半增长，或 $Y$ 全尺度有正下幂，或 $X$ 全尺度超一次增长且无高斯聚点 | X354、[同号四点](recurrent/stopping.md)、[亏损放大](recurrent/chain.md)、[迟返](axis/marked.md) | 原格。这里全尺度指所有 $t\le R$ 的相对增长。任一条件均给 H。X357 另给乘积比较的短证 |
| X359 | [停后自选小集](twoleg/volume.md)和[真实场路上矩](twoleg/field.md)给[三尺度收缩](twoleg/time.md)，小荷比损失尚不足时仍有 $A_L(s)\le\max\{K^{D_0},K^{-1/30}A_L(t)\}$ | X355、[停后小集](virial/adaptive.md)、[实际腿换位](amplitude/face.md) | $K=s/t$ 足够大。三个尺度均有普通超一次历史，$r\le sK^{-B}$，且 $q_r\le C q_t$，$q$ 为二荷轴值平方根与普通轴值之比 |
| X360 | [普通历史的单根上盖](column/ordinary.md)将 X356 推到每个 $X$ 超一次增长纪录。另一方面[带首越的区间增量](aperture/height.md)在 $x_j-x_i\ge(j-i)/2$ 时有 $a_j-a_i\le x_j-x_i-(1+\delta)(j-i)+C$，另一支直接下降 | X355–356、X359、[短波筛选](endpoint/band.md) | $a_j=\log_2 A_L(2^j)$，$x_j=\log_2 X_{2^j}$。普通历史的时间输入由 X359 提供。两法均为原格 |
| X361 | [选择此前的最大值](twoleg/complete.md)给**全部尺度的单根命中常数一致有界**及 $X$ 全尺度超一次增长 | X360、X359 | 不假设 W。取 $m$ 最大化 $x_i-(1+\delta/2)i$，先从普通历史得 $a_m=O(1)$，再用区间增量，不要求另一端有任何纪录 |
| X362 | [接近单根纪录的任意长后缀](aperture/record.md)有统一超三半增长。由 X361，**$X_t/X_R\lesssim(t/R)^{3/2+c}$，$Y_t/Y_R\lesssim(t/R)^\gamma$ 于全部 $1\le t\le R$，且 H 成立** | X355–356、X358、X360–361、[点裂与复返](kelvin/orbit.md) | 原格候选证明，待复核。因 $a_i$ 一致有界，长度超过固定门槛后均满足近纪录条件。排除全部高斯弱聚点，尚未唯一化不同非高斯极限 |

## 全尺度增长与原格正场压强

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X363 | [修正单根纪录](aperture/drift.md)用 $a_j+\epsilon\log_2(1/D_j)$ 的历史最大值同时压住 $A_L$ 和同盒四阶亏损 $D_j$ 的倒数。[逐次首入](column/meeting.md)另从一致命中给出远端两根到小盒的二荷单位上盖 | X356、X360 的区间增量、X362 的近纪录增长、[尺度放大](recurrent/chain.md) | 第一法不使用 X359 的三尺度时间。第二法用 X361，在非高斯遍历分量上得严格斜率，亦可接 X358 |
| X364 | [区间的上幂缺口](operator/drop.md)和[一格增量](screening/step.md)给 $(R/r)^{3/2+\epsilon}\lesssim X_R/X_r\lesssim(R/r)^{2-\epsilon}$，单步 $r(X_{r+1}-X_r)/X_r\le2-\epsilon$。二点的离散拉普拉斯有一致正下界，单位为 $G(x)/\lvert x\rvert^2$ | X362–363、[牛顿核四点检验](../continuity/free.md)、[锥内差分](../large-charge/conedrop.md) | 大半径的原格结论。相对幂不等于确定指数，单步下界未提高到三半 |
| X365 | [齐次磁矩](operator/envelope.md)、[相邻档比较](operator/record.md)给出[正场压强和响应](operator/pressure.md)。在二荷纪录集上舍去任意小上密度后，[空盒吸收](operator/absorb.md)有指数质量，[柱与环](operator/cylinder.md)有固定倍率的 H、U | X356、[联合纪录](companion.md)、[横向行和](pulse/bound.md)、[扇区比较](../lee/spectrum.md) | 不假设 W 或全尺度相对增长。固定剂量在单位 $H_R=(R^3\sqrt{G(Re_1)})^{-1}$ 下取正紧区间 |
| X366 | [正场的局部极限](operator/bulk.md)和归一压强由同一列的零场磁律决定，压强的有限盒误差 $O(1/R)$，局部误差指数小。正场全局部反射空间有谱隙 | X365、[真二荷的内在性](drift/intrinsic.md)、[三组场](risk/background.md) | 先沿保留指标的聚点，尚未证明不同零场磁律给相同的响应 |
| X367 | [相对长度预算](operator/relative.md)和[末段选取](operator/uniform.md)使 X365–366 对所有 $D_n^\sigma$ 有统一上盖的指标成立。由 X362 取 $\sigma$ 小于二荷下幂，**H、正场检验 U、自然剂量的压强及正场重构均不需 W** | X365–366、X356、X362、[二荷上幂](../large-charge/chargedrop.md) | 原格推导待复核。U 是同一自由环的正场检验。把单盒恢复传到每一份聚点还须保持所用格距与同一极限律的对应 |

## 周期压强与平面比较的可用误差

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X368 | [全部正场尺度](operator/field.md)由同列磁律给出质量和压强的关系，小剂量磁化的统一上幂严格高于 $1/5$。[随机逐盒加场](twoleg/annulus.md)另给自由环 $F_R(H_r)\le C\exp(-cR/r)$ | X357、X362–364、X367、[真场剂量](wire/dose.md) | 盒和归一，分别保留原文的轴值单位。环取规定区域，同号硬端可一起替换。无需 W |
| X369 | [横向桥](cofinal/bridge.md)和[远隔二荷](cofinal/remote.md)用[三轴镜像](cofinal/image.md)控制[周期二荷总量](cofinal/total.md)。[易轴场](cofinal/axial.md)可给[奇绕整圈](cofinal/whole.md)计时 | [周期的同向路径](cofinal/README.md)、[二荷窗矩](amplitude/cycle.md) | 这些比较保留其原周期背景，奇绕整圈的反设为压强预算发散。后面的全尺度压强证明不需这一反设 |
| X370 | [圆盘共终上盖](cofinal/disk.md)与[未来压强尾](cofinal/tail.md)先在正下密度上成立。[单剂量到前缀](cofinal/prefix.md)及[周期压强界](cofinal/bound.md)给 **$\sup_n n^3(p_n-p)<\infty$**，故真实前缀 $P_k=O(k)$，各档对称加权预算一致有界 | X361–363、X365、[从柱到周期盒](cofinal/scale.md) | 原格。圆盘的上极限亦有限。尚未取得固定臂长割线的下极限。压强界与 X369 无依赖 |
| X371 | [闭口计费的切分](armmotion/cut.md)及[局部斜切](armmotion/slope.md)保留额外的方环项。[固定方向矩形率](armmotion/direction.md)不需该项有界。[沿端部扩格](armmotion/reach.md)排除有限直臂极限中的线性项 | X370、X306、[同高外包](secant/extension.md) | 直臂保留相应极限的取法。未证明 X26 撤回的无损方向 |
| X372 | [阶梯转矩](selection/torque.md)用一条固定阶梯同时压住所有近展开角的一阶矩，$\sum_{j\ge4}m_{2^{-j}}(k\log 2)\lesssim P_k$。直臂、有限割线损失、末端力及累计作功可和，恢复 $\alpha=j_0=p_*=0$ | X370、[局部角式](secant/corner.md)、[刚性移动](modular/trapezoid.md) | 原格。独立于 X243 的异侧项。另有[固定比例上的截平角](secant/clip.md)和[光滑双肩竖直读数](secant/vertical.md)，不依赖异侧链式 |
| X373 | [同一凸帽的短边](secant/sector.md)给 $\int_0^{k\log2}\lvert D_*(e^t)+N(2e^t)/2\rvert\,dt\lesssim P_k$。[有号比较](secant/balance.md)的末端平均误差至多 $CP_k[m^{-1}+(1+\lvert\log v\rvert)^{-1}]$ | X372、[方环闭口](secant/ring.md)、[圆角](secant/cap.md) | $m$ 为末端集长度。更快的角度下降率仍需另证。保留 $N$ 的有号项 |
| X374 | [周期磁点板](secant/field.md)、[热核动量差](secant/momentum.md)和[有隙磁点](secant/source.md)允许以有界收缩词替代热隙中原格的实际归一磁点 | X370、[负矩](../non-gaussianity/cascade/radius.md)、[磁点棋盘](stress/smallball.md) | 原格。对真全格及原文二幂周期横截面，仍需把指标和移动区域送入同一份极限试验 |
| X375 | [荷能和净流概率](cofinal/charge.md)给 $nE_n(q)\asymp-\log\Pr(W_{\rm flow}=q)$。$1\le q\le n^2$ 时单位为 $q^{3/2}$，以上为 $nq[1+\log(q/n^2)]$。立方环面 $\Pi_n\asymp1$ | X370、[转移谱](../lee/spectrum.md) | 周期时间，横截面取周期或自由侧壁。这里 $q$ 是正整数荷，非标度维数。双向量级未给常数的收敛 |

## 从有限投影到周期试验的判据

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X376 | [有限相邻差](fixed/chain.md)及[时间管](fixed/tube.md)将实图检验化为有限表。[一小片类空点](fixed/analytic.md)与[有界正弦](fixed/sine.md)再把二点和高阶合到[同一列 Gram 表](fixed/table.md) | X322、[整段平静](fixed/past.md)、[类空解析性](mirror/spacelike.md) | 若每份整段平静场有 $\limsup_m m^{3/4} K_m>-\infty$ 即有连续单调量及不动场的共形性。可各选子列。尚缺下界 |
| X377 | [上下两个实空间](fixed/envelope.md)及[同列近光试验](fixed/chart.md)在对数经验极限几乎处处给两种包络内的[高度一阶响应](fixed/response.md) | X370、[斜带混合差](modular/slope.md)、[推进](modular/graze.md) | 无 W。局部四项式没有给任意背景可加性，经验极限也未覆盖所有晚期时刻 |
| X378 | [共同增益下的私有噪声](relative/noise.md)使两份报告的高次差在大盒中自动收缩。原格复制可用大盒的判别距离同时控制小盒 | X308、[偶磁词的跨边](../os/cluster.md) | 仍须对实际格距取得指定的低阶或有限盒门槛 |
| X379 | [一只周期盒的匹配](multiplication/period.md)可由[正磁窗负矩](multiplication/bessel.md)换成固定网格及截断。[两端同时变权](multiplication/mixture.md)直接给秩至多 $\exp(Cm^3)$、误差 $Ce^{-c\sqrt m}$ 的两远真盒二阶预测 | X370、X45、[有界报告桥](multiplication/compact.md)、[磁场芽与径向带](multiplication/germ.md) | 需原文的周期小量。共形时得 $\log\dim E_D([0,L])\le C(1+L^6)$。可替换普通匹配和径向有限带，仍须处理平坦外微分和三点检测 |
| X380 | [两种同号主幂的实倾斜](multiplication/threshold.md)从下极限的曲率给宽窗及尾部检验 | X198 的磁窗定义、[全格距伸缩](normalization.md) | W。在尚未使用 H 的步骤区分上、下极限 |

## 两面之间只剩单个磁迹的端点差

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X381 | [远端镜奇投影](mask/remote.md)和[无限中面上的得分](mask/middle.md)延拓任意有限中片的投影。两个端片在 $\pm s$ 的单位盒内时，得分的 $1+\eta$ 阶范数至多 $C_\epsilon s^{-\epsilon}$ | X350、X352–353、[真带扩展](comparison/cap.md#已给中带) | W。$\eta>0$ 可依赖 $\epsilon$。完整中面的二阶界仍缺 |
| X382 | [双板保留单板基线](membrane/double.md)使所有偶阶 $C_s^{(n)}$ 有 $O_\epsilon(s^{n(1-\Delta)+1/2-\epsilon})$，二阶为 $o(s)$ | X351–353、[邻面读盖](comparison/cap.md)、[整层投影](membrane/limit.md) | W，外来词离面有正距离。逐级扩框后只在起始小框使用反对称。等时磁迹可以相互重叠 |
| X383 | [三板分胞的整组预测](membrane/tile.md)及[同胞和异胞的拆分](comparison/single.md)给 $C_{2s}^{(1)}=O_\epsilon(s^{1-3\Delta/5-\epsilon})$ | X382、X352、[夹层裁剪](membrane/slab.md) | W。同胞项用整体反号及真盒协方差，异胞项公平二分后整组计费。严格超过 $1/2$，不足以除以 $s$ |
| X384 | [三枚磁迹的混合交换子](membrane/triple.md)给 $C_{2s}^{(3)}=O_\epsilon(s^{3-13\Delta/5-\epsilon})$，故对正间距外来磁词，**每个 $n\ge2$ 的端点差均为 $o(s)$** | X351、X382–383 | W，$\Delta<3/4$。未得单个端点差为 $o(s)$，亦未由交换关系消去 X341 的生成元 |

## 两份正平移与相反方向的曲率判据

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X385 | [单向等距半群](weakform/semigroup.md)、[相位优化](weakform/velocity.md)及[质量频率的幂极限](weakform/gaussian.md)给反向曲率严格正下界时的渐近速度和频率估计。可取[窄对数窗](modulus/annulus.md)及[稀疏整数时刻](modulus/sparse.md) | X300–301、X342–345 | W，各自保留原文的角域或谱条件。[径向幂势例子](modulus/potential.md)区分纯抽象振子和磁场约束 |
| X386 | [固定代数](copy/fixed.md)恢复光面位移，[两份正平移](copy/remainder.md)将 $P_u=H_\infty+H_{\rm r}$ 强交换分裂。由[正振子](weakform/active.md)和[磁标签上的 Beta 混合](weakform/beta.md)控制余项所占份额 | X346、X370、X385 的单侧表示 | W、反向曲率 $\mathcal R\le P_u$、一次项自伴核心。余项与全部光面剖面交换 |
| X387 | [逐窗磁信号](copy/signal.md)和[横向切分](copy/row.md)使非共形时单位长度的信息损失至少为常数乘 $n^{1-3d}/\log^2n$，$d=\Delta-1/2$，与线性上界冲突 | X386、X346、X370 | 沿用 X386 条件。每步第一份平移加 $1/n$，第二份翻倍 |
| X388 | [等距半群的归纳极限](weakform/onto.md)恢复满射及自伴核心。故 **W 与 $\mathcal R\le P_u$ 推出 C**。等价地，只须在任一非空开形状上给 $F[w]\ge-K_0\Vert w\Vert^2$ | X370、X385–387、X300 的单侧等价 | 仅在文中指定的光滑域上检验。方向与 X300 相反，两边尚未取得任一。[单窗非正交](modulus/overlap.md)另给零半径重数约束 |
| X389 | [角向不变的等价质量形式](copy/equivalent.md)及[能量平均](copy/uniform.md)给双向判据。[固定向量与平均谱紧性](copy/mean.md)和[一份概率的平均收缩](copy/barycenter.md)给单向判据 | X287、X386–387 的分裂方法、X370 | W。保留自伴与图域条件。一份概率的支撑须生成实轴，不逐时刻要求收缩 |
| X390 | [动量极点](weakform/pole.md)使一腿由局域标量 $\chi=4[p,[J,\phi]]$ 替换的高阶截断全零。[数值交换子](weakform/central.md)及面压强再迫使 $\chi=0$ | X207、[磁场的谱条件](../os/time.md) | W。另需 $J$ 的平移与能量界、后裔局域标量性质。没有对一般余项取得后者 |

## 应力、角流及反射空间的局部读数

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X391 | [两份反射态间的伸缩系数](pairsector/slab.md)及[实时间带迹应力](pairsector/wightman.md)给出原磁 Hilbert 空间上的局域场，对称、守恒、伸缩维数三 | X334、[自由预测到整面](stress/sandwich.md)、[外幂](smoothing/visible.md) | W。分布意义的局域交换，未假设四点共形或给出一般测试的本质自伴 |
| X392 | [同域从属](pairsector/affiliation.md)及[局部平移荷](pairsector/charge.md)使应力产生磁场及自身的平移。[整时间薄板](pairsector/slice.md)及其紧支光滑类空弯曲的磁代数为全体有界算子 | X391、[原磁代数](modular/local.md) | W。尚未得到有限双锥的局部时间片条件 |
| X393 | [光面应力](pairball/null.md)在剖面位移下按 $v$ 的平移作用。由[楔制备高矩](pairball/moment.md)和[局域推进荷](pairball/boost.md)，$P_h$ 的相反楔制备矩阵元是 $h(y)T_{vv}$ 的光面积分极限 | X391–392、[平移算子笔](modular/pencil.md) | W，$h$ 为实光滑紧支。未断言积分在全域强收敛 |
| X394 | [角帽筛选](pairball/cap.md)及[逐自旋 Beta 权](pairball/ladder.md)分离自旋二通量。[两种螺旋度配平](pairball/balance.md)给出[没有补项的双角恒等式](pairball/joint.md) | X302–303、X347–348 | 另取四点共形和 $B=0$ 等原文条件。无补项仅指指定的谱组合，不是消迹证明 |
| X395 | [镜点对](hitting/fold.md)把响应化为对折图中的访问量。[真实角流](hitting/ward.md)在 W 下有唯一的全格距相位源极限，二点常数严格为正 | X334、[极向量的平面通量](stress/onlycurrent.md)、[角源](screen/source.md) | 不假设磁核共形。保留文中相位源及分离核的归一 |
| X396 | [全矩伸缩系数](hitting/coefficient.md)给球面芽代表。[守恒极向量的重数](hitting/unique.md)及[小球模板](hitting/relocate.md)分别给出角流的识别及角流、应力的任意阶精度恢复 | X391、X395、[离散谱](separated/spectrum.md) | W。重数限原文的内部扇区和成本。模板在球外预测及双热隙上使用 |
| X397 | [整面的一阶逼近](hitting/margin.md)识别局部量子激发的稀有平方尾。[两片的条件振幅](hitting/product.md)将磁空间完备性降到条件边缘积对真实联合律的一致绝对连续 | X334、[真角分隔](transmission/notch.md)、[磁场芽](entropy/domain.md) | W。平方根振幅能以有限个有界张量逼近。反向绝对连续仍缺 |

## 正二次场和整层白报告的变化

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X398 | [一次磁化的分盒熵](pulse/entropy.md)与[纯二次场上盖](surplus/neutral.md)、[同迹两次转向](surplus/turn.md)控制混合剂量。[有场偶极](surplus/dipole.md)及[四腿转向](surplus/branch.md)使[混合场压强](surplus/record.md)适用于每个二荷近纪录 | X206、X362、X367、[壳三点](../embedding/association/harmonic-bridge.md) | 最后一路无需 W。$h/H_s,\lambda\Gamma_s$ 有界时相对一荷、二荷及 $s^3$ 倍增压有界，双剂量趋零给一致小量 |
| X399 | [全部实色路](pulse/alltime.md)和[齐次横路](surplus/range.md)给全程时间与不同盒数的联合指数矩。[弱轴的质量](surplus/mass.md)在两剂量至少一项达自然量级时为 $1/s$ 量级 | X398、X334、[固定剂量时间下尾](screening/time.md) | W，保留原文上盖。纯二次场的横向结论不等于强轴无序 |
| X400 | [强轴自发磁化](surplus/order.md)在每个 $\lambda>0$ 有 $m_+(\lambda)\gtrsim\min(1,\lambda^{p/(4-2p)})$，可取某个 $p<3/2$ | [普通二点的严格下界](axis/strict.md)、[混合场](surplus/record.md)的定义 | 先取热力学极限再令正一次场趋零。对称自由态的一荷期望仍为零。无需 W |
| X401 | [整层棱柱](sampling/prism.md)、[重心剖分](sampling/flag.md)与[逐孔的幂等链映射](sampling/restore.md)把不发生迁移的项保留为一次真实条件平均 | X336–337、[星形积](sampling/star.md) | 棱柱需新增精度比随规模减小，留下交换孔与活动槽的项。整层反复迭代的总费用尚未控制 |
| X402 | [有限个光滑报告](sampling/window.md)保留局部钉扎下的分隔。[同时改变各胞后验](pulse/perturb.md)仍有多盒估计 | X337、[逐盒的真场转移](transmission/finite.md)、[贴边协方差](separated/raw-touch.md) | 使用所选格架与小局部势条件。允许按全部资料选小势，不任意变权资料的联合边缘 |
| X403 | [稠密表的平面配对](pulse/dense.md)和[移动交点](pulse/anchor.md)在固定格架按参数均方指数趋于应力迹。[可改整胞的三形式](pulse/gaussian.md)给[无限格架上的局部闭三形式](pulse/tail.md) | X402、X334、[三扇区](isolation/sector.md) | W。非共形会留下非零平移配对。还需与该配对相容且保持局部性的原函数 |

## 低频恢复、补样及四阶输运

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X404 | [任意阶消失矩](pruning/lift.md)的光滑窗在每个开集内恢复同一份完整磁场。[两份典型样本之差](pruning/shift.md)若非零，则适当局部 Sobolev 范数有定量发散。[环频单窗](pruning/cubic.md)的三次量恢复宏观磁窗 | [二荷指数](pole/exponent.md)、[同号平方](integrated.md)、[三半端点](endpoint/coincidence.md) | W。使用严格 $2\Delta<D_2<3/2$。环频窗的线性相关可快降，它的三次量仍保留远程磁场 |
| X405 | [弱高斯表](pruning/annulus.md)和[每点一位](pruning/bit.md)给外微分检验。[在噪声上加三个交换旋转](pruning/rotation.md)将真实平移速度改为数据线性速度 | X404、[三形式谱隙](hodge/cycle.md)、[交错差](hodge/cube.md) | W。非共形迫使文中第四阶常数比任意指定负幂更小。线性二点小不等于取得外微分下界 |
| X406 | [任意曲率的单角灵敏度](pruning/scale.md)及[两端同时释放](interior/release.md)保留格点回归主项。[有隙的各面真角](density/facet.md)可与中心同时匹配 | [多层对数矩](entropy/iterate.md)、[半空间的真角](entropy/half.md)、[单角筛选](pruning/README.md) | 原格。释放端点须有原文的四阶矩条件。凸盒各片留隙，未将闭合壳替换为这些片的并 |
| X407 | [不同方向强度](clock/power.md)允许按 $\sum_j k_j\lambda_j^{3/(3-2\Delta)}$ 支付跨时刻的指数费用。[高反向似然](density/obstruction.md)要求真角给定后双号穿越，[局部纵场](density/pulse.md)控制真实远壁及横向穿越 | X335、[成团截断](operator/sparse.md)、[真实密度势](density/potential.md) | 跨时刻使用 W。反向似然障碍为有限图。余项的高联合指数矩尚未给出 |
| X408 | [四次桥平均](interior/bridge.md)将 C 归到第四外幂的略高于一阶的矩。不共形时，[四维切片](interior/slice.md)和[整球](interior/chord.md)给出压缩至任意负幂的[发散长度线段](interior/length.md) | X334、[固定频带](hodge/fixed.md)、[凸输运](interior/README.md) | W，按逆输运外幂的权重选点。尚未从罕见集上排除这种集中 |
| X409 | [仿射维度上界](interior/rank.md)及[五次张量报告](interior/branch.md)在坏点附近只留五组典型信号。[逐组独立抽平移](interior/trajectory.md)允许不同表任意耦合 | X408、[细壳接线](smoothing/pin.md) | 每组需给定的边缘密度上盖。实际试验仍须从共同平移转到分组平移 |

## 统一分隔与全部磁聚点的局部性

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X410 | [一荷二荷的接线谐波](aperture/kernel.md)及[实测尺度比分档](twoleg/design.md)允许档间的指数改变，保留白表的相对信息增益。[穿过硬角的回避](aperture/mesh.md)只要求初始真盒数的指数超过该段的实测二荷斜率 | X357、X362–364、X368、[按剩余信息计费](fractal/gain.md) | 原格。两种指数都按实际比值计算。没有指定聚点的伸缩维数 |
| X411 | [原格多段白报告](twoleg/ramp.md)在已给有限个穿带真角长方体及已有底表时，独立参数平均的条件互信息至多 $C_K L^{-K}$，可在同一份真样本上作有限盒乘积 | X410、[贴真角的协方差](separated/raw-touch.md)、[信息密度](transmission/cost.md) | 全格和规定中心完整的自由图。先定 $L$ 和幂次再使盒足够大。不假设 W |
| X412 | [轴向长方体的一面移 $k$ 层](aperture/layer.md)，内盒或开外部向正距远端增读的信息至多 $Ck/n$。[任一磁聚点的单盒恢复](aperture/cube.md)给两张真表联合密度及互信息收敛 | X410–411、[白表分子的紧性](pressure/report.md)、[整层真角](../ising-ii/plane.md) | **每一条磁场收敛列、每个轴向长方体都有 (P)**。本侧任意固定厚度的内薄层足够。两表有正距，半径无例外 |
| X413 | [磁记录的局部性](aperture/local.md)给正距多盒的强投影、附加读数的条件分解、有限截面意义的开区 Markov 分隔、长方体边界的共同芽及聚点间的连续性 | X412、[格缝](entropy/gap.md)、[开区分隔](entropy/domain.md)的有限截面证明 | 不假设 W。额外原格测试可仍含私有随机性。未认定一层磁迹生成面芽 |
| X414 | [逐位置平均](multiplication/average.md)及[两个周期模板](multiplication/template.md)实现同宽匹配。[逐棵探测](multiplication/uniform.md)使指定两远真盒的无权二阶预测有秩 $\exp(Cm^3)$、误差 $Ce^{-cm}$ 的逼近 | X370、X379 的变权、X402、X411、[立即探测](sampling/probe.md) | 任意格距。两盒用各自真实边缘。对共形磁聚点，径向能量 $\log\dim E_D([0,L])\le C(1+L^3)$ |
| X415 | [固定的平稳光滑高度](twoleg/stationary.md)在端距为 $M$ 个单位时给计划平均条件信息 $Ce^{-cM}$，允许既有报告、穿带真角，亦能传给磁聚点 | X411–414 | 计划可为常数的一致任意小扰动。未将逐点完全相同的高度作为特例 |
| X416 | [两周期振幅的变宽配合](multiplication/modulated.md)及[球面降级](multiplication/sphere.md)把非高斯共形聚点族的可数性归到普通的四到五奇值和维三三点检测 | X414、[变宽](isolation/rank.md)、[四到五奇值](isolation/fifth.md) | 不再另假设普通匹配、H 或径向有限带。奇值和三点两项尚缺。实际选择还须将极限限制在所测族上 |
| X417 | [薄壳内的时间下尾](screening/collar.md)和[正场剂量导数](screening/slope.md)给[任意长宽比的正场屏蔽](screening/wall.md)。[普通桥几何像](screening/trace.md)与占据时间同支撑，W 下维数为 $3-D_2$ | X357、X362–364、X368、[时间单位](pressure/dimension.md) | 正场壳有逐点联合密度的上盖及私有报告后的条件估计。反向比较未得。无 W 的桥维数按时间单位的上下增长读取 |
| X418 | [有限张 Lipschitz 图上的内逼近](aperture/germ.md)给有界 Lipschitz 开集和开外部的真角投影，内外共同的单侧界面芽及给定重叠域后的正距条件绝对连续 | X411–413、[多段先验信息上界](twoleg/ramp.md) | 含球面，不要求伸缩律。一般 Lipschitz 面不声称 X412 的逐层速率 |

## 区分不同磁场的原格与平面读数

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X419 | [同号两团的逐点估计](column/point.md)与[原点二荷响应](column/curve.md)给分辨全部磁聚点的连续曲线。[周期外场的二荷斜率](column/period.md)可只按同一试验的实际压强定标 | X363、X368、[二荷内禀性](drift/intrinsic.md)、[单腿降阶](pole/lower.md) | 不假设 W。可检测两律不同，未证实际曲线收敛 |
| X420 | [两个无偏二值报告的互信息](column/bit.md)在一张截面上实现同类分辨。[平面选择](column/choice.md)用两个倍率判伸缩不动，用单个参数检测访问的可数交 | X419、X412、[访问判据](isolation/passage.md) | 实现可用有限自由盒，保留相应的半盒条件核。若 W 失败，文中的单一读数在充分大的参数处有非退化的聚值区间 |
| X421 | [单位强度的有向场端](operator/cloud.md)局部全变差收敛等价于 W。[实剂量的局部变权](operator/activity.md)给跨两半空间的指数最大相关和伸缩导数 | X366–368、[越界压强](risk/background.md) | 按 $tp'(t)=1$ 选单位。伸缩与整表点数的指数变权相接，不需要 W |
| X422 | [一组场端对另一组的计数](operator/score.md)及[体积似然](operator/likelihood.md)给相对熵密度、面积误差及局部渐近正态。[一次大盒亲和度](operator/equality.md)给 $\exp[-9b^2/(8\chi)]$ 的上界，一处取等当且仅当整个伸缩轨道固定 | X421、X368 | $b\ne0$ 是体积平方根尺度的伸缩量，$\chi$ 为计数方差密度。未得平静场上的反向估计 |
| X423 | [两个伸缩位置的磁矩几何平均](operator/midpoint.md)将压强沿轨道严格单调归到一项中点配分的单侧符号 | X421–422 | 只需沿所述一列大盒平滑平均。符号未证，未用裸磁核导数假设 |
| X424 | [真周期 Gibbs 的局部转移](fixed/torus.md)给任意零场外图的局部真角误差 $O((r/R)^{2\sigma})$，$\sigma>1/2$。[两盒中的一列](fixed/column.md)可一致逼近任意连续读数 | X370、X413–414、[小接线](smoothing/pin.md)、[小孔](stress/hole.md) | 局部真角比较不包括任意非对角的量子插入。实列允许以同一外腿配不同的正弦源 |
| X425 | [单个连续标量](fixed/continuous.md)可在整段平静集的稠密子集上检验。任意伸缩不变概率若有该标量的非负平均，其支集内全部场伸缩不动且共形 | X376、X424、X364 | 原格符号未证。只验某个经验极限不足以排除支集外的过渡 |
| X426 | [近光一阶响应的最大公共加性下界](fixed/measure.md)给正算子值测度。[双缝的规范纯化](secant/canonical.md)给四个象限固定边缘时的共同最优纯态 | X377、X370、[周期面纯化](secant/period.md) | 另有[端点的水平段比较](secant/platform.md)。需证明测度取满。共同最优态的唯一性限于忠实对称边缘 |
| X427 | [原格可和费用下的良时刻](selection/good.md)只留一个与半径、窗偏移无关的非负数 $\beta$。可将每个不动场的全部剩余数至多可数、同一数的固定角势差以及局部访问作为端点条件 | X370、X372–373、X425、[局部访问](isolation/passage.md) | X305 的时刻选择已有此替代，不用 X318。仍缺盘势负变差的一致绝对连续、严格单调或平静识别及端点条件 |
| X428 | [窄频带的周期磁波](column/band.md)只在第一谐波齐次正场上加任意固定窄频带的弱调制，以一条压强曲线分辨全部磁聚点 | X368、X419 的周期定义、[正场全谱隙](operator/bulk.md) | $R^3\mathfrak p(h_R)=1$ 校准强度。保留固定背景，扰动可含两个内部方向。未证明曲线全列收敛 |

## 角向能量、短模流与迹的光面积分

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X429 | [离散收缩](copy/period.md)保留周期主动能量，[一周期平均](copy/periodic.md)使一个非零时刻的能量不增也足以得 C。[固定横宽](copy/narrow.md)可替代逐窗比较中的宽度放大 | X386–389、X370 | W，第一项保留一次项的自伴、紧时间段图界等条件 |
| X430 | [总动量与推进](copy/fiber.md)的复制配合[有界酉的相位传输](copy/pulse.md)给反向曲率违例的必要条件。加上图界可读[同一生成元远处谱段的传输](copy/passage.md) | X388、X300、[两对坐标](action/radial.md) | W。若相应侧不等式违反，则指定方向的传输范数趋于一。尚缺严格小于一的方向 |
| X431 | [磁高斯误差](modulus/perturbation.md)和[有向切线](modulus/tangent.md)接[在参照能量上重建嵌入](modulus/rebuild.md)。有单向有限图界时，只需[逐输入积分](modulus/integrable.md)在真实质量图核心上有限 | X287、X385、X389、[一次半径](atlas/causal.md) | W。所需积分权为 $e^{-2(1-d)s}$，$d=\Delta-1/2$。未证明半群有限界或积分条件 |
| X432 | [固定输入的割线](weakform/focus.md)、[随机平均的强预解极限](weakform/average.md)及[平移分裂](weakform/division.md)将 X388 的条件换成每个固定测试自己的下极限 | X385–388、X370 | W。可在 $\sqrt{P_u}$ 图核心上检验。没有把固定向量的下极限当作算子序 |
| X433 | [一次热终点](weakform/heat.md)的范数损失可由[固定的楔制备](weakform/mirror.md)和五个酉算子的乘积比较 | X432、[楔的模中点](action/README.md) | W。只须一份固定相对步长，保留一阶差的符号条件 |
| X434 | [相反楔上的迹公式](pairball/trace.md)将 $P_u-\mathcal R$ 表成真应力迹在光面上的交换子积分。[磁点中点](pairball/midpoint.md)同时读出虚轴增长。[轴上势的联系](pairball/bridge.md)排除 X349 的零旋度例 | X393、X394、X348–349 | W。前两项无需四点共形。最后一项另用四点共形和 $B_{\rm mag}=0$。相反楔尚未给 X388 的同槽符号 |
| X435 | [类空转移动量](pairsector/ray.md)上的横向无迹应力只付一次能量。[局部时间片](pairsector/advance.md)可归到局部平移荷的一次相对下界 | X391–393 | W。类空上界不覆盖类时频率和迹，未得所需相对下界 |

## 正时间预测上的对称型和单差的一次极限

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X436 | [正侧几何导数扣除各缝得分](membrane/reflection.md)给反射空间的对称型 $Q$。[实际整面向量](membrane/vector.md)和[单侧有隙时的正则](membrane/endpoint.md)将第二槽延到整面的 $L^p$ | X340–341、X381–382、[时间仿射正型](coboundary/affine.md) | W，$p$ 充分大。正时间平移平均后代表具有低于半阶的时间正则。未证 $Q$ 为正，也未证传播交换余项消失 |
| X437 | [上、下端片得分相加](mask/leg.md)定义真实中面变量 $L_s(A)=sU_s(A)$。[逐级加入两盖](mask/octave.md)得单差 $O_\epsilon(s^{3/2-\Delta-\epsilon})$。[一枚磁腿的高矩](mask/root.md)可取任意 $p<2$ | X381、X383、[真面预测](mask/entry.md) | W，单腿密度有界、半径 $r\ge s$ 时 $\Vert L_s(A)\Vert_p\lesssim r^{3-\Delta}(r/s)^\epsilon$。未断言 $U_s(A)$ 强收敛 |
| X438 | [任意平面紧片芽的有限传播](mask/causal.md)允许对两侧都付小孔误差。[孔外测试的高阶近似](mask/puncture.md)使 $E[F L_s(A)]=s\ell(F,A)+O_\gamma(s^\gamma)$ | X437、[面上小孔](mask/hole.md)、[空球高阶差](channel/mesoscopic.md) | W，$F$ 具有各阶矩及二阶小孔误差 $O(r^\sigma)$、$\sigma>\Delta$，$1<\gamma<\min\{2,1-\Delta+\sigma\}$。含任意固定个有隙预测的积 |
| X439 | [小盖与开孔](membrane/curvature.md)给正侧向量的 $E[r_F P_s A]$ 一次展开，余量 $O(s^{1+1/20})$ | X436、X352、[整面后远端](mask/remote.md) | W，正侧磁词有固定时间间距。给单个热测试对一枚磁迹的导数，独立于 X438 的孔外测试论证 |
| X440 | [带热增量的邻面截断](comparison/weighted.md)使两份预测差之积可截到邻片，误差 $O_\epsilon(sR^{-1+\epsilon})$。[一枚磁迹跨两端](membrane/crossing.md)据此得到 **$C_s^{(1)}(f,g;A)=s\ell(fg,A)+O_\epsilon(s^{2-\Delta-\epsilon})$** | X353、X382、X437–438、[整面加权比较](comparison/cap.md) | W。$f,g$ 为正时距单侧磁词的整面预测。截断式在 $R\ge s^{-\eta}$ 取充分接近一的矩。单差极限对乘积本身线性，仍待消去 |
| X441 | [法向旋转和 $Q$ 的交换](membrane/boost.md)在正时间光滑体窗上给切向特殊共形的等时作用，留下 $-\ell(fg,x_i a)$ | X436、X440 | W。两份法向差商同时取同一步长，不要求它们各自有导数。仍有单差和传播两项需要处理 |

## 真面局域、共同标签与易轴

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X442 | [远端的一荷项](aperture/principal.md)识别平方根密度和私有报告互信息的首项。[位置可变的真盒读数](aperture/window.md)在一荷单位有磁线性主项及正幂误差，半周偶读数在二荷单位强预紧，极限为局部磁函数 | X410–413、X418、[普通历史](pole/history.md) | 任意磁聚点，盒读数有界，盒径为观测尺度的小量。二荷单位可含中性项 |
| X443 | [趋向球心的三列位置](aperture/sphere.md)上内外预测的 Cauchy 取等足以推出该聚点的整场共形律。偏心比取 $t_n,2t_n,3t_n$，$t_n\to0$，成比例误差 $o(t_n)$ 已识别二点幂 | X442、X418、[远根](mirror/tube.md)、[尺度平均](mirror/logarithm.md) | 所有球半径。未取得该检验 |
| X444 | [同一热双面](cofinal/diagonal.md)上的四根法线可同时实现半面及平移。[面片投影局域性](hitting/support.md)给真半面条件投影与磁投影对易，允许有限正则孔 | X370、X397、[局部酉](fixed/entire.md)、[半面](action/half.md) | 后项暂按 W、U。前项用菱形穷竭，未包括任意倾角 |
| X445 | [正离细缝的平方和](cofinal/slit.md)、[分片逼近](cofinal/piece.md)及[缝端](hitting/end.md)给[任意小网格](cofinal/grid.md)上的磁乘子强星逼近。可在同一范数球内取有限个互离片 | X397、X444、[穿带挖孔](transmission/notch.md) | W、U，有界有限矩形并允许正余量。尚未扩至全部物理算子 |
| X446 | [漏一片远半面](screening/omit.md)及[漏任意小的固定远矩形](screening/tile.md)时，两片条件独立重抽相对真律反向一致绝对连续 | X397、X444、X445、[线外读数](action/line.md) | W、U，正则分区。重抽仍给定该矩形，只在检验时漏读。无关于矩形趋空的一致模 |
| X447 | 给定余面，真律相对条件积的密度零区恰为[共同离散标签](armmotion/label.md)不等之处。余面加[一份上半壳](armmotion/hemisphere.md)可恢复标签，[固定高度的算子提升](hitting/lift.md)保持该等式 | X397、X444、[磁楔对偶](modular/duality.md) | W、U，半面与远方窗。标签平凡尚未证明 |
| X448 | [磁条件期望的对角投影公式](armmotion/pinching.md)对有隙方窗物理读数成立。联合态对磁压缩态的相对熵至多标签熵。磁空间投影在物理空间上属于全局磁代数的中心 | X320、X447、X397 | W、U。熵界需另一侧读数与投影对易。缺长条上次线性熵界或等效上盖 |
| X449 | [接线 Ising 有效耦合的逐边导数](density/edge.md)、[固定振幅窄缝](clock/seam.md)与[两端交比](clock/neutral.md)给原振幅律下两色同图的额外幂。[绕行代价](density/witness.md)逼出同图四臂 | X367–368 的 H、[阻断事件](density/obstruction.md) | 导数为有限图结果。两色估计区分未接线和全正振幅律 |
| X450 | [允许自选的同图曲线](clock/contour.md)与[交叠内胞的联合重采](clock/union.md)可分别控制异号冲突和跨色统一 | X449 的符号图背景、[异号分离](entropy/conflict.md) | 仍缺同一真实振幅下覆盖整个切面且允许重采的低代价几何 |
| X451 | [高阶增序响应](surplus/moment.md)、[强轴远处起伏](surplus/spread.md)给[自然剂量自发磁化](surplus/strong.md)及指数 $\Delta/(3-D_2)$ | X398–400、[混合一荷核](pulse/alltime.md) | W。自由穷竭后再从正侧撤去一次场 |
| X452 | [所有半径的易轴](surplus/full.md)给 $\lambda\Gamma_s\asymp1$ 时 $m_+(\lambda)\asymp\sqrt{g_s}$ 及混合正场的弱轴质量、行和与压强。[截断盒增压](surplus/bulk.md)误差为逆边长阶 | X364–368、X451 的原格论证、[齐次场](surplus/record.md) | 无 W。$g_s$ 为一荷轴向二点，$\Gamma_s=s^3b_s$ |
| X453 | [二荷磁化取等](surplus/equal.md)识别有序场的归一偶磁矩。[纯二次场轴](surplus/edge.md)上磁聚点决定正侧的归一自发磁化及局部联合律，自由态给两侧等权混合 | X452、X451 的增序、[一轴](operator/axis.md) | 正二次剂量至多可数个间断点例外。W 下无例外 |

## 后验尾、局部改值和等时单腿

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X454 | [全部内胞可同时改值](pulse/tube.md)。[同域弱行](sampling/replica.md)和[等待长度生成函数](sampling/energy.md)把路径合并为正收缩和插行，控制线性次数的迁移 | X401–403、[体窗压强](comparison/source.md) | W。生成函数尚未推到参数一 |
| X455 | [四行的重心配对](pulse/simplex.md)给四活动行的指数检验。[交错 Hermite 投影](pulse/hermite.md)在升振幅后只保留三次项 | X454、[单纯谱隙](sampling/simplex.md) | W 用于非共形下的必要条件。投影本身适用于一般高斯报告 |
| X456 | [连续时间的整个函数](sampling/analytic.md)与[虚轴反演](sampling/speed.md)使非共形要求后验前四特征值和的积分 $V_4$ 满足 $\Pr(V_4\ge u)\ge l^{-C_\epsilon}e^{-(1+\epsilon)u-C_\epsilon\mathcal V}$ | X403、[真实布朗试验](pulse/gaussian.md) | W，选有正配对的设计，$0\le u\le cl$。$\mathcal V$ 为确定观测时钟的总相对变化，需至多小常数乘 $l$ |
| X457 | [撤去网格](sampling/continuum.md)以任意固定阶后验累积量的高频误差给**完整齐次白报告**的同一必要概率下界 $\Pr(V_4(L)\ge u)\ge L^{-C_\epsilon}e^{-(1+\epsilon)u}$ | X456、[全表 Hilbert–Schmidt 协方差](isolation/white.md) | W 和不共形，任意固定正强度，$0\le u\le cL$。证明某处 $\log L=o(u),u=o(L)$ 的严格 $1+\delta$ 上尾就能推出 C |
| X458 | [确定性逆热流](interior/speed.md)给 $V=2\int_0^1t\Lambda_4(C_t(Y_t))dt$ 的必要尾率 $(1+\epsilon)/2$，允许只检验某段实际伸长 | X455–456 | W 和不共形，固定截断有限窗设计。这里的路径律与 X457 不同 |
| X459 | [五个典型标签的矩凸组合](interior/barycenter.md)及[并列的局部质量](interior/selector.md)要求两处近最大分量。[优先匹配](interior/priority.md)、[位移约束](interior/resolvent.md)和[外幂加权](interior/separate.md)在至多 $k$ 座远盒外保留比较 | X408–409、X454、[凸输运](exit/monge.md) | 并列结论用 W 和不共形。互远盒比较须放大主坐标的相对权，未恢复辅助块的原单位 |
| X460 | [弱矩下的极点积分](multiplication/weak.md)、[主子式切片](multiplication/minor.md)和[五坐标改值](multiplication/five.md)给[一次坐标平移](multiplication/increment.md)的充分检验。[投影位移](multiplication/motion.md)已得自选改值的一阶矩消失幂 | X416、[逐坐标位移](witten/minor.md) | 用于共形候选族的可数性。高矩增量及维三三点检测未得 |
| X461 | [细圆管的面积配对](pruning/circle.md)将伸缩及竖直平移的积分化为有向面积乘应力迹 | X403 的三扇区背景、[分离谱](separated/spectrum.md) | W。沿圆周的局部原函数分解尚缺 |
| X462 | [给定孔外的逐框增量](twoleg/frame.md)按环带定位奇部。[零高度的光滑核](twoleg/exterior.md)对孔外投影同时取切向和法向导数 | X438、[一枚磁腿](mask/leg.md) | W。逐框界在外测与框同量级处仍有剩项 |
| X463 | [三扇消失矩窗](pruning/plane.md)及[非局部余项](pruning/nonlocal.md)给等时测试的必要误差。对[单一固定的单位质量窗](pruning/root.md)，若 $R^\Delta$ 倍的 $U_1$ 三维局部最优 $L^p$ 误差某个正矩在几何尺度平均下极限为零，则 $\ell(f,A)=0$，含多份有隙预测的乘积 | X438、X440、[等时导子](membrane/equal.md) | W，$p<2$ 充分近二。局部逼近率未得。这里只处理混合单差一次项 |

## 点表、正源更新与平面选择

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X464 | 单位强度点过程的[一个特殊共形恒等式](operator/special.md)等价于对应零场磁聚点共形。[完整两组分离](operator/dependence.md)给[一次特殊共形变换后亲和度](operator/mobius.md)上极限为一的等价检验 | X421–422、[实色配对](../large-charge/fieldpair.md) | 不预设伸缩。变换参数为体积平方根的倒数乘固定非零数。未证明重叠下界 |
| X465 | [对负号取补](operator/cover.md)得强 Rayleigh 表，两组有界单次改动的函数协方差由真实横曲率控制。[独立揭露](operator/reveal.md)有精确核演化，给[留取后与全外部的条件分离](operator/conditional.md) | X464、[稳定逼近](../lee/response.md) | 正实活动度，留取比例与一有统一间隙 |
| X466 | [后验表的交替路交换](operator/exchange.md)给每个条件下两组全变差至多两倍条件横核总和。逐路翻色链谱隙等于翻转率 | X465、[二分匹配](../sector/matching.md) | 两份独立后验样本，允许两号正活动度不同 |
| X467 | [高频整数动量](column/integer.md)、[稀疏源的压强展开](column/sparse.md)及[每胞稀疏层](column/cantor.md)可在同一个公周期、去掉预定有限低频后分开磁聚点 | X428、X368、[实色开路](../lee/screen.md) | 剂量需正背景，指定小盒内只动 $o(R^d)$ 个格点，$p<d<3/2$ 如文中 |
| X468 | [带锚点的单方向检验](column/ward.md)及[一次变权的点表检验](column/detector.md)只用一二阶计数。非共形时所构造的缺损对无原子取参几乎必定非零 | X464–465、X467 | 不预知磁维数。尚未控制真实缺损 |
| X469 | [两份实际表的反对角相消](relative/chord.md)和[均方曲线](relative/average.md)分别允许只做单侧近距比较或先积分互易误差 | X420、[相对切图](relative/metric.md) | 两种选择判据。相应真实相对估计尚缺 |
| X470 | [逐格胞正源](relative/source.md)给两域间的解析紧更新、同一倍率不动端点的单射及实际割线。[两号复源](column/rayleigh.md)把换源的全部导数误差提高到指数级 | X419、X465、X467 | 两号源位于开右半平面的固定紧集。缺往低剂量的相对控制及互易 |
| X471 | [同一周期定荷向量](secant/vector.md)对半径及时长 $R$ 的局部量子热词给 $O((R/n)^{1/6})$ 的低能误差，可插入[任意厚度的经典历史](secant/history.md) | X370、X374、[六面预测](../continuity/prediction.md) | 周期 $n\gg R$。所用词与辅助收缩须按局部几何布置 |
| X472 | [两组错开斜带](fixed/alternating.md)使扣除公共加性测度后的一阶余项在横向递增改参下不变。余量可用正平台与其相反数检验 | X426、X377 | 无 W，仍缺该质量检验 |
| X473 | [异侧长斜翼和薄带](selection/band.md)给除以相对厚度后的角档可和界，允许两边跨过参考线及各自带内附加条件。恢复 X243 中需要的异侧平均小量 | X370、X372、[水平力](secant/platform.md) | 原格平均。X243 原链式比较仍撤回，此处未得 X284、X304、X318 的快率 |
| X474 | [平静过渡的一对有序不动聚点](selection/passage.md)可替代逐步严格单调。[沿一根轴作纪录](selection/record.md)把高阶试验限到单侧二点斜率纪录 | X425、X427、[访问条件](isolation/passage.md) | 未得平静场上所列不等式。端点比较和局部访问仍须另证 |

## 热损失、光面最低扭率与局部时间片

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X475 | [正向热步](weakform/outward.md)的边界损失 $D_T$ 是两份实时间酉之差的正积分。由[随机时间的尾](weakform/tail.md)与[时间平均标签](weakform/label.md)，在真实图稠密输入上有 $D_T[v]\le H[v]\int_0^Te^{(1-2d)s}ds$ 即得 C | X431–433、[振子谱](copy/harmonic.md) | W，$d=\Delta-1/2$。这里 $H$ 是质量平方除以四。未证所需上界 |
| X476 | [混合内积](copy/mixed.md)及[一条磁热轨道](modulus/one.md)只需一枚磁输入的加权损失。[非零磁迹](copy/single.md)及[图闭包](weakform/trace.md)允许在实际质量域内逼近纯磁输入 | X475、X431 | W。需所述加权可积性，或相应的图闭包条件 |
| X477 | [真实楔内单磁窗](weakform/probe.md)可换成[一枚有界局部制备](modulus/bounded.md)。[低频过滤](weakform/filter.md)及[推至无穷的终端](weakform/terminal.md)给另外两种实际检验，后者允许整锥标准投影非满 | X475–476、X433 | W。低频下界或终端损失有限仍待证 |
| X478 | [相邻热长](copy/difference.md)与[略低门槛](copy/near.md)给[临界权增长](copy/critical.md)判据。用[低谱切分](copy/low.md)、[次指数余量](copy/stretch.md)及[热轨道对数凸性](copy/convex.md)，只需单枚真实磁高斯 $g$ 满足 $\limsup T^{-1}\log(2+D_T[g])\le1-2d$ 即得 C | X475–476、X431 | W。也可用一段正时长损失有限与一列小半径权有正确主幂。两条件均未证 |
| X479 | [一次短时模共轭比较](modulus/short.md)给 $\rho_b(s)\le(1+b(1-e^{-s}))^{-\Delta}$，只需一个充分短的固定参数对取等即得 C。不共形时有与半径二次矩亏损成比例的严格差 | X431、X475、X477 | W，$b,s>0$ 且 $(1+b)s$ 足够小。缺反向比较 |
| X480 | [偏心点对的光面密度](pairball/profile.md)确定正剖面。[纯自旋二的光线积分](pairball/abel.md)与[有限自旋](pairball/finite.md)限制活跃自旋只有二。[远端上盖](pairball/tail.md)及[最低扭率](pairball/minimum.md)给一般情形 $1<\tau_*\le2\Delta$，$w_{2+\tau_*,2}<0$ | X434、X394 | W。除光面密度外另取磁四点共形、$B_{\rm mag}=0$。最低扭率只指与真实螺旋度二配对活跃的谱，未排除该分支 |
| X481 | [两列有号谱](pairsector/mixture.md)可满足所列中点式，[质量和形状的原尝试](pairsector/model.md)仅保留质量方程和二阶矩 | X434、[质量方程](atlas/pencil.md) | Beta 与 Student 变量共享分母，独立性论证撤回。没有实现交叉对称四点或局域 Lorentz 网 |
| X482 | **[环带耗散实现局部时间片](pairsector/damping.md)**。双锥内任意正厚中心时间片的磁代数等于双锥磁代数。平坦权插值给共同光滑域的收缩半群，局部交织再以短时平移去掉像空间限制 | X391–392、X435 的[几何加长](pairsector/advance.md) | W。不要求截断荷有一次相对下界或本质自伴。抽象步骤要求对实际局域对易代数的从属、局部平移及多项式图界 |

## 保护切分、全尺度几何费用及平面物理空间

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X483 | [上半壳振幅的对数截断](guard/amplitude.md)将测后平均纯态熵上盖为 $C[1+I(X:Y\mid M)+I(XY:T\mid M)]$，$T$ 只读上半图。由[矩形及圆盘](guard/square.md)与[有限尖端](guard/cone.md)得 $C(1+R/w)$ 及对数尖端费用 | X411、[双圈测量](entropy/collar.md)、[上半图](../ising-ii/screen.md) | 原格，允许预读平面真角任意子表，按实际概率平均 |
| X484 | **[固定方向的完整条带](guard/strip.md)** 给 $i_\nu(w)\le C/w$，$\lvert R i_\nu(zR)-D^{-2}J_\nu(DR,D^2R,zR)\rvert\le C_z/D$。原格轴向极限等于 $Z_{\rm p}(z)$ | X483、X320 的物理率、[Ising 四项切分](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Partition/Sum.lean#L59) | 原格，$zR\ge2$，$D\ge100(1+z)$。另证 X26 撤回的方向，未把物理率换成磁率 |
| X485 | [方环开缝](guard/ring.md)给 $N(a)\le C(1+a/s)+4G(a/16,2s)$。按[局部增量求和](selection/bootstrap.md)得**各档几何费用及 $N(a)$ 一致有界**，$R^2B_0(R)=O(1)$、$J-2A=O(1)$。每个前缀的有号平均满足平衡界 | X483–484、X370、X372–373、[直边薄口](armmotion/window.md) | 原格。不能仅用有号平均去掉时间抵消 |
| X486 | [扣周长圆盘熵的指数矩](secant/exponential.md)给 $\int_0^T\exp(c\sup_{\lvert u\rvert\le1}\lvert D_*(e^{s+u})\rvert)ds\le C(1+T)$ 及 $-C\log(2+t)\le D_*(e^t)\le C$ | X485、X372–373 | 原格平均，固定宽度窗。下界未达常数级 |
| X487 | [磁乘子的极大交换性](armmotion/masa.md)使物理空间上全局磁网的交换子恰为其中心。[两种原格指数和双白环](armmotion/subsequence.md)去掉 X397、X444 的面角部分及 X447–448 的 W | X364–368、X411–413、X415、X447–448 的同列论证 | 每一磁聚点。尚未证明中心平凡 |
| X488 | [条件秩一投影](cofinal/reset.md)及[方片上全部量子压缩](cofinal/generate.md)都可由任意小片代数生成。[小开盒真空循环](cofinal/open.md)使漏任一固定开片的磁乘子有唯一相应物理提升 | X445、X487、[同层对偶](modular/duality.md) | 各磁聚点。允许任意固定正余量。X445 的开缝和小网格也已去 W |
| X489 | [有限格形的局域投影](cofinal/shape.md)和[条件振幅](cofinal/collar.md)允许有界端为有限个轴向矩形之并。[双尺度远端](fixed/relay.md)及[矩形面芽](fixed/sheet.md)在任意正余量内识别真角与局部磁记录 | X487–488、X412–413、X447 的[提升](hitting/lift.md) | 无 W，保留正则参数及近似几何 |
| X490 | [共同漏片时不再给出该片](screening/third.md)仍有反向一致绝对连续。[两孔乘积坐标](armmotion/product.md)将整个物理空间识别为条件积 $L^2(q)$，磁投影即密度正区指标 | X446–448 的标签、X487–488 | 任一磁聚点，互离正则方孔。没有把全余面下的密度零区排除 |
| X491 | [重复有限读数的共同编号](comparison/orbit.md)使一侧保真空自同构的混合可在长条上无损。若共同不动空间为磁空间，并保持局域物理代数及时空平移，则 $Z_{\rm p}=Z$ | X320、X487、[物理复制](armmotion/physical.md) | 条件判据，不需有限指数。尚缺有局域性及不动空间要求的作用，或文中的一侧实现 |

## 任意方向的实现与近光试验

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X492 | [穿带条件信息密度](guard/tail.md)在固定倍间隙有统一 $1+\epsilon$ 阶矩。允许在固定多张 Lipschitz 图的固定厚度邻域提前读任意真角子表 | X411、X483 | 无 W。以实际联合律取矩，含无限预读 |
| X493 | [有限格形及整补的量子生成](cofinal/exterior.md)给[物理空间上整圆盘的欧氏单位速度](cofinal/speed.md)，因此在任一磁聚点上有双锥强实现及所有倾角的磁楔模试验 | X488–489、[交换时间](action/wave.md)、[远端](action/unit.md) | 整补生成允许一份远方框的全补因子。单位速度在局域真空生成空间上使用 |
| X494 | [面角投影随平面转动](fixed/footprint.md)与[转动缓冲量子读数](fixed/turn.md)另给任意方向半面的强酉及弱定位 | X489、[磁楔对偶](fixed/edge.md) | 每一磁聚点。没有把量子压缩当作乘法 |
| X495 | [同一近光切分](selection/chart.md)把两种四切分条件信息和矩形费用放到任意指定磁场列。[双平台取等](fixed/plateau.md)使横向响应的公共测度总质量为一，X472 余量为零 | X485、X493、X472、X426 | 共同切分对几乎每个固定方向再取子列。质量认定用于平均响应，未直接识别未平均的图 |
| X496 | [固定开角的局部输运](secant/local.md)使各开角的势及固定宽窗割线费用按 $1+\log(1+\lvert\log b\rvert)$ 控制，取消同场端点判据的一项局部包络要求 | X485–486、[静角式](modular/angle.md)、[角势输运](selection/transport.md) | 原格均角。实际有号比较及同场端点结论仍须另证 |
| X497 | [有限半矩形的背景差](pulserow/frame.md)及[同段的两次开口](pulserow/opening.md)使两种放置的增益相等且有限，可省去 Ising 中间的双矩形切分 | X494、X485、[薄口](armmotion/window.md)、[有限输出](modular/matrix.md) | 保留文中旧楔、切口包含和开口条件。未给运动管对偶或实际两臂拼接 |

## 从多孔标签到两种条带率相同

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X498 | [多个方孔的条件乘积坐标](armmotion/holes.md)中，每个真子表边缘等价于相应条件积。对几何上能逐端分隔的分组，支撑切片相同或互斥 | X490、X448、X487–488 | 任一磁聚点，正则孔及控制圈。未将整份真律换成条件积 |
| X499 | [四孔的标签](armmotion/four.md)逐余面取值后形成可数离散阿贝尔群，和为零给磁投影。其特征标给保持框内局域对易的酉。[环带分解](armmotion/annular.md)将共轭作用限制在小窗及大框外 | X498、X489、X493 | 群可随余面及框改变。不要求远处的编码已与平移相容 |
| X500 | **[取定框外记录](comparison/symmetry.md)给保持每个物理坐标矩形的紧交换群，共同不动向量恰为磁空间。故 $Z_{\rm p}(a)=Z(a)$**，每份磁聚点的原格轴向条带率均用该场的磁矩形读取 | X499、X491、X484、X487–490 | 无 W。只得率相同，未断言每个有限窗无额外自由度 |

## 从倾斜量子矩形到同一场的磁率

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X501 | [任意位置的细缝](guard/translate.md)经[测后折线细管](guard/line.md)使[旋转矩形上的固定网格](guard/slit.md)满足 $\langle I(W:G\mid F\setminus W)\rangle\to0$。可同时挖出所有网线及其交点 | X492、X483、X485、X418、[端部测量](entropy/slit.md) | 原格，$F,G$ 有正距，$W$ 是 $F$ 内固定有限网线的缩小邻域。按旋转和平移平均，不平均格距 |
| X502 | **[所有倾角的条带率](comparison/tilted.md)** 满足 $\sup_{\nu,a\in I}\lvert N i_\nu(aN)-Z(a)\rvert\to0$，$Z$ 只由磁聚点决定。网格切开一侧后用互信息的链式差逐项传递 | X500、X501、X483–484、X493–494、[分离因子夹逼](action/information.md) | 任意方差单位磁聚点的实现列，$I$ 为正半轴内紧区间。未假定不同聚点的率相同 |
| X503 | [物理轴楔的对偶与真反射](cofinal/mirror.md)、[任意正距的同层乘法](cofinal/multiply.md)及[物理正旋转](cofinal/polar.md)给保持真空与正锥的圆群及角乘子的旋转作用 | X487、X490、X493–494、[轴向推进](modular/axisboost.md) | 任一磁聚点。[局域量子网的旋转](cofinal/rotate.md)并给所有方向的物理楔对偶 |
| X504 | [整补去掉远因子](pulserow/far.md)及[凸片的楔交提升](pulserow/convex.md)给原格和磁压缩间的双向实现。[漏孔整面和双热盒](hitting/gap.md)给真空小事件在物理局部态上的消失 | X493、X490、X503、X447 的[真空零事件](hitting/lift.md) | 每个聚点，读数留几何余量。末项的两侧盒与中面有正时间间隙 |
| X505 | [所有仿射基线给出的未平均模形式](fixed/tomography.md)满足 $k_{\ell_b}-k_{\gamma,\ell_b+f}=\sqrt p\int f\,d\mu\sqrt p$，$\mu$ 是总量一、平移协变的正算子值测度 | X495、X493 | 任意磁聚点，同一份所选近光试验。尚未由此认定模群保持磁子空间 |
| X506 | [两边有光滑余量的粗糙切口](secant/rim.md)允许中央为 Borel 图。[任意起点的长时间窗](selection/near.md)上，$v\to0$、$T\to\infty$ 时 $F_v-X$ 的平均下极限非负 | X485–486、X496、[折线截断](selection/straight.md) | 原格。长窗结论仍不够给固定局部时间窗的斜率下界 |

## 开孔一次项和三维外域

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X507 | [多层得分的矩](mask/vector.md)及[共同平移外框](mask/average.md)给 $k_s(f)$ 在 $L^{2-\eta}$ 中有半次幂减任意小量的上界。[局部磁读数组](mask/array.md)给 $\|U_s(A)\|_{2-\eta}\lesssim_\epsilon s^{1/2-\Delta-\epsilon}$ | X437–440、[临时真盖](comparison/cap.md) | W，热预测及固定层表按文中分别取值 |
| X508 | [方孔外的一次点值](membrane/puncture.md)给相容的 $\Lambda_{x,r}$，其 $L^{2-\eta}$ 范数至多 $C_\eta r^{-\Delta}$，与线性面迹正交。[有隙上盒](membrane/half.md)的孔响应有 $O(r^{1+\kappa})$ 的二阶界 | X438、X440、X462、[双白环](mask/buffer.md) | W，热预测乘积配对的极限按窗积分即 $\ell$ |
| X509 | [单侧半壳分隔](mask/hemisphere.md)和[无界远端](mask/exterior.md)在给定孔外平面时给两端条件信息和平均绝对条件协方差 $O(r^{2+\delta})$，覆盖任意整面热预测 | X411 的穿带方法、X418、[薄带长走](transmission/plate.md) | W。中面挖孔后，单侧任意外部可由本侧的壳来分隔 |
| X510 | [真实联合密度的一阶秩](twoleg/rank.md)有任意负幂误差。[逐环条件秩](twoleg/segment.md)允许预读固定张数的穿带真角长方体，尺度比 $u$ 时平均变差误差 $O_N(u^N)$ 只需秩 $C_N(1+\log(1/u))$ | X411、X367、[逐次删边](entropy/nearly.md) | 秩为有号乘积项数。两项秩界本身无需 W |
| X511 | [整个三维外域上的点值](membrane/outside.md)给 $\|\|\mathcal L(Y\mid X)-\mathcal L(Y\mid\mathcal O_{x,r})\|_{\rm TV}\|_2\lesssim(r/R)^{1+\kappa}$，$Y$ 可读 $Q_R(x)$ 外全部磁场。一次项有相容的 $L^{8/7}$ 代表，范数 $O(R^{-\Delta})$ | X508–510、X494 的面投影 | W。还未证明该点值在三维内部的局域实现或为零 |
| X512 | [等时应力通量](pruning/flux.md)与[迹的镜奇配对](pruning/odd.md)、[开缝方片的独立运动](pruning/patch.md)给[正侧得分的迹公式](pruning/half.md) | X440、X436、[单应力 Ward](separated/sensor-ward.md) | W。正距磁词配任意充分高矩的中面读数 |
| X513 | [带高度权的真空向量](pruning/potential.md)将应力二次矩形式与膜上 $Q$ 的差写成同一批中面乘子的弱极限。单差一次项等于接触项减两份时间差的乘积极限，空间截断的乘子有精确紫外对数系数 | X512、X440 | W。先撤紫外和远端截断，再送时间差到零，尚未得所需消去 |

## 无伸缩律的局部平移及不可共形时的后验

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X514 | [原格单镜](oddgain/mirror.md)和[整张后验表](oddgain/table.md)对两色内部反射各自偶、空间镜奇的读数给 $(r/R)b_R/b_r$ 增益，含位置差分。[同时反号奇](oddgain/magnetic.md)有 $(r/R)a_R/a_r$ 版本。[双热隙](oddgain/heat.md)传到任一磁聚点 | X364–368、X410–413、[固定窗口](mirror/window.md)、[六臂传递](screen/crossbox.md) | 无 W，两类输入分别用小自由盒六阶、三阶矩。$a_s,b_s$ 为一、二荷轴向二点平方根。未将真角流归入第一类 |
| X515 | [双网的平稳分隔](pulse/rigid.md)允许一张固定网存在时逐个增删另一张的窗，含相对旋转、平移及混合导数。直径 $d$ 上有 $\exp(-cd/h)$ 分离因子 | X411、X414–415、[即时探测](sampling/probe.md) | 任一磁聚点，无 W，保留固定幅比，网距为 $h$ |
| X516 | [刚性运动的 Hessian 恒等式](pairsector/rigid.md)、[局部双热隙](pulse/heat.md)给[向量势的二阶局部插入](pairsector/sensor.md)，在[原磁网的同区从属](pairsector/window.md)成立 | X514–515、X413、[删边转移](entropy/iterate.md) | 任一磁聚点。以无散速度场的局部响应代替预先选取应力的迹 |
| X517 | **[每个磁聚点的局部平移与时间片](pairsector/motion.md)** 先由空间无散速度实现局部空间平移，再作 Lorentz 倾斜得到局部能量。任意双锥的中心正厚时间片生成整个双锥的原磁代数。另有[一枚实磁向量的见证](pairsector/witness.md) | X516、X482 的抽象环带耗散与几何加长 | 无 W，不要求已给定应力或伸缩律。未认定零厚度磁迹完备 |
| X518 | [最低扭率的方向核](pairball/direction.md)给总光动量的条件律和实际横向尾，[远窗自身能量](pairball/soft.md)另有全部矩及图范数上界 | X480 | W、磁四点共形及 $B_{\rm mag}=0$。未排除该分支 |
| X519 | [光滑分布的有限原子形状](pairball/shape.md)给[质量与形状例](pairsector/model.md)另一种构造，修正 X481 的独立性错误 | X481 中两列有号谱及保留的质量形式 | 改取标准化后的指定密度作形状平均，仍只实现静态约束 |
| X520 | [完整白报告的确定逆热流](interior/white.md)给 X458 的同一尾率。[实际外幂的分段伸长](sampling/partition.md)与[中间表转移](sampling/transfer.md)在整张白表上要求第五外幂的单段伸长超过 $e^u$ 的概率至少 $L^{-C_\epsilon}e^{-(1+\epsilon)u}$ | X457–458 | W 且不共形，$0\le u\le cL$。第四外幂的同类检验有分段损失 |
| X521 | [四维减噪方向](pulse/control.md)把证据转到受控扩散，[三阶后验矩](pulse/skew.md)另给四维体积的必要检验。[删除若干球](sampling/hole.md)后保留平移配对与几乎闭的三形式 | X520、X454、[稠密配对](pulse/gaussian.md) | W。删球总半径受限、球内改值任意。未给相应的反向概率上界 |
| X522 | [近段重抽](interior/remote.md)使主盒优先匹配不付辅助管全长。[整管的同色翻转与嵌套耦合](multiplication/tube.md)给全格真角的逐胞改动率，沿一根直管可求和 | X459、X410、[两色配对](../lee/series.md) | 管的耦合无需 W。主坐标比较另按文中报告和权重 |
| X523 | [两道白壳的标签梯度](screening/gradient.md)可配[给定整面的弱 Poincaré](interior/plane.md)。给定整面且观测保留正隙 $\delta$，固定容差所需的精度幂不超过 $C_\eta\delta^{-2}$ | X447、X487、[相对尾](charge/positive.md) | 尚未去掉正隙，未证明共同标签平凡 |
| X524 | [全局对角对称的局部相位](screening/local.md)可在任意正外余量内实现同一小方片的作用 | X500、X490、[正规分裂](modular/reset.md) | 每一磁聚点。相位本身可依赖外余量 |

## 原磁网的局部面芽及实尺度切向

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X525 | 任一磁聚点中，[局部二阶插入的热板范数](pulse/critical.md)至多 $Cs^{-3}$，网距 $h$ 的误差多 $(h/s)^\epsilon$，有隙多插入连续。[固定轴距的最高权](pulse/null.md)使完全对称无迹的三指标投影为零 | X514–517、[平面谱](separated/spin.md) | 无 W，跨聚点换尺度。未恢复标量迹 |
| X526 | [薄管中的确定有限报告](pulse/thin.md)用 $O(s^{-5})$ 枚磁窗将内管与远端的条件变差压至 $Ce^{-c/s}$。由[在复时间矩形穿过对易代数](comparison/germ.md)，**有界局部平面芽乘子属于每一实时间邻域内的原磁代数** | X515、X489、[等时群](action/plane.md)、[有限窗局域](fixed/entire.md) | 任一磁聚点。尚未由此识别一般非对角量子读数 |
| X527 | [零场单份样本](column/sample.md)上可验 X468 的缺损。[一个有界实统计量](column/scalar.md)的分布收敛等价于 W，极限律的指定原子或均值可判共形 | X468、X421、X420 | 取有限自由盒，盒与尺度比可任意慢趋于无穷。未得该统计量的实际收敛 |
| X528 | [子格内任意源表](relative/inside.md)将低剂量的相对界转回同段相邻两步，可在所有固定网格同时取双向切向。[同号接触](relative/contact.md)使不同场的增强切向空间直和，任意有限份不同磁聚点的原源表也线性无关 | X470、X421、X465 | 无 W，尚不能排除在所有固定网格上切向都为零 |
| X529 | [弱背景脉冲](column/pulse.md)给实际峰上一阶密度的 $L^{4+\delta}$ 界。[不同宽度的磁窗](column/shape.md)在限定位置与宽度时可去高频，[转移导数](column/second.md)排除只有一枚有界宽度的峰外逃 | X528、X421、X364 | 保留各自步长。仍有多窗大位移或宽度外逃的可能 |
| X530 | [旋转平均的高频控制](relative/frequency.md)允许两枚平方可积测试，其余取 Hölder 窗。[两只远窗的横移](relative/plate.md)给二点、固定光滑宽度的相对远距幂降 | X529、[全尺度单位](operator/field.md) | 无 W，使用共同微平移和旋转平均的真实步长。没有覆盖任意高阶的远距构形 |
| X531 | [非线性报告预测净荷](operator/dipole.md)使刚度降低至少 $cp^2$ 比例。[预测耗散](operator/prediction.md)将全部预测力识别为局部变分上确界和平均位移平方的时间积分 | X465–466、X421 | $0<p<1$ 为独立留取比例。未证全读极限的残余刚度为零 |
| X532 | [自由截面的热回返](operator/return.md)将全部低能单位向量平方无稀有质量归到一次自由端律相对真空平方的反向一致绝对连续 | X367、[谱间隙](operator/bulk.md)的一般背景 | 有限物理宽度的自由横截面。全格真面的传递及反向界未得 |
| X533 | [易轴间断的切向压强](surplus/tangent.md)、[任意外角的小盒四荷](surplus/guard.md)及[全正角密度比](surplus/ratio.md)使间断时一盒全正角的密度相对差至少为 $c_\eta A\log^{2-\eta}(1/A)$ | X452–453、X410、[振幅序](amplitude/patch.md) | 同一二次剂量下所选的正一次场对，$A\to0$ 为归一磁化增量。未得排除该量级的上界 |

## 物理网、光面和直臂

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X534 | [在开重叠处中和](pulserow/join.md)给连通开片的物理压缩等于由凸片楔交生成的磁代数，以及紧集的外部对偶与开区传播 | X504、X488 | 任意磁聚点。仅接触的两部仍须另证 |
| X535 | [以重叠小区搬运谱荷](armmotion/boost.md)给物理网上 Poincaré 协变及模推进的几何作用。[类空图的传播](armmotion/graph.md)与[物理平面去直缝](armmotion/seam.md)可在同一个网上使用 | X500、X503–504、X501 的真角部分 | 任一磁聚点。圆缝在去缝论证中另需弧线薄管输入 |
| X536 | [内矩阵强逼近](screening/matrix.md)及[物理薄口](pulserow/physical.md)给有界读数与内矩阵收费的相容性。[有限输出的两侧对偶](pulserow/complement.md)与[二元微扰的严格性](pulserow/strict.md)可用于信息取等 | X535、X524、X485、[开集增益](pulserow/opening.md)的二次式 | 任意磁聚点。严格性保留循环、分离及有限信息条件 |
| X537 | [真实近光图的磁约化](fixed/reduction.md)把压缩模酉识别为磁外网的模群。[振幅反复折半](fixed/fold.md)与[交叉真线](fixed/cross.md)使任意连续至多一次增长的切口等于外楔构造 | X534、X495、X493 | 任一磁聚点。外网按紧内双锥的外楔交生成，约化的剖面条件见原文 |
| X538 | [光面测度的一二阶矩及凸序](aperture/parabola.md)将二阶矩夹在两种抛物线量之间。[固定纵深的光带](aperture/strip.md)在磁外网上生成整个楔 | X505、X534、X495 | 任一磁聚点。二阶夹逼本身未给两端相等 |
| X539 | [物理网的内在识别](cofinal/intrinsic.md)使同一磁聚点的不同实现列及超滤有规范的酉等价，兼有[跨场的伸缩](cofinal/dilate.md)。[正离矩形](cofinal/rectangle.md)及[正离曲边域](cofinal/arc.md)的量子互信息极限由该聚点决定并联合连续 | X502–503、X490、X506 的薄带 | 矩形无需正则参数。曲边按文中非退化分段 $C^{1,1}$ 条件，一端可为完整外部 |
| X540 | [同一平面的两次改变](cofinal/cut.md)给混合熵差及条件信息的连续函数。[原格直臂的极限](selection/contact.md)给 $E_R(vR)\lesssim\sqrt v$，整份直臂 $e_P(v)$ 和 $c_P(v,w)$ 唯一由磁聚点决定 | X539、X501、X506、X371 的扩格 | 共转角及格胞相位。条件信息的直接应用要求开缝后形状正则 |
| X541 | [真实运动表的幂递推](selection/pulse.md)将有限臂缺额按 $\log_2(7/6)$ 次幂上盖，可供需要可和误差的选择使用 | X540、X502、X245 | 在本条以所列运动表代数、横向费用和负项下界为条件。实际输入见下文运动管一节 |
| X542 | [固定支线滑动圆弧](secant/slide.md)给同号力的平均公式。[平静窗的全部物理半径](secant/quiet.md)在移动割线取等时保留同一标量势 | X496、[三档半径](fixed/kernel.md)、[两种力](secant/join.md) | 后项需平静性及移动卷积局部取等，尚未推出同场端点比较 |
| X543 | [五份单点互信息](aperture/entropy.md)给预测 Cauchy 缺口加精确尺度差。其平稳非正平均可迫使支集共形。[近切球的二阶检验](aperture/tangent.md)给二点和四点共形 | X442–443、X418 | 条件检验，两种缺口的上界都尚未证明 |
| X544 | [切平面圆盘](aperture/disk.md)和[避开一条大圆](aperture/equator.md)使趋向球面的任意稀疏列上比一切幂小的预测缺口足以给该球取等。[移动球心](aperture/offset.md)只需一只球就给全阶共形 | X443、X543、[相位传递](surface/propagation.md) | 不需 W。固定球的取等仍开 |

## 单磁热轨道和整锥偏移

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X545 | [分数次损失](copy/lossrate.md)与[固定热长的端点](copy/endpoint.md)将 X478 的增长上极限放宽至下极限。或对每个 $h<d$ 证明 $\|g\|^2-\|e^{uQ/(1+u)}e^{-H}e^{-uQ}g\|^2=O_h(u^{-2h})$ 即得 C | X478、X475 | W。未得所需速度 |
| X546 | [分段内移的并与交](copy/path.md)给共同能量下界，交代数循环时还给上界并有 C。[单一重复的实空间交](copy/pathreal.md)只须复张成闭包中有一枚纯磁窗 | X475–477、[抛物线](modular/drift.md) | W。交的非退化性未证 |
| X547 | [两方向的共同正量](copy/dual.md)与截锥搬动相容。[磁高斯上的详细平衡](copy/balance.md)约束两份伸缩谱 | X546、[相位速度](action/speed.md) | W。未证明两方向压缩相同，不能直接作整函数拼接 |
| X548 | [整锥偏移](weakform/offset.md)及[低谱概率](weakform/probability.md)要求不共形时每片光面开盒内均有能量集中于 $\lambda\to\infty$ 的输入，模偏移超过 $c\sqrt\lambda$ 或在非标准部分的概率趋一 | X477、X430 | W。用低偏移的统一正概率足以判 C，不需偏移有一阶矩 |
| X549 | [首项系数](weakform/coefficient.md)及[单磁高斯的方差](weakform/variance.md)给 $\operatorname{Var}_g Q\ge(E_g Q)^2/d$。取等或 $(1+u)^d\|e^{-uQ}g\|^2/\|g\|^2$ 在无穷的下极限为一即得 C | X431、X475、[磁半径](atlas/causal.md) | W，未证反向 |
| X550 | [双线磁测试](modulus/profile.md)、[全部截面的角轮廓](modulus/angular.md)及[单向卷积的逆](modulus/dense.md)给[贴边亏损的高度比较](modulus/monotone.md)，$\sup_{1\le Y\le L}\ell(Y)\le C_d\ell(L)$ | X431、[贴边谱](atlas/spectrum.md)、[实投影](coboundary/real.md) | W，内外半径分别成立 |
| X551 | [带权一次嵌入](modulus/terminal.md)和[点磁模共轭比](modulus/large.md)在 $b\ge B_d$、所有 $s>0$ 给 $1-p_s^\Delta\rho_b(s)\ge c_d\delta(p_s-1)^2/(bp_s)$ | X479、X549–550 | W，$p_s=1+b(1-e^{-s})$。取等即共形，未得实际下界 |
| X552 | [反向支撑](weakform/reverse.md)、[偏移权的解析插值](weakform/poisson.md)给 $\lim_{\lvert t\rvert\to\infty}\lvert t\rvert b_o(t)=\gamma_o/\pi$，允许无穷。[大质量频率](weakform/channel.md)还读出偏移的有限谱轴及[类时重数](weakform/timelike.md) | X477、[整锥](atlas/detector.md) | W。没有假定整锥标准部分占满 |
| X553 | [解析左逆](modulus/inverse.md)给尾投影压缩与正矩的相对下界。[两组 Bessel 边界](modulus/bessel.md)在离零测试上交织全部阶质量，[临界质量尾](modulus/mass.md)在高斯态有精确极限 | X551–552、[算子笔](atlas/pencil.md) | W。左逆需外标准权重非零，交织没有无条件延至非零迹 |
| X554 | [一次半径的实时提升](pairball/lift.md)和[自旋二跳跃](pairball/rim.md)排除外楔交半径在磁一次上的统一严格缩短，并给解析嵌入在边缘的幂下界 | X394、[磁对平面谱](pairball/plane.md)、[严格上界](stress/anomaly.md) | W 和磁四点共形。排除 X519 静态例的紧内段实现，尚未排除幂级趋零 |

## 曲缝、运动费用和固定角比较

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X555 | [同框的磁角矩阵元](comparison/tomography.md)决定在磁外网内与外圈面角对易的局部算子。给定外圈后两侧根密度产生的 Schur 乘子，在磁投影所保留的块上可分辨全部有界算子 | X490、X494、X501、X534、[整外部](pulserow/far.md) | 选几乎处处的两个同心方片半径。只测真空均值不够 |
| X556 | [两端互信息取等后的联合传递](cofinal/transfer.md)由上层逼近给任意内层的相对熵夹逼。[Lipschitz 图上的有界算子](guard/arc.md)只有标量，并给圆弧细管的真角估计，故 X535 的去缝可含圆弧 | X539、X493、X501、[Kosaki 二次式](action/information.md) | 前项要上层相对熵取等及有限表实现，后项原格与每个聚点均有结论 |
| X557 | [切圆盘的前缘约化](aperture/cap.md)和[二次增长的切口](aperture/quadratic.md)使磁外网的截锥等于抛物线外楔构造，扩至一切连续至多二次增长剖面。[可测切口](fixed/cap.md)的几何内区分别由上下正则化确定 | X537–538、X495 | 任一磁聚点。区分磁外网与原磁网 |
| X558 | [物理网的紧支非负折线](pulserow/notch.md)给平面和光面对偶。[抛物线搬动](pulserow/profile.md)给连续次二次切口对偶及有界剖面位移 | X535–536、X485 | 物理网，不要求磁空间等于物理空间 |
| X559 | [任意有界开片的分裂](pulserow/annular.md)配[双帽的重接](pulserow/seam.md)，给运动轨道的分段比较 | X556、X558、X536 | 按文中分离、肩部及端帽几何。完整运动管的实际表另需拼接 |
| X560 | [两轨的单侧费用](screening/rail.md)给可统一取常数的横向上盖。[交叉增量](armmotion/balance.md)给两头有外尾时的有序费用。[平带下界](screening/strip.md)用长物理矩形直接取得同列 $Z(a)$ 主项 | X558、X536、X502、X539 | 无 W。保留肩部及主体内退让的几何条件 |
| X561 | [任一伸缩不变概率的直臂平衡](surplus/balance.md)给 $\int\alpha=\int z$，并可在单场移位后取得加权预算相等。每个不动场有 $\alpha=z$ | X506、X540、X496 | 无 W。不动场的脉冲取等及由它推出的共形性仍须接运动表 |
| X562 | [回路的有号修补](secant/loop.md)与[慢取截角的比较](secant/collar.md)把平静势值交给固定小角回路 $J-P_a$，允许先定角再趋零 | X542、X539–540、X541 的可和下界 | 尚需可和版有限臂下界及固定角 $P_a$ 的同场识别 |
| X563 | [易轴的单壳增量](surplus/variation.md)允许将全正角相对差换成壳上总变差加剂量差，幂损改为对数损失 | X533 | 无 W。未得排除轴上间断的实际相对上盖 |
| X564 | [曲边片的物理精确对偶](cofinal/exact.md)对全部合格半径成立，允许有限个孔。[连通时空开集上的磁压缩](fixed/lift.md)和物理切口交并给几乎处处连续、至多二次增长剖面的物理对偶 | X539、X536、X557–558、X535 | 每一磁聚点。时间零有界区域的边界分段 $C^{1,1}$，有限角，按文中非退化条件 |

## 实际外号、两孔相位与正窗报告

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X565 | [两端等号事件的实际比值](density/ratio.md)和[奇荷分量](density/crossing.md)把交比亏损交给两枚不同的跨端配对迹。[固定振幅的多环](clock/guard.md)与[两色同时接线](clock/double.md)给同图两份亏损的 $4\gamma>2$ 增益 | X449、X367–368、[同图绕行](density/witness.md) | 交比先按真实振幅计算。多环乘积保留文中的分离与守带 |
| X566 | [一份实际远端号](clock/actual.md)下多尺度双低费用盒数有一致指数矩。[同号接线比](clock/wire.md)有任意固定阶上界，[有分界线](clock/border.md)时可留一色的先验同号组 | X565、X450 | 条件是文中的分界几何，不能以逐盒检验自动代替同步接线 |
| X567 | [接线后再接线](density/transfer.md)、[单轴转移](density/balance.md)及[带外接线的内图改动](density/join.md)允许已接线的核心内改图。[延长另一色的号组](density/extend.md)处理一份相交约束 | X565–566、X367 | 原格。仍须控制递归时的全部代价 |
| X568 | [窄边带上的局部实现](hitting/collar.md)对非平凡对角作用弱趋零。[两孔相位差](operator/phase.md)将其非平凡性同两层正权的时间费用比较 | X500、X524、X490、X526 的复时间比较 | 第一项取伸缩不动磁聚点。第二项只需任一聚点，但仍缺代价足够小的真两孔正权 |
| X569 | [高斯报告的 Hermite 矩阵](rayleigh/gram.md)反一列号后有强 Rayleigh 逼近。[半耦合图的两份重抽](rayleigh/half.md)及[同一条高斯桥](rayleigh/bridge.md)给共用的内部荷与噪声次数表示 | X465、[有向场端](operator/cloud.md) | 非负实磁窗，半图构造在有限图上。后验正交投影尚未化为正核 |
| X570 | [有限阶前移的谱隙检验](rayleigh/finite.md)用[每胞一个正窗](rayleigh/symmetry.md)降至次数 $L^7$，只需检测内部不变、可从较弱报告产生的三形式。[双圆例](rayleigh/circle.md)区分强弱谱隙 | X569、[固定频带](hodge/fixed.md) | W。未得 XY 的弱界。双圆为辅助模型 |
| X571 | [共同标签的有限次数正交](rayleigh/label.md)及[局部三次读数](rayleigh/first.md)说明一次加法能量检验不足。[扣掉二点配对的磁矩](rayleigh/moment.md)一槽有低于 $3/2$ 阶的空间差分增益 | X569、X523、X442、[远腿](stress/mass.md) | 任一磁聚点。未排除用更高阶检验识别标签 |
| X572 | [白报告的非线性预测](rayleigh/predict.md)在减线性部分后控制一槽逆二点。[删去确定的若干方向](rayleigh/omit.md)可从其余报告恢复到一致固定矩误差，[分块改进](rayleigh/rank.md)使代价按维数的严格次幂增长 | X571、[小谱消去](risk/floor.md) | 删方向的估计要求 W，方向预定。尚未覆盖事后选择的方向 |

## 逐聚点角流、应力和法向正性

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X573 | [任意磁聚点的真角流](oddgain/current.md)由同列磁场决定，含混合源和接触。[极向量重数](oddgain/flux.md)使适用范围内 $2+\alpha$ 以下的内部行列式守恒极向量均为它的倍数 | X412–413、X442、X395–396 的两份代表 | 不用 W。重数要求分离守恒、局部代表及文中矩条件 |
| X574 | [真角流的横向谱](oddgain/spectrum.md)给 $K_{11}(ne_1)\asymp n^{-4}$ 和低频 $\widehat K(p)\asymp\lvert p\rvert\Pi_{\xi^\perp}$。另有[有向正场端表的联合高斯极限](oddgain/normal.md) | X573、[质量表示](kelvin/flux.md)、X531 | 原格四次幂的首项系数未证全列收敛，正场报告之外的高斯残量可能非零 |
| X575 | [刚性运动的五点外链](pairsector/chain.md)和[三次能量界](pulse/critical.md)提取[每一磁聚点的对称无迹部分](pairsector/shear.md)，给磁窗附近刚性、整体无散速度的 Ward 式，含旋转 | X514–517、X525 | 任一磁聚点。此处的无迹是投影后的代数性质，未证明该部分单独守恒 |
| X576 | [空间圆盘平均](pulse/disk.md)给双热隙算子的严格远端衰减。沿类空方向取[实时间标量原函数](pulse/trace.md)恢复 $T=T^0-\eta\Theta$，**每个磁聚点有共同域上对称守恒的局域应力候选**，迹为 $-3\Theta$ | X575、[实时间能带](pairsector/wightman.md)的图域论证 | 无 W。带三次能量界，跨聚点缩放与有隙连续。同区从属与单应力接触见下文，迹消失另问 |
| X577 | [应力的局部代表与一荷融合](pairsector/germ.md)给 $T^0$ 的局部估计。[标量迹配重叠窗](pulse/overlap.md)控制 $\Theta$ 与磁场的相关核 | X575–576、X442、X514 | 无 W。磁窗的重叠估计尚未给任意外记录的统一强范数界 |
| X578 | [点值的表面读数](membrane/boundary.md)把 $\Gamma$ 消失等价于去掉额外的孔外整面记录。[时间负阶](mask/order.md)严格低于半阶，[法向积分](mask/volume.md)在所列范围有强极限 | X511、X507、X462 | W。法向积分另需 $\Delta<2m/(1+2m)$，$m>1$ 如文中，含 $\Delta\le2/3$ |
| X579 | [两平面的中分反射](mask/rotation.md)将平移模转成角度模，给[三维外部点值的正幂连续](mask/axis.md)；[迹势与等时次数](membrane/euler.md)给两份时间差乘积的极限 | X578、X513 | W。前项一般模量不需已知球面局域。未得到法向独立或可微 |
| X580 | [薄壁的高阶导数](pruning/order.md)与[预测平方的斜率](pruning/slope.md)给[法向对称型 $Q$ 的正性](pruning/positive.md)。[平滑法向位移的共形坐标](pruning/jet.md)可逐阶选择 | X513、X436、X507 | W，正高度磁词域。还缺与平移热流的无缺损交换 |

## 真实步长、四次同伦与光面形状

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X581 | [带限再平均](relative/filter.md)放宽相对互易的误差。[对数二点作几何平均](column/mean.md)后，固定有限个小窗检测多项式折扣峰。[单个实读数的单侧差分](column/crest.md)在上极限附近给 W 的充分判据 | X529–530、X420、X527 | 尚缺实际二阶下界。对二点的有限窗检测在平均后成立 |
| X582 | [逐位置取补的正二次型](column/loewner.md)细分[实稳定次数表的协方差比较](charge/hessian.md)，有 $e^{-\operatorname{osc}u}L_\psi\preceq L_{\psi+u}\preceq e^{\operatorname{osc}u}L_\psi$，指数常数一最优 | 非负系数齐次实稳定多项式。应用于 X465 | 含给定次数后的余表，允许正外权，未扩至任意有号观测 |
| X583 | [自由端稀有低能](relative/rare.md)若存在则可取全对称正能级、负部消失的单位向量，自由端谱相对真空有至少一的原子 | X532 | 仅有限自由横截面，未排除这种原子 |
| X584 | [近极大标签的分散](interior/scatter.md)允许小高斯扰动以固定正概率分别命中两组。[二值后验占据律](interior/balance.md)在临界尾率下为 $\operatorname{Beta}(2,2)$ | X459、X521、X457 | 前项在 W 和不共形下使用。后项对固定标签，尚未由二值量控制整组大的特征值 |
| X585 | [删方盒和内胞小位移](sampling/grid.md)及[只留网格薄壁](sampling/wall.md)保留非零三形式配对，$O(l^2\log^2 l)$ 枚窗足以使外微分小于任意负幂 | X521、X454 | W 且不共形。网距 $r$ 壁宽 $w$ 时误差至多 $e^{-c l w/r}$ |
| X586 | [Witten 热流的传播](multiplication/radius.md)及[平移后的热余项](multiplication/heat.md)在短时间段保持空间分离。[磁概率空间的共形群谱隙](multiplication/orbit.md)给[群轨道的四次有界同伦](multiplication/compact-group.md) | X416、X454、[全尺度积分](isolation/period.md) | 群论部分限于共形磁聚点的半周偶、均值零二阶空间。未控制两非紧端的边界项 |
| X587 | [大截面的实际半径坐标](weakform/lens.md)给两模共轭的渐近交织。[圆周动量](weakform/circle.md)在整锥有全 Lorentz 协变，条件于偏移的静止形状均值推至实轴为 $2\,dz/[\pi(1+z^2)^2]$ | X552、X557 | W，用磁外网识别几何切口。未排除标准部分之外的重数 |
| X588 | [标准类时方向的反向算子](modulus/matrix.md)给实边 Gram 和能量线的形式恒等式，[角重数的谱读取](modulus/simulate.md)渐近交织整锥偏移的有界连续函数 | X553、X552 | W。反向算子正规且标准占满是额外充分条件 |
| X589 | [两条切线](pairball/tangent.md)提高一次半径边缘的幂下界。[二磁初级的局域实现](pairball/field.md)把磁对可见的径向本征态提升为原磁网内的点场 | X554、X391 的板展开 | W 加磁四点共形。未排除全部非标准份额 |

## 物理运动管与全部格距的直臂下界

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X590 | [跨场的物理向量和模群](cofinal/family.md)及[各自倾斜的试验](cofinal/experiment.md)给类空正离的有限组曲边片、完整分组互信息的连续性和共同的有限输出逼近。[指定倾角与相位的开缝](guard/fixed.md)另给整图估计 | X535、X539、X564、X556 | 无 W。跨聚点等距不要求满射，指定矩形的外连续性可由曲边对偶取得 |
| X591 | [物理的条件信息](cofinal/conditional.md)识别正离的两处增量及直臂相切的读数。[全物理空间的光面模群](fixed/sector.md)有可测剖面平移加法和非负性 | X540、X556–558、X564、X535 | 无 W。物理网不必等于磁场生成的网 |
| X592 | [一张图上的整管和拼接](armmotion/tube.md)实现续臂单调性和直线比较，[单侧换臂](armmotion/finite.md)给任意有限词的接触费有限 | X535、X539–540、X559–560、X564 | 严格速度、有肩。水平直线比较可由 X591 加强为等号 |
| X593 | [一次平台抬升](pulserow/plateau.md)和[有帽对偶](pulserow/capped.md)给全部合格轨道的对偶。[共同中段](pulserow/segment.md)与[两种放置](pulserow/matched.md)证明[任意等末端同步替换](pulserow/replace.md)的 $J=C-I$ 差与两侧水平字无关 | X536、X559–560、X564、X592 | 物理网上同一张表，含两类所需局部差。无需先识别不同实现列的每个运动费 |
| X594 | **[实际运动表](screening/gap.md#直臂条带和运动表)给 $q_v(P)-z(P)\ge-Cv^\gamma$，$\gamma=\log_2(7/6)$**，故 $\alpha=e'_P(0+)\ge z=Z_P(2)$。原格上固定 $v$ 后所有更短臂共享下界 | X502、X540–541、X560、X592–593 | 任意磁聚点，无 W。不要求初斜率有限。充分晚的时间起点可依赖 $v$ |
| X595 | [两种脉冲的同向拼接](screening/repeat.md)和[匀速臂的末端检验](screening/gap.md#同一份网的末端试验)给二进总费用与任意时长费用的上盖 $\alpha-z+C\sqrt\epsilon$，有正缺额时原格上的一整段时间有严格增益 | X594、X542 | 在固定物理半径。$\epsilon$ 是速度余量。严格增益使用固定正缺额的开邻域 |
| X596 | [反向的等角作功](secant/reverse.md)及[全轨道的增量](secant/flow.md)给 $\int_{\mathbb R}(\alpha-z)(S_tP)\,dt\le C$。[回路和短弧管](selection/pressure.md)给平静读数的绝对值 | X542、X562、X594、X506 | 无 W。轨道积分的上界不排除原格整条时间尾部反复访问 |
| X597 | **[有界上半连续内在势](secant/potential.md)** 有 $m(S_tP)-m(P)=\pi\int_0^t(\alpha-z)(S_uP)\,du$，原格三种角势都可先送格距再缩角。每个不变概率的支集、任一轨道两端的聚点上每半径 $\alpha=z$ | X596、X594–595、[严格差额的持续](screening/gap.md#平静列和轨道的两头) | 无 W。取等还不能单凭此式认定场不动 |
| X598 | [多点改动](surplus/packet.md)和[有续臂的单点试验](surplus/trial.md)在 $\alpha=z$ 时给幂次小费用。[射线等式](surplus/ray.md)由此在伸缩不变概率支集上给全部高度的管与截锥生成同一物理代数 | X592–594、X591、X597、X561、Ising 的四角模群论证 | 管取等使用趋零的可选半径列。还须接临界盘及角比较 |

## 任一磁聚点的应力、接触与迹

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X599 | [单磁接触与归一伸缩](pairsector/orbit.md)给连续非负 $A(P)=\langle\theta(e)\theta(0)\rangle_P$，$\theta=\operatorname{tr}T$，**$A(P)=0$ 当且仅当该场为共形不动场**。[中面向量的平方](pairsector/dissipation.md)精确到有界误差读取 $\int_{-L}^0 A(S_tP)\,dt$ | X575–577、X514、X412–413、[径向生成元](stress/radial.md) | 不用 W。未从原格给出该平方的统一上界 |
| X600 | [单应力分布 Ward 式](pulse/contact.md)涵盖所有磁碰撞。硬删半径 $\rho$ 时加回 $\frac{4\pi}3 k_P(\rho)I\,M(X)\sum_j\delta_{x_j}$，得到温和分布及跨场连续性 | X599、X575–577 | 任意磁聚点。补偿可依赖半径。多应力接触另问 |
| X601 | [尖管的条件投影](pairsector/cusp.md)给[应力迹的球面代表](pairsector/primitive.md)，在半径 $r$ 两侧的共同磁芽中各固定阶范数均为 $O(r^{-3})$。[在真空两端换序](pulse/domain.md)使 **每个磁聚点的全应力涂抹闭包从属于同一区的原磁代数** | X411–413、X501、X515–517、X525–526、X576–577 | 含空间导数和整份外记录的一荷融合。不要求双锥对偶。未证本质自伴 |
| X602 | [内部两色各奇的单镜二次幂](oddgain/determinant.md)覆盖任意原格真盒。[两层旋转通量](oddgain/rotation.md)排除二次层的非平凡切向旋转表示 | X514、X573、X575、[伸缩谱](separated/spectrum.md) | 后项用 W，给内部同时反号偶、镜奇且切向平均为零的磁读数严格超过二的幂 |
| X603 | [保留中面全部系数](mask/direction.md)时补远端预测近真盒的总变差二阶范数至多 $C_\epsilon R^{-1+\epsilon}$。两盒条件协方差绝对均值有近二次幂 | X507、[条件秩](twoleg/segment.md)、[反射乘积](mask/covariance.md) | W，先固定物理几何再送格距。不交换补读端与预测端 |
| X604 | [任意紧支平滑非负速度的正型](pruning/normal.md)给[正能量密度的三个矩](pruning/density.md)，包括 $Q(f,f)\ge\sum_i\|H^{-1/2}L_i f\|^2$。[真图与有限白板](membrane/graph.md)给[下域的一次导数](pruning/shape.md)为 $-2Q_h$ | X580、X489、X413 | W。在正时距磁词域。密度扣去真空乘法项 |
| X605 | [线性增长图](membrane/shape.md)和[折面图](membrane/hinge.md)给法向密度的一侧一次矩。[紧支图的二阶导数](pruning/square.md)给条件均值差商强收敛，[线性增长速度](pruning/linear.md)在远端有近一次幂。[局部 Markov 形式](pruning/markov.md)给有界非负速度上扩域的闭形式 | X604、X580 | W。未得一般不同局部形变间的全部交换关系 |

## 共形不动场和全列选择

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X606 | [指定相位的弧缝](guard/fixed.md)允许整外部。[跨磁场的临界速度整管](cofinal/critical.md)给除可数直径外的模极限，伸缩不动场可去例外 | X590–592、X564 | 远端与整片正离。臂端极限先读整管 |
| X607 | [匀速切口到圆盘四角式](armmotion/end.md)对每个整轨道 $\delta=\alpha-z=0$ 的磁聚点成立，角区可用任意连续的抛物线上下盖。[有限脉冲夹逼](pulserow/sandwich.md)及[模谱尾](pulserow/spectrum.md)给[有限臂控制的四角误差](pulserow/modulus.md) | X592–595、X535、X536 | 无 W。精确式使用稠密半径取等，误差版用指定内外探针与半径积分 |
| X608 | [任意平移截锥的模一阶矩](armmotion/moment.md)、[有界逆剖面的加法](fixed/ceiling.md)和[裁剪后二次剖面的两次换盘](fixed/height.md)给圆周角剖面排序。仿射处恰为真实双锥模形式 | X591、X598、X607、X564 | 整轨道 $\delta=0$，非仿射剖面只读裁剪极限。未将所有几何内区与其外连续化等同 |
| X609 | **[实际双锥的轴窗上界](surplus/rigid.md)给平静轨道上的连续单调量 $D$。任一正步取等必为共形不动场。每个伸缩不变概率的整个支集均是共形不动场** | X183、X608、X597、X561、X364、[角排序](equality/angle.md)、X535、X564 | 无 W。这里平静指整轨 $\delta=0$。取等时 $D=3-2\Delta$，$1/2<\Delta<3/4$ |
| X610 | **[存在非高斯共形子列，且 W 蕴含 C](comparison/fixed.md)**。共形不动场集 $F$ 恰为迹二点零集。移动长窗中远离 $F$ 的时间占比趋零，长倍率盒和指数的全部聚值恰为 $[\min_F D,\max_F D]$ | X609、X599–601、[单位换算](normalization.md) | 无 W 也有子列、占比和上下指数结论。未证明全列收敛或维数相同 |
| X611 | [两根类时方向的热探针](armmotion/heat.md)在[双向角平均](fixed/diameter.md)中给同一个非负时间函数和两端 Abel 式 | X607–608、X535 | 整轨道 $\delta=0$。热探针可在盘外，直径应大于原支撑的相应宽度 |
| X612 | [固定角的所有实现](selection/critical.md)给 $m$ 在 $F$ 上连续且 $m(F)=m(K)$ 为闭区间。[两弧管的逼近](selection/accuracy.md)给统一幂次。[一枚远端控制位](secant/flag.md)使同一对有限直臂可区分全部不动场 | X597、X609、X420、X540、X591 | 未证明无控制的同一臂长可区分全部场。原格的时间起点可依赖角度 |
| X613 | [两层读数的选择](selection/level.md)将 W 限至固定 $m,\Delta$ 纤维的连通性、固定 $m$ 时维数的区间及晚期访问覆盖的势值区间 | X609–610、X612 | 三类排除条件未齐。若 $F$ 至多可数则充分 |
| X614 | [有限字母的实际匹配后验](relative/matched.md)给空间指数分隔及根条件比的任意固定阶均值尾。[反向预测](relative/reverse.md)在多项式加权窗层上收敛到常数，有限幂零扰动的归一不变泛函唯一 | X154、X185、X411–415、X515 | 在固定共形场片上按真实概率平均。尚缺步差单位下的强入口及正向相容、互易 |

## 净端点四阶、单轴和薄板的相对密度

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X615 | [给定次数的复相位](column/acute.md)在实偏移后给实部的 $\cos d,\sec d$ 比较及全阶导数估计。[四阶恒等式](column/fourth.md)将逐对四次差减四阶累积量写成非负亏损，支配逐位置余量的平方 | X582、X465–466、[实权锐角](charge/acute.md) | 复权按锐角假设，四阶式适用于齐次实稳定表 |
| X616 | [净端点方差的对数场斜率](column/slope.md)介于零与 $2-c$ 之间。[四阶亏损的局部下界](column/deficit.md)和[反向界](column/balance.md)给任意紧支实测试 $D(f)\asymp\sum_B E_B(f)^2$。微小支撑上为方差平方的 $3+o(1)$ 倍 | X615、X421、X528、[齐次正场谱隙](operator/bulk.md) | 无 W。正场在固定尺度紧带，按文中格胞均匀位置和相应连续点表 |
| X617 | [去端内作用的两色亏损](density/bare.md)保留四臂幂。[将低维集并入两枚公号](density/line.md)有反向幂次比较。[跨端实路](density/parity.md)的段数有指数矩，奇偶差读出固定振幅的符号接线 | X565–567、X367、[相对转角](../lee/phase/angle.md) | 低维集的局部覆盖指数严格小于 $2\gamma$。段数矩单独不控制奇偶差的下尾 |
| X618 | [两方孔的标签](hitting/label.md)取遍同一离散荷群。伸缩不动场上直边窄隙 $s$ 时，固定荷平移的平均 Hellinger 平方为 $O(s\log(e/s))$ | X500、X535、X568、X490 | 未排除非平凡荷群 |
| X619 | [分离记录的位移得分](interior/entropy.md)及[面积费用](interior/shift.md)给 $\|d S\|_p\lesssim\sqrt{Kp}+p$ 及邻近位置两向密度矩，$K=(1+R/d)^2$ | X412–413、X368、[真实热算子](action/direct.md) | 无 W。固定正间隙 $d$，另一端可为无界半空间 |
| X620 | [两张薄板间的量子收缩](clock/plate.md)和[整壳比较](clock/shell.md)将外壳密度的尾交给单色 Ising 接线的尾。[传回原磁网](clock/relay.md)给 $\mathcal K_0=\mathcal H$ 且 $M(O)=N(O)$ 的充分条件 | X617、X568、X534、X526 | 无 W，后一结论还需固定方环上给定振幅后的单色接线紧性 |
| X621 | [双层权的图投影](operator/strip.md)、[复时间转线](operator/sector.md)及[纯虚极点](operator/residue.md)给相位差消失的端点条件。熵为 $O(s^{-1})$ 时只需两端完整行和一阶一致可积 | X568、X619、[正端回返](action/direct.md) | 未由实际两孔给出所需熵及行和控制 |
| X622 | [单轴远端条件下的多盒分离](screening/condition.md)及[每盒一枚外连簇号](screening/cluster.md)给有余量的互离盒之间逐记录双向密度比较。两端极宽环的对数交比为 $O((r/R)^\gamma)$，$\gamma>1/2$ | X614、X367、[单轴与无号开边](risk/uncolored.md)、[截断簇](risk/truncated.md) | 任意第一色真值及限定的第二色开闭和标签。未允许第二色任意固定符号 |
| X623 | [每胞只问一枚第二色外连簇](hitting/seed.md)可作真实更新的两位入口，先走一步可用全部匹配字母 | X614、X622、X154 | 仍有入口细胞数的损失。尚未得到任意粗字母历史的统一屏蔽 |

## 平静轨道的迹、整锥和局部访问

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X624 | **[用轴上的迹测试](pairsector/flat.md)得 $E=F$**。整条轨道上 $\alpha=z$ 当且仅当场本身共形不动。用三次权 Möbius 窗和无漂移核，将 $e^{6s}\|\theta(g_s\otimes\delta_0)\Omega\|^2$ 定为常数，再由轨道中的共形聚点定为零 | X599–601、X607–610、[无漂移正核](recurrent/convex.md) | 无 W。使用射线等式与全部半径的圆盘四角。仅一列半径取等尚不够 |
| X625 | [双向 Abel 反演](fixed/inverse.md)给 $q(T)=bT^2+dT+e$，盘读数为 $-q'(T)-2q(T)/a$。[整锥分离](armmotion/future.md)、[两锥模酉互逆](fixed/opposite.md)及[局部图解析延拓](fixed/scale.md)给整个物理网由未来锥模群实现的伸缩 | X611、X591、X535 | 整轨平静。作用于全部物理开区，磁外网亦然 |
| X626 | [原格平面开孔](twoleg/raw.md)对 $1\le h\le R$ 给补远端总变差二阶范数 $O((h/R)^{1+\epsilon_*})$。[量子收缩的有界三维代表](surplus/proxy.md)保留该幂。[真面伸缩速度](armmotion/velocity.md)有小盘量子实现 | X364–368、X411、X625 | 前两项无 W、无需平静。最后一项用整锥生成元 |
| X627 | [双切向镜奇](oddgain/axial.md)给原格及热夹版本。[各不动场的真通量](oddgain/fixed.md)满足 $C_T=9\Delta^2/(64\pi^2B)$、$C_J=1/(16\pi^2 B_J)$，四个正数连续且共同离零 | X573、X575–577、X599–602、X610 | 严格双镜幂的全格距版本按 W 使用。逐不动场定标无需 W，磁二点单分量系数取一 |
| X628 | [全磁词中的整数自旋守恒初级](oddgain/conserved.md)仅余一份真角流和一份应力。[维三不变标量的同能角矩](oddgain/angular.md)中，零次与共形代数对易，二次投到应力给非退化配对 | X627、[两磁点可见部分](surface/spin.md)、[径向作用](stress/radial.md) | 逐共形不动场。未排除维三不变标量本身 |
| X629 | [两个实际矩阵态的中点公式](cofinal/midpoint.md)以中点处熵的一阶式近似差值，余项至多绝对常数乘 Bures 距离平方，适用于同一联合态的条件信息 | 有限维正算子与谱积分，应用于 X590、X612 | 与最小本征值和矩阵阶数无关。未取得不同不动场的共同二次小量 |
| X630 | [有序的同次访问](secant/visit.md)将不唯一化为一份共形不动场 Cantor 集，任意小片上都能在同一次晚期访问中依次逼近指定的有限有序样本，可由直臂或一位控制的曲线标记 | X612–613、X420、X609 | 一次只须排除某个有限词。未排除这种访问 |
| X631 | [形式单点条件相消](relative/formal.md)使一份驻定根方程推出形式 DLR、平移不变和正向相容。[按幂零阶分配矩](relative/graded.md)使一阶局部方向只需二阶矩及多项式层尾 | X614、X413 | 没有给出实际根方程或共同的解析半径 |
| X632 | [共同有限纯态的有号回路](cofinal/loop.md)把两场的 $2m$ 差写成有限分槽的中点一阶项、Bures 距离平方余项及 $O(h^\sigma)$。[原格有界量子奇算子的单磁主项](surplus/leg.md)在真外壳上有相对正幂的小量 | X629、X612。单磁主项用 X626 及[首荷预测](aperture/principal.md) | 前者仍缺跨场校准和一阶项消去。后者无需 W，可保留某个严格高于一的矩 |

## 逐格步薄盒、真图形变与实际报告

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X633 | [真角盖的重叠](twoleg/match.md)、[一阶费用](twoleg/cover.md)及[两向薄盒](twoleg/sliver.md)给[消偶矩](mask/packet.md)后的单腿时间组合正幂，因而[恢复法向积分](mask/integral.md)可去掉 X578 的额外维数门槛 | X603、X578、X579、X353 | W。某 $p>1$ 的强收敛，尚未识别切向局域性 |
| X634 | [逐格步薄盒](twoleg/lattice.md)给无 W 的两向投影、条件协方差和行和。[真层低能态在小片的约化](twoleg/positive.md)给迹距 $O(\sqrt{1+B}(r/R)^\delta)$，允许复向量 | X626、X411、X364–368、[板核](charge/harmonic.md) | 能量形式 $\langle 1-T\rangle\le B/R$。未从小片量子态的距离得到整面波函数的逼近 |
| X635 | [真图与外表的信息](membrane/information.md)及[互离薄层](membrane/seam.md)给下侧固定后两次新增的条件信息 $O_\epsilon(t^{2-\epsilon})$。[相交图](membrane/angle.md)给真实转角频率尾的一次系数 | X604–605 | 此版本用 W，角频率读自欧氏记录 |
| X636 | [光滑板](pruning/board.md)与[两网的图形导数](pruning/tilt.md)给[任意聚点的真图预测变分](pruning/first.md)，局部法向密度光滑，余项 $O_\epsilon(t^{2-\epsilon})$。[半空间后的远端增益](pruning/cover.md)为 $O(L^{-2}\log^M L)$ | X515、X413、X489、[侧框](mask/buffer.md) | 无 W。预测变分取紧支光滑速度，远端增益为平方 |
| X637 | [两端共同律的竖移](membrane/vertical.md)有总变差解析带，[下域对真外记录的互信息](membrane/external.md)有一阶图形变分，固定隙余项 $O_\epsilon(t^{2-\epsilon})$ | X636、X412–413、X619 | 无 W。可对上盒作任意私有处理，记录与基准平面留正距 |
| X638 | [圆球中心积分](multiplication/angular.md)及[两极的分解](multiplication/pole.md)给一只尺度上的标量势。[局部速度](multiplication/local-velocity.md)、[小失真形变](multiplication/warp.md)及[小的加法和乘法](multiplication/source.md)有相应一阶局部控制 | X586、[全尺度积分](isolation/period.md) | 逐共形聚点，按各页的消去与支撑条件。未直接得到驻定互易 |
| X639 | [两张薄板间的分隔](sampling/slab.md)给[镜像薄板上的交错三形式](sampling/plate.md)。另可[逐胞剪切](rayleigh/shear.md)、[限制线性尾](rayleigh/tail.md)及[删掉固定比例方向](rayleigh/projection.md) | X585、X521、X454、X569 | 保留假设 W 且不共形的独立归约。X610 已用另一方法排除此前件 |
| X640 | [局部通道的更换](rayleigh/channel.md)可取[符号乘积加高斯](rayleigh/sign.md)，隐藏信号的有限阶独立数目可预定 | X639 | 同样保留反设下的比较，三形式外微分估计由局部换表得到 |
| X641 | [真实访问的跨层乘积](sampling/visit.md)在同一真实重块链上给局部小概率权 $E\prod h_j\le b^{-s\#J}$，任意 $s<4\gamma$。可在原点再加任意非负权 | X614、X622、[自由盒](entropy/iterate.md)、[内孔](risk/affinity.md) | 需文中局部逼近尾及预定权。加权版通常付起点自由盒的期望 |
| X642 | [稀薄方向的解析交叉差](rayleigh/letter.md)和[一般局部插入](rayleigh/insert.md)给共同空间指数。[后验中心化](rayleigh/center.md)将有界有限程方向 $k$ 阶成本压到 $C^{k+1}(k!)^3$ | X614、[局部揭露](sampling/probe.md) | 仅前项的受限方向有共同解析半径。一般方向的阶数损失未消去 |
| X643 | [平面能量的零、一次矩](pruning/mass.md)给总量 $H$ 和旋转生成元 $L_i$，正密度在半径 $L$ 以远的质量为 $O_\epsilon(L^{-3/2+\epsilon})$ | X636 | 任一磁聚点。未从此尾界取得二阶矩 |

## 真实反向预测的谱和驻定标记

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X644 | [整锥形状的角扇区](modulus/sector.md)与[小半径平均](modulus/constant.md)给两项独立充分条件。[有限截面](weakform/transport.md)及[随机形状](weakform/sample.md)的二次运输界给[分数阶偏移损失](weakform/fraction.md)和[固定高度的逐频极限](weakform/pointwise.md) | X587–588、X545、X549 | W。逐频结论用标准部分占满，幂速另用偏移矩。X610 不依赖这些检验 |
| X645 | [局域奇算子的磁系数](surplus/coefficient.md)是由一枚远磁窗确定的正规泛函，可读局域模速度和热磁点伸缩 | X632、X625、X502 | 单磁展开适用于任一聚点。精确伸缩另用整网伸缩 |
| X646 | [真实后验的根梯度](modulus/letter.md)满足 $L\partial F=\partial\mathcal PF$。[球面能量读数](modulus/label.md)给任意固定有限能带联合满射的左特征映射。略过[正中央一格](modulus/hole.md)可取局部测试的右特征及余项 | X614、X154、X412–414、X627 | 固定共形聚点，不要求 W。根梯度商和未取梯度的整格势需分别处理 |
| X647 | **[整格势的非衰减谱](modulus/packet.md)** 在对称势上是 $b^{3-\lambda}$，$\lambda\le3$ 为相同对称类的真实球能量。单位圆上只能有半单的一，中心为能量三层。[缓增解](modulus/chart.md)及[观测核](modulus/observed.md)给向强坐标传递的条件 | X646、X614、[偶层](stress/fusion.md) | 取根梯度后可能有核。未证实际强更新或全部非衰减方向在给定强图上可见 |
| X648 | [中央留空的实矩提升](relative/lift.md)给各有限能带同一份全部固定矩的特征测试，幂零升阶有同秩正式标记。[分离乘积](relative/product.md)给逐级细分格点的核及离散倍率律，零阶是原球面芽的多点配对 | X646、X631、X614 | 高阶使用一份给定的驻定有限代数。未把该代数认成实际访问的解析截面 |
| X649 | [任意格位进位](surplus/digit.md)、[错开中央空位](weakform/digit.md)与[连续位置](surplus/position.md)给[驻定核的光滑性](weakform/smooth.md)，[短簇展开](weakform/cluster.md)给所需角矩和体积分的有限部 | X648、X631、X514、X627 | 在分离构形上。单点高层标记按去掉所碰输出的版本使用。有限部尚待与弧导数比较 |
| X650 | [梯度零时的归一响应](multiplication/null.md)及[反向接触构造](multiplication/contact.md)得维三层上的 $\ker\mathcal V=\ker\partial U_3$，同时是实际一阶根方向的核 | X646–648、X631、[参照扣除](isolation/insertion.md) | 固定场首阶。未假设该核为零 |
| X651 | [由离散倍率校准一枚磁腿](weakform/axis.md)将驻定互易化到响应等式和角矩。[共同有限弧代数](weakform/jet.md)允许只取能被一元复弧分开的商 | X130、X649、Ising 复弧整依赖及 Artin 逼近 | 要求与各截断共用的配对及响应公式。尚缺从原格进入有限维解析截面 |

## 角势的连续性、球谱与实际相对切向

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X652 | [两端各有稀疏取等直径](pairsector/sparse.md)即可使单个聚点共形不动。近零用上抬及去高，近无穷用下压及倾斜盘的裁剪等式 | X624、X598、X607–608 | 两端每一邻域各有不可数多个取等半径。未证明单侧小半径足够 |
| X653 | [两次相反推进](pairsector/boost.md)对同侧、异侧及跨线的两处薄带给 $C(1+K)h^2$ 条件信息。[长直臂](selection/rod.md)满足 $\sup_P e_P(v)=o(\log v)$ | X591、X558–560、X564、X536 | 无 W。前项用间隙为一，一端长 $K$，另一端不限长，条件底按文中取 |
| X654 | [同次下降的三类访问](secant/crossing.md)与[单步导数和上升轨道](secant/rise.md)给不唯一的必要条件。若 $F$ 无非退化连通紧集，则必须有同一水平的 Cantor 集及局部任意小的严格上升轨道 | X624、X630、X612–613 | 仍需排除这些局部通过 |
| X655 | **[内在角势在全部磁聚点上连续](secant/continuity.md)**，未来极限点也读出 $m_+$。用[直臂与两块弓形](secant/bow.md)分解短弧，平均割线在紧时间窗一致逼近，指数核给出单步极限 | X645、X597、X591、X646 | 无 W。固定表的误差门槛可推迟，未给所需格距起点的增长率 |
| X656 | [竖直盘的一次差](fixed/primary.md)和[倾斜盘等号](fixed/equal.md)使**每个不动场的原磁网等于磁外网**。[圆反演的物理实现](fixed/inversion.md)作用在整个时间零物理网 | X625、X611、X609、X564 | 不要求 W。没有由磁层结论消去完整物理空间的额外特征标 |
| X657 | [盘模四分幂与球面能量](fixed/cayley.md)和[有界量子算子的球面标记](fixed/readout.md)给固定谱带的真实读数。[补片一阶响应](cofinal/effect.md)在有限条件信息处以相对熵差控制余项 | X648、X627、X591 | 前项为不动场。后项在物理网中不要求不动，补片扰动有界 |
| X658 | [完整模对数的一阶相消](selection/first.md)和[盘的径向形变](selection/direction.md)给连续方向的一阶聚值正线性及转角平均的唯一值 | X648–649、X645 | 不动场。前项要求两处改变条件信息为 $o(h)$，未由此控制单侧全部熵导数 |
| X659 | [内部中性正锥](oddgain/neutral.md)给[最低非真空单态单重](oddgain/simple.md)，为 $2\Delta<d<3$ 的标量 $\varepsilon$。[中性荷词严格正](oddgain/positive.md)覆盖互离非空中性荷底态点词的真空值和首标量振幅 | X627–628、[荷谱](surface/curvature.md) | 在每个共形不动场的磁词空间上。原格最近邻能量的振幅另问 |
| X660 | [同一个球的内外权](oddgain/sphere.md)和[三球排除稀有低态](oddgain/rare.md)给[严格低于三的球面谱带](oddgain/band.md)跨不动场强紧性。$d$ 和首耦合连续、上下谱隙一致 | X651、X413–414、[小盒反向](smoothing/box.md) | 跨场用真球面读数，谱投影的截断端点须避开谱。计数未覆盖能量恰为三 |
| X661 | [低态中的小概率正算子](copy/effect.md)与[统一制备](copy/prepare.md)使[全部有限带超积的闭包](copy/sector.md)等于极限物理空间内某闭子群的不动空间，额外态只能整份按特征标出现 | X634、X648、X590、X500 | 跨不动场。未证明所有这些特征标都平凡 |
| X662 | [可数球谱坐标](copy/spectrum.md)及[持续能级的割线](copy/level.md)给同能三点的球均值矩阵。[单轴加一对横色](hitting/axis.md)若未能辨认，必有大量共谱，[两端全部导数](hitting/jet.md)给低带定量秩下界 | X627–628、X609、[一阶响应](isolation/continuum.md) | 割线须有相对高能尾和维三表示。共谱条件尚未排除 |
| X663 | [轨道导数的平方上盖](pulse/response.md)用迹二点的指数卷积。[归一迹的可见极限](pulse/direction.md)在共形场附近落到能量三层，固定时间的磁矩差商是 $t\mathcal V_z$ | X599–601、X624、X627、X514 | 条件为折扣包络及足够小指数。[伸缩与特殊共形同测](pulse/moment.md)可检出可见标记。未保证 $z$ 非零或单用 $\mathcal V_z$ 无核 |
| X664 | [实际得分的四次式](aperture/score.md)、[短表换律](aperture/transport.md)与[转动二阶式](aperture/casimir.md)给[相对的球面预测](aperture/relative.md)。由[网距交界](aperture/belt.md)及[变网距表](aperture/ring.md)得**[原格磁点差商的维三响应](aperture/response.md)** | X514–515、X413、X627、[参照扣除](isolation/insertion.md) | 趋于共形不动场的原格列，使用含局部增删读数的增强步长。步长的反向可见性未证 |
| X665 | [楔推进能量](aperture/boost.md)、[双锥单点模核](aperture/diamond.md)与[真格单点圆盘](aperture/site.md)给独立检验。[零向旋转轨道](copy/orbit.md)及[小谱带算子](copy/aperture.md)可[制备低质量磁束](copy/ray.md) | X544、X549、X587、X526 | 按 W 的模谱分析使用。X610 的共形推导不以这些条件为前提 |

## 从真实割线到整格势与驻定互易

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X666 | [弱表白化](interior/weak.md)及[细孔预留](interior/mask.md)给[相邻两档逐块补读](interior/ladder.md)，混合图形任取仍有真实平均的指数分隔。[错位](interior/offset.md)可取任意深度多份严格不交读位 | X411、X614、[原格奇量](aperture/kernel.md) | 在给定不动场附近固定一次通道。错位先定稀疏比例再取块大小 |
| X667 | [同一重编码](guard/recode.md)在[逐值本地参照](guard/menu.md)中保留有限邻域补读。另有[稀疏抽样](rayleigh/draw.md)、[直接求积](multiplication/sparse.md)及[私有掩膜的整树改写](multiplication/mask.md) | X614、X411、X418、X515 | 换小数目树的高矩控制不保证改写正密度的所有树。各类通道的附加性质须分别满足 |
| X668 | [真稀疏表的密度矩](rayleigh/sparse.md)接[已给标记的后验探测](rayleigh/root.md)。[罕见自由盒的辅助反例](rayleigh/obstruction.md)显示平均分隔和弱重块一般不足以给解析半径 | X614、X642、[多孔真外部](transmission/finite.md) | 预测使用足够弱的标记、充分大间距并付位置表费用。反例不属 XY |
| X669 | [模中线配对](armmotion/midpoint.md)在[高斯格胞报告](armmotion/record.md)给固定阶相对一阶式。[全外表平均后验](armmotion/posterior.md)有接近二次的余项，[实际正配对](armmotion/pairing.md)下标记在同一根商取值 | X614、X650、[实际距离](relative/metric.md) | 盒权付多项式。只由此得到实部一步的驻定响应 |
| X670 | [根方向的实际传递](modulus/score.md)用同一基准律。[祖先层四配置](armmotion/rectangle.md)给分离改字的指数混差和根差的指数局部性。[历史分层](interior/history.md)将完整盒折扣峰半径限到对数级 | X614、X646、X666 | 归一得分有多项式盒权的某个高于一次的矩，并按四配置所列深度控制祖先。传递到整格势另要提升 |
| X671 | **[补读的一步得分差](comparison/step.md)** 等于单份指数局部势的粗周期梯度加后一步根条件比的回拉。两份读位不交的回拉之差有局部势 | X666、X670 | 每个余类用同一势。未分别提升两张传回表，也未排除实际割线逃向大盒 |
| X672 | [单个弱矩的实谱](modulus/moment.md)给所有双向缓增割线恒定且只余维三方向。[实际加权压缩](sampling/predict.md)、[固定场任意权](sampling/radial.md)及[同一空间的势谱](sampling/potential.md)给范数版本 | X641、X647、X670、[高带](multiplication/weak.md) | 割线须有 $3+\eta$ 次层权可和的势及缓增的统一常数。临界三次权对单份给定势有趋零余项 |
| X673 | [驻定弧的体积和](relative/variation.md)、[核的直和](multiplication/quotient.md)及[局部插入的两尺度估计](weakform/insertion.md)给**[各阶两点互易与混合共形律](weakform/reciprocity.md)** | X631、X647–651 | 给定有限阶驻定势弧。以低一阶的自伴性选代表，不要求真实维三方向全可见 |
| X674 | [固定盒 Taylor 系数的传递](multiplication/taylor.md)与[逐阶单矩升级](weakform/upgrade.md)可用三次权。[粗表回拉的私有噪声](weakform/private.md)在 $1<p<\infty$ 的算子范数指数下降 | X670–673、X614 | 升级须已有弱势及有源根方程。噪声须单点影响乘读位数平方根小于一，未除物理临界项 |
| X675 | [有限阶相对配对](relative/finite.md)及[逐点穿越的障碍](relative/barrier.md)给 W 的局部充分条件。形式固定环维数至多一时可用各点自身的有限截断 | X651、X673、[访问选择](relative/README.md) | 还须物理坐标的峰步长可见、实际 Taylor 逼近及截面幂界或形式维数界。未证这些条件 |

## 几何势的有限读数及中面变分

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X676 | [双向沿弦压平](secant/chord.md)与[三个固定回路](secant/readout.md)在整个 $K$ 上给 $m$ 的一致 $O(w^{1/32})$ 逼近。[伸缩时间的模量](secant/modulus.md)为 $O(\sqrt l(1+\lvert\log l\rvert)^2)$ | X655、X653、X597–598 | 幂次针对物理臂长和时间，未给原格门槛。由 X624 可用[两类排除](selection/level.md#轴迹判据后的简化) |
| X677 | [与原图相隔的真角上盖](membrane/ceiling.md)允许先给远处私有记录。[信息导数](membrane/chain.md)由局部能量和分箱预测给出，绝对连续且无质量逃逸 | X411、X636、X643、[真图](membrane/external.md) | 无 W。未由平方根能量下界证明扩散链式法则 |
| X678 | [镜奇配对](pruning/distance.md)给[任意磁聚点中面能量的应力表示](pruning/edge.md)。[单位面积热估计](pruning/area.md)和[切向频率控制](pruning/frequency.md)使[二次矩与特殊共形变分之差](pruning/bend.md)保留归一迹极限 | X600–601、X636、X643、X663 | 使用固定正距的光滑体窗，多项式乘积按文中分离条件。尚未证明差为零 |
| X679 | [两处不等厚度的薄带](pairsector/boost.md#不等厚度和任意长的斜翼)使[相切曲臂](membrane/cone.md)的条件信息至多 $Cuv\log(e/v)$，$u\le v$。[固定半径比的短臂](cofinal/short.md)给 $O(h\log(e/h))$ 回路误差及精确二进差 | X653、X656–657、X632 | 直线估计无 W，圆盘用伸缩不动。补片试验先固定 |
| X680 | [平直边界的完整模对数](membrane/graphlog.md)对法向速度 $f$ 有一次项 $2\pi(P_f^v+P_f^q)$；[二次项](membrane/second.md)为形式 $2\pi i[P_f^v,P_f^q]$。[两极点反演](selection/round.md)使圆盘连续径向的一阶形式唯一 | X658、X656、[光面平移](pulserow/profile.md)、[楔模矩](armmotion/moment.md) | 平面任一聚点，一阶有界一致连续，二阶有界 Lipschitz 且在能量算子域。圆盘用不动场 |
| X681 | [正距互信息的端点比较](cofinal/first.md)和[物理一阶向量](cofinal/score.md)可[任意阶数跨场匹配](cofinal/match.md)。[分区乘积](selection/score.md)及[离切口小盒](selection/probe.md)在缩缝中可用同一扰动 | X629、X657、X591、X590 | 先固定正距片和扰动。匹配不保证正反位移相反 |
| X682 | [规范分裂](cofinal/split.md)给[同一位移的有号一阶式](cofinal/average.md)和[局部酉乘积检验](cofinal/atom.md)。同形表 $N$ 个实位置的[方差比较](cofinal/replicate.md)将信息差控制为 $C(1+\log K)d_N/\sqrt N$ | X681、X679、X629、[最大相关](../ising-ii/maximal.md) | $d_N$ 为多位置共同输出的距离，可能随 $N$ 增大。未取得势差在实际步长单位下的高阶界 |
| X683 | [全倍率真面熵](pulserow/tilt.md)给[有序访问中的熵代价](pulserow/ballot.md)。[自由端整截面的反向对数矩](pulserow/cylinder.md)排除同截面自由柱的稀有低能态 | X630、[六面预测](../continuity/prediction.md)、[补棱](entropy/iterate.md)、[热对角](operator/return.md) | 尚缺访问内的次线性熵上盖。柱结论没有涵盖整只球壳 |

## 原格特殊共形读数、正场剂量和相对迹

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X684 | [重叠磁窗的无接触传递](aperture/contact.md)与[实际转动误差](aperture/rotation.md)可取同一步长。若 $\mathcal V_z=0$，[一次齐次得分](aperture/vector.md)在[反对称插入消去](aperture/axial.md)后为 $2\int y\langle z(y)F\rangle\,dy$ | X664、X663 | 伸缩与特殊共形两类固定测试合取可检出 $z$。须根改动及模板导数的增强折扣步长，未排除单位差商的所有固定测试趋零 |
| X685 | [双份短偶极权](column/dipole.md)给[连续正场长波四阶系数](column/quartic.md)和刚度导数的严格余量。[无界实偏移](column/gradient.md)下的[长波压强密度](column/action.md)有梯度 Hessian 公式。[真实转角](column/chord.md)保留弦长余量 | X421、X470、X531、[相位下界](../embedding/phase.md) | 无 W。无界实偏移需斜率小。未给多圈真实转角的局部压强极限 |
| X686 | [正端点的 Mellin 坐标](column/mellin.md)在一个强度上已可判等。[实际切向内积](column/tangent.md)及[共同剂量段](column/packet.md)保留峰上的非零极限 | X421、X470、X528 | 可数或无限读数容许与每份固定读数正交的余量 |
| X687 | [全部阶乘密度](column/table.md)在匹配单位后给固定物理盒的带权变差上盖，低剂量端多一正幂。[真实剂量更新](column/dose.md)给二次余项与标尺修正 | X686、X421 | 在相对紧局部源族上取强切向。未控制随相关长度增大的盒 |
| X688 | [光线积分和抛物线曲率](pairball/cluster.md)、[相反零向旋转](pairball/opposite.md)与[推进平均](pairball/gaussian.md)使[物理自旋的两重交换](pairball/spin.md)可在[磁标量](pairball/scalar.md)上读。[抛物线窗口](pairball/quadratic.md)及[法向正则性](pairball/bandwidth.md)覆盖[热磁点](pairball/thermal.md) | X538、X599–601、X434 的光面计算 | 任一磁聚点。另在 W 下[一次标准份额](pairball/support.md)占满等价于整锥支撑为一 |
| X689 | [质量预解恒等式](pairball/resolvent.md)和[连续伸缩读数](pairball/scale.md)使零迹时外楔半径保持磁一次。由[相对迹的质量曲率](pairball/relative.md)和[近共形漂移](pairball/drift.md)得到[整轨的维数差和正余量](pairball/orbitcost.md) | X688、X663、X610 | 需相对迹折扣上盖才作首阶展开。未得全部整轨的误差符号 |
| X690 | [小异宿上保留两端的有限维曲线](pairball/passage.md)同时表示全部分离磁矩的相对差 | X689、X654、X663 | 要求所有峰均能在固定磁读数中检测，未排除隐藏方向 |

## 完整物理空间、首荷与第一色

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X691 | [物理反演在时空局部的相位](fixed/chartgroup.md)和[正能共形群表示](fixed/group.md)给整个物理网的盘模群及 $D_{\rm p}=(H+C)/2$ | X656、X625、X590、X500 | 每个不动场。在共形群通用覆盖上，局部几何作用须在共同正则图内 |
| X692 | [两份盘的径向热迹](copy/purity.md)使 $\log\operatorname{rank}E_{\le L}\le C(1+L^{2/3})$。[物理谱带](copy/physical.md)逐重数连续，[局部低态读数](copy/frame.md)有半径 $e^{-C(1+L)^2}$ 的定量右逆 | X691、X634、X661、X657 | 适用于完整物理空间。磁空间可能因[紧群像的变化](copy/subgroup.md)而失去同样的连续性 |
| X693 | [预读真角的信息尾](surplus/seam.md)和[条件行与真面切口](surplus/row.md)给[单片迹类控制](twoleg/slit.md)。[同面多片](twoleg/joint.md)联合态有局部纯态混合逼近 | X632、X411、[真角面开孔](twoleg/raw.md)、[条件秩](twoleg/segment.md) | 原格无 W。给定片数、统一间隙，可用跨片纠缠试验 |
| X694 | **[同面两片量子约化的一荷主项](twoleg/matrix.md)** 在迹范数下余相对正幂，片径可不同。[低能片的约化](twoleg/band.md)允许任意参考，平均能量 $e$ 时半径 $h$ 片距真空积至多 $C\sqrt{eh}$，幂不能提高 | X693、X632、[原格接线](aperture/kernel.md)、[首荷预测](aperture/principal.md) | 原格无 W。[仅一个自由盒切口](copy/slit.md)的额外一致可积性即足以排除物理标签，此输入未得 |
| X695 | **[完整物理首层恰为两枚磁态](screening/low.md)**，到下一能有统一正隙。若每点真实割线的非零可见秩至多 $r$，则[全局可取 $2r+1$ 枚固定磁读数](copy/dimension.md) | X694、X691、X656。后者用 X662 | 不动场。后者另需真实割线的定性非消失，首层重数本身不给此项 |
| X696 | [单轴与一对横色的辅助例](screening/rotor.md)及[逐个大偶频率的磁对差](screening/spin.md)限制了谱方法。[未读出的磁对](hitting/light.md)在一侧光锥有高频质量 | X662、X627–628、[径向展开](stress/contour.md) | 辅助例不满足三维共形局部性。高频结论按两场观测相同且不同场的反设使用 |
| X697 | [第一色投影的双盘远移](hitting/separate.md)给保乘积真空、逐槽共形的极限投影。由[单色真应力的磁平移](pairsector/translate.md)，独立磁投影后的转移对足够大平移严格恒定 | X691、X695、X656、X627–628、X601 | 作用于两个磁输入。最低横色对的极限投影仅有零或一两种可能 |
| X698 | [同一方向的两端判别](density/read.md)可[在互离盒中同时接线](density/direction.md)。[删去内部作用](density/bare.md)时各子盒可共用一个代价。[正交端](density/angle.md)有实际接线矩控制 | X567、X622、[逐盒转移](density/extend.md) | 固定同色同向。未得任意方向的一致估计 |
| X699 | [两色簇号的有限图倾斜](clock/cosh.md)用于[真壳紧性](clock/shell.md)。[真角短板的复延拓](operator/contact.md)给时间 Gevrey 二阶。[位移标记](surplus/wave.md)给全部低层的分布及精确频率更新 | X614、X648–649、X411、X647 | 复延拓用有隙相位和短时间磁窗对易，未得拟解析性。位移标记在不动场的指定有限对称类中 |

## 第一色偶部、跨场临界层与根方向的提升

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X700 | [乘积真空的首荷差](hitting/first.md)排除横色对的零投影。[第三盘中转](hitting/even.md)给**纯第一色词闭包恰为横色反射偶部** | X694–697 | 逐共形不动场。纯第一色加一对横色的所有矩已可判等 |
| X701 | [临界打包](oddgain/packing.md)、[稀有质量的载体](oddgain/carrier.md)与[体积恒等式](oddgain/volume.md)限制恰在径向能量三的稀有支撑，必有无限总量和正的可积维三标量，其球体积平均逐点为一 | X660–661、X692 | 条件为存在整球稀有临界质量。球体积积分只指几乎处处等式，未推出矛盾 |
| X702 | [正侧壁接线](mask/wire.md)将共同隐事件传到六根直筒。[正侧壁柱](mask/pillar.md)此时须有一类稀有正能级 | X567、X622、[共同事件](stress/common.md) | 正侧壁与 X683 的自由侧壁不同。尚未排除该能级 |
| X703 | [两条薄带](secant/hinge.md)给[全聚点的割线幂次](secant/uniform.md)，紧时间窗内初斜率减有限割线的积分至多 $C v^{1/40}$。[同一圆盘的转角](selection/turn.md)对避开相切点的光滑局部扰动有可和的一阶尾 | X676、X679、X681、X653 | 先固定物理臂长再送格距。扰动结论在不动场使用，未给原格起点 |
| X704 | [模流和模共轭的强一阶与形式二阶](membrane/flow.md)在任一聚点上成立。另在不动场，[平面两侧反号的维三插入](pulse/seam.md)允许有限个平面预测一起取极限 | X680、X693、X663 | 前者对有界 Lipschitz 形变与能量算子域。后者未处理同号接触 |
| X705 | [局部增删的相对尾](aperture/refine.md)以两道辅助环逐层加细。[低剂量积分](column/vacuum.md)把正场增广的相对步长传至零场全部阶的磁核 | X684、X687、X614 | 前者用共轴格胞和增强整表上盖。后者是另一种实际单位，尚未证明二者在峰上可相互控制 |
| X706 | [稀疏四值试验](interior/bit.md)给[读位数约 $b^d$ 的完整补读](interior/sparse.md)，$2\Delta<d<3/2$。[任意强字母孔](rayleigh/hole.md)可按预选的充分稀疏集合给定。[窗口份额](guard/share.md)使有限尺度内全部公开值可逐一分隔 | X666–668 | 各取相应通道。有限尺度逐值结论不包含无界远端背景 |
| X707 | [有限盒的条件累积量](multiplication/slice.md)及[真实对数余项](multiplication/remainder.md)把[补读势差](multiplication/ladder.md)推广至每个固定阶，回拉仍是同一个线性算子 | X670–671、X674 | 须按所取阶数给出祖先层的多项式矩并已知低阶系数 |
| X708 | [连续相位](weakform/phase.md)与[变倍率路径](weakform/path.md)把临界三次方权的弱势提升归到真场上同外改写的总差。[维三的一次空间矩](pruning/lever.md)若有势，则归一磁响应无核 | X671、X674、X650、X663 | 前项需相容路径及缓增。后项要求对零响应标记的一阶矩有单个弱矩和全部幂次层权的势，尚未取得 |
| X709 | [峰方向的局部判据](relative/direction.md)在 $r^m=O(d)$ 的峰用 $o(d)$ 余量及有限阶配对，在 $d=o(r^m)$ 的峰只需方向集没有连通分量含对径点 | X675、X673、X624、X630 | 还须实际峰上的等价步长、各点的展开及方向条件。可逐点取阶数，不须先给共同排序 |

## 单色重构、首根次序和维三响应的单射性

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X710 | **[伸缩不动场由第一色场律唯一决定](screening/rebuild.md)**。比较两份模型中的双盘期望，移远后在两枚横色上取得同一相位，再约去第二槽的横色偶矩 | X695、X697、X700、X610 | 按共同单位，只给一个开球内第一色的全部窗矩也够。不要求物理空间等于磁空间 |
| X711 | **[同体积单色首根的次序](comparison/order.md)与 W 等价**。若 W 失败，存在一张半数格胞的二进图，相对于同一张固定图，首根两个方向的严格次序均有固定相对余量及任意长的二进连续段 | X710、X610、X624、X655、X659、[根簇重心](pole/first.md)、[格胞逼近](pole/mask.md) | 仅用实第一色。重数可大于一。原格次序稳定性待证，比较图可取充分细的等体积稀释 |
| X712 | [全物理荷的同一平移](pairsector/sector.md)和[单色局部酉](pairsector/unitary.md)实现几何运动。[三球配对](pairsector/ope.md)给有限能量插入与磁不动子网的识别 | X691、X697、X700、X601、[双反演](fixed/chartgroup.md) | 逐不动场。X710 只需独立磁投影后的平移恒定性 |
| X713 | [纯第一色一位更新](hitting/one.md)在固定场读出横色反射偶部的有限能带，但[只补有限枚横号](hitting/blind.md)不能给整环分隔 | X700、X710、X614、X412–414 | 端点的场律识别不等同于给定第一色的逐样本恢复。环障碍允许已知无号图和全部内簇号 |
| X714 | [贴面的同号式](pulse/collar.md)和[条件乘积补偿](pulse/tensor.md)把维三插入估计推广到任意有界跨面远端，给[反演后的严格面积增益](pruning/return.md) | X704、X693、X659、[开孔](twoleg/raw.md) | 每份共形不动场，三维标量在指定内部有限群下不变，双侧远端与插入保持正距 |
| X715 | **[半空间 Abel 和](modulus/plane.md)与[真面反演](modulus/detect.md)得 $\ker(\partial U_3)=\ker\mathcal V=0$**。[其余正能低带](pruning/relevant.md)也有 $\ker(\partial U_\lambda)=0$，$0<\lambda<3$ | X714、X647、X650、X663 | 在固定律的内部两色带号置换和空间全立方群不变层。使用全部颜色的磁矩。未证每列实际归一差商非零 |
| X716 | [混合补表的链式上盖](armmotion/chain.md)限制大盒见证只能落在小概率事件。[逐个私有数的消去](weakform/doob.md)使贯穿真实切向只取决于给定磁场后的读数 | X666、X670–672、X674 | 前项损失矩阶。后项须读位严格内支及缓增控制，未给切向的全局非消失 |
| X717 | [驻定律的有限盒四角](multiplication/stationary.md)、[最高阶根方程](multiplication/socle.md)及[真实余项的扩张](multiplication/extension.md)可在每个底点读同一形式漂移 | X673–674、X707、X709、X715 | 还需实际余项的盒权、非消失与三次层权弱势。未要求解析截面 |
| X718 | [平坦方向的精确实形式弧](relative/arc.md)及[共用一条弧的两枚标记](relative/family.md)给两独立维三方向。两方向全平面三点数逐阶消失，第二个还可保持磁维数 | X709、X673、X715、X717 | 在各阶实际展开及配对条件下用于全列选择失败的反设。尚未从 XY 排除此正式场 |

## 切口、隐藏荷和三能临界情形

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X719 | [两孔中面密度](density/hole.md)在非负量子切口下给 $C P(f)^{1/2}+C(r/l)^{8\gamma}$。[时移与同面配对](operator/annular.md)在非磁空间得单端 $4\gamma$ 次幂，$\gamma>1/2$ | X698、X693、[双接线](clock/double.md)、[切口分裂](clock/shell.md) | 任一磁聚点，先给两侧各一孔 |
| X720 | [半壁乘积](surplus/sign.md)、[多孔纠缠切口](surplus/plate.md)和[孔外控制](surplus/control.md)给丢失一片时的辨认误差。[磁压缩为零的真壁切口](twoleg/vanish.md)趋零 | X719、X693、X412–414 | 固定片数及分离比。未转到自由壁的相同范数 |
| X721 | [两孔独立重抽](clock/defect.md)落在真律零区的概率至多 $C_b(r_Dr_E/a^2)^b$，每个 $b<4\gamma$。可同时测可数多局部相位 | X719、X693、X500、X490 | $a$ 为两孔间隙。未证明整面标签消失 |
| X722 | [非磁物理荷下界](pairball/charge.md)为 $2\Delta_2>2$。[全物理荷的类空插入](copy/spacelike.md)跨场连续 | X691–695、[双切口尾](screen/pairflag.md) | 不动场，未排除三能临界层 |
| X723 | [体积律的可读部分](fixed/part.md)按正底射线取一完整物理荷。[等变球内点](pulserow/escape.md)使方向平均相对熵斜率至少为二。[双曲卷积](pulserow/hyperbolic.md)及[正跳过程](pairball/levy.md)实现抽象体积等式 | X701、X692、X656、X500 | 双曲模型不属 XY。体积饱和、保球对称和正热步本身尚不够 |
| X724 | [任意平衡标号的严格正核](oddgain/strict.md)和[有限带插值](oddgain/control.md)使去真空的内部单态齐次层仅首标量能在所有同步正读数上保持正号 | X659、X627–628、X600–601 | 未推出单个中性复磁词的同类结论 |
| X725 | [正侧壁稀有态的角动量系数](mask/fourier.md)受有界整数流测试控制，具有一致平移抵消 | X702、[簇号倾斜](clock/cosh.md) | 尚未排除该能级 |

## 单色有限检测、完整迹方向与正式余项

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X726 | [径向留数](screening/tangent.md)与[连续对称平凡](screening/discrete.md)使第一色磁矩检出全部对称维三方向 | X710、X712、X715、X692、X700 | 逐固定场，内部带号置换不变 |
| X727 | [半数格胞的首根簇](comparison/centroid.md)可用 $r+1$ 张同体积单色图，根簇重心比值检测全部 $r$ 个维三方向 | X726、X711、[插入](isolation/insertion.md)、[次数](isolation/grading.md) | 用同一小圆，由[简单性](hitting/simple.md)可取简单首根 |
| X728 | [真应力生成全部内部单态](pairsector/neutral.md)。[任一非恒定单态标量初级或真应力](pairsector/double.md)的全体分离点矩分别确定磁场 | X691、X695、X712、X659 | 不动场，按文中共同单位。未给跨场定量逆 |
| X729 | [对称核的正性与单重底层](fixed/cone.md)覆盖每个物理荷。[体积测度](fixed/mass.md)给临界荷的线性低带上界。[物理低带的正效果](pulse/effect.md)及[两孔投影](pulse/phase.md)可测局部稀有性 | X723、X691、X692、X721 | 余孔与控制圈依赖位置。尚未消掉全部隐藏荷 |
| X730 | **[完整物理空间的相对迹无范数损失](pairball/physical.md)**，因而[微小整轨每一刻都是峰](pairball/peak.md)，对数速度的各正阶导数一致趋零 | X722、X692、X663、X690、X715 | 近固定场的相对迹包络。仍可能是能量恰为三的非磁物理标量 |
| X731 | [正式弧的四点积分](relative/fourth.md)、[径向热谱](relative/heat.md)、[对称插入](oddgain/paired.md)和[交比的符号](oddgain/sign.md)给首方向的谱约束，含自旋二接触 | X718、X673、X627–628 | 假定有正式驻定弧。高谱尾可截去，未给谱排除 |
| X732 | [回拉的正向误差](weakform/defect.md)和[严格双向势](weakform/closure.md)给低于三的任意层权。[正式仿射扩张](multiplication/affine.md)把高阶弱势降回一次 | X708、X715–717 | 还差临界层权或排除一次仿射漂移，另需盒权与非消失 |
| X733 | [稀疏纯表](interior/pure.md)及[任意终端小位移](rayleigh/shift.md)可取[预定全部读位的树](rayleigh/tree.md)。[三角回路](sampling/loop.md)给错位的局部势校正 | X706、X671 | 需各自的匹配菜单，未消去整圈一次矩 |
| X734 | [菜单字母费用](guard/size.md)为负对数的固定幂。[单轴终点根条件比](hitting/root.md)必有长尾 | X706、X713 | 有限窗口逐值控制未给出全表控制 |
| X735 | [重叠](column/overlap.md)、[补偿](column/compensate.md)和[整表展开](column/hermite.md)给[几何递增报告](column/ladder.md)多项式费用。[双网](column/split.md)可分割 | X705、X684 | 稠密表另付体积指数 |
| X736 | [对齐单网](aperture/growth.md)、[相对熵](aperture/divergence.md)及[交换平方和](aperture/exchange.md)控制增读误差 | X705、X716 | 尚缺坏事件上的同阶闭合 |
| X737 | [跨场的单色有限表](screening/uniform.md)可用纯第一色基场多项式作系数一致逼近双色响应 | X726、X710、X722 | 一致下界还须排除整份三能方向隐入非磁荷 |

## 缓增割线的仿射性与几何低带响应

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X738 | [共同前缀](interior/switch.md)使[光滑核换表](rayleigh/switch.md)保持根总差的局部势等价类。[横切片](rayleigh/slice.md)可在带内改写稀疏叶 | X733、X670–671、X708 | 指定匹配通道及祖先矩。未将全部叶同时钉住 |
| X739 | **[共形 Casimir 方程](modulus/casimir.md)及[伸缩与旋转递推](modulus/angularshift.md)给 $\nu_j=\nu_0+jD_z$**，有界双向切向恒定 | X738、X708、X715、X672 | 用真实得分与四配置估计，不须预设单根有势。仍须去掉缓增斜率和识别不变项 |
| X740 | [扣除驻定多项式的补读](multiplication/chain.md)给各阶有号余项的大盒迭代。[补测的单位窗](column/unit.md)与[远端加权](guard/weight.md)缩小所需输入 | X716–717、X734–736 | 仍有矩阶损失，非任意远端给定 |
| X741 | [有限能带的实代数判据](relative/certificate.md)将三点二次式和四点有限部的共同零集的对径连通性化为奇齐次多项式和低能谱余量 | X709、X718、X731 | 还须取得所列严格不等式 |
| X742 | [类空缩点](copy/identify.md)与真磁欧氏插入一致。[实际无迹应力的散度差](pairsector/detect.md)和固定场的一次矩分别检出可见迹 | X728、X722、X663 | 对实际列使用相对迹条件，未检出非磁标记 |
| X743 | [多孔面靶](clock/strip.md)和[两组孔的条件熵](surplus/ribbon.md)控制共同标签。[正侧壁柱开两处短缝](twoleg/pillar.md)仍激活稀有能带 | X721、X725、X693、X702 | 先给孔隙条件。后者为稀有态反设下的必要条件 |
| X744 | [两段弦的递推](secant/flank.md)给[内在势时间模量 $8/15$](secant/holder.md)，[盘上两处向外的完整模变化](secant/average.md)按半径积分一阶相消 | X703、X676、X680 | 任一聚点，先取固定正几何 |
| X745 | [模生成元的强一阶](membrane/strong.md)、[两侧余量](membrane/collar.md)和[四角模读数](membrane/corner.md)支持[活动原子](membrane/turn.md)及[整圈多片替换](membrane/pass.md) | X704、X680、X681 | 多片替换按可见角非退化和端点条件。尚未覆盖整圈任意纠缠方向 |
| X746 | [补片滤取低谱](cofinal/filter.md)、[远端收缩](cofinal/event.md)、[预读后信息矩](cofinal/moment.md)及[远端量子扰动](selection/remote.md)给[条件信息的整带响应](cofinal/band.md) | X703、X681、X692、X693 | 不动场固定谱带上连续且短管尾可和，无需真空开缝速率。尚缺真实割线的共同梯度控制 |
| X747 | [对易因子的模四分之一范数](membrane/quarter.md)给两远盘信息 $O((R/d)^{4\Delta})$ | 一般标准包含，应用用 X695、X692、X656 | 远盘估计在不动场 |

## 单点换位、物理荷的局域场和罕见记录

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X748 | [首根的一点响应次序](hitting/response.md)及[原格单点换位](hitting/swap.md)给 W 等价判据，只读原首根的正弦与两格点的配对或换后余弦 | X711、X727、X710、X627–628 | 未排除有相反余量的长段 |
| X749 | [高阶核和根簇](screening/kernel.md)给[同一高阶累积量的有限表](screening/mask.md)，统一分开相距固定正数的不动场，逼近指定磁响应 | X726–727、X737、X730 | 首根导数在有隙片取，尚非原格步长单位 |
| X750 | [双热板](fixed/board.md)和[局部共形点场](copy/covariant.md)覆盖所有物理有限能态。[十方向 Ward](pairsector/conformal.md)及[跨场强图连续](copy/continuous.md)适用于整物理网 | X691–695、X712、X722、X728 | 逐不动场，跨场有限带按指定能量界识别 |
| X751 | [内部群分解](pairsector/internal.md)、[荷底严格正融合](fixed/fusion.md)、[非负核实现](fixed/bright.md)与[保球测度](fixed/weight.md)支持[远端转移](pairball/exterior.md) | X750、X729、X722 | 未排除非磁荷 |
| X752 | [两孔荷质量](pulse/weight.md)有 $c\,u^{2d_\chi}$ 下界和高能尾估计。[分离真角胞](operator/harmonic.md)给共同角谐波的对数衰减 | X721、X729、X692 | 后项保留胞间隙 |
| X753 | [双标记的角模](oddgain/matrix.md)、[运动径向参数](oddgain/moving.md)及[固定径向参数](oddgain/legendre.md)给逐自旋正性与高频应力首项 | X731、X627–628 | 尚未给出所需的低自旋四点约束 |
| X754 | [真实 Hellinger 余项](multiplication/hellinger.md)与[次指数盒权](multiplication/rare.md)把同阶逃逸限制在指数罕见记录。[独立块重抽](aperture/resample.md)和[强度平均](aperture/strength.md)给同阶收缩，[单位窗高秩](column/rank.md)可控 | X736、X740、X732 | 还须对坏路和块外条件作估计 |
| X755 | [各阶光滑换表](rayleigh/jet.md)、[一次矩谱](sampling/moment.md)和[单格平移校准](sampling/axis.md)及[仪器导数](sampling/derivative.md)给新的提升条件。[Casimir 右端与维三的周期配对](weakform/gap.md)在字母间隙恒定 | X738–739、X733、X715 | 周期配对尚未消去单个能量三投影 |

## 稀疏面片、漂移系数及整圈几何

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X756 | [漂移投影](modulus/driftindex.md)及[一次矩谱](sampling/vector.md) | X739、X755、X715 | 未证漂移为零 |
| X757 | [内洞到外部](armmotion/outer.md)和[双切环](armmotion/annulus.md)使跨层任意幂只差共同事件排除 | X614、X641、X627、[配分](stress/common.md) | 给定不动场 |
| X758 | [正壁短室](mask/bridge.md)及[镜像柱](pulserow/roof.md)可用[三面延长](twoleg/rectangle.md)比较 | X743、X702、X725 | 两柱事件未必含正质量镜像乘积 |
| X759 | [稀疏面片](operator/mesh.md)与[小面积开集](clock/scatter.md)可恢复磁记录，[互离多孔](surplus/spaced.md)有线性总相关上盖 | X721、X743、X693 | 未恢复整物理网 |
| X760 | [无限指定](guard/infinite.md)有远端幂衰减 | X734、X668、X622 | 逐层稀疏 |
| X761 | [双锥展开](copy/ope.md)、[跨时段荷](copy/segment.md)、[双权平衡](fixed/balance.md)及[单侧正锥](pulse/orthant.md) | X750–751、X729、X730、X701 | 须识别位置差 |
| X762 | [应力矩的条件刚性](pairsector/variation.md)及[单态上缝合](pairsector/sew.md)用纯应力及另加一对磁腿的响应检出维三单态 | X728、X715、X742 | 只测纯应力还差磁对能量图界、局域传递和远端向量上盖 |
| X763 | [统一扭度隙](oddgain/twist.md)与[扭度变换](oddgain/transform.md)给[高自旋谱窗的全秩负偏移](oddgain/shift.md) | X753 | 涉及后裔，尚未排除全部边缘方向 |
| X764 | [同弦圆盘](secant/crescent.md)、[内帽](secant/notch.md)给[径向正角测度](secant/radial.md)及[几乎处处全步长导数](secant/point.md) | X744–745、X703 | 任意聚点。尚未排除半径联合测度的奇异部 |
| X765 | [圆盘短管的多点接触](membrane/slice.md)、[平滑乘积](membrane/prepared.md)及[近三半阶的模余项](membrane/smooth.md)控制带远槽的形变 | X745、X747 | 依各文的能量域与间距 |
| X766 | [共同半径消去](cofinal/cancel.md)、[外部效果](cofinal/label.md)和[有限矩阵试验](cofinal/menu.md)把[分离楔](selection/wedge.md)及[正时距插入](selection/euclid.md)接到整套有号读数 | X746、X681、X704 | 正时距解析，尚无全空间积分驻值 |
| X767 | [弧管分步形变](membrane/flank.md)、[接触替换](membrane/collision.md)、[共用外测](cofinal/actual.md)及[三份菜单](cofinal/triple.md) | X765–766 | 固定原子数及分离条件 |

## 固定实正场的次序、四形式和高自旋谱

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X768 | [离散同心环的频率](hitting/frequency.md)与[一列点和一条线段的次序](hitting/ranking.md)给[固定半数图序列的正场判据](hitting/bias.md)。**W 等价于各探针的磁化名次比例收敛，也等价于其任意长移动平均趋同** | X710、X610、X624、X655、X711 | 场强为图上第一色磁和零场标准差的倒数。实际收敛未证 |
| X769 | [球面角帽](screening/cap.md)给全族共同的简单首根窗，半体积可保留，同一开片内可选检测表 | X727、X749、X659 | 共形不动场，未给原格进入该片的速率 |
| X770 | [四面体的闭四形式](weakform/tetrahedron.md)对伸缩和三次平移的维三读数给线性漂移。半径 $R$ 截断到有限闭形式的距离为 $o(R^{-4})$ 即足够 | X756、X739、X755 | 未从闭合误差取得距离估计 |
| X771 | [单项只读次线性个位置的精确通道](pruning/degree.md)保留补读，[对位置筛选](pruning/filter.md)给闭根的一份部分势及明确剩项 | X706、X671 | 每个终端固定柱的传回项可积出，预读补集仍会变化 |
| X772 | [真实次指数权](multiplication/gauge.md)、[重启后的增读](interior/reveal.md)及[外角的一枚软磁测试](column/test.md)控制大盒的能量和局部报告要求 | X754、X736、X684 | 尚未得任意外角的反向上盖及同阶非逃逸 |
| X773 | [稀疏位置的收敛展开](guard/polymer.md)给[固定稀疏表的强规格与判等](guard/cantor.md)，容许固定大间距 | X760、X614、[单格缩小](channel/character.md) | 表的覆盖维数可任意小。未由此表取得封闭的尺度更新 |
| X774 | [随机嵌套格片](operator/cantor.md)及[两份局部面记录的拼接](clock/pair.md)使不同点不能只落在维数过低的集合内。[多孔的联合扭转](surplus/twirl.md)按各孔半径比的 $4\Delta_2$ 次幂和控制信息 | X759、X722、X747、X743 | 前项在任一磁聚点。后项在不动场，限各处的局部对称 |
| X775 | [给定振幅的同向接线](density/submodular.md)具有次模代价。[两份偏心环](mask/twin.md)把异常质量送到同一半空间的六道缝 | X758、X698、X757 | 仍需在内洞图上恢复删键后的反向比较 |
| X776 | [平面后裔消去](oddgain/plane.md)、[首窗](oddgain/window.md)与[四级后裔](oddgain/strip.md)给[全秩三维初级的扭度重心](oddgain/primary.md) $6-192/(\pi^4 C_T l)+O(l^{-1-\gamma})$ | X763、X753、X627–628 | 充分大自旋的维三双标记首窗。未排除低层谱的退化 |

## 固定图列、欧氏全图与角势坐标

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X777 | [首根处的频率和](hitting/residue.md)及[半数图列的单点交换](hitting/sequence.md)使 X748 只用一列预定图 | X768–769、X748、X710 | 图外点及原图中占用点先定。未排反序 |
| X778 | [两套同心环的维三变分](screening/annulus.md)和[频率首项](screening/frequency.md)给[固定正窗的名次导数](screening/ranking.md)，可读[实际二进长段的步速](screening/dyadic.md) | X768、X726、X730、X737 | 选定微小非静止整轨和足够晚的原格段。不涵盖所有访问步 |
| X779 | [真实球面点场](copy/cylinder.md)与[等半径换序](copy/euclidean.md)给[任意欧氏球中的收敛展开](copy/fusion.md)，覆盖完整物理空间 | X750、X761、X691 | 共形不动场及分离配置。逐个有限能带有共同上盖 |
| X780 | [热板短边](pairsector/thermal.md)及[轮廓换序](pairsector/boundary.md)给[无权积分的局部 Ward](pairsector/linearward.md)。[有限缩放比](pairsector/split.md)控制分裂真空上的远移 | X750、X762、X728 | 仅用应力积分判等还须证明磁对的能量图范数界 |
| X781 | [局部读数的物理实现](pairball/purify.md)给[径向展开](pairball/radial.md)。[壁振幅](pairball/wall.md)与[两壁混合](pairball/mix.md)在 $d_\chi<3$ 时要求向内分位数增长 | X751、X779、X722、X694 | 须有局部自由壁一阶上盖。未统一各格距分位数 |
| X782 | [小盘测量制备](surplus/prepare.md)可到任意幂，[相位稀疏逼近](fixed/sparse.md)有探针代价。[稀网预读](operator/twin.md)有两壳幂界 | X774、X747、X751、X693 | 前两项于不动场。两壳允许指定稀网 |
| X783 | [分层筛选](multiplication/sieve.md)与低次数回拉交换。[稀疏整盒](guard/packet.md)可保留任意深度历史 | X771、X773、X732 | 若各层有共同有限半宽可得势，一般指数尾仍有损失 |
| X784 | [每阶 Appell 配对](relative/appell.md)均消去相应投影。[真面两侧](modulus/seam.md)及[交叉报告](rayleigh/wall.md)把 Casimir 差化为跨面项 | X756、X770、X738 | 尚未得到有号尾控制或贴面局部化 |
| X785 | [正剂量补偿到整张高斯表的模量](aperture/modulus.md)给两种步长的定量关系 | X735–736、X754、X740 | 尚用整表导数包络。未给相对定长坐标 |
| X786 | [两个守恒塔](oddgain/light.md)在[中性及二荷磁对高自旋](oddgain/magnet.md)的初级扭度中给不同首项 | X776、X627–628 | 共形不动场，不要求单重 |
| X787 | [半径差的绝对连续性](secant/density.md)排除奇异部，[逐角频率](secant/harmonic.md)控制径向正则性。[跨边小盒](secant/state.md)与[临界指数核](secant/kernel.md)给角势的单侧局部变分 | X764、X766、X703 | 任一聚点。仍需掌握跨场曲线 |
| X788 | [短管二进合并](membrane/binary.md)允许[活动原子成团](membrane/cluster.md)。[模带](membrane/band.md)与[空间差集](membrane/difference.md)提供无 W 的小量 | X745、X747、X767 | 重叠时保留联合真空均值，先定原子数 |
| X789 | [无穷远的标量投影](selection/far.md)定义[有号熵读数](selection/valuation.md)。[重叠窗口](selection/primitive.md)及[两份补片](selection/dual.md)将两处变化传回单片 | X766、X746、X692 | 单片取 $d>2$ 标量初级及直线圆弧图形。未使用单片裸熵 |
| X790 | [矩阵槽增读](cofinal/tower.md)和[跨场共同阶数](cofinal/slot.md)使[可和割线](cofinal/slope.md)给[固定矩阵坐标的一阶势逼近](cofinal/coordinate.md) | X767、X681–682、X746 | 在同一伪距离下，还须取得实际方向的一阶配对 |

## 磁名次的精度、物理荷的消失和实际割线

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X791 | [扣除零场卷积](hitting/smooth.md)及[名次读出](hitting/precision.md)给磁维数差的任意 $1-\epsilon$ 次幂上界 | X768、X695、X692 | 以一枚平界附近的共同名次误差计。探针取距随误差改变，还须控制原格收敛 |
| X792 | [有限能带范数](oddgain/uniform.md)与[近守恒排除](oddgain/short.md)给跨不动场的[扭度及重心估计](oddgain/common.md) | X776、X786、X761 | 逐种外腿和所列窗口 |
| X793 | [局域初级选择](oddgain/selector.md)及[非磁荷的两个通量](oddgain/charge.md)证明**完整物理空间的[整数自旋守恒初级](oddgain/physical.md)只有角流和应力** | X627–628、X750、X695、X722 | 自旋至少一。没有排除非磁标量 |
| X794 | [荷乘积的能量上界](fixed/growth.md)给[有界底能的荷与极限商群](fixed/quotient.md)。[一枚迹及磁词](pairball/reach.md)张成该迹所到的每一个完整物理荷 | X751、X779、X730、X692 | 商群用各行不动。后一项在给定不动场 |
| X795 | [面上振幅分档](pulse/packet.md)及[实际相对迹热板](pulse/slab.md)给相乘前后两个质量指数的差至多一 | X730、X761、X750 | 可用于趋向不动场的非静止行，尚未确定实际正质量指数 |
| X796 | [三次荷真空振幅](fixed/ratio.md)按正比例截取后有唯一共同首项，方向为该荷正底态在单位球的体积平均 | X795、X751、X723、X761 | 各行均不动，该荷在极限子群上平凡。各荷的单位还未与迹速度等同 |
| X797 | [相邻 Schur 补比值](copy/ratio.md)检测持续磁能级，[固定纤维的降维](copy/slice.md)至多用可见秩减一份磁矩 | X695、X715、X692 | 共同磁维数，定性割线非消失和一条非零能级约束 |
| X798 | [相邻层均方费用](cofinal/cost.md)与[固定矩阵匹配](cofinal/response.md)给角势的实际割线和驻值检验 | X790、X746、X766 | 同权反复计算旧信息，所控方向自动为零。非零方向须改权或改用单级增量 |

## 微小整轨的三次底荷与真实局部仪器

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X799 | [逐行有界的真角标记](pairball/marker.md)及[全部时刻的中位数](pairball/median.md)给**微小非静止整轨中每一相对迹所见的额外物理荷都以三为底能，且该分量是唯一正底态的倍数** | X794、X781、X730、X750 | 仅限整轨趋于同一不动场。仍有三次项 |
| X800 | [母盒中心平均](pulse/cube.md)及[真实平面振幅](pulse/lower.md)给单侧下界，[远端测量](pairball/faithful.md)控制严格外部 | X799、X795、X781 | 用临界荷的中心分位数条件。未给全面等式 |
| X801 | [分离球的绝对矩](fixed/joint.md)给[不同荷振幅的比较](fixed/triangle.md) $t_{\alpha\beta}\lesssim t_\alpha t_\beta$ | X796、X794、X751 | 各行不动，非平凡两荷相乘的底能恰为三时比值趋零 |
| X802 | [角流通量](oddgain/internal.md)给所有物理荷同一内部转角，无附加相位。[高自旋首窗](oddgain/scalar.md)适用于物理标量及三次正底 | X793、X792、X779、X751 | 共形不动场，守恒初级还对每个固定正自旋有跨场严格隙 |
| X803 | [径向图上界](pairsector/compact.md)只需[一对反足磁腿](pairsector/antipodal.md)的[双端留数](pairsector/blocks.md)有多项式带间界 | X780、X762 | 该增长率未证。[应力二点系数](pairsector/coefficient.md)与[首中性标量互换](pairsector/epsilon.md)给无条件的响应检验 |
| X804 | [有界生成元](copy/column.md)跨场强星，按[有限矩阵](copy/rate.md)与[径向时间窗](copy/rapid.md)能在固定词上取任意负幂误差 | X750、X779、X692 | 逐场标记物理球谱基，需群作用和三点数据 |
| X805 | [局部词](cofinal/word.md)及[逐级严格正](cofinal/branch.md)给[固定线性仪器](cofinal/select.md)。[下降权重](cofinal/weight.md)修正旧读数的重复费用，保留高于一次的误差 | X804、X798、X790 | 仍缺跨尺度的真实词差商和短臂费用 |
| X806 | [盘模径向导数的强连续](secant/family.md)给[完整迹方向上的两槽值](secant/trace.md)。[同心环的模边值](secant/cocycle.md)约束不同厚度的互信息梯度 | X787、X730、X746 | 完整范数未排除三次底荷 |
| X807 | [类空折面的分隔](selection/bridge.md)及[有号标量读数](selection/sheet.md)给[固定边界的内部不变](selection/deform.md)。[整圈合并](membrane/many.md)可增加到 $h^{-a}$ 片，$a<1/8$ | X789、X788、X746 | 需严格类空，前项为能量高于二的标量 |
| X808 | [同顶点双曲面](membrane/hyperboloid.md)上的[无穷远响应](membrane/mark.md)在[去截角](membrane/unclip.md)后为 $O_\epsilon(u^{1-\epsilon})$ | X789、X807、X746 | 仍需固定宽高比双曲面与单盘的识别 |

## 整面线性磁迹生成和一份静态场的轴点检验

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X809 | [硬核稀网](operator/cantor.md)及[保留外环的局部恢复](clock/fence.md)配[两端条件信息](operator/twin.md)，使稀窗的[共同角转动](operator/shift.md)保留局部相位 | X774、X782、X747 | 转动须满足能量或共同速度条件 |
| X810 | [分离小盘的低带代价](surplus/soft.md)和[单侧概率表](clock/proxy.md)给[低带生成判据](clock/thin.md)，另可用[有限盘内表](operator/spectrum.md) | X809、X782、X692 | 不动场，只需覆盖盘角径向投影到 $\Delta_2(1-\Delta)/(2-\Delta_2)$ |
| X811 | [平面应力](operator/normal.md)、[所有偶阶法向磁后裔](oddgain/normaljet.md)和[远移反射面](operator/mirror.md)给平面磁词覆盖能量低于 $\Delta_2$ 的盘角投影 | X793、X695、X779、X627、X719 | 每个不动场，无需排除高阶共振 |
| X812 | **[整面和球面磁芽等于线性磁迹生成的事件域](clock/trace.md)**，从而两侧在给定线性磁迹后条件独立 | X810–811、X614、X656 | 不动场的磁真律。局部开框可保留任意正宽外环 |
| X813 | [全格一份固定正场的轴点磁化](hitting/static.md)给 W 等价的长段频率检验，也可只保留比较位 | X768、X710、X610、X361–368 | 所施场用零场二点定标，未证实际稳定 |
| X814 | **[固定非负场，无需零场标定](hitting/schedule.md)**。用[同几何小盒的交错和](hitting/contrast.md)，只读 $2^n e_1$ 处普通磁化，W 等价于所列有界比值不出现阈值两侧的反复长段 | X710、X610、X624、X361–368 | 任一阶先定精度与分组。还须排除反序 |

## 真实更新的次数、过渡区和有孔四循环

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X815 | [稀疏整盒预测](guard/probe.md)及[共用外壁的鞅](guard/root.md)给读取 $D$ 份真实相关字母的 $O(\sqrt D\,a_{NR}/a_R)$ 界。[固定预抽位](guard/draw.md)达到正通道所需的次数幂 | X773、X706、X694 | 按给定共形片，$h$ 为基点磁维数，单步 $O(b^{2h})$ 个位置 |
| X816 | [逐计划为正的低次更新](guard/polar.md)同时做到单步总次数 $O(b^h)$、实际抽位数 $O(b^{2h})$ | X815、X771、X783 | 字母单项的次数和所有实际读位数不同。有号展开的绝对和仍待控制 |
| X817 | [正稀疏律](guard/pin.md)及[非平移一致的正通道](guard/shift.md)给跨全部格距的判等表 | X773、X614 | 前者更新允许有号，后者是一张位置移位，未得紧性 |
| X818 | [稀有得分的离散能量](interior/trap.md)与[整块增读史](multiplication/block.md)把多项式折扣近峰的逃逸限于概率 $e^{-cN}$ 的事件 | X772、X736、X670 | 须有相应后继与祖先控制。能量判据用二阶，逃逸阈值用任意 $p>1$ |
| X819 | [任意外角的单轴改号](aperture/semicircle.md)及[逐次数正半定化](aperture/gram.md)，[热方程](column/heat.md)与[附加信号](column/extra.md) | X785、X772、X754 | 前者仍留一色的配分比。后者需坏路径的局部条件界，允许加少量双色报告 |
| X820 | [按父格改名额](sampling/branch.md)、[互不包含的超额格](pruning/witness.md)与[周期平均](multiplication/cycle.md)给仿射项的稀疏表达 | X783、X756、X771 | 固定位置数的终止形状可消去，未能取所有位置 |
| X821 | [随机边带的局部势](sampling/border.md)以 $O(R^{-1+\epsilon})$ 的根误差逼近二阶实际输入 | X670、X772、X754 | 剩余项可压到对数厚的边带，尚未取得三次权 |
| X822 | [消矩表](relative/difference.md)及[读出变分](relative/readout.md)给所有阶恒等式。[两场过渡区](weakform/transition.md)、[大支撑层](weakform/mismatch.md)及[单磁腿积分](weakform/leg.md)给不同的漂移检验 | X784、X756、X738 | 局部混合场层矩有足够多项式权可消去漂移。未证该权 |
| X823 | [一次传感器微分](rayleigh/commute.md)及[双球](modulus/balls.md)化到[固定平面](modulus/flatten.md)。[单侧边沿](rayleigh/flux.md)和[两种展开之差](rayleigh/balance.md)恢复同一个维三投影 | X784、X756、X738 | 该次交换给恒等式，未给新的零关系 |
| X824 | [有孔整块的四循环](comparison/star.md)以任意小于盒宽的块代表计算维三漂移，余微分只付无孔环宽的指数尾 | X770、X738、X670、[星形链](sampling/star.md) | 仍需填充的范数和末端空缺控制 |

## 单盘标量响应、谱界与相邻比值

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X825 | [同一正场相邻轴点的比值](hitting/minimal.md)只看有限小段是否重现。W 等价于这条序列的平移聚点只含一个极小集 | X813、X710、X610 | 施场用零场二点。未从原格证明唯一极小集 |
| X826 | [半和差上的外积](surplus/wedge.md)与[相反剂量](surplus/double.md)给每个整数荷 $k\ge1$ 的严格谱界 $2(L_k+M_k)>L_{2k}+d_\varepsilon$ | X793、X659、X627、[半和差](report/wire.md) | 不动场的磁层，$L_k,M_k$ 是前两能量，按重数计 |
| X827 | [单只小盒](fixed/test.md)检验额外荷的真空振幅是否有全面等式 | X799–800、X796 | 仅以三为底能，待证反向 |
| X828 | [两场的交织差](copy/compare.md)控制有界局部仪器的 Bures 距离，[有限带误差](copy/seminorm.md)在差商中也有任意幂 | X804、X805 | 需负阶弱型上界和保真空的收缩，尚无全局相对坐标 |
| X829 | [公平标号信息](cofinal/binary.md)的[二值读数加强](cofinal/inertia.md)给条件互信息差 $O(\sqrt{t\lambda}+t\gamma)$。[短臂判据](cofinal/growth.md)及[条件槽统一化](cofinal/uniform.md) | X805、X746、X790 | 须有相对序控制和新增标号信息上界 |
| X830 | [盘模半周期与标量轴](secant/axis.md) | X806、X750 | 同心环响应以 $O_\epsilon(h^{1/2-\epsilon})$ 接到无穷远标量投影，常数项未自动消去 |
| X831 | [双曲面圆盘](selection/hyperbola.md)及[分层窄环](selection/zero.md)给**单盘无穷远标量响应为零** | X807、X789、X808 | $d>2$ 的标量初级，要求时间反射实与盘模共轭固定 |
| X832 | [局部共同解析](membrane/chart.md)、[圆盘公式](membrane/analytic.md)和[反演延伸](selection/centre.md)给**单盘标量响应在所有正时距消失** | X831、X789、X766 | 加楔模共轭实条件。覆盖能量三的磁实单态，尚未消去短管及跨场差商 |

## 无外场的内在热方向和真键判据

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X833 | [同温度两端与正插入](../../../phase-diagram/work/scalar/orbit.md)、[外端作用](../../../phase-diagram/work/scalar/remote.md)、[同步行列式](../../../phase-diagram/work/scalar/determinant.md)及[一次方向差](../../../phase-diagram/work/scalar/vector.md) | X624、X659–660、X514、[相图 H191–H207](../../../phase-diagram/RESULT.md) | [阈值相等](../../../phase-diagram/work/scalar/threshold.md)为相图方向的研究证明候选。下游只用有限尺度的反证 |
| X834 | [真键相对幂](../../../phase-diagram/work/scalar/power.md)及[任意固定中性余弦的严格正系数](../../../phase-diagram/work/scalar/local.md) | X833、X659、X660、X610 | 来自相图 H209–210，全尺度成立。在任一不动聚点上已有真键定标 |
| X835 | **[内在热方向和连续尺度比](comparison/thermal.md)**。真键可在所有聚点用缩小的角对替代，包含非固定整轨 | X834、X624、X659、X660、X411–413 | 球外预测强二阶，角对在靠近不动场的内端起步。尚未将连续尺度比写成单一幂 |
| X836 | **[零场真键偶数点矩的 W 判据](comparison/bond.md)**。单个方向、同一两键定标，任一非恒定中性余弦亦可。每份磁聚点给出所有分离真键矩 | X835、X728、X711、X610 | 仍需排除同一读数在某个阈值两侧反复形成任意长段 |

## 平面开片的线性磁迹与静态场的短段重现

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X837 | [独立两副本的和场](operator/replica.md)生成交换偶部，从而[平面磁词生成法反射偶的整个磁径向空间](operator/fold.md) | X811、X728、X812、X750 | 共形不动场，反射是所在平面的空间反射 |
| X838 | [只在框内读稀网](operator/escape.md)与[后验的大协方差门槛](surplus/posterior.md)使镜像信息和大协方差概率有严格超一次幂 | X809–812、X693 | 不动场可取任意 $b<2\Delta$，后验门槛先固定 |
| X839 | **[任意平面开区的局部磁角事件域由本区线性磁迹生成](clock/atomic.md)**。物理空间上的片内角乘子也同样生成 | X838、X810、X812 | 在每份不动场上都不需外环。尚未排除额外物理荷 |
| X840 | [物理时零磁迹](oddgain/slice.md)及[正底场穿面](oddgain/touch.md)给共同一阶极限 | X751、X779、X812 | 整组有限磁乘积余项 $O(t^{2-\Delta})$，独自移动为 $O(t^{2-2\Delta})$ |
| X841 | [多个同向正场盒](hitting/pin.md)有不动场的硬钉极限，[公共远场中的小盒差](hitting/ambient.md)保留连通矩系数 | X814、X614、[硬壁](screening/wall.md) | 先定互离几何，按本地单位使场强趋于无穷 |
| X842 | **[无标定静态正场的相邻比值判据](hitting/odometer.md)**，W 等价于任意两晚期长段内能各找到一段相近的短段 | X841、X825、X814、X710 | 若失败，有连续统多个两两不交的极小集。还须证明实际重现 |
| X843 | [缩盘上的相位转移](oddgain/swap.md)用两份只在小盘内不同的记录给测量局部相位的误差下界 | X782、X751、X812 | 若有额外物理荷，所给下界限制有噪磁报告的逼近速度 |

## 双切环的定向、正交镜面和临界振幅

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X844 | [薄缝的正幂比较](mask/slit.md)及[真样本选缝](mask/scan.md)给宽 $h$ 删缝的奇异质量上盖 $O(h^{4\gamma-1})$，$\gamma>1/2$ | X775、X757、[同图多臂](density/forest.md) | 该幂对给定位置严格超一次。随样本扫动时少一幂，仍未排除固定宽度的奇异项 |
| X845 | [两组相反号的合并](density/opposite.md)、[有限锚](density/anchor.md)和[近壁方向](pulserow/tower.md) | X775、[固定振幅](density/ratio.md) | 在一色两向均不通处，另一色远端强迫的两部分同时可用。未共同分配其余点 |
| X846 | [强联系的闭等价](twoleg/link.md)和[实际开簇接触](pulserow/carrier.md)给[奇数号响应比的零长度像](pulserow/ratio.md) | X845、X719、[未接线端](density/bare.md) | 双臂集上每个非单点类都在一枚实际宏观簇上。尚缺零响应集附近的分配 |
| X847 | [只计过远端的回路](armmotion/cycle.md)，[逐根抽取](armmotion/tag.md)及[保留另一色](armmotion/mixed.md)给[随机稀疏组](armmotion/packing.md)。[增振幅重采](armmotion/update.md)让对色接线脱离一 | X845、[同时退火](clock/double.md)、[开迹](risk/jointarms.md) | 联合估计须组间足够分离且局部覆盖幂低于 $2\gamma$。重采只在全正参考下直接保序 |
| X848 | [有隙删键的物理制备](twoleg/outside.md)在空间镜正时无需反向矩。[两个正交镜面](twoleg/corner.md)允许半侧与另一段镜面合读 | X781、X693、X757、[楔反射](cofinal/mirror.md) | 两个方向仍需余量，未到一般两整层 |
| X849 | [临界振幅的长方体饱和](pulse/shape.md)及[反向壁读数](pairball/reverse.md) | X800、X827、X799 | 固定长方体形状。尚缺有正质量的同档事件 |
| X850 | [缺量的热过度性](pairball/excess.md)及[同一档的时间区间](fixed/interval.md)给升到截幅等式所需的条件 | X849、X827 | 还需排除不伴随小盒标记的退出等情形 |

## 单盒换元和有孔表的初始补全检验

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X851 | [确定子格的低次正更新](guard/ladder.md)保留逐档补读，真实读位数 $O(b^{2h})$ 和总次数 $O(b^h)$ 同时达到 | X816、X706、X671 | 逐基点 $h=\Delta$。补读对数势无此次数保证 |
| X852 | [再抽真样本](interior/ghost.md)、[大值截断](interior/cap.md)和[向祖先传递](interior/transfer.md)把二阶大盒非逃逸约为一只固定检测盒 | X818、X670、X772 | 仍需在任意三份外角下对同一局部读数作一次条件概率换元，使坏标记概率充分小 |
| X853 | [低能测试](column/low.md)、[反向热流](multiplication/backward.md)及[少量双色补测](multiplication/auxiliary.md)有同阶估计 | X819、X818、X771 | 实际单色核或局部条件稀有。两侧不同后验仍须转移 |
| X854 | [径向双路的交叉访问](column/touch.md)与[伸展指数障碍](column/crowd.md) | X819、X361–368 | 非负费用至少 $\exp(c\Gamma_L^2/L^3)$，无场原交叠项也可过大，需另取有号结构 |
| X855 | [宏格路径计数](sampling/macro.md)允许 $O(\log N)$ 次换表后 $O(\log^3N)$ 个空缺。用[六份同域表的一次交错补全](weakform/six.md)也足以消漂移 | X824、X738 | 一般换表需几何和分隔相配。六份条件平均的次指数逆仍待求 |
| X856 | [连续补孔的升降式](relative/refill.md)与[少数候选的条件投影](relative/gram.md) | X824、X855、[星形消孔](sampling/erase.md) | 未取得任意已读表下的逆界和例外概率 |
| X857 | [四区管口](screening/pipe.md)、[私有补位](modulus/proxy.md)及[逐块路径的几何限制](screening/prism.md) | X824、X770 | 不论改读次序，总有一个候选项不能用完整实测环分隔。尚有密度与相消的可能 |
| X858 | [局部能量乘子](pruning/capenergy.md)与[单磁腿的对数平移](weakform/logleg.md) | X822–823、X784 | 前者还留远区与常数项。后者只给带交换项的零式 |

## 从分离磁矩到仪器及普通标量的整圈驻值

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X859 | [磁点的负阶数据距离](copy/magnet.md)下，[固定磁仪器](copy/readout.md)在 Lipschitz 半范数中可用普通分离磁矩线性逼近 | X828、X804、X805 | 磁空间无需等于物理空间。逼近作用于磁仪器 |
| X860 | [相邻负阶比较](copy/gauge.md)及[磁窗低带定标](copy/calibrate.md)给高能逃逸的必要条件。[真实矩阵斜率](copy/motion.md)保留可能分裂的能簇 | X859、X797、X728 | 前者在磁谱稳定片。后者用共同磁维数及所列真实割线输入 |
| X861 | [楔测试](cofinal/wedge.md)、[正欧氏时距](cofinal/euclid.md)及[实际分片的实时间延拓](cofinal/real.md)给各级标量响应。[条件槽精度](cofinal/margin.md)允许同时保留外部模估计 | X829、X805、X766 | 固定分隔几何，跨片边缘须另证 |
| X862 | [共同时间平移](cofinal/time.md)允许有限测度跨零时距积分。[势的一次磁矩近似](cofinal/magnet.md)保留逐级下降权 | X859、X861、X805 | 后者需磁空间完整。仍须控制实际割线的条件信息费用 |
| X863 | [局部台阶](selection/saw.md)、[两端截角](secant/flip.md)与[同心交替图](secant/tooth.md)使近圆响应为 $O(h^{1+1/128})$ | X831–832、X807、X746 | $d\ge3$ 的所列普通实标量，无穷远或实类空远端 |
| X864 | **[短弧管首导](membrane/tangent.md)与[整圈驻值](secant/stationary.md)给普通实标量的整圈一阶响应消失** | X863、X832、X746 | 先取固定正时距或无穷远，短管为 $O_\epsilon(h^{3/2-\epsilon})$。未传至一般两场实际差商 |
| X865 | [球柱低频](pairsector/geodesic.md)与[类空图交换子](pairsector/flux.md)给[局部时间荷的一次能量界](pairsector/weight.md) | X750、X793、X728 | 共形不动场的磁空间，取有限能带间配对 |

## 全转移动量、磁场酉门与一色平面

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X866 | [低频还原](pairsector/transfer.md)给出[平直时空应力一次界](pairsector/linear.md)，$\|T(F)\xi\|\le C p(F)\|(1+H)\xi\|$ 和同阶二次型界，局部酉实现全部物理荷的共形运动 | X865、X697、X793 | 伸缩不动场，紧支光滑实时间窗。不要求换用反演后的能量 |
| X867 | [逐腿分摊近点损失](copy/cluster.md)与[小窗制备](copy/packet.md)将额外损失限至 $r^{-8m}$，与腿数无关。[磁词标定的有限三点](copy/holder.md)和[低标签的全能量点场](copy/operator.md)达到 $1-\epsilon$ 次差商控制 | X859–860、X804 | 后两项需相应磁能带稳定，允许图阶依赖精度，后项按取链前的距离 |
| X868 | **[任多磁场酉门](comparison/gate.md)** 的输出 Bures 距离至多 $C d_m^\circ p(1+p)^{8m+4}$，有界费用的全部读数在差商范数中相对紧且由有限普通互离磁矩共同逼近 | X859、X867 的热界 | 任意辅助维数，$p$ 为时间窗到 $2m+10$ 阶总费用。可变磁维数，不需谱带稳定 |
| X869 | [局部二荷费用](surplus/return.md)、[半盒与整面比较](surplus/inside.md)使[任一聚点的稀网恢复](clock/limit.md)撤去外环 | X839、X812、X411–418 | 恢复开片磁角。一般聚点上尚未将线性迹与磁角认同 |
| X870 | [类时面截痕](operator/timelike.md)给反射与额外紧群的共同不动元。**[单实色平面判等](operator/plane.md)** 只需一张平面内任一维数大于一的点集上的第一色互离磁矩 | X837、X839、X728 | 比较两份伸缩不动场。可改读任一有限二点能量正测度上的一色迹 |
| X871 | [平面一阶留数](operator/linear.md)的两端反对称作用和切向应力插入消去 | X866、X837、X763 | 假定维三标量初级给出的全部平面磁矩一阶响应消失 |
| X872 | [等时迹的局部读法](clock/drift.md)逐样本消去任意局部可积加性扰动，独立副本加同协方差高斯噪声时分出每档正权重的总和 | X839、X812、[严格二荷间隙](pairball/charge.md) | 伸缩不动场，逐固定系数表几乎必然。同系数副本未拆开 |

## 有限能态上的真实梯度与静态磁化比

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X873 | [横截缝的分支代价](membrane/pinch.md)和[外部低带制备](membrane/cycle.md)给出任意低于 $L$ 的单位向量的[相对熵及条件信息上盖](selection/energy.md)，各为 $O((1+L)^3)$、$O(w^{-2}(1+L)^6)$ | X861、X697、X787 | 有横截宽度 $w$ 的有界几何，普通相对熵无需横截口。允许完整物理荷 |
| X874 | [负阶径向极限](cofinal/distribution.md)在每个 $m>3$ 同时恢复实际仪器、删缝和盘模四分之一次幂梯度，[整圈投影](secant/jet.md)在所有指定普通标量子表示上为零 | X873、X864、X861 | 后者取整圈共同转角平均及固定带投影，$d\ge3$ |
| X875 | [欧氏远端](cofinal/far.md)、[单片时间带](membrane/right.md)、[短角平均](membrane/temporal.md)与[共同实时间 Cauchy 平均](selection/poisson.md)将整圈消去传至全欧氏半空间积分 | X873–874、X862、X864 | $d\ge3$，有界径向权，Cauchy 核先定正宽。两场差商仍须处理时间生成元变化 |
| X876 | [远近探针商](hitting/quotient.md)和[单面推进](hitting/slide.md)给[晚期段值域的极小集判据](hitting/range.md)与[几乎处处步长的区间判据](hitting/interval.md) | X842、X610–614 | 一份原格静态正场，后者的极限集或上盒维数零，或含区间 |
| X877 | **[完全指定的正场布置](hitting/countable.md)** 下，一列轴向相邻磁化比的聚点集或可数且只在一聚集，或在一的两侧任意邻域内含区间。前者等价于 W | X876、X841、X842 | 允许 $z_n=n^{20}e_1$ 与 $H_x\le C(1+\vert x\vert)^{-2}$。尚未排除后者 |

## 单远盒与完整物理空间的判据

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X878 | [单调重采](armmotion/update.md)配[两色区间](armmotion/interval.md)、[联合像面积](pulserow/image.md)和[线阈值](armmotion/seamline.md)，另有[细分树剪枝](density/prune.md) | X844–848、X775 | 阈值遗留零维紧集，每一点至少一色无远处强伙伴 |
| X879 | [空间无界带](twoleg/strip.md)与[单边无界镜面的绕行](pulserow/detour.md)给一侧删弱的稀有事件比较。[自由参考的二阶密度](density/mirror.md)、[局部一阶试验](density/reset.md)允许量子读数 | X848、X757、X693 | 原格无需 W。正侧读数可联合任意大固定镜面，未控制整面尾的相对影响 |
| X880 | **[只需一只远盒](twoleg/space.md)** 的跨面检验即推出所有磁聚点的完整物理空间等于磁空间。另可将[偏心六片移入正角](mask/quadrant.md) | X879、X775、X781 | 条件。负侧改用截短镜面核时，固定截断下绝对小量不足以保留原图的零极限 |
| X881 | [球面赤道的共同二值记录](twoleg/belt.md)与[单极帽消去](mask/cap.md)给额外物理荷的必要条件 | X839、X499、X697 | 不动场。尚未同时删去两个极帽 |
| X882 | [消去尺度步的慢分量](surplus/drain.md)给[有限磁迹预测镜像盒](surplus/bank.md)，仅用对数多个平面线性窗的三角多项式，所有固定阶余量至多 $C_{\lambda,p}M^\lambda(b_D/b_s)^2$ | X837、X624、X412 | 观测模去空间法反射，各中间尺度需可用有限表。沿任一聚点有足够小的区间满足 |

## 真实四循环的局部补全、慢谱与球面闭链

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X883 | [选择一份历史的退档能量](multiplication/stop.md)按候选数目的对数付费 | X852、X783 | 增强时固定弱端选择。末端的平方增量待压到小阶 |
| X884 | [有限空隙点](modulus/finitepole.md)和[球面共同表](interior/sphere.md)给出[留掉四个位置](modulus/omit.md)的第五字读数及[反对称成对分解](modulus/pairfill.md)的充分条件 | X855、X824、X857 | 所需分解有代数解，尚缺次指数费用 |
| X885 | [共形链的连通部分](modulus/current.md)在插入点附近指数局部化。[未微分位置的乘法](modulus/bracket.md)给撤值边界的差式 | X884、X770 | 仍需高次删位控制和逆的局部性 |
| X886 | [整字重抽与单点热浴之和](pruning/refill.md)都有至少 $c/(1+nR^2)$ 的谱隙 | X855、X822 | 固定不动场，半径 $R$ 内 $n$ 位正底光滑表。只给普通零和密度的填充 |
| X887 | [逆凸输运体积](guard/volume.md)与[高斯表的准确联合读出](guard/wick.md)将六字检验接到[闭四形式](screening/hodge.md)和[保方差单纯形](screening/simplex.md) | X884、X822、X857 | 漂移非零迫使外微分常数指数小。高斯补全尚缺五向量矩 |
| X888 | [远块补锥](rayleigh/cone.md)、[多层细分](sampling/refine.md)与[公共质量](rayleigh/accept.md)只比较固定数量条件核。[短闭链截断](rayleigh/atomic.md)允许伸缩指数密度尾 | X824、X855 | 未读完整环的远块仍需尾界，后一项需短原子分解 |
| X889 | [三球面平移闭链](rayleigh/group.md)配[共形平均的真实谱隙](sampling/action.md)给[伸缩端面的中位数截断](sampling/median.md) | X888、X610–614 | 仍需远块的失败尾和局部三余链的读数 |
| X890 | [四个内锥和一枚外环](weakform/sector.md)的相消条件。漂移非零则[局部热浴的慢谱](relative/bath.md)在至少多项式概率的内盒条件下有多项式权重 | X855、X857、X824 | 尺度 $1-D\lesssim(\log N)^4/N^2$，尚未排除该谱 |

## 单色迹的检测、强源球柱与空环逆密度

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X891 | [白表独立稀释](aperture/thinning.md)传到两份原格律的相对熵、平方 Hellinger 距离和[同阶高矩](aperture/power.md)。另有[逐次数条件 Poisson 表示](column/fock.md) | X819、X853、X772 | 给定公共资料后逐块加噪，保留率与精度比同阶 |
| X892 | [已知一色的横向矩](column/cross.md)和[双色同窗的逐值比较](column/abel.md)给出[反号擦除](column/erase.md)、[无向角](aperture/axes.md)和[无向报告密度矩](aperture/even.md) | X891、X819、X785 | 预定两侧矩阶后取足够小的固定增益，余每块一枚反号 |
| X893 | [逐格选轴](column/axis.md)、[一位阈值](aperture/ridge.md)与[任意秩共同选轴](column/panel.md)给[分档单轴](aperture/frame.md)比较 | X891、X892 | 保留方向，可限同一窄角内，尚未统一所有块的选轴 |
| X894 | [直边相位抵消](oddgain/line.md)可有[任意强线性源](oddgain/twistline.md)，给[信号数及白噪声下界](oddgain/coding.md)和[整板高矩](oddgain/array.md) | X839、X697、X499 | 不动场中若有额外物理荷。热压缩的能量阈值随直边变细而发散 |
| X895 | [保持单色的荷子群](oddgain/onecolor.md)与[由一色定位另一色的稀疏位置](clock/other.md)，后一色的条件二点支持于维数严格小于二的随机集的平方 | X839、X812、X499 | 不动场。只给另一色加固定强度白噪声即可恢复磁角。未得到任意窄带能以低维读数恢复 |
| X896 | **[三次单态的平面响应](operator/jet.md)及[单实色平面同核](operator/axisplane.md)** 的零空间与三维双色点矩相同 | X871、X870、X715、X837 | 后者的内部对称只需带号置换。仍需从实际差商取得这类初级响应 |
| X897 | [球面磁窗的一侧热界](hitting/pulse.md)给[严格正窗的球柱谱隙](hitting/tilt.md)及[两份强场基态重叠](hitting/overlap.md) | X812、X610–614、[正场壳](screening/wall.md) | $D-tX(g)$ 的两扇区能隙均与 $t^{1/(3-\Delta)}$ 可比，强度至少为一 |
| X898 | [空环两边的逆密度尾](operator/radialtail.md)在联合律相对边缘积的密度低于 $e^{-u}$ 时给乘积概率 $\le C\exp(-c(t\wedge1)^{4/5}u^{2/5})$ | X888、X837、[径向热迹](copy/purity.md) | $t$ 为对数空宽。需有真实空环或能把部分固定叶与候选合组，未得负幂可积 |

## 真实角梯度、短距词和磁门的局部变化

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X899 | [短距磁词](copy/collision.md)、[实半径插值](copy/interpolate.md)和[微小整轨的正隙词](copy/travel.md)给固定平滑滤谱量 $h^{1-o(1)}$ 量级的端差 | X867、X860、X730 | $h$ 是微小整轨的有限迹长度，两端均有不动极限。显式交织资料仍用相应带稳定 |
| X900 | [指数加权域](pairsector/exponential.md)、[双份局部交换](pairsector/swap.md)和[分数幂容差](pairsector/fractional.md)配[低带全荷读出](pairsector/band.md)将[分裂真空判据](pairsector/gate.md)放宽至 $\exp(C E^\alpha)$，$\alpha<2/3$ | X866、X803、X697 | 两磁腿的条件增长上盖仍未证 |
| X901 | [小本征值的条件信息差](cofinal/surprise.md)与[纯辅助前缀熵](cofinal/circuit.md)给[逐对场的磁门模量](cofinal/duet.md)，有界费用的熵在差商范数中相对紧 | X868、X862 | 角势模量须磁网完备，且尚缺近优门费的增长率 |
| X902 | [单槽变化](selection/channel.md)和[只在对易子检验](selection/lift.md)消去近优仪器的局部变分。[变宽切缝](membrane/pinch.md)改进[低带信息界](selection/energy.md)为 $C(w^{-2}+(1+L)^3)$ | X873–874、X829 | 负阶强极限可取任意 $s>3/2$，单槽变化仍计向量图阶费用 |
| X903 | [实际磁门展开](cofinal/series.md)、[圆柱中间频率收益](cofinal/radial.md)及[全有序延拓](cofinal/ordered.md)将[割线分成共同初态与逐门局部变分](cofinal/retarded.md) | X899、X902、X868、X860 | 共同磁维数、所列实际割线界及 $\lambda_A=0$。固定仪器和正边缘余量 |
| X904 | [切点两翼的变宽](membrane/sector.md)、[径向及时间负阶等价](membrane/sobolev.md)给短弧梯度范数 $O(h(1+\log(1/h))^{1-m/3})$。[实际前缀](membrane/prefix.md)可令双重误差绝对可和 | X902、X874、X864 | $m>6$。固定仪器端的精度须依角长选取。仍未计入门费 |
| X905 | [外部标量扣除](secant/residue.md)、[时空尾](membrane/spacelike.md)和[共同核](membrane/common.md)下的**[整圈真实梯度](secant/graph.md)** 在普通 $d\ge3$ 标量的全部共形子空间上消失。[圆柱初始项](secant/cylinderpulse.md)据此消去 | X904、X875、X903 | 先按光滑共同初态。未将仪器余量、近优费用和变化的共同核同时配平 |
| X906 | [跨边短帽](selection/patch.md)与远处的条件信息为 $O(a^{4/3})$，[局部改动](selection/spike.md)的标量响应有 $7/6-\epsilon$ 次界 | X902、X832 | 前者为宽高 $O(a)$ 的直边或圆弧小帽，后者还用凸片夹逼 |

## 全聚点的平面磁迹与单远盒换表

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X907 | [同一细骨架上抹去一色长连接](armmotion/erase.md)，及[硬钉四组交线](mask/notch.md)后在余壳保留异常质量 | X878、X880、[细棱接线](mask/wire.md) | 先有固定正的异常质量再取小宽度，原测试须内部转动不变 |
| X908 | [无限柱壁与正场下的面对角半侧](comparison/tube.md)各给一次精确换表或一次整段解析传递 | X879、X880、[分离改动](twoleg/pillar.md) | 柱壁无端盖，沿第三轴无界。半侧限 $x+z\ge0,x\le R$，改动处 $x>R$ 要有余量 |
| X909 | [整面远尾](density/tail.md)、[偏移镜面的两种充分条件](armmotion/bridge.md)及[相图组的漏带反例门槛](../../../phase-diagram/work/seam/rejoin.md) | X879–880、X869、[两道半壳](../../../phase-diagram/work/seam/half.md) | 固定截断的反向传递缺随截断增长的统一性。真空和删键律的平方根乘积近似不能直接换权 |
| X910 | [平面弱报告的有向森林界](surplus/grove.md)、[网宽及保留率](surplus/fleet.md)给[整网换表的信息上界](surplus/exchange.md) | X882、X869、X839 | 真实二荷比网宽。预留固定远字母，先送格距 |
| X911 | **[任一磁聚点的每个平面开片上，两色等时线性迹生成局部磁角](surplus/trace.md)**，整面给定后两侧条件独立 | X910、X869、X494 | 不假定聚点不动。不排除物理额外荷 |
| X912 | **[一张平面上的一份标量迹判等](surplus/slice.md)**，固定方向场 $\cos(\vert x\vert^2)M^1+\sin(\vert x\vert^2)M^2$ 的分离点矩或所列标量投影律确定任意磁聚点 | X911、X870、[物理网内在性](cofinal/intrinsic.md) | 点矩只需一份维数大于一的点集。标量律允许有限能量测度，尚未证原格收敛 |

## 纵色条件下的分档二点表

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X913 | [稀疏强表的正负阶密度](aperture/sparse.md)、[双端带标记](aperture/marked.md)和[局部预测](aperture/posterior.md)给出[大阶尾](aperture/intense.md) | X891–893、X772 | 两项实测稀释精度。预测上盖不按总观测体积计费 |
| X914 | [近轴符号转移](column/flip.md)与[条件横色的重叠](column/stable.md)。[全给真纵色](column/posterior.md)时横色负阶密度无强度门槛 | X893、X892、[横轴实稳定](pressure/longitudinal.md) | 部分纵色时须先在给定真纵色的律下平方，不能换成平方均值 |
| X915 | [横向重叠按块求和](aperture/bands.md)、[算子与平方和两范数的折扣](column/trade.md)及[纵向输出后的径向增益](aperture/radialcost.md) | X913–914 | 逐输出可自适应控制，固定增益需排除坏输出 |

## 临界荷的调和入口与微小整轨的真实谱坐标

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X916 | [真实物理环算子](oddgain/annulus.md)和[局部保正制备的底态系数](oddgain/faithful.md)将平面磁词的张成推广到带荷正底态 | X894、X870、X837 | 共形不动场。自逆荷保留反演偶部 |
| X917 | [任意局部单轴](oddgain/axes.md)、[三种环均值](clock/palm.md)与[两孔概率下盖](oddgain/hellinger.md)区分单色角记录下的物理荷。[作用方向](clock/sense.md)及[内部反射差](oddgain/reflection.md) | X916、X895 | 一色保持子群吸收内部反射差，尚未排除非磁荷 |
| X918 | [远壁端值](fixed/terminal.md)和[截断倒数](fixed/profile.md)配[平行面后验](pulse/posterior.md)，[无限占据](pairball/lifetime.md)给出非负热调和余量 | X849–850、X800 | 非平凡三次底荷的临界档。末端概率衰减尚未排除无限占据 |
| X919 | [子球入口](pairball/affine.md)、[磁场序上盖](fixed/dominate.md)、[远环判别](pulse/separate.md)及[调和角权上的磁窗](fixed/ring.md)，给[大球逃逸](pairball/vanish.md)和[后方磁矩](pairball/rear.md) | X918、X812、X697 | 调和余量与正底的配对有限非零时，归一入口密度在大球上依真概率趋零 |
| X920 | [入口链超幂增长](pairball/growth.md)、[固定重尾测试](fixed/heavy.md)、[真实无限占据的链](pairball/chain.md)限制调和候选 | X919、X918 | 需各自所列配对可归一，未排除稀有事件的全部贡献 |
| X921 | [保球不变量](pulse/orbit.md)的[增长](fixed/orbit.md)和[标量 Casimir](pulse/casimir.md)给[低频谱障碍](fixed/frequency.md)及[整段尺度读数](fixed/clock.md) | X919–920 | 标量压缩，仍需一阶谱或保正性检验 |
| X922 | [自由壁到球态](copy/relay.md)与[固定低带消元](copy/filter.md)给[各层余项导数](copy/marked.md)及**[实际低能谱坐标](copy/renew.md)**，[固定带交织资料](copy/ladder.md)端差为 $O(h)$ | X899、X880、X730、X860 | 只假定基点物理空间等于磁空间。微小整轨允许根分裂和变化的磁维数，端差用有限长度 |
| X923 | [真实迹的递推](copy/memory.md)及**[有限维速度方程](copy/center.md)** 给 $v'=-D_*v+O(A)$ 和 $D_*'=-4\pi\mathcal C(v)+o(\sqrt A)$，$\|v\|\sim\sqrt A$ | X922、X730 | 基点物理空间等于磁空间。$D_*$ 在不动端为三次标量簇减三 |
| X924 | [一维根的端点公式](copy/scalar.md)和[晚期访问的次序](copy/exit.md)使秩一非零自三点处同次访问的极限至多含两个不动场 | X923、X718、X655 | 仍须基点磁空间完整和局部不动集完全不连通。自三点零处只得弱次序 |

## 薄壳与共形群上的漂移检验

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X925 | [大值向祖先薄层的转移](multiplication/lattice.md)及[环带双号穿越](multiplication/ring.md) | X852、X883、X622 | 尚需给定单轴后的独立开边尾及薄层本身的控制 |
| X926 | [整张圆周表](guard/circle.md)、[真壁替换](modulus/wall.md)、[指数细环](pruning/wall.md)和[格雷码分解](pruning/gray.md)把四次读数留在不同块上 | X885、X887、X824 | 小组可反复替换，尚未控制最后大块的费用 |
| X927 | [完整陪同行的一次循环](interior/split.md)与[一行降到三标记](relative/row.md) | X884、X886 | 首行流与三标记并用的费用尚不相合 |
| X928 | [四次边带](relative/collar.md)与[单圈两壁](operator/collar.md)把漂移定位到对数厚度。[平面三窗](relative/sheet.md)给出有向面积 | X890、X824、X884 | 余一槽仍含整张外带 |
| X929 | [擦去一锥](weakform/opposite.md)、[任意竖列](weakform/axisline.md)和[横向对数权](weakform/logaxis.md)给轴上平方和 $O(1/R)$ 的必要条件 | X890、X928 | 同一权的单格得分方差为 $O(R/\log R)$，合并所有位置的方差待估 |
| X930 | [同心整壳](operator/ring.md)及[逆密度的平方根尾](modulus/harmonic.md)给[连续填孔](operator/batch.md)的[分散首段](modulus/comb.md) | X898、X888、X855 | 可按分量逐次补入，仍有一段末端厚度损失 |
| X931 | [缺整壳的角向分隔](interior/guard.md)允许 $M=N^\delta$ 个壳中缺对数幂个整壳，角区的误差小于 $\exp(-M/(\log N)^C)$ | X884、X822、[真实分隔](relative/matched.md) | 需适当的高斯细表。未直接允许 X930 的一般末端 |
| X932 | [三球面上的热浴](rayleigh/heat.md)、[共形偶部的快速衰减](screening/boost.md)与[近闭一形式](screening/orbit.md)给[整球运动](screening/sweep.md)及[群上四形式](screening/lie.md)的原函数 | X889、X822、X738 | 解在整份真场上，尚未局部化 |
| X933 | [球外极点的三次系数](sampling/pole.md)及[保球分次](rayleigh/cartan.md)把纤维体积改写成扭曲微分。[最高次 Green 核](screening/green.md)与[二次矩阵逆](sampling/twist.md) | X932、X889 | 需逐阶支付横向导数，单有球外模型不充分 |
| X934 | [标量后继](sampling/scalar.md)、[径向逆](sampling/radialkernel.md)、[张量核](sampling/tensor.md)和[横向 Codazzi 检验](screening/codazzi.md)给普通二次项的[末次散度界](sampling/last.md)，三次标量仍有[临界项](rayleigh/endpoint.md) | X933、X932 | 后者单独在极点重现维三值，仍须检验全部分量的相消 |

## 有限正盖、无盖正壁与共同号

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X935 | [两个近盖](armmotion/lid.md)与[条件秩降到单盖](armmotion/single.md)给两孔共同号的条件方差上盖 $C_N(e^{-c/u}+(r/u)^N)$ | X499、X869、[条件秩](twoleg/segment.md) | 孔半径 $r<u/100$，真盖离面 $u$。未改到再给定稀有号值的条件律 |
| X936 | [整面只漏一孔](pulserow/perforated.md)时可传递正距离删弱下的稀有事件，另有局部量子插入的实时间过孔 | X848、X879、X697 | 固定开孔，两侧热隙。只读同一层 |
| X937 | [正腰部的一枚非负切口](mask/waist.md)、[额外正侧壁](mask/outer.md)及[内外独立热步](pulserow/double.md)将非磁荷压至正柱真空的稀有截面 | X880、X907、X879 | 有限腰部与无穷长正柱的测度比较尚缺，允许内外两筒独立取热时间 |
| X938 | [切板分开两侧](twoleg/panel.md)和[单面有限正盖](twoleg/aperture.md)把一只远盒的异常留在整张真实截面 | X880、X907、[正背景下的分离改动](twoleg/pillar.md) | 只读正侧，但包括贴壁记录。不能用双份外部的乘积代替同一份外部 |
| X939 | **[正盖与短正壁的反向检验](comparison/lid.md)**。若物理荷未尽，则同一单面测试在有盖正壁下趋零，在任意短对称正壁下保持正质量 | X938、X937、X880 | 可以在短壁端层上附加任意一份有界的对称外底。未得到对外底大小的一致下界 |

## 实测磁门的精度障碍和球面强场的有限部

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X940 | [圆弧内部](selection/edge.md)、[相切点](secant/junction.md)、[近圆图的标记余量](selection/margin.md)与[小幅短帽](secant/visor.md)给[整个上半空间的裸积分](secant/bulk.md) | X906、X905、X832 | 普通实维三初级，短管的绝对积分为 $O(h^{1+\gamma})$。不再要求共同时间平均 |
| X941 | [实际仪器精度](cofinal/precision.md)、[正阶图](cofinal/detector.md)、[重合频带的减项](cofinal/resonance.md)及[共同有限部](cofinal/renormalized.md)给[可变维数的磁门斜率](cofinal/variable.md) | X903、X901、X899 | 仍需普通磁矩割线及相对量级。允许 $\lambda_A\ne0$ |
| X942 | [随边变宽的初始时间](membrane/switch.md)、[Abel 极限](membrane/abel.md)、[长臂](membrane/long.md)及[多横截点](membrane/crowd.md)给[逐项改变截止的整圈](membrane/tangle.md)与[真实补片态](membrane/effect.md) | X940–941、X904 | 可按实际割线保留所需短角。局部修正尚须随检测精度消去 |
| X943 | [三槽同阶精度](cofinal/compatible.md)给[全门费充分条件](cofinal/derivative.md)，但[同心盘下界](cofinal/obstruction.md)排除这档统一预算 | X941–942、X902 | 近优真磁门的高阶费用至少 $c\epsilon^{-(L-4)/8}-1$，不能按该条件用于完整回路 |
| X944 | [扣除不可见修正](cofinal/visible.md)后，[三项实际检验](cofinal/criterion.md)给固定读数的真实导数，[有限长曲线](cofinal/curve.md)上角势恒定 | X941–943、X905 | 条件。逐级 Bures 尾、可见局部变化、初态高频配对尚未控制。曲线另需绝对连续等假设 |
| X945 | [三球面强场展开](hitting/sphere.md)与[光滑正窗下的曲率](hitting/curvature.md)给常数项 $\mathcal F(P)$，其[维三响应](hitting/marginal.md)为零，且有[值与响应的共同磁矩逼近](hitting/infinitesimal.md) | X897、X715、X627 | 允许磁维数变化。沿可积维三速度的绝对连续磁矩曲线不变，尚未认同角势 |
| X946 | [有界模扰动及截断](hitting/araki.md)给[上半球相对熵的配分公式](hitting/hemisphere.md)，另有[球面对称态的单盘一阶式](secant/polar.md) | X945、X697、X873 | 相对熵公式含全部物理荷。单盘形变取剖面的方位均值，仍有真空对数项 |
| X947 | [正场热迹](hitting/heat.md)和[球柱中段代价](hitting/cost.md)给扣掉基态的统一谱和界及小段压强余量 | X897、X945 | 热迹在磁空间，固定热隙下与一之差指数小 |
| X948 | [局部二次型的低带收缩](selection/local.md)与[球面上的边缘项](selection/sphere.md)，[外部两点读取](secant/vertex.md)由真空行恢复两端固定能带 | X946、X902、X940 | 对磁空间上的压缩，未控制恢复常数随截止增长。球面项需充分高的能量矩 |
| X949 | [各槽酉校正](membrane/repair.md)可对任意给定的有限磁门字母表作一次修正 | X942、X944 | 共同磁空间完备及所列真实割线条件。未证明随检测级的统一性 |

## 真实弧和微小过渡的共同四点检验

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X950 | [步内速度](copy/fraction.md)、[两端接触消去](copy/impulse.md)和[三臂展开](copy/tripod.md)给自三点坐标的一阶变化。[双端临界的过渡](copy/quartic.md)必使该变化和自三点同时为零 | X922–924 | 基场物理等于磁，对称维三秩一，两端根都恰为三。未预设场族解析性 |
| X951 | [三端球孔减项](copy/subtraction.md)把上述变化识别为[单场四点积分有限部分](copy/fourpoint.md)乘 $4\pi$。非零时局部完全不连通的不动集一次访问至多三点 | X950、X779、X731、X741 | 同上。三种二点配对均不贡献有限部分 |
| X952 | **[实际不动弧的四点约束](comparison/arc.md)** 用两次相同谱筛选和两份不同时间的切向，得 $C(A,B,C)=0$ 和 $AAA B$ 四点有限部分零，$B,C$ 任意 | X951、X715、X797、X627、[实际三层](isolation/schur.md) | 互离磁矩沿弧为一阶连续可微且导数由维三响应给出。允许多重和磁维数变化。任意有非零速度的开段内可取子段几乎处处成立 |
| X953 | **[定性割线与单场选择](comparison/select.md)** 把连通分支和有序 Cantor 访问归到同一组单场检验，允许可数例外 | X952、X924、X654、X610 | 需同一非退化分支内的定性割线。还须控制多重、秩一两数全零及物理空间更大的点集 |
| X954 | [双凸和离散混合导数](copy/degree.md)及[复角矩](copy/angle.md)给[随格长增长的抹窗旋转](copy/rotation.md)和[高斯报告共同运动](copy/report.md)误差 $O(\exp(-(\log R)^\epsilon))$ | X54、X410、[低能谱锥](kelvin/cylinder.md) | 报告数可取 $(\log R)^\epsilon$，单窗绝对值二点须有共同上界。整张更大网另需局部化 |
| X955 | [一枚内部根下的大表刚性公式](copy/rigid.md)与五点无散链公式对网距 $h=\exp(-(\log R)^\epsilon)$ 有任意幂小误差 | X954、[报告分隔](pulse/rigid.md)、[刚性外链](pairsector/chain.md) | 总运动前有被保护根的导数，速度支撑附近保持完整 |

## 下端面和两盖相位

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X956 | [单源的半空间比较](surplus/support.md)给双向一致绝对连续及截断负对数尾。[单侧核的截短](density/reset.md)仍留一项加权误差 | X909、X410、[高水平预测](screen/low.md) | 自由参考一阶预算和正距。混合切口接触近端测试时不能去掉预算 |
| X957 | [内片及外环](pulserow/annulus.md)和[同层多片](pulserow/pack.md)必须同时出现短正壁有质量而长正壁真空稀有的事件 | X937–939、X702 | 假如存在额外物理荷。在 $2k$ 个固定互离截面可取其中 $k$ 个，不要求事件质量随片数一致 |
| X958 | [有正板时的横带穿行](twoleg/pass.md)容许测试在带的两头联合读取。[移近负盖](density/lid.md)和[腰部交换](density/swap.md)把异常化成两副本的一对乘子。[只需一份副本留带](twoleg/junction.md)即可排除相应异常 | X938、X879、X909 | 贯通带须容得下移动组及固定余量。尚未保证乘子留带 |
| X959 | [正柱的端室](mask/ledge.md)经[横向压退](mask/piston.md)后，异常只区分下端面的自由与正场。[加长横裂](mask/crack.md)使严格内切口即能激活读数，可移到另一侧的任意开矩形 | X958、X938–939 | 只对矩形内上确界。两侧边界一自由一正，尚未建立镜像比较 |
| X960 | [固定比例的单盖预测](armmotion/adjacent.md)及[两盖相位差](surplus/clash.md)可在[薄长方壳](surplus/spreadcap.md)上对半径 $r\le c\sqrt u$ 保留平方误差 $Ce^{-c/u}$ | X935–936、X510、X693 | 真律下判同相，两孔量子插入后多一枚特征标值 |
| X961 | [外孔插入穿盖](armmotion/travel.md)、[单盖只留固定方环](surplus/outercap.md)和[外端再移到固定高度](armmotion/exterior.md)使带荷相位误差在盖外距离 $s$ 时至多 $C\exp(-c\min(s,1/s)/u)$ | X960、X936、X693 | 一份中央插入静止，须非负核或小支撑。尚未消去其相位 |

## 最低荷的环熵与三次底荷的定位

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X962 | [保留指定单色的荷制备](oddgain/margin.md)覆盖所有物理荷。[真角环均值](oddgain/identify.md)辨认到共轭，增添局部相位后辨认每个荷 | X895、X916–917 | 不动场，正底态在整面单色上有常数密度上界 |
| X963 | [有限词](clock/word.md)、[完整环的相对熵率](clock/rate.md)与[最低荷的两侧分类](oddgain/classify.md)给 $h_C=h_A=d$ 及 $q(S_\chi)=u^{d+o(1)}$。[环收缩](oddgain/contraction.md)不随词长损失 | X962、X917 | 最低非平凡荷。两侧后验质量之和为 $1-O(u^\delta)$ 的概率趋一，单侧只得 $u^{o(1)}$ |
| X964 | [三道单色环](clock/three.md)将真图中近乎相同的内外判号传到两孔量子插入后的同层两侧 | X935、X895、[两张切口](clock/shell.md) | 固定单色接线费用阈值内，尚未证明插入后这些费用紧 |
| X965 | [入口链的半径估计](pairball/decoder.md)和[子球的相位](pairball/phase.md)经[随机分割](pairball/regular.md)得到[两角权重合](pairball/overlap.md)的限制。[复次数读数](pulse/mode.md)给固定低频的近似协变式 | X920–921 | 三次底荷的调和分支。二阶小量未给各角权上的一致小量 |
| X966 | [同一角的位置后验](pulse/counterpart.md)配[平面预解式](fixed/green.md)、[深度比](fixed/depth.md)和[两外点路径](fixed/bridge.md)使[定位分支](fixed/endpoint.md)在各指定时刻相同。[平面正热与平移](pulse/translator.md)的端点混合算子范数等于全变差 | X965、X918 | 调和输入的时间平均，端点为一阶和上确界。全部实频率有近似本征向量 |
| X967 | [最终物理单位的驻定选择](fixed/station.md)分出端值全零和全无穷两支。[有限带消项](pulse/subunit.md)及[真壁倒振幅](pulse/walltime.md)在零支给低于一次的全部正矩 | X918–921 | 只重选最外层。在驻定律下，非零调和投影须正底矩无穷。有限时间退出仍未消去 |
| X968 | [正底点后验的小球集中代价](pairball/concentration.md)及[非负原格读数的径向正锥](pairball/shell.md) | X921、X916、[真壁展开](pairball/radial.md) | 前者未排除重尾，后者须有自由壁预测一阶上界 |

## 以接触点移荷处理整圈的条件信息

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X969 | [真实有限级输出配准](membrane/faithful.md)后，逐级 Bures 余项和增长的角档承载可能的非零势差 | X949、X941–942 | 同一补片、真实割线和磁网完备，未控制随档数的费用 |
| X970 | **[接触点移荷](membrane/charge.md)** 使两端每一分量各接触连通给定片的物理条件信息等于磁条件信息。[补细桥](membrane/bridge.md)和[普通信息的同类展开](membrane/connect.md)处理断开项 | X905、X911、[物理去缝](armmotion/seam.md) | 不动场真空及相应群不变态。初始表的有号级数绝对可和 |
| X971 | [磁网校正](membrane/neutral.md)与[仅用磁条件信息的表](membrane/simplify.md)将 X969 推广到磁空间不完备情形 | X969–970、X941 | 仍须真实割线和高分辨率尾，接桥的选择可加速到绝对上界 $C e^{-k^2}$ |
| X972 | [互离内片的增量](cofinal/tile.md)、[相对熵图的投影](cofinal/kosaki.md)及[有限秩对准](cofinal/matching.md)给[整圈图残差判据](cofinal/orientation.md) | X944、X969 | 真实割线、磁网完备。固定普通投影及增量尾须另有相对界 |
| X973 | [正隙的反向概率尾](cofinal/reverse.md)、[粗参考给超一次余量](cofinal/reference.md)和[普通信息的一阶式](cofinal/dual.md)给[单向通道检验](cofinal/channel.md) | X972、X692 | 两私有通道在边缘积四分之一次幂距离内差 $O(b)$ 且固定词差 $o(b)$ 时，目标信息超额 $o(b)$ |
| X974 | [任意形状的模传递奇异值](cofinal/nuclear.md)和[两侧径向传播之差](cofinal/transport.md)将对偶范数检验转到各频带 | X973、X692 | 允许次指数带损，仍须有合用的两侧真实通道 |
| X975 | [首端逐级有限输出](cofinal/one.md)把整圈模图判据移至真磁网，允许测量增量的投影平方和有 $2^{-\theta n}$ 权，$\theta<1$ | X971–972 | 无须磁网完备。仍须单向量相对速度 |

## 单盘应力和球面强场的整圈读数

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X976 | [局部改弧](secant/leaf.md)、[窄管真空行的强导数](secant/slope.md)和[交替弓形](secant/chamber.md)给角平均首导等于一份盘缩放导数 | X948、X940、X653 | 共形不动场，负阶径向图。包括低于三的部分 |
| X977 | [折面改动](selection/fold.md)与[两侧移动窄带](selection/belt.md)给盘二次型在模流下不变。[扭度筛选](selection/twist.md)及**[一侧应力积分](selection/charge.md)** 给球帽的熵差等于盘内应力通量减相对熵 | X976、X948、X628、X750、X866 | 完整物理网，保留指定高径向图阶。球对称态应力项为 $\pi(1-\cos r)^2\langle D\rangle/(2\sin r)$ |
| X978 | [同向源的相对模二次矩](secant/variance.md)、[盘外制备及两态连续性](secant/branch.md)推广到[任意有界体源](selection/prepare.md) | X946、X977 | 多项式场强代价。未给无隙两端的绝对信息上界 |
| X979 | [磁有限带的整圈式](secant/equator.md)延伸到[未挖缝的球面源态](secant/latitude.md)，实际物理信息表在半径局部一阶范数单调趋于 $u_T(\theta-r)+u_T(\theta+r)-2\sin\theta\,u_T'(r)$ | X977–978、X946 | $u_T=m+d_T$。须固定场强后缩短角，按文中纬圈范围。尚不能交换强场与短角极限 |
| X980 | [赤道两类复时间](hitting/angle.md)、[两帽的欧氏传递](hitting/transfer.md)和[无输出维数损失的互信息](hitting/mutual.md)在强场下给大圆分隔时的指数小量 | X946–947、X868 | 磁网，固定正间隙 |
| X981 | [变强度球柱的周期迹](hitting/period.md)和[匹配切口的重叠](hitting/match.md)把[小圆分隔和挖缝](hitting/belt.md)纳入强场互信息上盖。[只改远处源](hitting/remote.md)时单帽态差比任意负幂小 | X980、X945 | 两帽分离用于磁网，单帽适用于完整物理网。尚缺相接的条件信息 |

## 径向交接与双重零频的共形误差

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X982 | [两齿之间](interior/tooth.md)、[切薄角块](interior/collar.md)及[两带间的混差](interior/sleeve.md)配[三窗](relative/sheet.md)、[留末一格](relative/last.md)、[首字远区](relative/remote.md)后，只须[有号投影](relative/signed.md)在[指定半径处](relative/singlecut.md)的单齿和间隙矩 | X927–931 | 径向交接的充分条件。尚需控制该处投影费用 |
| X983 | [保护真端的谱隙](pruning/conditional.md)及[拆出报告对](interior/pair.md)保留其余字的零边缘。[一色体积](pruning/volume.md)、[高次棱柱](pruning/prism.md)及[弱高斯单格补字](pruning/weaksite.md)处理末位项 | X982、X926 | 每次只对所列投影收费。尚未给全链共同费用 |
| X984 | [一色补读](weakform/brush.md)、[双壳提升](weakform/double.md)和[私有擦一格](weakform/mask.md)把双活动项保留为逐对格位的中心质量 | X983、X929 | 与旧方向严格交换的边提升，仍需消去或局部填充两份同时活动项 |
| X985 | [整球磁接触](guard/contact.md)、[紧转动积分](guard/transgression.md)和[欧氏球壳的四形式](operator/mantle.md)分别读出两种体积差和两极的漂移 | X932、X930 | 给实际前史。未消去一次球谐余量 |
| X986 | [定点磁导数](guard/orbit.md)、[两区混差](guard/patch.md)、[单球振荡](operator/cap.md)与[互离真球网](guard/mesh.md)给[原函数的局部化](guard/reveal.md) | X935、X932、X985 | 给定整网后逐格补读。整网条件均值本身尚不能局部分解 |
| X987 | [离界高带](sampling/depth.md)、[移心路径](rayleigh/motion.md)和[改向](rayleigh/direction.md)给[无迹张量](sampling/tilt.md)。[双重零频](screening/zero.md)与[保球标量](operator/period.md)区分普通平方与反射平方 | X933–934 | 保球临界端项。外微分的反射平方可以非零 |
| X988 | [有向平面积分](rayleigh/radon.md)给量纲三广义标量，[特殊共形误差](rayleigh/defect.md)与[一次球谐](rayleigh/bound.md)使切向和 Casimir 平方控制总零频。[四阶式](sampling/quartic.md)与[两中心元](rayleigh/gap.md)给严格下界 | X987、X932 | 尚不清楚联合谱投影是否保留单侧支撑。已有[单侧法向二阶稠密性](rayleigh/normal.md) |
| X989 | [零频重抽](screening/redraw.md)、[内点微分](screening/point.md)及[对偶重写](screening/dual.md)接[标准四向量](operator/dual.md)。[旋转不变扰动](screening/perturb.md)和[球外提升](screening/exterior.md)检测横向项 | X987、X933 | [加法一形式逼近](sampling/approx.md)与[十种速度的限制](screening/velocity.md)表明只读速度表的提升遇阻。还可尝试[横向反对称方程](screening/transverse.md) |

## 原格散度与同一次访问的选择

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X990 | [真格无迹应力](copy/stress.md)、[无散 Ward 式](copy/ward.md)及[实际磁矩的速度](copy/speed.md)给单点散度的归一响应。[原格散度峰](copy/peak.md)只余三次标量的梯度，并保留非零性 | X575–577、X715、X922、X954、[R108–111](copy/README.md) | 峰分类只要求单个不动基点物理等于磁。格距误差以对数格长的伸指数为界 |
| X991 | [真实消元](copy/actual.md)及[一次平移](copy/transport.md)导出**[原格速度方程](copy/history.md)**，$v'=-D_*v+O(a^2)$，$D_*'=-4\pi\mathcal C(v)+o(a)$，$a\asymp\|v\|+\sigma$ | X990、X922–923 | 基点物理等于磁。维三层任意重数。$\sigma$ 只含格距误差和两端可积的尾 |
| X992 | [空环修正](copy/empty.md)和[真实第三臂](copy/triad.md)给[三点系数与四点变分](copy/correct.md)，修正根满足 $\widetilde d'=-c_*v+O(a^2)$ | X991、X950–951 | 维三层秩一。自三点零时 $c_*'=4\pi I(P)v+o(a)$，不要求已取到一条非静止整轨 |
| X993 | [标量速度的零点](comparison/stop.md)给[一次访问的单调磁坐标与割线](comparison/variation.md)，每一互离磁矩的总变差由同一坐标的端差上盖 | X991、X715 | 秩至多一，基点物理等于磁。段的两端趋于不动场，段内允许非不动点 |
| X994 | **[不唯一迫使例外集含 Cantor 集](comparison/choose.md)**。每个可同段到达邻近不同不动点的基点，必有额外物理荷、对称维三重数至少二或秩一且自三点及四点有限部分同时为零 | X654、X992–993 | 去掉 X953 的独立割线前提。尚未排除这三类点形成连续统或同水平反复通过 |

## 球柱上全部物理荷的强场分离

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X995 | [调和入口的低次矩](fixed/power.md)、[径向能量](fixed/dirichlet.md)、[保球轨道的局部高矩](fixed/fiber.md)及[无穷质量的入口路径](pairball/infinite.md)给两端的增长约束 | X967–968 | 调和分支。未获对全部球心相容的概率入口 |
| X996 | [完整磁迹](fixed/field.md)和[各荷的热步](fixed/tilt.md)给[半球模生成元](fixed/araki.md)、[源态的 de Sitter 作用](fixed/desitter.md)。[正则性](fixed/regular.md)给原径向能量的临界阶 $2-\Delta$ | X946、X916、[欧氏换序](copy/euclidean.md) | 固定共形场。正则性针对非零源二阶可积窗 |
| X997 | [单荷的增场比较](pairball/gap.md)、[完整正场热迹](pairball/heat.md)及[磁源的一侧热界](fixed/uniform.md)。[两磁腿读取径向能量](comparison/probe.md)可在[空白区的自然尺度](pairball/natural.md)付 $C_K\epsilon^{-3}(r/\epsilon)^{K-3}$ 的代价 | X996、X947、X977、[单镜标记](pairball/marker.md) | 完整物理空间。末式的磁窗依赖截止 $K>3$ 和基场 |
| X998 | [预读真角的条件信息](hitting/condition.md)给**[正离两片的物理互信息](hitting/physical.md)** 及[远源混合导数](hitting/perturb.md)的指数上盖。[变窄间隙](hitting/narrow.md)可取 $b\ge m^{-\tau}$ | X980–981、[真角分隔](twoleg/ramp.md)、[上半壳分解](guard/amplitude.md) | $m=T^{1/(3-\Delta)}$，$0<\tau<1$。任意真角预读后仍是平均界，未给量子条件互信息 |
| X999 | [欧氏换轴](pulse/turning.md)、[两端物理帽](pulse/cap.md)及[有限输出](fixed/information.md)在[长球柱](pulse/pillar.md)上给完整物理隙 $\gtrsim m$。[时变柱源](pulse/period.md)和[复扰动](pulse/source.md)给次奇异值平方和与非磁扇区导数的上盖 | X996–998、X981 | 纵向源在 $b_0 T,B_0 T$ 之间，$b_0>0$。非磁扇区相对磁首项 |
| X1000 | [小帽](hitting/small.md)、[细管改源](hitting/localize.md)、[匀强参考态](selection/reference.md)和[应力接触](secant/crease.md)给强场纬圈的极限 $2[m(P)+\mathcal F(P)]$。[单条切口](selection/opening.md)只付两端费用 | X945–946、X977–979、X981、X998 | 先缩角再增场，半径紧内按测试读取。尚缺该和为零的论证 |

## 两孔相位和正壁开窗

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1001 | [接触集分离](oddgain/foot.md)给[留管的逆绝对连续](oddgain/corridor.md)，另有[外测压缩](oddgain/compression.md)。[同轴正源](oddgain/source.md)和[锥形直缝](oddgain/slit.md)使每个物理荷的相位商有下界 $c_\chi e^{-C(1+A^2)}$ | X916–917、X935、X963、[同层乘法](cofinal/multiply.md) | 共形不动场。锥的开度固定，密度至多 $A\lvert z\rvert^{\Delta-3}$。尚不能直接给分隔面加任意强度 |
| X1002 | [三道单色检验](clock/three.md)只留一道完整环。[正场小窗](clock/powder.md)与[窄锥中的横向核](clock/slender.md)使补上直缝对远处真角的影响小于任意指定幂 | X964、[自然场环](twoleg/annulus.md)、[自由薄层](smoothing/strip.md) | 补缝只给绝对误差。未得到闭环不穿越负对数的紧性 |
| X1003 | [平盖](surplus/skirt.md)和[抬高两荷](surplus/corridor.md)给[单删律的共同预测](surplus/pocket.md)。[直边接触](armmotion/touch.md)给相反荷收缩的乘积强星趋于一 | X960–961、X970、[单段分隔](twoleg/ramp.md) | 共同预测的符号在框宽 $L$ 内仍有 $c e^{-CL}$ 的误差下界。尚缺沿廊逐片代替的总误差 |
| X1004 | [一条外臂](pulserow/branch.md)、[自由筒的开合](pulserow/joinfree.md)与[两墙开口](twoleg/neck.md)给[第二口的正沿插入](twoleg/insertcap.md)。[混合侧壁](density/mixed.md)和[反射双口](density/sleeve.md)允许切出两张自由侧壁 | X958–959、[分离费用](twoleg/pillar.md) | 仍需同一份检验接两室，未处理两份同时含自由切口的副本 |
| X1005 | [下室的逐点比较](twoleg/ray.md)和[任意窄横带](density/band.md)得到[续场与开窗](mask/window.md)、[任意小贯板方柱](mask/rod.md)的激活差 | X1004、X959 | 假设有远盒交换异常。柱的横截面任意小而固定，仍须贯穿整个板宽 |

## 径向白表和两色改号

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1006 | [单轴带外资料](aperture/sleeve.md)及[径向标记](aperture/radialmark.md)给[白表同阶转移](aperture/radialheat.md)。[追加密度矩](aperture/rent.md)和[补读](aperture/supplement.md)可去掉空隙，[逐层支付](aperture/expansion.md)允许[隐标记选表](aperture/selection.md) | [Ap72–79](aperture/README.md) | 需要在底表上控制合并事件的同阶界。追加费用按所在格数 |
| X1007 | [逐步正交化](aperture/orthogonal.md)、[逐行优化](aperture/defect.md)和[非负锥](aperture/cone.md)将沿路费用限于出现负点积的行。[双角判别式](aperture/discriminant.md)和[半角概率](aperture/halfangle.md)给曲率亏损的两种表述 | [Ap59、Ap80–84](aperture/README.md) | 未控制沿路积累及双臂坏表的总质量 |
| X1008 | [团体积下尾](column/volume.md)给[逆同轴场](column/opposite.md)、[线性增长窗](multiplication/frost.md)及[条件协方差限制](column/sure.md)。另有[单轴条件端的相加误差](multiplication/screen.md) | [全尺度单根](twoleg/complete.md)、[截断穿越](risk/truncated.md)、[实际簇](twoleg/link.md) | 选窗依赖振幅，未排除强接线 |
| X1009 | [两色共同费用](multiplication/conflict.md)在[强耦合例](column/vortex.md)可达 $t\log t$。[薄环检验](column/slab.md)放宽单侧要求到 $o(t^{3/2}\log(2+t))$，[错层单轴](column/slit.md)给失败时的四种强接线 | X622、X1008、[祖先格检验](multiplication/lattice.md) | 例子未否定临界原格版本。未使四类通路集中到同一位置 |
| X1010 | [单色补钉](column/fill.md)、[实角填充](column/lift.md)及[三组场腿](multiplication/third.md)给[双正背景增压](multiplication/positive.md)和[半圆端角曲率](multiplication/sector.md)的比较。[角二次型](column/occupy.md)允许自选分割树 | X1009、[接线触及](arm/wire.md)、[正背景](risk/background.md) | 仅在真实活跃支持上计费。未定号合并及真实边界延拓的相容性尚缺 |

## 应力的真空列与信息增量

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1011 | [真空列](pairsector/column.md)、[分裂四分之一幂](pairsector/quarter.md)与[有限层还原](pairsector/return.md)及[短谱段矩阵](pairsector/matrix.md)、[共同图域](pairsector/graph.md)、[两磁腿的型](pairsector/form.md)给**[一阶应力刚性判据](pairsector/vacuum.md)** | X803、X728、X715 | 纯应力响应为零。只须磁对真空列的多项式能带界，未证明这项增长率 |
| X1012 | [单带增长](cofinal/window.md)和[磁片的通道](cofinal/magnetic.md)给固定普通残差的检验。[条件信息单侧下界](cofinal/lower.md)、[末端标号](membrane/bias.md)与[共用给定片](membrane/nest.md)控制比较余项 | X973–975、X829 | 需要私有通道与分辨率增量的相对速率 |
| X1013 | [子态正离信息](membrane/canopy.md)、[剩余系统任意选择](membrane/residual.md)及[实源两片互信息](cofinal/source.md) | X998、X692、[两片极限](cofinal/arc.md) | 条件信息上盖保留完整给定片。相接时只对一端固定有限输出作传递 |

## 有号位置与角向配对

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1014 | [任意分隔带](relative/bandcut.md)、[六位置起始链](relative/start.md)、[相邻整齿修补](interior/splice.md)和[两站交错](weakform/interlace.md)保留相继五齿的费用检验 | X982–984、[六整字](weakform/six.md) | 单段局部费用未证。仍需有限盒的归一得分矩 |
| X1015 | [六个偏心整字](pruning/eccentric.md)和[内带压缩](modulus/exclusion.md)给[两薄壁配对](modulus/outerleg.md)，[方向平均](pruning/triangle.md)给球面闭链的角多项式 | X982–983、[两带混差](interior/sleeve.md) | 共同保留两壁的普通报告。未消去三顶点项 |
| X1016 | [有限单腿](operator/replacement.md)与[任意阶检测](operator/filter.md)接[真球热浴](operator/bath.md)。[两球删位](guard/pair.md)和[互离小团](guard/degree.md)限制整网测试 | X985–986、X715 | 检测测试本身亦有慢分量。外围预测的影响尚未消去 |
| X1017 | [平行面投影](rayleigh/face.md)、[赤道代表](rayleigh/rotation.md)、[双曲逆核](rayleigh/kernel.md)与[跨赤道零频](sampling/equator.md) | X987–989、[有限带矩](oddgain/fixed.md) | 未证单侧支撑或随原表分辨率的统一性 |

## 非磁三次层与小角集中

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1018 | [整壁旋度](extended/curl.md)与[完整物理峰](extended/peak.md)在全部物理空间得到三次梯度，保留非零性。[零秩局部静止](extended/quiet.md)只须非磁空间无能量恰好为三的态 | X990、[真实球面态](pairball/radial.md) | 基点为任一不动场。未断言非磁三次梯度能由磁矩检测 |
| X1019 | [标量和矢量的共同消元](extended/filter.md)、[单腿消去](extended/contact.md)给[三次速度](extended/history.md)及[空环四点变分](extended/triad.md)。**[按低带作局部选择](extended/choice.md)** 将 X994 的物理例外限制在非磁能量至多三 | X1018、X991–994、[低荷下界](pairball/charge.md) | 有维三方向时只要求非磁物理空间在三及以下为空。非磁例外若出现，能量至少为 $2\Delta_2>2$ |
| X1020 | [真弧平均](selection/hinge.md)和[正角表](equator/coarse.md)给 $m(P)+\mathcal F(P)\le0$。[双支点](equator/pivot.md)把薄口费用中 $w/l^2$ 改为 $w/l$ | X1000、X998、[两支点](entropy/band.md) | 反向所缺恰为 $h\lesssim T^{-\sigma/(3-\Delta)}$ 的非负角损失，任取 $0<\sigma<1/3$ |

## 多维速度的反演误差

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1021 | [两团磁点按每腿自己的二点单位作原格反演](mobility/kelvin.md)，内外交换误差至多 $C q^8(H_\nu(t)+e^{-ct^\xi})$ | X990、[远端偶预测](pulse/direction.md) | $1\le q\le\exp(c_0t^\xi)$，不需选定基场。$c_0,c$ 可依赖固定模板 |
| X1022 | [小盘的真实卷积与消极点的三圆估计](mobility/transpose.md)给 $D_*-D_*^{\mathsf T}=O_\theta(a^\theta)$，以对称部分代入速度方程只付 $O(a^{1+\theta})$ | X1021、X991 | 任给 $1/2<\theta<1$，预选足够高的消元截止。基点物理等于磁，任意对称维三重数 |
| X1023 | [孤立慢轴的速度积分](mobility/axis.md)与[相对大小固定的子段](mobility/annulus.md)给[任意段的绝对长度控制](mobility/length.md)，只付两端速度的平方根、较小的根矩阵及端点尾 | [标量速度引理](comparison/stop.md) | 实二维，三次式无实重因子，速度误差阶严格超过三半。允许速度转向 |
| X1024 | **[二维的局部选择](mobility/choice.md)** 在物理等于磁处把重数恰为二的例外缩至三点张量判别式为零 | X991、X1019、X1022–1023、X715 | 只在所选基点假定物理完备。未排除维三重数更大或二元三次式有实重因子 |

## 真实格长中低荷的振幅

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1025 | [正底中位数](extended/median.md)沿晚期访问向内指数增长，因而[二阶高度有限的插入](extended/restriction.md)正交于整份底能低于三的非磁荷 | X966–968、[两壁混合](pairball/mix.md)、[正制备](pairball/median.md) | 在趋于同一基点的真实段上使用，各荷固定，不统一取所有底能 |
| X1026 | [保留高度尾的一步消元](extended/height.md)经[缩短消元及粗化散度](extended/truncate.md)后，[物理例外只剩底能等于三](extended/bottom.md)，W 还推出唯一场无低于三的非磁底能 | X1018–1019、X1025 | 不限制低底荷的激发态。尚未排除非磁荷的三次正底 |

## 两端相反伸缩与中心内积

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1027 | [两个固定球心的原格 Ward 估计](mobility/ward.md)与[特殊共形端项](mobility/cancel.md)给每一内臂下移一层后的互易式 | X1021、X1026、[真角流](oddgain/conserved.md) | 只需三以上的固定小幂，特殊共形项从三降到二。无非磁底能恰三 |
| X1028 | **[两臂中心的真实正内积](mobility/metric.md)** 使实际速度方程的矩阵可取对称且仍有 $O(a^2)$ 误差。X1024 的物理前提降到 X1026 的三次底荷检验 | X1027、X1019、X1023–1024 | 允许多重、根分裂和非磁三次激发态。没有假定整份伸缩步是解析映射 |

## 二维速度经过二重因子

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1029 | [平方速度消失时的单向穿行](mobility/ray.md)与[返回最大值的两侧费用](mobility/double.md)给整段绝对长度上界 | X1023 的慢轴及三次函数 | 二维，仅要求 $x\mapsto B(x)$ 单射。两端矩阵都要计入 |
| X1030 | **[三类访问中二维只留一次式的立方](mobility/cube.md)**。W 等价于 $\mathcal D_2$ 至多可数，亦等价于其不含 Cantor 子集 | X654、X1026、X1028–1029、[固定闭谱窗](copy/spectrum.md) | 选相对开片，不对任意一对端点断言。仍余三次正底、重数至少三、二维张量有根空间及单重两数全零 |

## 磁插入的解析路径与真缝的荷

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1031 | [任意多条消元链的数表](analytic/network.md)、[空隙计数](analytic/geometry.md)、[三处围道](analytic/resolvent.md)给[一次三次插入](analytic/insertion.md)在 Banach 空间尺度上的全纯界 | X922、X715、[单腿接触](isolation/insertion.md) | 首版基点物理等于磁。一次插入只损一级参数，未给原格步整体的解析性 |
| X1032 | [有限控制路径](analytic/flow.md)和[真实端差的平均引理](analytic/average.md)给[全段不动的实际访问](analytic/visit.md)的解析恢复及秩一的全部阶必要条件 | X1031、X993、X990 | 任意秩要有界变差。秩一只要求段的极限全在不动集。一阶即自三点零 |
| X1033 | [补缝的两孔配对](closure/seam.md)将锥场中的横向幂传至真实量子切口。[正场后的外部筛选](closure/effect.md)允许任意外测。[错位壁的可分反例](closure/block.md) | X1001–1002 | 沿缝可加硬钉，但尚无分隔面全覆盖。相位矩阵正性不推出单荷核正性 |
| X1034 | [大圆加长](equator/shoulder.md)和[两次实源推进](equator/boost.md)给相对宽度平方乘对数的两端条件信息 | X1020、X996、[两次反向推进](pairsector/boost.md) | 整半球为参考。仍需合并全部位移并控制小角集中 |

## 角势等于三球面强场常数项的相反数

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1035 | [整网 Haar 平均](equator/cell.md)、[逐胞读数](equator/mark.md)和[尖端分档](equator/fine.md)给二次接触处的截短代价 | X1020、X1034、[真实制备](selection/prepare.md)、[完整条件对偶](cofinal/exact.md) | 强度固定后先送格胞宽度趋零 |
| X1036 | [双弧的整外部](equator/biarc.md)、[左侧内带](equator/interior.md)给[端弧的速度加权和](equator/pressure.md) $O(m^{-1/1000})$ | X1034–1035、[两端开缝](selection/opening.md) | $m=T^{1/(3-\Delta)}$。半径与纬度联合平均，框宽取端点距离的 $24/25$ 次幂 |
| X1037 | **[任一伸缩不动磁聚点满足 $m(P)=-\mathcal F(P)$](equator/loop.md)**。由此角势在绝对连续的可积维三变分路径上不变 | X1036、X1000、X945、X979 | 在完整物理网中保留量子条件信息，先格胞、再开角、最后强场。未断言所有不动场的角势相同 |
| X1038 | [固定厚壳的单次交接](interior/capguard.md)及[径向十站折回](sixshell/fold.md)给[漂移的两种局部检验](sixshell/README.md) | X1014–1015、[有孔四配对](comparison/star.md) | 不同半径的壳不能逐项任取停止位置。未证统一保护的五链或指定内齿的延拓 |

## 真实磁矩表与非磁单线的高阶检验

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1039 | [真实任意内测的整壁平移](extended/translation.md)及[特殊共形通量降层](extended/lower.md)给[非磁直线](extended/line.md)与[低速段上的根](extended/rate.md) | X1018、X1026、[物理标量 Ward](pairball/exterior.md) | 降层时要求磁三次对称层为空，非磁底能至三只有一荷且等于三 |
| X1040 | [二阶磁接触](extended/collision.md)与[降层三点变分](extended/triple.md)给**[单荷四点检验](extended/hidden.md)**。可从 X1026 的例外中去掉 X1039 所列单荷且四点常数项非零的点 | X1039、[两端小速度](comparison/stop.md)、[完整谱带连续](copy/physical.md) | 不要求邻场有同样分类。未排除低底荷共存、物理三次多重或有限部分零 |
| X1041 | [磁低谱稳定](analytic/spectrum.md)与[任意重数的分数步](analytic/fraction.md)把解析数表接到[真实格长的一次微分](analytic/actual.md) | X1031–1032、X1026 | 无非磁三次正底，不要求其它荷消失。单独在固定磁谱片上可直接作不动场的解析插入 |
| X1042 | [空位的梯度臂](analytic/point.md)、[逐壳恢复](analytic/shell.md)给**[整张修正磁矩表的实际方程](analytic/drift.md)**。$\dot Y=\mathcal U(Y)v+O(a^2)$、$\dot v=-D(Y)v+O(a^2)$ | X1041、X1021、X1019 | 任意磁重数，基点无非磁底能恰三。$\mathcal U$ 在复 Banach 空间尺度全纯且只损一级 |
| X1043 | **[一维实际选择](analytic/selection.md)** 同段到达别点迫使整个解析漂移芽为零。足够小的一次访问从头至尾只留下解析不动弧 | X1042、X993、X1032 | 一端为指定基点，另一端不动。未排除沿解析不动弧无限移动 |

## 多重三次层上按绝对速度取样

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1044 | [齐次测试的弱极限](occupation/measure.md)和[固定核上的限制](occupation/restrict.md)把占正长度的方向传到较小的子空间 | X1023、[三次函数](mobility/length.md) | 实对称方程的两个端点量相对长度趋零，不要求绝对长度有上界 |
| X1045 | **[任意重数的方向在标量三点零锥上集中](occupation/cone.md)**。[原格同窗应用](occupation/lattice.md)在二维给整张三点矩阵的消失，在三元三次光滑时给实拐点方向 | X1044、X1028–1030 | 基点无非磁三次底荷。仍可能反复变号，尚未从方向分布得到非零净位移 |

## 同一势值的无限解析路径

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1046 | [实际长度上的不动时刻](equator/length.md)给几乎处处共同的有界三次方向。连续选点弧跨过势值区间时必须用无界长度 | X1037、X1032、X945 | 只在不动时刻取导。允许非磁物理荷 |
| X1047 | [局部排除一段势值](passage/local.md)。无非磁三次底且秩至多一，或二维三次式不为立方的局部访问，不动极限上的势值至多可数 | X1028–1030、X1037、X1041–1043 | 不能在此邻域内完成固定下降。未排除绕行许多邻域的同一次访问 |
| X1048 | **[每个避开高重例外的内部水平有双向复返路径](passage/complete.md)**，除间隔统一为正的二重因子时刻外为解析不动弧。[避开判别式零的水平](passage/extreme.md)须有磁维数驻点及相应的混合三点零值 | X1047、X654、X1024 | $m$ 恒定时取 W 失败。未排除路径在紧集中的复返 |

## 完整物理三次带的对称速度

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1049 | [低态对称性及两腿定标](extended/alphabet.md)、[整段传递框](extended/frame.md)和[矩阵伸缩](extended/transport.md)保留全部物理三次标量，真实速度不进入低底荷的激发态 | X1039、X1025、[物理荷的可达性](pairball/reach.md) | 基点为任一不动磁聚点。低底荷的三次态仍进入矩阵的行和列 |
| X1050 | [平移的三次与四次交换子](extended/commutator.md)及[两枚真实三次内测的共同伸缩](extended/probe.md)给**[完整物理速度方程](extended/matrix.md)**。$D_*$ 可取实对称，$v'=-D_*v+O(a^2)$，$D_*'=-4\pi\mathcal C(v)+o(a)$ | X1049、X1039、X990、X1018 | 无非磁谱条件。磁矩速度只见磁投影。将 X1044–1045 用到一次访问仍须处理端点量 |
| X1051 | **[完整物理谱窗的同时零端](extended/endpoint.md)**。相同窗口内的两端可同时向内移至 $v,D_*,a\to0$，任一这样的深处极限还给整张三次表的等距识别 | X1049–1050、[物理谱连续](copy/physical.md)、[盘上的有限带制备](copy/frame.md) | 两端可以有不同物理荷。无需对三次传递表取二阶矩 |

## 角势的单调性及同参曲线上的速度

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1052 | [原格体源的一次微分](equator/insertion.md)、[有号读数的正场壳](equator/shield.md)及[混合差的上盖](equator/density.md)给[不动集上角势的 Lipschitz 延拓](equator/extension.md) | X1037、X1046、[混合压强](screening/wall.md) | 对真实格长按绝对长度的极限曲线，允许非磁荷。延拓只在不动点与原角势认同 |
| X1053 | **[任意有限绝对长度的极限曲线上角势不减](equator/ascent.md)**，两端同势不动则中间全不动。连续选点及有序 Cantor 反复下降中每一点都有三次正底荷或磁重数至少二 | X1052、X1026、[角势取等](pairsector/flat.md)、[三类访问](secant/crossing.md) | 尚未排除长度无界的下降或等势下的复返 |
| X1054 | [有限反射 Gram 检测速率](analytic/pair.md)及[相同参数的距离比较](analytic/distance.md)给[双向倍率下的近五次上盖和速度峰的指数上盖](analytic/plateau.md) | X1042–1043、[磁响应单射](modulus/detect.md) | 后两项取秩一解析弧。距离要求对同一参照场使用不同倍率，尚未得到两场间的相对配对 |

## 完整物理速度的方向选择

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1055 | [在小速度点作单次谱切分](occupation/sign.md)给**[无非磁谱假定的方向选择](occupation/physical.md)**。实际可达秩一则整张三点矩阵在这条线上为零且必有净位移。完整对称层至多二维则极限方向都在整张矩阵的根空间 | X990、X1044–1045、X1049–1051 | 一次访问两端在相同完整谱窗。更高维仍有三次标量零锥限制，允许相反方向抵消 |
| X1056 | [一枚物理腿的磁接触](extended/neutral.md)给[任意三次槽和磁词的真实混合响应](extended/response.md)，原格相邻两步的首项为球孔有限部分 | X1050–1051、X1040、[物理点簇融合](copy/fusion.md) | 基点磁三次层为空，可有多枚非磁三次正底和底能更低的三次激发。仅考虑互离的磁点 |
| X1057 | [有磁三次层时的混合响应](extended/modulo.md)在有限磁表上消去全部接触歧义。若所得商单射，即有[全部可达速度的坐标](extended/coordinate.md) | X1050–1051、X1056、[磁方向检测](modulus/detect.md) | 对基点无谱限制。共同端点的非磁坐标为零要求同窗同磁秩 |
| X1058 | [两正底点和任意真磁体窗](witness/integral.md)及[跨面的正测度](witness/pair.md)。一列磁多项式平方在真空中二阶趋零，在跨面配对下保留全部质量 | [原格正切口](fixed/bright.md)、[整面磁乘子](armmotion/masa.md)、[半面提升](hitting/lift.md)、[整壁径向展开](pairball/radial.md)、X1052 的磁窗积分 | 两端使用同一非磁三次正底对称轨道，测试的横向支撑可以增长 |
| X1059 | **[混合响应模磁接触项单射](witness/injective.md)**，任一不动场均有 X1057 的全部速度坐标 | X1057–1058、[球簇展开](copy/fusion.md) | 只在极限理论中取真空稀有的测试列，回到格长上仅用固定互离磁表 |
| X1060 | **[可达秩一时只留下磁解析弧](witness/choice.md)**。W 等价于 $\mathcal D_{\rm act}$ 不含 Cantor 集。无相同谱窗也可在任意可达秩一的基点旁控制实际绝对长度 | X1059、X1055、X1053、X1043、X1030 | 允许低底荷、三次激发和任意多个非磁底荷。仍待排除解析不动弧的复返和可达重数至少二的访问 |

## 复返弧和角势二次项

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1061 | [磁维数的曲率](analytic/curvature.md)、[混合四点的两个谱展开](analytic/mixed.md)及[首单态的曲率](analytic/thermal.md)给[逐次球孔公式](analytic/repeated.md) | X1042–1043、[首单态带](oddgain/band.md)、[对称反射谱](oddgain/paired.md) | 在单位速度参数的秩一解析不动弧使用，混合四点常数项未定号 |
| X1062 | [复返弧的共同平均](analytic/current.md)。磁与首单态维数的一二阶项有联合积分等式，有限反射 Gram 表有严格的二阶积分限制 | X1048、X1054、X1061 | 整个水平避开二重因子及较高例外。尚未导出矛盾 |
| X1063 | [局部伸缩的交换式](equator/dilation.md)、[正场的二次配对](equator/pair.md)和[球面真空系数](equator/coefficient.md)给待接入的正系数 $\pi^4/3$ | X1037、X1052、[正场壳](screening/wall.md) | 双迹配对的原格识别仍为条件，未证明真实速度平方在整条半轴上可积 |
| X1064 | [前几档的积分与传递次序](closure/order.md)给出筛选真角稀有质量的两种条件 | X1033、[逐边得分](density/score.md)、[单片能量积分](density/integral.md) | 尚未得到活动时间控制 |
| X1065 | [正源下的移动真孔](closure/walk.md)和[两枚错开的锥形半壳](closure/gate.md)给出非磁荷质量在参数对角处的任意预定幂零点 | X1033、[细缝场的环](clock/slender.md)、[横色开簇](smoothing/mass.md) | 各幂需各自选定锥角。异参数时仍有正下界，归一与余面律依赖参数对 |

## 更高物理层的实际表和速度读取

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1066 | [完整物理有限带](extended/band.md)和[准确对偶行](extended/dual.md)给[无散平移的两端指数尾](extended/exact.md) | X1049–1050、[完整首层](screening/low.md) | 任意预定的有限能量上端，代价可依赖上端。无高度假定 |
| X1067 | [连续换基的点表](extended/moving.md)和[应力定标](extended/stress.md)给[非磁距离的横向控制](extended/transverse.md)。两、三点读数可在两端误差内直接给原格速度 | X1066、[物理守恒初级](oddgain/physical.md) | 至中性表的距离控制非磁速度。尚未取得所有表统一的一次速度因子 |
| X1068 | [梯度消元恢复真格标量](equator/primitive.md)，[有号两端的真实正场分离](equator/double.md) | X1049、X1052、[旋度估计](extended/curl.md)、[物理径向展开](pairball/radial.md) | 无非磁谱条件，正源局部先去盒。未完成双迹转移 |

## 两次插入和两份边缘

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1069 | [一层上的单标改写](sixshell/row.md)与[弱坐标的后验差](sixshell/weak.md)把仿射漂移检验化为第五带外侧的单格求和。有足够矩的反对称分解即可消去漂移 | [偏心读数](pruning/eccentric.md)、[内带压缩](modulus/exclusion.md)、[共同面](modulus/outerleg.md)、[弱高斯坐标](pruning/weaksite.md) | 需此前的实际归一割线条件，现有直接分解缺一整字的零边缘 |
| X1070 | [单磁腿的孔系数](equator/contact.md)与[带源双标量](equator/transfer.md)给[移动孔的两条原格 Ward 式](equator/ward.md)及[空间一次矩的尾](equator/tail.md) | X1068、X1039、[实际磁单位](mobility/ward.md) | 需要实际标量的壁一阶费用，允许非磁荷 |
| X1071 | [两点的球面系数保留完整物理范数](equator/physical.md) | X1063、X1068、X1070、[物理点制备](fixed/board.md) | 仍须用相同实际参数把此系数传到整段的角势增量 |

## 完整物理解析表和磁报告的得分

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1072 | [任意物理腿的消元图](extended/network.md)与[整图的伸缩式](extended/identity.md)由[两向接触消元](extended/green.md)给[完整物理插入](extended/insertion.md)及**[统一全纯方程](extended/flow.md)**。修正后的实际表满足 $Y'=\mathcal U(Y)v+O(a^2)$ | X1066–1067、X1042 | 任意预定有限物理能量上限，无非磁谱条件。场的参数尺度损失一级 |
| X1073 | [偏移坐标](extended/offset.md)和[固定带的两处驻定端](extended/stationary.md)给非中性表的横向控制和每层的球面零模方程 | X1072、X1051、[有限带的子群](copy/subgroup.md) | 非中性部分的方程余项为 $O(a\Delta+\Omega_1)$。同一群像的驻定端有 $\Delta\to0$ |
| X1074 | [真壁矩](analytic/wall.md)、[单格 Ward](analytic/cell.md)给[真实磁报告的有限盒得分](analytic/report.md)和[根条件比的一阶指数尾](analytic/root.md) | X1041–1042、[完整报告环](relative/matched.md) | 严格内支的三角报告，有限盒 $L^u$ 上界 $C(1+L)^4a(t)$，$u>1$ |
| X1075 | [解析弧的单位体积 Fisher 信息](analytic/fisher.md)严格正，[参数配对](analytic/match.md)及[一格有界检验](analytic/probe.md)检测实际速度 | X1074、X1043、X1054、[根响应单射](modulus/detect.md) | 实际秩一弧。尚未证明相邻两步的反向控制 |

## 任意环境中的二维可达层

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1076 | [只保留慢簇与可达层的交线](occupation/subspace.md)和[可达平面的一次折返](occupation/turn.md)给**[全段长度的两端上界](occupation/plane.md)** | X1023、X1028–1029、X1044、X1055 | 实变量归纳。只要求二维可达层上限制的三次式不为一次式的立方，不限其它物理层的维数和张量 |
| X1077 | **[三类同段访问中的可达秩二都只余立方](occupation/active.md)**，并给含非磁线时的荷条件。W 等价于 $\mathcal D_{\rm bin}$ 至多可数，也等价于其不含 Cantor 子集 | X1076、X1060、X1053、[正底三点](fixed/fusion.md) | 势值弧及反复下降的每个点可直接使用，无须先取同窗。立方及更高秩情形仍可能有相反方向的抵消 |

## 全部聚点都不动

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1078 | [时间换位](equator/profile.md)和[整条特殊共形运动](equator/diagonal.md)把原格曲率变分接到[固定曲率的对称截断](equator/limit.md)。[小大曲率的两端上盖](equator/curvature.md)可用于有限部积分 | X1063、X1068、X1070–1071 | 两处变分在同一张原格图上比较。接触和尾各自保留两次散度费用 |
| X1079 | **[有号的一步增量](equator/step.md)**。实际校正值在不动端趋于真角势，单位时间增量除以包络平方趋于 $\pi^4\lVert U_0\rVert^2/3$ | X1078、X1037、X1071 | 沿场趋于不动集、段内余量趋于无穷及包络指数趋零的序列读取，$U_0$ 可带非磁荷 |
| X1080 | [峰宽及平方和](equator/peak.md)在不动集的一个共同邻域给出任意长的内部段的有号下界 | X1079、[完整径向展开](pairball/radial.md)、[单镜传递](screen/crossbox.md) | 先将每个包络值分摊给长度在 $1/\nu$ 量级的峰区，再固定小指数。无需共同三次谱隙 |
| X1081 | **[全部磁聚点不动且非高斯共形，角势恒定，原格速度平方可积](equator/global.md)**。$K=F$，$m=-\mathcal F=m_\infty$，$\int H_\nu^2<\infty$ 对每个 $\nu>0$ 成立 | X1080、X1037、X609–610、[平静时间窗](selection/level.md)、[首次到达](secant/crossing.md)、[轴迹取等](pairsector/flat.md) | 不用 W。未由平方可积推出绝对可积。X1060、X1077 中只剩同势值的非退化紧连通集 |

## 相邻格长的真实切向及物理荷读数

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1082 | [粗化通道的一阶收缩](analytic/gain.md)及[逐代实际变化](analytic/iterate.md)给[相邻步的实际加权坐标](analytic/chain.md)和[固定律上的严格信息](analytic/limit.md) | X1074–1075、[共同概率通道](relative/step.md)、[整格根谱](modulus/packet.md) | 在实际秩一弧的内部，根方向是 $\partial U_3 A$，同一通道的相邻步可比。未将同一结论推广到跨访问的同参差 |
| X1083 | [固定尖口的任意速率](closure/cusp.md)及[抽象反例](closure/block.md)，[最低荷的整侧熵率](closure/entropy.md) | X1065、[最低荷分类](oddgain/classify.md) | 速度可预定，空隙下界仍可依赖两点。未约束两侧联合律相对于独立配对的损失 |
| X1084 | [正场外预测的根指数下尾](closure/predict.md)和[穿越小球的相位比较](closure/probe.md) | X1083、[真球正转移](oddgain/fixed.md)、[真外测](oddgain/compression.md) | 可给定整道窄层，在稍宽层仍有两号同时横穿的正质量。宽度差须固定 |

## 小于二阶的变差与位移缩放

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1085 | [最小违反尺度](packing/young.md)、[位移二次展开](packing/scale.md)及[两个快端](packing/fast.md)给多项式梯度极限 | 实变量证明，动机为 X1072 | 变差阶数 $1<p<2$，三点系数沿表有变差控制，表方程有相应 Hölder 余量 |
| X1086 | [半代数最小梯度的长度界](packing/gradient.md)和[多快谱下的慢线](packing/axis.md)把光滑三元式限到[一条完全平坦的临界线](packing/line.md) | X1085、X990、X1044–1045 | 环境三维，复二次方程 $B(z)z=0$ 只有零解 |
| X1087 | [消元的非零四次项](packing/fourth.md)、[两条慢分支](packing/branch.md)给**[光滑三元式的统一 $p$ 变差界](packing/count.md)** | X1085–1086 | 实变量定理。要求三槽限制的定量对称性，尚须核对实际表的误差 |
| X1088 | [实际亏损](equator/deficit.md)、[球面各位置的变分](equator/latitude.md)及[北极与平均](equator/center.md)给[磁压强的有限读取](equator/mean.md)和[同参压强的有号下界](equator/section.md) | X1054、X1070、X1078–1081 | 秩一非退化访问的内部子弧，平均窗内可取同一时刻对所有不动场给出下界，尚缺反向控制 |
| X1089 | [真球后少数角帽的错配上盖](sixshell/clump.md)、[按局部验坏的反演交换](sixshell/swap.md)及[谱隙反例](sixshell/reset.md) | X1069、[内外双图](interior/sphere.md)、[热核](modulus/harmonic.md) | 条件相对配对。换位后抹去少数角块，至少一枚活动位在中间。尚缺补帽后四次配对的比较 |
| X1090 | [任意三次标签的基点插入](extended/base.md)给 $D\mathfrak B_d\,\mathcal U u=-4\pi C_d(u)$ 及非磁商的偏导。[共同远壁](extended/terminal.md)、[旋转](extended/rotation.md)及[两三点形状](extended/shape.md)保留三层矩阵的全部小谱 | X1072–1073、[非磁商](extended/modulo.md) | 读数包括非磁三次激发。未要求方向真实可达 |
| X1091 | [特殊共形壳的放大](extended/enlarge.md)及[回到单位三角形](extended/outer.md)给**[三槽限制下的定量 Codazzi 式](extended/codazzi.md)**及[四次有限部](extended/quartic.md) | X1090、X1072–1073 | 真实对称矩阵 $D_*$，所有非对称项有一自由槽先被 $D_*$ 作用，正三角形三点的一次导数另含定标旋转 |
| X1092 | [二元立方的第四阶](packing/cube.md)、[二元全零的第二次缩放](packing/zero.md)给统一的 $p$ 变差界 | X1085–1087 | 立方时核上四次系数非零。全零时一次变分全对称，四次式定号且无重复复因子 |
| X1093 | [真实三槽误差和基点定标](packing/actual.md)给**[一个聚点的三类充分条件](packing/depart.md)**，各自推出 W | X1081、X1085–1087、X1090–1092 | 全部对称三次层为三维且三次式复光滑，或二维且满足 X1092 的四点检验。另一端允许谱窗分裂。尚未证明必有这样的聚点 |

## 非磁三次激发的消元和原格根对数势

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1094 | [低层的磁图](extended/lowgraph.md)及[配磁词的梯度](extended/excitation.md)在一次原格访问中用可达速度表示全部非磁三次激发，系数在中性表上为零 | X1090、X1072–1073、[高度上盖](extended/height.md)、[全荷到达](pairball/reach.md) | 允许低底荷。未要求单个积分对激发单射 |
| X1095 | [有限控制及非磁位移](extended/control.md)。固定能窗与群像上，低于二阶的有界变差极限只由磁三次驱动 | X1094、X1058–1060、X1081、X1085 | 仅须在有限磁坐标和正底商上控制变差，尚无一般变差界 |
| X1096 | [同一真场的二阶收缩](analytic/strong.md)补 X1082 的长史比较。[有限种通道](analytic/cover.md)及[后验条件熵](analytic/entropy.md)把实际根条件比写成一份势的梯度，每步按整格后验转移加有界源 | X1081–1082、[逐档补读](interior/ladder.md)、[匹配分隔](relative/matched.md) | 初始项按初始格长平方计 |
| X1097 | [真角与私有核的传递](analytic/carry.md)、[低能检测](analytic/read.md)给[真实势的高矩指数局部性](analytic/bounded.md) | X1096、[根低带](pruning/relevant.md)、[单镜传递](screen/crossbox.md) | 本段所用聚点没有三以下或等于三的非磁底。局部使用须付初始项，全部聚点都满足时可一次启动 |
| X1098 | [端点截幅](analytic/clip.md)及[有限盒梯度逼近](analytic/box.md)给**[实际缓增割线无对数线性项](analytic/jordan.md)**和[最近不动弧的速度小量](analytic/near.md) | X1096–1097、X739、X756、[祖先四角](armmotion/rectangle.md)、X1082 | 需未相减的高矩指数尾势。最近弧估计在秩一内部再选小弧。未排除不变割线和归一差逃向大盒 |
| X1099 | [光滑正交压缩](extended/compress.md)、[可同时出现的底荷](extended/compatible.md)给[三元的联合奇异值界](extended/normal.md)与[二维法向曲线控制](extended/conic.md)，将**[X1093 单点判据改到可达层](extended/reduce.md)** | X1091–1094、X1077、[乘积正性](fixed/fusion.md) | 可有任意数目的非磁三次激发。另有一份法向三点非零时的加强，仍未证明必有合格点 |
| X1100 | [低底荷逼近三](analytic/threshold.md)。任一非磁正底低于三就有一列非磁正底从下方逼近三，极限仍为非磁正底 | X1081、[完整物理带](copy/physical.md)、[正底制备](fixed/bright.md)、[整壁传递](screen/crossbox.md) | 因此 X1097–1098 的全局假设可只要求无非磁三次正底 |
| X1101 | [双向换律](equator/overlap.md)、[后验增量](equator/reveal.md)给**[真实势的相对传递](equator/balance.md)** | X1096、[相邻档实验](interior/ladder.md) | 两边各有带共同矩及指数尾的根对数势。一次余项在整格只留平移差 |
| X1102 | [同一中心系数](equator/secant.md)及[相邻步下界](equator/velocity.md)给超一次速度上界。[内部对数式](equator/columnpair.md)及[反向预测](equator/reverse.md)给整盒概率的超一次余项 | X1101、X1082、[整格势谱](modulus/moment.md)、[反向局部性](relative/reverse.md) | 共同参照律，按割线大小的对数长度有缓增及两侧的势。配准后给低矩小量，尚未回到原矩阶 |
| X1103 | [两色骨架](closure/skeleton.md)、[同伦延长](closure/deform.md)、[同片两次重采](closure/patch.md)与[外壳填入](closure/fill.md)给[四种号对都须穿过环](closure/arm.md) | X1084、[同向重采](armmotion/update.md)、[两色四份幂](density/bare.md) | 针对远盒反向比较的失败。四个分路的连通分量仍可能不同 |

## 同参距离和稀有记录

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1104 | [禁用荷](extended/admissible.md)与[磁环带矩阵](extended/annular.md)经[逐步放大](extended/amplify.md)及[全纯读取](extended/stable.md)给[单轨道消元](extended/prune.md)和[进一步的单点选择](extended/trim.md) | X1094–1095、X1099 | 自身能生成三以下非磁底荷的一条三次正底轨道也能消去 |
| X1105 | [两端反演](sixshell/fixed.md)及[单边改用副本](sixshell/replica.md)给消去漂移的单边比较条件 | X1089、[有限极点](modulus/finitepole.md) | 有真实中带，尚需单边换律。若有真实势则另可用 X1098 |
| X1106 | [续场开窗](closure/price.md)及[正壁柱的去场短缝](closure/slot.md)使双缝激活的真空稀有质量至多二次 | X1084、[双缝](twoleg/pillar.md) | 已知固定缝宽时的正下界尚无共同速率 |
| X1107 | [沿弧移动的参照](analytic/anchor.md)取得整盒估计，[任意稀疏表的补读](equator/sparse.md)按各层覆盖数给高矩费用 | X1102、X1082、X1097、[相邻档](interior/ladder.md) | 秩一时选足够大有限二面群。覆盖数上盖不要求单律势 |
| X1108 | [真角两端概率的乘积上盖](rarity/transfer.md)允许另加任意低于完整磁带上限的空间幂误差 | [磁消元](copy/filter.md)、[完整物理带](extended/filter.md)、[有界点预测](aperture/principal.md) | 规定能量以下无额外物理荷。未逐值固定外角 |
| X1109 | [同参割线的对数盒和小概率测试](rarity/peak.md)及[整盒对数式](equator/ancestor.md) | X1107、X1102 | 秩一非退化穿越内部，须有真实势。对数盒的上盖不用 X1108 |
| X1110 | [细层资料的近远改动](rarity/guard.md)、[精确零梯度和小势](rarity/lift.md)使[条件于稀有测试的整盒似然比必须跳到极端](rarity/gap.md) | X1108–1109、X1101–1102 | 固定穿越内点，指定的高能带中无非磁物理荷。一侧实际样本读到整盒极端比值的概率仍待控制 |
| X1111 | [共同窗的相容轨道](extended/window.md)与[未出现时的坐标](extended/onset.md)给[任一相对开片上的单轨道判据](extended/single.md) | X1104、X1081、X1058–1060、X1055 | 片内无三次磁线，保留的非磁正底轨道中任意两条不相容。允许在一次访问内反复更换轨道 |
| X1112 | [近端遮挡而保留完整中带](sixshell/side.md)及[只保护一处的局部变化](sixshell/local.md) | X1105、X1089、[切口分隔](relative/bandcut.md) | 两份更远的辅助报告不互换。尚未去除依赖活动位的遮挡 |
| X1113 | [同一份粗细表上的逐孔比较](equator/excision.md)给整盒极端比值概率上盖 $C R^3 B^{-1+\delta}d^\rho L^{a\rho-3}$ | X1107–1109、[逐档补读](interior/ladder.md) | $B$ 为小负幂量级的对数似然阈值，需按幂选择完整磁带。X1110 所需升档倍率仍大于 $B^{1/3}$ |
| X1114 | [固定真角面保留在势中](analytic/face.md)、[整块平移差](analytic/tile.md)经[两面检验](analytic/twice.md)给[大值集中项的递推](analytic/spike.md) | X1096–1097、[完整物理带](copy/physical.md) | 该集中项不要求无非磁三次正底。普通部分在局部平移差的商中尚缺收缩 |
| X1115 | [母柱在背侧的单向支配](closure/back.md)允许在正柱尽头接任意铁磁端图，给[未读外臂的通带](closure/passage.md)及[沿带的解析移动](closure/slide.md) | X1106、[正室延长](twoleg/neck.md)、[单臂](pulserow/branch.md) | 背侧须保留母柱作用。取得的带仍有两条无界横场 |
| X1116 | [一处固定分位数的指数放大](extended/cap.md)给真角两端事件积的任意严格小于一次的幂上盖，[近端逐级偏心缩帽](sixshell/refine.md)保留完整中带 | [两环](multiplication/ring.md)、[单轴比较](screening/cluster.md) | 尚待分位数检验 |
| X1117 | [三段磁壁传递](rarity/pair.md)给**任意联合测试相对独立边缘积的正幂误差**及额外空间高幂 | X1108、[真空与其余层](copy/purity.md) | 附加幂按磁空间完备的高度选取，不计联合分箱数 |
| X1118 | [长路径上的预测在短路径必跳](rarity/train.md)给[多条平行空隙同时放大](rarity/stretch.md)的负对数概率传递 | [正步比较](locality/product.md)、[中板范数](locality/triple.md)、[实段外推](entropy/reverse.md) | 原格结论，所费固定多项式，无需 X1117 |
| X1119 | [近端逐级偏心缩帽](sixshell/refine.md)保留完整中带 | X1112 | 最小帽仍有多枚探针 |
| X1120 | [续场后的单口试验](closure/single.md)给[同层两处删键的平方尾交叠](closure/overlap.md) | X1115、[续场开窗](mask/window.md) | 反例必要条件。两处删键在横向投影分开 |

## 多盒反向概率和真实接缝

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1121 | [自由盒中的共同传递](rarity/vacuum.md)给**[任意多只格盒的独立抽样反向对数尾](rarity/grid.md)**，允许另一份实际律的小盒读数相对正常时作比较 | X1118、[热对角](operator/return.md)、[逐片补棱](entropy/iterate.md)、[单盒正矩](entropy/nearly.md) | 三轴直积切分，常数只损长宽比的多项式。原格不要求磁空间完备 |
| X1122 | [周期缝的开合](equator/seam.md)给全格和周期格的两向负对数比较。[逐档取稀](equator/grade.md)在已有缝处保留较粗的实读 | [正转移](entropy/ratio.md)、[逐档补读](interior/ladder.md)、[任意形状带](relative/bandcut.md) | 前者各轴须有一缝，后者在旧缝处只按最粗格距给分隔指数 |
| X1123 | [同一批稀有样本上的整表和开缝表](rarity/mesh.md)，两者须给出相隔任意固定对数幂的概率比 | X1110、X1121–1122 | 依缝宽选足够高的完整磁带。与 X1122 的条件指数仍不匹配 |
| X1124 | [零场端面的平滑](analytic/spline.md)及[薄片](analytic/plane.md)给[所有位移的反射下界](analytic/slab.md)，由[横向和消失](analytic/contact.md)得**[实际势的全阶矩和指数层尾](analytic/absolute.md)** | X1114、[反向对数矩](entropy/iterate.md)、[内外密度](aperture/cube.md) | 同一充分晚的等比轴。去除势上盖的非磁底能条件 |
| X1125 | [带补读的原混差](analytic/coarse.md)给**[平滑代表相邻步公式](analytic/commute.md)**，[长方体改写](analytic/rewrite.md)给两份样本上逐项准确的真角恒等式 | X1124、[整格胞预读](analytic/entropy.md)、[逐档补读](interior/ladder.md) | 平移差原函数有共同矩。地方补读近似的例外集限于本侧真实联合律 |
| X1126 | [远处分盒](analytic/remote.md)给**[四处相离的小孔可免磁带](analytic/puncture.md)** | X1113、[有限高度限制](extended/restriction.md)、[同时切盒](transmission/finite.md) | 仍须处理共同顶部异常。外端包围中心时不能径用小盒式 |
| X1127 | [两半预测缺额](closure/far.md)及[移口的线性代价](closure/linear.md) | X1120、[正转移](entropy/ratio.md) | 反例条件。预测面离删键按宽度的对数增长时仍有负幂损失 |
| X1128 | [远处换图](extended/port.md)和[无限柱切段](extended/axial.md)给[整带的极端比值](extended/sheet.md)。[格长比较](equator/level.md)、[单板](equator/cylinder.md)给[同时三个方向](equator/slab.md)，[帽内窄圆环](sixshell/rim.md)保留大部分报告 | X1110、X1117、X1119、X1121–1123 | 稀有测试反例的必要条件，按幂预设磁带。各板仍绕满横截面 |
| X1129 | [逐边 Schur 权给正转移短步的准确幂](extended/schur.md)，可[改变无限柱的一条横向周期](extended/circumference.md) | [正转移](entropy/ratio.md)、[无限柱切段](extended/axial.md) | 缝宽与周期可比。不限于稀有测试反例 |

## 同外圈下的真实试验

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1130 | [在第二份真后验上按色补读](trial/color.md)给**[只要求第一份表在局部受支配的整盒对数下界](trial/bound.md)** | X1124–1125、[预读整格胞](analytic/entropy.md) | 单向下界。两表同外圈，局部半宽 $O(L^4)$，例外质量按 $L$ 指数小，不付格胞原格面积 |
| X1131 | [同一不动律的双向代表列](trial/orbit.md)给[带原函数的三个平移差及小势](trial/flux.md) | X1130、X1125、X1101–1102、[固定参照的分解](rarity/lift.md) | 双向对数步内的同参距离上盖及三次投影配准。每一份有限表只检验局部即可消去平移差 |
| X1132 | **[整盒所有高比值归到局部或远外圈](trial/pair.md)**，可直接用于 X1110 的极端部分 | X1130–1131、[覆盖数](equator/sparse.md) | 无高能磁带要求。用在稀有粗层测试上尚需估计各项的条件概率 |
| X1133 | [实际访问上低底荷排除后的传递幂](trial/rate.md)及[远外圈的真空消去](extended/exterior.md)给[局部费用按截幅求和](trial/weight.md)的应用范围 | X1108–1110、X1126、X1132、[整荷消去](extended/restriction.md) | 可选任意严格低于首枚不小于三的非磁底能的幂。无需排除底能在三以下的荷 |
| X1134 | **[任一磁三次秩至多一、非磁底能避开 $[3,3+3/\sqrt2]$ 的聚点推出 W](trial/rank.md)** | X1081、X1096、X1101–1102、X1109、X1124–1125、X1130–1133、[秩一选择](analytic/selection.md) | 包括完整物理空间等于磁空间且秩至多一的情形。不需自三点或四点检验。未证必有符合条件的聚点 |
| X1135 | [平移体积](equator/disperse.md)给稀有测试上的单盒上盖。[同时删去许多孔](analytic/erase.md)只留预定网格，[单张原格面](analytic/slice.md)可按接近一次的幂控制壁费 | X1126、X1109、[高阶平移](concentration/wall-motion.md)、[单层正性](locality/slice.md) | 体积幂恰为三。单面法还允许反射半正定的正厚度插入 |
| X1136 | [两道薄壳](equator/annuli.md)加强为**[任意多壳的极小参照事件](equator/detector.md)**，[两侧余项传播](equator/remainder.md)将普通概率项与壁费用的乘积分开 | X1133、[完整报告环](relative/matched.md)、[反向对数矩](entropy/iterate.md)、[固定场球面](multiplication/weak.md) | 多壳替换可以在带有外读数的四倍自由盒上用。固定参照概率能取任意预定幂 |
| X1137 | [紧直角的两份真表](closure/corner.md)与[自由端贴壁带代价](closure/lip.md)，[单侧方向的遮挡事件](sixshell/defect.md)和[跨组二次差](sixshell/cross.md) | X1127–1128、[正柱传递](twoleg/pillar.md)、[角向三次泛函](pruning/triangle.md) | 两条单独路线，分别仍缺内帽同时激活的排除和局部角向原函数 |

## 局部费用的两种迭代

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1138 | [极小参照事件](renewal/window.md)在[没有近处费用时的真实平方根上盖](renewal/stop.md)，由[自由盒内的近区收缩](renewal/step.md)得**[对数盒的相对概率界](renewal/peak.md)** | X1132–1133、X1136 | 基点只需没有非磁三次正底。另用实际窗口的中心配准 |
| X1139 | [镜像两处同时激活](extended/reflection.md)给局部事件在壁预测中接近一次的幂 | X1132–1133、[单镜到整壁](screen/crossbox.md) | 同一配准和底能条件。用于 X1140 时也不需要假定实际完整空间等于磁空间 |
| X1140 | **一份聚点磁三次秩至多一且无非磁三次正底即得 W**，见[多壳](renewal/rank.md)及[镜像](extended/simple.md)两条推导 | X1081、X1109、X1134 的固定参照段、X1138 或 X1139、[秩一选择](analytic/selection.md) | 去除 X1134 中所有严格大于三的底能条件。尚未排除每个聚点都具有高磁秩或非磁三次正底 |
| X1141 | [对每条可自行生成低底荷的轨道用同一高度消去](extended/eligible.md) | X1104、X1140 | 单点判据可允许全部非磁三次底轨道各自生成三以下非磁底荷。若还有低底荷，这样的磁秩至多一聚点本身不能出现 |
| X1142 | [有界正作用的两只独立高盒](closure/elbow.md) | X1137、[两室独立延长](twoleg/neck.md) | 完整空间反例的必要条件。高处只余一道竖直正墙 |

## 保留全部磁中心的增长盒估计

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1143 | [未配准的整表检验](precision/input.md)和[有界项始终乘完整镜像对](precision/double.md)使误差可压至[任意高幂，壁上相对于不动律只付常数](precision/scale.md) | X1131–1133、X1136、X1139 | 任意磁三次秩。实际传递有任意一个严格大于三的可用幂，窗口内有共同距离上盖 |
| X1144 | **[半宽 $d^{-\tau}$ 内两侧对数比至多 $d^{\sigma/2}$，合计例外质量小于任意预定的 $d^M$](precision/ratio.md)** | X1143、[固定磁带](multiplication/weak.md) | 所需窗口长度为依赖 $M$ 的固定倍对数。$\tau,\sigma$ 可不依赖 $M$，没有所有阶共同的收敛半径 |
| X1145 | [整盒一次式在原 $\rho$ 阶概率根距离上的误差](precision/tangent.md)，达到半峰的盒半宽有界 | X1144、X1102、[全部矩的谱尾](relative/variation.md) | 所需窗口距离上盖与当前层同阶。任意磁重数 |
| X1146 | [从最近出界取得双向余量](precision/depth.md)及**[任意磁重数的真实一步检测与有限柱配准](precision/speed.md)** | X1145、X1081、X1096、[真实表方程](analytic/drift.md)、[固定核插入](analytic/limit.md) | 无非磁三次正底的基点。速度包络不被时间尾盖住时有 $w\lesssim d^\gamma$ 及 $d\asymp\lvert x-x_*\rvert$ |

## 三次中心的各阶实际方程

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1147 | [联合表上的准确补读差及高矩小势](taylor/local.md)与[形式前缀原函数](taylor/prefix.md) | X1131、X1144、[鞅差总和](equator/balance.md)、[多项式层权](relative/graded.md) | 任意磁秩，仍取无非磁三次正底基点的共同对数窗口 |
| X1148 | [实际条件对数和后验的 Taylor 公式](taylor/posterior.md)给[势及归一泛函的两组真实递推](taylor/update.md) | X1147、[内部对数](equator/columnpair.md) | 真实律只在两端使用，误差可取任意固定幂 |
| X1149 | **[任意固定阶的有限维漂移与全部柱泛函](taylor/center.md)**。中心参数为实际磁三次层，可直接换到真实柱 | X1145–1148、[全部矩下的势谱](relative/variation.md)、[反向收缩](relative/graded.md) | 形式方程唯一，未给统一解析半径 |
| X1150 | [一步导数与幺幂标记的交织及正配对](taylor/metric.md)，得到按阶的反对称误差控制 | X1149、[驻定两点互易](weakform/reciprocity.md)、[复弧整依赖](weakform/jet.md) | 同一规则预留中央一位。先求导再取驻定商 |
| X1151 | [真实柱的共同嵌入与时间尾](taylor/chart.md)给**[任意无非磁三次正底开片内稠密的对径连通正式方向](taylor/direction.md)** | X1149–1150、[方向](relative/direction.md)、[实形式取弧](relative/arc.md)、[共用标记](relative/family.md) | W 失败的必要条件。磁重数为二时要求中心漂移在该稠密集上所有阶为零 |

## 磁表与非磁正底的细分

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1152 | [每腿的远标记](analytic/mark.md)及[两不动律的磁响应](analytic/extract.md)，保留[所有小间距](analytic/collision.md)。[任意位置的奇表](analytic/predict.md)、[远乘积](analytic/word.md)及[合并](analytic/merge.md)给**[当前实际磁坐标的同一割线](analytic/resolve.md)** | X1144–1146、[磁谱](modulus/packet.md) | 任意磁重数，实际窗口。先固定磁腿数，允许重合磁窗 |
| X1153 | [局部消元](leaf/ideal.md)、[反对称换位](leaf/switch.md)、[活动腿](leaf/leg.md)给[任意短控制只依赖末位的解析图](leaf/commute.md)。[形式驻定根](leaf/formal.md)决定整张磁表的严格控制方程 | [磁插入](analytic/insertion.md)、[解析控制](analytic/flow.md)、[正式标记互易](weakform/reciprocity.md) | 第一部分在共同磁秩片上。形式部分不预设常秩，未要求任意形式路径收敛 |
| X1154 | [低磁替换和全阶位置积分](leaf/slot.md)给[不动律的全纯字母读数](leaf/report.md) | X1153、[实核收缩](relative/step.md)、[接触](multiplication/contact.md) | 实际不动律、指定的一类通道。独立复表上并未要求正性 |
| X1155 | [保正磁环带](extended/bright.md)和[实表控制的三次正底行](extended/lamp.md)允许[另付正幂的标量和闭矢量传递](extended/reserve.md)及[带非中性误差的相对精度](extended/relative.md) | X1136、X1143–1145、[跨面磁测试](witness/pair.md)、[偏移读数](extended/offset.md) | 允许非磁三次正底。非中性误差指数可很小 |
| X1156 | [保正的单轨道投影](extended/orbit.md)、[正反真空坐标](extended/ray.md)给[任意两端幂另付两向乘积](extended/both.md)及[有限磁柱的近二次不足](extended/product.md) | X1155、[高带模板](rarity/transfer.md) | 用由幂决定的有限组真空坐标。尚未消去该乘积 |
| X1157 | [有限上墙](closure/stem.md)、[贴壁细棱](closure/rim.md)及[外场下指数变小的恢复事件](closure/witness.md)，另有[局部换核](sixshell/change.md)和[只读单帽的四形式](sixshell/path.md) | X1137、X1142、[正场壳](screening/wall.md)、[四形式](weakform/tetrahedron.md) | 保留各自的几何缺口。尚未证得完整空间等于磁空间 |

## 由形式驻定回到解析磁表

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1158 | [单柱重复及空隙和](leaf/seed.md)、[局部插入](leaf/local.md)给**[任意阶驻定字母泛函等于全纯磁读数](leaf/return.md)** | X1153–1154、[正式整格谱](relative/variation.md) | 指定通道，所有盒共享磁表解析域，正性半径可依赖盒 |
| X1159 | **[任意形式弧从解析磁表的三次带读出中心漂移首项](transport/order.md)** | X1149–1150、X1153、X1158 | 实或复。每条弧按自己的路径作提升 |
| X1160 | [中心漂移全零等价于同维数的解析磁图](transport/sheet.md)。若 W 失败，**[每个无非磁三次正底的二重磁中心都须满足这一条件](transport/patch.md)** | X1140、X1151、X1159 | 单个这样的点上，一枚矩阵元沿任一常控制的任一非零系数已足以推出 W。未证该系数必存在 |
| X1161 | [局部后验步](analytic/corner.md)、[两个端点](analytic/endpoint.md)和[消元的逆](analytic/close.md)给[长链割线](analytic/tail.md)及[实际三次带的超一次精度](analytic/matrix.md) | X1144–1146、X1152、[磁表方程](analytic/drift.md) | 先固定字母倍率再选消元倍率。单链，不含全部图的强余项 |
| X1162 | [保正标记的消元链](extended/chain.md)给[两向正底的全纯读数](extended/scalar.md)及[各自在本方向严格正的斜率](extended/slope.md) | X1155–1156、[联合表](extended/network.md) | 适用非磁三次正底。其余底能的坐标在可达层导数为零，尚缺对真实绕行的排除 |
| X1163 | [无场中心管与纵向两端](closure/tube.md)，[完整中带的选择](sixshell/choice.md)和[相位平均后的源差](sixshell/phase.md) | X1157、[同外总差](weakform/path.md) | 前者横向失去平移，后者尚需处理换带取决于报告的导数 |

## 从任意形式方向取得收敛弧

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1164 | [高幂代入给弧终点的新控制](transport/terminal.md)及[法向微分的消失阶](transport/linear.md) | X1159、[共同的等式代数](taylor/metric.md) | 任意磁秩。允许多重零，不先假定驻定集合光滑 |
| X1165 | [孤立弧的法向秩](transport/rank.md)配合[收敛级数的隐函数](transport/inverse.md)，得**[任意实或复形式驻定弧都可保留指定有限阶改成收敛弧](transport/arc.md)** | X1164、[形式素理想](relative/family.md)、[短控制](analytic/flow.md) | 因而 X1151 的全部方向都能用解析弧实现。正向一步精确成立，尚无共同实区间的全盒正性 |
| X1166 | [允许非磁三次正底的同片不动律](extended/fixed.md)经[一份共同消项多项式](extended/extract.md)取得[固定磁点表的全阶割线](extended/jet.md)及[可求长不动路径方程](extended/arc.md) | X1149、X1155、X1159、[同窗](extended/README.md) | W 失败时，若某片形式驻定维数至多一，内有真实相对开解析弧。仍需排除实际样本沿弧移动 |
| X1167 | [单口硬正面再开镜像口](closure/latch.md)及[整带翻转的单个选带差](sixshell/gate.md) | X1163、[板内平移](mask/window.md) | 双口同时命中稀有事件及单个全局选带的影响仍未消去 |

## 任意磁秩的驻定解析集合

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1168 | [复形式分支的满秩收敛族](transport/wedge.md)给**[约化驻定理想的收敛生成元](transport/reduced.md)** | X1165、[Gabrielov 秩定理](https://arxiv.org/pdf/2008.13130#page=3) | 形式漂移的各分量仍可能不收敛，约化零集已有解析方程 |
| X1169 | **[驻定解析集合上的磁表、字母图及精确切向方程](transport/graph.md)** | X1158–1159、X1164、X1168、[强单射](https://arxiv.org/pdf/2008.13130#page=5) | 读数的解析代表可跨过奇异点。实现真实概率的范围仍未知 |
| X1170 | [逐阶势与得分](analytic/exponent.md)、[整圈条件分隔](analytic/regional.md)和[单腿后验](analytic/polynomial.md)给[同时控制对数多个局部项](analytic/boundedword.md) | X1144、X1149、[完整厚带](relative/bandcut.md) | 只给固定阶，常数可依赖于基点 |
| X1171 | [每腿本圈预测的乘积上界](analytic/ring.md)及[多个远标记](analytic/many.md)给[增长腿数的磁矩](analytic/manyfield.md)及**[形式漂移全零时整张表范数上的任意阶实估计](analytic/full.md)** | X1152、X1158–1160、X1166、X1170 | 同片不动律允许非磁三次正底。实际序列仍要求无此正底。没有从平坦性推出偏差为零 |

## 共同原点和实报告盒

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1172 | [约化代数中的高矩代入](analytic/remainder.md)、[多个标记](analytic/filtered.md)和[全纯代表](analytic/restricted.md)给**[任意磁秩和漂移下整张真实表到约化图的距离](analytic/proximity.md)** | X1149、X1166、X1168–1171 | 邻近不动场差为任意预定幂。实际场在无非磁三次正底时另付一步速度的固定幂 |
| X1173 | [全维图的共同原点](transport/anchor.md)及**[无非磁三次正底时满秩柱像不含开球](transport/void.md)** | X1146、X1160、X1171 | 后者不要求漂移恒零。未证像的面积为零 |
| X1174 | **[每个开片中可在较小片上使每个连通聚点集共用一张光滑解析磁图](transport/restrict.md)**，各图的共同柱原点构成零维集合 | X1153、X1166、X1169、X1172–1173 | W 失败的必要条件，允许任意非磁荷。保留维数 $k=1$ 时有真实相对开解析弧。未排除从外部反复经过该片 |
| X1175 | [保留真实未动字母](leaf/size.md)和[局部区域求导](leaf/region.md)给[整盒各阶系数增长](leaf/history.md)。[无分母子式](leaf/minor.md)给[一侧带号的矩形传播](leaf/rectangle.md) | X1153–1154、X1158、[完整报告圈](relative/matched.md)、[四角条件耦合](armmotion/rectangle.md) | 需要解析图上统一的球孔等式及所用祖先盒归一差的矩上盖。允许带号参照，尚有对数距离的范围限制 |

## 同参磁速度和两处联合事件

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1176 | [用首磁层作局部迭代](extended/label.md)，给[固定实际柱的指数精度读数](extended/report.md)、[冻结后的一步二次误差](extended/letter.md)及[真实整盒总变差](extended/variation.md) | X1154、X1162、[物理偏移表](extended/offset.md) | 允许任意非磁荷，固定柱的一步误差常数可按盒体积指数增长 |
| X1177 | [非磁点在真壁一阶的小量](extended/small.md)使[整盒步上的非磁速度另付正幂](extended/gain.md)，经[高度积分](extended/integrate.md)得[同参磁速度的上盖](extended/angle.md) | X1156、X1162、X1176、[整盒配对](equator/reverse.md) | 两向正底量的近二次，另付总速度乘横向正幂及任意高幂。需要同参柱配准 |
| X1178 | [真实磁秩一解析弧内部的逐时刻配准](extended/interior.md)和[非负正底量对全速度的限制](extended/positive.md) | X1166、X1177、[可达层收缩](extended/reduce.md) | 允许多枚正底，尚缺法向量沿长时间的控制 |
| X1179 | [有限串双口振幅](closure/chain.md)给[共面双口的共同二值记录](closure/label.md)。[指定中带重抽](sixshell/repair.md)和[相对面的两个缺口](sixshell/window.md)给[同面两帽对数尾的充分条件](sixshell/diagonal.md) | X1167、[联合谱锥](../ward/flux/cone.md)、[整带分隔](relative/bandcut.md) | 第一条需排除共同非退化记录，第二条的条件上盖尚未证明 |
| X1180 | [稀疏多份拷贝将实带号表的一盒负质量放大](leaf/replica.md) | X1154、X1158、[真空替换](leaf/slot.md) | 若总变差在无界半径列只有多项式增长，则已是概率。尚未取得这一增长上盖 |

## 任意层数的几何壳与两条实际轨道

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1181 | [多道自由壳上的真实乘法](leaf/shell.md)与[按对数半径的磁图求导](leaf/cylinder.md)给**[几何缩小报告的带号分隔](leaf/nested.md)** | X1175、[真实匹配](relative/matched.md) | 有正比例的完整壳，允许移动中心。复参数半径可与层数无关 |
| X1182 | [真实一侧的双端中心化](adaptive/contrast.md)及[单格报告树](adaptive/tree.md)给[带号根差的条件判据](adaptive/criterion.md)。[边缘组代价有磁化下界](adaptive/dual.md) | X1181、[磁腿与块平均](relative/step.md) | 在有共同余量的倍率族上，把全部边缘步算作失败会与下界冲突。仍缺重叠区域的分解和归一差上盖 |
| X1183 | [随参照移动的投影](analytic/mobile.md)、[子位移平均](analytic/carrier.md)、[平移误差](analytic/phase.md)给[实际低层的有限观测](analytic/signal.md)与[两条实际链的递推](analytic/couple.md)，进而有**[两动点的柱速度差](analytic/twostep.md)** | X1124–1125、X1133、X1146、[真实低层识别](equator/reverse.md) | 实际参照无非磁三次正底，混合矩接近二，双向折扣窗口。两律互距可远小于各自到基点的距离，尚未消去大盒峰 |
| X1184 | [常控制的正底归零](extended/straight.md)和[解析提升](extended/lift.md)得到[多正底下的中性误差](extended/section.md)。[任意阶实际位移](extended/series.md)、[当前表移位群](extended/clock.md)给[有限步对所有固定次导数的检验](extended/sample.md) | X1162、X1176–1178、[完整物理运动](extended/offset.md) | 解析提升另有横向积分要求。移位按速度的任意固定阶，不要求额外积分 |
| X1185 | [上半截面恢复共同位](closure/surface.md)与[两侧负号](closure/negative.md)经[整簇强度](closure/intensity.md)给**[一枚负号整簇中两条异侧的口到口开路](closure/signal.md)**。另有[两帽的定尺度检验](sixshell/link.md) | X1179、[两色振幅](../os/cluster.md)、[真球](clock/trace.md) | 第一条是额外荷的必要条件，第二条尚缺一份定尺度的反向比较 |

## 高矩实际一步和共同条件

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1186 | [多位真壁的高矩对角项](analytic/diagonal.md)、[实际低层字母](analytic/subcell.md)及[标量臂的平均](analytic/pile.md)给[空盒散度](analytic/void.md)及[单格长历史](analytic/longcell.md)的高矩分解 | X1183、X1133、[标量臂](analytic/point.md)、[实际梯度](extended/history.md) | 无非磁三次正底，任意磁重数，一阶的指数小余项另计 |
| X1187 | **[相邻真实步的概率差有任意固定有限矩的速度上界](analytic/score.md)** | X1186、[整盒的领口分解](analytic/report.md)、[真实整链](analytic/chain.md) | 每个矩阶先选小折扣指数。跨时刻用各步之和，未以端点柱距替代总长度 |
| X1188 | [远端投影按本地环带付费](adaptive/local.md)，共同条件下同时出现许多高费用点的概率指数小 | X1181–1182 | 逐次改变条件时，混合矩本身不保证相同上盖 |

## 两帽对齐与真实短段的配准

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1189 | [移动势的高矩估计](analytic/small.md)及[反向高矩](analytic/duality.md)给[两端强表距离的改进](analytic/amplify.md)，进而有**[实际段两端的高矩配准和速度差](analytic/segment.md)** | X1183、X1187 | 无非磁三次正底。柱差外只付任意固定次的段长幂，段内可折返。尚未去掉段长 |
| X1190 | [非磁行对一般输入的估计](extended/row.md)、[私有核的正预测](extended/private.md)、[只扣磁层的衰减](extended/decay.md)给[单个势的费用](extended/budget.md)及[两动点差式](extended/twin.md) | X1183–1184、[偏移表](extended/offset.md) | 任意非磁荷及 $1<\rho\le2$。仍付参照非中性距离的近二次量 |
| X1191 | [横场下盖](closure/orthogonal.md)、[负号簇尾](closure/reach.md)、[混合压差](closure/mixed.md)及[垂直屏的选择](closure/screen.md)给**[同一开闭表的三枚双侧整簇](closure/three.md)** | X1185、[双口](closure/label.md)、[正壁](closure/README.md) | 非平凡共同记录的必要条件。未排除两色混号 |
| X1192 | [单个重抽的复时间移动](sixshell/walk.md)、[端面绝对连续](sixshell/endpoint.md)给[联合芽支撑行的两侧读法](sixshell/support.md)。[薄层](sixshell/tube.md)及[有限混合](sixshell/bin.md)、[角环投影](sixshell/chart.md)给[实际密度紧性](sixshell/compact.md) | X1179、[切口](twoleg/slit.md)、[球面芽](clock/trace.md)、[实际角表](interior/guard.md) | 使用指定真场及读区，不含独立后验的一般逆尾 |
| X1193 | [第三份样本对齐两半支撑行](sixshell/align.md)，经[单环交换](sixshell/three.md)得**仿射切向的 $J(H)=0$** | X1179、X1185、X1192 | 要求[真实前史](rayleigh/switch.md)及两个点态的[四角条件](sixshell/diagonal.md)。只消去该切向的线性漂移 |

## 形式漂移的解析替代

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1194 | [驻点出发的有限阶横向检验](transport/probe.md)及有限个赋值给**[形式漂移理想的整闭包有解析生成元](transport/valuation.md)** | [终点检验](transport/terminal.md)、[约化图](transport/graph.md)、[Rees 赋值定理](https://www.math.purdue.edu/~iswanso/reesvals.pdf#page=6) | 所有磁秩。形式弧上准确保留消失阶，未断言原理想已有收敛生成元 |
| X1195 | **[任意相对阶的解析漂移和相对配对](transport/force.md)**。实步的误差为相对指定高阶加任意阶绝对量。[整表及固定柱的解析代表](transport/thick.md)计到漂移首次出现前一阶 | X1194、[共同中心配对](taylor/metric.md)、[逐弧字母恢复](leaf/return.md) | 真实步应用到无非磁三次正底处。对小于所有柱距幂的实际速度，尚缺相对精度 |
| X1196 | [非中性距离对整盒一步的增益](extended/increment.md)给[真实同参的磁速度与高矩距离上盖](extended/match.md) | X1190、X1178 | 允许非磁底。仍有非中性坐标的近二次误差 |
| X1197 | [真实双后验在多壳上的交叉误差矩](leaf/alarm.md)与[同一份条件下的外移投影](leaf/outward.md) | X1181、X1188 | 完整内外端，整圈激活时未去掉最小原子代价 |

## 两次访问与任意有限格胞树

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1198 | [局部有号和](analytic/signed.md)、[有限小组](analytic/clump.md)、[同号镜像](analytic/reflect.md)及[远近吸收](analytic/absorb.md)把整盒两动点的似然交给[同薄圈内表](analytic/thin.md)和[面积估计](analytic/area.md)。得[对数盒的相对精度](analytic/wash.md)和**[任意两端的共同柱配准](analytic/uniform.md)** | X1189、[同圈试验](trial/bound.md)、[反号偶表](replica/entropy.md) | 无非磁三次正底。取消段长，实际端点可来自两次不同访问。保留两端速度与时间尾的任意固定幂 |
| X1199 | [第一核的高矩](extended/volume.md)及[恢复原矩与原盒权](extended/mutual.md)给[两个端点的共同折扣距离](extended/pair.md)。另由[两帽对齐后的割线](sixshell/secant.md)消去任意额外荷下的归一柱步差 | X1190、X1193 | 前者还付非中性距离，后者须给与互距相适应的双向窗口，独立使用 |
| X1200 | [多口树](closure/tree.md)、[各口分组的共同判据](closure/partition.md)及[沿空带移动](closure/packet.md)给[两色负号同时接另一口](closure/simultaneous.md) | X1191、[异色双臂](risk/bands.md) | 尚不能把一维的可和估计铺满二维开口 |
| X1201 | [母格空带及活动组](leaf/collar.md)能将局部新壳的宽度放至任意大的固定值。[任意格胞树的几何](adaptive/mesh.md)给**[每次只启用一枚新字母的总费用](adaptive/insert.md)** | X1181、X1197、[局部导数](leaf/region.md) | 可以保留不在当前路径上的已读细枝。激活最外一份预留壳时仍不保证有新的分隔 |

## 依实际占格数计费

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1202 | [双份后验的局部对称改权](adaptive/defect.md)及[逐区交换](adaptive/dense.md)给**[任意有限树的带号子式上盖 $C\exp(-c\sum R_i+C n\lvert t\rvert)$](adaptive/stack.md)** | X1201、[预读检验](relative/matched.md)、[逐棵计数](multiplication/uniform.md) | $n$ 为树总节点，$R_i$ 是依各壳格宽的厚度。仍有体积费用 |
| X1203 | [逐次增读的预测乘积](sixshell/history.md)及[不动场真球版本](sixshell/heatpath.md)，另有[一份固定外投影后仍须实际走出初始母格](leaf/exit.md) | X1188、X1197、X1201 | 历史必须在固定末端相应邻域之外。仍不保证每次得到新壳 |
| X1204 | [中心行约束](analytic/pin.md)、[实际齐次列](analytic/homogeneous.md)及[字母势](analytic/lifted.md)给[同一有号测度的近二次割线](analytic/twoaxis.md)和[跨层条件核的相对精度](analytic/scatter.md) | X1198、[核相容](analytic/carrier.md) | 无非磁三次正底。容许多项式对数个位置，模截断外一阶极小 |
| X1205 | [一批补读](extended/lot.md)把[双向切向恒定保留到略低矩](extended/parcel.md)，原矩逃向大盒须有[指数高尾和重复命中](extended/escape.md) | X1199、[覆盖计费](equator/sparse.md) | 允许非磁三次正底。尚未排除原矩的高尾 |

## 两端真实割线和硬正壁

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1206 | [单枚预测](analytic/sensor.md)、[双点校准](analytic/adjust.md)和[树展开](analytic/projector.md)给[磁表原权的有号一次式](analytic/stable.md)。[分数倍率](analytic/radial.md)及[单插入](analytic/needle.md)将它传到[未修正磁表](analytic/parallel.md) | X1204、[切口图](analytic/network.md) | 无非磁三次正底。主项可同时用于全部有界分数倍率 |
| X1207 | [修正磁表与速度的共同割线](analytic/motion.md)。**[取相邻一步作速度](analytic/measured.md)**，两端移动量为 $d$、速度及时间尾之和为 $W$ 时，余量 $O(d^{2-\epsilon}+Wd+W^N)$，保留真实微分式和正配对 | X1206、[实际漂移](analytic/drift.md)、[真实正配对](mobility/metric.md) | $N$ 可预先任取。还未将整个聚点集邻域的速度化成一个解析向量场 |
| X1208 | [空间窗口](leaf/window.md)与[逐次区间](sixshell/interval.md)分别给不同历史下预测的指数乘积。[正传递](sixshell/height.md)亦可不先给壳。[内洞密度的极端尾](sixshell/cut.md)首幂等于最低非磁底能 | X1203、[真壁](pairball/wall.md)、[正锥](pairball/shell.md) | 前两者需一列中间壳。正传递有实际非中性误差。内洞结论先送格距后送阈值 |
| X1209 | [异色四臂](closure/sparse.md)、[第三象限的端点比较](closure/quadrant.md)及[混合增压](closure/cross.md)给[远端完整角表](closure/couple.md)。[硬端化体源](closure/charge.md)给[小盒重访](closure/repeat.md)及**[硬正壁内侧的近面积幂](closure/area.md)** | X1200、[单标记角因子](../walsh/finite/release.md)、[真球面](oddgain/fixed.md) | 硬正壁结论取不动聚点，小盒幂任意小于二，未使二维整面可和 |

## 真实基点和分批补读

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1210 | [低层提取](analytic/source.md)和[两式求解](analytic/green.md)用于[任意固定阶真实更新](analytic/update.md)。在[每个基时刻](analytic/jets.md)建立全部柱系数，保持[一步复合](analytic/shift.md)及[任意两份真实窗口换基](analytic/change.md)，得**[所有有限阶的 Whitney 平移公式](analytic/whitney.md)** | X1198、X1204、[形式后验](taylor/prefix.md) | 无非磁三次正底。允许不相邻的两次访问，保留两端速度与时间尾的任意指定幂，未证明系数收敛成解析函数 |
| X1211 | [稀有末端](extended/faint.md)、[格面挖孔](extended/grating.md)和[分开小盒](extended/crowd.md)给[祖先薄壁读取](extended/ridge.md)、[补读的原矩费用](extended/ceiling.md)及**[两份独立补全的共同命中下界](extended/common.md)** | X1205、[单镜](screen/crossbox.md) | 允许任意额外荷。要求有原矩峰逃向大盒，尚未从薄壁并发命中导出矛盾 |
| X1212 | [逐档激活的两代输入](leaf/stage.md)和[锥形先决次序](leaf/cone.md)给[路径的完整壳数](leaf/layer.md)。另由**[逐位改字](adaptive/current.md)** 及[真实连通集计费](adaptive/cluster.md)得到一批的完整条件分解 | X1202、X1208、[真实分档](interior/ladder.md) | 一阶只付实际改字概率。分开的新位可付有限高矩。长路径还缺多步费用及带号归一差 |
| X1213 | [移动势的尾](analytic/medium.md)、[祖先上传的整盒相容](analytic/ancestor.md)、[平移](analytic/lattice.md)及[无插入处的分隔](analytic/shield.md)给[任意预定阶的跨层相对换基](analytic/thread.md) | X1210、X1204、[真实分档](interior/ladder.md) | 无非磁三次正底。支持多项式对数个跨层位置，保留任意小的指数损失 |

## 从同势到端点

| 编号 | 结论 | 上游 | 外加条件和未决项 |
|---|---|---|---|
| X1214 | [奇标记反对称积](analytic/wedge.md)和[同距校准](analytic/exchange.md)给[全部点词](analytic/wordjet.md)和[两臂权](analytic/armjet.md)。在[整张磁表](analytic/magjet.md)上取得同一份柱系数的平移和复合。[真实换基](analytic/frame.md)使[完整一步的反对称部](analytic/pairing.md)由速度一次量控制 | X1207、X1213、[正内积](mobility/metric.md) | 无非磁三次正底。对称误差只在实际点计算 |
| X1215 | [单律补读回拉](extended/retract.md)、[分级的势差](extended/stepback.md)、[稀疏改动](extended/patch.md)给[稀有终端的薄面消去](extended/slab.md) | X1211、[单律恒等式](equator/balance.md) | 可有非磁底，仍需由确定薄面扩展到体积 |
| X1216 | [任意形状的整带](leaf/domain.md)消去终点的回退损失，[多次回退留壳](leaf/retreat.md)核算未动区域。[局部乘积律换后缀](sixshell/batch.md)给任意长分解路径的振幅权一阶式 | X1212、X1202 | 后缀权只对给定的每条路径取期望，不直接控制所有路径之和 |
| X1217 | [纵场得分](closure/field.md)和[指数矩](closure/layer.md)用于[整片前沿](closure/front.md)及**[壁前小盒的负号近体积幂](closure/cube.md)**。另有[标记 Pick 函数](closure/pick.md)、[同侧真角](closure/sector.md)和[开半圈的响应](closure/chord.md) | X1209、[正层抑制](screening/wall.md) | 先送格距再取小盒，角比较仍有弧的条件 |
| X1218 | [将时间换基到移动驻定商](analytic/germ.md)，经[再求导](analytic/derivative.md)、[全格响应](analytic/response.md)和[共轭](analytic/conjugate.md)控制形式变化 | X1214、[双向求解](analytic/green.md) | 固定阶，模速度的任意高幂 |
| X1219 | [Ising 全列选择的粗图](rigidity/README.md)、[全片共同延拓](rigidity/extension.md)及[带距离误差的弱原函数](rigidity/primitive.md)给**[普通步和慢步的交替求和](rigidity/sum.md)** | X1198、X1210、[形式配对](taylor/metric.md)、[有限阶法向收缩](relative/finite.md) | 无非磁三次正底，先给定任意 $M$ 再选小片，使用到该片全部真实聚点柱的距离 |
| X1220 | **[角势与弱原函数共同限制慢步](rigidity/dissipation.md)**。非退化访问的绝对长度渐近全由低于距离指定幂且角势亏损超过对数可积门槛的步承担 | X1219、X1081、[整轴亏损](equator/deficit.md) | 仍需排除这一部分，非磁三次正底存在时还缺同样的全中心检测 |
| X1221 | [一次高峰的宽度](rigidity/width.md)给**[除可和绝对长度外的真实低速窗](rigidity/window.md)** | X1081、[完整对称矩阵](extended/matrix.md)、[实际亏损](equator/deficit.md) | 全部物理三次秩，不限非磁荷。峰须相对两端足够高 |
| X1222 | **[一组第一色压强在整批窗上给出严格正的角势亏损](rigidity/pressure.md)**，尺度 $\varepsilon/\log^{1+\delta}(e/\varepsilon)$，$\delta>0$ 任取。非唯一则每个聚点附近都须保留无穷绝对长度 | X1221、[实际压强](equator/mean.md)、[固定端消矩](equator/section.md) | 允许任意荷。无非磁三次正底的片可与 X1220 取交，尚未证明实际压强的相对上盖 |
| X1223 | [移动表的中继](analytic/relay.md)、[校准](analytic/calibrate.md)和[单格局部插入](analytic/field.md)给[整周期式](analytic/periodic.md)及[全轴折回](analytic/atlas.md)，由[共同的核](analytic/era.md)得到**[实际一步的全矩阵在漂移理想中的解析表达](analytic/monodromy.md)** | X1218、[磁臂预解](copy/memory.md) | 使用带统一有界系数的商，须无非磁三次正底。一周期的实际序列仍可有非平凡的相位 |
| X1224 | [齐次正层的一致指数矩](closure/uniform.md)和[两色无号 FK 表的极端交比](closure/unsigned.md) | X1217、[振幅格条件](../os/cluster.md#分量不等式) | 两端可另指定本色正簇。仍未给指定任意负号的交比 |
| X1225 | [允许旧振幅含未公开读数的单次分数转移](leaf/hidden.md) | X1216、[共同条件核](leaf/stage.md) | 多次转移仍需核算分母的切换 |
| X1226 | [非磁正底环带](extended/optic.md)和[末端次序](extended/glass.md)给[单端与不动律比较的稀有事件上盖](extended/dim.md)。两真实端可[共享历史](extended/share.md)并在[同一镜像程序上读到正底](extended/stereo.md) | X1215、[物理荷](extended/README.md)、[固定核](modulus/label.md) | 允许非磁三次正底。单端式依赖到基点的距离，两端式允许共同可见 |
| X1227 | [两枚未知向量之间的磁面乘子](extended/beam.md)给[共同程序的完整物理向量相等](extended/identitywall.md)、[一枚共同投影传递整荷](extended/cyclic.md)和[向前史排除](extended/past.md) | X1226、[物理锥](cofinal/polar.md)、[磁面](armmotion/masa.md) | 任意非磁荷。受两枚比较高度的乘积限制 |
| X1228 | [外端分数](sixshell/response.md)、[按时序装入条件积](leaf/amend.md)及[单次调整](leaf/adjust.md) | X1225、[多壳](leaf/shell.md) | 沿确定的互离壳，先后切换的失效后验已有乘积上盖。尚未把所有路径置于同一参考 |
| X1229 | [真壁代表](analytic/trace.md)、[一次局部插入](analytic/localize.md)、[两端](analytic/endcap.md)、[周期读数](analytic/cycle.md)和[体积分](analytic/density.md)经[双向逆](analytic/strip.md)给[周期控制](analytic/drive.md)及[真实磁柱](analytic/coordinate.md)。**[任意短控制误差付漂移积分](analytic/control.md)**。在[满维图](analytic/flat.md)上全部横向系数只付当下表距离和速度 | X1223、[满维判据](transport/sheet.md) | 无非磁三次正底。表距离仍可能大于速度 |
| X1230 | [输入的零方向及单次条件振幅调整](sixshell/oscillation.md) | X1228、[私有核](leaf/stage.md) | 需要母胞还留一只未开的子格 |
| X1231 | [有号读数的带场自由预测](massive/annulus.md)和[球面格胞](massive/grid.md)给**[稠密三维体积中的全阶展开](massive/polymer.md)** | [稀疏气体](guard/polymer.md)、[正场壳](screening/wall.md)、[带号读数](equator/double.md) | 初始活动要求带场预测的加权小量，整壳要有正场 |
| X1232 | [避开固定极帽的低次上盖给全部球面半径上共同无零圆盘](massive/pole.md) | 独立引理，[用于球面](massive/README.md) | 低次的位置分解须与所选极点无关 |
| X1233 | [有同号横簇时的断环下界](closure/sandwich.md)及[接出点在商空间的零维像](closure/quotient.md) | X1217、[方向像](pulserow/ratio.md)、[实际载体](pulserow/carrier.md) | 仍允许只有任意短的等价点对积累 |
| X1234 | [条件矩可分别指定](sixshell/reservoir.md)和[只用真实分数的条件方差逆](leaf/variance.md) | X1228、X1230 | 两种单次转移工具，沿整条路径另需相乘 |
| X1235 | [等变光滑模板按整链换图](massive/template.md)及[体积级碰撞积分](massive/point.md)给球面磁压强在驻定弧上取对数前的统一复界 | X1232、[固定磁带](analytic/spectrum.md)、[驻定磁表](leaf/formal.md) | 只在实基点用自由壁，尚需对数低次的局部分配 |
| X1236 | [完整球面上的一次局部微分](massive/local.md)和[各连通区域的全部阶](massive/activity.md)给**[收敛驻定弧的压强在所有球面半径上有共同解析邻域](massive/analytic.md)**，复源局部导数亦有空间伸指数 | X1231–32、X1235、[驻定球孔式](leaf/formal.md) | 正源有固定上下界。驻定弧毋须为正律。未将此解析性用于真实一步 |
| X1237 | [真实权的参考转移](leaf/tilt.md)及[稀疏批内的加权条件平均](sixshell/tilt.md) | X1234 | 还须控制不同前缀间的组合 |
| X1238 | [曲率展开及增长阶余项](massive/radius.md)和[指定首插入](massive/marked.md)给**[三球面强源常数沿整条收敛驻定弧不变](massive/constant.md)**。因此[低速窗可用逐时刻配准的满维参照](rigidity/sheet.md) | X1236、X1222、X1229 | 不假定实弧已给正律。尚须相对比较 |
| X1239 | [三次底的体积抵消](extended/pack.md)给[前史到末端](extended/forward.md)、[共同子群](extended/sync.md)、[运动消元](extended/seen.md)及[可观测外行](extended/hear.md)。有全部三次底见证时[两端恢复超过三的空间幂](extended/supply.md) | X1226–27、[单镜](copy/filter.md) | 任意非磁荷，末项需要在两端前史中至少一侧看见每个三次正底 |
| X1240 | [联合报告](analytic/twin.md)、[同一私人核](analytic/tuple.md)和[稀疏补读](analytic/mergebox.md)给[双网移动表](analytic/doublegrid.md)、[边缘](analytic/marginal.md)及[位置平均](analytic/homogenize.md)。[全倍率共同柱](analytic/align.md)配[实时间幂](analytic/power.md)和[两个位移](analytic/clock.md)，**[真实时间相位在漂移商内完全一致](analytic/irrational.md)** | X1229、[字母分隔](relative/matched.md) | 无非磁三次正底。任意固定阶及任意速度幂精度 |
| X1241 | [极小连通商的双穿要求](closure/gapset.md)及[等值面分隔](closure/levels.md) | X1233、[两次实际穿越](twoleg/link.md) | 仍有不含固定尺度开臂的单点 |
| X1242 | [隐藏支撑的单次转移](sixshell/action.md)和[稀疏后缀比的矩反例](sixshell/gap.md) | X1237、[整批分解](sixshell/batch.md) | 反例含跨区检测，仅排除纯概率推广 |
| X1243 | [真桥的路径](closure/path.md)、[三种强接触](closure/essential.md)及[口沿带](closure/edge.md)给[任意非空小矩形口的激活](closure/size.md) | X1241、[柱热步](twoleg/rectangle.md) | 固定正尺寸及正离，不给退化极限的统一下界 |
| X1244 | [剩余正权的副本耦合](leaf/credit.md)和[稀疏区正改权后的实际探测](sixshell/probe.md) | X1237、[立即读出](sampling/probe.md) | 尚须处理多次使用同一长坏集 |
| X1245 | [三以下互距幂](extended/subthree.md)、[中间可读窗口](extended/interval.md)、[精确点](extended/portal.md)、[末端换基](extended/endframe.md)、[外端项](extended/rimtest.md)及[全部接触](extended/shelltest.md)给[完整三次投影正幂](extended/dilate.md)，经[短段](extended/contract.md)得[局部有号和](extended/localtest.md) | X1239、[三次正底检测](witness/injective.md) | 任意物理荷。未对全部不可见三次正底取得双端严格空间幂 |
| X1246 | [球面尺度范数](realization/norm.md)、[低能主部](realization/band.md)和[严格高带](realization/replace.md)给[零场配分的解析升层](realization/step.md)及[父格坐标的共同右逆](realization/right.md) | X1235、X1236、[内向测度](leaf/slot.md)、[稀疏气体](guard/polymer.md) | 在给定收敛驻定弧上，以未必为正的磁表为底 |
| X1247 | **[反向展开真实基点的正乘积](realization/input.md)**、[两端求解](realization/solve.md)和[目标磁源](realization/source.md)给[无源和一次源的校准](realization/tune.md) | X1246、[连通活动](massive/activity.md) | 真权的系数对待测源线性，控制不依赖网格数 |
| X1248 | **[驻定实解析弧的磁概率性](realization/positive.md)及[全部报告盒同时为正](realization/letter.md)**。在满维驻定图上有共同实球 | X1247、[固定图核](leaf/report.md)、[全维图](transport/sheet.md) | 尚未由此取得一整圈报告的条件分隔或把新场认成原格聚点 |
| X1249 | [微观正试验的空间截断](realization/support.md)给**[驻定弧的平面和球面反射正性](realization/reflection.md)** | X1247–48、[基点磁空间](stress/fusion.md) | 仍需给成片实际报告的条件分隔 |
| X1250 | [单侧细盒输入](analytic/oneside.md)经[二阶短段](analytic/oneband.md)、[有限处前史](analytic/onepath.md)给**[满维驻定片的单侧选择判据](analytic/oneexit.md)** | X1229、X1248、[实际反向收缩](analytic/twostep.md) | 只要求少数细盒的一次加性分解。正底已经取得，分解待证 |
| X1251 | [整批隐藏转移](leaf/whole.md)和[冻结输入的交换](sixshell/frozen.md) | X1244、[局部核](relative/matched.md) | 重新预测的振幅尚须控制 |
| X1252 | [可预定任意高的谱截止](analytic/highcut.md)给[驻定弧内外事件的相对乘积界](analytic/highmix.md)，加性误差可取任意指定空间幂 | X1248–49、[模板更换](analytic/spectrum.md) | 小参数半径允许依赖所选幂。仍需给定环带后的比较 |
| X1253 | [稀疏整块的转移](leaf/block.md)和[预报连续偏高的三维局部反例](sixshell/wire.md) | X1251、[原始后缀](sixshell/gap.md) | 反例底图和边权随体积变，不排除同一临界 XY 的结论 |
| X1254 | [低带的切面读数](leaf/glass.md)、[环带插入收缩](leaf/instrument.md)、[驻定场上的二阶字母核](leaf/actual.md)和[一面真壁的预测](leaf/mirror.md) | X1252、[场的球芽](multiplication/germ.md) | 完整外幂的连乘还需空隙。真壁要求微观反射对称 |
| X1255 | [一条内沿的读口](closure/margin.md)、[四分之一域](closure/quadrature.md)和[两张图的交换开路](closure/exchange.md) | X1243、[同一底能的位移](closure/chain.md) | 有正宽的内沿，宽度趋零时尚需一致比较 |
| X1256 | [条件读回](extended/readback.md)、[低行登记](extended/register.md)和[延迟压缩](extended/delayed.md)给[高矩](extended/moderate.md)、[局部代表](extended/canonical.md)。[重排](extended/lump.md)、[整盒和](extended/shellsum.md)、[加权似然](extended/weighted.md)及[小事件的真二阶](extended/truth.md)给[模平移差的实际二阶界](extended/square.md) | X1245、[反号偶上盖](analytic/wash.md) | 允许全部物理荷。上界仍含完整三次行 |
| X1257 | [逐档耦合](frontier/sweep.md)、[延后第二类标记的连通树](frontier/tree.md)及[整带清单](frontier/crossing.md)给**[条件分隔的固定深度稀疏判据](frontier/renew.md)** | X1253、[锥形先决](leaf/cone.md)、[逐档实验](interior/ladder.md) | 需要一份有原始分隔的正近似及互离坏事件的乘积界 |
| X1258 | [连续有报告的实球带](sixshell/collar.md)、[分界字母接合](sixshell/seam.md)给[正驻定弧的逐层分隔](sixshell/filled.md) | X1254、[真带](leaf/shell.md) | 允许两层之间没有空隙，每个相当半径的层内位置数有固定上界 |
| X1259 | [有限树的基点概率幂](leaf/power.md)、[空环树](sixshell/forest.md)和[压缩后的系数](sixshell/tensor.md)给**[正驻定律上不同尺度互离盒的稀疏积](sixshell/array.md)** | X1248、X1252、[全树插入](adaptive/insert.md)、[反向密度](entropy/iterate.md) | 位置间距任意，每盒固定有限深度。尚未同时保留微观原始状态 |
| X1260 | [递归清单祖先计数](frontier/list.md)及**[把最细原始状态降到权重以下任意深处](frontier/bottom.md)** | X1257、[真实字母](leaf/actual.md) | 微观正权只读一层字母。要求在微观正试验上有 X1259 的有限树版本 |
| X1261 | [完整环和字母核](analytic/magnetickernel.md)传到[球面芽的 Markov 性](analytic/openring.md)，给[整胞传递](analytic/stationarypacket.md)与[高矩的稳定层](analytic/packetmoment.md) | X1252、X1254、[原整胞](modulus/packet.md) | 条件推导，要求目标场的完整报告环有普通平均分隔 |
| X1262 | [自检测](extended/trigger.md)、[激活的同号区](extended/activated.md)和[剩余的三次行](extended/unlit.md)给**[两份实际势差的二阶接近一次界](extended/sharp.md)** | X1256、[双端可读](extended/supply.md) | 允许全部物理荷。输入矩低于二则保留该矩阶一半减任意小量 |
| X1263 | [小幂以上的激活](extended/higher.md)、[替代](extended/dressing.md)及[完整三次行额外幂](extended/overshoot.md)给[势差近一次的模与超一次的余项](extended/deposition.md) | X1262 | 需混合输入矩高于二 |
| X1264 | [整盒和](extended/integrated.md)、[真实传递](extended/inflow.md)及[一格表示](extended/payload.md)经[极限](extended/pole.md)和[被遮蔽项](extended/mask.md)给**[完整物理三次方向的实际割线](extended/pillar.md)** | X1262、[整胞传递](analytic/carry.md) | 允许全部物理荷与二阶输入。非磁分量在磁柱中的小量还依赖一端偏移 |
| X1265 | [剪枝](closure/prune.md)、[维数](closure/content.md)及[极小连通商只能是弧](closure/arc.md)给[严格 Hölder 位移的跳跃公式](closure/jump.md) | X1255、[双臂点](twoleg/link.md) | 尚未排除这样的弧 |
| X1266 | [直角域](tag/grid.md)、[带字母的配分变换](tag/lift.md)及[一次首磁矩阵的校正](tag/single.md)，配以[一层子字母上的微观权](tag/start.md)，给**[有共同无源配分的正字母近似](tag/decay.md)** | X1246–48、[字母图](leaf/report.md) | 各固定宏观位置，微观通道可略作校正，校正按层数指数下降 |
| X1267 | [末端的图和读数](leaf/terminal.md)及[附加位置](leaf/attach.md)保留[微观以下任意深的字母](leaf/deep.md)，给[缩短的祖先](leaf/zoom.md)和[深组联合估计](leaf/under.md) | X1259–60、X1266 | 分组以清单最深的代号确定 |
| X1268 | [进入较粗待测格的次数](tag/branch.md)和[在各自层停止](tag/stop.md)给[微观格以上任意反链的概率幂](tag/probability.md) | X1266–67 | 概率幂用基点值，系数含树的大小 |
| X1269 | **[同一正试验及目标实驻定场在完整报告带有宽度指数的条件分隔](tag/local.md)**。带两端可取任意细层，因而可用于 X1261 | X1257、X1260、X1266–68 | 要求收敛驻定弧和真实基点，满维图可用。尚需把同律的分隔接到换律精度 |
| X1270 | [下闭的共同预读](analytic/graded.md)、[有限整层的条件信息](analytic/sketch.md)及[变尺度清单](sixshell/net.md)给[分级壁的法向分隔](sixshell/normal.md) | X1257、X1260、X1261、X1269 | 需在所用的预读中保留共同的局部试验及清单上盖 |
| X1271 | **[分隔面与共同预读](tag/wall.md)**，实驻定场的球面和长方体 Markov 性 | X1261、X1269–70 | 从同一微观正试验传到极限。预读需要对前驱下闭 |
| X1272 | [固定阶的局部极限](tag/rate.md)给**[微观起始的逐层平移不变性](tag/translation.md)**和[格面反射正性](tag/face.md) | X1266–69、X1271、[原格位移](channel/spacing.md) | 用同一微格上的常数分摊。允许层间通道修正随层下降 |
| X1273 | [外部接线比较](closure/buffer.md)和[条件接出检验](closure/sieve.md)给[删除有正条件远臂概率点后的维数下界](closure/free.md) | X1265、[裸交比](density/bare.md) | 在依开闭选择的极小弧上同时成立，仍未排除弧 |
| X1274 | [提高双端权](tag/accelerate.md)及[中间尺度全带读数](tag/menu.md)，给**[逐空隙校准](tag/gap.md)**及**[正试验按预定任意幂逼近驻定字母律](tag/fast.md)** | X1266–72、[重选谱带](analytic/highcut.md) | 先定幂后定报告倍率。层间核的逐值误差和每个固定布局均有此幂，布局随层增长的上盖待解 |
| X1275 | [分层信息](sixshell/post.md)与[去掉八柱](sixshell/orthant.md)给[正交外区](analytic/rectangular.md)。用[根增量](analytic/increment.md)和[来源差](analytic/affinesource.md)构造[局部势的驻定极限](analytic/frameinverse.md) | X1261、X1271 | 已去掉总平移差，仍有移动外框在整盒的代价 |
| X1276 | [球面反演的两个外域](analytic/mirrorcap.md)经[接合](analytic/capjoin.md)给[固定微观球相对基点的二阶密度](analytic/capdensity.md) | X1266、X1268 | 包含任意细的资料，前常数按微观格数指数计 |
| X1277 | [原始坏事件的替代](analytic/rawblock.md)、[增给真格胞的预读](analytic/rawscreen.md)、[原格配分的局部项](analytic/rawenergy.md)给**[微观子表的未减势和地方试验下界](analytic/rawlaw.md)** | X1272、X1276、[实际未减势](analytic/absolute.md) | 各个母格的全部子位视作一枚字母。仍需传到任意大的层号 |
| X1278 | [球面反射](leaf/ball.md)与[穿面字母](leaf/arc.md)给[两球任意改图](leaf/twin.md)。[球心磁点的任意高矩](leaf/legmoment.md)和[标记链的预定高矩](leaf/chain.md)可保留任意外端 | X1261、X1271 | 预定支数，链长任意。支持点数无上界时尚缺统一代价 |
| X1279 | [带号总量的开根尾](extended/imbalance.md)、[两次外圈抽样](extended/repulse.md)、[小事件](extended/burden.md)和[截幅](extended/crop.md)给[重选的二阶代表](extended/ribbon.md)。[锁住根](extended/lock.md)、[低行](extended/rung.md)及[完整再表示](extended/rod.md)允许[有限维重新选取](extended/spine.md) | X1264 | 对自由一阶输入重建真实二阶，新的精度可弱于原精度 |
| X1280 | [两档间隙](extended/inlet.md)、[同组触发](extended/bulge.md)和[降低高度](extended/flute.md)给**[不限制物理荷的两动点固定柱切向](extended/meter.md)**及[增长盒的全部略低矩](extended/uniformvol.md) | X1279、[磁响应识别](extended/pole.md) | 两端均实际，二阶互距控制窗内。固定柱误差为小量乘互距，未给统一额外幂 |
| X1281 | [互离球的小事件输入](tag/sparse.md)经[两套谱截止](tag/double.md)给**[不收取外部字母费用的配对和按格数线性的总变差](tag/volume.md)** | X1274、X1278 | 条件式，要求多球联合概率由各自概率的某个固定正幂乘积控制 |
| X1282 | [移位平均色序的熵势](analytic/trialsource.md)、[线性半宽盒的搬运](analytic/trialtransfer.md)和[整胞收缩](analytic/packetmoment.md)给**[正驻定律的未减势及各层共同矩](analytic/triallimit.md)** | X1275、X1277、X1281 | 只需 X1281 中固定倍层数半宽的盒 |
| X1283 | [补读的前驱](sixshell/order.md)及[逐层试验](sixshell/draw.md)给**[正驻定律的地方下界](sixshell/trial.md)** | X1277、X1282 | 支撑半宽按截断量四次，常数与迭代长度无关 |
| X1284 | [清空细骨架](closure/support.md)、[联通障碍](closure/obstacle.md)、[网格下密度](closure/net.md)及[极小集](closure/minimal.md)给[预定片的严格维数](closure/thin.md) | X1273、[两色截断](risk/bands.md) | 预定极小性尚需与依样本选择的集合接合 |
| X1285 | **[两色强迫处可同时赋四向](closure/forced.md)**和[端组的全部旧号表](closure/palette.md) | X1284、[强点对的传递](twoleg/link.md) | 尚需把强迫集合外的其余点并回 |
| X1286 | [真磁场上的局部误差积](leaf/truemark.md)及[所有下一层误配的编码](leaf/pathcode.md) | X1269、X1271、[任意固定深度](sixshell/array.md) | 允许在分离的盒中直接按真芽取局部预测 |
| X1287 | [逐腿光滑差窗](extended/mollify.md)给[单球全部图在预定高矩下仍有逐标记幂](extended/superpose.md)，用于[固定个球](extended/assembly.md) | X1278、[两套截止](tag/double.md) | 不需 X1281 的多球事件积 |
| X1288 | [球芽上的条件失配量](tag/portion.md)和[多球磁点](leaf/flag.md)给**[任意支数与任意嵌套的多球估计](tag/forest.md)**，可替换 X1281 的多球事件积 | X1278、X1287、[径向有限报告](analytic/radialword.md) | 现只需相隔的嵌套环上有联合失配量上盖，取总变差时可只用单球二阶 |
| X1289 | [径向报告字串](analytic/radialword.md)的[多组比较](analytic/radialarray.md)给[任意层嵌套也有共同概率幂](analytic/radialnest.md) | X1271、[任意格宽的阵列](sixshell/array.md)、[整壁](screen/crossbox.md)、[内洞外测](armmotion/outer.md) | 只读每个倍比段有固定个数的报告，长串另付任意小的长度指数 |
| X1290 | [环内径向预读](sixshell/radial.md)和[双壁替换](analytic/ringmark.md)给**[全部嵌套球环的条件失配量联合上盖](analytic/portion.md)** | X1286、X1289、X1271 | 此为 X1288 所需的输入。先指定任意比例幂，环中报告有限，允许固定正底很小 |
| X1291 | **[真实正试验与驻定律在任意同层位置的总变差至多为位置数乘预定幂](tag/forest.md#接回同一真实试验)**。由此取得[驻定势的双向比较](joining/order.md)和[薄外圈试验](joining/thin.md) | X1274、X1288、X1290 → X1281 的结论 → X1282–83 | 不再假设一般的球内事件积。所需矩阶可在固定报告核后增加，仍待处理两端互距的最高矩 |
| X1292 | [在一只长环只给一张短报告](sixshell/short.md)的替代证明，利用[两段空隙](sixshell/clearance.md) | X1286、[内端外测](armmotion/outer.md)、X1271、X1290 中的双壁替换 | 另证 X1288 的失配量输入，不必对长串作两律比较 |
| X1293 | [加第二色场的比值](closure/coat.md)、[外口改四片](closure/panel.md)、[真面传递至上下两片短缝](closure/blade.md) | [混合口](density/mixed.md)、[正时间转移](pulserow/double.md) | 删缝可任意短，尚不能送长度到零 |
| X1294 | [互离组](leaf/separate.md)、[共同有号和](joining/signed.md)、[镜像](leaf/pairtest.md)及[面积比较](leaf/mixwash.md) | X1291、[两动点低层](analytic/couple.md) | 此处仍假设基点无三次非磁正底 |
| X1295 | **[一条实际链接一份实驻定参照，得到强距离和速度的任意阶误差](joining/compare.md)** | X1294、[高矩降阶](analytic/amplify.md)、[双向深度](precision/depth.md) | 参照与实际端可远比各自到基点更近。余项由一侧速度和时间尾控制 |
| X1296 | **[同维驻定图迫使 W，特别是无三次非磁正底且磁三次秩至多二的一个聚点就足够](joining/sheet.md)** | X1295、[满维图](transport/sheet.md)、[二重开片](transport/patch.md)、[真实一步](precision/speed.md)、X1140 | 条件只需在一个聚点成立。更高秩的非满维图及全体有三次非磁正底的情形仍开放 |
| X1297 | [正驻定球面弱矩](extended/tube.md)、[整胞谱](extended/weak.md)和[移动带响应](extended/transit.md)给**[实际链减驻定律在全盒上是磁响应加超一次余项](extended/pivot.md)**，并有[全部较低矩](extended/fraction.md) | X1291、[根左逆](analytic/frameinverse.md)、[更新与配对](joining/order.md) | 不限制非磁荷。前提为某一严格大于一的矩有折扣互距上界。最高矩本身的超一次余项未得 |
| X1298 | [移动磁响应的体积开根矩](extended/circle.md)、[实驻定参数切向恰在三次带](extended/tangent.md)和[正底外行](extended/wind.md) | X1297、[整盒复上盖](leaf/report.md) | 驻定参数可沿实弧。切向外的磁窄带仍可分裂 |
| X1299 | [无需真实速度检测的同柱首出判据](sixshell/exit.md) | [共同轴](analytic/cover.md)、[字母单射](relative/step.md) | 只须同柱参照及窗口内二阶强互距的充分改进。基点有三次非磁正底时还需要证明此改进 |
| X1300 | [主化图内从实驻定点出发的短路](arrival/resolve.md)，[有限弧上的移动表极限](arrival/contact.md)给**[真实控制场在解析参照上的两种积分余项](arrival/residue.md)** | X1295 的同一报告选择、[厚化](transport/thick.md)、[解析替代](transport/force.md)、[移动约束](analytic/coordinate.md) | 无三次非磁正底。表误差可与漂移同阶，速度方程额外得到小量 |
| X1301 | **[只须移动展开在一处驻定参照上达到高阶精度，即有对一切速度都有效的相对漂移](arrival/path.md)** | X1300、[有限阶的控制误差](analytic/control.md) | 还需验证起点的相遇。路长按终点漂移的固定正幂计，未用到聚点距离的幂下界 |
| X1302 | [实零集上的共同驻定正参照](arrival/reference.md)和[在实际层上作任意阶代入](arrival/mixed.md) | X1291、X1295、X1300 中的主化、[实际展开](analytic/jets.md) | 第一项允许任意物理荷。第二项仍要求基点无三次非磁正底 |
| X1303 | [正驻定律的多只末环读数](arrival/marker.md)给**[解析零集上实际展开和驻定表的高阶相遇](arrival/meet.md)** | X1302、X1290、[多球磁点](leaf/flag.md)、[整图展开](analytic/armjet.md) | 一条实际链和一份随窗口变化的参照，允许实零层奇异。已满足 X1301 所需的起点精度 |
| X1304 | **[只须一个聚点没有底能恰为三的非磁荷即有 W](arrival/select.md)** | X1301、X1303、X1296、X1081、[固定柱速度](precision/speed.md)、[弱原函数](isolation/weighted.md) | 撤去对称磁三次重数及驻定图维数限制。尚余每份聚点均有三次非磁正底的情形 |
| X1305 | [驻定谱尾](extended/tempered.md)和[三次窄带分裂时的横向中心](extended/homolog.md)，经[分次运算](extended/degree.md)、[真实势代表](extended/entrance.md)和[实际更新](extended/feedback.md)得**[任意物理荷下实际步和整盒的任意阶展开](extended/model.md)** | X1297–1298、[中心展开](taylor/center.md) | 只输入一个混合矩 $\rho>1$。有 $d^{\rho-\epsilon}$ 的余项，$d$ 按窗口上盖，未消去最高矩 |
| X1306 | [零层两点强距](extended/mesh.md)、[两向线性逆](extended/coupled.md)及[相互换基](extended/recenter.md)给[整层漂移各固定阶的 Whitney 相容](extended/whitney.md) | X1305、X1302 的共同参照 | 不限制非磁物理荷。相容性包括全部横向 |
| X1307 | [横向有限弧](sixshell/fiber.md)、[带标记二阶密度](sixshell/mark.md)、[整盒内外分配](sixshell/interior.md)及[分阶后验](sixshell/reverse.md)给**[各个实驻点上的中心识别](sixshell/match.md)** | [解析厚化图](transport/thick.md)、X1291、X1297、X1305 | 对在整闭包中驻定到该阶的有限弧成立，不要求弧能继续延长 |
| X1308 | **[主化以后连续除掉各坐标重数，实际一步为解析漂移加相对小量和窗口距离的近 $\rho$ 次](sixshell/divide.md)** | X1300、X1305–1307 | 已有该页的 Whitney 输入。不设非磁荷限制，保留独立的互距余项 |
| X1309 | [驻定一侧的正似然峰](analytic/positivepeak.md)及[实际一侧只需控制双重触发](analytic/negativepeak.md) | X1297、X1305、[两端地方下界](joining/thin.md) | 任意 $\rho>1$。还要估计实际端较大的粗层事件和细层高阈值事件的联合质量 |
| X1310 | [正时间口的竖直小矩形](closure/tablet.md)及[任一远坐标矩形删键都能检验同一异常](closure/remote.md) | X1293、[单远盒](twoleg/space.md) | 单片的方向大小任意但固定，未令面积为零 |
| X1311 | [可贴真面单壁的测度变化](leaf/dome.md)和[闭壁一阶矩给无穷寿命的检验](leaf/firstmoment.md) | [物理角](fixed/test.md)、[过度性](pairball/excess.md)、[调和投影](pairball/lifetime.md) | 仍需在正质量样本上控制闭壁二阶费用 |
| X1312 | [扣除有限阶后只剩实际端的双重正尾](sixshell/excess.md)，**[近主化重数的一个矩得到改进就有 W](sixshell/summation.md)** | X1305、X1308、X1309、[端点首出](sixshell/exit.md) | 允许非磁三次，条件为双重正尾或相应互距余项的严格改进 |
| X1313 | [在近处寻找高比小盒](analytic/nearpeak.md)和[每个指定的更细层都须命中](analytic/localpeak.md) | X1305、X1309、[实际 Hellinger 估计](analytic/wash.md) | 非磁三次允许。所需实际空间幂可严格小于三 |
| X1314 | [至多沿两处固定位置](analytic/twotrace.md)，[两盒似然对数之和保留任意给定系数](analytic/higherpeak.md) | X1313、[三处互离](analytic/remote.md)、[驻定高阶分隔](analytic/highmix.md) | 高比持续的实际概率仍待估计 |
| X1315 | **[用祖先空隙及平移体积把高比对数放大到任意固定倍](sixshell/amplify.md)** | X1313、[稀疏祖先](extended/ridge.md)、[平移散布](equator/disperse.md)、[真实三处](analytic/remote.md)、[驻定内外分离](leaf/separate.md) | 细层盒半宽可为任意小的固定负幂，阈值系数先于空间和时间余量选定 |
| X1316 | [大于三的幂只须用于实际一侧的镜对，得最高矩改进](activation/compare.md) | X1294、X1297、X1305、X1309、X1312 中的整盒恢复 | 条件为实际端内侧有界分解的余项有高于三的空间幂 |
| X1317 | **[单个聚点无可独自保留的三次正底轨道就有 W，且反例须有真实窗口上可见的高壁值](activation/visible.md)** | X1312、X1316、[有限高度消去](extended/admissible.md)、X1298 | 不限磁重数。未排除真实可见的三次非磁正底 |
| X1318 | [两实际时刻的互距次数](extended/polar.md)、[后验余项求差](extended/versus.md)、[共同选势](extended/partner.md)给[实际整柱和漂移高阶割线](extended/secant.md) | X1305、X1309 | 共同驻定参照，互距下限可取任意预设大次幂 |
| X1319 | [共同光滑延拓上的误差变化](extended/elastic.md)和[相对熵扣除磁项后的近似数据处理不等式](extended/entropy.md) | X1305–1306、X1318 | 保留互距的二次及到驻定律距离的近 $\rho-1$ 次，未得严格压缩 |
| X1320 | [同一异常下每条外横带都有恢复密度趋零](closure/ribbon.md)、[普通中面的最坏角](closure/shock.md)和[两份外角的预定内测](closure/hinge.md)给[单份真实板上的两种固定检验可以互换](closure/diagonal.md) | X1310、[内端热半幅](density/swap.md)、[原板横移](twoleg/pass.md) | 互换条件质量下界可依赖所选的横带 |
| X1321 | [全体保球运动及样本的共同入口测试](leaf/common.md)，以驻定平均取一份热调和函数 | [低带相消](fixed/power.md)、[物理热迹](copy/purity.md)、[单位加倍](fixed/station.md) | 真壁端值为零的分支。未排除正底矩无穷的非零函数 |
| X1322 | **[只有近处的一项要高于三的衰减，额外幂误差几乎不损失地传到最高矩](activation/cap.md)** | X1316、[两端余项相乘](equator/remainder.md)、[三以下传递](trial/rate.md) | 高幂项只作用于一份细层检验，另一个因子取较远的旧壁 |
| X1323 | **[W 失败则能在一份小字母事件的预测上看见三次非磁正底，所需高度降至近负 $\rho$ 次](activation/height.md)** | X1317、X1322、X1313、X1298 | 高度下界近负 $\rho/2$ 次。字母事件在实际端的概率介于近 $2\rho$ 和近 $\rho$ 次之间 |
| X1324 | [以共同报告同时筛去两端的非磁低带](extended/sieve.md)给**[完整内外任意事件的乘积上盖，余项有近 $\rho$ 次乘半径比的三次](extended/gasket.md)**。另有[给定正底激活时的反向高度](extended/gasket.md#由固定高度激活时的对偶上盖) | X1298、[轨道的转移](extended/orbit.md)、[平移体积](equator/disperse.md) | 允许任意非磁物理荷。三次空间幂与体积计数抵消 |
| X1325 | **[多层不同宽度的全部稀有盒同时计数](sixshell/census.md)**，跨度次于对数时全部层共计次于对数 | [反向对数矩](entropy/iterate.md)、[单镜到壁](screen/crossbox.md)、[多盒同时切开](smoothing/sum.md) | 只在原格用。相互嵌套的检验可共用私有数，互离者需有条件独立 |
| X1326 | [多层同一名单的检验只须单孔自由域的反向小量](sixshell/cavity.md)及[对数半宽的分块试验](sixshell/blockorder.md) | X1312–1313、X1325、[地方下界](sixshell/trial.md)、[共同来源](analytic/trialsource.md) | 仍缺带内孔的反向阈值，无内孔方向已有 |
| X1327 | [一条半无限板上的真角能辨别整墙和任意固定截长](closure/ray.md) | X1320、[分段压强比](pulserow/double.md)、[有限横框谱隙](twoleg/junction.md) | 检验沿一条横轴的宽度可随格距增长 |
| X1328 | **[正向真空坐标在给定最高矩上盖时直接小于近半阶](activation/forward.md)**。选取乘子使受控高度的实际输入有任意高幂单步衰减，余下全程用同一归一化行 | X1298、[轨道正乘子](extended/orbit.md)、[一维主项](extended/ray.md)、[正斜率](extended/slope.md) | 允许按所需幂精度选择固定乘子，未在此处给出反向上盖 |
| X1329 | **[若 W 失败，每个聚点都有同一批窗口使漂移为距离主化阶的小量、完整物理速度小于近半阶](activation/velocity.md)** | X1312、X1328、[真实矩阵](extended/matrix.md)、[实际字母步](extended/letter.md)、[全纯真空坐标](extended/scalar.md) | 最高矩 $\rho\ge2$ 在主化重数 $N$ 与 $N+1$ 之间，速度余量允许任意预定小损失 |
| X1330 | [在截长正墙后放一张竖隔板](closure/fork.md)及[壁外半无限检验在薄背层有指数上界](closure/depth.md) | X1327、[分段墙](pulserow/double.md)、[正向谱隙](twoleg/junction.md) | 未排除每种固定厚度有严格正下界 |
| X1331 | [同时移动多环](extended/turn.md)、[对偶正转移只测正底](extended/clasp.md)给[非磁三次及以下的反向半阶](extended/reverse.md) | X1328–1329、[共形壳](extended/rotation.md)、[一维主项](extended/ray.md) | 在实际反例窗口取近 $\rho/2$ 次，别的窗口还付速度 |
| X1332 | [高带的三角下降](extended/descent.md)给**[完整外部真预测的反向任意高幂，另付最高矩的近半阶](extended/egress.md)** | X1331、[正向高度](extended/wind.md)、[两向模板](extended/both.md) | 乘在外测实际的上确界上。允许内测高度任意 |
| X1333 | **[若 W 失败，单枚高比检验在实际律上恰有近 $\rho$ 次的质量，各中间壁准确达到半阶和三次衰减](activation/pair.md)** | X1312、X1315、X1329、X1332、[有界余项分解](equator/remainder.md) | 驻定端的概率可要求达到任意预定高幂。指数对数比趋于无穷须按子列 |
| X1334 | [平移稀释在自由壁上也有任意高幂的例外精度](activation/spread.md)给**[直接用高似然事件制备非零三次正底，归一高度恰为近负 $\rho/2$ 次](activation/profile.md)** | X1333、[自由图差分](concentration/wall-motion.md)、[双向筛选](extended/endpoint.md)、X1317、X1298 | 归一仅除以实际壁一阶。以 W 失败为前提 |
| X1335 | [后段的全部有限能量列有双侧半阶逼近](extended/active.md)，[两端在同一真壁上同阶](extended/reciprocal.md)给**[已见轨道在整面上的振幅平方质量都在近负半阶](extended/level.md)** | X1334、X1331、[整面投影](pairball/reverse.md)、[两端制备](pairball/wall.md) | 只对一处实际激活的轨道，允许相距次幂的多档 |
| X1336 | [同时选出两端各自有幂尾的中位数](extended/quantile.md)，[夹住整面振幅且给两向坐标下界](extended/bracket.md) | X1335、[小盒混合](pulse/cube.md)、[正行](extended/ray.md) | 远端与中心中位数 $N\lesssim M$，未得反向 |
| X1337 | [实际镜对下同一真壁两向删边密度各为近负半阶](sixshell/paired.md)，[任一两孔条件积上整块有同一密度指数](sixshell/offdiag.md) | X1333–1335、X1332、[两孔满性](armmotion/product.md)、[共同编号](hitting/label.md) | 后一条用条件积概率，任意修整前的事件不能直接换真概率上界 |
| X1338 | [双切稀有事件在任意对数宽的实报告上重现](closure/screening.md) | X1326、X1332、[同图分隔](relative/matched.md)、[两色望远](density/balance.md) | 允许抹去与宽度成比例的字母，仍需控制双切概率 |
| X1339 | **[所有非磁荷的整面振幅下限及两孔整个真空零区的密度上盖](activation/floor.md)** | X1329、X1332、X1335、X1337、[原格小一阶列](extended/small.md) | 不需要在反例窗口中检测到该荷，不限制底能 |
| X1340 | **[局部制备所需的高度指数在荷群上次可加](activation/threshold.md)**，[两向实际壁指数各有极限并夹住整面](activation/wall.md) | X1339、X1335、[正转移](extended/orbit.md)、[两壁混合](pairball/mix.md) | 所有有限高度指数的非磁荷底能至少三，允许子群无限 |
| X1341 | [多孔条件积满表示和可加总荷](extended/polyhole.md)给[同一余面上所有指定角顶点的密度指数](extended/vertex.md) | [两孔坐标](armmotion/product.md)、[漏第三孔](screening/third.md)、[两端编号](hitting/label.md)、X1339–1340 | 表示本身不要求 W 失败，指数用反例窗口 |
| X1342 | **[若 W 失败，任意指定的有限多只正离方孔在上半空间对数配分中都须有主阶混合差分](extended/interaction.md)** | X1334–1335、X1340–1341 | 对每个固定阶，给定共同余面后每孔独立取两份真样本。概率下界可依赖几何及阶数 |
| X1343 | [若两中位数相离，放大真律后所有活跃盒共有唯一一点](sixshell/occupant.md)，[扩盒至退出前的真鞅](sixshell/occupancy.md) | X1336、[近满母盒](pulse/cube.md)、[外壁行](pairball/exterior.md) | 不保证扩盒后仍然活跃 |
| X1344 | [有限实报告上同时保持两向预测及两向删边的精确指数](closure/beacon.md)，[单孔余量获得任意三以下的幂](closure/shave.md) | X1337–1338、X1326、X1332 | 尚无严格超过三的幂 |
| X1345 | [好外圈上的有号比较](gas/collar.md)给[异常分量的单枚局部权](gas/component.md) | X1329、[驻定端较大的情形](analytic/positivepeak.md)、[局部试验](joining/thin.md)、[内外乘积](analytic/highmix.md) | 从实际端返回驻定端，异常分量允许权为零 |
| X1346 | **[实际底律上用一组有界局部因子和一份有界外测实现正驻定参照，误差为任意预定幂](gas/return.md)** | X1345、[正驻定整圈](tag/local.md)、[单镜整体传递](screen/crossbox.md)、[同时删边](smoothing/sum.md) | 对全部增长盒测试一致，各阶活动绝对积总和都有小幂。尚须处理外测和跨尺度变化 |
| X1347 | [在不平衡分支，各有限外点的改权皆给真鞅，外点体积分的损失恰为新增长方体差上的积分](sixshell/destination.md) | X1343、[外点](pairball/faithful.md) | 未识别为实际退出率 |
| X1348 | [正底路径的两圈报告检验](closure/relay.md)给[单孔向内传递的近三次下界](closure/aperture.md) | X1344、X1335、X1326、[内外乘积](analytic/highmix.md) | W 反设，字母半宽为对数的严格大于一次幂 |
| X1349 | [半壳交换式](extended/switch.md)与[一孔反射正制备](extended/glue.md)给[一批孔换号的全部顶点](extended/simultaneous.md)和[原半壳的亲和幂](extended/affinity.md) | X1341–1342、X1335、[完整环条件信息](surplus/seam.md) | 在同一上方记录上，分离的各孔按已见荷每改一处多付一份半阶。按固定正概率读取 |
| X1350 | [局部权之间的空档分解](gas/gap.md)给**[带权内测在真实整壁按正驻定端的镜像计费，保留任意高幂误差](gas/mirror.md)** | X1346、X1332、[实际单镜传递](screen/crossbox.md) | 对有号内测，驻定端消去低磁投影时也可在实际侧使用，内测周围的权不能直接撤去 |
| X1351 | [有限高度荷的全部真实矩最优指数](extended/cost.md)、[正底板的两向高度](extended/sandwich.md)及[整面指数分布的分位数比较](extended/law.md) | X1340、X1335、[严格正底融合](fixed/fusion.md) | 任一给定有限高度差荷，尚未识别单一振幅档 |
| X1352 | [镜对插入下另一半盒条件概率之比精确到两中位数之比](sixshell/midface.md) | X1347、X1349、X1336 | 紧且紧离零，还不能断定两中位数可比 |
| X1353 | [带权真壁的一阶近似通过有限维磁带](gas/column.md) | X1350、[高位磁谱](analytic/highcut.md)、[驻定实核](analytic/magnetickernel.md) | 每一预定幂精度，允许相应固定的高截止 |
| X1354 | [远壁上的两种实际制备](activation/split.md)给**[任意固定能层的实际磁与非磁分块到近半阶](activation/block.md)**，以及[有界输入的准确非磁行](activation/row.md) | X1339、[整带消去](extended/small.md)、[实际定标](extended/moving.md) | 选择按交叉块取左逆的同一份定标。不要求全部非中性表已有上盖 |
| X1355 | **[代数时间权的峰上有固定负幂长度的反例段](activation/envelope.md)，[完整速度在内部比半阶多一固定正幂](activation/slow.md)** | X1329、X1312、[实际速度矩阵](extended/matrix.md)、[弱原函数](arrival/select.md) | W 反设，任意聚点。每个对数子窗可用自己的共同参照 |
| X1356 | [实际权的单枚活动在非磁部分只留三次](sixshell/cubic.md)，[三次首项符号确定且至多内端中位数的倒数](sixshell/activity.md) | X1345、X1354、X1336、[实际可达限制](extended/admissible.md) | 在足够宽的固定负幂壁上，非零极限分量分别受所对应的内端分位限制 |
| X1357 | [正底路径在每一层有唯一一枚极小局部因子](closure/monomer.md)，[线性半宽单孔下界](closure/width.md)及[多点作用的计数测度极限](closure/contact.md) | X1348、X1350、[真角传播](extended/ray.md)、[正底融合](fixed/fusion.md) | 路径先取一份长制备再读各中间层。极限未与原格上的缩距交换 |
| X1358 | [同一放大单位上的全部固定小盒读数](extended/constant.md)和[多孔中逐孔改号的真实两向指数](extended/palette.md) | X1351、X1349、X1352 | 指数可为无穷。放大单位另取一次极限 |
| X1359 | [同一反演对称环带的正向控制](sixshell/apex.md)、[倒序正乘积](sixshell/returning.md)给**[慢速窗口在同一时刻由正向真空坐标控制反向坐标，误差严格高于半阶](sixshell/reflect.md)** | X1355、X1332、[共形移动](extended/turn.md)、[实际长乘积](extended/ray.md) | 三次非磁正底。一侧估计，未倒置真实壁上的函数 |
| X1360 | [单枚活动的非磁三次系数有最小内端中位数倒数的量级](closure/floor.md)，[满足近满盒集中时的常数](closure/calibrate.md) | X1356、X1357、[盒平均](pulse/cube.md) | 第二项在同一高度可比较的轨道内使用 |
| X1361 | [真实磁环带乘局部权后的高次上盖](gas/filter.md)给**[正向真空坐标在各条轨道上与单枚活动的三次首项同阶](gas/source.md)** | X1350、X1356、X1359、X1360 的双位置估计 | 按全首项的模归一后逐轨道比较。未据此断言各条轨道有相同的首项 |
| X1362 | [全部固定倍率的真壁同一高度](sixshell/unit.md)、[真面强截幅及最优范数](sixshell/planeunit.md)、[每个固定倍率的近满盒集中](sixshell/fullwall.md) | X1361、X1360、X1359 | 只对本阶出现的荷，先取原格极限，后可对固定倍率一致 |
| X1363 | [两向真空坐标的准确比值](closure/ratio.md)给**[反向归一正列的真质量都能由一枚有限距离的活动解释](closure/partner.md)** | X1361、X1359、[固定中心的共形移动](extended/turn.md) | 环带网格和读数位置集可随精度改变 |
| X1364 | [整面上的实际计数读出截幅参数](gas/plane.md)，从而**[本阶出现的三次荷在真实平面取到完整的保球权](gas/exact.md)** | X1362、X1363、[单盒等价](fixed/test.md)、[径向展开](pairball/radial.md) | 本阶每一荷的任意非负二阶强代表，排除无标记退出和无穷占据。尚未排除这些荷本身 |
| X1365 | [任意固定磁网格的全空间伙伴积分](gas/probe.md)给**[正向坐标及内放磁词的准确一阶导数公式](gas/derivative.md)** | X1361、X1363、[正方向的插入导数](extended/slope.md) | 先在一枚小壁上改动，按原样保留分母。一阶按零阶真值为零的坐标读取 |
| X1366 | [正插入在周围无低权活动时三次正底的全部物理荷分量消失](extended/saturate.md) | X1361、[正底锥](sixshell/apex.md) | 允许与活动共用私有数，预设有限幂高度 |
| X1367 | [极小因子指标的纯三次列](sixshell/seed.md)、[固定多处联合制备](sixshell/merge.md)及[两枚靠近的对数主项](sixshell/logpair.md)，给出[两孔条件权与第二次命中的相对概率](sixshell/resonate.md) | X1362、X1364、[正底融合](fixed/fusion.md) | 对数段长度 $\ell$ 先要求 $\ell=o(L)$ 且 $\ell\|M_3\|\to0$ |
| X1368 | [同一枚低权标记在正比例对数区间体积归一不变](sixshell/octave.md)、[增长尺度的近团与一枚远点](sixshell/cluster.md)及[两标记条件下的临近概率](sixshell/neighbor.md) | X1365、X1367、[真实共形移动](extended/turn.md) | 固定点数，尺度比限制为距离倒数的充分小正幂，不需全簇分裂乘时间趋零 |
| X1369 | [全部有限多孔的真密度首项](extended/angular.md)和[整份上侧壳的亲和系数](extended/pairedface.md) | X1364、X1349、X1367 | 归一密度只在同一阶出现的块上取极限 |
| X1370 | [外部测试下的正点移动](extended/carry.md)给[空区内按总荷替换](extended/sectorlaw.md)和[半盒重抽的条件质量](extended/aperture.md) | [真实应力](extended/stress.md)、[一盒的整个外部](armmotion/outer.md)、X1369 | 前两项不用本阶出现。末项按完整余面及五面打分 |
| X1371 | [两枚以内的硬标记展开](closure/mark.md)、[扣去近处伙伴后的二阶壳差](closure/shell.md)及[取样消去激发](closure/sample.md) | X1361、X1362、[准确投影](extended/terminal.md) | 近处标记对有固定截断，尚需和正向坐标的变化核对 |
| X1372 | [至三全带的联合检验](gas/test.md)给**[消去磁带后由真实局部计数读取全部非磁三次响应](gas/cancel.md)**及[普通体积积分公式](gas/response.md) | X1361、X1365、X1368、X1354、[有限高度](extended/restriction.md) | 一份固定有限的高磁截止。计数可与输入重叠，误差有高于半阶的严格正幂 |
| X1373 | **[在磁模板确定的基下，实际伸缩矩阵的磁与非磁交叉块首项恰为物理插入导数](gas/matrix.md)** | X1372、X1355、[伸缩矩阵](extended/moving.md)、[基点响应](extended/base.md) | 真实正交化后两向成立。没有断言原基的同阶交叉块可略去换基项 |
| X1374 | [长正行与有限带的费用](closure/cost.md)、[磁点碰撞](closure/nested.md)和[长段取样](closure/readout.md)给**[正底实际速度与两次标记的漂移式](closure/drift.md)** | X1371、X1365、[原表移位](extended/series.md) | 保留完整伸缩矩阵和同一细层扣近处伙伴的坐标，误差按振幅平方与速度之和比较 |
| X1375 | [任意固定磁词的准确非磁行](gas/general.md)配合[两中心的壳](gas/centre.md)和[两段反演](gas/inversion.md)，给**[任意单个非磁三次槽在磁商中的绝对首项](gas/slot.md)** | X1373、X1354、[原格共形流](extended/turn.md)、[单槽检测](witness/injective.md) | 允许磁三层重数。控制读数本身，保留同一组磁商，不要求矩阵范数乘对数时间趋零 |
| X1376 | [整壁上的总荷分类](extended/chamber.md)、[有限壁判别](extended/localface.md)、[外测的磁弱极限](extended/weaktest.md)及[条件有限秩](extended/rank.md)给出[一孔重抽的连续判据](extended/project.md) | X1370、[单盒外区](armmotion/outer.md)、[磁面分箱](fixed/sheet.md) | 有限正距，按连通分支分别保留总荷 |
| X1377 | [跨零两切口的一致绝对连续](sixshell/doublecut.md)及[一孔条件积由全部荷对覆盖](sixshell/twocap.md) | X1376、[给定面环](fixed/relay.md)、[实际删边](smoothing/pair.md) | 可保留一侧外测，整面联合式按荷分块 |
| X1378 | [正驻定形式图的局部实权](closure/formal.md)、[只剩磁图残差的真实局部权](closure/residue.md)和[残差的三次壳递推](closure/remnant.md) | X1361、X1371、[移动形式图](extended/homolog.md)、[形式条件化](analytic/ancestor.md) | 局部权真一阶至多 $d^{\rho-\epsilon}$，尚未由此给磁三次项的准确常数 |
| X1379 | [正驻定单位置高带](calibration/stationary.md)及[移动参数的有限阶转移](calibration/jet.md)给**[单层测量中的形式磁点矩](calibration/kernel.md)**与[实零层上的共同导数](calibration/whitney.md) | [中央留空](relative/lift.md)、[任意预定磁谱](analytic/highcut.md)、[形式磁柱相容](extended/whitney.md) | 实零层附近的有限阶，未断言完整参数级数收敛 |
| X1380 | [真实与形式磁矩的同一采样多项式](calibration/actual.md)、[点矩的对齐](calibration/chart.md)给**[不依赖窗口的点矩坐标及实际磁速度差](calibration/common.md)** | X1379、X1355、[有限阶移位](extended/sample.md)、[主化相除](sixshell/divide.md) | 以新坐标计算漂移，不将坐标差按二阶小量略去 |
| X1381 | [整面加单侧](extended/onecut.md)、[两侧同时覆盖](extended/bothcut.md)及[任意中性背景的有限壁网格重抽](extended/background.md) | X1376、X1377、X1370 | 测度类按相邻区域间的荷转移分类，未把所有条件核的系数等同 |
| X1382 | [一孔荷的局部差](extended/deltalabel.md)、[跨棱角开口的重抽](extended/leak.md)及**[任意有限真壁上正距各片的条件积分类](extended/netcharge.md)** | X1381、[细管](guard/line.md)、[孔间相位](screening/local.md) | 各粗壁按分支求和，所有相容的细标签都出现。只断言测度类 |
| X1383 | [闭立方体室荷的六面相位及棱带校正](sixshell/edgephase.md) | X1382、[控制圈缩窄](screening/third.md) | 共享的面相位逐格消去，保留各盒校正 |
| X1384 | [奇簇与远磁点](closure/odd.md)、[三次点的可积上盖](closure/potential.md)、[固定磁柱接触](closure/leg.md)及[消去外端的滤波](closure/border.md) | X1375、X1378、X1380 | 在实际减形式的磁矩中只留同一固定大球内的单、双局部权，尚须处理内端接触和中段 |
| X1385 | [分离的两枚权](closure/distance.md)、[内端与主区](closure/weight.md)及[两侧的快频消去](closure/end.md)给出**[磁点矩校准以后的实际磁速度](closure/beta.md)** | X1384、X1380、X1378、X1375 | 反例峰的固定步内，磁漂移外多 $+2\pi a^2 P_{\rm m}\mathcal C(v_*,v_*)+o(w+a^2)$，其中 $w$ 为完整速度包络。尚未控制长期累计 |
| X1386 | [跨棱角的局部标签差](extended/caplabel.md)和[完整矩形网的磁芽预测](extended/netgerm.md) | X1382、[同一分支内的替换](extended/sectorlaw.md)、[开区强投影](aperture/germ.md) | 完整网要求各室 Lipschitz，相对开片取正则位置 |
| X1387 | [低底激发的实壳](closure/excited.md)、[重新分组](closure/regroup.md)给[非磁三次坐标在不同起层的二阶相容](closure/matching.md)和[含真实测量行的非磁速度方程](closure/speed.md) | X1374、X1378、X1385 | 所用慢速段内保留严格幂，不要求每处活动振幅有下界 |
| X1388 | [有限面网的磁加权条件密度](extended/netrank.md)、[折片上的荷差](extended/maglabel.md)和[长方体网的开面生成](extended/convextrace.md) | X1382、X1386、[凸壁漏读](separated/aperture.md) | 完整网的真空律，开片投影取正则位置 |
| X1389 | [逐面分配棱校正](sixshell/cellular.md)及[周期的整格室荷](sixshell/gridphase.md)，[两层网的守恒式](sixshell/crossgrid.md)可在[同一不动场的多层上共用](sixshell/unifgrid.md) | X1382、X1383 | 每层读数在前后两次换网时不改，跨层偏差是逐面稀有事件的带向和 |
| X1390 | [同层连通簇的指数尾](sixshell/chainbound.md)和[实同态下的重边簇重解](sixshell/balance.md) | X1389、[反向自由盒](entropy/iterate.md) | 在远离固定中性正底点词的整张边界截断到对数宽，不预设实同态有矩 |
| X1391 | [轴向局部量的严格面积增益](flux/axial.md)及[整盒求和](flux/period.md)给**[每个聚点的每枚物理荷均为有限阶](flux/torsion.md)**，固定能带所生有限群有共同大小及底能上界 | X1390、X628、X722、[真格对称](extended/alphabet.md)、[跨场商群](fixed/quotient.md) | 不假设 W。仍允许额外的有限阶荷，任一有限批只在有限群中相加 |
| X1392 | [高概率面值生成全部荷群](sixshell/finitecharge.md)，并且**[全体聚点的整个物理荷群有限且阶数、最大底能均有共同上界](sixshell/allcharge.md)** | X1390–1391、[跨场两孔表](copy/segment.md)、[跨场商群](fixed/quotient.md) | 在一个聚点附近只会出现其商群 |
| X1393 | [磁与非磁的共同原函数](closure/joint.md)及[包含速度的代数时间权](closure/hull.md)给**[完整速度在整段小于活动平方的必要条件](closure/brake.md)** | X1385、X1387、[速度矩阵方程](extended/matrix.md)、[解析弱原函数](arrival/select.md) | W 失败时在每一磁聚点均可取长度至少为活动倒数某固定正幂的窗口，未排除近于驻定时两项抵消 |
| X1394 | [只读开面磁记录后的室荷后验支撑是固定子群的陪集](extended/openclass.md) | X1382、X1386、X1388、X1392 | 正插入的混合，未判定子群是否为零 |
| X1395 | [实际低速段达到活动倒数的任意固定倍](closure/epoch.md)并给[二阶静态抵消式](closure/static.md) | X1393、X1385、X1387 | W 失败的必要条件，整段位移为振幅的小量 |
| X1396 | [同能荷的平面环区分](clock/class.md)及[两样本条件积的严格偏差上盖](clock/biased.md)复得 X963 的检验，推广为**[不能分成两枚更低荷时的准确熵率与支撑权指数](clock/shortest.md)** | X963、X1392、[类时平面对易子](operator/timelike.md)、[相位转移](clock/sense.md)、[支撑权](pulse/weight.md) | X963 已含全群的最低非零层。此处也含每个群元的最低非平凡层，平稳试验下给定共同环后只剩两个相位候选 |
| X1397 | [多孔相位误判下界按孔数相加](clock/puncture.md)，面积代价幂由 $2d-2$ 改进至任意 $d-2+\epsilon$ | X1396、[任意幂分离](analytic/highmix.md)、[局部实施](pulse/phase.md) | $d$ 取在这枚群元不平凡的最小底能。允许各孔有自己的预测量 |
| X1398 | [棱线的分段叠加](extended/segmentlaw.md)、[局部号的完备性](extended/localclass.md)、[漏棱条件似然上尾](extended/linekernel.md)给[非零不可辨号的弯切口配对下界](extended/bentcut.md) | X1394、X1388、X1392、[交点信息界](guard/translate.md) | 允许切口窄化后取极限，未得收缩上界 |
| X1399 | [原函数插值](closure/smooth.md)、[最小群阶处的同图性](closure/endpoint.md)、[速度模二阶差](closure/bend.md)给**[在低速窗中还有归一化的近核速度](closure/kernel.md)** | X1392–1393、X1395、[对称速度方程](extended/codazzi.md) | W 失败的必要条件，活动量取自真实离散时刻 |
| X1400 | [按整个余面任意分割选择局部制备](clock/select.md)，给**[保留孔内自选一色后的误判下界及带噪线性预测下界](clock/freeaxis.md)** | X1396–1397、X963、X1083、X843、[任一色制备](oddgain/margin.md)、[全物理热迹](copy/purity.md) | 选轴可依赖孔外全部记录。$L$ 为带噪线性窗的总平方范数开方，均方误差下界幂为 $(d-2+\epsilon)/(2-\Delta)$ |
| X1401 | [弯切口的双向权和两副本交换的对角积分](extended/twistline.md) | X1398 | 两副本仍需共同磁角 |
| X1402 | [低速段的直线切向](closure/level.md) | X1399、[正底速度导数](extended/slope.md) | 以真实位移作单位，可小于任意活动幂 |
| X1403 | [低速段有活动长度的真实弧](closure/length.md)，[有限谱放大](closure/curve.md)、[实际方向律](closure/occupation.md)、[高点中心](closure/crest.md)给[核一维和非磁正底至二线的限制](closure/apex.md) | X1395、X1399、X1402、[交叉块](gas/matrix.md)、[速度方向](occupation/restrict.md) | W 失败的必要条件。仍容许高维核及纯磁切向 |
| X1404 | [同一开闭上的十六种改号](flux/reset.md)给**[内部反射在整个荷群上满足 $2(1+\iota)=0$](flux/reflection.md)** | X1390、X1392、[原格无号密度](risk/uncolored.md)、[两色截断穿越](risk/bands.md) | 奇数阶部分上的内部反射只能取反。未排除反射取反的荷或二阶荷 |
| X1405 | [正点试验中实际开闭的四个交集各自带有跨环连续统](flux/contact.md) | X1404、[同一网格面值](sixshell/cellular.md) | 在伸缩极限中成立，交集在固定壁的截面维数严格小于一。仍可有四个不同连续统 |
| X1406 | [折角单侧分隔](sixshell/fan.md)及[双侧绕行的严格线幂](sixshell/wedge.md)，给**[漏棱号为零](extended/opencorner.md)及[全网由各开面辨认室荷](extended/openmesh.md)** | X1394、X1398、[整网磁芽](extended/netgerm.md)、[框外回返](surplus/return.md) | 开面联合辨认。未证明单面可在尖锐边界局部实施群元 |
| X1407 | **[正底能量至三的长环恰有四色号各一枚截断穿越簇](flux/count.md)**。在固定足够长的环上还给[两侧各自全正真空配分的四端判据](flux/socket.md) | X1404、[截断穿越](risk/bands.md)、[两壁混合](pairball/mix.md)、[真壁上盖](pairball/wall.md)、[单环检验](clock/three.md) | 两侧都须允许每色各自的异号，却禁止两色同时异号。适用所有非零 $d_\chi<6\gamma$ |
| X1408 | [固定磁检测的两尺度读法](closure/magnetic.md)与[真实后验中的形式导数](closure/tangent.md)，给[三次磁块和驻定漂移导数的矩阵对数相似](closure/jacobian.md)及[有界磁谱的解析读法](closure/spectrum.md) | X1403、X1385、[真实后验](extended/feedback.md)、[移动图](extended/model.md)、[实际三次行](extended/readback.md) | 矩阵绝对精度用 Whitney 延拓，解析替代沿有界谱方向保持所需的一次小量 |
| X1409 | [极小零和正点表在公共外图中每色号各有一枚簇接到所有点](flux/family.md)，一般点表中两色各一簇相交的端点编号也有零荷和 | X1407、[远点控制](pairball/faithful.md)、[正点替换](extended/sectorlaw.md) | 每点非零且底能 $<6\gamma$。内孔半径先固定，原格以后再缩孔 |
| X1410 | [驻定零层纤维的公共切向](closure/regular.md)给**[全部活动权共用一枚纯磁方向](closure/common.md)**，沿此方向三点加权和恒零 | X1408、X1403、[实主化](arrival/resolve.md)、[解析配对](transport/force.md) | W 失败的必要条件。未把有异号的各项单独置零 |
| X1411 | **[每枚色号贯穿簇在两端都有磁化质量](flux/mass.md)**，换成同号复腿给**[非磁底能至少为 $\min(L_4,6\gamma)$，任一聚点磁四荷底能 $L_4>3$ 即 W](flux/fourth.md)** | X1404、X1406–1407、[真实配对](risk/jointarms.md)、[磁荷严格凸性](surface/curvature.md)、X1304 | $\gamma>1/2$。严格提高先前的 $2L_2$。仍须取得四荷底能或替代的额外增益 |
| X1412 | [四通道的端点奇偶公式](sixshell/quad.md)及[两份内壁对齐后的薄领穿越](sixshell/against.md) | X1407、X1388、[多孔条件积](extended/netcharge.md) | 每个对齐选项在各自试验中使用 |
| X1413 | [两端长直管分隔](extended/tubeestimate.md)及[管口判别](extended/tuberead.md)，用[正权路径](extended/turncost.md)和[双向配对](extended/wallturn.md)定出[直管外的亲和及误判均为长宽比的指数级](extended/tubeoverlap.md) | X1406、[正点替换](extended/sectorlaw.md)、[真壁磁芽](extended/netgerm.md) | 未得到似然自身的双向矩 |
| X1414 | [局部流修正](closure/repair.md)、[小步穿越](closure/corridor.md)、[高度代价](closure/carrier.md)、[相邻壳](closure/separator.md)及[壳上辨认](closure/identify.md)给[逐荷交换子](closure/defect.md)和**[伸缩矩阵的异轨道块首项](closure/discrete.md)** | X1390、X1403、X1408、X1410、[活动换权](gas/filter.md) | 有界谱保持各轨道。未给出各正底自身的失谐量 |
| X1415 | **[中带任意删弱下的单荷与磁四荷二择](flux/weaken.md)** | X1404、X1411、[带指定同号的增边比较](risk/uncolored.md) | 只在两端读磁场。尚未构造同时压低两项的图 |
| X1416 | [内腔两份共用振幅及开闭后，四路交点全在薄领内](sixshell/junction.md) | X1412、[互离片条件积](extended/netcharge.md) | 大簇的通道指定按辅助图全簇相容 |
| X1417 | [立方壁的球面向量](extended/shellscore.md)、[二点预测的负对数尾](extended/walllog.md)和[交替桥的熵比较](extended/bridgeentropy.md) | X1413、[物理融合](copy/fusion.md)、[真球等距](oddgain/fixed.md) | 线性熵上盖还需正尾 |
| X1418 | [多壳相加](closure/sum.md)、[带投影](closure/band.md)、[外端退出](closure/outside.md)、[逐荷定标](closure/gauge.md)给**[任意固定能层的异荷块首项](closure/normal.md)** | X1414、[按荷定标](extended/moving.md) | 给原基上的逐荷矩阵元 |
| X1419 | [单点接触](closure/local.md)、[多点体积分](closure/volume.md)、[普通表首项](closure/ordinary.md)、[多孔计数](closure/packing.md)、[变尺度网](closure/region.md)、[长链交换子](closure/carry.md)给**[全带权非中性表的一阶极限](closure/norm.md)** | X1418、[消元图](extended/network.md)、[偏移表](extended/offset.md) | 真实非中性距离与活动同阶。尚无全部二阶余项 |
| X1420 | [四通道的入口大跳可限制到任意固定批全正辅助延续的两个对应真簇](sixshell/entrance.md) | X1416、X1407、[端记录的格条件](stress/label.md) | 仍容许薄领本身的路径 |
| X1421 | [候选边的局部预抽](extended/routeprobe.md)及[可变网格](extended/routemesh.md)给**[直管外两向典型对数密度按长宽比线性增长](extended/routeprice.md)** | X1413、X1417、[自由盒](smoothing/box.md) | 概率界不需要单壁正尾。尚未控制熵 |
| X1422 | [壳碰撞的扣除](closure/mask.md)、[内外接触](closure/interior.md)、[多点展开](closure/assemble.md)、[两向特解](closure/particular.md)、[异能级消元](closure/frequency.md)给**[固定复杂度非中性词的近二阶余项](closure/precision.md)** | X1418–1419、[插入两向解](extended/green.md) | 一次插入在真实中性表上取值。未给全带权精度 |
| X1423 | [夹层同号端在不给号时也有确定的配对](sixshell/matching.md)，且**[每对可绕过横色可指定的区域，在各强接触集上有整段条件路](flux/detour.md)** | X1407、[内盒重采](armmotion/update.md)、[开路紧支撑](closure/path.md) | 在振幅上重抽，可对有限个给定的障碍同时要求。未把不同路当成不同簇 |
| X1424 | [分尺度试验](extended/portmix.md)与[总精度尾](extended/routecost.md)给**[直管外两向对数似然的指数尾，极限相对熵至多线性](extended/portprice.md)** | X1421、[单荷混合](pairball/mix.md) | 在有孔闭壁上有同阶熵下界 |
| X1425 | **[全带权非中性表的一次插入有严格超一次的误差](closure/gain.md)** | X1419、X1422、[完整消元网络](extended/network.md) | 误差幂依赖带宽及权的间距，尚未给磁投影小于速度的误差 |
| X1426 | [正底点词下的磁矩和同步半和差](flux/polar.md)给**[任意物理非零荷的正底与最低磁单态的三点值严格负](flux/thermal.md)**，并[严格压低非空中性磁词](flux/strict.md) | [正底配对](fixed/fusion.md)、[小壁对齐](pairball/gap.md)、[首单态](oddgain/simple.md)、[磁正性](oddgain/positive.md)、[守恒层](oddgain/conserved.md)、[物理应力](pairsector/conformal.md) | 严格负号位于能量低于三的磁槽 |
| X1427 | **[混合能量严格超过物理荷及磁荷各自底能之和](flux/offset.md)** | X1426、[整荷到达](pairball/reach.md)、[二次展开的单腿](oddgain/control.md)、[磁球面高矩](oddgain/fixed.md) | 两个荷都非零。没有给纯物理荷的额外下界 |
| X1428 | [壁上端迹同时避开异色双臂和交迹](sixshell/tracehit.md)，[绕路可另避开临时端表的异色冲突](sixshell/sieve.md) | X1423、[开迹抽取](risk/jointarms.md)、[窄缝](clock/seam.md) | 首批指定片固定，后加端表的距离与比值可按小幂缩小 |
| X1429 | [有背景的换路](extended/routeword.md)给[同室荷的外测双向幂](extended/sectorpower.md)、[磁球正负矩](extended/mirrorpower.md)及[同荷物理角比值矩](extended/signedpower.md) | X1424、[分室](extended/chamber.md)、[整角正锥](cofinal/polar.md) | 先固定互离几何，余量可随背景而变 |
| X1430 | [保球运动](extended/anglecost.md)、[共同环最小条件原子](extended/phasefloor.md)和**[每枚候选的真空似然率](extended/phasepressure.md)** | X1429、[两孔标签](hitting/label.md)、[完整环](clock/rate.md)、[同能辨认](clock/class.md) | 真空中每个非平凡候选的率严格高于该荷底能 |
| X1431 | [活动读数](closure/detector.md)及[非磁原函数的校正](closure/energy.md)，另有[短路](closure/radial.md)给[解析高度的严格超一次原函数余项](closure/curl.md) | X1425、X1422、X1419、[实解析配对](transport/force.md) | 非磁功还含 $O(w a^{2+\delta})$。实际磁力的相对精度另需证明 |
| X1432 | **[重新抽取两色时闭壁荷读出两种端号奇偶之积，任一色的差异集可判对色奇偶](sixshell/bit.md)** | X1423、X1407、[棱带校正](sixshell/edgephase.md) | 连续极限前的判别误差可在所有互补片中同时控制 |
| X1433 | [从磁图上近一簇的作用](closure/basis.md)及[双步配对](closure/twopoint.md)得到[磁侧的势](closure/metric.md)，[真实两点窗](closure/window.md)、[折回行](closure/fold.md)和[同一列磁测量](closure/match.md)给出共同度量 | X1431、X1419、[驻定弧的表](extended/whitney.md)、[校准坐标](calibration/common.md) | 只需在实际低速窗读出度量至正幂 |
| X1434 | [异荷混合项](closure/coupling.md)、[轨道间的矩阵式](closure/orbit.md)及[两份体积常数](closure/constant.md)给[磁力到严格超二次](closure/second.md)，[平移校正](closure/tilt.md)得**[实际联合势的一步增量](closure/relative.md)** | X1433、X1431、X1385–1387、[能量导数](extended/codazzi.md) | 在 $w=o(a^2)$ 的窗口，相对正增量可达 $a^{2+\delta}=o(w)$，仍留更慢区 |
| X1435 | [局部编号的条件行](extended/branchrow.md)给[整相位根积的夹逼](extended/rootphase.md)与[压强](extended/rootrate.md)，推出**[所有物理荷的完整相位表熵率均为本荷底能](extended/allrate.md)** | X1430、[完整环](clock/rate.md)、[有限荷群](sixshell/allcharge.md) | 对一般荷还须分别处理只看共同环的熵率 |
| X1436 | [每个端号都能在任一异色端的强接触集邻域读出](sixshell/orientation.md)，且[一色的正则点在去心小环至多留一个公号](sixshell/puncture.md) | X1432、X1428、[实场交比](channel/sign.md)、[外接线比较](closure/buffer.md) | 先给夹层振幅，不把一整片的判别降到单点 |
| X1437 | [自然锥端点](extended/naturalend.md)、[端点真壁](extended/endwall.md)、[分支亲和](extended/endshield.md)给[错号根积的固定倍数](extended/rootbound.md)，[完整相位相对熵只差有界项](extended/rootentropy.md) | X1435、[盘模](fixed/inversion.md)、[整荷收缩](oddgain/contraction.md)、[条件信息](guard/square.md) | 任意荷，先固定聚点和环步 |
| X1438 | [联合似然的加法误差](extended/joinphase.md)、[赔率二择](extended/odds.md)给[二元最优误判的上、下盖](extended/bayesphase.md) | X1437、[环均值](clock/biased.md)、[同能辨认](clock/class.md) | 方差正时距主幂至多损失对数平方根。支撑权的同阶式要求该荷不能拆为两枚底能都较低的荷 |
| X1439 | [端簇磁化质量的互相奇异](sixshell/separate.md)、[两色同时接线的二荷幂](sixshell/stagger.md)给[允许先删已读位置的分割检验](sixshell/partition.md) | X1432、X1428、[双旗](screen/pairflag.md)、[真二荷](aperture/kernel.md)、[实场交比](channel/sign.md) | 只按振幅选色，固定细集可按低于二荷的维数先测，尚不能读完闭壁 |
| X1440 | [低速窗口外的一步](closure/every.md)和[共同势](closure/join.md)给**[双侧各有任意固定倍 $a^{1-\kappa}$ 长度的超低速弧](closure/span.md)**，其上速度均为 $o(a^{2+\kappa})$ | X1434、X1393、X1395、X1399、X1403 | 允许活动在中间趋于极小。弧长没有直接给净位移 |
| X1441 | [活动无下界时的非中性上盖](closure/envelope.md)、[能量按磁净位移展开](closure/frozen.md)给[长段共用一个三次多项式的近临界集合](closure/cubic.md) | X1440、X1434、X1422 | 给长于活动的一段上磁势与非磁立方的差。未排除沿近临界集合移动 |
| X1442 | [两份有序局部删弱的首磁单态若相同则全部远处磁矩相同](flux/ordered.md)，故**[有额外荷时切出一只自由洞的首磁单态系数严格负](flux/hole.md)** | X1426–1427、[内删权的全部荷](sixshell/cut.md)、[厚插入](pairball/radial.md)、[单镜传递](screen/crossbox.md) | 固定物理尺度的小洞，可缩小。未要求最近邻键能已经定标 |
| X1443 | [真壁合并与多代线性界](flux/buffer.md)给[逐代小洞在外壁的纯磁替代](flux/dilution.md)，可在真正的删边图上[严格增大磁四荷传递幂](flux/attenuation.md) | X1442、X1427、X659、[多盒增边](../ising-ii/annulus/twist.md) | 有额外荷且其最低能量高于首个磁单态时，误差在固定外壁计 |
| X1444 | **[单点条件放宽为 $L_4\ge3$ 即 W](flux/threshold.md)** | X1443、X1411、X1415、X1304 | 若 W 失败，每一份聚点都严格 $L_4<3$。尚需排除整个剩余区间 |
| X1445 | [赔率的普通环检验](extended/ringtest.md)、[多孔匹配](extended/manyphase.md)、[角锥上的正转移](extended/radialpositive.md)与[可选制备](extended/adaptivephase.md)给[保一色及带噪观测下的误判下界](extended/colorodds.md) | X1438、X1400、[中带换轴](pulse/cap.md) | 在 $N$ 个孔上至少为 $c N r^d/\sqrt{\log(1/r)}$，按文中的互离与剂量限制 |
| X1446 | [每格按局部振幅只留一色仍可恢复磁窗](sixshell/selector.md)、[逐批的四角耦合检验](sixshell/jointcost.md)及[按磁权二的维数抹去强接触](sixshell/thinset.md) | X1439、X1432、[骨架重采](closure/skeleton.md) | 最后一项在支撑中保留指定的正比值，不是一致高概率断开 |
| X1447 | [单轨道慢速段](closure/strip.md)、[远离段端后速度贴近磁层](closure/cone.md)给[一维磁层的穿越长度上界及全表提升](closure/crossing.md) | X1440–1441、[速度变号](occupation/sign.md)、[物理表提升](extended/lift.md) | 磁秩一，单条非磁三次正底轨道且自三点正。仍可沿无端点的弧循环 |
| X1448 | [扩张换轴](extended/phaseturn.md)、[物理正锥](extended/phasepositive.md)、[带荷相位表的转移链](extended/phasemarkov.md)及[真空的双向上盖](extended/phasecap.md)给[相位与全角赔率的比较](extended/angleodds.md)、[沿保球轨道的误判](extended/geodesic.md) | X1437–1438、X1445 | 读整段相位表，按双曲距离计长度 |
| X1449 | [单调穿越的斜率](closure/slope.md)及[水平微分方程](closure/horizontal.md)给[两插入的交换子限制](closure/bracket.md) | X1447、X1422 | 仍在一维及正自三点假设下 |
| X1450 | **[每一聚点上首磁单态 $e<\min(4\Delta,11/4)$，对全物理空间有共同谱隙](temperature/crossing.md)**。[最近邻热单位](temperature/unit.md)、[首线](temperature/line.md)和[中心模板](temperature/template.md)可按同一列使用 | X1081、X835–836、X1411、[粒子涡旋 T41](../../../particle-vortex-duality/work/crossover/crossing.md) | 不假设 W。特别 X1443 的谱次序条件自动满足 |
| X1451 | [临界热键的磁制备](dose/unit.md)及[紧支热表](dose/table.md)说明**[有限剂量不能激活单个临界荷的壁预测](dose/wall.md)** | X1450、X1415、[粒子涡旋 T44](../../../particle-vortex-duality/work/crossover/cumulant.md) | 允许无界壁，要求文中的一阶费用和物理正距。先固定剂量再送格距 |
| X1452 | [局部角流](dose/phase.md)、[整空间同列升温磁律](dose/whole.md)与[真实轴质量](dose/mass.md)给 $M_Q t^{1/(3-e(Q))}$，磁谱底相同 | X1450–1451、X573、[粒子涡旋 T45](../../../particle-vortex-duality/work/crossover/wider.md) | 此处允许 $M_Q=0$ |
| X1453 | [有限温度的普通纪录和裂腿](reheat/record.md)给**[整个热侧温带一致的实际单根命中](reheat/root.md)** | X362 的临界 H、[当温行列的旋转](reheat/rotation.md)、X360 的短段、[近纪录](column/pair.md)、[热前缀](../../../particle-vortex-duality/work/mass/drift.md) | 各行按当温实际盒和定标，不声称全部尺度仍有幂增长 |
| X1454 | [相对角的 Fourier 系数](temperature/wire.md)与[有限热环](temperature/belt.md)给[归一端窗间的质量上盖](temperature/window.md)，故**[任一固定剂量有一列正缩放质量即 W](temperature/mass.md)** | X1451、X1415、X1304、[有限环证书](../../../particle-vortex-duality/work/mass/certificate.md) | 不需质量在各聚点取相同值 |
| X1455 | [双侧温窗压强](dose/period.md)、[实际升温背景的再展开](dose/repeat.md)给[互离热磁流核与伸缩](dose/actual.md)。另有[李杨端点判别](dose/pressure.md)与[正质量时的斜率](dose/slope.md) | X1450–1452、[八胞比较](../../../particle-vortex-duality/work/crossover/repeat.md) | 最后一项要求质量正 |
| X1456 | [有限热系数](heated/shell.md)和[实际温度下消去](heated/transfer.md)配合[单侧热预算](heated/budget.md)，给[中性磁协方差上盖](heated/local.md)、[无质量的三半下界](heated/lower.md) | X1452、X1455、[热磁消去](../../../particle-vortex-duality/work/crossover/extrapolation.md) | 无质量时归一外词的响应至多 $C_\epsilon R^{-3+\epsilon}$，含内团的距离权 |
| X1457 | [未来增长给固定物理前缀的相对幂](reheat/prefix.md)。直接用[两接线块](reheat/length.md)得到**指数长度内普通盒和增量的两幂 $3/2+\eta,2-\eta$ 及二荷相对正幂** | X1453、[强轴入口](erasure/entrance.md)、[谱下界](../../../particle-vortex-duality/work/separation/wire-pole.md)、[相对二荷](aperture/interval.md) | 第二法独立于 X1456，整个温带 $mR\le D$ 内一致 |
| X1458 | **[读过有限张真面后的分隔至多 $C\exp(-c mR)$](reheat/screen.md)**。因此矩形、圆盘的分离上盖及条带尾可在整个温带一致使用 | X1457、[分段分隔](twoleg/ramp.md)、[报告协方差](separated/raw-touch.md)、[上半壳](guard/square.md) | 指数长度外两侧各加独立报告。按真实条件平均 |
| X1459 | [变温行列中的真面、磁恢复与迹](reheat/field.md)给**[同一变温极限场伸缩轨道两端的聚点全部共形不动](reheat/orbit.md)** | X1457–1458、X484–485、X500、X502、[有限总增量](secant/flow.md)、[真实运动表](armmotion/end.md)、[轴迹取等](pairsector/flat.md) | 原极限按 $N m\to0$ 选列，先送格距再送倍率。原极限本身可以不共形 |
| X1460 | [二次放大的磁紧性](infrared/scale.md)、[首磁单态](infrared/pair.md)、[移动谱隙](infrared/band.md)和[单镜及隐藏荷](infrared/wall.md)给**[同一固定内偶极在所有大二进倍率下的下盖](infrared/line.md)** | X1459、[整数交叉](../../../particle-vortex-duality/work/crossover/crossing.md)、[单镜传递](screen/crossbox.md)、[厚插入](pairball/radial.md) | 假设无质量。另有[临界额外荷与红外磁四荷比较](infrared/fourth.md)，不参与主证明 |
| X1461 | **[每一份临界聚点的实际缩放质量 $M_Q>0$](infrared/magnetic.md)**。用真壁的一阶预测和有界磁分箱重作 X1460 的低态及迭代，再用[同一协方差的两幂矛盾](infrared/conflict.md) | X1452、X1456、X1457、X1459、X1460 的磁部及递推、[两色改接](screen/pairflag.md)、[双切](charge/fourth.md) | 假如无质量，内磁协方差同时有 $-11/4-\epsilon$ 下幂与 $-3+\epsilon$ 上幂。无须唯一红外聚点 |
| X1462 | **[三维临界自由 XY 磁场在固定方差单位下的全格距唯一性 W](uniqueness.md)**，全部互离磁核共形，非零竞争极限仅差正常数。每个额外物理荷都满足 $d_\chi\ge6\gamma>3$ | X1081、X1304、X1451、X1454、X1461、[磁归一化](normalization.md) | 研究推导，待独立复核。只取最近邻、零场、磁化率端点和自由态。不依赖精确谱底识别、$L_4\ge3$ 或红外聚点唯一 |
| X1463 | **[高温侧指数及临界等温线](temperature/exponent.md)**。$\nu=1/(3-e),\ \gamma_{\rm mag}=(3-2\Delta)\nu,\ \delta=(3-\Delta)/\Delta$。二阶矩长度与指数长度之比的极限严格介于零和一 | X1462、X1450、X1452、X1455、[轴向质量谱](../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱) | 只在统一选择之后取整反解剂量，不用作 W 的前提。各次幂允许慢变修正 |
