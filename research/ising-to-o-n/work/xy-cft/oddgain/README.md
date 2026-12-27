# 三维自由 XY 原格镜奇与内部流

取三维最近邻铁磁 XY 在 $\beta_\chi$ 的零场自由态。以下均为研究推导，待复核。O1–9 无需非零全格距磁极限 W，O10–11 使用 W。$a_s^2,b_s^2$ 为一荷、二荷轴向二点。

| 编号 | 结论 | 上游和范围 |
|---|---|---|
| O1 | [单镜及自由盒闭壳](mirror.md)给两色内部反射各自偶、空间坐标镜奇读数的 $\frac rR\frac{b_R}{b_r}$ 增益。输入用小自由盒六阶矩 | [两阶幂](../aperture/kernel.md)、[强磁分箱](../aperture/cube.md)、[反向一致可积](../smoothing/box.md)、[推开](../mirror/window.md)、[六臂传递](../screen/crossbox.md)。中心反演奇可用闭壳结论 |
| O2 | [一张真角表](table.md)给整份有界测试的后验上确界、位置任意阶差分及任意固定阶矩 | O1、[密度逼近](../aperture/cube.md)、[位置差分](../channel/spacing.md)和[平均的矩](../channel/power.md) |
| O3 | [同时反号奇](magnetic.md)给 $\frac rR\frac{a_R}{a_r}$ 的原格对应界 | O1–2 的纪录、[奇词折叠](../atlas/odd.md)。输入用小自由盒三阶矩 |
| O4 | [远端与双热隙](heat.md)把两种尺度估计送到任意磁聚点的完整外部及两端反射空间 | O1–3、[自由盒到任意态](../stress/sandwich.md)。两项均可用于有界磁读数 |
| O5 | [逐聚点真角流](current.md)由同一磁场律确定全部角流和磁场的混合源，含接触项、互离核和各阶差商 | [单盒及有隙多盒](../aperture/local.md)、[原格混合核](../channel/mixed.md)及[角流的两份代表比较](../hitting/ward.md)。保留不同尺度场律间的关系 |
| O6 | [逐聚点极向量重数](flux.md)给有局部代表的内部行列式守恒极向量在 $2+\alpha$ 以下只有真角流的倍数 | O5、[真实一荷主项](../aperture/principal.md)、[薄层测试](../hitting/unique.md)。仍要求分离守恒 |
| O7 | [全部尺度的四次幂与横向谱](spectrum.md)给 $K_{11}(ne_1)\asymp n^{-4}$、$\widehat K(p)\asymp \lvert p\rvert\Pi_{\xi^\perp}$。每份磁聚点决定一份质量测度 | O5、[正质量表示](../kelvin/flux.md)。未证四次幂前系数的全列极限 |
| O8 | [长波净荷的联合高斯分解](normal.md)给正场两号端表全部局部函数平均以外的独立方差 $\rho_*=\lim_{p\uparrow1}\rho(p)$ 和漏率 $w/R^2$ 时的预测上界 | [半空间界](../operator/activity.md)、[净荷能量](../operator/dipole.md)、[变分值](../operator/prediction.md)。未定 $\rho_*$ 是否为零 |
| O9 | [单镜行列式扇区的二次幂](determinant.md)给两色内部各奇、空间一坐标镜奇的真盒 $t_h+m_h\lesssim (r/h)^2\lVert F\rVert_6$ | O1 的纪录、[整壳磁预测](../aperture/kernel.md)、[穿面正性](../../ising-iii/current.md)、[流预测](../mirror/ordered.md)。一般不能再加正幂 |
| O10 | [两层旋转通量](rotation.md)排掉单镜二次层的全部非平凡切向旋转表示。内部同时反号偶、绕镜面法向平均为零的镜奇真磁读数有严格高于二次的幂 | W、O1、O9、[真场伸缩](../separated/spectrum.md)、[带迹应力](../separated/sensor-ward.md)。不要求共形 |
| O11 | [双切向镜奇的原格及物理热夹](axial.md)给内部同时反号偶、双切向分别奇、时间偶的真角读数 $2+\delta$ 次，含整表和任意物理输入 | W、O10、[强分箱](../aperture/cube.md)和[自由盒转移](../stress/sandwich.md)。O9 的整表二次版无 W |
| O12 | [逐不动场正定标](fixed.md)给 $B,B_J,C_T,C_J$ 连续且有统一有限正上下界，全部有限带态有球面真律的所有固定矩。O10 可逐不动场使用 | 无 W。O5–6、[球面真应力](../pairsector/germ.md)、[消迹](../pairsector/orbit.md)、[单应力 Ward](../pulse/contact.md)与[径向带](../stress/volume.md) |
| O13 | [全整数自旋守恒初级](conserved.md)在整个磁词空间只有真角流和真应力，各一份 | O12、[两腿筛选](../surface/spin.md)和[双散度](../separated/collision.md)。适用于每个共形不动场 |
| O14 | [边缘角矩](angular.md)给维三标量同能零模的共形交换律与守恒层消失。二次球谐对标量、应力的对数配对是全体边缘态的定标内积 | O12、[应力重数](../stress/single.md)及[磁模板](../isolation/band.md)。尚缺与实际无权割线的连接 |
| O15 | [中性正锥](neutral.md)的每个支撑对满足任意中性词的二阶行列式等式，并给一荷外积在 $2\Delta+1$ 的约束 | O12、半和差角的同函数积分平方 |
| O16 | [内部单态最低层](simple.md)是唯一全空间不变标量 $\varepsilon$，$2\Delta<d<3$。它对一切中性磁点词非负，对两磁点严格正 | O15、O13 和[应力三点定标](../stress/diagonal.md)。逐共形不动场，未指定原格键能振幅 |
| O17 | [荷底层任意中性表的严格正性](positive.md)给全部互离构形真空值与 $\varepsilon(\infty)$ 振幅均严格正 | O15–16、[各荷底态](../surface/atom.md)、[相邻单腿转移](../surface/curvature.md) |
| O18 | [整球的同一对内外权](sphere.md)把并排两子球和一母球用同一组权上盖。权的同点乘积可积，外删权还统一可积 | [厚方环](../smoothing/collar.md)、[单侧可测](../aperture/germ.md)与[反向删边](../smoothing/box.md) |
| O19 | [三球的稀有事件](rare.md)统一排除整球真记录上能量严格低于三的低态质量逃逸 | O18、[谱计数](../stress/volume.md)。各不动场共同成立，体积打包只用严格低于三 |
| O20 | [三以下谱带不逃逸](band.md)给全体 $P$ 的球面低态强二阶预紧、避谱截线下的秩局部恒定，首中性能量及系数连续、下一层和自旋一短层有统一正隙 | O16、O19、[强分箱](../aperture/cube.md)和[球投影](../aperture/germ.md) |
| O21 | [任意余量球族](packing.md)给临界反设下可共同选取的稀有尺度和任意双子球与父球的同现小量 | O18–19、[Lipschitz 几何的强投影](../aperture/germ.md) |
| O22 | [临界投影](carrier.md)得可数分片有限的真事件尺度及非零正底投影，偏心球嵌入保持该部分，任意不交子球族的条件量之和至多一 | O21、径向热与升降关系 |
| O23 | [临界体积点](volume.md)给整球能量三若发生逃逸时的条件体积密度及精确二点，底层是维三标量，总测度必无限 | O22。必要条件，尚未排除 |
| O24 | [平衡标号的严格正核](strict.md)给任意互离磁点的真空、首中性响应两份严格正定矩阵，并可用共同探针对所有标号同时插值有限带的有号响应 | O15–17、[径向磁点](../stress/radial.md)。有限带含维三标量，未给有号插值的正性 |
| O25 | [首标量的有限带检验](control.md)由短磁对提应力、平移通量及 $\varepsilon$ 融合得到全部有限带的一次满秩。同步正核投影含 $\varepsilon$ 的相对邻域，每一维三标量方向都有两个符号 | O12–13、O15–17 和[平移 Ward](../pulse/contact.md)。未排除三维标量 |
| O26 | [两对对称插入](paired.md)将驻定方向的四点有限部写成标量、自旋二和式，配平单轴谱消掉唯一应力，得高层合式 $\ge16\lVert A\rVert^4/5$ 及全部低标量的正增量 | [四点积分](../relative/fourth.md)、[单轴谱](../relative/heat.md)、O12–14、O16。尚未控制高层合式的上界 |
| O27 | [绝对收敛的逐自旋符号](sign.md)在三个交比区域内取对称径向坐标，驻定式的正侧恰为高于三的 $4j$ 自旋，负侧含真空 $9/2$、真应力、低标量及全部 $4j+2$ 自旋。以五以下的谱权控制指数尾 | O26、[驻定四点零式](../relative/fourth.md)。尚未排除取等 |
| O28 | [两个标记的高带配对](matrix.md)在每个固定偶自旋上分离全部对称双标记，奇自旋分离反对称双标记。内部单态的首修正给 $\varepsilon$ 夹乘矩阵 | O12、O16、O26–27。固定比例的高能窗口联合使用 |
| O29 | [变自旋的严格应力项](moving.md)在 $(1-r)l\to k>0$ 给扣除真空项后的严格正下界，常数由 $C_T$ 确定 | O12–14、O26、O28。基场内单位标量可随窗口改变 |
| O30 | [固定半径高自旋](legendre.md)在双标记任一对称、反对称方向上给扣除断开项后的统一首系数，严格正且仅由 $C_T$ 与半径确定 | O12–14、O26、O28 和[复方向升带](../stress/anomaly.md#只沿一个复坐标升带)。半径在 $(0,1)$ 紧子区间 |
| O31 | [全双标记的扭度隙](twist.md)给应力整塔之外 $\lambda-l\ge1+\delta$，所有自旋共用同一 $\delta$，含反对称双标记 | O12–13、O28、O30 的交叉展开、[四分之一圆](../stress/contour.md)及[磁端点正测度](../stress/regge.md)。固定基场 |
| O32 | [高自旋扭度变换](transform.md)给允许小半径的幂次误差及全部 $6+2n$ 对数系数的严格定号 | O30–31，逐场 |
| O33 | [全秩的负偏移窗](shift.md)对每个固定 $n$ 和充分大 $l$ 给真实谱在扭度 $6+2n$ 以下的分离。首窗重心 $6-135/(2\pi^3 C_T l)+o(1/l)$ | O32、双零多项式与谱权正性，含后裔 |
| O34 | [一条复轴的对偶系数](plane.md)给平面升带的精确三角逆，先在复圆上乘逆多项式，保留下半幂的主阶 | O30–32、[平面升带](../stress/anomaly.md#只沿一个复坐标升带) |
| O35 | [平面最低部分](window.md)给首窗的三个矩及以下能量的总上盖 | O33–34，在三个双零测试上恢复真实正测度 |
| O36 | [四级以内的后裔](strip.md)及[三维初级首窗](primary.md)给初级扭度重心 $6-192/(\pi^4 C_T l)+O(l^{-1-\gamma})$。充分大每个 $l$ 在严格负偏移窗内按奇偶性至少有 $\dim\operatorname{Sym}^2 E$ 或 $\dim\bigwedge^2 E$ 份初级 | O35、[径向生成元](../stress/radial.md)。逐场、未指定单条初级能量 |
| O37 | [磁双点高频](light.md)用角流、应力两塔定标交叉道，导出低奇性幂的系数与二步差分 | O12–13、O30–31、[径向正和式](../stress/contour.md) |
| O38 | [高自旋磁初级](magnet.md)的中性与二荷首扭度重心相差 $\Gamma(\Delta)^2/(\pi^3\Gamma(\Delta-1/2)^2 C_J l)+o(l^{-1})$，均值一阶项定出 $C_T$ | O34–37。含奇自旋行列式表示，不声称逐条初级都具有同一偏移 |
| O39 | [变化场的有限能带](uniform.md)给磁欧氏插入及分离的联合准备一致范数 | [小球制备](../fixed/balance.md)、[双热板](../stress/sandwich.md) |
| O40 | [近守恒排除](short.md)给固定自旋初级离短表示的共同隙；[双点一致量化](common.md)使 O31、O36–38 的扭度隙与偏移估计可在全体不动场上统一 | O12–13、O20、O31、O36–39。全自旋统一仅对上述两类双点可见谱 |
| O41 | [物理初级的局域选择](selector.md)把带荷局域齐次场读到同一能量和自旋，给两局域场交换子的平移不变外测 | [盘图选择](../pairball/physical.md)、[物理板](../fixed/board.md) |
| O42 | [非磁荷通量](charge.md)及[实时间的两处接触](physical.md)把整数自旋守恒分类推进到完整物理空间 | O13、O41、[物理首层](../screening/low.md)、[完整共形 Ward](../pairsector/conformal.md)及[非磁底能](../fixed/cone.md) |
| O43 | [球面真角流](internal.md)实施全部物理荷上的原内部转角，无依赖特征标的附加相位 | [完整欧氏场](../copy/euclidean.md)、[正底态](../fixed/cone.md)和[一枚初态的可达荷](../pairball/reach.md) |
| O44 | [完整物理标量双点](scalar.md)给 $1<2h<7$ 同维同反号的标量初级的高自旋首窗，包括各非磁三次底态。能量三且连续转角不变时，负偏移窗按物理荷积分别给初级重数下界 | O34–38、O42–43、[完整物理融合](../copy/fusion.md)、[欧氏 Ward](../pairball/exterior.md) |
| O45 | [所有偶阶法向磁后裔](normaljet.md)及各磁点分别与反射像相加后的任意点词均在平面磁词闭包。上半球平移、特殊共形通量与磁塔最高球谐给相反符号 | [平面应力分量](../operator/normal.md)、[磁三点定标](../stress/diagonal.md)、[真应力 Ward](../pairball/exterior.md) |
| O46 | [时零磁迹的单侧热隙](slice.md)在完整物理空间成立，任意两个正隙之间等同磁点场的平面积分 | [物理热板](../fixed/board.md)、[局部提升](../fixed/lift.md)、[短复时间换序](../copy/euclidean.md) |
| O47 | [正底场与时零磁迹](touch.md)在任意有限乘积中有共同一阶穿面值，误差 $O(t^{2-\Delta})$。同一平面各磁腿独自移动有 $O(t^{2-2\Delta})$ 误差 | O46、[正底场](../fixed/fusion.md)、[球壳算子](../copy/fusion.md)。固定外测，未放大到任意有界角乘子 |
| O48 | [一只缩盘的正相位转移](swap.md)在磁真律的两份局部记录上只改变一小盘，局部边缘有共同的四分之一次绝对连续，平均磁迹改变量 $O(r^{2-\Delta})$。由此得带噪线性窗表加任意固定外环逼近局部相位的幂下界 | [稀疏片与两份制备](../fixed/sparse.md)、[保正制备](../fixed/fusion.md)、[整面生成](../clock/trace.md)。未给反向速率 |
| O49 | [直边上的指数抵消](line.md)由横向整板和反号偶层的可求和性给任意窄带相位在该带全部量子读数下的指数上界。两孔的有限荷编号条件分布指数趋于均匀，$m$ 份独立无穷阶荷给熵下界 $\frac m2\log(1/s)-C$ | [直边模板](../hitting/collar.md)、[同一编号](../hitting/label.md)、[单镜整壁](../fixed/board.md)、[横向板](../energy/plane.md) |
| O50 | [任意强度的线性磁源](twistline.md)乘在窄带相位旁仍有同一指数抵消，不限频率。由圆平均给出双相位负端的严格隙。直边高矩允许无任何内部奇偶限制 | O48–49、[完整物理首层](../screening/low.md)、[开区生成](../clock/atomic.md) |
| O51 | [带噪线性观测](coding.md)给相位的条件均值上界 $C e^{-c/\eta}+C\eta\log\det(I+\Sigma)$，维数任意。更一般地，平方误差小于 $a/\eta$ 的候选信号数须超过 $e^{a/\eta}$ 才能可靠检验相位 | O50。$\Sigma$ 是单位独立白噪声加入前的磁信号协方差 |
| O52 | [任意排列的双热板高矩](array.md)把 O50 的窄带抵消推到完整物理两端。能量不超过 $c\eta^{-2}$ 的双侧压缩指数小，二维等距放置可到 $c\eta^{-3}$ | O49–50、[原格整板](../stress/sandwich.md)、[物理首层](../screening/low.md) |
| O53 | [保持一色的荷子群](onecolor.md)是给定该色及外圈后两次局部编号的全部可能差，独立于所选内部方向。其零化群正是局部实施相位只须单色加外环的一组全局对称 | [控制圈投影](../armmotion/product.md)、[共同编号](../hitting/label.md)、[磁迹的局部生成](../clock/atomic.md)。尚未判定子群 |
| O54 | [物理时零环算子](annulus.md)把任意有界环内插入保范数上界地送到完整径向空间，与真实磁迹点场一致 | [盘模图](../copy/ope.md)、O46、[物理球壳](../copy/fusion.md) |
| O55 | [每个局部保正制备都检出本荷底态](faithful.md)。平面磁点作用于带荷正底态，张成整荷或自逆荷的反演偶部。O53 的局部保色投影在每个容许荷上因此都给出底层 | O54、[类时平面生成](../operator/timelike.md)、[盘模与底层](../fixed/fusion.md) |
| O56 | [任意局部轴及原格振幅](axes.md)给 $\Lambda^\perp$ 实施相位的读法。任意有限批互离内片各读一根预定轴，或在一道固定外环之外只读三维全图的一种振幅 | O53、[条件符号](../../embedding/gram.md)、[小接线的退火比较](../entropy/tube.md) |
| O57 | [单色角环挑出的两孔荷支撑](hellinger.md)把固定荷的条件积概率下界从 $c u^{2d}$ 提至 $c u^{2d-\alpha}$，未通过该检验的部分上界为 $C u^{d+\beta}$，其中 $\alpha,\beta>0$ | O54–55、[三种环均值](../clock/palm.md)、[荷概率上下界](../pulse/weight.md)。逐场逐荷 |
| O58 | [固定一色的荷子群吸收全部内部反射差](reflection.md)。任意 $V\in\Lambda^\perp$ 由整面一色和任意第三小片的另一色可读，故对 $O(2)$ 不变，$\Gamma/\Lambda$ 上的内部作用平凡 | O53、[两孔等价参考](../clock/fence.md)、[冻结振幅的符号接线](../entropy/tube.md) |
| O59 | **[整面一色加任意小片的热态](margin.md)给 $\Lambda=\Gamma$。每个物理荷都可由保持预定实色的局部保正算子制备。所有正底态在整面单色上的密度由常数控制** | O53、O58、[单色删边的反向](../risk/wiring.md)、[单镜到整壁](../fixed/board.md)、[保正底层](../fixed/cone.md)。尚未排除非平凡荷 |
| O60 | [环统计区分荷](identify.md)。普通角全体均值相同当且仅当两荷相同或互为共轭，再添局部相位即可区分全部荷 | O54–55、[带相位的环均值](../clock/sense.md)、[单色应力](../clock/palm.md) |
| O61 | [最低非平凡荷的两个相对熵率](classify.md)恰等于底能 $d$，条件积权重 $q(S_\chi)=u^{d+o(1)}$。平稳带荷转移的典型共同角下，两侧相位的条件质量之和为 $1-O(u^\delta)$，各自均为 $u^{o(1)}$ | O57、O60、[完整共同环的熵率](../clock/rate.md)、[两孔荷权](../pulse/weight.md) |
| O62 | [带荷环读数的精确收缩](contraction.md)给任意有界联合相位表 $F$ 的整荷范数 $\le s^d\sup|F|$，最大相关按本荷谱隙衰减。整段的端点替换误差只依赖空白长度，并给相对两侧几何平均质量的对数似然上尾 | O54–55、O57、[带相位环](../clock/word.md)、[物理正锥及制备](../fixed/fusion.md) |
| O63 | [分离的半空间接触集](foot.md)。允许上下半空间原格事件各自碰时间零面，若接触集及量子切口互离，则整个配对只用两份事件的磁投影和各切口的物理压缩 | [真面预读后的分隔](../fixed/relay.md)、[Lipschitz 区域](../aperture/germ.md)、[同层乘法](../cofinal/multiply.md) |
| O64 | [量子切口上方有空直管时的逆绝对连续](corridor.md)。O63 中若原联合事件有正概率，则两孔重抽在该事件内的相位商对每个荷均有正质量。仅一侧事件时无需空直管 | O63、[两孔正重抽](../armmotion/product.md)、[切口一阶量](../twoleg/slit.md)。尚未处理一堵闭合整壳 |
| O65 | [任意强同轴正源](source.md)。只要全部正源的共同有界支撑避开两端上方竖管，按真空配分归一的两孔重抽相位商在每个已有荷上有一致正的质量下界 | O64、[正源混合压强](../risk/background.md)、[真实切口](../twoleg/slit.md)。先固定源送格距，再任意变动源 |
| O66 | [任意三维原格外测的正规泛函](compression.md)，允许贴面和重叠接触集，按局部算子范数由有界磁效果逼近。因此 O64 允许两管以外的任意三维原格联合事件 | O63–65、[条件核的逐行矩](../surplus/row.md)、[正隙磁分箱](../aperture/cube.md)。空管仍有固定正宽 |
| O67 | [锥形正源的直缝](slit.md)用一次球反演及局部磁化上界，把 O65 扩至无界锥 $\lvert t\rvert\le K\lvert z\rvert$ 内密度至多 $A\lvert z\rvert^{\Delta-3}$ 的同轴正源。每荷下界 $c_\chi e^{-C(1+A^2)}$ 不随缝宽及纵向截断变动 | O65、[物理圆反演](../fixed/inversion.md)、[任意角全对齐](../../ising-ii/annulus/twist.md) |
