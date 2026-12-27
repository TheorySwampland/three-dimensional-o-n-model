# 普通桥的停后时间与同号配偶

三维最近邻自由 XY 在 $\beta_\chi$。Ht1 至 Ht5 在零外场，Ht6 至 Ht8 及 Ht10、Ht11 允许非负纵场，Ht9 单独是有限零场图比较，Ht12、Ht13 讨论保留端响应的诱导图，Ht14 只用 W 讨论平板，Ht15 起转向不预设共形性的伸缩极限和角流。W 指[非零全格距磁极限](../normalization.md)，H 指[标准柱曲率界](../../os/vector/twist.md)。以下为研究推导，待复核。全格轴值用 $g_s=a_s^2=G_\infty(0,se_1)$ 和真二荷二点平方根 $b_s$。

| 编号 | 结论 | 依赖与范围 |
| --- | --- | --- |
| Ht1 | [单面相对高矩](plane.md)。两枚任意弱外端的单面时间，以 $s^2 b_s$ 归一后，所有固定阶 $p\ge1$ 的矩及两枚同号面窗均由一访控制 | W、[面窗到单点](../arm/plane.md)、[双窗合并](../fractal/diagonal.md)、[两条弱链](../../non-gaussianity/fourarm/pair.md) |
| Ht2 | [前缀损伤](history.md)。从弱外端至完整内窗的任何已读前缀，尺度 $s/K$ 上二点受损格块的期望数至多 $C_\epsilon K^{3-D_2+\epsilon}$，另有单面上的局部二荷及单行版 | Ht1、[全表损失](../row/loss.md)、[双弱端上矩](../wire/pair.md)及同图换序 |
| Ht3 | [停后返回](return.md)。在进入终端邻域前的任一到达步，给定高概率前缀，预定侧面上大多数点的停后一访至少为 $c b_s$。允许已越过该面 | Ht2、[好行传递](../amplitude/point.md)、[完整管换腿](../arm/onepanel.md)及[折线选取](../report/pipe.md) |
| Ht4 | [局部损失的阶乘矩](budget.md)。以扩大后的同一终端表控制所有余图的一级损失，$d$ 维网格上 $K^{-\theta}$ 加权的全级损失有全部指数矩，$d=2,3$，$\theta>d-2\Delta$ | Ht2 中的带标记换序、[上占据](../amplitude/occupation.md)、[时间中切开](../arm/pause.md)。另见[场压强损失排序](../aperture/factorial.md) |
| Ht5 | [变宽的管](tube.md)。Ht3 的停后条件均值在单面自然单位有截断后的全部逆矩，给任意概率分数 $u$ 的已读事件以 $c_\epsilon u^{1+\epsilon}$ 的成功质量 | Ht3、Ht4、二进分割。截断为 $e^{-s^\xi}$，某个固定 $\xi>0$ |
| Ht6 | [按距离选管](ray.md)。从一枚未受损的小盒，将同一余图的真实横向核送到固定外窗。按距离分档后，一条场路的障碍计数有任意指数矩，代价至多为尺度比的固定幂 | W、H、Ht5 的分割、[同一条路的阶乘界](../aperture/factorial.md)、[横向核下界](../amplitude/point.md) |
| Ht7 | [近端时间标记](mark.md)。保留 $k$ 条真实配偶，若场矩 $F_k$ 在权 $(Y/a_s)^k$ 下高于两邻阶，则换端路的总质量 $\mathcal B_{k+1}(1)\lesssim_{k,\epsilon} M^\epsilon Y^{-c(k+1)} X F_k$。$U$ 可为整片指定区域内的任意概率表 | Ht6、[近端单侧下尾](../interior/cone.md)、[同号配偶的一访](../aperture/visit.md)。$M$ 为一荷根费用上包络，$X$ 为弱端的零场平均响应，$s\ge C Y$ |
| Ht8 | [短时间路的小盒](quiet.md)。在整带时间的零原子部分，所有小盒的中性磁矩相对各自磁单位一并接近全格值 | W、H、[全表损失](../row/loss.md)、[保护后截断](../fractal/protect.md)、[双弱端高矩](../wire/pair.md)。先固定图列取时间极限律，随后缩盒 |
| Ht9 | [任意图的中位数传递](median.md)。在一座中介窗中，用两段同号团磁矩的中位数下界整段真实磁矩。允许另外两端任意弱 | [任意整数背景](../winding/quorum.md)、[同号团交换](../winding/template.md)、[中介窗内积](../multiplication/lower.md)。中介窗只需二点下界与行和上界 |
| Ht10 | [短时余图的多尺度磁矩](chain.md)。$s\ge K^{1+\xi}$、$A_0>3-D_2$，在整带时间低于 $K^{-A_0}$ 与某个内点两窗的 $j$ 荷矩低于 $K^{-p_j-\epsilon}$ 同时成立时，原概率为 $o(1)$ | Ht8、Ht9 及[伸缩场同号团主幂](../multiplication/lower.md)。内点可在路后选择，磁矩读撤场的真实余图，均以自然单位归一 |
| Ht11 | [到真实纵场的一条路](maximum.md)。用弱根的撤场体窗响应除以 $a_s$ 作单位，半径 $s/K$ 的小盒归一时间最大值的一阶矩至多 $C_\epsilon K^{-(3-D_2)+\epsilon}$，整带短时间部分的一阶矩至多 $C_\epsilon u^{1-\epsilon}$ | Ht8 至 Ht10、[保留真实到场路的一访](../wire/field.md)、[单镜到壳](../twoleg/shell.md)。先固定 $K,u$，再送 $s$ |
| Ht12 | [内部覆盖与预定分散表](content.md)。两端角曲率有正下界时，传递子图在分隔带上支撑任意低于二维指数的分散表。若正场检验失效，预定表给出的绝大部分质量仍可在下一次分区时避开 | H、[体积净流界](../smoothing/volume.md)。次段另用 W、[双端余图](../pruning/bilateral.md)、[有号源分区](../kelvin/bond.md) |
| Ht13 | [逐径首达](radial.md)。同一支持在每个指定层有任意 $\sigma<\lambda_2$ 的正分散指数，整带有 $1+\sigma$，可严格大于二。整带点数至少为 $cl/b_l$ | W、H、[实际触及](../winding/replace.md#实际触及)、[二荷预测](../crown.md)。[连通子弧](../interior/content.md#保有正曲率的诱导环)还可把整带额外的一次幂提高 |
| Ht14 | [反对称磁点对](fold.md)。两端相反半角转动后，镜点对正弦的响应是对折图上远端标记的非负访问量。原图最近邻响应等于角流密度除以耦合。H 等价于在某层前者对后者有 $s^2g_s$ 量级的放大 | W、[硬端时间上界](../column/clock.md)、[实际配对](../arm/pairing.md)、[平板曲率](../column/middle.md)。$s=\lfloor R/(T_R^*)^{1/3}\rfloor$ |
| Ht15 | [真实角流的全列极限](ward.md)。不假设共形性，得到角流与磁场联合相位源的唯一性、伸缩律及分离核，二点为 $C_J(\delta-2\widehat x\widehat x^t)/|x|^4$，$C_J>0$ | W、H、[单盒 (P)](../entropy/grid.md)、[横移网](../stress/shift.md)、[平面消去](../stress/onlycurrent.md)、[整壳高矩](../mirror/ordered.md) |
| Ht16 | [伸缩系数的全矩代表](coefficient.md)。条件预测的整个有限谱展开可在 $L^r\to L^p$ 算子范数中作，$1<p<r<\infty$。各系数在球面芽上有所有固定阶矩 | W、H、[离散伸缩展开](../separated/spectrum.md)。球面芽另用 (P) 和[开壳分隔](../entropy/domain.md) |
| Ht17 | [内部守恒极向量的重数](unique.md)。在内部行列式扇区，局部全矩代表成本低于某个严格大于二的幂且在磁窗外守恒的空间极向量，均为真角流的常数倍 | Ht15、Ht16、[奇词首项](../separated/spectrum.md)、[外窗延拓](../locality/exterior.md)。反对称磁对一般还未证分离守恒 |
| Ht18 | [指定小球内的模板](relocate.md)。支在 $B_{rh}(x+ha)$ 的固定有限磁表，以 $O(h^{-d}r^{-d-k})$ 的振幅恢复 $x$ 点的真角流与应力。球外条件预测及双热隙算子误差均为 $O(h^{k+1})$，对 $0<r\le1$ 一致 | Ht15、Ht16、[带迹应力](../separated/sensor-ward.md)、[板算子展开](../pairsector/slab.md) |
| Ht19 | [局域量子插入的一阶逼近](margin.md)。给定面圈真角，内片对远端全角的条件总变差随半径比趋零。$\mathcal K_{\rm loc}$ 中与磁空间正交的部分恰为整面平方质量的稀有尾 | W、U、[穿带已知真角的分隔](../transmission/notch.md)、[真面孔](../separated/aperture.md)、[压缩生成的空间](../modular/reset.md) |
| Ht20 | [两片条件振幅](product.md)。给定其余整面角，两个远片相对条件边缘积的密度平方根可用固定有限个有界张量逼近。若边缘积相对原律一致绝对连续，则 $\mathcal K_{\rm loc}=j\mathcal H$ | Ht19、[矩形包含](../modular/duality.md)。后一项反向检验未证 |
| Ht21 | [投影保持面片局域性](support.md)。有界面片、有限孔的补集及矩形环上，$P_{\rm f}$ 后可在略放大的原面上读取。半面真角的条件投影与 $P_{\rm mag}$ 对易，允许挖去半径正则的有限孔。固定真盒在给定长方体角后补远端的预测增益至多 $R^{-\Delta+\epsilon}$ | Ht19、[量子对易](../modular/duality.md)、[真端信息](../transmission/notch.md)、[双白环](../mask/buffer.md) |
| Ht22 | [贯入方孔的端缝](end.md)。方孔外的有界磁乘子可由四个互离矩形内的磁乘子在磁空间上作强星逼近，每个矩形在与指定小孔分开的半面内 | Ht21、[细缝](../cofinal/slit.md)、[联合角读数](../cofinal/piece.md)。未证明在物理空间上等于指定提升 |
| Ht23 | [同一半面内的欧氏读数](lift.md)。有界真空零读数支在固定空间半面内时，其欧氏板算子和伴随均消去整个 $\mathcal K_{\rm loc}$。共同标签的任意固定高度半壳因此实现相应热夹投影 | [原格谱锥](../../ward/flux/cone.md)、[真实量子块](../energy/band.md)。后项另用 [A14](../armmotion/hemisphere.md) 和 [A15](../armmotion/pinching.md) |
| Ht24 | [漏孔整面与正负两块](gap.md)。对漏掉任一固定开孔的时间零整面，联合读取其正负两侧各一只有正时间间隙的有界真盒，真空概率趋零的事件对两端局域物理态仍趋零。单侧时有强消失 | Ht23、[两孔条件乘积](../armmotion/product.md)、[任一小盒循环](../cofinal/generate.md)、[反向绝对连续](../entropy/reverse.md)。逐磁聚点适用，未覆盖触面竖壁 |
| Ht25 | [边带相位抵消](collar.md)。非平凡对角对称在任意正余量 $\eta$ 内的局部实现必弱趋零，与宽 $O(\eta)$ 边带的量子读数配对至多 $O(\sqrt{\eta\log(e/\eta)})$。精确收圈若有非零交织即排除该对称 | 伸缩不动的磁聚点、[紧对角群](../comparison/symmetry.md)、[局部实现](../screening/local.md)、[正伸缩群](../cofinal/dilate.md)、[平面量子最大相关](../../ising-ii/maximal.md)。未证明能取非零极限 |
| Ht26 | [同一荷群中的共同标签](label.md)。两只正距方孔的标签取遍同一离散群，编号差给出全局对角对称的特征标。伸缩不动时直边间隙 $s$ 处每个固定荷平移的平均 Hellinger 平方为 $O(s\log(e/s))$，$d$ 个独立荷给条件熵下界 $\frac d2\log(1/(s\log(e/s)))-C$ | [两孔表示](../armmotion/product.md)、[局部相位](../screening/local.md)、[本征支撑](../armmotion/boost.md)、Ht25。第一项逐聚点，未排除非平凡荷群 |
| Ht27 | [每胞一枚横色外连簇号](seed.md)。两位等变报告在同一真自旋耦合下距理想正弦核至多 $C\epsilon\lambda^3$，可作真实重块的入口，终点律仍能辨认双色场 | [穿越簇数尾](../risk/truncated.md)、[单轴开边](../risk/uncolored.md)、[逐聚点真盒分隔](../aperture/cube.md)。终点项另用[真实重块的局部条件](../relative/step.md)，尚未限制成整表只问一对 |
| Ht28 | [单轴加一对横色](axis.md)。若在全部纯第一色及加一对第二色的矩上相同的两份共形聚点不同，则中性偶与二荷的磁对共同初级谱在 $(d,j)$ 上 Zariski 稠密。扣去第一色径向投影后仍成立 | [径向有限带](../multiplication/uniform.md)、[奇层首项](../stress/fusion.md)、[原格同号四点](../exact.md)、[两荷比](../aperture/kernel.md)。未排除共同谱稠密 |
| Ht29 | [有限能带内的导数秩](jet.md)。Ht28 的两场若不同，扣去第一色径向投影的两磁腿在能量 $L$ 内各自到 $c L/\log^2L$ 阶的导数联合线性无关。共同初级谱至少有 $c L^2/\log^4 L$ 组不同的维数与自旋 | Ht28、[两端缓冲](../stress/radial.md#两个任意径向态的分离配对)、两份复半径的解析传递。未给四点系数加权的正比例 |
| Ht30 | [一侧光锥的共同谱质量](light.md)。Ht28 两场若不同，未读出磁对的平面谱有 $\int(\epsilon a)^{2m}(1-\epsilon)^{2a}w_0^{2b}\,d\mu_*\gtrsim1$，$m$ 任意固定正整数且 $w_0<1$ 足够近一 | Ht28、[平面正展开](../stress/contour.md)、[两端缓冲](../stress/radial.md)。含后裔，较小权仍可有对数增长 |
| Ht31 | [两盘分离极限](separate.md)。纯第一色真空投影的局部期望保持一对互离物理盘。把两盘移远，回到两份物理空间得与各自独立共形作用对易的正交投影 | [完整物理网共形群](../fixed/group.md)、[精确对偶](../cofinal/exact.md)、[真空分裂](../pulserow/annular.md)。物理 $h$ 层只有原两腿时，$Y\otimes Y$ 轨道上只能取零或一 |
| Ht32 | [两盘真空差的首项](first.md)。$R^{2h}(\omega_R-\omega_\otimes)$ 在完整物理张量上范数收敛，极限在自伴 $Z$ 上由 $C\|Zo\|$ 控制。若磁输入的第一色期望在乘积真空上与距离无关，则 Ht31 的投影在 $\mathcal Y\otimes\mathcal Y$ 上为一 | Ht31、[原格量子两片](../twoleg/matrix.md)、[物理首层](../screening/low.md)、[局部平移](../pairsector/translate.md) |
| Ht33 | [第一色与横色反射偶态](even.md)。在每个共形不动磁聚点，纯第一色词的径向闭包恰等于横色反射偶态。全部第一色矩加一对横色矩已辨认完整磁场 | Ht31–32、[磁输入的独立平均](../pairsector/translate.md)、[物理首层](../screening/low.md)、[实时间强局域性](../modular/local.md)。不假定物理空间等于磁空间 |
| Ht34 | [一位固定重块](one.md)。纯第一色的一位实际访问在共形片上辨认终点。每个有限径向能带上的局部字母柱像恰为横色反射偶部 | [固定通道](../relative/step.md)、[第一色重构](../screening/rebuild.md)、Ht33。只对有共同最低奇层隙的片作实际更新 |
| Ht35 | [第一色整环的障碍](blind.md)。即使给出环中全部第一色、横色无号开闭、内簇号和整环任意固定个二值答案，两个纯第一色端点给定环后的总变差缺陷仍可有常数下界。Ht34 的终点两端只读字母亦然 | Ht33、[球面芽](../multiplication/uniform.md)、[原格矩形预测](../aperture/cube.md)。未排除给每胞一枚外连簇号 |
| Ht36 | [单轴根条件比的长尾](root.md)。Ht34 终点若有连续根条件比，则第 $n$ 级变差至少 $c n^{-3}$。在 $n$ 到 $C n$ 中有一级有限条件比增量的 $L^{n^2}$ 范数至少 $c n^{-4}$ | Ht35、[单轴外图比较](../risk/wiring.md)、[全尺度柱曲率](../cofinal/bound.md)。不排除固定 $p$ 下的均值快速衰减 |
| Ht37 | [单色首根简单性](simple.md)。任意有限份不动场的同体积光滑窗上，首根共同简单开稠密，允许任意固定有限组根。可使[一阶检测](../comparison/centroid.md)取一枚简单首根 | [两条跨边](../../os/cluster.md)、[单态隙](../oddgain/simple.md)、[同号点裂](../kelvin/one.md)。未断言每扇窗都简单 |
| Ht38 | [单点次序](response.md)。两份不动场若在每扇共同简单单色窗下，首根对数响应在位置之间没有严格反序，则两场相同 | Ht37、[真应力](../oddgain/fixed.md)、[守恒初级](../oddgain/conserved.md)、[远腿恢复](../comparison/order.md)。二阶导数的对称性与自旋二短距项排除非线性次序变换 |
| Ht39 | [一次原格点交换](swap.md)。W 失败即有一张固定半数图、空位与占位的两个固定开球。两球间所有单点交换的首根对数比乘格点总数在两类任意长段上有相反的严格余量。可只测原首根上的正弦响应 | Ht38、[分离解析图](../../ward/flux/chart.md)、[长窗](../comparison/fixed.md)。仍须排除实际反复翻转 |
| Ht40 | [固定正窗中的频率](frequency.md)。同心环上调制有理无关的频率，磁化中每组正频率和的最早系数由离散球面演化给出。复参数 Laurent 常数项为原场的连通磁矩 | [球面芽](../multiplication/germ.md)、[每个有限带的普通矩](../oddgain/fixed.md)。只对每个固定次数延拓 |
| Ht41 | [一列点与一条线段的次序](ranking.md)。一份固定正窗下，若两不动场的第一色磁化在该两组位置之间没有严格反序，则两场相同。可去掉点列任意有限段 | Ht40、[镜面折叠](../comparison/source.md)、[第一色重构](../screening/rebuild.md)。线段不与源相交 |
| Ht42 | [固定半数图序列的判据](bias.md)。在一份确定的半数图序列上给同向实场，强度为该图磁和的零场标准差倒数。W 等价于各探针在一条固定短线段中的磁化名次比例收敛，或其任意长移动平均趋同 | Ht41、[分离解析图](../../ward/flux/chart.md)、[长窗](../comparison/fixed.md)。实际名次的稳定性未证 |
| Ht43 | [首根处的两个低能投影](residue.md)。同心环频率在简单首根处给两枚连通响应的比，解析次序变换由混合导数的对称性强迫线性。若聚集点响应非零，则同一扇窗的局部次序已经分离两场 | Ht40、[第一色重构](../screening/rebuild.md)、[四点近对](../comparison/order.md)。只用每个固定阶的亚纯延拓 |
| Ht44 | [一份半图序列的首根换位](sequence.md)。所有原格层预先固定一张半图。W 失败时有两个固定位置，在其最近格点一进一出，首根对数比乘格点总数在任意长段上出现固定正反余量 | Ht39、Ht43、[共同简单开集](../screening/cap.md)。不需另筛斜率，仍须排除实际反复翻转 |
| Ht45 | [磁化扣去零场卷积](smooth.md)。任意共同有界的第一色源下，扣去零场线性响应的磁化有一致三阶以上差分界。任意磁聚点仍成立 | [外表真预测](../aperture/kernel.md)、[两条跨边](../../os/cluster.md)。无 W |
| Ht46 | [名次读出磁维数的精度](precision.md)。在 Ht41 正窗加一片平界，同一条线段的一列名次对 $h$ 有每个 $1-\epsilon$ 的 Hölder 精度。每个给定误差只读有界个连续编号 | Ht45、[球面有限带](../multiplication/uniform.md)及同心环的算子范数。没有对所有高矩同时给出同一精度 |
| Ht47 | [静态正场的一枚轴点](static.md)。按零场二点和有理无关角预设一份原格正场，只读 $2^n e_1$ 的磁化。其指定频率上的长移动平均稳定等价于 W。读数可再缩到一次二值比较 | [实纵向响应](../../lee/response.md)、[单色重构](../screening/rebuild.md)、[长窗](../comparison/fixed.md)。不改场，未证实际均值稳定 |
| Ht48 | [相同小盒的交错和](contrast.md)。每盒仅施 $l^{-2}$ 正场，任意固定数目的同一几何试验作交错和，在共同一荷系数后给出原格点的连通矩，误差为尺度比的正幂 | [真盒首项](../aperture/kernel.md)、[混合压强](../risk/background.md)。共同系数有界且离零，未假定它收敛 |
| Ht49 | [不用零场标定的静态场](schedule.md)。用整数和二进有理坐标指定一份原格正场，读同一轴点序列的普通磁化。各阶交错和的有界比值不在长段反复翻转等价于 W | Ht48、[一枚点腿的正测度](../../lee/response.md)、[长窗](../comparison/fixed.md)。没有证明实际比值的稳定性 |
| Ht50 | [同一份正场的轴上相邻比值](minimal.md)。在 Ht47 中调整频率和测试窗，只用相邻轴点磁化比。W 等价于该序列的双向平移聚点只有一个极小集 | Ht47、[实纵向响应](../../lee/response.md)。输入仍用零场二点 |
| Ht51 | [多个正场盒的极限](pin.md)。在趋于同一伸缩不动场的任一原格列上，给若干互离立方体的第一色场在当地单位下趋于无穷，其外部磁化趋于该场的同向硬钉极限 | [正场壳](../screening/wall.md)、[真盒预测](../aperture/cube.md)。允许盒的物理舍入趋零 |
| Ht52 | [共同正场中的小盒差](ambient.md)。Ht48 允许外加共同远场，其误差也带所有小盒系数。在不动场中给出硬钉立方体的方向无关首项和硬钉交错和的连通矩系数 | Ht48、Ht51、[小接线](../smoothing/pin.md)。只对固定几何取格距极限 |
| Ht53 | [无标定正场的相邻比值](odometer.md)。原格只在指定盒中给 $2^{-2n}$ 正场。W 等价于相邻轴点磁化比平移聚点的唯一极小性。若 W 失败，则至少有连续统多份两两分离的二进加一系统 | Ht49、Ht51–52、[分层选择](../selection/level.md)。未证明实际有限段重现 |
| Ht54 | [两个探针的比值](quotient.md)。以近处探针除以远处探针，任一固定阶小盒交错和的主项仍为第一色连通矩。另给盒数可增大的一次项 | Ht52、[完整外部预测](../aperture/kernel.md)。两探针都离背景有隙 |
| Ht55 | [只读相邻比值出现过哪些值](range.md)。一份原格正场下，W 等价于各比值聚点附近的访问间隔有界。晚期长段的取值集合极限以包含为序，极小元与全部不动场一一对应 | Ht51–54、[长窗](../comparison/fixed.md)。不需要短段次序，未证明访问间隔有界 |
| Ht56 | [推进一面的线性代价](slide.md)。原格立方体的均匀正场或硬钉推进一面 $s$ 格，距离与边长 $R$ 同阶的任意远端真角律变化至多 $Cs/R$。Ht51 因此作用于任意磁聚点 | [两处正离改动](../twoleg/pillar.md)、两相反面的混合配分差。仅需全格原参考平移不变 |
| Ht57 | [几乎每步长的区间判据](interval.md)。保持施场尺度与轴点位置可比，轴向相邻磁化比的聚点集在 W 时上盒维数零，W 失败时对几乎处处步长含区间 | Ht55–56、时间采样及全部磁聚点的连通性 |
| Ht58 | [可数和区间二择](countable.md)。仅用指定整数和有理数给一份原格正场。相邻轴点磁化比的聚点集在 W 时可数且只在一聚集，W 失败时在一的两侧任意邻域含区间 | Ht52、Ht56、[第一色重构](../screening/rebuild.md)。未排除实际出现区间 |
| Ht59 | [球面磁窗的一侧热估计](pulse.md)。单位球磁迹 $X(f)$ 只留一侧热隙 $s$，有界窗的代价为 $O(s^{-h/3})$，同向非负非零窗不能降低此幂。给出临界倍数下指数乘子的双热夹范数极限 | 伸缩不动场、[球面分隔](../aperture/germ.md)、[体压强](../comparison/source.md)、[完整外部预测](../aperture/kernel.md) |
| Ht60 | [正场球柱的谱隙](tilt.md)。$D-tX(g)$ 的基态单一，第二色反号的偶和奇扇区的正谱隙均与 $t^{1/(3-h)}$ 可比，此量级各有至少 $ct^{2/(3-h)}$ 个态。另有磁均值密度的最优能量下界 | Ht59、[多重正场壳](../screening/wall.md)。谱隙用第一色 $0<b\le g\le B$，$t\ge1$ |
| Ht61 | [球柱基态的重叠](overlap.md)。同一严格正窗的两份基态重叠负对数与 $(t^\nu-u^\nu)^2$ 可比，$\nu=1/(3-h)$。基态投影在半径 $ct^{1-\nu}$ 内有一致有界解析延拓 | Ht60、[已有背景的混合压强](../risk/background.md)。两强度均不小于一 |

[完整窗的无零原子检验](../pruning/window.md)仍须控制整条普通桥在指定分隔带上的短时间。[按首次损失停止](../twoleg/clock.md)已有另一份候选证明。Ht5 控制的是给定前缀的均值，计入所有后来的返回。即使到达带的内侧才停，Ht3 仍成立，故不能直接逐层作为首次穿越的成功率相乘。

Ht7 在实际终点周围取随 $Y$ 逼近该端的时间标记，未把标记限定在与终点保持固定正距离的带中。其幂降对任意已给定的有限阶集可一致，尚未对所有阶给出统一增益。

Ht11 的右侧不含另一端纵场的响应。不能通过把该场取弱再除以场强，就得到[任意两枚弱端的相对最大值](../kelvin/budget-hit.md)。

Ht12 的分区须先给出概率表，再选保留端响应的子图。Ht13 给出的表依赖所选子图，尚未把二者合成对所有子图同时有效的一份测试。
