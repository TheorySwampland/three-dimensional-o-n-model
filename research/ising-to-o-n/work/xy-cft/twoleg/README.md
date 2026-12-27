# 同号磁团的两枚额外正腿

三维最近邻零场自由 XY，$\beta_\chi$。W 指[非零全格距磁极限](../normalization.md)，H 指[标准柱曲率上界](../../os/vector/twist.md)。以下推导待复核。最初目标是从 W、H 推出[普通桥命中常数](../wire/hard.md) $\Lambda_L$ 一致有界。该结论与[固定剂量正场检验](../screening/single.md#单根条件)等价。

**[平稳光滑精度表的指数分隔](stationary.md)不要求 W。** 用 $X_R$ 为全格点积盒和，可用同一份平稳光滑计划 $1\le b\le1+\epsilon$，在宽度 $\asymp MR$ 的中带给点精度 $b(i/R)/X_R$ 的独立白表，另给固定个轴向长方体并上的全部真角。内外端条件互信息至多 $Ce^{-cM}$，$R\ge R_0$、$M\ge2$，含计划平均。[穿带真角的极限传递](stationary.md#传到每个磁场聚点)给每个磁场聚点上相应的结论。另有[原格正场分隔](annulus.md)，所用计划完全确定。

**[全部尺度的单根命中](complete.md)不要求 W、H。** 测试盒为 $Q_s$，$Q_{Ls}$ 完整无场，根 $x$ 在外，$F$ 为 $Q_{3s}$ 上均匀概率。令 $u_s=X_s/s^3$ 为全格自由零场点积盒和除以 $s^3$。若实际磁化在 $Q_{3s}$ 至多 $f\le C_*\sqrt{u_s}$，则真实到场路命中 $Q_s$ 的质量至多 $C f G(x,F)/u_s$。$G$ 是本图的零场点积。另有全尺度普通磁化率超一次增长。该推导待复核。

[首次磁矩损失以前的所有入口](clock.md)另给出 W、H 推出普通桥命中常数一致有界的完整候选证明。每次从合格首入改接到同一宏观磁窗，只计后段在一座新窗造成的磁矩损失。共用的停止时刻把所有早先的小窗变成已知阵列，由双副本开迹的一访、二访控制重复计费。两个证明都只用低阶读数。下文高阶的充分条件及失效时的退化要求是另一条路线。

## 读数和判据

设 $U_t$ 为 $Q_t$ 上复自旋的均匀概率平均，$\vartheta_h$ 为第一坐标 $h$ 处的整面反射，$a_h^2=G_\infty(0,h e_1)$。记
$$
 N_j(h,t)=\left(E[U_t^j\vartheta_h\bar U_t^j]\right)^{1/2},
       \qquad R_j(h,t)=a_h N_{j-1}(h,t)/N_j(h,t).
$$
$N_0=1$。$\lambda_j$ 是[内外硬端的最优一致幂](../smoothing/ladder.md)，$\lambda_j/j\to\infty$。$p_j$ 是[先送格距后的同号团主幂](../multiplication/exponent.md)。

* 若对一个固定 $j$ 有 $\lambda_j/j-\Delta>100$，且 $R_{j+1}/R_j$ 在联合极限 $t\to\infty,\ h/t\to\infty$ 中增长快于 $\log(h/t)$，则有 $\sup_s\Lambda_L(s)<\infty$。见[纪录轮廓末节](profile.md#每个大阶都要遇到接触)。只需在其中的多对数倍率上验证。
* 若 $\Lambda_L$ 无界，可在同一纪录列和同一镜距上对每个高阶找到临界增量附近的夹角损失。[双窗混合](mixture.md#变更主项与接触)将必要的判别点降到至多 $j$ 个仿射主项折点。另见[折点没有缺项](../operator/corner.md)和[不同宽度的单腿夹角](../aperture/angle.md)。
* [局部计时](local.md)保留镜距与命中半径的可变比例。镜距缩小到 $h=sM^{-\sigma+o(1)}$ 时，外部只付 $M^{(2-D_2)\sigma+o(1)}$，留盒允许归一化内积按小于 $2\gamma\sigma$ 的幂退化。这里 $M=\Lambda_{\le s}=\Lambda_L(s)$，$\gamma>1/2$ 为[小接线](../smoothing/pin.md)的指数。

## 依赖

| 编号 | 结论 | 前提与上游 |
| --- | --- | --- |
| T1 | [两团分离预测](shell.md)。两枚弱腿付同一份全正响应，有限图分母的删边误差保留两份一阶壳预测 | H、[分离盒](../screen/period.md)、[加权删边](../stress/door.md)。联合弱腿换成 $\Lambda$ 另用 W、[同场两路](../tilt/mixed.md) |
| T2 | [异宽双窗插入](balance.md)。给出真路和附加磁路的选盒、损失及换序，保留可随格距增长的分盒数 | W、H、T1、[同向插入](../marked/packet.md)、[分层保护](../marked/layers.md)、[同号双窗](../wire/pair.md) |
| T3 | [同号团逐腿换宽](width.md)。任意窄的两团允许位置指定及共同碰撞，单端宽度有倍增性 | W、[单腿反射](../pole/signal.md)、[任意背景的大集合](../winding/quorum.md) |
| T4 | [选择共同镜距](height.md)。在同一处控制有限清单及各窗内任意同号词的真实内核 | W、H、T3、[单镜到壳](../screen/crossbox.md) |
| T5 | [两腿插入判据](insert.md)。同一小盒两腿不需两次体积比，未定量只剩全格镜面数据 | W、H、T1–T4 |
| T6 | [传递夹角](angle.md)。若所有固定阶原格相邻比有联合主幂，则 $\Lambda_L$ 一致有界 | W、H、T5、[差荷行列式](../surface/determinant.md)。联合主幂为额外条件 |
| T7 | [坏纪录轮廓](profile.md)。所有高阶都出现增量接触，单阶对数以上间隙足以闭合 | W、H、T5–T6。轮廓上界另用[原格中介窗](../multiplication/lower.md) |
| T8 | [非负窗相邻比保序](order.md)。有限图两组权任意逐点增加 | [多元稳定逼近](../../large-charge/uniformtilt.md) |
| T9 | [局部计时](local.md)。用两级入口放宽保护盒半径约束，允许相对留盒误差随纪录衰减 | W、H、T1–T5、[两级分层](../screening/charge.md) |
| T10 | [同号窗混合](mixture.md)。宽度轮廓单调，接触与主项变更必须同时发生 | W、H、T5–T9 |
| T11 | [部分标签缩宽](mediate.md)。保留整张对面表，移动一枚内标签只付常数，多枚另有按本荷主幂的下界 | 单枚用 W、T3、[定向数 Gram](../pole/gram.md)。多枚主幂另用 H、[原格单端](../multiplication/lower.md) |
| T12 | [保留其它宽窗的反射](reflection.md)。允许任意固定个同心宽度，逐个指定标签可换回自身窗 | W、T3、[任意背景的大集合](../winding/quorum.md) |
| T13 | [局部场相对费用](external.md)。固定对面同号团，局部加场对原磁矩的放大至多为总剂量的多项式，扣去同号真实路后的附加场损失只按局部剂量平方计 | W、T3、T11、[真实配偶分组](../stress/ring.md) |
| T14 | [局部测试的导数平均](derivative.md)。带号远端的测试是余图上有限阶导数的积分。$k$ 条同号路在起始窗保留的平均普通二点至少为原表的 $1/(k+1)$ | 恒等式与二点下界只用有限图真实配偶，统一上界另用 W、T13 |
| T15 | [逐条配偶的配分比](stieltjes.md)。在同一起始窗添入同号标签，余图磁窗配分的平均相邻比为平方场强的 Stieltjes 变换 | 有限图、T14、[多元稳定逼近](../../large-charge/uniformtilt.md) |
| T16 | [首次磁矩损失](clock.md)。单根硬端比较、固定剂量正场检验、普通桥命中常数一致有界 | W、H、[单根纪录](../screening/half.md)、[首入壳响应](../screening/growth.md)、[有孔壳](../report/cut.md)、[配偶损失](../aperture/charge.md)、[定向数 Gram](../pole/gram.md)、[双窗损失](../wire/loss.md)、[两次访问](../../switch/background.md)。不依赖 T1–15 |
| T17 | [网格首次接近](grid.md)。对任意弱根保留一份局部磁化的上盖，按累计权截断全体网格盒，停后任意位置的行和严格次一次 | W、[带号配偶损失](../aperture/charge.md#前缀上所有固定比例的磁矩)的有限图部分、[定向数 Gram](../pole/gram.md)、[双窗到一访](../wire/pair.md)、[双窗损失](../wire/loss.md)、[两次访问](../../switch/background.md)。不依赖 T16 |
| T18 | [跨尺度比较](jump.md)。$u_s=X_s/s^3$ 作单位。小尺度 $t$ 的局部条件给出 $A(s)\lesssim\max\{(s/t)^6,(t/s)^{1/6}A(t)\}$，较大尺度 $s$ 不要求合格 | T17 的有限图部分、[滑动红外](../../infrared/scale.md)、[二荷纪录](../column/record.md)或[一对二荷近纪录](../column/pair.md)。不依赖 W |
| T19 | [二荷纪录上的一致界](density.md)。$Y_{2^n}/2^{\sigma n}$ 刷新的全部尺度及任意固定倍率，单根命中常数一致有界 | T18、[长段筛选的区间形式](../column/height.md#从一个有普通历史的半径开始)、[后缀纪录计数](../winding/prefix.md#每段向内区间都可选层)。不依赖 W |
| T20 | [停后的真实时间](volume.md)。$K=s/t$，停时自选 $O(Kt^3)$ 个位置后，平均剩余时间至多 $C_\epsilon K^{6/7+\epsilon}\Gamma_t$ | $s,t,h$ 的普通超一次历史，$h\le sK^{-B}$，$q_h\lesssim q_t$、[停后小集](../virial/adaptive.md)、[保留一枚活动端](../../non-gaussianity/radius/adaptive.md)。不依赖 W |
| T21 | [弱磁区里的真实场路](field.md)。在二荷近纪录 $t$ 上，只要求局部磁化 $\le f\ll\sqrt{g_t}$。由场路上矩及插值得实际时间的上界。任意弱根可删去一组确定的小例外集 | [两条实际腿的中间端换位](../amplitude/face.md)、[两次切口](../amplitude/layer.md)、[辅助偶极交换](../../large-charge/onefar.md)、[合格壳](../../embedding/association/residence-power.md)。不依赖 W |
| T22 | [三尺度的单根时间比较](time.md)。$s>t>r$ 的超一次历史、$K=s/t$ 足够大、$r\le sK^{-B}$、$q_r\lesssim q_t$ 给出 $A_L(s)\le\max\{K^{D_0}, K^{-1/30}A_L(t)\}$ | T17–18 的网格及 Gram 估计、T20–21、[两弱端一访](../column/pair.md)。不依赖 W |
| T23 | [全部尺度的单根命中](complete.md)。$A_L(s)$ 一致有界，且 $X_t/X_s\lesssim (t/s)^{1+\delta}$ 于 $1\le t\le s$ | T22、[普通增长历史](../column/ordinary.md)、[短段首越增量](../aperture/height.md)。不依赖 W、H |
| T24 | [原格正场环分隔](annulus.md)。在中带施加 $H_r$，两端曲率及混合对数密度均为 $O(e^{-cR/r})$，故 U 成立 | [普通增长](../aperture/drift.md)、[同图两弱端](../screening/joint.md)、[柱曲率](../column/history.md)、[稀疏集高矩](../aperture/thin.md)、[场路保护](../wire/field.md)、[单窗剂量](../wire/dose.md)的有限图部分。不依赖 W |
| T25 | [用实际尺度比设计白表](design.md)。各档按 $b_r/b_R$、$g_r/g_R$ 的实测比选盒，得到固定幂的相对信息增益 | T24、[原格接线](../aperture/kernel.md)、[区间二荷](../aperture/interval.md)、[普通严格幂](../operator/drop.md)、[按剩余信息计费](../fractal/gain.md)的预算证明。不依赖 W |
| T26 | [原格白表的分段分隔](ramp.md)。有底表和穿带真角时，分段独立参数平均给任意负幂的条件信息，多盒误差按同一份真实样本成乘积 | T25、[原格穿带](../aperture/mesh.md)、[贴边两根](../separated/raw-touch.md)、[信息密度](../transmission/cost.md)、[回推](../transmission/notch.md)的局部估计。不依赖 W |
| T27 | [平稳计划](stationary.md)。固定误差预算后可用一档平稳高度，任意两端距离 $M$ 个单位，计划平均的条件互信息至多 $Ce^{-cM}$。允许穿带真角，所有磁聚点有相应上界 | T26、[探测整盒](../sampling/probe.md)、[逐棵计数](../multiplication/uniform.md#多个初始外点逐棵计数)、[整表紧性](../pressure/report.md)、[单盒预测](../aperture/cube.md)的内缩方法。不依赖 W |
| T28 | [同厚度的逐框增量](frame.md)。对孔外测试将单枚磁腿的增量定位于真磁环带。扣去首磁项后全部小框的配对趋零 | W、T27、[薄壳四项差](../membrane/shell.md)、[无限中面](../mask/middle.md)、[空球预测](../gradient/regular.md)、[奇部余隙](../separated/spectrum.md)。未处理与外测同量级的框 |
| T29 | [单枚磁腿的孔外光滑核](exterior.md)。孔径 $d$，在孔内有直至高度零的奇延拓，$k$ 阶导数的 $L^r$ 范数至多 $C d^{1-\Delta-k}$，$1<r<2$。任意有限个有正时间余量的磁词预测之积可在点尺度取一次项 | W、[单腿矩](../mask/root.md)、[孔外实差商](../mask/puncture.md)、[四份孔外记录](../mask/causal.md)。未证一次系数为零 |
| T30 | [联合律的秩与后验总变差](rank.md)。固定正距时，联合密度在真实边缘积下的一阶秩误差按任意负幂下降。孔外一次点值可配对任意两侧正距和孔外联合读数 | 秩界只用 H、[多道删边权](../entropy/nearly.md)。开孔另用 W、U、[单侧正距盒](../membrane/half.md)、[一次点值](../membrane/puncture.md) |
| T31 | [逐环条件秩](segment.md)。允许预读固定个长方体上的真角，包括开孔中面。内外尺度比 $u$，平均变差误差 $u^N$ 只需 $C_N(1+\log(1/u))$ 的条件秩。单侧测试可提升到双侧总变差 | 秩只用 T26、H、[删边比较](../../ising-ii/annulus/twist.md)。三维外域应用另用 W、U、[两侧远记录](../mask/exterior.md) |
| T32 | [开孔抽样的重叠余项](match.md)。允许全部中面作系数，控制盒读数的条件协方差阵算子范数各阶矩 | W、U、T31、[单盒后验](../mask/direction.md)。重叠余项未消去 |
| T33 | [补远测试的一阶费用](cover.md)。真整面上，半径一的近盒与距离 $R$ 外任意记录的条件协方差一阶矩至多 $C_\epsilon R^{-3/2+\epsilon}$ | W、U、[单盒后验](../mask/direction.md)、[双环](../mask/buffer.md)、[有盖比较](../comparison/cap.md) |
| T34 | [补真薄盒的两个方向](sliver.md)。宽 $r$ 厚 $d$ 的薄盒对远测试的预测增量二阶矩至多 $C_\epsilon(d/r)^{1-\epsilon}$。两薄盒在给定整面后的协方差可按切向距离求和 | W、U、T33、[整面后的一盒方向](../mask/direction.md)。T32–34 先固定长度再送格距 |
| T35 | [真角面挖一只实际格孔](raw.md)。整面挖去半径 $h$ 方孔，距 $R$ 外三维全记录的后验总变差二阶范数至多 $C(h/R)^{1+\epsilon}$，某个 $\epsilon>0$ | T26、T31、H、U、[普通桥再访](../mask/return.md)。不依赖 W |
| T36 | [真薄盒的原格预测](lattice.md)。将 T33–34 改成任意实际格距间的结论，允许一步格厚度 | H、U、T27、T31、[原格接线](../aperture/kernel.md)。不依赖 W |
| T37 | [复低能态的小片量子约化](positive.md)。单位态的一步能量至多 $B/R$ 时，半径 $r$ 方片内与真空的迹距离至多 $C(1+B)^{1/2}(r/R)^\delta$，某个 $\delta>0$ | T31、[板核](../charge/harmonic.md)、[真平面表示](../../ising-ii/plane.md)。不依赖 W |
| T38 | [同面多片的量子约化](joint.md)。固定片数、片径至多 $h$、互距至少 $100l$，联合约化与局部纯态的经典混合的迹距离至多 $C(h/l)^{1+\epsilon}$。允许片间纠缠算子 | T31、T35、[单端代理](../surplus/proxy.md)、[真平面表示](../../ising-ii/plane.md)。不依赖 W。未给出双奇端的磁首项 |
| T39 | [量子切口的两侧积分](slit.md)。任意量子收缩的原格切口在两倍半径处有统一的一阶预测上界。先对壁核取迹范数仍成立 | [穿面信息密度指数矩](../surplus/seam.md)、[删边比较](../../ising-ii/annulus/twist.md)、H。不依赖 W |
| T40 | [两片联合真空约化的首荷展开](matrix.md)。在迹范数中保留磁主项和相对幂误差。允许对两片作纠缠测试，两个半径可任意不同 | T39、[背向删边的加权转移](../operator/wall.md)、[真实一荷系数](../aperture/principal.md)、[原格两阶接线](../aperture/kernel.md)。不依赖 W |
| T41 | [低能态的完整一荷项](band.md)。任意参考，谱带压缩有量子首荷项。平均能量至多 $e$ 时小片迹距离至多 $C\sqrt{eh}$，并有同阶下界例 | T40、[整板夹心](../stress/sandwich.md)。不依赖 W |
| T42 | [磁压缩为零时的真空壁切口](vanish.md)。强实现的物理算子若磁压缩为零，固定正距真角壁上一阶预测趋零 | T26、T35、[半壁乘积检验](../surplus/sign.md)、[各聚点的面角表示](../armmotion/subsequence.md)。不依赖 W。全格真空结论尚未换成有限自由盒权 |
| T43 | [正侧壁柱上两条短缝](pillar.md)。若自由端使无限正柱的中央稀有事件有正质量，则在无限正柱上开两条短缝、各接有限自由外图，仍可测出该事件 | [正柱热对角](../mask/pillar.md)、[混合压强](../risk/background.md)、[切向谱锥](../../ward/flux/cone.md)。不依赖 W |
| T44 | [正室逐面延长](rectangle.md)。将正侧壁开口的长方体外图沿各方向独立延长到半无限板，得到多根镜像柱联合检验 | T43、[薄板接线](../separated/plate.md)、[多份镜像柱](../pulserow/roof.md)。不依赖 W。未将一般两柱联合事件换成一份事件的镜像积 |
| T45 | [局部删键和真实读数](outside.md)。正时间有隙时，删键后的任意有界局部读数作未归一真面投影，给物理真空生成空间内的向量。另有一根空间轴的反射正性时，真空均值趋零保证整向量趋零 | T37、[物理楔模共轭](../cofinal/mirror.md)、[小开盒循环](../cofinal/open.md)。不依赖 W。一般非负读数的一阶趋零尚不能替代额外的反射正性 |
| T46 | [接线的相斥关系](link.md)。在另一色双臂点集上，相斥是闭等价关系。每个非单点的类落在一枚真实极限簇上，不同正直径簇在此集不相交 | [实际号的锚定](../density/anchor.md)、[接线亏损](../density/bare.md)、[截断簇](../risk/bands.md)。不依赖 W。尚未排除越来越短的相斥对形成链 |
| T47 | [正交镜面上的支撑比较](corner.md)。保留空间镜面的未来乘子时，在同一未来半楔中远离两面作删键，得到的物理向量仍在相应楔的循环空间内。对称内洞的反向比较允许半侧和另一段镜面的任意联合读数 | T45、[谱锥](../modular/vector.md)、[整平面不可约性](../cofinal/exact.md)。不依赖 W。要求半侧与镜面另一段有正时间间隙 |
| T48 | [整条半面的支持](strip.md)。允许时空无界真角表，在两批改键中保持稀有事件 | T45、T47。两次改动关于同一空间镜面对称或第二处位于该镜面严格一侧 |
| T49 | [球面赤道的共同值](belt.md)。有非平凡物理特征标时，球面与内盘加赤道带共用一枚可被局部重抽改变的二值号 | 伸缩不动磁聚点、[相位分解](../armmotion/annular.md)、[两孔](../armmotion/product.md)。未排除该号 |
| T50 | [一只远盒的检验](space.md)。在内洞律下，只须检验再切单远盒时的真角壁稀有性即可排除额外物理荷，也可只用六条远缝 | T39、T42、[物理特征标](../comparison/symmetry.md)。三种充分条件各自待证 |
| T51 | [单侧薄板](panel.md)。将 T50 的联合测试移到混合边界半图或正侧壁直筒一端 | T50、[正背景分离比较](pillar.md)、[小接线](../smoothing/pin.md)。无界硬壁情形尚缺支持传递 |
| T52 | [有限正盖](aperture.md)。可让测试只读一张面，并从单侧图中完全去掉原内洞。切口正向振幅以短自由端上盖 | T51。正盖可触测试外沿，撤掉它的反向比较仍缺 |
| T53 | [贯通空带的两端测试](pass.md)。在一对平行正壁之间，同时读取横带外两侧真角，隐藏带中可以解析地移动一批删弱 | [正板谱锥](../pulserow/roof.md)、T43。要求板宽固定，允许读数无界支撑 |
| T54 | [交换口的单面穿行](junction.md)。内截面跨两份板作交换时，只需一张乘子留出贯通空带，即可排除交换异常 | T53、[交换检验](../density/swap.md)。未将一般乘子化到留空带的情形 |
| T55 | [下室内的逐点平移](ray.md)。固定宽横裂在下室内各处均使测试有正下界，终端向量有真空稀有分量。将下室上沿的端场一直延续则所有这些横裂测试趋零 | T44、[横裂](../mask/crack.md)、[正转移比值](../pulserow/double.md)。未确立撤掉端场时的反向比较 |
| T56 | [两墙各开一口](neck.md)。未读侧的两张墙各自可接出一只无限宽的正壁板，原外测稀有性仍保持 | T44、[折回的正底](../mask/ledge.md)、[一条外臂](../pulserow/branch.md)。还须把两室接通 |
| T57 | [次口插入无测量副本](insertcap.md)。在一只室的第二口可挂原图的正外沿截断，先单独缩短另一翼使装入通路畅通，再逐段恢复 | T56。允许另一翼接独立正壁室，未处理含自由切口的两份副本 |

## 高阶路线的余项

若两窗同宽，T5 此时的坏项含 $R_j^2$，好项含 $1/(R_{j+1}R_{j+2})$。只按一次极大值选阶时，两个幂可以抵消。扩大反射侧的窗能使第一项只在一端使用窄窗费用，但必须保住归一化内积。T7、T10 给出了内积不能保住时的约束。T11、T12 允许一次改变较少的腿，跨多个不同主项时仅有相邻内积的幂下界不能直接相乘。

另一个尝试是先用一对外层同宽团保护许多内盒，再在每座内盒放第二对同宽团。内层亏损可保留外层的两腿增益。但同时保留两层的主项时，靠近外层正端的一团还包含内层的负标签。虽净荷增加二，T3、T12 只对纯同号词适用，未证明可将两层反射增益相乘。
