# 共用报告、单板配对与真面小孔

三维最近邻零场自由 XY 在 $\beta_\chi$。下列条件定理均为研究推导，待复核。W 是[非零全格距磁极限](../normalization.md)，H 是[标准柱曲率界](../../os/vector/twist.md)，U 是[有限自由环的固定剂量正场检验](../winding/replace.md)。W、U 给出 H。尚未无条件证明 W 或 U。

| 编号 | 结论 | 上游与范围 |
| --- | --- | --- |
| Ma1 | [奇磁镜奇读数](odd.md)对任意外端的幂为 $\Delta+1$，两端只需固定 $p>2$ 阶矩 | W、H 已足。[真场展开](../separated/spectrum.md)、[推开](../smoothing/visible.md)、[原格奇词](../atlas/odd.md) |
| Ma2 | [保护壳内补读](contact.md)对真磁词只付接触腿，有镜对称时为四次幂。整张真实平稳表的误差为 $O_F(N^{-1})$ | W、U、Ma1、[薄墙增量](../membrane/shell.md)、[噪声重抽](../gradient/latent.md) |
| Ma3 | [给定面网的交换](splice.md)以任意快降的拒绝率保留两份真实条件报告 | W、U、[薄墙分隔](../membrane/shell.md)。仍保留面网自身的得分 |
| Ma4 | [反复更换真墙](slow.md)可将第一轮配对移到 $I-K\le N^{-2+\xi}$ 的谱段 | W、U、Ma1–2、[真场开墙](../entropy/domain.md)。谱段内仍有多项式权 |
| Ma5 | [整张薄板的法向镜奇配对](plane.md)有 $\sqrt{h/N}$ | 反射与[整层 Markov 性](../../ising-ii/plane.md)。在 W、U 下应用于单板自身的得分 |
| Ma6 | [共同外框与双向条件增量](current.md)可去掉两端得分及源板附近的缝 | W、U、[相邻对分解](../membrane/plane.md)、[薄壁信息](../membrane/area.md)。余下交错一次差 |
| Ma7 | [整面一侧条件协方差](covariance.md)在 $O(R^2)$ 个磁窗乘积上的算子范数期望至多为 $C_\epsilon R^{3/4+\epsilon}$ | W、H、[亚高斯组合](../smoothing/weight.md)、[分片删边](../entropy/nearly.md)、[夹层内串联](../membrane/slab.md#在夹层内串联)的原格部分 |
| Ma8 | [真整面后的远报告增读](far.md)在一阶中至多为 $C_\epsilon R^{-9/8+\epsilon}$ | W、H、Ma7、[条件实指数](../separated/aperture.md)、[匹配单根高矩](../witten/lattice.md)。法向分离时可读全部真角，另用[谱锥](../../ward/flux/cone.md) |
| Ma9 | [移动公共外框](frame.md)后所有单板合计为 $o(N)$，第一轮只剩同一真面反对称核与跨缝的两侧预测相配 | W、U、Ma6 的探针与分解、Ma8。参数另选，先固定几何再取原格逼近。未把核解释为任意单面条件下的中心化读数 |
| Ma10 | [停后硬壳积分](prefix.md)在任意到达停时的局部前缀上只付尺度比的固定幂 | W、U、[多尺度访问阶乘矩](../aperture/factorial.md)、[好盒换端](../screening/growth.md)、[单根条件](../screening/single.md) |
| Ma11 | [首次穿面后的再访](return.md)使普通桥的全部穿面点挤在直径 $r$ 内的概率有严格幂降 | W、U、Ma10、[双端命中](../screening/layer.md)、[一访比较](../wire/root.md)、[单面高矩](../hitting/plane.md)、[删圈保护](../fractal/protect.md) |
| Ma12 | [面孔的严格面积增益](hole.md)给贴面磁窗的两侧条件协方差 $(r/N)^{2+\delta}$，单平面漏孔的磁词预测二阶误差为 $(r/N)^{1+\delta/2}$ | W、U、Ma10–11、[条件普通桥](../separated/aperture.md)。容许厚带内阶梯，双板错开版本使用幂间隙 |
| Ma13 | [面上命中的片数](scatter.md)除幂小例外至少为尺度比的正幂，Bernoulli 稀读真角或相应薄白片仍保留整面预测 | W、U、Ma11–12、[真实计划](../paths/height.md)。用于[有框的远离小片](../membrane/crown.md) |
| Ma14 | [触面集上的质量分布](tree.md)满足统一的正维幂界。嵌套选择并 $k$ 份可给任意指定的 $k^{-A}$ 回避率，保留概率依赖 $A$ | W、U、Ma13。沿自适应停时依次选择后代，不在给定稀有前缀后要求一致成功 |
| Ma15 | [一列随机薄集的磁场芽](cantor.md)对一侧磁词恢复整面预测，误差 $C_A k^{-A}$，选集局部上盒维数可固定为 $2-\theta(A)$ 以下 | W、U、Ma14、[多盒预测](../entropy/grid.md)及[开带分隔](../entropy/domain.md) |
| Ma16 | [薄集上的白报告尾](tail.md)在原律下实现整个磁场芽。整串得分至多 $C_{p,\epsilon} k^\epsilon$，平面法向尾得分为零 | W、U、[薄壁计算](../membrane/area.md)、[单档局部化](../gradient/uniform.md)。只在同一报告记录上跨律微分 |
| Ma17 | [可跨参数使用的芽代表](version.md)给出原分布空间上与共形换元相容的 Borel 子域。其完备化为整个芽，代表沿同一份场的局部共形流强连续 | W、U、Ma16。得分与[薄集的强收敛](../membrane/germ.md)中相同。只在原律下零测的差在邻近参数下小于任意指定幂 |
| Ma18 | [有限个双 Lipschitz 方形像](surface.md)可使用同一嵌套选择，普通桥的计划平均漏避率小于 $C_a k^{-a}$ | W、U、Ma11–14、[面时间高矩](../hitting/plane.md)。两端留固定间隙，稀化指数依赖 $a$ |
| Ma19 | [稀疏闭面的磁场芽](separator.md)使两端全部真磁记录的条件互信息小于 $C_a k^{-a}$，足够小的共形运动下界一致 | W、U、Ma18、[硬角旁的白表](../separated/raw-touch.md)、[多盒预测](../entropy/grid.md)及[正精度计划](../paths/height.md) |
| Ma20 | [移动稀疏截面上的四项得分差](junction.md)在运动参数上按分布配对小于 $C_a k^{-a}$。测试可读另一批不参加分隔的薄集，有限表恒等式只在真实样本上积分 | W、U、Ma16–19、[分离芽之并](../membrane/germ.md#嵌套分离与线性磁迹)。未给单个参数的强得分差 |
| Ma21 | [稀疏面旁的窄环](collar.md)在给定稀读芽后，与远端全部真记录的条件互信息至多为 $C_m k^{-m}+C b^{-C_0}h$。固定截面，间隙 $b$ 与环宽 $h$ 可按幂次缩小 | W、U、Ma19、[开环分隔](../entropy/domain.md)。星形且径向函数为正的 Lipschitz 函数 |
| Ma22 | [固定稀疏闭面的四项得分差](strong.md)在同一真场上有 $L^p$ 界 $C_{p,a}k^{-a}$，允许端集与面间隙按幂次缩小 | W、U、Ma16、Ma21、[薄壳的四项差](../membrane/shell.md)、[单档投影](../membrane/germ.md)。同一基点，无需沿运动参数作平均 |
| Ma23 | [多个完整闭面间的得分差](interaction.md)扣除各单面后有强 $L^p$ 极限，界为 $C_{p,\epsilon} b^{-\epsilon}$。中间面自身投到远域的项分开保留 | W、U、Ma16、Ma19、Ma21–22、[薄壁估计](../membrane/area.md)。面数固定，$b$ 为最小面距 |
| Ma24 | [任意有限张平面紧片的联合法向得分](patch.md)在全部联合芽上的 $L^p$ 范数至多 $C_{p,\epsilon}\sqrt n\,s^{-\epsilon}$。任意紧子片投影相容 | W、U、Ma21 的夹面方法、[两面法向变分](../membrane/form.md)、[整面反射](cantor.md#取交)。$n$ 为层数，$s$ 为最小层距 |
| Ma25 | [每对贴面磁窗的条件协方差](entry.md)在一阶中至多为 $C R^{-2}(1+\log R)^C$，允许给定整面后再选有界系数 | W、H、Ma7。连续整面另用 U。未给逐背景的统一算子界 |
| Ma26 | [双白环的真盒条件相关](buffer.md)给任意两枚局部读数 $R^{-q+\epsilon}$，均可使用共同的固定个真角长方体；加上真盖后对全部远端任意快降 | W、U、[有硬角的四倍环](../paths/height.md)、[匹配根矩](../witten/lattice.md)、[普通桥的条件比较](../separated/aperture.md)。按实际样本取平均 |
| Ma27 | [整面及外片上的镜奇投影](remote.md)允许中面无限，离开半径 $P$ 的真表在一阶中给严格超过一的距离幂 | W、U、Ma24–26、[中带和真角盖](../comparison/cap.md)。角投影前先对额外噪声积分 |
| Ma28 | [无限中面与两张紧片](middle.md)有投影相容的联合法向得分 $T$，$\|T\|_{1+\eta}\le C_\epsilon s^{-\epsilon}$。半径 $P$ 的有框报告得分向目标芽的投影误差至多 $C_\epsilon s^{1/2-\epsilon}P^{-\delta}$ | W、U、Ma24、Ma27、[薄壳四项差](../membrane/shell.md)。$\eta>0$ 可依赖 $\epsilon$，未给整面版本的二阶上界 |
| Ma29 | [两侧严格相加及单枚外腿](leg.md)给出中面变量 $U_s(A)$，对任意单侧磁词预测 $f$ 有 $E[fU_s(A)]=B_s(f,A)/s$。直径 $s$ 的单位质量窗给 $C s^{-\Delta}$ | W、U、Ma28、[整面极限](../membrane/limit.md)。$U_s$ 仍可读整面 |
| Ma30 | [单差的逐级夹层估计](octave.md)给有界密度窗 $\|U_s(A)\|_{1+\eta}\le C_\epsilon s^{1/2-\Delta-\epsilon}$，外来预测的单差为 $O_\epsilon(s^{3/2-\Delta-\epsilon})$ | W、U、Ma26–29、[三层分胞](../membrane/tile.md)、[单差](../comparison/single.md)、[两端奇部](../witten/gap.md)。尚差 $\Delta-1/2$ 的幂到一次 |
| Ma31 | [整面磁场芽乘子的有限传播](causal.md)使双热端的单磁迹配对 $\langle(1-P_s)A,fg\rangle$ 有一次展开 | W、U、Ma12、[谱锥](../../ward/flux/cone.md)、[分离芽之并](../membrane/germ.md)。小孔外测试可分别由四个横向半平面生成 |
| Ma32 | [单磁腿得分在整面上的投影](root.md)有 $1\le p<2$ 的矩界。半径 $r$ 的有界密度窗费用 $C_{p,\epsilon}r^{3-\Delta}(r/s)^\epsilon$ | W、U、Ma25–29。仅提高乘入磁腿再投影后的矩 |
| Ma33 | [单磁腿的孔外高阶近似](puncture.md)给任意有限个热预测的乘积 $F$ 以 $b_s(F,A)=s\ell(F,A)+O(s^\gamma)$，可取 $1<\gamma<\min(2,2-\Delta+\kappa)$ | W、U、Ma28–32、[空球单根](../gradient/regular.md)。尚未消去一次系数 |
| Ma34 | [多层得分向量](vector.md)有 $1<p<2$ 阶矩，$r_F$ 费用至多为各层最小间隙的任意小反幂 | W、U、Ma25–29、Ma32、[正侧词向量](../membrane/vector.md)。固定模板 $q_f$ 有相同矩阶 |
| Ma35 | [共同平移外框](average.md)给 $1<b<2$ 的 $\|k_s(f)\|_b\le C_\epsilon s^{1/2-\epsilon}$，$r_F,q_f$ 有低于半阶的时间正则 | W、U、Ma7、Ma34、[临时真盖](../comparison/cap.md)、[端点扩框](../membrane/endpoint.md)。须在整批求和之前保持同一得分 |
| Ma36 | [局部任意磁读数的阵列](array.md)有 Ma7 的协方差界，并将 $\|U_s(A)\|_b\le C_\epsilon s^{1/2-\Delta-\epsilon}$ 扩至 $1<b<2$ | W、U、Ma7、Ma26、Ma30、Ma35、[偶部的两端估计](../witten/gap.md)。未对每个原格任意真角函数使用极限行和 |
| Ma37 | [只在开孔平面一侧的半壳](hemisphere.md)分隔上侧远端与中心孔，条件互信息随精度任意快降 | W、U、Ma12 的薄带长走、[穿带回避](../transmission/plate.md)、[固定精度](../transmission/notch.md)、[多段分隔](../transmission/ramp.md)。已知孔外真角，可在其上加厚 |
| Ma38 | [给定孔外平面的两个无界远端](exterior.md)有条件互信息及平均绝对条件协方差 $O(r^{2+\delta})$，任意整面热预测有严格优于一次的孔模 | W、U、Ma12、Ma26、Ma37、[加厚域预测](../aperture/germ.md)。仅给四份记录时再用[面角投影](../fixed/footprint.md)。不含两侧联合测试的总变差 |
| Ma39 | [切向积分后的负时间阶](order.md)严格小于半阶。整面热端及整个带外的条件代表均可取 $b>4/3$ 阶矩 | W、U、Ma32、Ma36、[孔外光滑核](../twoleg/exterior.md)、[三维外域点值](../membrane/outside.md)。未给二阶向量的同一负幂 |
| Ma40 | [法向时间积分](volume.md)使单腿商强收敛到带内可读的原场变量 | W、U、Ma39、另取 $\Delta<2m/(1+2m)$，$m>1$ 是 Ma39 的固定孔模指数。包括 $\Delta\le2/3$，未证切向局域性 |
| Ma41 | [面片转角与平移模](rotation.md)由中分镜的反射 Cauchy 将有限面片的转动差压到同量级的法向平移差 | 欧氏不变、反射正性及[整面镜反恒等](../fixed/sheet.md)。低于二阶时也可用局部近似 |
| Ma42 | [外域点值随法向及中心](axis.md)在共同球外的全部有界测试上有正幂连续性 | W、U、Ma34–35、Ma38、Ma41、[点窗极限](../twoleg/exterior.md)与[外域代表](../membrane/outside.md)。未给方向导数 |
| Ma43 | [保留整面系数的逐盒预测](direction.md)在原格给近端总变差的二阶界 $R^{-1+\epsilon}$，及两盒平均绝对条件协方差 $R^{-2+\epsilon}$ | W、U、Ma7、Ma26、[条件秩](../twoleg/segment.md)和[偶部尺度](../witten/gap.md)。两端均可使用整张中面 |
| Ma44 | [消偶矩的单腿组合](packet.md)在热距离 $s^\lambda$ 时有一阶范数正幂，任取 $\lambda<2-2\Delta$ | W、U、Ma28–29、[共用外端增量](../twoleg/frame.md)、[薄盒两向预测](../twoleg/sliver.md)、[去首项的奇部界](../witten/gap.md)。消矩阶数依赖目标指数 |
| Ma45 | [恢复原时间积分](integral.md)在某个 $p>1$ 强收敛，去掉 Ma40 的磁维数附加限制 | W、U、Ma36、Ma39–40、Ma44。尚未得切向局部可测性 |
| Ma46 | [自由环的共同二值事件](wire.md)若在内外两层均可旋转不变地读出，可送到六根独立正侧壁直筒，两个对角块的质量保有正下界 | 无 W。[小接线](../smoothing/pin.md)、[低维公号](../density/line.md)、[双号转移](../density/balance.md)、[六臂](../screen/crossbox.md)、[正背景](../risk/background.md) |
| Ma47 | [正侧壁的热回返](pillar.md)把 Ma46 的异常压到单个正能级上的近非负单位向量，对自由端的归一投影至少为一 | 无 W。Ma46、[自由侧壁热对角](../operator/return.md)、[稀有低能](../relative/rare.md)。未排除这样的能级 |
| Ma48 | [近非负能级的角动量系数](fourier.md)在二阶中由首向量控制，给整数链上一份有界近本征函数 | 无 W。Ma47 的正侧壁或相同估计下的自由侧壁，角动量表取整层 |
| Ma49 | [共同事件对一族正壁小室同时正交](bridge.md)。一个中央层事件 $D_R$ 保有自由端柱正质量，但对每种改动的 $T^{m-b}V\Omega$ 一致二阶消失 | 无 W。Ma46–47、[分离改动](../twoleg/pillar.md)。容许各侧长度独立取值 |
| Ma50 | [偏心六臂与两个副本](twin.md)将两道切口下的正质量送到同一面对角半空间内的六片删键 | 无 W。Ma46–49、[镜像柱的检验](../twoleg/rectangle.md#镜像柱的检验)、[静止正盖](../pulserow/roof.md)。内洞背景下的六片比较未得 |
| Ma51 | [逐盒选择远处改动的顺序](slit.md)在覆盖维数 $d<2\gamma$ 时给远端概率固定正幂的双向变化界。窄缝的加性项为 $(r/R)^{4\gamma-1}$ | 无 W。[双记录](../risk/affinity.md)、[同图四臂](../density/forest.md)。每步重算当前图全部候选 |
| Ma52 | [扫动缝沿时的共同密度](scan.md)可对真角型先选缝的位置，短段长度比例 $v$，固定长度任意中心的加性误差为 $O(v^{4\gamma-2})$ | Ma51。控制密度最大值，未处理带反馈的重采样 |
| Ma53 | [球面共同记录删去任一极帽](cap.md)。内盘与赤道带合读、又由球面读出的共同量，分别属于删去北帽和删去南帽后的两份球面芽 | 伸缩不动磁聚点，见[赤道带](../twoleg/belt.md)。两次删除尚未同时实现 |
| Ma54 | [偏心六片平移至正角](quadrant.md)，检验 Ma50 的支撑、面对角空隙、切内盒时的边界端点和分母 | 条件式。尚需在固定远处正角内恢复横跨镜面的联合测试 |
| Ma55 | [先固定新壳与镜面的交线](notch.md)，从内部旋转不变的异常测试取到避开两交点或四组交线的新壳测试，保留两图均值和原镜面对称 | 无 W。Ma46、[分离改动](../twoleg/pillar.md)。第二次镜面条件化时仍要处理第一次镜面的读数 |
| Ma56 | [腰部非负切口](waist.md)从任一磁聚点的额外物理荷取到有限正侧壁下的稀有非负收缩，撤去内洞及联合壁测试 | Ma55、[单壁](../twoleg/space.md)、[保正实现](../fixed/bright.md)。只剩一只远处删盒，时间方向同内筒轴 |
| Ma57 | [再钉无限高远墙](outer.md)，在有限横截面的双筒中保留同一个异常切口及远盒几何 | Ma56、[小接线](../smoothing/pin.md)。有界原壁读数上先保正质量，最后撤掉内洞 |
| Ma58 | [整正底与向内折口](ledge.md)，正柱真空稀有读数在可变长方体外室及任意一侧端图下仍趋零 | [正室延长](../twoleg/rectangle.md)、Ma57。另一侧须有一张完整正底，截断时仍有加性误差 |
| Ma59 | [横向压退下室](piston.md)，把正盖异常转换成切面下侧从自由改成固定强度正场的一次比较，撤去全部体积盖 | [有限正盖](../twoleg/aperture.md)、[横带](../twoleg/pass.md)、Ma58。下端补场的反向比较待证 |
| Ma60 | [下室的独立内切口](crack.md)，比端面更长的横裂和末端薄层将上沿补场换成严格内改动，再用板内解析送到两侧任意开区 | Ma59、[薄层](../smoothing/strip.md)、[板内谱锥](../pulserow/roof.md)。仍须处理未补场的另一面边界 |
| Ma61 | [续场与任意固定开窗](window.md)，整面续场时下侧全部紧删弱都不激活，开任意固定窄带后同一只下侧盒恢复正下界 | Ma59、[齐次下室](../twoleg/ray.md)、[远盒分片](../density/band.md)。下界依赖窗口 |
| Ma62 | [任意小贯板方柱](rod.md)，把开窗后的激活改成任一侧任意固定小横截面的方柱穿壁删键 | Ma61、[混合侧壁](../density/mixed.md)。柱仍贯穿整个板宽 |

Ma9 的[交错配对 (7)](frame.md#同一个反对称核)仍须给出 $o(N)$。Ma12 能压低两侧同时经过一个孔的条件协方差。将它用于[阶梯推进 (5)](../membrane/front.md#条件预测的交错一次差)时，还要处理得分增量乘一侧条件变化的项。单凭一侧增益，尚未证明第一轮的有号求和消失。
