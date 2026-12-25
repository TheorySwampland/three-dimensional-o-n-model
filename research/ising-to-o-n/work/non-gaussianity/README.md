# 从 Ising I 到球面自旋的非高斯性

[研究问题](../../ENTRY.md) · [全局进展](../../output/status.md) · [Ising I 原证明入口](../../input/README.md) · [此前的迁移分析](../ising-i/transfer.md) · [一般有限分量的接续与未证步骤](HANDOFF.md)

## 当前结论

**XY 的存在性已通过 Lean 验收。** [正式定理](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/3d4a9c060eb9c0616d7eec50ee7ea73653be00c3/ONModel3D/QuantumFieldTheory/SpinField/NonGaussian/Result.lean#L17)在自由磁化率阈值 $\beta_\chi$ 给出一条共同的方差归一子列，极限非高斯，Wightman 重构有非零二点及非零截断四点，并有严格的四窗亏损。[形式化路线](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/3d4a9c060eb9c0616d7eec50ee7ea73653be00c3/research/xy-non-gaussian/work/ROUTE.md)在磁链部分使用稳定性、局部时间与反射正性，与[本目录原推导](growth/README.md)有别。这里不主张每一条子列均非高斯、极限唯一或共形。

**一般分量的端点。** 以下固定有限 $N\ge3$ 的二荷纪录与普通桥主要在[偶周期磁化率阈值](../continuity/endpoint.md) $\beta_*$ 的平移不变态上使用。[磁化长度分类](../continuity/sphere.md)给 $\beta_*\le\beta_{\rm ord}$，两个端点的选态及不可和性可分别使用。将某项推导推广到 $\beta_{\rm ord}$ 时还需核对该项的其它临界输入。XY 有 $\beta_*=\beta_\chi$，不能据此识别一般分量的阈值。

**三、四分量在快速增长纪录上的常数下界。** 取 $\beta_*$ 的上述选态，先送热力学极限。对某个充分小的固定 $\eta>0$，在 $b_l\le C_0 b_R(R/l)^{1+\eta}$、$1\le l\le R$ 的二进半径上，任意固定非负非零光滑紧支体积磁窗 $M_R$ 都满足
$$
     \liminf_R\left(1-\frac{\mathbb E M_R^4}
                                     {3(\mathbb E M_R^2)^2}\right)>0 .
$$
这里 $M_R$ 取一个实分量，$b_R^2=\langle z_0^2\bar z_{R e_1}^2\rangle$。详见[逐层观测的证明及直接依赖](positive/finish.md)。这是研究推导，尚待复核。只沿满足前述条件的半径谈下极限，尚未证明有无穷多这样的半径。该证明用两块振幅的格条件，目前不含 $N\ge5$。还有[在每处真正激活时使用伴随估计的短证](positive/active.md)，同一份长段即已足够。只用[确定剂量和末端比较](slow/leaner.md)时，向更高分量推广要补充零场矩、粗格交叠和终时条件协方差三个输入。其中线性矩可用[任意分量的薄层界](slow/axisbound.md)，终时条件还可[直接读磁窗平方](skew/terminal.md)。[旁色重数](skew/basin.md)或[强纵场](skew/longfield.md)能恢复部分后验符号，但还须处理剩余预测项。另有[模拟一份确定剂量](positive/replay.md)对各阶矩的控制。[保持同一实锥的报告](skew/rigid.md)若各横轴一次矩为零，就保留同窗向量的整个转动对称性。[实锥下的混合阶估计](skew/mixed.md)允许测试全部轴。[保护一枚有号二点](skew/signed.md)也能约束其整行。

**三、四分量的普通磁二点有严格的幂次增益。** 结合上述常数下界、普通磁振幅的递减性和跨距比较，不须假定存在无穷多处快纪录，已有某个 $\epsilon>0$ 使 [ $g_R\lesssim R^{-1-\epsilon}$、$X_R\lesssim R^{2-\epsilon}$ ](summable/strict.md)。因此这两种分量数下，即使不预设 W，实际时间 $m_R=R^3b_R$ 和普通盒和 $X_R$ 的上增长指数都严格小于二。证明仍是研究推导，尚待复核。

[辅助观测的速率分配](positive/pilot.md)只需粗格协方差的算子范数。[等厚区域的增量界](positive/stripe.md)还未接上全部逆速率要求。任意分量下有[旋转和凸筛选](slow/trim.md)，[只给过去带噪读数](slow/compressed.md)即可检验，过去也是分层粗格时成立。另有[无色圈的生灭变分式](reconnect/birth.md)研究能量方差，逐态正性有障碍。[四轴角荷](slow/harmonic.md)给逐阶公式，[两副本欧拉回路](slow/euler.md)说明单回路可能反号。另有[全轴混合四阶的两侧界](skew/triple.md)、[保两项条件均值的投影](skew/lock.md)、[立方体极点](skew/cube.md)和[可选择的边报告](skew/edgecost.md)，尚缺有正下界的有效观测。

这一条有直接的有限图用途。对三、四分量，若 $Q_L$ 内连同相接键都是原格点作用，外面任意零场铁磁图，利用[同一八分体中的一访下界](larger/octant.md)和[正边界的磁化估计](larger/bulk.md)，在 $Q_{L/2}$ 内任一边长 $s\le L^\delta$ 的宽纪录格胞上，对任意弱端到该胞的真实桥都有常数级占时概率。还有[相邻格胞响应互比](larger/harnack.md)，不需对旧筛选的概率另付代价。这里 $\delta>0$ 很小，尚未取得逐层重用所需的固定半径比。若固定同一张余图及分面，还有[多胞共用一份终窗的一访下界](larger/counter.md)，不需要二荷平方在近点可积。一侧未动且可排除多项式小的例外时，由[分离荷表的整组平移](larger/translate.md)可将[任意弱腿的指定格胞试验](larger/side.md)推至任意 $s\le L/R^a$，$a>0$ 固定，$R$ 是计算筛选费用的尺度。八分体构造也见[原有的落点估计](positive/landing.md)。

**普通二点在红外单位下消失。** 三维最近邻、零场、任意固定有限 $N\ge3$，取上述 $\beta_*$ 的选态，先取热力学极限。令 $z=s^1+\mathrm i s^2$，$g_R=\langle z_0\bar z_{R e_1}\rangle$。新得到 [ $Rg_R\to0$ ](summable/vanish.md)。因此 $R^{-5/2}$ 归一的磁窗趋零。此为研究推导，尚待复核。**按自身方差归一后的非高斯性仍待证明**，还须排除 $Rg_R$ 下降时的高斯极限，特别是下降慢到所有固定倍率上都看不出的情形。

**高斯反设的固定概率检验。** 任意固定有限 $N\ge3$，取 $\beta_*$ 选态。假设所有磁标度极限为高斯，在可积二荷纪录出现牛顿核时，从任意远的宽纪录外端接入内窗的真实普通桥，在内尺度看到[完整的布朗占用](summable/outer.md)，没有零时间成分。新输入是[格点小实剂量](radiallaw/charge.md)、[分离的多层](radiallaw/shell.md)及[一枚远腿的交换](plateau/relay.md)。仍需在高斯反设下导出矛盾。

反证的关键是把[两端二荷的传递](summable/triangle.md)和[三荷、四荷的逐阶比较](summable/duration.md)合起来。若 $Rg_R$ 不趋零，二荷每下降一个固定因子都要消耗一份通量。将次数控制到足够小后，[六枚对称真点](positive/orbit.md)和[多点保留](replica/strip.md)给出四荷响应在一批长区间上的下界，违反[四荷接触的可和性](summable/third.md)。下文中假定普通红外振幅有正下界的各结果均为这一反证中的条件结论或其它备选推导。

**二荷在红外单位下消失。** 任意固定有限 $N\ge3$，在 $\beta_*$ 的选态，令 $z=s^1+\mathrm i s^2$，$b_R^2=\langle z_0^2\bar z_{Re_1}^2\rangle$，则 [ $R b_R\to0$ ](summable/charge.md)。证明结合[磁四阶累积量的平方可和](summable/four.md)、[实场下的四荷接触界](summable/contact.md)和[同点高荷的正性](positive/mean.md)。不要求预设磁极限为高斯。该研究推导尚待复核。这一较早的结论也是上述反证的输入。

若 $\limsup Rg_R>0$，则所有大尺度均为任意 $1<\rho<3$ 的二荷纪录，[平滑一访比的对数相邻差](plateau/drift.md)平方可和。特别有 $R b_R=\exp\{-o(\sqrt{\log R})\}$，这时衰减只能很慢。

进一步，[带间隔的二进求和](summable/interval.md)把双腿传递的长区间费用压到区间内可和量乘二进步数的对数平方。若 $\limsup Rg_R>0$，[每次二荷折半的代价](summable/loss.md)给出 $-\log(R b_R)=o((\log\log R)^2)$。

**二荷在对数尺度上的下界。** 用[远处三腿的 Hilbert–Schmidt 估计](arrival/hilbert.md)和[跨过同一切口的通量差](summable/triangle.md)，同一长区间的费用只需乘一次对数。若 $\limsup Rg_R>0$，则 $-\log(R b_R)=o(\log\log R)$。更精确的折半次数限制用于[长区间的分割](summable/vanish.md#只在相近的振幅之间跨越)。

[递减磁振幅](arrival/radial.md)给出另一份可按当前振幅定标的预算。对 $2^jg_{2^j}$ 作固定几何平滑，得到一个与递减列 $M_j$ 可比的量。普通磁四阶亏损和 Laplace 误差均由该列的下降控制。用[整段的相对估计](arrival/relative.md)可把二荷传递的右侧换成 $C m\log(2+n+1/m)$，$m=1-M_b/M_a$，$n=b-a$，不要求 $M_a$ 有正下界。

在磁振幅匹配的可积牛顿档上，[零积分窗逐尺度的平方和](skew/bandpass.md)给二荷相对振幅损失的精确表达。

[普通二点的一次格点 Laplace](plateau/mono.md)绝对可和。紧环带上的牛顿近似误差至多为归一化单步下降量的常数倍，$\sum_j |a_{j+1}-a_j|<\infty$。

[逐级慢变时的速度](summable/logarithm.md)进一步给出，若 $2^j g_{2^j}$ 的相邻比趋一，则对某个 $\epsilon>0$ 有 $Rg_R\lesssim(\log\log R)^{-\epsilon}$。这只排除过慢的衰减，未排除一般的慢变。

[不要求逐级慢变](summable/tower.md)时同一方法给出 $Rg_R\lesssim\exp(-\epsilon\log^*R)$。这里 $\log^*$ 是反复取自然对数至不超过 $e$ 所需的步数。证明在磁振幅总下降很小的长区间内先恢复可积纪录，只对这段上的磁场用 Wick 分解。

[跨越缺少纪录的区间](reconnect/gap.md)只在两端控制普通磁核就能限制固定荷数响应的对数增长。若到第 $J$ 层为止缺少可积纪录的次数至多为 $C(1+\log(M_0/M_J))$，则仍有双对数幂上界。

[普通二点与一访矩阵的逐项积](reconnect/product.md)在 $N=2,3,4$ 半正定。因而三、四分量中，从宽二荷纪录到任一满足 $X_s\lesssim s^3g_s$ 的外层，都有 $b_s\gtrsim b_r(g_s/g_r)^2$，中间没有条件。

更高分量的[条件角图](radiallaw/affinity.md)有同一正性。由此可得含 Hellinger 亲和度四次幂的两尺度下界，仍需控制额外给出余色记录造成的损失。

对任意固定有限 $N\ge3$，将[一色团簇和两角的 Gram 比较](reconnect/cluster.md)合用，能将普通桥的一访传给同一条真实桥的两访。若内端有 $Y_r\lesssim r^3 b_r^2$、外端有 $X_s\lesssim s^3 g_s$，则有[跨距下界](arrival/distant.md) $b_s\gtrsim_\eta b_r(g_s/g_r)^{2+\eta}$，其中 $\eta>0$ 任意固定。无需中间半径的假设。[在同一距离档内保留两次访问](arrival/apart.md)后，内端可以改为任意 $\rho<2$ 的二荷纪录。即使平方不可积也能用这一跨距比较。另有[两个条件角图的联合上界](arrival/planes.md)，在 $N\ge4$ 时近对角一直可控到 $\rho<3$，远处多出两桥分别带标记的项。

在 W 和零余核的可积牛顿纪录上，[按磁色选取的 Ising 团簇](reconnect/sign.md)不能仅靠趋零的小块给出磁场。两根不同色上各有宏观块，其真正同点交量以正概率达到 $m_R$ 单位的正常数。同色的不同块在点分裂后则有平方和趋零的结论。

这个结论里[只在固定盒内连通](reconnect/local.md)仍能去掉磁场的小块。证明在全图块上翻转符号，固定 Wick 平方的两份磁场只能相差奇异测度，而盒内小块借助盒外绕路接起的部分有平方可积密度。

三分量下，第一轴的[开块磁核](skew/endpoint.md)与外面两轴的全部磁窗独立，协方差逐端点超调和。更一般地，三、四分量都有[按牛顿磁势比较整套条件偶矩](skew/order.md)的结论。对可比的两份振幅极限，[恢复的两块平方](plateau/order.md)以相反方向有序，在两者都变化的部分交换量相同。

更强地，在满足格条件的三、四分量里，可以把两块恢复函数换成[逐点梯度受限的单调函数](plateau/lipschitz.md)，它们的和**精确**等于原始线性振幅窗。证明以只消除负梯度的热流作调整。这给出了格点上的斜率上界，尚不足以推出两份梯度有共同的正质量。

若外内磁振幅比有正下界，[远端选中的磁团簇](reconnect/join.md)在内盒中也有正质量。另有[三荷中心的逐点比较](reconnect/three.md)和[留一条普通桥的短距增益](reconnect/third.md)，前一项无尘结论不依赖这些额外比较。

在先固定盒长取格距极限时，[两色磁窗的乘积](reconnect/box.md)也有只用整盒内真实自旋的准确预测。对两色各一根的平滑外磁窗，投影范数至多为盒长的常数倍。内部可以同时读盒内开边，给一枚交点附加局部标记。

这一估计还适于[各色各一枚外腿](reconnect/box.md#每色一枚的整组外窗)，每份固定光滑外窗都能换成小盒外的一枚径向壳窗。

以[普通桥的余图平方恢复](reconnect/spare.md)控制两种接法的差，在[两色交点选取](reconnect/joint.md)下，两根磁团簇在半径 $l$ 的内盒内同时有 $l^{5/2}$ 的质量尺度。证明先在平方误差中删去局部小块，让仍须经过它的接法绕出更大的盒。

因此在极限磁团簇的[自身典型点](reconnect/mass.md)有五半次质量尺度。在[两份同轴绝对值和开边有序](reconnect/merge.md)的耦合中，后来的每个团簇都是原先可数个团簇的测度和，不能由消失的小块另造一份。

三、四分量有[保持两块 Wick 平方和的振幅流](skew/flow.md)。另对任意固定有限 $N\ge3$，[磁旋转的开边过程](reconnect/rotation.md)使一色的角和开边只增，另一色的绝对值与开边只减。速度在各点按两套实际团簇的相交计，路径反向的密度由两个磁窗的条件二次矩之差给出。

在这个过程中，若 W 和可积牛顿纪录成立，[累计速度](reconnect/motion.md)给出两根实轴的 Wick 平方之间非零的正量交换，同时[二次能量](plateau/energy.md)必须满足 $\frac1n\sum_{j\le n}2^{-j}\mathbb E\int_K(\eta_{2^{-j}}*M)^2\to0$。这里 $M$ 是任何固定时间区间内交换的测度。

两套开边一起运动时，[累计测度的空间点](cascade/activation.md)几乎处处可读出唯一活动时刻，并且[局部维数恰为二](cascade/dimension.md)。取 $l_j=2^{-j}$，在任意 $n$ 个不同尺度上有[累计能量](cascade/clockenergy.md)的和 $\sum_j l_j\mathbb E\int_K(\eta_{l_j}*M)^2\lesssim\sqrt n\log^2(2+n)$。另有[小祖先合并矩](arrival/offspring.md)的发散和[只开一侧时的时间变差](skew/angular.md)。这里所说的维数没有给出临界能量的正下界。

另可[只观察第一轴的开边](positive/supply.md)，将另外两根轴一起作圆周条件平均。由[小质量的幂次下尾](positive/tiny.md)和[同一枚初始团簇的保留](positive/ancestor.md)，在任一固定小时间段内，较晚时刻的交换量及整段累计量都关于初态的交换量绝对连续。初态测试允许扩大磁窗。

这份绝对连续性还给出[间隔固定时间的交量](reconnect/persist.md)下界，按小盒平滑后为 $c/\sqrt l$，允许较早一端另用有底磁窗。

进一步有[瞬时与累计交量的不同量级](reconnect/clockmass.md)。在两端窗外的任一内盒中，时刻速度的平滑平方积分按时间平均后至少为 $c/l$，时间积分的平方乘 $\sqrt l$ 也趋于无穷。这里仍缺从单一时刻到固定时间区间所损失的幂次。

利用[两轴总平方的厚点](skew/thick.md)区分单臂与双臂，这一发散下界可多取一个正幂。另对[三色的混合交量](reconnect/threecolor.md)，两项共用一根通往外窗的磁臂，另外两根各用小盒尺度的端窗，则瞬时乘积的空间积分至少为 $c l^{-3/2}$。

把供给两种颜色的近窗一同移到[固定外磁窗](reconnect/threearm.md)，仍有 $c l^{-1/2}$ 的瞬时混合下界。可以只计两个交点在同一小盒的内部由共同颜色连通、且这枚团簇在外窗有正质量的情形。

对 $N\ge4$，[冻结一根被动实轴](reconnect/earlier.md)可把这个下界传到时间相差 $O(l^{1/3})$ 的两份交量。与初态读数相乘再作时间积分，仍有 $l^{-1/6}$ 的发散下界。

保留[一条不动磁腿](positive/passive.md)，可把这份下界移至相隔对数负幂的时刻。借助[静态短桥的逆平方势](reconnect/annular.md)，这要求[新增磁端](reconnect/filter.md)对终态的活动平方有正偏。另有[初始交量的厚点](positive/thick.md)及[第三色交量的增量偏置](skew/bias.md)。

[独立格点高斯场的对照](reconnect/comparison.md)表明，单向开边过程、局部磁块质量下尾、三色真交和短时间混合下界都能与完全高斯的磁窗共存。该对照中逐点总半径随机，不能把只依赖开边运动的界直接当成球面模型的反证。

[两次逐点变轴](reconnect/torque.md)在同一尺度上要求一项指定三桥读数严格为负。把分量任分成两组，由[同一条桥的正反向预测](plateau/split.md)可得两份受限的空间梯度能量，但同点预测差的占用加权平方和须至少有 $1/(R b_R)$ 的量级。这两项还缺反方向的控制。

由[第三轴平方的一次读数](arrival/torque.md)，光滑乘子的一次导数可从一列磁范数趋零的随机权中取出，而且三桥式中相减的两项都须发散。[迭代至任意阶](plateau/derivative.md)还能得到每个符号团簇上的相应公式及条件二点逆矩阵的能量发散。

[两区转角的混合响应](plateau/scorepair.md)在一次绝对矩下也发散。另有[整层转移的慢方向](arrival/layer.md)、[Ising 三次投影的逆核符号判据](cascade/precision.md)以及[条件符号图在扩散时间内冻结](cascade/glauber.md)。 [每个固定荷数](arrival/multipole.md)的两区响应都须有无界正负部，且能用各区一份有界单轴测试选出。[整层热浴](cascade/layerfreeze.md)也满足同样的冻结结论。

还可[只守恒一根轴的带噪平方和](arrival/conserve.md)。[停在磁窗自相关减半处的梯度](arrival/weightedflow.md)必须集中在小概率事件上。[扩充状态后的可逆链](cascade/liftchain.md)保留了条件符号核及其高次导数限制。另有[按未用边耗尽的逐点转角](plateau/exhaust.md)和[其终点的普通磁窗比较](plateau/ending.md)，以及[实指数扭转产生的负方向](replica/twist.md)。

在此可逆链中，[两端环境的磁窗](cascade/mehler.md)对绝对值有均匀混合的 Mehler 公式。[细尺度环境的二端相关](cascade/localdata.md)有一项来自同一绝对值表的正下界。[磁极点的环境](cascade/instant.md)对主磁窗则瞬时混匀。[只放大一轴](cascade/onepole.md)时只需在最大块读另一轴，加[确定性大场](cascade/ghost.md)可将恢复的均方误差压至场强的逆四次。 [冻结一个磁二点的逐点读数](cascade/tangentline.md)可把每点的自由方向减到一条直线，[只留一根轴](cascade/oneaxis.md)时三分量也可用。[中心真腿的振幅误差](cascade/contacterror.md)限制了按平滑磁平方直接代换的做法。[在振幅上作复转角](plateau/hopf.md)得到一项同解积分判据，[临界完全图](plateau/curie.md)排除了任意图上的相应点态判据。

在原图上也可直接取[旋转分部的核](cascade/metric.md)作加权 Poincaré 检验。若 W 且有可积牛顿纪录，则用 $k$ 个尺度的局部二次型，能在保持非零极限方差时让[梯度代价](cascade/arc.md)降至 $O(1/k)$。这份方差在无色圈表上由同圈项承担。对[树图](cascade/forest.md)已有独立于树大小的二次型方差界。一般图只须在单一小尺度 $s$ 上投掉全部线性项后，用两对二点的迹乘 $o(1/s)$ 控制余项，尚未得到。

[打开普通桥后的直线报告](cascade/depletion.md)保持大尺度资料，使用[单轴的同窗拼接](cascade/slot.md)，仍可保留已有的全部实际路径。[每根横轴的平方](cascade/share.md)在经过处有同一份平均扣量。

[把每点剩下的方向接成同一根铁磁轴](arrival/saturate.md)在有限图上保持一个指定读数的后验均值。用一对点的观测将未读标量的边强推到原值，换号后全部铁磁，另有实场和非正二次项。[磁极点的共同必要条件](arrival/remaining.md)把任意固定有限 $N\ge3$ 的可积二荷分支归到两根空轴及一根带场实轴。同一窗中同号二次项的系数为一，径向系数为 $1-2/N$。还须排除这两个系数共存。

允许[仿射因子](cascade/affine.md)后，[不可再分解的后验](cascade/extreme.md)只须额外保留整数次端点幂。此时每个未定标量与保留量的协方差严格为正，还控制其平方的响应。[一根空轴时的例子](larger/signed.md)说明不加条件的平方系数本身不足以推出矛盾。带正负标量场的[树](larger/tree.md)甚至能以[同一类弱叶](larger/leaf.md)同时实现两根以上空轴所要求的两个系数。中心度数发散。

[切口转色的微分](plateau/pivot.md)在极限中给出沿布朗桥的微积分公式。把[两种转角作括号](plateau/bracket.md)，两份切口之间还有保持全部符号、逐点单向转移平方振幅的运动。用大场的[外点演化](cascade/convexflow.md)，一块首次接入的时刻可以从最终接入子集和初始块表读出。

[给定 FK 图的有序翻号](plateau/permutation.md)把普通布朗桥占用写成同一团簇两段的交量。[不同截点](arrival/root.md)共用根附近的放大极限。在截点处仅看[一根斜轴的平方](plateau/oblique.md)就能区分中间态和原态，轴角满足文中的额外条件。[根附近的两份磁测度](arrival/germ.md)仍给出同一布朗占用，[交换两端](arrival/reciprocal.md)在极限不改变中间态及两段磁测度的律。

[在中间态按原耦合开边](arrival/attachment.md)可夹在削弱表与原有的同块条件表之间，其[平方和](arrival/physical.md)只取得相应的一段时间。[局部重抽](arrival/discount.md)给出严格比例，[耗尽步列的时间](arrival/exposure.md)和[单块分散](arrival/row.md)将其提升为[逐样本限制](arrival/strict.md)。磁极点上[每个符号至多有一枚大块](plateau/seed.md)。在共同底层放回[多枚长圈](arrival/union.md)，各自吸收的块可以按并集耦合。按磁质量计，[接入的段数](arrival/segment.md)的生成函数为 $1-\sqrt{1-z}$。

磁极点切开以后，[单段投影](arrival/first.md)给出真实布朗占用，[两段投影](arrival/second.md)给出相交局部时。后者还有[异色版本](plateau/walsh.md)和[单段附近的排除](plateau/solo.md)。[不交分色仍留下的自由度](plateau/blind.md)说明还需用到底表，[给定其它轴后的接入](plateau/raise.md)有同时单调性。共同使用一条普通桥作两色接入时，[真实同点交量](plateau/echo.md)在[轨迹的每个邻域](plateau/revisit.md)都无穷，三分量可直接用一桥原图，其余在多探针余图上使用。

[按交量抽取的秩跨度](skew/rank.md)严格超过平方根尺度。利用[布朗割点与格盒重访](skew/arc.md)，[截点随秩几乎处处本质连续](skew/range.md)。[活跃区间](skew/span.md)把同一位置的占用限制到唯一的一段秩，且[其间不变的交量](skew/interval.md)正是两份占用的共同部分。在[削弱块的各类符号](skew/sheet.md)下，两枚秩均落在活跃区间端点。

[截点磁场限制到布朗占用](skew/restriction.md)只用接触步列的削弱块，[这些块的交量](skew/interior.md)还有正比例下界。切开的每段，[恰好接它一段的块](skew/single.md)承担该段的平方交量。[单段](skew/marginal.md)与[两段](skew/pair.md)的磁质量可以在随段数缩小的空间窗上读出。

在三分量原图的磁块极限中，[给定若干块后的高斯混合](arrival/mixture.md)有[逐点的吸收上界](arrival/taboo.md)。[再给出未接入的桥](skew/probe.md)，得到确定的条件高斯协方差和[相应预解式的上界](skew/killed.md)。[所有真实轴同时保留](skew/nest.md)允许在任意固定有限 $N$ 的删桥平均极限上使用。三分量还有[保留旧接入标记后的布朗实验](plateau/witness.md)。在[隐去越来越多条普通桥](arrival/blind.md)时，可以给出其余所有轴的实际格点坐标。

原图上的[磁块支撑](skew/support.md)和[普通桥的接入](plateau/locality.md)可用布朗命中来检验。[删桥后的支撑](plateau/rooted.md)和[新桥每段的本地磁质量](skew/local.md)给出[支撑外的精确狄利克雷核](skew/exterior.md)，适用于任意固定有限 $N\ge3$ 的全空间删桥平均极限，以及三分量的原图单轴。匿名桥还允许识别[端点经验测度的条件中心及涨落](arrival/cloud.md)。[每个支撑点的球质量](skew/dimension.md)给出维数 $5/2$，[闭支撑唯一确定块上的测度](skew/shape.md)。[公布所有接入选中块的桥](arrival/censor.md)后，无须再对桥数取平均。对[扣量前后的稀疏符号](cascade/signentropy.md)，需有[熵与磁平方的发散协方差](cascade/entropycharge.md)。[沿连通小盒读稀疏符号](cascade/scan.md)后，双向熵下界对抽签参数为线性。给定[若干真空圈](skew/soup.md)后的余表仍有[支撑外的布朗圈汤](skew/loop.md)；[同块两端的取样](arrival/graft.md)等价于用一条独立布朗桥合并撞到的磁块。[高斯符号观测](cascade/gaussian.md)也有同样的检验。只给一根轴的绝对值，[体积比例趋零的选区](cascade/mask.md)仍承载其余轴的磁场。

在相同的圈表耦合中，[块内圈的补偿占用](skew/inside.md)由块支撑确定。结合 Cai–Ding 定理，得到各处都要[额外合并无穷多个直接相交簇](skew/glue.md)。这种合并同样出现在度量图高斯场，尚未排除。给定[有限批布朗桥](arrival/fusion.md)，两条轨迹若相交，已会有一枚原磁块同时碰到两者。另有[沿已知桥的稀疏符号检验](plateau/signal.md)，该检验在放回桥时保留桥上的强制开边。[局部磁量下界](arrival/extent.md)同时适用于所有穿出相应尺度的块。对底表，两分离球半径 $r,s$、距离 $d$ 时，[有块连接的概率](arrival/reach.md)为 $\sqrt{rs}/d$ 的量级，还有相应的多块上界。对所有固定有限 $N\ge3$，[原图的两球连接与单臂概率](arrival/halo.md)也有相同阶数，单臂从 $r$ 到 $R$ 的概率为 $\sqrt{r/R}$ 的量级。另有[给定振幅后的磁核矩下界](arrival/hardy.md)。

同一牛顿前提下，保留上表振幅但把符号[独立重抽](plateau/listen.md)，仍可用 $o(1/g_R)$ 个符号[几乎无误地检出扣量](arrival/audible.md)。只给[粗起点](plateau/origin.md)也足够，用[斜向符号](plateau/needle.md)还能估出被偏置的无向实轴。[固定两枚真格点作端点](arrival/nail.md)时，可在抽路径前排定抽样。若两张 FK 图共享振幅且开边有序，[同一上块内的下块支撑分界](arrival/shard.md)的 Hausdorff 维数至多 $3/2$，有两层密度矩条件。若把时间归还到整个平面，[固定两枚真格点的方向矩阵](arrival/compass.md)趋于该平面的正交投影除以二。

用[平稳的带号振幅流](plateau/circulation.md)，同点两种预测的差实际上占去整个占用加权平方和的固定比例。仅用梯度能量不能让两份预测相合。

[转动实外场时的两枚外点](plateau/ghost.md)给出另一种单向开边过程，每个位置只有一个可能活动的时间区间。对开边流及上述带号运动，[累计能量的逐尺度消失](plateau/single.md)还可去掉二进层平均。

此时[尚未接入的块](replica/frozen.md)冻结，累计交量[逐点确定转动时间](replica/stamp.md)。三分量一次接入时，[另一轴的平方](replica/attach.md)可用独立参考桥的占用刻画。一般有限分量中，两外点的接入乘积只在[同一内部团簇](replica/internal.md)项可能发散。

[改变两轴的夹角](cascade/cosine.md)把同块项关联到正交处的导数。三分量中，[给定若干未接入的块](replica/balayage.md)可通过在这些块上取零的 Dirichlet 核控制所剩磁场的指数矩。

[普通桥的每一段](replica/trace.md)在相应的局部磁块中留下正质量，因而可以在[半空间内辨认整块](replica/outline.md)。另有[磁块的截面密度](replica/slice.md)及[可逐次隔开的多处真自旋读数](replica/peel.md)对局部磁 Laplace 窗的零预测。

在三分量可积牛顿纪录上，给定[一条普通桥和磁块资料](replica/marked.md)，另外两轴的磁场仍是独立高斯场。对同图两桥，若布朗极限轨迹相交，则[同色时必为同一磁块](replica/collision.md)。用[在一根磁块上取零的 Green 核](replica/obstacle.md)，[异色时每一交点](replica/mixed.md)属于两磁块真实格点交量定标极限的支撑。这些结论容许 $b_R/g_R\to0$，本段论证只确定了块的关系。

**两条格路的真接触。** 在 $N=3,4$、W、磁盒和上指数二时，[单层磁源的次数](replica/degree.md)、[四荷矩形反射](replica/rectangle.md)及[同图接触的二访增益](replica/fourvisit.md)给出一批正比例的[四荷纪录](replica/fourth.md)。以各自任意非零非负光滑紧支体积窗为四端，在[远离四端的实心盒](replica/bulk.md)中，两条同图指定桥的真实接触时间以统一正概率达到 $c R^3\sqrt{K_4(R)}\ge R^{1-o(1)}$。中面几何还能在两盒同时命中。这一单位可能远小于 $R^3 b_R^2$，不能直接断定四点亏损有正下界。

进一步取回归子列，在同一端窗的指定几何和一个内盒中，用[四枚前缀](replica/fourprefix.md)得到[接触密度](replica/density.md)，再由[共用一条桥的二阶幂尾](replica/armtail.md)、[两枚四荷与普通腿](replica/fourword.md)、[单极展开](replica/quarticpole.md)及[接触处的四臂时间](replica/fourtime.md)，把按 $R^3\sqrt{K_4(R)}$ 归一的[同图格点接触测度](replica/contact.md)定为这两条极限布朗桥交点局部时间的严格正倍数。不同于下文按 $R^3 b_R^2$ 归一的接触量，此处允许 $b_R/g_R\to0$ 且仍保留正倍数。

[多枚分离四荷](replica/completion.md)及[两次同点双标签交换](replica/doublefusion.md)进一步确定该比例为 $1/\sqrt6$，四荷在自身单位下完全投影到磁场的 Wick 四次式。[沿同一列降一阶](replica/descent.md)，三荷也完全投影。

[接入桥的两份时间](replica/turn.md)与[两条接入桥的接触](replica/outward.md)还给出[四荷相对振幅按二荷比的六次方传递](replica/sixth.md)，允许磁振幅匹配的外端未预先作四荷筛选。 [三、四荷纪录的同步计数](replica/frequent.md)使这些内端在一列对数区间上占满比例。[三枚远端的交错估计](reconnect/interlace.md)保留三荷传递比的一份固定比例。[三层端点的相对估计](reconnect/tower.md)允许把一根反端继续送远。把[同点四荷的一根反端留近](reconnect/clusterword.md)，外层的分离读数约化成三荷。

[近胞二次](reconnect/cell.md)与[条件角图的接触预测](reconnect/angular.md)，配合[互离三次](reconnect/threecell.md)及[改接两根近端](replica/retreat.md)，排除[指定参考臂的外逃](replica/escape.md)。在该处条件下有 $B_4(h_r,h_t,h_s^2)/\sigma_r\le M_3(r,t)q_{ts}+o(1)$。 [一根空轴的指定接法](reconnect/emptyaxis.md)在读出其余所有轴以后仍可作密度停止。[实轴双前缀](replica/seampath.md)保留同侧闭合项，得到[单根外腿的相对替换](reconnect/returnmark.md)。[四分量的两枚外腿](replica/fourcolor.md)在所列三尺度及相合条件下可同时取等。

在同样的三尺度条件下，[只给一根轴的平方](replica/squaredaxis.md)可先作两端密度比较。三分量的[双弱端二阶界](replica/crossweak.md)与[同一小胞](reconnect/duo.md)给出[一根真实横轴的预测](replica/oneaxis.md)。改用[只扣两前缀的振幅](reconnect/virtual.md)，再在[符号二次式的下尾](reconnect/clip.md)取事件，得到与四分量相同的 $B_4(h_r,h_t,h_s^2)/\sigma_r=M_3(r,t)q_{ts}+o(1)$。另有[真三荷的相对传递](radiallaw/ratio.md)，容许 $c_s/c_r\to0$。 [留一近端的三次方律](reconnect/cubicratio.md)可在[最远端两次放大](reconnect/twopole.md)后给出零比下的相对式，并可保留[两个不同的内窗](reconnect/thirdwindow.md)。[直接系数的偏离](radiallaw/deviation.md)要求各中间档都仍有一项混合响应。在三、四分量上也有[三条同号臂出远盒后的内窗磁矩](radiallaw/prefix.md)。其[后段返回占时](radiallaw/return.md)在指定的归一化下也趋零。给定三个前缀，[两色的无迹张量](radiallaw/twocolor.md)配合三荷内向条件，可分离出[双访处另开一桥的前两阶占用](radiallaw/sine.md)。三分量在[局部交量](radiallaw/touch.md)的假设下，还有[由近二荷和近一荷传出的上界](radiallaw/mixedthird.md)，两个尺度的二荷相对振幅比为 $x$ 时是 $O_\epsilon(x^{3-\epsilon})$。这个上界还可用于[隔离单根外腿](radiallaw/isolation.md)以及[三次混合词的远处反射](radiallaw/reflection.md)。[两根弱腿下的二访](radiallaw/dark.md)在真 $S$ 桥上保留一份混色权。

与此相关，[树图上的实能量方差](arrival/tree.md)由同号二荷二阶矩控制。对有圈图，[真二荷矩阵](arrival/compound.md)及[同一边数的两套配对](cascade/pairing.md)还各有一个缺口。[两标记的三阶子式](arrival/minor.md)处理 XY 的一部分，固定两端后的[一维球面矩](arrival/sphere.md)把两点比较推进到所有分量。

[分量数加二的真空图](arrival/wedge.md)给出实能量方差比较的另一种等价形式，即平均行列式的对数二次项非正。相关的两个较强猜想在单边图上都失败。

**只需排除正对角方向的正曲率。** 在下述磁极点上，[行列式的归一化极限](arrival/puncture.md)迫使其对数二阶导数在所有充分大的固定参数为正。[新增边及删圈的极点律](arrival/law.md)还给出一项有统一正概率的检验，行列式删除在事件上用张量窗计的删量趋零，磁方差却在条件平均下从一降到 $1/(1+(1+2/N)t)$。[按对角标记计算余图方差](arrival/hole.md)时，两项之比必须趋向 $N/2+2$。尚未排除这些现象。

若去掉对角以前的**全部**相互作用为[秩一](cascade/pencil.md)，或为[列数至多 $(N-4)/2$ 的 Gram 矩阵](cascade/gram.md)，则所需对数凹性在整个正正交域成立。最近邻图加秩一作用仍不在此范围。 [按单点拼合](cascade/join.md)保留这一性质，允许任意多块，并包括全部树图。

在秩一相互作用下，[实能量的全矩阵比较](cascade/radial.md)适用于 $N\ge4$，三分量也有足以用于极点检验的秩一上界。对一般图还可将对角系数换成[顺时擦环路的条件避开率](cascade/erasure.md)。[四次系数的检验](arrival/quartic.md)只留下单圈、双圈的时间矩。在四分量，它能写成[两列 Hopf 映射的方差比较](reconnect/hopf.md)，仍缺相应的列间涨落下界。

对能量与无迹张量的比较，[乘积球面的 Poisson 方程](arrival/bochner.md)把余项化成共同垂向的梯度及 Hessian，[一阶球谐投影](cascade/coercive.md)进一步限制其可能的坏方向。[固定两份和方向](arrival/difference.md)和[逐轴转移](reconnect/axisstep.md)各有一个局部化障碍。对行列式曲率，[两份合图的简单圈](reconnect/fusion.md)在极点消失，[二分图的完美配对](reconnect/dimer.md)还给出部分分量的有限图符号。 另在三、四分量有[径向削弱的一次命中界](plateau/radial.md)，右侧须使用不同轴耦合的图。

在稀疏标记下，[足迹与删除时间的二阶差](cascade/mark.md)能精确写成余图的二荷核。[单圈各异点上的经验停时](cascade/site.md)在磁极点上趋于 $\operatorname{Beta}(1,N/2)$，也可用于未增边图的磁桥。另有[按角电荷筛选的磁端同点概率](arrival/fourier.md)，区分在同一展开内选两根和独立重抽一次。

在极点，[独立标记的根间图](cascade/sample.md)除去孤点后只见不交圈。[可逆增删根](cascade/birth.md)给出每枚宏观圈上的根数，[原真空上的取点冲突](cascade/alarm.md)给出完整真空表的总变差比较。角电荷的另一个用法是[插入时的正输运](arrival/coupling.md)，在磁端数增大后，[两张输运表](arrival/transport.md)对固定测试集中到同一个未增边二点核。 更一般地可[在一点只删部分回线](cascade/erosion.md)，对角行列式的[积分改权](cascade/flow.md)允许依历史选择步长、位置和删除比例。[多桥的同点接触](cascade/adaptive.md)还控制这种选择对末图高次磁矩的影响。 [撤去改权](cascade/unweighted.md)后，[完整路径乘积的漂移](cascade/chain.md)给出[预定时段的联合删量](cascade/jump.md)有独立增量，且与末图真实磁窗独立。 由[Ewens 配对](cascade/ewens.md)同次数的路径读数在给定全部删除历史后仍一致，[精确的余新增边数](cascade/tag.md)可确定未来删量的条件跳跃率，还有[单轴增量任意子集的同时可加性](cascade/ledger.md)。 [四枚大圈不共点](cascade/sort.md)使单轴配分的排序差在一份正概率事件上发散。

[删去磁端后的逆核能量](arrival/resolvent.md)有一个[正平方根模型](skew/markov.md)，单靠这些条件还不会矛盾。[双向强源的角电荷系数](arrival/coherent.md)给出两份独立实高斯场，以及[同向磁场的混合导数](arrival/curvature.md)。[零磁端的逐步位移](skew/switch.md)及[一般磁端的步数和访问](skew/through.md)给出它们与真实路径的联系。 对[删除一枚磁端](arrival/deletion.md)和[插入一枚真二荷](arrival/jump.md)，相应的条件均值增量还可保留根点后集中。 [反向增量](arrival/reverse.md)在一阶绝对均值中也确定。另有[连续时间角电荷转移](arrival/dynamics.md)的 Ornstein–Uhlenbeck 极限及[随机散度与端点匹配](arrival/divergence.md)的有限图公式。 [在同一份源桥上改变源边签名](arrival/signature.md)，可在对称内边时计算[三次根矩](arrival/cubic.md)。固定条数、先格距再送条数到无穷时，按删端位置读取的根分布仍保留一份由牛顿势梯度平方给出的条件方差。

[一对不同端点外加一枚二荷标记](arrival/extra.md)满足同一方差比较。在 W 和可积二荷纪录下，[加一份正秩一作用](arrival/polemode.md)会让一个磁窗趋于标准高斯向量，同时由真点无迹张量恢复其无迹平方。只要在这类图上把相应比值压到严格小于二，就能排除该分支。

在可积牛顿平台上，[大磁窗的平方及其与普通窗的乘积](skew/pole.md)可以在增边放大前的单位下由单轴绝对值恢复。增边后，最大块之外的磁质量平方和是 $o_{\mathbb P}(1-\tau)$。这里 $\tau\uparrow1$ 在格距极限之后。

[单轴转移](arrival/modekernel.md)还要在总平方给定以后保留一份 Beta 核。在增边的极点附近，[小权团簇](cascade/particle.md)的磁质量平方和可按窗的二阶范数乘 $(1-\tau)^2$ 控制。

同一增边下，大块同原图的联系还可按[巨簇的组成](skew/pole.md)细分。对真外场 $tf$，[局部三次式](cascade/localmode.md)给定全部单轴绝对值后所剩磁方差至多 $C_{f,K} t^{-4}\|h\|_2^2$，适用于支在固定紧区的任意实光滑窗 $h$。

任意固定条数的同窗桥可在同一末图上[按子集归还](cascade/incidence.md)。在上述磁极点图列，[各条桥的时长](cascade/dirichlet.md)独立趋于 $\chi^2_2$，还能按给定一块振幅后的比例律分解。对一条桥，按[接触时刻](cascade/contactset.md)看所接入团簇的磁质量，非空接触集是有限 Poisson 点集的正混合。

四分量的[同平面标记与跨平面标记](plateau/rotate.md)由两张非负表给出输运。对任意根据振幅挑选的区域，磁极点给出[三种占比](plateau/portion.md)，并有[输运表的总变差逼近](skew/variation.md)。暂未证明这些占比相等。 [按凸恢复的 Hessian 取点](plateau/slopeflow.md)时，两表第一端斜率都均匀，第二端一个与第一端相同，另一个固定在两区间交点。 另有[一条普通桥按中间比例分配](plateau/fraction.md)的必要奇异性，适用于任意有限 $N\ge3$。 [只在整张面上切换](plateau/interface.md)也会产生奇异性，可由两边的小窗相乘检测。

[平面两侧线性振幅的差](plateau/contrast.md)可直接检测换色。用[连续变轴](plateau/moving.md)时，条件 Ising 图的直连质量必须集中在稀有事件上；[多处独立变轴](plateau/mosaic.md)给出指数高矩下界。交替[两种不对易的平方读数](reconnect/amplify.md)也会迫使混色投影放大。 即使斜率固定任意小，[只看变轴](plateau/vision.md)也能恢复沿其导数的磁腿。对任意固定有限 $N\ge3$，[一根沿单一坐标变化的轴](arrival/frame.md)就能给出全部磁场。[旋转标架中的条件图](replica/development.md)还可以在总变差中化成有外场的各向同性铁磁图。

用[两种横向旋转的散度](skew/double.md)，可以在逐点导数由相应振幅权控制的测试上消掉比例差。[两个投影的梯度外积](skew/exterior.md)另给出了对几乎任意两角度的条件矩约束。

另有两类限制。把[两份负势的压力比较](arrival/weiss.md)用于一般铁磁图会遇到临界完全图反例。三、四分量的[弱铁磁增边](arrival/dilute.md)可以配负振幅作用并保持格条件，但逐图使用协方差时，均值的变化抵消了预期的二阶增益。

在三、四分量上，[实际单边的角内积](arrival/reverseedge.md)允许作线性 Poisson 观测而保持振幅的格条件。[弱高斯观测](arrival/angletrace.md)也可用保持格条件的后验逼近，误差只按所测的边数累加。

[两次按下降量计数](summable/record.md)给出三、四分量里**无条件**的 $Rg_R\lesssim(\log\log R)^{-\epsilon}$，也给出盒和的同样改善。第一个计数把不满足宽纪录的次数控制在 $O(1+\log(M_0/M_J))$，第二个把纪录指数降到任意给定的大于一的数。

三、四分量还有[二荷的单对数幂上界](summable/second.md) $Rb_R\lesssim(\log R)^{-\epsilon}$。关键是给混合反端的全部阶数同时选择权重，使[固定高荷的跨距下界](reconnect/polynomial.md)只按 $g_s/g_r$ 的固定次幂付费。积累到任意普通比较尺度，所有固定阶的最小响应均不小于 $Rb_R$ 的某个幂。

若 W 下相对亏损累计量仍占振幅下降的一定比例，[相对尺度平均](arrival/tangent.md)的四次 Laplace 只支撑在两对重合处。由[两对重合的分类](arrival/junction.md)可写成标量和无迹二次型两项。

在同一假设下，[两项不能同时为零](arrival/nonzero.md)。用两个色指标分别作反对称和标量测试，可以排掉四次 Laplace 未能检出的二点余项。

若其中无迹系数为零，则[任意固定阶同号荷](plateau/allstar.md)在四阶量给出的单位下均不能穿越正距，即使标量系数非零。这里仍采用同一尺度平均和高斯反设。

[恢复四阶修正的全式](arrival/shadow.md)后，三个分对的每一项都是两个牛顿势乘积之间的双线性型，Fourier 乘子为 $-\pi^2|p|$，颜色系数给出同一个非零半正定型。

[一枚 Laplace 磁窗的反射投影](plateau/self.md)给出两个颜色系数的正线性组合按磁振幅对数下降量计的上界。

同一尺度平均中，[分离的同号三荷](plateau/six.md)在六阶自然单位下消失。若无迹系数非零，[两枚 Laplace 窗所选的记录](arrival/palm.md)对反号 Laplace 源只给高斯配对，[符号和实横场的限制](arrival/lateral.md)也同样成立。尚未排除该系数非零。

[加一枚普通磁腿](arrival/rotation.md)还得到两个旋转分量在这些记录上的渐近互斥，单靠这个性质仍未推出矛盾。

[标量迹的两次对角取限](plateau/jump.md)必须不相同。先让两根普通磁腿在真点重合得到零，先取宏观极限再让它们靠近得到非零的明确双线性型。

若起点按内尺度作体积平均，[平移整棵划分树](summable/random.md)可把所有中间尺度的配对亏损同时压到 $C(\sqrt l\,m+l^4m^2)$，$l=\log(2+b)$ 是最大二进下标 $b$ 的对数，$m$ 是此区间内固定可和费用之和。对小亏损的区间可节省一部分对数。

**牛顿平台上的新归约。** 在 $\beta_*$、所有磁极限为 Wick 的反设 W 下，若 $1<\rho<3/2$ 的二荷纪录给出普通核 $G(x)=1/|x|$，则任意固定有限 $N\ge3$ 的[二荷余核消失](plateau/selector.md)，$\alpha=1/\sqrt2$，$K=G^2$。证明将[根闭迹硬命中](plateau/hit.md)用于[细柱](plateau/tube.md)，用[分层的非零颜色](plateau/prism.md)及[反射内积](plateau/mirror.md)保留属于磁 Wick 平方的部分。未要求 $b_R/g_R$ 有正下界。以下在这种平台上可使用零余核的条件推论。该归约为研究推导，尚待复核，本身未排除 W。另有[保留横轴的大纵场响应](plateau/stiff.md)，纵轴条件方差按 $t^{-2}$ 衰减，首项可用横向 Wick 平方算出。[按原场抽好半径后调节另一正场](plateau/turn.md)，横向极限受 Schrödinger 核控制。[多向场下所抽半径的零场重抽](plateau/align.md)在大场单位上给出一个全局方向。[平面相位的代价](plateau/torsion.md)可迭代为[任意真子块合并方向的熵主项](plateau/gather.md)。逆向的[平面推导](arrival/phasecost.md)给出角度变分，[闭半球版本](arrival/latitude.md)及[高维方向逼近](arrival/bearing.md)保留不同的方向限制。[环带的负质量抑制](plateau/trench.md)尚未推广到单轴翻号所需的条件律。

同一平台下，[有外场的点值预测](plateau/external.md)给出[真空根闭迹的实心盒命中量](plateau/forecast.md)。按 $b_R$ 归一，命中量为 $N\alpha h_B/2$，与任意固定宏观实磁场无关。给定整盒真自旋后的条件余量在一次绝对矩中收敛到磁预测向量的平方模乘 $\alpha/2$。

[无纯接触版本](height/README.md)先给出有统一正幂下增长时的论证。随后[单列的弱端时钟](radius/README.md)、[锥内换端](returnmark/transfer.md)及[两种入盒尺度](growth/budget.md)去掉了这一条件。以下保留各条路线发展时的局部问题及当时适用的假设。主证明不要求先证 Ising I 的全尺度平方泡图比较。

[尺度密度与复返](selection/README.md)加强了上述选择。非高斯四点可在一批具有正下对数密度的尺度上同时检验。还可取一份非高斯子列场，按其二点盒质量归一后，向小尺度和大尺度缩放都频繁返回原场律和全部磁矩。这份连续场没有接触项或无质量原子，二点盒质量在两端均为 $t^{p+o(1)}$。[严格指数与平面迹](recurrence/README.md)把共同指数限制到 $1<p<2$，并在任意仿射平面上得到非高斯磁迹，与整场同时双向复返。这不确定原格点全列的指数，也未证明格点单层直接收敛。

[回到真实单层](rigidity/README.md)用四个分离的线性磁窗在同一格点平面上检出非高斯性，同样有正下对数密度。有限片自旋对体窗的条件预测也有严格四阶亏损。若改用单层自身的方差单位检验一个线性窗，可能出现独立的短程白噪声。该文区分其在联合极限中的各种比例，尚未排除白噪声占满方差。

**一般有限分量的零场路径。** 设所有磁标度子列均高斯，$N\ge3$。[拼接](unmarked/extra/join.md)及[末图磁场集中](saturation/center.md)消去了固定实场与零场之间的路径总变差。因此，[宽纪录上的零场时钟](saturation/zero.md)已有全部空间占用和切口两侧的参考公式。在可积二荷纪录的牛顿平台上得到零场的整条布朗轨迹，真实越面取等。允许事先给定任意固定条宏观桥，误差按绝对值积分。不要求纯二荷余核为零。下文关于固定端窗的时间势缺口描述保留了各条路线出现时的条件。眼下仍须处理弱外腿的相对检验和时间上增长指数二。还可用到达时间的下尾排除[宽纪录上的线性时间](replica/speedlimit.md)，即 $R^2 b_R\to\infty$。

[分量数增大时的总变差](component/gram.md)在任意零场有限铁磁图上比较一批固定磁窗和相应的同协方差高斯表。[临界方差单位](component/field.md)下，保留固定多个分量和测试，误差是 $O(1/N)$，分量数与尺度可以按任意相对速度发散。每个共同场聚点都是高斯的，协方差在一般速度下未确定。单窗四点亏损乘 $N+2$ 后，恰等于二减去归一向量长度平方的方差乘 $N$。

[双行指数矩](component/norm.md)在任意图上也允许两根带号磁窗，另有一根极弱外腿的矩界。[单窗概率律](component/shape.md)对任意非负单窗给出与图无关的变差展开。方差归一后写 $d=1-\mathbb E X_1^4/3$，保留 $l$ 个分量且 $N\ge l+13$ 时，联合律等于 $\gamma_l-d\Delta^2\gamma_l/8+O_l(d^{3/2})$。因而在 $N\to\infty$ 时可以把掌握分布距离首项的问题归结为算真实四点亏损，即使它比 $1/N$ 小很多。

[全格 Gram 涨落](component/radial.md)及[磁窗的距离首项](component/coefficient.md)经[局部收缩](component/contraction.md)和[单行积分](component/window.md)先到 $R=o(\sqrt N)$。[局部项消去](component/contact.md)以近邻能量首项抵消行方程中的线性项。[逐次中心化](component/ladder.md)和[两次消项](component/twice.md)给出固定 $\alpha<2/3$ 的结果。[多点窗的纯累积量](component/appell.md)与[磁窗混合累积量](component/connected.md)用同一局部系数逐阶抵消，现可在 $R\le N^\alpha$、固定 $\alpha<3/4$、$R,N\to\infty$ 时给出严格首项。$\beta_*$ 或 $\beta_{\rm ord}$ 的全格态中，任取非零实光滑紧支窗，方差归一单分量 $X$ 满足 $N(1-\mathbb EX^4/3)\to c_f\in(0,2)$。概率律减高斯律再乘 $N$，按变差收敛到 $-c_f H_4\,d\gamma/8$。$c_f$ 由牛顿核的两腿在总动量上的投影计算。这个范围还没让观察半径在固定分量数下趋于无穷。

## 普通二点的主问题

有一项不依赖 W 的跨尺度估计。单实色二点 $C$ 满足[格点 Laplace 插入的反射范数平方可和](summable/laplacian.md)，即 $\sum_{R=2^j} R^5\Delta_{\rm lat}^2 C(R e_1)<\infty$。证明从可能发散的尺度平均得到次数 $-5$ 的齐次核，用斜镜面控制角频率，径向分部积分去掉常数阶，反射正性再排除四阶与六阶。

由[相距远的两对的反射增益](summable/pair.md)和[只控制外露点的调和传递](summable/expose.md)，进一步得到[磁四阶核的跨尺度平方和](summable/four.md)。按 $R^{-5/2}$ 归一时，任何固定倍数盒内有界磁窗的四阶累积量，上确界关于二进尺度平方可和。不需 W。如果 $\liminf Rg_R>0$，它给出方差单位下同一结论。没有这个振幅下界时仍须付出相应比值。

**体积磁窗的四阶累积量绝对可和。** 固定有限 $N\ge2$，在同一 $\beta_*$ 的选态，[二进尺度的磁四阶亏损](summable/window.md)在红外单位下可和，允许每一尺度另选有界窗和各腿实色。若发散，则[尺度平均](summable/average.md)给非零的 $-2$ 次齐次四腿分布。用六阶累积量和反射正性证明[两次 Laplace 后只剩同一对角](summable/double.md)，带号测试的正性[排除全部可能的三点核](summable/star.md)。结论不需 W，亦不要求 $R g_R$ 有正下界。仍未取得方差退化时的相对可和。

三维临界 XY 自由态已有从非高斯性问题到普通二点的归约。记 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$G(x)=\langle s_0\cdot s_x\rangle$，$X_R=\sum_{Q_R}G$。所需的 [Ising I 平方泡图估计](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/Bubble.lean#L25)在 XY 上写成
$$
         \mathcal B_R=\sum_{Q_R}G^2\le C X_R^2/R^3 .
$$
按[已有推导末段](../large-charge/rootbubble.md#尾概率与全部尺度)，这会给出 $X_r/X_R\lesssim(r/R)^{3/2}$ 及 $\limsup\log X_R/\log R>3/2$。再由[远端传递 (2)–(3)](../large-charge/outerleg.md)即可得到非高斯重构子列。甚至只须在所有临界极限均为高斯的反设下推出上述比较。

Ising I 在[低增长区间](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/support/NonGaussianQFT/Growth.lean)上检验两个平移的帐篷势。反射交叉能量必须大，但若反射连接集占据的盒子够少，便能[修正试探势](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/support/NonGaussianQFT/Energy/Correction.lean#L114)，结合[删点和分隔面](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/support/NonGaussianQFT/Deletion/Surface.lean)以小代价控制这项能量。[命盒证明](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/BoxHit/Contradiction.lean#L29)合并各项。XY 的[固定正源](../large-charge/positiveobstacle.md)及[容量二分](../large-charge/criticalcapacity.md)已分别处理逆能量障碍和给定占据上界后的修正。仍需命盒控制与删点方差比较。已有[逐边恢复反例](../large-charge/positivefailure.md)限制了后一项的证明方式。

另一个入口是[整面预测与过去的线性预测之差](../large-charge/predictgap.md)。若全尺度比较失效，必有该文的线性读数 $F_R$，与过去的自旋正交，仍由整个镜面非线性预测。沿相同半径有两种有限窗口见证。

* [镜面窗口](mirror/window.md)只用过去任意薄的固定比例薄层，即使各点独立高斯观测精度低至 $A/R$，仍能读出一致正的相关。
* [小梯度函数](mirror/gradient.md)可用同样形状的区域，取真自旋或每点加固定小噪声，得到有界光滑见证。各阶导数张量的平均平方和为 $O_m(R^{-2})$，固定一个点后为 $O_m(R^{-5})$。

两条结论的观测精度不同。尚须排除这样的非线性读数。

## 在触面集上修正试探势

在四点 Wick 反设下，记 $A_R=X_R/R^3$，$D_R=A_R X_R$，$F$ 为单份折叠真空中的触面点集。对任意固定深窗 $K$，[无偏容量估计](hole/cost.md)给出 $\mathbb E C_+(F\cap RK)\lesssim X_R(\log R)^{-c}$，不要求四点亏损有给定收敛速度。

[逐段修正](thin/README.md)进一步给出 $\mathbb E C_+(F\cap RK)=o(X_R/\log R)$。在 W 下，若 $D_R$ 沿某列至多为固定对数幂，则可在正源障碍的同一转折列使 $A_R\mathbb E C_+(F\cap RK)\lesssim 1/\log R$，去掉了[原孔集分析](hole/README.md)的上指数条件。这时[旧稿 (14)](../large-charge/positiveobstacle.md)的修正已够用，仍缺 (15) 的正源延拓。若只知 $\liminf\log X_R/\log R\le3/2$，可[先除去期望个数为 $o(X_R)$ 的余点](thin/core.md)后使归一容量趋零。余点自身仍可能有较大容量。

[增加折叠试验次数](fold/README.md)后，在[磁窗精度及荷二和的速度条件](fold/cost.md)下，同一正源转折列允许 $D_R$ 超过每个固定对数幂，仍有 $A_R\mathbb E C_+(F\cap RK)\le(\log R)^{-1+o(1)}$。无纯接触时只需检查普通磁窗的精度。该条件尚未从 W 推出。

[单迹占量](occupation/README.md)提供另一种试验。[有向访问顺序](occupation/order.md)允许把探测半径取到外半径的固定小比例，不要求普通二点和统一下增长。若 $\max_{r\le R}D_r=o(\mathcal B_R)$，[典型单迹](occupation/typical.md)能以趋近一的加权概率取到容量见证，并控制任意固定正比例子集与第二份迹的重叠。还需处理少量点承担大容量的可能。

在有限图上，[带符号的整电荷配对](extension/signed.md)可在普通 Wick 上界里扣除同号端的全部重数。由此得到[临界自由半空间的贴边层](extension/surface.md)二点行和严格大于 $1+1/u$，$u=I_1(\beta_\chi)/I_0(\beta_\chi)$。所以在大盒平面割的正主方向上，按树上一步回返作修正仍达不到收缩。[正源延拓的有限图结论](extension/README.md)另有整体比较的充分条件及逐次投影的反例，尚缺实心盒情形。

[正源的随机删圈](potential/README.md)在 W 下给出全尺度平方泡图的下界 $\mathcal B_r\gtrsim(\log r)^{26/21}/(\log\log r)^2$，允许纯接触子列。另有不依赖 W 的[有限尺度二择一](potential/witness.md)，泡图不足时在一段下降纪录上取得固定磁窗的四阶亏损。

## 在哪些半径检测预测差

[失控区间的尺度选择](spectrum/stationary.md)给出两类可能的质量谱。[荷比传递](spectrum/transfer.md)在四点 Wick 反设下把普通二点和的全尺度下增长等价为荷二二点的单向比较。若没有纯接触协方差子列，[同一列上纪录](spectrum/rank.md)对任意固定有限维正时间磁窗空间都有一致的非线性预测差下界，常数可依赖该空间。

[正谱混合例子](spectrum/mixture.md)说明，只靠通常的二点条件，无法保证每次需要上纪录时也能取得非局域极限核。允许纯接触子列时，[加宽横向磁窗](spectrum/slab.md)能在同一组上纪录上检测整面条件预测与有限时间厚度内全部线性预测的差。该窗仍有[全阶 Wick 近似](spectrum/rectangle.md)。当横宽与时宽之比无界时，已能控制[局部非线性读数之和](spectrum/anchor.md)及[全窗三次预测](spectrum/cubic.md)。

[有质量分支的有限历史公式](spectrum/static.md)给出静态分量的代价，并与[六阶累积量估计](spectrum/fifth.md)合用限制五次多项式预测。另有[荷二谱中由两个磁粒子贡献的连续部分](spectrum/charge.md)、[三点的角依赖](spectrum/angle.md)和[二次交换](spectrum/commute.md)。这些结论使用各文列出的合格尺度和分离矩极限。

## 普通桥和二荷链

这里取临界自由 XY 的一个磁场高斯子列，轴值 $g_R=G(Re_1)$、$b_R^2=\langle z_0^2\bar z_{Re_1}^2\rangle$，要求存在 $3/2<\rho<2$ 使 $b_s/b_R\lesssim(R/s)^\rho$（$1\le s\le R$）。在 W 下，对 $X_r/X_R\lesssim(r/R)^{3/2}$（$1\le r\le R$）的每一列半径均有此条件。由[单臂相对损失](ratio/arm.md)与[自动合格](ratio/record.md)可取任意 $7/4<\rho<2$，这一步允许其它半径有纯接触子列。极限中复磁场 $Z$ 与二荷 $U$ 的单位分别为 $\sqrt{g_R}$ 与 $b_R$。以下 $G$ 表定标后的连续磁二点，$G(e_1)=1$。

* [删链后的全部二荷分离矩](branch/erasure.md)和[带符号的切口](branch/cumulant.md)给出一个限制。联合累积量中只要磁端超过两枚就为零。恰有两枚磁端时，实分量 $X=\sqrt2\Re Z$、$D=\Re U$ 的累积量给普通桥实际时间的矩，每处实际时间除以 $R^3 b_R$。这里使用与原格点普通桥相同的配对。
* [迭代对易子](branch/bracket.md)生成联合高斯的一粒子空间。[分到两根腿上的洛伦兹推进](branch/boost.md)使用 $\rho<2$，使[新得到的局域场](branch/module.md)仍为标量。[连通核](branch/chain.md)于是按依次经过所有二荷插入的次序求和，中间可有尚未确定的一粒子方向。
* [真实时间的非负性](clock/laplace.md)迫使两侧磁腿仅按 $G$ 接入。[第二次插入](branch/rankone.md)与[磁源的多次一阶微分](branch/identity.md)再消去中间的额外方向。结论是**全部含磁端的分离连通核**与 $U=\alpha{:Z^2:}$ 相同，$\alpha>0$。特别地，
$$
 \operatorname{cum}(X(a),D(x_1),\ldots,D(x_l),X(b))
     =\alpha^l\sum_{\pi\in\mathfrak S_l}
           \prod_{j=0}^l G(y_{j+1}-y_j),\qquad
 (y_0,\ldots,y_{l+1})=(a,x_{\pi(1)},\ldots,x_{\pi(l)},b).
$$
纯二荷可以有[额外分量](branch/extra.md)，因此还没有把二荷场本身认成磁场的平方。对更宽的 $3/2<\rho<3$，另有[二荷谱下端](branch/gap.md)、[磁源消去方向](branch/source.md)及[单磁质量](branch/companion.md)的推导。

把 $T_E$ 记成普通桥在放大后集合 $RE$ 中的实际时间除以 $R^3 b_R$。令 $P_E$ 为 $G$ 内积下向 $E$ 内磁窗张成空间的投影。对格点端点分别按 $f,g$ 取权、只除真空配分的桥测度，[命中公式](clock/screen.md#命中的确切代价)给出 $T_E$ 的极限律在正半轴的质量恰为 $\langle P_E f,P_E g\rangle_G$。在[非线性预测差](spectrum/rank.md)的半径上，因而有固定正概率**全程**穿过一条固定宽度的分隔带，所花定标时间为零。若[首次穿越](speed/crossing.md)的混合振幅有界便已矛盾。

[矩阵标记](branch/order.md)和[成对插入](branch/scalar.md)还能区分部分次序。由此有[首个指数标记的分布](branch/first.md)，及[按时间抽点时两侧占据测度的条件独立性](branch/palm.md)。它们只读到付出定标时间的部分。对原格点上可能没有留下定标时间的前缀，[活动端换终点](clock/active.md)和[起点换窗](clock/exit.md)证明，若快速离开起点大盒有正概率，则须有可观的未来时间落在前缀已强烈削弱的稀疏点集上。这要求[带时间标记的迟返](clock/return.md)。在 W 且无纯接触的普通上纪录处，[两个未削弱的小偶极](clock/dipole.md)与[小盒命中](transport/box.md)给出[任意停时后的体积界](clock/volume.md)。因此这类稀疏集不能承担后段的自然时间，[每一对磁端都排除起点快离](clock/start.md)，仍须控制两磁端中间的快穿。

[时间半群](branch/time.md)还确定全程总时间的极限律。取非负非零、支撑正距的两端磁窗 $f,g$。若磁质量谱有至少两个支撑点，令 $\mathcal L=(\alpha G)^{-1}$，则[全程时间低尾](branch/short.md)的未归一质量为
$$
            \mathbb M_{fg}\{T\le t\}
               =-\frac{\langle f,\mathcal Lg\rangle}{2\alpha}\,t^2
                  +o(t^2)\qquad(t\downarrow0),
$$
二次项系数严格正。单质量时该低尾快于任何固定幂。对上述连通核和极限时间的计算，[放宽格点幂界](branch/range.md)允许 $3/2<\rho<3$，只须极限 $G$ 的短距幂上界严格小于二。

## 先把另一磁端送到无穷

设 $P(x)$ 是普通无限单臂的一访概率。二荷合格半径的[单臂形状](ratio/flat.md)与[一条无穷远腿](ratio/tag.md)给出比例
$\beta=\lim P(Re_1)/b_R$ 及[二访约束](ratio/second.md)，有 $\alpha\le\beta\le2\alpha$。无纯接触时，在[双向选择](ratio/two.md)的正下密度半径上，[真正无限臂](ratio/infinite.md)的有序时钟具有完整磁链极限，$\beta=2\alpha$。

有纯接触列时，[多枚小偶极](ratio/dipole.md)与[单尺度体积估计](ratio/volume.md)仍允许在二荷合格的半径上使用起点无快离，另有[放宽指数](ratio/wide.md)。若 $\limsup \log X_R/\log R>3/2$，[乘积纪录](ratio/product.md)可避免一批半径上仅有单一正质量。若遇到单一正质量，[端点记忆](ratio/memory.md)在起点附近的真实有向重数上区分有限远端及真正无穷端。又有[纯接触区间内的分离判据](ratio/cliff.md)。还未排除全部这些分支。

[只读磁二点的检验](ratio/README.md#纯磁二点的新检测)给出高振幅纯接触半径 $R$ 的必要条件。记 $D$ 为 $R$ 之后首个三半上纪录。若 W 且普通增长上指数超过 $3/2$，对任意预先固定的有限阶数表，都可选出这样的同一批半径使 $R^{4k}\Delta_{\rm lat}^{2k}G(Re_1)/g_R\gtrsim_k R/D$。这迫使[低能磁谱](ratio/support.md)偏离无质量色散面，能排除[具有节点下增长的格点正质量混合](ratio/resolvent.md)。实际磁谱是否满足相应上界还不清楚。

## 给出原格点历史以后

下列各项仍取 W、无纯接触子列和普通上纪录。按时钟读到位置 $x$ 时，即使给出[真实格点前缀](transport/README.md)，终点后验仍由 $g(b)G(x-b)$ 归一化给出，$g$ 是终点窗。按时钟的轨迹可以取右连续且有左极限的版本。[停点的近场](transport/landing.md)把原格点首次触面到下一处定标位置所发生的偏移写成活动端响应的损失。

还能确定**所有标记的时间次序**。给定任意未预读终点的到达步停时及前缀筛选，在[活动端添加一枚负源](process/source.md)，与一枚正二荷和任意多枚负二荷一起用磁源稳定性，得到[有序二访](process/pair.md)。在每个较早标记后的下一步重新开始，给出[全部时隙律](process/order.md)。球内时钟的转移半群为 $\exp[-t(\alpha G_D)^{-1}]$，$G_D$ 是限制到该球的磁二点积分算子。[真实停止以后的时间尾](process/after.md)由同一半群和新终点密度决定。剩余问题是原格点步列在这种时钟没有计入的部分如何穿过分隔带。

若把[原格点的首次出界](process/crossing.md)前后分别加上两种时间衰减，所得 Laplace 变换只需普通磁二点与不出界的终点密度 $k_\lambda$。非单质量时，从首次出界到分离的远端窗所费定标时间有严格正的线性低尾系数 $-\langle k_\lambda,\mathcal Lg\rangle$，全程却只有二次低尾。两端同时读出界前的衰减还受[反射内积](process/plane.md)约束。对首次出界前的时间 $S$，[近端回返](process/initial.md)给出 $\mathbb M_{fg}\{S\le t\}\lesssim t^{1/5}$，尚与上述线性下界相容。

[真实首触和短桥](passage/README.md)进一步给出 $\mathbb M_{fg}\{S\le t\}=o(\sqrt t)$。给定全程时间至多 $t$，在 $t\downarrow0$ 时，两端首次实际离盒之间的定标时间以趋于一的概率恰为零。在[同一条实际前缀](passage/strip.md)的大多数首次到层点，剩余图以活动点为心的近场行和除以原格点行和，相对于宏观终点窗的同一比值，必须在半径 $2^{-j}R$ 衰减到 $O((j+1)^3 2^{-j})$。这里上限 $j\le n$ 可随所选 $R_n$ 趋于无穷，尚不能要求 $n$ 与 $\log R_n$ 同阶。

[首触后的行和与擦环](row/README.md)沿真实前缀作正侧换端、硬删旧点及两端合并。尤其在原格点步列上顺时擦环以后，给定有序前缀的后验只用旧点集合及活动端，可与逐点硬删的根闭迹过程比较。

## 从任意外端进入完整内盒

对与原图二点有固定比例下界的内点集，允许外部磁腿任意弱。[相对三次矩](interior/moment.md)按真实终点权估计一组内点的总时间，不需要用最强的外部响应作上界。若整个大盒未动、终点先验在其小内盒等权，且内盒半径 $s$ 二荷合格，则以[固定正概率](interior/trial.md)在内盒花费至少 $c s^3 b_s$ 时间。这允许稀少的入盒前缀。[迟返上界](interior/late.md)使成功发生在首次进更小终点盒以前，各尺度间隔只须 $O(\log A)$ 个二进步，$A=2+\max_{l\le R}X_l/l^{3/2}$。在[多次试验](interior/sequence.md)中，每一步都保留给定前缀以后的相对概率。若 $A=R^{o(1)}$，则原盒时间以概率趋一达到 $R^{3/2-\delta}$，可取任意 $\delta>0$。尚未达到 $R^3 b_R$ 上的统一低尾。另有[任意削弱图上的响应均值与行和](interior/mean.md)。

在 W、无纯接触及普通上纪录下，有[任意阶相对矩](interiorbox/power.md)、[未动标记的换端](interiorbox/mark.md)和[相隔两窗的占时命中](interiorbox/occupancy.md)。若完整内盒与观测尺度的比值趋于无穷，外端到终点的二点按实际内窗均值归一后记极限为 $h$。则[一访](interior/response.md)在位置 $x$ 和终点 $y$ 上的密度为 $\lambda(x)G(x-y)$。利用[两个多项式](interior/polynomial.md)和[二访的极点](interior/residue.md)，有 $\alpha h/2\le\lambda\le\alpha h$。在[趋向终点的多壳](interior/shell.md)上，得到条件一、二阶矩同为 $\lambda/(\alpha h)$ 的非负读数。

[普通根闭迹的截断](interior/root.md)给出完整内盒的纯二荷对极限。由此，[一正一负响应](interior/symmetric.md)确定二访的两个次序之差，未定部分是[闭路对外端的响应损失](interior/loop.md)，对应完全正核。再按相反符号复制标签，用[三枚二荷](interior/third.md)得到[三壳信号](interior/signal.md)，它恰是存在某个有界观测区有正定标时间的指示。

[随机读取普通根闭迹](interior/damping.md)将任意非负时间势对整组开链的指数衰减写成随机削弱图的平均。在这些图上作同号三角，得到[弱外端的等号](interior/equality.md)，即 $\lambda=\alpha h$。特别是上述反设和未动倍率下，即使从任意弱外端进入，在真实终点的每个邻域内也几乎必有正的定标时间。这只对全程有效，尚不能认定在首次进入更小终点胞以前已经有正时间。

对这种任意弱外端，[按剩余短偶极分层](interior/adaptive.md)给出任意停止后的自选小集时间上界。将最后一枚时间标记换端，再用壳信号把它缩向真实终点，得到[全部有序标记的乘积公式](interior/renewal.md)，特别是上面的对称二访余项为零。于是对真终点为基准平移时间势，按终点窗平滑 $h$，用连续对称过程的首越估计得到[单侧最大位移](interior/maximum.md)。对每个固定 $r>0$，上纪录、整座未动盒与观测尺度之比趋于无穷时，$\Pr\{\max_\gamma\mathbf e\cdot(z-b)\le rR\}$ 的上极限至多 $Cr^{3/4}$。后文需要的逐层条件概率还会含有此前的时间势或实际到达记录。

在 W 且无纯接触时，还有全部尺度、未动盒倍率只需大固定常数的[定向试验和幂下尾](shield/cone.md)。边长 $R$ 的终点胞用等权先验，整条外链在该胞内的总时间 $T$ 满足 $\Pr\{T\le u R^3 b_R\}\lesssim u^\gamma$，$\gamma>0$。从真终点出发，步列在任一指定法向的最大正位移至多 $r$ 的概率为 $O((r/R)^\zeta)$，$1\le r\le R$。指数 $\zeta>0$ 尚未达到排除 W 的范围。[远层时间势](shield/cost.md)对内层磁探针及固定二荷探针的一步相对损失只付内外半径比，在[外层试验以后](shield/step.md)仍按每一步的真终点权付费。

若改用一列只在终点法向正侧的时间势，严格首达下界给出[慢下降纪录](shield/record.md)，任一指数 $a>1/2$ 可取。这些纪录上的随机削弱图按实际端点响应取权后，在更小的内盒保留[任意固定组磁端和二荷](shield/word.md)。若这些内尺度同时具有磁链所需的合格性，在[新的内桥上读时间](shield/local.md)仍得到全格的变换。目前这一步不把最初的外端视作内桥上的标签。

另一种做法在第一次真正进入放大胞时就记录。此前的规则若每步至少保留 $M^{-a}$（$a<1$，$M$ 为细分倍率），[许多条内桥](height/margin.md)和[向上追到共同祖先](height/stop.md)能在每一个内部层恢复磁二点与一访探针。对 $X_l/X_s\lesssim(l/s)^{1+\eta}$ 的层，[局部终点壳](height/terminal.md)进一步给出[后段的全部内区时间矩](height/chain.md)，即使当前完整区与观测尺度的比值固定。因此在真终点的上侧锥里，[有限时间势](height/cone.md)能把保留率压到 $C_\xi r^{-\xi}\sqrt{X_{rs}/X_s}$，这里 $r$ 是任意固定小比例，$\xi>0$。要在入步记录上迭代，还要估计上侧的时间若全在下一级入盒以后才发生的代价。

[单列的弱端时钟](radius/README.md)将同一组有序标记推广到只在 $s\to\infty$ 的当前列有 $X_l/X_s\le C(l/s)^{1+\eta}$ 的情形。两次局部放大只用所选出的短壳。其它半径可有纯接触极限。

[单层计数和普通增长纪录](sectorstep/README.md)用每点法向的边缘分布控制入步总数。以固定倍率分级时，好步按真实盒和之比收费，其余步只需任意固定正幂。

[在终点小胞的入步记录上取条件期望](interior/entrance.md)，也给出一条不经过三壳与时间衰减的充分条件，要求首次进入小胞后的外层时间随小胞缩小趋零。[相对迟返](interiorbox/late.md)把这个充分条件化到远离终点的小盒实际命中概率具有任意正幂的平均上界。[逐层覆盖](interiorbox/cover.md)给出另一充分条件，只涉及用真终点选胞后多次时钟试验全失败的速度。两项均未从 W 导出。

对与全格核有下比较的未动内胞，[平滑任意阶矩](interiorbox/envelope.md)、[从远处的普通目标交换](interiorbox/far.md)及[稀疏子集版](interiorbox/sparse.md)无需 W。用[受限实心柱](interiorbox/slab.md)也可控制原始步列对小盒的命中，保留切口处的[局部响应](interiorbox/seam.md)即有对应的端面总量上界。去掉两处权重时，[中段的重叠代价](interiorbox/overlap.md)还须控制。

在上述弱外端等号的假设下，[用一枚外层时间标记换端](interiorbox/reverse.md)还可从真实终点反读，至离开任意固定比例的终点盒以前，定标时间的低尾质量趋零。[超远回返](interiorbox/distant.md)允许去掉在更大幂次距离之外才发生的回返，尚未处理所有发散的倍率。

[按高度排序和接合严格端段](interiorbox/README.md)把同侧两臂问题改成特定稀疏削弱图上的两处二荷比。在 W 和无纯接触下，这类图须容许相距 $R$、各自有 $R^\kappa$ 完整内盒的一对端点，其二荷二点比普通二点的平方低一个负幂。

从远端到首次触面后再返向访问的时间，等于[三腿同面](arm/README.md)读数的一半。它的上界可用首达权、自由半图及触面根闭迹表示。任意强割上的三腿反射范数比较，已由[等强方格图](arm/failure.md)排除常数一，仍可能有统一常数。

## 从角流看普通二点谱

在 W、无纯接触及所选普通上纪录上，[角流的电荷识别](angular/charge.md)迫使 $Y_R=R b(R)\to\infty$，这里 $b(R)$ 是[角流谱](angular/README.md)，与荷二轴值 $b_R$ 有别。否则带电的磁谱在每个有界质量区间内只有有限个原子，违反所选半径的零附近质量聚集。现有[上界](angular/amplitude.md)为 $Y_R\lesssim (2+\max_{s\le R}X_s/s^{3/2})^8$。

[固定八倍端距的四段检验](angular/threshold.md)给出一项格点充分条件。在从零到 $8r e_1$ 的一份荷二桥上，从两端分别读两条开链的首次出半径 $r$ 初段，取四段步数的最大值 $H_r$。若 $\Pr\{H_r\le r^3 b_r/u\}\lesssim u^{-2}(1+\log u)^{-\gamma}$ 于所有二进 $r$ 和 $u\ge1$ 成立，某个 $\gamma>8$，就能排除这个分支。这里还缺这项低尾上界。

[荷二根的四段](fourarm/README.md)给出上纪录附近任一初段的低尾幂界，相应的角流谱上界可降至 $1+(A_R^4q_R)^{19/10+\epsilon}$ 的常数倍。联合下尾另可移到一条普通桥的四处实际时间。

[纯接触列和角流的质量](contact/README.md)区分轴值定标的分离磁谱与方差定标的接触项。给出无纯接触的线性预测刻画，并在角流谱振幅有界的附加假设下限制可见的分离磁质量。

## 高斯反设下的带噪预测

考虑普通二点和的上纪录，要求 $X_s/X_R\lesssim(s/R)^{3/2}$（$s\le R$）。[已知泡图纪录](../large-charge/bubblemean.md)保证这类尺度无界，另有[全尺度的对数增益](../xy-threshold/mirror.md)。若沿一列这样的半径磁场所有极限均高斯，则有以下结论。

1. [排除最短配对](mirror/pair.md)使按真实协方差作 Wick 排序的各阶矩核具有可求和的平方界，允许 $\mathcal B_R R^3/X_R^2$ 无界。[整盒报告](mirror/noise.md)在足够小的固定 $\lambda$ 下，以单点精度 $\lambda/X_R$ 观测全部自旋，联合律与同协方差的高斯律在总变差下趋近。
2. [反射后的条件矩](mirror/layer.md)允许同时给定更早的真实自旋和插入更晚的磁窗。[分层报告](mirror/interval.md)由此把 $\lambda$ 放宽到任意固定有限数，报告区可取有限多个充分薄、留正间隙的层。
3. [整盒相对熵](posterior/entropy.md)用局部精度导数和随机平移填满层间空隙，任意固定 $\lambda$ 的整盒结论成立。[自适应线性报告](posterior/prediction.md)的后验均值和协方差也有高斯近似。另有[稀疏一次谐波报告](posterior/sparse.md)的线性预测结论。
4. [分层预测与普通单链](mirror/passage.md)对照[零融合](../xy-threshold/zero.md)，普通单链在整段层带的不同访问点数本来就是 $o(X_R)$（依概率）。所以在这些精度上，普通链存活权已不能反映真实后验协方差的下降。不能靠排除快速穿越来提高预测精度。
5. 若同一列上还有整面预测差，则[厚壳平均](posterior/shell.md)与[弱场正曲率](posterior/excess.md)要求在比 $1/X_R$ 高的某些精度上，后验协方差的算子范数超过高斯上限。现有下界只保证小概率，尚缺反向估计。
6. [给定全部真过去](mirror/information.md)时，过去与分离报告的互信息由一次反射的行列式在因子二内控制。若还要求 $X_s/X_R\lesssim(s/R)^\alpha$（$s\ge R$），$\alpha<2$，则[任意长度的柱](mirror/tube.md)内，报告相对匹配高斯的每块熵差趋零，单块磁读数用整条无限柱报告作最佳预测仍渐近线性。

[普通链的速度估计](speed/README.md)给出更小尺度上的[首次穿越低尾](speed/repeat.md)和[普通与荷二的环带乘积](speed/annulus.md)。记 $A=2+\max_{s\le R} X_s/s^{3/2}$。带噪分隔穿过宽 $h$ 厚壳时，衰减指数可取 $c t^{2/3}h/A^2$，$t$ 为原始自旋的每实分量精度。若在普通上纪录处 $A=R^{o(1)}$ 且有预测差，[正曲率概率](speed/probability.md)将需检验的精度区间压至 $1\ll tX_R\le H$，其中 $\log(A^4\log^{3/2}R)\ll\log H\ll\log R$。两处远小于均取比值趋零。

若还满足 $X_R/R^{3/2}\to\infty$，可在任意固定倍数盒内以 $p_i\le T/X_R$ 独立抽取各点，给出精确自旋。由[真实稀疏钉扎](posterior/pin.md)，任意归一线性读数的最佳预测与用被抽中自旋作固定系数线性预测之差趋零。推导由[高次谐波矩](posterior/harmonic.md)、[反射平方和](posterior/reflected.md)得到[有角误差的报告](posterior/angle.md)，再以[局部替换](posterior/local.md)去掉角误差。精度或抽样密度的常数 $T$ 均须先固定。

[整表误差](posterior/trace.md)同时控制全部点的后验均值与协方差。[自适应取样](posterior/adaptive.md)可交错读取真角度及高斯报告，保留每点允许的概率上界和总精度限制。给定抽到的集合，[顺序揭示似然](posterior/likelihood.md)及[随机子图](posterior/subgraph.md)给出全部角度律的总变差近似。其二体作用用 $P=\operatorname{diag}(p_i)$ 和全盒核 $(I+GP)^{-1}G$ 在抽中点上的限制，允许非对角系数有两种符号。

* [跨区信息](posterior/mark.md)及[平方泡图过大时的似然涨落](posterior/fluctuation.md)给出相应的熵和分布公式。[辅助高斯场](posterior/latent.md)可同时生成抽中点的角度及[全盒高斯报告](posterior/joint.md)，误差按联合总变差计。极点内还有相对[平方范数逼近](posterior/square.md)。
* 若同一列有整面预测差，可在更高精度上改用[单点函数的方差比](posterior/reveal.md)检验。沿[整条观测历史](posterior/hazard.md)，达到高响应的概率下界可保留到接近 $R^{-2}$。对[相隔一定距离的逐点揭示](posterior/clock.md)，能先固定典型的抽点时钟。

[增长精度的曲率](curvature/README.md)加强了上述必要概率，还给出整盒接近失效的范围。记 $\Gamma_R=A^4\log^{3/2}(2+R)$。在相同的普通上纪录处，如果 $H\le R$ 且 $H/\Gamma_R^{10}\to\infty$，每点精度 $H/X_R$ 下的[真实报告与匹配高斯](curvature/power.md)总变差趋于一，不用 W。另一方面，在 W 下，给定非均匀点权且[球质量具有大于二的幂上界](curvature/border.md)，充分小的固定倍率精度仍有高斯比较。整盒能够区分两种输入，与一个固定磁窗能否获得额外预测增益是不同的问题。

## 连接独立样本

沿 $X_s/X_R\lesssim(s/R)^\eta$（$s\le R,\ \eta>1$）的高斯极限列，可以同时在多份样本之间加空间不均匀的弱铁磁边。要求高斯响应距极点有固定余量。

* 当层间强度上界矩阵的平方和有界时，[所有新增有向边的重数](coupling/link.md)在总变差下由独立 Poisson 圈生成，即使二圈数不紧。还可在[层间净流](coupling/response.md)上加入缓慢变化的转角。
* 若只要求该矩阵的算子范数有界，[逐层展开](coupling/network.md)仍给全部固定阶磁矩的一致高斯近似。允许层数任意增长，二点误差取算子范数。这里没有把弱层间耦合代入原三维格点的固定强度内边。
* 在有限图上也能[将不同副本的指定点认成同一点](coupling/identify.md)。首达反向使每个负荷位置只付一次，由此对认点后的配分给出行列式上界，对已归一的磁响应给出只走非对角配对的级数上界。只要求相应级数收敛。

在真实稀疏钉扎的假设下，取固定整数 $d\ge2$，令 $C=P^{1/2}GP^{1/2}$。当 $(d-1)\|C\|$ 距一有固定的下侧余量时，[角度密度的 $d$ 次幂积分](coupling/power.md)与 $\det(I-(d-1)C)^{-1}\det(I+C)^{1-d}$ 的比值在抽签下平均绝对误差趋零。[相认副本的和与差](coupling/difference.md)给出按密度高次幂加权的条件磁响应。若 $(d-1)\|C\|$ 的下极限至少为一，[扣除二圈后的对数幂积分](coupling/edge.md)必须趋于无穷。还没有在极点上排除这种发散。

对同一份图内的[镜面弱连接](coupling/reflection.md)，将给定真整面的矩表作平方迹，便可回到独立副本。由此得到[给定全部过去的稀疏角密度平方积分](coupling/conditional.md)。记 $M(x,y)=G(x-\vartheta y)$、$L=P^{1/2}MP^{1/2}$，极点移至 $\|C+L\|=1$。在离镜面有固定宏观距离的长方体内取等强度，先放大盒子再接近此极点，[穿面净荷](coupling/flux.md)经缩放后必须趋于双边指数分布。这一读数涉及实际新加的镜像边。

下面的有限图和单尺度补充估计不作为上述归约的前提。

## 一条普通开迹

取零场铁磁 XY，$z_x=e^{\mathrm i\theta_x}$，$G_{xy}=\langle z_x\bar z_y\rangle$ 为点积核。固定同一非负窗 $f$，$V=G_{ff}$，$m_x=G_{xf}$。四阶量取
$$
 D=V^2-\tfrac12\langle |z_f|^4\rangle=-\tfrac43\kappa_4(\Re z_f).
$$
在[单窗四阶判别](../os/gaussian.md)下，一个固定宏观正窗的 $D/V^2$ 有严格正上极限就足以给出非高斯重构子列。

1. Ising I 的[有限图证明](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/FourPoint/Finite.lean#L201)分开使用[搭档选择](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/support/NonGaussianQFT/Current/Hit.lean#L165)和[命中代价](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/support/NonGaussianQFT/Current/Cost.lean#L178)。第一步在四臂处换回一对源且不改已查边，第二步把单流分量与独立双流分量的命中交给接通质量。对 XY，[双副本开迹](../ising-i/trace.md)已给一访和二访，但[同图重配](../switch/identity.md)读出的是端点分割分歧。单个配对的[完整相交](../loop/obstruction.md)也不能统一计费。
2. [停时标记](competition/stop.md)在普通有源流的开迹上读取剩余二点响应。给定标记位置 $x$，在响应首次降到阈值时改换终点，取代逐样本选择搭档。[极小权与势比较](competition/bubble.md)在较早停时保留仍未停的点，给出任意有限图的同窗单泡下界，代价为[混合命中](../ising-i/mixed.md)的质量 $H$。没有假设两条共享物理流的分支独立。另有[正容量](competition/capacity.md)和[两个独立终态同时损失](competition/independent.md)。共同损失点不一定在开迹上。
3. [沿时间积分](intersection/response.md)把下降的一部分直接交给 $D$。对局部余项只需估计 $H_{ij}(y)=\langle z_i z_j\bar z_y^2\rangle$。这里 $H_{ij}(y)$ 有端点下标，与混合命中 $H$ 不同。结合[单点附近的一访估计](../large-charge/nearleg.md)与[荷比](../large-charge/chargeratio.md)，得到[同窗下界](intersection/record.md)及[三处分离磁窗](intersection/separate.md)的版本。

## 临界尺度

在三维最近邻 XY 的自由磁化率阈值 $\beta_\chi$，先固定几何再取自由穷竭。令 $R=2^n$，$X_R=\sum_{|x|_\infty\le R}G_{0x}$，$w_i=2^{3i}\langle z_0^2\bar z_{2^i e_1}^2\rangle$，$V_n^2=\max_{i\le n}2^{-2\eta(n-i)}w_i$，$d_s$ 是半径 $s$ 的等权窗的 $D/V^2$。若 $0<\eta<\sigma<1/2$ 且在该半径
$$
 X_s\le C_0(s/R)^{3/2+\sigma}X_R\quad(1\le s\le R),
$$
则
$$
 d_R\gtrsim (1+V_n^2)^{-(3/2-\sigma)/(\sigma-\eta)},\qquad
 d_{128R}\gtrsim (1+\sqrt{w_n}V_n)^{-(3/2-\sigma)/(\sigma-\eta)} .
$$
这些下界没有使用荷二总和也在该处创正增长纪录的条件。若所有极限都为高斯，则沿每一列这样的半径 $w_nV_n^2\to\infty$。尚须排除这一发散，也尚未证明普通增长指数一定严格大于 $3/2$。可与[同步增长区间](../large-charge/shellinterval.md)、[荷二增长判据](../large-charge/chargecriterion.md)和[三荷边界](../embedding/association/third-boundary.md)对读。

## 首根与时间势

[增加单边时的首根及随机删环](zeroedge/README.md)给出任意图的补偿比较、两端间已有旁路时若干加边的严格单调性，及要求所有留数同号的反例。一般 XY 增边的首根单调性仍开着。删环后的四阶亏损涉及响应的二次跳变率，已得到两种充分条件和一项指定轨迹上的分离例子。

## 球面模型的二荷纪录

在三维偶周期磁化率端点，令 $b_R=\langle z_0^2\bar z_{Re_1}^2\rangle^{1/2}$，$z=s^1+\mathrm i s^2$。任意固定有限 $N\ge2$ 下，[角流比较](twoplane/current.md)给 $b_R\ge R^{-2-o(1)}$，所以 $R^\rho b_R$ 在 $2<\rho<3$ 时有正下密度的二进历史纪录。[普通二点与二荷比较](twoplane/regular.md)在更一般的向内幂界下取得普通磁化率增长、三点平均下界及普通桥的时间尺度 $m_R=R^3 b_R$，均不使用磁场 Wick 假设。[任意弱腿](twoplane/weak.md)在终点求和的胞内也有该时间单位的全阶矩。

[切口试验](twoplane/cut.md)在真实跨盒桥上选一个时间点，只对它以前的路径加势。[对数预算](twoplane/budget.md)还须给出单段保留率，并处理 $m_R$ 增长指数到二的情形。[逐点计数](twoplane/poisson.md)刻画不接报告的路径，三、四分量下给出[真空磁矩集中](twoplane/quiet.md)、[单弱端的报告熵](twoplane/entropy.md)及[同点切口的两条臂](twoplane/double.md)。后验物理矩仍包含接入报告的路径。

[在切口后接入可缩小的磁窗](slow/window.md)在 W 和内外宽纪录上允许用一根远腿。无旧势时，每次按切口的实际响应重新定标，固定倍率缩窗不改变主阶质量和前侧一访，短段得到固定的正损失，长段保留率有 $O(1/k)$ 上界。尚缺旧筛选下的相对比较与长段指数。

[以大圈的出行代替跨盒桥](slow/root.md)给出同根闭桥的首越总量下界。任意筛选历史下，开桥和闭桥在内盒的全时长固定阶矩都只需付筛选概率倒数的任意小幂，尚不能逐段重用。

参考核中，[球内的比较](slow/ball.md)允许外部保留任意旧势，直线高度的新势把相对质量压至 $C\sqrt{X_r/X_s}$。[两枚可移动的时间标记](slow/two.md)把这一估计带回固定段数的格点试验。若 W 且时钟增长指数小于二，则必须有正密度的失败段，其相对任意旧端点的质量都有定量下界。尚须处理段数增长后的旧势。

只读[磁布朗报告的长度](slow/length.md)时，全部宽纪录都能保留多项式稀少筛选的相对质量，包括[指定臂和实际势](slow/radial.md)。在 W 下，对[多项式筛选后的同一张余图](slow/sheet.md)，两张平行薄片在绝大多数所选尺度上仍有可比的磁协方差。此处没有把原图的反射正性直接用于余图。

若只留原质量的任意固定负幂，[同一末图的局部时间试验](slow/visit.md)仍在绝大部分所选可积纪录上以固定概率通过。证明用[均值扣除后的长乘积](slow/center.md)及[同一胞的两枚二荷](slow/double.md)。末图允许再给出平面振幅。这里的磁桥在余图上新开，尚未将这个结论用于给定历史的原桥后段。

[壳间净荷](replica/transport.md)对[单轴删除的条件漂移](replica/eraser.md)及[不同时间段的实际删量](replica/ordered.md)分别适用，后者允许内外壳区间重叠。再由[偶极的高次角谐波](replica/harmonic.md)与[同一图上所有远层旧势](replica/remote.md)，在多数内层的条件 XY 图中新开磁桥，即使带上全部更远的旧势，仍保留常数级局部试验。

[主动臂的逐层删圈](replica/packet.md)允许按完整终层轨迹选取删圈历史。给定同一张主动平面图，在[前缀之前和之后](replica/between.md)多数内层的局部普通桥都保留试验。另有[带荷双图](replica/charged.md)的任意阶切口，时钟不同。

也可[把被动臂固定到底](slow/pair.md)，只给主动臂一次选择体积窗的自由。在这张余图上，[开迹的访问矩阵](slow/row.md)迫使弱终端的分布不能集中在一个向外转移概率大的小集。仍需将开迹与普通桥一访接合。

[有界窗上的变分](slow/minimum.md)把点态下界换成固定磁能量的窗在自身低权处保留占时。[一访消失时的独立性](replica/orthogonal.md)在 XY 角图上可以把同窗一访传给两种窗的混合一访，但还要所用窗的四阶亏损趋零。

[高斯磁窗的回归](arrival/gaussian.md)适用于任意 $N\ge2$ 的有限零场球面图序列。只须一枚非负磁窗第四亏损趋零，它在其它磁窗中的线性投影就与全部剩余部分独立。对 $N=2,3,4$ 加上两块振幅的 FKG，得[混合一访](arrival/regress.md)。两窗有一枚高斯、二荷探针有界时，任一窗的自配一访趋零就会迫使混合一访趋零，容许另一窗有任意的高度和空间支集。 任意固定有限 $N\ge3$ 还可用[大实场的二次型](larger/high.md)及[正交场下的高斯行](larger/line.md)来[重新二分](larger/divide.md)。若所有弱端的逐点下解失败，必有二荷方差在一类实场下至少按场强平方增长。[实场下的横向核平方和](larger/transverse.md)让 $f$ 自身高斯时的混合一访适用于全部固定 $N\ge3$，这里需要普通二点的加权平方和有界。

[同一个终窗上的所有弱端](arrival/subset.md)给出前一变分判据所需的常数级结论。$N=2,3,4$，原窗 $F$ 近高斯，二荷有界，将一访更新 $g=T_v F$ 删去任意小磁范数的一部分，可得 $p=g\mathbf1_S$ 满足 $T_v p\ge c p$。若原窗自配一访有正下界，$p$ 与原窗仍有固定重叠。任意弱端连到 $p$ 的桥，平均在 $S$ 内花固定正量的实际时间。尚须把一阶矩落到有界损失上。 在[平面角图](arrival/damped.md)上已经完成这一步。在选窗之前按初图预留逐点分母，并剔除删圈误差大的行，即可得到同一个终窗上的固定概率。应用于球面模型的条件角图时，近高斯等输入也要在该角图验证。 [三、四分量的同集计时](armmass/common.md)保留一访更新的绝大部分磁范数，并在同一集合上给出所有弱端的固定概率。

已有一个不需要振幅格条件的版本。[横向实场下的增长](larger/ward.md)和[一条路的三访](armmass/cycle.md)经[少量额外磁源](armmass/extension.md)合并，得到[任意有限分量的弱端概率下界](armmass/uniform.md)。只要求初图 $H(v)^2=\sum v_i v_j G_{ij}^2$ 有界和原窗近高斯。计时只用选中的点集，允许在任一预先指定的集合中选择。对 $v$ 处于二荷自然单位而 $b_R/g_R\to0$ 的尺度，$H(v)$ 仍可能发散。也可完全去掉近高斯假定。$G(F,F)=1$ 时，在任意指定计时集上的[一访正下界](armmass/project.md)和 $H(v)$ 上界已能用[三个零向量](armmass/triangle.md)重选终窗并同时照顾所有弱端。若想只用二荷费用，[终窗交换](larger/endpoint.md)给出另一种二访估计，其中的额外矩条件可由[非负物理量的磁源比较](armmass/imaginary.md)去掉。另见[三枚零向量的极化](armmass/polar.md)。仍需相应的选窗条件。[大实场下的二次增长](armmass/quadratic.md)在高斯窗上可定位到[一访乘积的奇异点对](larger/pair.md)。这些点对仍受[初图二荷核](armmass/transverse.md)控制，因而有一致绝对连续性时可排除这种增长。

直接用两图行列式可大幅减弱假设。[任意平面角图](arrival/finite.md)上只需普通自配桥有固定比例的有界损失。[三、四分量物理图](armmass/physical.md)只需二荷有界和自配一访有正底。两者均不要求高斯性，可把原磁窗 $F$ 限制为一枚自配磁能量仍有正底的窗 $p$，使任意 $w\ge0$ 连到 $p$ 的普通桥均以固定概率花足自然时间。平面版给出更一般的逐行式，可直接用于[所有分量的条件角图](slow/visit.md)。计时区域为整份原速率。[按最后一次铃响逆向续桥](replica/renewal.md)把指定终点的损失写成整段正项乘积，所有层共同使用同一条真实路径。[随机平移高度层](replica/floor.md)保留一个中心，参考过程中的逆向增量有平方根下界。[逐点逆扫](armmass/sweep.md)则把条件转为余图中后续磁行的低尾。还可[逐层变更切口权](replica/gauge.md)。加同高度势后总预算有常数上界，缺口转移到重访较低高度的切口。在[真实穿越的带算子](replica/passage.md)中按只经过一次的高度数加权，得到跨全部带高的可和界。[锁住局部格胞的纵向磁化](armmass/fence.md)可用外邻的普通响应上控，外部半径导数由实际余图的二荷一访控制。

对确定的 XY 图，[一枚圈的三次切口](slow/circuit.md)还可为这个非线性映射给出本征值下界，分母是检测区普通二点矩阵的平方迹。

沿[删圈同时增加终端权](replica/advect.md)，同窗二点保持鞅，不同窗的二点为上鞅，同轴高阶磁矩为次鞅。

另在确定 XY 图上，若一份磁窗有常数级的一访且二荷方差有界，[真空圈三访](slow/normal.md)已有严格正的下界。证明在三访消失时把振幅差推成正态，再由带桥后的一份正平移与磁窗尾部冲突。尚须处理上一本征值式中的平方迹。

[树图上的弱端结论](slow/tree.md)已去掉普通二点平方迹的假设。在有一访下界和二荷方差上界时，能选同一枚终窗，对所有非负弱端给出常数级的一访。证明把同一圈的三次时间写成二荷矩阵逐项开根以后的三次迹，再用导数的两个方向给出本征值比较。任意图有三条弧同过一点的精确公式，树的共同分支点在一般图上没有直接对应。

不过，[沿一访映射更新终窗](slow/rayleigh.md)可以严格降低一访与普通磁方差之比。两点 XY 图已给出反例。

[两种角谐波的限制](slow/phase.md)给一个严格门槛。若新终窗的一访趋零，同窗磁平方与二荷的投影比例至多 $343/500$，另有[按两套开边的正交限制](replica/azimuth.md)。[牛顿核的平滑投影](slow/projection.md)可超过这个门槛，在所列尺度中多数层的主动臂前缀图上可再做一次终窗试验。仍未得到任意弱端的统一结论。

若四个二次和四次读数同时指向一个定长复数，[定长窗的一访](slow/rigid.md)给出一份非线性下解，对所有非负弱端的一访下界可取任意小于 $1/4$ 的常数。

在可积牛顿尺度，[平面自旋的经验分布](slow/empirical.md)可同时读固定的普通窗、真实二荷及其平滑近似。失效概率可压过任意预定的多项式筛选代价。

[在条件角图里选取大平方](slow/rare.md)使多数可积牛顿层的同一批小盒在所有主动前缀上同时满足定长窗的四项要求。每张前缀图因此有一个终窗为所有弱端提供固定比例的一访。[保留一部分普通终窗](slow/loss.md)还可取得常数级的真实时间损失。这里仍允许去掉按该窗自身测量很小的部分，未证这部分对原主动端也小。

对[两个任意弱端的原桥](slow/direction.md)，若两端先接入修剪后的定长窗，响应的乘积不小于端到端响应的固定倍，则原桥以固定概率让该窗的磁方差下降固定比例。还可用[不修剪的四腿、六腿比较](slow/whole.md)取代这一条件。[两张不等角图的 Gram 比较](slow/domination.md)在同一修剪下控制全部后续余图，并给出大剂量的平方根衰减。尚需把原路径逐层筛选的几何条件传给这里的两端比较。

[嵌套角图的正弦比较](slow/nested.md)把一个混合行列式的平方控制到弱端响应的下降量乘同号四腿项。若两份普通端点满足所列逐层行和条件，可推出含旧势的 $C k^2\sqrt{X_r/X_s}$ 保留率上界。行和条件尚未解决。 [线链](armmass/chain.md)表明单时刻比较一般不能直接用于按各终点选取的时刻。[树上真实桥的分枝公式](armmass/branch.md)还给出[均匀叶窗的反例](armmass/leaf.md)，原图的逐行响应全部可比。 仍能在[同一个删圈报告空间](armmass/earlier.md)处理任意终点各自的停时，右端取两个停时中较早的核。

沿已有势，[更新一份参考窗](slow/adjust.md)可在单段中免除行下界。三、四分量的[两份真实角矩比较](slow/matter.md)还能先积分振幅，允许物理单点势，尚须补偿相应压强。[无根圈的定和约束](slow/signrow.md)把固定振幅 XY 图的删圈误差改为只用二荷行和的估计。

[上方半盒只用一个泊松剂量](slow/dose.md)时，时钟上指数小于二迫使一批中间剂量对全部更小剂量都有强于平方根的保留率下界。于是旧时钟在切口测度下有形状参数小于 $1/2$ 的 Gamma 矩母函数上界，也允许把任意局部的剂量降低固定比例。

对受筛选的切口，[跨尺度同一余图的磁窗方差](slow/energy.md)给出尺度平均的指数尾。可按完整历史再挑一对前缀，在这一份余图同时使用全部内尺度。该上界尚不允许逐个尺度重新挑选前缀。

若普通盒和在向外的尺度上有严格小于二的幂界，[非零和磁窗的带内算子](slow/strip.md)也有方差单位的衰减，可在不同真实镜面上同时检验低频磁读数。该假设比只限制实际时间增长指数更强。

借助[一条正射线上的压强](slow/pressure.md)及[带内的任意测试向量](slow/kernel.md)，在 W 和普通二点向外可和条件下可使中心化磁多项式的整带算子范数趋于零。用[移动镜面](slow/march.md)可在多数层给出真实桥保留嵌套前缀筛选后的相对磁矩。

[到带前的全部真实前缀](slow/return.md)也可得到当前图磁矩的恢复，允许停止规则依赖已读路径。这里须保留内窗普通二点的向外衰减和外桥的相对质量条件。

[首次入带为止](slow/entry.md)可去掉普通二点向外求和的假设。在距内窗 $L$ 前，真实末图磁矩的条件均值偏离初值的概率至多 $C_M(s/L)^M$，其中 $s$ 是内窗尺度。加上内窗四阶亏损趋零，用[一枚混合二荷的下界](slow/angle.md)转回当前图，另付 $O(s/R)$（$N=3,4$）或 $O_\eta((s/R)^{2/3-\eta})$（$N\ge5$）。

对可积二荷纪录，在一侧保留幂次间隙并允许多项式稀少的真实筛选，[稀疏两窗展开](positive/sparse.md)给出[一枚真点和磁窗的一访恢复](positive/front.md)。在牛顿核与相应的振幅假设下，可在选定余图上对任何活动端下界一条新桥的盒内总时间均值。

[每块固定一对标签](replica/anchor.md)去掉了一访恢复中的二荷比条件。另有[真时间的二阶矩](positive/trial.md)，在 $m_r=r^{2+o(1)}$ 的牛顿可积纪录上，任意看过旧前缀才选取的活动端，通向内盒的一条新桥都有固定概率在盒内停留至少 $c m_r$。

[直接在余图上做稀疏乘积](replica/carrier.md)则允许宽纪录，保留 $g_r/b_r\le (L/r)^{1/100000}$，$L$ 为到旧桥所在半空间的间距。这里一访的恢复不要求 W。

进一步用[新桥的真实时间估计](replica/relay.md)控制跨块的双标记，宽纪录也不再需要荷比条件。此为同一开侧留桥的结果，尚未约束新桥经过之后的筛选。

[两组真点的有序二访](replica/crossing.md)及[两枚点标记的比较](replica/pivot.md)给出[宽纪录上的全部固定阶时间矩](replica/wide.md)。在有幂次间隙的旧桥筛选后，对任意新端窗保留原桥质量的完整因子。

对[跨盒旧桥的一个前缀](replica/continuation.md)，在首次进入距离内盒 $L$ 的半空间前，可在余图任择新起点到局部磁窗。只要 $r\ll L$，新桥有 $m_r$ 级时长的固定概率及所有固定高矩，按原桥计的[例外概率](replica/retention.md)至多 $C_\epsilon(r/L)^{1-\epsilon}$。对[带势切口](replica/screen.md)也能保留这个检验，但目前 $L/r$ 仍发散。

[单轴末图读数](positive/axis.md)和[在途的普通桥](positive/crossing.md)可以免去对随机到达点的枚举。对[终点在内盒的原桥](positive/landing.md)，在首达邻近的平面以前，盒内真实时间的条件均值以高概率全程有 $c m_r$ 的下界。内端用可积纪录，外端用宽纪录，不要求 W。

[任意较小尺度的窗界](replica/collar.md)配合[未闭端的空间估计](replica/oblique.md)允许只在跨盒桥的外半径取宽纪录。在给定停止规则后，仍可同时在未动侧的全部位置上比较一组或两组磁标签。

在 W 的内端牛顿可积纪录上，若外端取宽纪录且普通磁振幅比有正下界，[单远端的零占时份额消失](positive/visible.md)，不再要求两份磁振幅比趋一。

任意固定有限 $N\ge3$，在可积纪录上用[一次多标签交换的辅助窗](plateau/relay.md)，能把[二荷的真实单位指数矩传给任意远的一端](summable/weak.md)。这步的收敛半径只由二荷标准差和真空不等式的常数控制。$N=3,4$ 时真空输入由[小角度旋转](radiallaw/pressure.md)给出。

**全部固定有限 $N\ge3$ 的单远端结论。** 在 W 下，若内端是可积牛顿纪录、任意远的外端是宽纪录，则[单远端的时间极限](summable/outer.md)全是从内终点出发的无限布朗占用，零时间份额为零。用[沿有序壳递增的锥变换](positive/boost.md)，令布朗部分的颜色传递系数任意小，未占时的部分则不变，四标签的稳定性排除留下正的常数项。不要求内外振幅比有正下界。[三、四分量](positive/brown.md)可固定相邻壳的公比。这里没有推出两远端的质量下界或支撑外任一处格步命中都可见。

进一步，对所有固定有限 $N\ge3$，单远臂从光滑内窗到首次实际出盒的[全部格步与停留](positive/cover.md)都受一份普通桥的两倍支配，带一致趋零的加法误差。三、四分量在附加的中间尺度条件下，[外侧真点](positive/shield.md)与[前缀换窗](positive/renew.md)还给出匹配时的总变差收敛。

这还给出[单远臂的实际连续轨迹](positive/curve.md)。给全桥按真实停留定时，在每个固定有限时段上依一致拓扑趋于无限布朗运动，包含首次出盒的时间及停下的曲线。外端可以是任一宽纪录上的真点。

对单个磁窗的亏损趋零时，[同窗一访的全程预测](positive/lift.md)可把每个停时的误差控制到末图条件均值与一项方差正部之间。三、四分量在所列终态及时间矩条件下没有这项方差余量。

另一项常数级检验来自[小占用真空圈](cascade/tiny.md)。若 W 且出现可积牛顿纪录，小圈总占用的方差仍趋向正数，同圈平方和却趋零。相应的[正谱和独立分色](cascade/spectrum.md)与[逐圈揭示的鞅](cascade/thinning.md)量化了必须由不同圈共同承担的涨落。

对远处的磁矩，[扣去整枚圈时的响应](skew/drift.md)在极限中全部来自小圈，[只补入同色振幅再重抽符号时的响应](skew/quenched.md)却在小圈上消失。若能在加权平均下用后一项控制前一项，即可排除这里的高斯反设。[按每枚圈独立选色](skew/selector.md)可将比较改成开桥的可识别性。对[单轴振幅给定后的符号图](skew/edge.md)，在自然时间的倒数这一量级略微削弱边强，磁矩趋于不变。另有[未读位置的键预测](plateau/unread.md)。有限图上不需 W 也有[单轴符号](skew/reset.md)和[两轴角图](skew/planar.md)磁矩对稀疏删点的稳定性。给定单轴平方振幅后的[条件键能差](skew/count.md)可读出放回路径后的带权步数。另见[附加磁势下的端点比较](plateau/mass.md)与[多轴合并到同一噪声的熵估计](cascade/addition.md)。

若两处内端的一访比趋零且相互匹配，[同一弱桥上的两次计时](positive/nested.md)给出二访的极限。两种尺度上是否完全没有可见占时的指示几乎处处相等。

[镜像前缀的双侧测试](slow/factor.md)允许 Hilbert 单位球的内积，且选较宽的对面终窗时，对换端密度本身得到 $O(s/L)$ 的二阶矩。

在 $N=3,4$，[磁窗标准差沿真实桥的总变差](slow/variation.md)可用同点三荷和端点项控制。若实际时钟增长上指数 $p<3/2$，则宽纪录处一条跨盒桥全程对充分小内窗的费用趋零。允许从任意侧进入内窗。在[同一条桥的末图磁能量](stair/energy.md)中，两枚时间标记再接一条普通桥可按二荷二点付费。[读完后再选探针](stair/adaptive.md)至多付对数幂。

**可以同时选时段和空间集。** 对 $N=3,4$，真实路径的[末图磁核在占时上的算子范数](arrival/pathnorm.md)在边长 $d$ 的盒上至多 $R^\epsilon d^{(p+(x-3)/2)_+}$，在单张面片上指数再减一取正部。$p,x$ 分别为实际时钟、磁盒和的上增长指数。除任意负幂的例外，同时适用于扣除任意前缀、两外段或一段中段的图。高矩用三实色，取最大特征向量后只需分离的时间标记。

**任意固定有限 $N\ge3$ 的分离与算子上界。** [同一纵轴的分离高荷](armmass/commonthird.md)允许各点采用不同次数和距离。由此，[两座分离格胞之间的总质量](arrival/rectangle.md)可分别按各自尺度计费，[任意正整数荷 $a$ 的末图算子](stair/terminal.md)在 $k$ 维格胞上的指数为 $(k+(a+2)(p-3)/2)_+$，还允许非对角元除以端点半径的相应幂。相关的有限图工具有[通过两处的指定链](reconnect/through.md)、[固定接法的单边重数](reconnect/edgecount.md)、[偶表交换](stair/even.md)及[三、四分量二荷的独立证明](stair/kpath.md)。

**在首越点附近控制旧路径。** 给高度加独立的指数偏移，[对首越高度求和](arrival/backcone.md)后，可以保留固定比例质量，并让之前所有差 $d$ 的近高步都在距首越点 $O(d\log^4 R)$ 内。另有[一切高度同时成立的覆盖数界](armmass/record.md)，允许薄层由若干分离小盒承载。扰动以后的等高面没有直接的格点反射。

**首达位置的响应仍未控制。** [隔着空带的加权变差](arrival/frontcost.md)把分离格胞估计接到一枚事后选定的真点，但在历史最高层已很近而当前步很远时没有小量。另一条路是比较整桥与两段独立的密度，可[先扣中段](armmass/middle.md)或[先扣外段](stair/outer.md)。有[保留弱端的三荷估计](armmass/seventh.md)、[四分量的两臂比较](replica/pairmass.md)和[任意有限分量的两点直达线数比较](replica/through.md)，还不能将不同时间对的余图放到同一份积分里估计。[长返比较](replica/hook.md)在三、四分量还给出了格点首达附近的时间上界。

在 W 下，[给定真平面后的高斯预测](positive/mirror.md)允许一般 Yukawa 混合，另有[两个正交镜面的乘积测试](positive/corner.md)、[首达前缀的一次投影](positive/port.md)和[根闭迹触面上界](positive/gain.md)。一次投影尚未证明集中于首达位置。

同一分量范围的[局部振幅边缘](slow/marginal.md)沿真实桥的变差在 $p<7/4$ 时对充分稀少的固定格点集趋零。[两枚真实键的比较](slow/edge.md)还可用一枚端点二荷二点上控能量协方差绝对值。

三、四分量的 $p<2$ 情形，[稀疏泊松报告下的条件协方差](slow/covariance.md)可用于[未报告两轴的真实桥](slow/reading.md)。在给定的至多对数多个可积纪录上，任意预定的有界轨迹读数有幂次精度，失败概率可小于任意固定负幂。

[报告密度的相对估计](slow/likelihood.md)允许原读数的密度有多项式上界。用[首末到达之间的复返](slow/erase.md)，可对同图固定条数的普通桥控制单点访问次数，并下界加势后留下的平方半径均值。

[二荷盒平均的高矩](slow/moment.md)对任意分量数都只付一次阶数。由此在 $N=3,4$ 可将上述局部振幅控制推进到 $p<2$，且对[对齐边界及任意未动内盒](slow/boundary.md)一致，允许普通磁化率盒和的上指数为二。

把[低相关磁窗的联合配分](slow/array.md)放进[远半空间比较](slow/half.md)，用固定倍率空带，在 W 下甚至可给[同一余图中的一列前方磁窗](slow/sample.md)排除正比例的异常尺度。允许筛选质量只有盒径的负幂。尚不能在每层重新选择前缀。

**三、四分量可分尺度选择前缀。** 把[剩余配对全部求和，逐次去掉已经越界的事件](arrival/monitor.md)，再对照两块的外侧振幅，[前方一列磁窗](arrival/scout.md)在各自独立选取前缀时仍有高斯矩。允许同一读取过程上的任意时刻，保留多项式稀少筛选的代价。需有一张共同分面，尚未处理所有方向的入盒。 对[可积二荷纪录上的局部时间](arrival/survey.md)，可以完全去掉留侧条件，甚至允许先前走过观测区。在每张当前图上以同一磁窗新开桥，均有固定质量花费自然尺度的时间。此处保留常数倍，没有得到未改图的精度。

**允许各尺度靠近同一个终点。** 在普通二点满足向外条件的尺度上，[把异常事件和它的镜像同时施加](arrival/mirror.md)，反射平方在每次越界后必须下降。于是对应前缀只需停在 $x_1\le-As$，就能检查 $|x_1|\le s$ 的中央磁窗，仍有任意负幂的多尺度联合尾。这里用到同一法向和未动半空间，尚未放到六面同时接入的任意余图。[普通背景](larger/ordinary.md)和[相隔两处的真点](larger/axial.md)可分开估计。在[整带谱条件](larger/spectral.md)下有[二荷一访的下界](larger/wall.md)，包括 $b_s/g_s$ 有正底时的相应纪录。小比值时的[正参数配分条件](larger/activity.md)还未证明。[六腿的一次直接互配](reconnect/linkcost.md)只处理没有额外背景的情形。

[异时刻的真磁矩](slow/report.md)与[真实桥到达镜面的概率](slow/face.md)进一步适用于三、四分量的单侧泊松报告。由[分离各档的高阶荷表](slow/tower.md)可对[每层各选一个时刻](slow/band.md)，除去小比例的层，在本层对侧的指定自然剂量下，真实桥的平均占时可任意小。仍需处理更早的多片势。

用[振幅在远半空间的预测](slow/power.md)，还可把三、四分量中多项式概率的任意报告事件，转换成低侧固定稀疏集上全部振幅边缘的双向相对熵上界。若时间上指数小于 $3/2$，允许在低侧保留自然时间量级个预定格点。

[单点高阶球谐的预测](slow/quartic.md)允许同侧有固定多个普通磁窗，给出对远半空间的二阶范数上界 $C b_R^{m-1}g_R^{-(m-2)/2}$。三、四分量中还可由三、四次球谐读取留一桥后的振幅协方差。

若三荷在普通磁窗上不可见，[隔级的根式交换](slow/skip.md)迫使 $C_3g_R/C_2^2\to0$，$C_j=\langle z_0^j\bar z_{Re_1}^j\rangle$。此时[真实中间层上的预测](slow/layer.md)与所有普通磁多项式渐近正交，但预测模方对层上高斯场给出显式的四次偏置。

[三色以上的联合磁链](tensor/apply.md)在这些宽纪录及磁四点 Wick 反设下，给出一组混色二阶球谐与任意磁腿的全部分离连通式。每个二次标签只要留在含磁腿的连通块里，贡献等同于 $\alpha :X^{\mathsf T}TX:/2$。在普通与二荷二点的单位轴值规范下有 $1/2\le\alpha\le1/\sqrt2$。纯二荷部分仍可有额外分量。对一条普通桥，利用不同颜色可直接读出少于 $N$ 枚的交替标记次序，更高阶还要处理余图项。

[大纵场下的平方涨落](longitudinal/variance.md)给出上增长指数超过 $3/2$ 时 W 的一项检验。在相应纪录上，按二荷单位定标后，两条横轴的平方之差在极限中的方差不随磁场强度 $t$ 变化，两者之和的方差则必以严格正的系数按 $t^2$ 增长。[振幅预测](longitudinal/learn.md)进一步表明，在任意正交两块中，只要纵场在每块都有非零投影，同一幅平方振幅就必须分别读出两块沿各自场方向的磁涨落。条件均方误差至多为 $O(t^{-2})$。这里先取格距极限，且场是有限磁窗倾斜。

[两横轴的方差比较](crossaxis/README.md)在若干有限图上成立，包括含临界边强的六邻接树、满足文中强度条件的任意分支树与二端网络、球面热边的树，及由少数公共向量产生的图。一般图上还有单点版本。尚无适合整格的统一常数。

[给定振幅的横向响应](longitudinal/response.md)计算了纵场所在块内任意受控窗 $h,k$ 的横向条件二点。大场中乘 $t$ 的涨落有界，其在纵向高斯场上的投影有势 $(Gh)(Gk)/(Gf)$。由此得到条件横向四阶亏损和条件纵向方差的下界，后者按每条可用横轴分别贡献一个高斯平方。

[条件角图的纵向误差](longitudinal/conditional.md)扣去一份显式的横向高斯平方后，在矩意义下与全部受控横向磁窗分解。由此得到[先给振幅再换场](longitudinal/change.md)的极限。先用 $tX_f$ 抽表，保持该表把条件角图的场改为 $tX_F$，$0<c f\le F\le C f$ 在场支撑上成立。沿 $t\to\infty$，磁化除以 $t$ 仍给 $p=G*f$，条件纵向协方差趋零，横向协方差变成 $(I+G(F-f)/p)^{-1}G$。这些结论适用于任意固定 $2\le d<N$ 维的纵场所在块。

[纵向方差的余项](longitudinal/remainder.md)给出与下界配对的上界。条件纵向误差乘 $t$，其方差超过各条横轴 Wick 平方贡献的部分，仅由二荷场中与磁平方正交的纯张量方差控制。对一维块也适用，允许沿任意紧支窗取纵向误差。

[角流的双角展开](rotation/current.md)给[条件横向二点](rotation/projection.md)的首阶误差一个精确等式。右端为[逆核中的跳跃积分](rotation/energy.md)。单一 Yukawa 核（包括牛顿核）上它为零，首阶涨落只有纵磁投影。[再放大一次](rotation/rate.md)后仍有有界二阶误差，扣去[磁二次投影](rotation/wick.md)和[源端计数投影](rotation/noise.md)留下[同样的平方等式](rotation/balance.md)，只含未识别项。[源端匹配](rotation/matching.md)给出条件纵向方差和配对概率矩阵平方的有限图关系。

[纵源全部开链的时间误差](longitudinal/latent.md)用同一张振幅表预测由场源接出的总时间。走完这批路再在余图上抽零场自旋，原纵轴也成为可用的高斯磁色。未观察的块若有 $d$ 维，方差下界相应含 $d$ 份 Wick 平方，超过此值的部分仍只由纯张量余核控制。

[同号卫星插入](frequency/permanent.md)给纯二荷矩的永久式上界。在可积纪录上，[张量余项](frequency/residual.md)因此具有零点附近的指数矩，扣除磁 Wick 平方以后与全部磁场在概率律意义下独立。此处的指数矩结论只对连续极限，尚无任意实剂量的可积性。

**三、四分量已有格点小实剂量。** 对任意有限零场铁磁图和非负权 $h$，无迹矩阵 $\sum h_i(s_i s_i^{\mathsf T}-I/N)$ 除以其任意一个非对角元的标准差以后，有[统一指数矩](radiallaw/pressure.md)。证明在两轴同时受压的场中控制这两轴的混合二阶矩，再对所有分量作小角度旋转。任意固定有限 $N\ge5$ 得到同一充分条件，尚缺受压时的比较。

对全部固定有限分量，三维可积二荷纪录上已有[一盒实指数矩](radiallaw/charge.md)。证明在实二荷场下使用不要求荷配平的标号交换，对有限组矩的微分作一致估计。再用[分离多层的实指数](radiallaw/shell.md)，每层都能取到相同的小剂量，层间距可依赖层数。有限图任意权另有[删量后的方差上确界及互异圈判据](radiallaw/envelope.md)。

[固定数目的同号远腿](radiallaw/remote.md)可以同时带进一盒实场。对镜像的两盒[沿相反方向放大荷](radiallaw/pair.md)，还可在同点外二荷上节省 $b_s/g_s$。在磁高斯的假设下，[按真实弱臂质量归一](radiallaw/source.md)的普通磁源只需最低阶系数。

两端均取可积牛顿尺度且磁振幅匹配时，[外侧同一真点的两枚远腿](radiallaw/point.md)还可在原分母中再乘一次外侧一访比 $c_s$。内侧的[另一种留点比较](radiallaw/endpoint.md)不要求标度极限。

仍按这个分母，[双接入后的磁矩与被动记录](radiallaw/pin.md)、[同点直返的时间标记](radiallaw/marked.md)及[三分量的余张量恢复](radiallaw/three.md)给出全部固定有限 $N\ge3$ 的带标记直返及两条接入臂的占用极限，强度为 $\lim c_s/c_r$。这里无权硬命中的额外质量还未排除。

当 $c_s/c_r\to0$ 时，[一窗二荷加真点二荷](radiallaw/joint.md)仍可共同作分母，而且比 $c_s W_w^2$ 小。在整段普通磁振幅相合时，可取[两荷响应极大](radiallaw/extreme.md)的一处尺度研究接入与直返的比值。

现在可去掉接入质量是否比直返大得多的分支。在 W、$r\ll s$ 为可积二荷牛顿纪录、$sg_s/(rg_r)\to1$ 时，[内窗向真外点接入](radiallaw/bound.md)有 $\langle z_{p_r}^2\bar z_w^2\rangle\asymp b_s^2/b_r$。若上界失败，[多枚同号真点](radiallaw/pick.md)、[两臂一访](radiallaw/linear.md)、[二访及余图](radiallaw/second.md)和[最后标记](radiallaw/last.md)推出一组[有序响应](radiallaw/ordered.md)，与三个分离的二荷标记矛盾。

进而对 $r\le t\le\epsilon_0 s$、中心相距 $s$ 量级的[两头小窗](radiallaw/window.md)，有 $\langle z_{p_r}^2\bar z_{f_t}^2\rangle\asymp b_s^2/(b_r b_t)$，两窗分别按自身普通磁方差的单位取值。这里容许 $c_s/c_r\to0$，还不能确定[直返与接入的精确比例](radiallaw/finite.md)。用[混合三荷的反射上界](radiallaw/moving.md)，在比值趋零时也可把一根远腿外移，误差按预先规定的尺度计。[三个不同尺度的反端](radiallaw/nested.md)则可按两个较近尺度的二荷比之积归一。[尺度表的半正定条件](radiallaw/geometry.md)还限制了外档比值消失的分支。[混合三荷的反射方向](radiallaw/compression.md)以及三分量的[额外标签](radiallaw/spectator.md)和[空间积分](radiallaw/integrate.md)合用后，[中间壳的两臂时间](radiallaw/dualtime.md)还留下一条远臂可见而另一条远臂时间趋零的接法。

在中间尺度看，[收缩的同号磁窗](radiallaw/contract.md)接两枚普通磁腿只有牛顿势的乘积一种形状。同窗出发再回来的普通桥在这一尺度[命中远盒](radiallaw/hit.md)的质量是 $(a/2+o(1))(b_s/b_r) h_B(0)$，$a$ 为上述乘积的系数。若所用的命中矩阵对有号读数半正定，就能比较两个相邻起窗。一般有限图没有这种正性。

若再有 $c_s/c_r\to\lambda>0$，则[平面上的双荷预测](radiallaw/align.md)有二阶强收敛。与根处真二荷比较时要保留归一化因子 $\lambda$，未确定其必为一。

不加正下界仍有[缩窗预测的固定阶矩](radiallaw/patch.md)。当比值趋零，[镜面的横向余项](radiallaw/transverse.md)只剩一个未定的二阶系数。对[整组缩窗](radiallaw/plane.md)该系数形成正半定核，且决定了[两个缩窗与两个普通端的空间公式](radiallaw/space.md)。

[带两个缩窗的普通磁多项式](radiallaw/ordinary.md)确定了一个[实余向量场](radiallaw/vector.md)。它给定全部磁场后的均值为零，二点为确定核，缩窗无迹张量在二阶意义下恰等于磁 Wick 平方项及该余场与磁场的交叉项。逐轴作 FK 展开时，[余场只能由磁质量消失的块提供](radiallaw/dust.md)。

在[两桥的逐色分类](radiallaw/category.md)中，异色时不会两条都在磁质量消失的块上，且在这种块上的那条[全部宏观时间为零](radiallaw/clock.md)。对三、四分量，若 $c_s/c_r$ 有正下界，[两份逐点和的比较](skew/sum.md)也能排除小块，给出了[平面强收敛](radiallaw/align.md)以外的一条证明。

[缩窗单轴平方在给定绝对值后的涨落](skew/thermal.md)恰为余向量乘磁场的两倍，给定一轮符号开边后，这份涨落的条件均值必须在均方下消失。[给出一枚开块](skew/deleted.md)后，其余同色响应与异色响应条件负关联，因而小块上余向量的系数可以从这一块及其余辅助色的资料中恢复。

**余向量已在上述缩窗极限中排除。** 任意固定有限 $N\ge3$，[从留侧的删圈历史选出三枚内点](radiallaw/choose.md)后，用[两枚远标签的有限点检验](radiallaw/test.md)排除非零余核。由此可去掉余向量交叉项，即使 $c_s/c_r\to0$ 也成立。在比值趋零时，磁 Wick 平方前的系数是否为一仍未确定。

对[一枚正真点与任意多枚负真点](radiallaw/mask.md)，另有保留两根弱臂实际单位的多项式限制。 [两个内点的可见磁势](radiallaw/visible.md)可继续读出[同臂二访](radiallaw/quadratic.md)并约束一次时间常数。 [异臂的交叉约束](radiallaw/cross.md)保留了一张平移正定核。 [任意多枚平面标记](radiallaw/higher.md)借一根实横轴消去了三分量二访的剩余项。 [一端再送远的三访](radiallaw/third.md)把尚存的异常局限到零时间原子。 [一端送远后的整份占用](radiallaw/alive.md)只有无限布朗占用及零测度两种可能。[两端的零时间事件互斥](radiallaw/either.md)，再以[两根弱臂下的磁源系数](radiallaw/difference.md)读两臂占用之差，得[整份联合占用](radiallaw/jointtime.md)。在秩一假设下，若两臂均有时间，其占用条件独立。 [共纵轴的任意多类真点](radiallaw/color.md)也有[多方向磁源公式](radiallaw/copy.md)。 [矩阵势](radiallaw/matrix.md)与[高斯均值配平](radiallaw/magnet.md)进一步给出两根接入臂的联合可见次序，包括三分量。

[冻结重复远标签](radiallaw/relay.md)允许在辅助反端估计中保留真实的接入单位。若有一部分弱臂消失，[同一删圈历史下真点位置的两种分配](radiallaw/screen.md)必须渐近分离。 进一步，[双弱桥的实指数传递](radiallaw/double.md)和[分壳锥场](radiallaw/live.md)在可积牛顿纪录、磁振幅匹配及秩一式下给出 $\ell=c=1$。在真实接入单位下两臂均有全部布朗标记次序，允许内外二荷比趋零。 [补回实色开边后的平方](radiallaw/upper.md)和[异块的涨落](radiallaw/tube.md)给出真弱臂上的限制。[保留三荷](radiallaw/retain.md)在所列共同纪录上给出固定正概率的非零吸收质量。

[一次换色的多仿检验](plateau/twist.md)可用带号内窗消去常数磁势。在内端 $b_S/g_S\to0$ 的牛顿纪录上，[固定位置的三枚腿](plateau/constant.md)表明该检验正好重现普通反号远腿的 Rayleigh 式。须另外利用多次换色或混合符号的信息。

## 大纵场下的实际时间

对固定 $N\ge3$ 和上述磁场 Wick 反设，[多桥经验矩](polar/moment.md)在可积纪录上恢复大纵场下的单桥实际占用。[分离标记的抽取](offdiagonal/README.md)放宽至全部宽纪录，不需假设二荷二点在连续对角可积。先在固定纵场 $tX_f$ 取格距极限，再令 $t\to\infty$，任意一根普通端窗可与 $f$ 分离，另一根仍可取[受 $f$ 控制的任意窗](driven/free.md)。[有号时间](polar/jordan.md)用参考过程中切口前后两段占用相互奇异的性质，恢复两臂各自的势。[多个切口](polar/segment.md)在允许的换色次序上给出联合占用。

[末图上的另一条桥](polar/independent.md)把结论提升至给定固定条完整桥之后的绝对误差。可积纪录上还有[任意混色的联合磁链](polar/all.md)。[纵场混合](driven/mix.md)提供换回无场的充分条件，尚须处理多份场强和窗口之间的一致性。

在可积纪录上，[按总阶消去余图](driven/total.md)给所有 $N\ge3$ 的[两根端窗都任意](longitudinal/both.md)的实际占时 Laplace 公式。沿删圈参数的第一个未消去系数有单侧符号，把与横向轴相接的主路和只在余图的闭圈合并计次，各项恰好同号。还有[零场下的短臂替换](driven/fuse.md)及其[带时间版本](driven/loop.md)。零场时另一臂需要缩短，尚未得到任意势的全式。

另有[纵源接出的全部开链](longitudinal/cloud.md)的总时间方差与[重复槽的非中心高斯矩](longitudinal/gram.md)两种有限图表述，后者只需求按顶点分组的方向导数。尚未证明一般有限图的方差判据。

[有号场的负轴方程](longitudinal/resolvent.md)在任意固定光滑势 $v\ge0$ 上直接旋转两条横轴。给定额外整桥，纵场 $tX_f$ 下新开一条受势桥，终窗 $h=f+\alpha vGf$ 时，质量与 $\langle g,Gf\rangle$ 的绝对误差积分为 $O_{g,v}(1/t)$，常数还可依赖给定桥表。先指定非负 $h$ 再用 $f=h-\alpha vG_vh$ 可得到正的受势桥。这里通常要随势改变纵场。

在[纵场势函数处处为正](longitudinal/positive.md)时，场窗本身允许变号。由[带势正桥的抽取](longitudinal/remove.md)，用两份横色的普通四点控制撤去势时截断的经验均值，恢复无衰减的边缘一致。因此可积纪录上，任何两端、任何额外整桥以后，所有横向换色所给的分段占用也有大纵场极限。

[先给振幅再在角图开桥](longitudinal/sample.md)允许保留一整张振幅表及任意固定条已走的桥。只要沿新桥所在块的投影场强发散，新桥一端受场窗控制，就仍有大场分段时钟和牛顿平台上的硬命中公式。这里保留的绝对值在给定振幅以后，块可只有一维。

当两块场强都趋于无穷，[同一条桥的两份磁化下降](longitudinal/drop.md)在均方意义下分别识别了同一份实走时间。先在整图读一条同窗桥，再抽末图振幅。将桥时间分别补回两块，在各自角图的磁窗 $g$ 上，补回造成的磁化增量乘本块场强，都趋近 $L(g/(Gf))/\alpha$。只要求 $g$ 光滑紧支，允许任何一块是一维 Ising。

[只将一块的场送大](longitudinal/one.md)时，磁化下降与时钟的均方误差等于一次带权的条件纵向方差差值。两块各至多二维时，磁矩表的渐近独立消去这项差。因此三、四分量允许另一块始终处于零场。

[中心矩的逐路径保持](longitudinal/retain.md)在双场都大时把补回比较推到纵向各阶累积量。[一维块的增场](longitudinal/ising.md)还可保留一整条路径的权重，沿非负窗 $g\le C f$ 把场窗从 $f$ 改到 $f+ug$，在给定振幅的 Ising 图上渐近等于乘 $\exp[-u L(g/(Gf))/\alpha]$。这里没有重新按增场抽取振幅。

[一条真实桥造成的横向二点差](longitudinal/current.md)在单一 Yukawa 核上可放大至场强平方。若 $h_i=\mathcal L(pq_i)$，$p=G*f$，$\mathcal L=G^{-1}$，两根 $q_i$ 光滑紧支于 $f>0$，则放大后的差按每条路径在均方意义下等于 $L(\mathcal L(pq_1 q_2)/p)/\alpha$。在二维角图上，源边流方差的下降因此读出一份非负的端窗误差与梯度能量的实际占时。

[整桥真实增场](rotation/analytic.md)处理任意块维数，只要求补块场强至少为本块场强的一个固定正幂。先用[受控终端的误差率](rotation/speed.md)和[配分截断](rotation/clip.md)，再在有限实区间控制对数导数。[少量减场](rotation/decrease.md)允许混号变化，所减比例受该幂次约束。

[条件图的整簇源桥](rotation/poisson.md)在本块场强固定、补块场送大时给出真实的 Poisson 极限。在二维块内，[两份实际源桥](rotation/edge.md)给定合并边数后，仍有[配对的条件高斯涨落](rotation/routing.md)，此项使用单一 Yukawa 核。

[给一批场源开链改色](longitudinal/exchange.md)在两块场强都送大时保持全部纵源时间误差的条件特征函数。将磁窗放到读完源桥的[余图](longitudinal/separate.md)，时间误差加上显式的磁 Wick 平方以后，与受控磁窗在分布上独立，允许再保留原振幅表的有界读数。

[用全部源桥抽样](longitudinal/palm.md)给出只用一份大场的条件分解，补块可以无场。它还允许在抽出全部源桥的无场余图上指定普通桥，保留总时间的特征函数，再对各条指定桥的时间分别加相位。

[双行匹配的熵界](rotation/entropy.md)与同号卫星插值给出[平面二荷的尖锐实指数半径](rotation/radius.md)。在连续律内它与磁 Wick 平方的半径相同。[减场变换](rotation/block.md)因此允许在两块场强都发散时，将第一块的场减去固定比例。该比例在第一块一维或 $N=4$ 的两个平面时可任取小于一，在 $N=3$ 的二维块可取小于 $3/4$，一般 $d$ 维块可取小于 $1/d$。

在只激活第一块时，给定整张振幅把纵场 $tf$ 换成 $t(f-k)$。[单块换场](rotation/window.md)把参数范围推进到零场张量的指数矩域，允许在小开集上完全去场。[固定批桥](rotation/repeat.md)可同时读取任意固定条不接场的普通桥，条件 XY 块允许带号新场和任意端窗。[一维块任意端窗](rotation/axis.md)使用两轴指数条件，对非负新场也有积分误差趋零，带号时得到条件误差依原振幅律概率趋零。

## 牛顿核出现时

在 $G(x)=|x|^{-1}$ 的子列上，[真自旋整盒预测](steep/capacity.md)与[磁多项式预测](polar/box.md)给出高斯的调和投影，并约束[根闭迹的命中](steep/root.md)。相应的[大纵场硬命中](polar/range.md)取等，且在[避开一座盒后](polar/exterior.md)，末图在盒内的全体自旋边缘按总变差恢复。给定前缀时，[辅助桥公式](polar/posterior.md)仍有活动点的响应比值。

对零场普通桥的真实多重步列，[随机坐标](steep/coordinate.md)使两个分离宏观区之间的有效电导为 $o(m_R/R^2)$。另有[用原图电导估计交替次数](steep/crossing.md)和[按真实入胞数计法向](steep/normal.md)的有限尺度式。

[半空间内的路径筛选](longitudinal/shadow.md)允许任意固定有限条指定桥、任意有界权。在路径全留盒内的事件上，末图另一磁色的极限密度只看盒内的高斯场。相应地，在开对侧施加势函数支撑也在该侧的有号纵场，不改变留侧路径的极限测度。[有号纵场的换端式](longitudinal/signed.md)还给出任意额外整桥下的带权末端插入。它没有把有号桥云当成正测度。

[小胞后添跨窗桥](longitudinal/arrival.md)在牛顿平台上给出相对版本。若先给定固定条局部同窗桥，在其末图再向固定远窗开固定条跨窗桥，联合质量除以未改图的对应极限值，偏离一的平均至多为 $O(t^{-1/2})$，对局部窗大小一致。这里仍未先披露一根远桥。

[实际路径的连续性](steep/path.md)及[两端任取](steep/middle.md)进一步处理整张步列。在 W、牛顿核和可积纪录下，先格距再送大纵场，按真实时间插值的普通桥在一致拓扑紧，任何极限几乎处处满足所有小于 $1/2$ 的 Hölder 指数。这里用到[分段硬命中](steep/split.md)和[任一侧占用](steep/side.md)，未把全部时间次序的联合律等同于布朗运动。

[实走前缀的调和换窗](driven/prefix.md)与[外域末端方程](driven/outer.md)在零场控制任意有界停步筛选以后的至多 $N-1$ 次有序时间。由[近端球壳](driven/local.md)和[从切口同时向两侧读](driven/pivot.md)，可以在[稀疏尺度](driven/shell.md)排除所有级都快速出盒。[离盒后回访](driven/back.md)给出零场下从实际时间切口走出 $\Lambda r$ 再回到 $r$ 内的二访质量为 $o(r^2)$，先取格距，再缩小 $r$，最后放大 $\Lambda$。

另一种[跨窗计数](driven/pair.md)用复源只选出跨窗配对。在相应的[多桥经验时间](driven/cross.md)中，$N\ge4$ 的可积纪录可以对紧区内任意非负端窗作相对估计，允许普通响应趋零。这里的额外桥仍在同一份图上，指定桥的边缘要带计数偏置。

在零场及任意固定实纵场下，[高频场](steep/frequency.md)和[近端更新](steep/near.md)允许第一次切口以前的任意硬势，识别真末端附近一次时间的牛顿奇性。[保留整条路径资料](steep/terminal.md)时，对实走像、端点、占用和有限个硬命中指示的任意固定有界测试，末端半径 $r$ 内按 $r^2$ 归一的时间仍给出布朗势的一阶系数。取极限时不需平均半径，测试不能随 $r$ 改动。

[三次单位根](driven/triad.md)和[整桥近对](driven/short.md)在可积纪录上给出零场普通桥的近邻二访积分对一次时间的均方逼近。[多尺度平均](driven/average.md)允许在每个切口任意挑选。牛顿平台上，[时间与位置](driven/inverse.md)在任一聚点中几乎处处互相确定，[全前缀估计](driven/uniform.md)可在同一尺度保留沿时间单调的任意有界权，包括切口以前的硬势。

[只在半空间内激活](scalar/sweep.md)选取纵场，使它在对侧的高斯投影为零。纵场所在侧的一根固定终窗 $h$ 得到给定任意额外整桥后的真实越面等式。[在这一侧增加一条铁磁长边](longitudinal/edge.md)把同一结论推到任意 $0\le l\le C h$，另一端任取内窗。证明对给定镜面自旋的协方差比较作单侧微分，再对两根端窗分别分拆，消去[留侧经验核](scalar/empirical.md)的全部方差。这里仍要区分纵场所在侧与对侧，见[零场问题](scalar/README.md#零场问题)。

[频率与二荷矩](frequency/README.md)给不需要 W 的角流下界 $C_J(R)\gtrsim R^{-4}e^{-C\sqrt{\log(2R)}}$ 及任意接近一的好尺度下密度。在 W 和牛顿平台上，二荷超出磁平方的部分还须贡献额外角响应。另有[逐编号时间公式](frequency/coordinate.md)及[固定批次的总时间](frequency/batch.md)，后者的小剂量对数矩母函数与独立参考只差 $O(|u|^N)$，常数对批次大小一致。

在 W、可积纪录和牛顿核下，接上[二阶矩阵的路径识别](../uniform-phase-diagram/ordering/channel.md)，[有号场的连续性](itinerary/signed.md)及[全程顺序](itinerary/identify.md)给出大纵场下实际时长和一致轨迹的布朗桥律，只要求 $G*f>0$。[条件角图](itinerary/amplitude.md)保留给定的振幅表与先前的桥。纵场窗非负时，[一维块](itinerary/axis.md)也可任取两端。

只给一块加正场时，[下降测度的支撑](itinerary/support.md)和[任意两端的磁化下降](itinerary/loss.md)适用于任意 $N\ge3$ 的一维或二维受场块，补块可以无场。[余图旋转](itinerary/ward.md)把条件图的逐路径换场推到[一维任意增幅](itinerary/increase.md)及[平面的小实增减](itinerary/plane.md)。另有[任意多桥上的有限差分](longitudinal/difference.md)，可从避开测试支撑时的条件矩等式推到全路径上的等式，需要多桥下二阶费用一致。

[平面张量的条件律](longitudinal/plane.md)把这种逐路径保持推进到平面平方差减去纵向磁平移后的量，允许与条件中心纵向磁窗合用。只需平面内一个大场。在给定平面振幅的角图中，全部场源链总时间的条件均值在一条指定桥前后的差趋于这条桥的实际时间。

单侧大场中，[留侧桥的时长](scalar/lifetime.md)在速率 $h/(\alpha G_D h)$ 下为指数律。[两份横势](scalar/damped.md)给出[一至两枚更新时刻](scalar/renewal.md)。[两份截断多项式的比较](rotation/switchcut.md)和[面条件的应用](rotation/truncate.md)让[先取格距的正倾斜](scalar/formal.md)恢复内区全部标量占用及[内移平面的真实越面律](scalar/visible.md)。这去掉了[早先论证](scalar/interior.md)所需的格点张量小指数矩假设。

[横向磁场的条件分解](longitudinal/transverse.md)在同一平面保留纵向误差和平方差读数。扣去条件均值的横向点平方之和，在任一紧支窗上减去系数 $2\alpha$ 的半份 Wick 平方以后，与全体横向磁窗独立。其方差仍包含一份纯二荷余核。

在零场，给定一块的平方振幅以后，用一枚条件磁响应选点，定标振幅场的律恰是[原场加参考桥占用](thickness/shift.md)。若用两端磁窗和换色切口选点，就加两条独立的参考占用，各自带块系数。因此[两块的端点测度](thickness/point.md)集中于振幅场的不同厚点集，彼此奇异且各自集中于 Hausdorff 维数严格小于三的集合。单块时间点的系数又是端点的两倍。这里识别的是取点后的振幅场，仍需识别原桥本身。

[局部延拓](scalar/local.md)只需大纵势在盒内为正，便得到严格留盒的整条实际曲线。即使磁端在盒外，[从切口双向读到首离](scalar/prefix.md)和[不同入域段的取样](scalar/excursion.md)仍有参考布朗值。后者给出 $N\ge4$ 有场下小球实际命中的牛顿容量下界，扫掠时也下控零场的整面命中。

[单侧末段](itinerary/excursion.md)、[中段](itinerary/core.md)与[两端首离](itinerary/pair.md)在扫掠场中给出两头至首次真触面的时空占用布朗律，特定计时时两端指数和还独立于中段。回到零场，令 $m=\lfloor(N-1)/2\rfloor$，[平面薄层时间](itinerary/trace.md)给出两端均在同侧时的软、硬越面质量下极限都严格大于镜像质量的 $m/(m+1)$。尚未达到镜像质量本身。

[零场重插误差的投影](thickness/projection.md)说明在 W、可积纪录及牛顿平台上，[把另一块全部坐标保留的均方检验](insert/conditional.md)必有严格正的误差。一枚振幅窗乘一枚磁窗已经检测得到。保留另一块的定标磁场和振幅场后，这份投影是独立高斯磁色对一份随机窗的积分，其中的正测度集中在非零厚点。这排除了该项均方相消，没有排除只与一枚有势终端配对的相消。

零场时，[平行面时间](itinerary/variation.md)有二阶能量等距，[同心球面时间](itinerary/sphere.md)的前 $N-1$ 阶矩由相邻半径的最小值计算。五分量起，径向时间有连续版本和二阶均方意义的二次变差。若将相对过去低次多项式的一阶正交推进至相邻两面间的一阶条件式，可恢复径向单时的 Laplace 递推。

若二荷余核 $K-2\alpha^2G^2$ 消失，[零场逐桥平移](thickness/square.md)将两块各自的磁 Wick 平方和恢复成只看本块振幅的确定读数。在任一固定批桥后，把其中任意子批的时间归还给某一块，这份读数的增量恰为子批的实际时间。此结论用共同余图，不预设其与路径独立。

[零场典型切口的连续切线](scalar/tangent.md)用局部同窗大场和跨尺度混合。对占时典型的切口，沿适当的二进放大子列可一致逼近任何给定的双向连续曲线。实际占用几乎处处有局部维数二和无穷大的上二维密度，故集中于二维 Hausdorff 零测集。此结论没有把全部实走像的二维测度认作零。

[第 $N$ 次实际时间的共同误差](permutation/common.md)允许普通桥两端不同。前 $N-1$ 个切口用互异的颜色，再用一枚对角差指定移动位置，得到第 $N$ 阶的每个次序与参考密度只差同一个对称函数。其两侧估计在牛顿平台均由全部次序中最小的密度控制。

[第 $N+1$ 个切口](permutation/next.md)的每个次序误差是相邻标签间的有向边权之和，同窗只需无向边权。[双插入引理](permutation/adjacent.md)从两枚对角张量的零和测试恢复这张表，并把它与给定其余 $N-1$ 枚切口后的余图二荷联系起来。

[任意阶的排列误差](permutation/diagram.md)由正交群第二基本定理直接表出。取 $n\ge N$，每项固定 $n-N$ 对半边，未被这些边用到的标记可在空档内任意移动。在 $n=N+2$ 的同窗情形只需有向邻接指示的二次式。

[远环反号标记](scalar/alternating.md)使三分量局部激活的小球命中下界也达到牛顿容量首项。[有时间的入域段](scalar/interval.md)从实走闭图中取出域内全部占用，每个这样的区间可连续延伸到边界，按先后选至多 $N-2$ 段的强度与相应布朗读数相同。

[真空圈上选点后保留的磁场](permutation/vacuum.md)在至多 $N-d$ 个标记时仍是 $d$ 份独立高斯磁场，允许区分各圈与循环次序。再多一枚标记只剩一份共同的有号误差。$d=1$ 时，这份[单圈选点密度的二次投影](permutation/projection.md)恰好给出第 $N$ 个切口的次序误差，并给有号磁窗上的 Hilbert–Schmidt 估计。所有固定桥数的同窗首项误差可一起恢复整份密度。

[全轴删圈的磁场密度](exceptional/density.md)在小剂量 $uv$ 后同时保留 $d\le N-2$ 根磁轴，与协方差 $G_{uv}$ 的独立高斯磁场有 $1+O_v(u^{N-d+1})$ 的双向密度比较，适用于整份磁场事件。只给[实际删除历史](exceptional/history.md)重加权即可使这份边缘精确高斯。给定磁场后的[删除时间矩](exceptional/moment.md)与磁密度有同一个首项。

[不同入域段的局部路径](scalar/absolute.md)允许同时选任意多段，在内区的停止双臂联合律绝对连续于独立布朗律，因而排除有正时长分支内部的三重点。[逐轴删圈](scalar/orbit.md)允许各轴不同的任意有限剂量，任取少于 $N$ 轴的磁场及块内无迹张量的极限边缘均与零剂量的相应边缘等价。

在同一余核消失的牛顿平台，[连续振幅本身的局部平方](thickness/recovery.md)已经恢复两块 Wick 平方和。任意两份典型振幅若相差局部有限有号测度，这份差必须集中在维数严格小于三的集合。振幅场的律与其任意固定非零局部有限测度平移互相奇异。

三、四分量可[保持任一严格正权振幅和的条件均值](skew/line.md)，把终局后验限制到一条正向直线。若在两个三等分点也保留典型性，[四份共线样本](thickness/line.md)逐块恢复后仍然共线，两端的测度差 $M$ 必须满足 $\mathbb E\int v(\eta_r*M)^2=o(r^{-1/2})$，有任意 $q<5/2$ 的局部有限能量。尚未排除直线后验在标度极限中只剩两点。给定总 Wick 平方，[同一根场的典型值不能有三个共线](cascade/secant.md)。[另加一根标量布朗噪声](cascade/auxiliary.md)可将恢复检验化为正鞅的集中问题。现有[固定非线性单调目标的版本](cascade/chord.md)，可直接在原振幅上读出终局弦内的密度和额外曲率。牛顿平台上的局部恢复也可改为[稀疏格点各读一个二值结果](cascade/binary.md)。还可只给[固定数目的位置](cascade/location.md)，或[消去局部矩和全部二点](cascade/purge.md)。[逐个固定次数的消失](cascade/tower.md)仍不控制高次尾项，且该页使用上指数二的特殊情形。

改为保持两项的有号差，[终局至多剩两条方向](plateau/bipolar.md)。在 W 和可积二荷牛顿纪录下，三、四分量的磁极点试验可以抽到有正质量的四角样本，四角各自受原律支配。两份改动逐点不交，原图对数密度的混合差和报告精度带来的费用均须趋零。[用两项的阈值选角](plateau/corner.md)以后，在同一个混色标记处，两种角二点响应却同时有大幅改变。

[只在一侧半空间内取四角](plateau/conceal.md)，另一侧可留整座盒子不读。此时在几乎所有未读位置，由矩形两边导致的条件均值变化都至少是自然单位的固定倍。[再读未见位置](plateau/followcorner.md)，以四个预测的平均为漂移，两份变化量的乘积积分至多为外侧对数混合差。也可以沿两个交错角的预测差投影，逼两份变化贴近同一对正向射线。仍需解释何以无法在报告刚开始时便分开。

[外域真自旋预测](extension/exterior/README.md)允许同时给定实心盒与四周稀疏的全坐标真自旋。所有固定磁窗多项式的条件预测收敛到高斯模型的相应预测。保留一条严格留盒的普通桥时，四周还可报告未用坐标。若已知整个盒外时的零势预测失败，任意大固定强度的稀疏钉扎以后也须保留一份热浴能量为 $O(R^{-2})$ 的环带慢模。

[单轴删除和多时刻](exceptional/README.md)中，一份实张量倾斜使任意 $N-1$ 根新轴成为独立高斯场。若再有二荷余核为零，给定 $d$ 根轴时，第 $N-d$ 次删量矩的条件误差由其余各轴各取一份中心 Wick 平方的条件乘积给出。全轴删除另有一次校准多个指定后续剂量的历史权。

[面预测的符号障碍](blind/trace.md)排除了用逐点绝对值及所有正交分量恢复一根轴的面预测平方。即使再给出该轴的 Ising 簇划分，预测接近零这一事件的最优相对一次误差仍趋于一，面预测条件方差小于 $t$ 的概率至多为 $2e^{-c/t^2}$。这不判定零场真实留侧质量。

[只留一根空轴](scalar/source.md)时，真实一访在任一源方向仍有准确值，一般误差是实际切口处两轴的条件协方差。首个未定磁系数服从行列式平方变换律。[各轴分别加势](scalar/label.md)时可以按标签计数。若二荷余核消失，[磁密度变化式](scalar/change.md)只留下最后一轴的条件平方，[逐空间模比较](scalar/mode.md)及[匹配概率](scalar/matching.md)将第一项时间误差上控到空间谱平方的第 $N-1$ 个基本对称式的平方根。

[固定切口后的各段](slot/convex.md)加入一份末图无迹张量后，联合分布是原图张量加独立参考段。由此得到实际占用的联合凸序上界。若二荷余核消失，[相邻异色的归还](slot/square.md)即使用满 $N$ 根轴也能把全部分段分别加到各自的末图 Wick 平方上，得到按切口位置条件化的独立乘积律。这保留了全部平方的和，实际时间仍未与末图分离。

[一端附近的环带占用](slot/annulus.md)在任意确定的多尺度组上满足指数集中。零场在几乎每个实际时刻，前段和后段的每个开锥都有严格正的尺度下密度。靠平面的一端给出严格留侧概率关于相对面距的正幂上界。若用满所有横色，借一段远段仍可控制低尾。

[连续真空圈表](coloring/limit.md)保留每圈的空间占用。在无余核的牛顿平台上，[各圈自乘再求和](coloring/square.md)从未染色的表恢复全部磁 Wick 平方的和，单圈自乘与异圈乘积有平方可和的定量误差。[给每圈独立连续标号](coloring/label.md)时，局部乘法可读出标号的任意幂，故一份带连续标号的标量场足以恢复整份圈占用表。物理图已知的是有限颜色的联合律。

[在真空圈上取至多 $N$ 枚标记](coloring/cut.md)时，各圈切开的每一段与相应剩余平方之和具有独立的参考分布。未染色表恢复的标量和也有一份精确的分布平移。由[同圈两点](coloring/point.md)，各圈的占用局部维数为二，异圈占用互相奇异，在每枚圈的典型点上可直接读出它的连续标号。这里仍要求二荷余核消失。

[条件 XY 圈的保留率](survival/README.md)在任意树、若干两点增边问题上可由二访增量控制。一般图只需在一片参数上比较分数染色，或处理未标记二度点的半径变化。两端通过数的增边导数及固定重数与分数分色的反例说明了这些检验的限制。

[逐份指定配对的牛顿边上界](nullcone/diagram.md)为每个点选一根方向随位置变化的复零向量，并用辅助点比较稳定多项式的低阶系数。无须二荷余核消失。把每份配对按它自己的牛顿边乘积归一，全部 $l$ 边配对的总和至多为 $C_N^l(2l-1)!!$。因此可以保留指定长边，不必把它改成临近点间的短边。

[单条普通桥的局部平方](nullcone/bridge.md)在每个半径 $r$ 上以 $O(r)$ 的均方误差恢复实际占用，不需余核消失。三分量的四次误差用邻接表示把两对同时靠拢的排列换成至少一对不相邻的排列。局部乘法还允许依整桥选取任意两份有界权，乘积恢复交集上的时间。

[一般真空圈的局部二次量](nullcone/weight.md)以每枚圈的占用为基准，得到可取弱极限的非负局部密度。在所有这些[密度等于一的共同部分](nullcone/projection.md)，中心染色后已含完整的磁 Wick 平方投影，补集的中心染色场与磁场独立。对非负窗，该部分的二次质量至少为总量一半。这里不要求二荷余核消失，也未断言每枚圈都在这一部分。

[从对角读数到整份张量](nullcone/frame.md)证明上述选择在所有颜色基中相容，给出两份随原张量共同旋转的局部场。证明沿每个指定配对逐层靠拢两枚标签，只有恰好一条边直接连接它们才可保留，因而只剩输入矩阵的乘积。

[带局部选择的实际切口](nullcone/wire.md)允许给每枚张量标记分别指定局部密度的值集，开链只能取全一向量。用不同颜色指定闭图时，[余图的高斯磁轴数](nullcone/margin.md)可增加落在补集内的标记数。特别在第 $N$ 阶，只要一枚圈标记落在补集，余图单轴磁场就已独立；普通桥的共同误差只读所有标记都在取值一部分的单圈。

[给定末图总平方与整桥时间的和](slot/conditioning/README.md)在余核消失时还能保留端窗读数，第 $N$ 阶误差只用投掉端窗以后的互异空间模。给定总平方、至多 $N-2$ 根轴和任意有限个有序位置，独立重抽的两条桥占用互相奇异。这个结论给出末图相位的检验，另有连续模型的扰动，说明单凭若干低阶条件律不能确定实际硬命中。

[从有序时间到无标记配对](unmarked/README.md)在余核消失时将每个二阶矩阵有序积分拆成若干普通磁端的指定配对，只需总质量。有限图用不对易矩阵势的正删圈核。在牛顿平台上，任意固定条无标记配对的质量按各自二点分解，等价于实际总时长和一致轨迹联合趋于独立布朗桥。超过 $N$ 条的质量分解尚未知。

[全部实源上的普通桥取等](saturation/all.md)把无标记配对质量的分解推进到 $N+1$ 条，不要求二荷余核消失。在任意实向量磁源下，不接场的普通桥逐点上控同色协方差，而对一根源求和恰给磁化。两者的高斯极限相同。因此一条零场桥后，余图的全部 $N$ 根磁轴联合高斯，结论在桥上平均。若二荷没有余项，[第 $N$ 阶共同时间误差](unmarked/product.md#第一处未定的单桥)随之消失。

[带二次标记的全实源比较](saturation/shift.md)在可积纪录上给出更强的等式。对任一无迹实对称矩阵的每个特征值，末图余张量加上该特征值乘实际时间，与全部末图磁场独立。由插值得到保留全部磁轴的前 $N-1$ 阶时间。**二荷余核消失时，零场普通桥的全部空间占用已有参考律，且与整个末图磁场独立**；牛顿平台上硬命中随之饱和。余核消失本身仍是额外条件。

[一条长边的三个极化式](saturation/pair.md)给出任意两条指定普通桥后的全部磁场高斯边缘，无标记配对因而精确到 $N+2$ 条。带二次标记的比较也成立，其中的真实时间是两条桥的和。

[没有完整次序时排除零时偏移](saturation/continuous.md)在余核消失的牛顿平台上直接给零场格步的一致路径紧性。切口前、后和全程三份占用各自的律已经给出前后两段同时碰同一小球的概率。交集在远离切口处的长度有限，布朗像又不含非恒定的可求长曲线。

[一般余核下的面时间与端点方向](nullcone/itinerary/README.md)把零场平面越面的严格增益改成对端窗、距离比统一的常数，也允许任意平面与球面。调和扰动的曲面族有联合连续面时间和交叉二次变差。末段一次有序切口的近端误差有混合 Sobolev 上界，并给真实终端密度的梯度公式。

[第一次条件时间误差](saturation/determinant.md)在给出全部末图磁轴后，正好等于只用余张量的一个 $N$ 次环形乘积的偏差乘 $-N!/2$。一般阶生成多项式都有特征行列式因子。任意固定剂量下，时间的条件 Laplace 变换误差有只用余核的本质上确界。

[只计算局部密度为一的余项](saturation/active.md)把真空圈的选择传到给定整桥后的余图。即使补集仍有二荷余项，只要取值一的部分恰等于磁 Wick 平方，仍可得到零场全部空间占用的参考律及与末图整份磁场的独立性。

[单色长边拼接](unmarked/extra/join.md)给出任意固定多条无标记普通桥的指定配对公式。沿磁高斯的一列，全部桥扣完后的整份磁场边缘仍是原高斯场，质量为各端对磁二点之积，无须二荷条件。证明在同一个自适应 Wick 泛函中依次切断单色长边，恢复给定先前各段后的反向二阶界。[各色同强度的微分](unmarked/extra/induction.md)单独只给到 $2N+5$ 条，后续的[矩形行列式](unmarked/extra/rectangle.md)由这份反向界消去。

[配方常数随余槽数改变](saturation/center.md)进一步在给定全部已走路径后恢复末图的全部定标磁矩和实源配分比。只要求固定宏观端窗及磁高斯，任意固定有限组桥在任意固定实向量场下的整张路径测度与零场相差总变差趋零。该步用每份有限图上的 Gamma 平方半径看见真实扣量。

保留只用各色相同长边时的三个推导。[给定占用的时间次序](saturation/order/README.md)在零余核下处理两段不同势的密度及满轴投影。[最小失配维数的长边演化](unmarked/heat/README.md)在每一阶除去相同的行列式幂后得到升维热方程。[未动小盒](unmarked/extra/local.md)、[穿孔长边](unmarked/extra/hole.md)和[全方向磁化](unmarked/extra/direction.md)分别给出指定配对的检验。上面的单色拼接直接解决了这些检验原来针对的无标记问题。

[任意弱外腿的相对版本](unmarked/extra/weak.md)只要求一个同窗四点亏损 $d$ 足够小，先按外腿的实际响应除过。读完这条桥以及固定条其它受控桥后，受控磁二点的均方误差和末图四点亏损都是 $O_{k,\epsilon}(d^{1/4-\epsilon})$。三、四分量用[首根缺口](spur/lock.md)还可恢复全部前缀。

[横坐标预测的逐行检验](saturation/newton/README.md)对 $N\ge3$ 用矩阵二次场的协方差比较，沿一份横色高斯观测作仿射磁源的平方分解。在可积二荷纪录上，若 W 成立，则按同窗普通桥在一点的实际时间加权，一根弱磁腿的横坐标预测积分须在几乎所有位置超过自然尺度的任意固定倍数。低剂量极限已确定，仍须估计较高剂量。

[一个横色的椭圆方程](elliptic/test.md)把[仿射不等式](saturation/newton/affine.md)化为报告空间上的加权 Hessian 估计。$N\ge3$ 的任意有限图、非负磁窗、任意点集及单个固定报告精度都可用。以横色平方测试，给出单窗四点亏损的下界，只涉及给定报告后两种四腿系数的比。也可给出全部平面外坐标，在条件 XY 图上检验。尚须限制分母极小的代价。

在 $\beta_*$，固定其余坐标以后一张圆周图的[两次角访问](replica/visit.md)及[单副本的有向连链](replica/chain.md)给任意固定有限 $N\ge3$ 一个无需 W 的下界。对 $1<\rho<3$ 的二荷纪录、固定非零非负光滑紧支磁窗或实心盒，四阶亏损至少为 $c (b_R^2/g_R)(R^3g_R^2/\log^{23/14}(2R))^{7/38}$。特别在 $g_R,b_R=R^{-1+o(1)}$ 时有 $R^{-31/38+o(1)}$ 的下界，仍允许趋零。

另一种[正交二标架的检验](replica/frame.md)在树上成立，在一般图上有[两点及共方向的版本](replica/coupling.md)。[单圈图中的反向路径](replica/reverse.md)给出分端点逐项证明的反例，整窗不等式仍未解决。在 W 的牛顿平台上，[从红色时间表到蓝色时间表的转移](replica/channel.md)必须在所有单点函数的正交补上还有任意多维接近一的谱。

[单轴的两次共同旋转](replica/hessian.md)进一步表明，W 的牛顿平台要求横向行列式不等式在一批 Hessian 上平均失效。这个不等式可在树上证明，也允许沿割点拼接，但[六点圆周环](replica/cycle.md)上的严格反例排除了任意图、任意强度和任意实对称矩阵的版本。 [先平均条件 Ising 符号](replica/bracket.md)后，有只检验二阶系数导数的充分条件。

[全图真实横色的两次旋转](elliptic/space.md)给出四点亏损的精确平方分解。除报告坐标的 Hessian 外，还有沿普通桥每步的空间增量平方和及两端的平方。同一旋转还[同时控制任意弱外端](elliptic/edge.md)。以振幅作测试，得到由一张条件电网和一张条件 Ising 图给出的下界。

[多批横色读数](elliptic/layer.md)允许在自适应报告和真实横色上同时作上述分解。[逐点二元实验](elliptic/binary.md)只需有限递推。在每点先算一个预测系数、再读一位，沿实际桥的系数增量平方和受原图亏损控制。每点读两次还能检验该点开始以前的振幅预测，尚未消去横磁化带来的项。

[逐点真实横色的三角方程](elliptic/forecast/triangle.md)可以自适应选择次序。[读前一访的负矩](elliptic/forecast/README.md)用条件电网的显式流和局部绕路估计四点亏损。在足够接近时间指数二的纪录上，给出横色预测必须满足的负矩下界。另有[单轴的温度微分](elliptic/forecast/scalar.md)，适用于任意 $N\ge3$。

[三、四分量任意单弱端](saturation/weak/pair.md)的普通桥，在另一端为固定磁窗的正支撑内，已有一访和有序二访；同时保留弱桥的任意有界筛选时，[额外普通桥的全时钟](saturation/weak/column.md)仍取参考值。长段纪录上，[真实终点](saturation/weak/visible.md)在内区有正时间的部分至少占一半。[四分量的三访](saturation/weak/order.md)和[三分量的外侧取值](saturation/weak/exposed.md)给[时间切口两侧的壳平均](saturation/weak/cut.md)，其[前侧锥势](saturation/weak/cone.md)保留率为 $O(1/k)$，法向可在整条路径读完后选取。尚缺指数保留率和第二根弱外腿的相对控制。另有[全程标量势的归约](saturation/weak/resolvent.md)及任意 $N\ge3$ 的[宽纪录混色分离矩](saturation/weak/mixed.md)。

[单弱端的全部分量版](arrival/transfer.md)适用于原偶周期图、$\beta_*$ 和 W。对每个固定有限 $N\ge3$，[纵场夹逼一访](arrival/mark.md)和[带横场的同号插入](arrival/passive.md)代替两块正关联。在宽二荷纪录上，以实际端点响应作分母，得到弱桥的一访与有序二访，且任意固定批额外普通桥的全时钟仍取参考值。$p=1+\eta$ 纪录上还有带余项的三访、切口两侧的壳平均和 $O(1/k)$ 的锥势上界。此处只允许原图上任意弱起端，另一端仍由固定磁窗控制。在宽纪录指数 $\rho<2$ 时，实际的[单层格点平面占时](replica/membrane.md)可用趋薄的体层代替，同时控制所有前缀，并允许指定真终点。还可把[两枚磁端都放在真格面](replica/flat.md)或[随机转动格面](replica/slant.md)，最终[按实际端点分小胞](replica/roughend.md)允许任意固定批磁端都是维数 $D>\rho$ 的薄窗。

任意固定有限 $N\ge3$，W 及宽二荷纪录下，[在真实前缀上作任意有界筛选](replica/witness.md)后，未动半空间内每处时间标记都可按次序换端，适用于少于 $N$ 次标记。[给定真正的首达位置](replica/faceprobe.md)后，取终窗 $g$ 在前方，按 $g/(\alpha Gg)$ 计时已有条件均值一、二阶矩二和固定概率下界。$\rho<2$ 时还可取真面。这些换端误差是未除筛选质量的绝对误差。另有[额外零点出现后的中心选择](replica/posthit.md)、[单点磁插入](stair/point.md)及[空带后的余图二点上界](stair/separated.md)。也可[同时筛选两条桥的前缀](replica/jointarm.md)，三色时二阶需保留接法之和。[整层间的插入](reconnect/smooth.md)在 $L^q\to L^p$，$p<q$，可由同尺度空间平均控制。[点插入的二阶算子范数](stair/regular.md)另付 $\sum_{j\ge1}g_{jd}$ 的代价。用[随高度递减的势](replica/hazardwall.md)进一步得到[首达点前方的真实近场上界](replica/earlyrow.md)。若 $\Phi(r)\gtrsim r^p$ 且 $p<2$，前方自然时间占比按幂消失。[整面片的真实时间高矩](replica/recordtime.md)还限制了首达前贴近该层的一段。在同一张旧图上，[从未来每层任意选一点](stair/line.md)可以同时控制这些点的磁核行和，另有[旧端到未动点的局部均值上界](stair/local.md)。

利用[纵源极点的总留数](arrival/pole.md)和[真实终点的壳平均](arrival/third.md)，在同一 $p=1+\eta$ 纪录上，终点测试紧支于大窗的正内区时，$N\ge4$ 的有序三访也已取等。$N=3$ 时的误差对三个标记完全对称，在互离位置作为真实终点的有号测度有局部有界密度。

用[混色平滑矩](arrival/smooth.md)和[缩小平滑半径](arrival/point.md)得到任意固定阶混色物理矩的逐位置控制，再作[正交磁腿消去](arrival/general.md)，[任意弱端的有序时间](arrival/order.md)已推到全部 $n<N$ 阶。$n=N$ 时每个排列只差同一个完全对称项。因此该阶对次序求和为零的测试仍取等，未归一总量仍需确定。

[弱桥后重抽的张量矩](arrival/integral.md)在可积纪录和零余核下也已恢复。因此在牛顿平台，[弱端全程与切口两侧的时间势](arrival/clock.md)有全部固定阶和 Laplace 变换公式。尚留一份无时间的终点质量，不能以一访直接代替真实终点。

对 $s/r\to\infty$ 的两个牛顿尺度，若 $s g_s/(r g_r)\to1$，则[给定内盒的真实远端预测](arrival/flux.md)在二阶范数中收敛到平衡势。若只有内尺度取可积牛顿纪录，外尺度取宽纪录，则在 W 下，[一远一近的弱桥](arrival/hard.md)给出无限布朗占用与零时间的混合，锥势估计在扣除零时间后达到 $O_\xi(2^{-(1-\xi)k})$。当一访比 $c_s/c_r\to1$、$\liminf s g_s/(r g_r)>0$ 时，真实命中概率也已恢复。

[多枚同号远腿](arrival/remote.md)在内尺度点与窗的上界中能各付实际远端单位。两端都是牛顿平台、$s g_s/(r g_r)\to1$ 及 $c_s/c_r\to1$ 时，[两个远点的无迹测度](arrival/project.md)在内盒也容许点分裂。[两条跨尺度桥的相对质量](arrival/square.md)由此取等，内端按窗平均，外点在 $s$ 尺度互离。尚不以这个证明处理同一外点。

[只要求普通振幅的比趋一](arrival/ratio.md)时，单远端的零时间份额为零。若两外点在外尺度互离，双端量有系数 $\theta=\lim c_s/c_r$；合并时系数由实际一访比决定。在这份质量下，[两臂分别接入内窗](arrival/fork.md)的全占用和余图磁窗、无迹张量有乘积极限。另在内端 $b_r/g_r$ 有正下界时，[多臂的远壳平均](arrival/ring.md)不要求普通振幅的比有正下界。

在普通振幅匹配的多级牛顿纪录上，[最远的一枚同号腿](arrival/last.md)可换回上一级平滑窗，允许各级二荷比不同。另在内端 $b_r/g_r$ 有正下界且一访比匹配时，[多臂中只标一条](arrival/site.md)得到该臂自身的平均时间公式，不需要普通振幅匹配。

[从两个实场亲和度到任意指定配对](arrival/linear.md)，全普通端的指定配对质量与相应二点积的误差至多为 $C_k d$。保留一枚任意弱端时，上界为该端普通响应乘 $C_k\sqrt d$。这里 $d$ 是共同大窗在方差单位下的四阶亏损。

仅用级间极限配对和实稳定性不能迫使二荷完整传递。[实稳定的多级乘子](reconnect/layers.md)允许每个间隙中二荷独立衰减，并可用[一列有限铁磁球面图](reconnect/chain.md)实现，同时匹配[可见层内的牛顿核与多色高斯场](reconnect/newton.md)。这些图没有三维齐次格点几何。更一般的[分支图列](reconnect/tree.md)允许保留任意一张预先指定的对称镜面和任意正反方向的首项。

用[有号背景的局部传递](arrival/propagate.md)，可对[两组固定格移的同号点](arrival/bundle.md)给出相同的单线公式。由此[一根远腿和两枚错位切口](arrival/offset.md)有两壳间距再趋大时的二阶公式。

在同样的可积牛顿两尺度、两振幅比均趋一时，[接入桥拼接](arrival/join.md)和[双远端的混合矩](arrival/mixed.md)给出[命中内盒的完整占用](arrival/capacity.md)。按两个实际远端响应的乘积定标，命中内盒的质量趋于容量，盒内占用来自平衡测度启动的无限布朗运动，独立于重新抽取的余图磁场。[一处真实切口](arrival/switch.md)的两侧占用来自两份独立的无限布朗运动，同窗可直接使用，异窗用方向平均。

对相同两个振幅比，[小团外端](arrival/cluster.md)允许一端取第三尺度的光滑窗，另一端取任意远点。[合并的两个外点](arrival/together.md)及[正交磁源与余图](arrival/orthogonal.md)把接入质量、两侧时间与命中量推进到任意点对，含同点，此时参考式须乘一访比对应的常数 $\theta\in[0,1]$。若 $\theta=0$，此单位还没有相对极限。[全部可见时间次序](arrival/trace.md)由改时的双向布朗运动给出。

[跨倍率的单点荷比](saturation/dust/metric.md)使三、四分量在 W 下的一访比 $c_r$ 沿 $p=1+\eta$ 的纪录收敛。若外端在另一宽纪录 $s\ge r$ 的固定环带，[终点的无时间份额](saturation/dust/plateau.md)占比至多 $(1-\lim c_s/c_r)/2$。若 $c_r\to0$，还得到[任意方向的单端局部律](saturation/dust/law.md)和[长桥的两端分离](saturation/dust/split.md)。[一访加权的固定末段](saturation/dust/finite.md)有同一极限，未控制随尺度增大的末段。

[真空圈历史](saturation/loop/README.md)在可积纪录上分出全轴删量的条件矩。若二荷余核为零，逐圈占用组成参考 Poisson 圈汤。给定固定表的圈占用后，末图磁场仍是独立高斯。在牛顿平台上还可读取实际圈的时长、实走像及硬盒命中。这里给出的是极限占用资料，单个二访圈的两向首触面以前另外允许保留完整格点前缀。 在零余核下，[指定分圈及循环次序](replica/order.md)的位置测度已对总标记数至多 $N+2$ 的情形确定。

[单点无色时间分拆](plateau/site.md)服从 $\mathrm{PD}(0,N/2)$，两点的中心化读数由可和的四荷核控制。[单点对整块同圈读数的投影](plateau/transfer.md)在[牛顿平台](plateau/trace.md)上给出微观与固定比例平滑后取极限的差别，允许一般余核。由[带荷边数](plateau/edge.md)与双点分拆，整张无色表的[单圈范围](plateau/range.md)和[两枚大圈的接触](plateau/contact.md)可以从实际时间恢复，标记还可读访问点处的全份无色时间分拆。

[根闭迹碰到实心盒](plateau/hit.md)在 W 的牛顿平台上有准确布朗常数的上界，单位是 $b_R$，不要求二荷余核消失。因此所有局部二次密度的弱极限几乎处处为正。[单圈读数的方差](plateau/variance.md)由此给出 W 必须满足的反常性质。存在一族单圈测试，逐圈的平方和均值任意小，而先求和再取方差仍至少接近一个固定正的磁平方和方差。

## 球面普通桥的余图

[温度无关的有限图比较](traceaxis/README.md)对任意 $N\ge2$ 和活动点 $i$，给出同窗磁二点 $V$ 与读完 $i\to f$ 普通桥以后该二点的均值之差 $D_i$。它非负，同时控制当前点的占时及 $q_i|\partial_{q_i} V|$。$N=3,4$ 时有任意阶平衡表的逐项导数和熵等式，不要求一般球面增边单调。

[实场桥换回无场](spur/README.md)给出普通终点窗上的一项判据。初始方差一、磁四点亏损趋零时，末图同窗方差超过一的部分均值趋零，等价于末图亏损均值趋零，也等价于某一固定强度的实场不改变整条桥的渐近路径律。三、四分量时还等价于所有前缀上的定窗恢复。尚缺由初始磁四点单独推出末图条件的论证。

[无场真空圈的试验](insert/README.md)将可积纪录上的完整时间公式归到一次删圈后的普通磁方差。每圈以 $1-\exp[-(vT)^2]$ 的概率独立选中，若在扣量后的一枚大窗上方差正向上冲依概率消失，便得盒内全部时间势公式。只检验一枚二访圈可得至 $2N-1$ 阶。三、四分量时还可先披露标记位置、重数和正负号，剩余的活动端预测变化尚待控制。

[留侧路径与角圈](reservoir/README.md)将硬命中缺口表示为面高斯场上一份有界偶函数的平移均值。若任一固定纵场下达到硬命中上界，则可换回零场。单从大纵场趋近上界仍有缺口。在三、四分量的条件 XY 图，跨边向量秩至多二时另有[真空圈的角公式](reservoir/rank.md)，可在支内强度及同支标记对控制下，由逐阶有序角字恢复固定剂量补偿。一般格点没有这里的秩限制。

[首根的秩一方向](spur/direction.md)对任意固定分量数进一步限制全部前缀上的上冲。在任一固定有限批受控磁窗上，当前二点减原图二点只能是终点分布预测的秩一平方乘同一个非负数，每根正窗对的下冲一致消失。该秩一式作为二次型还至多是原核的 $2/N$ 倍。

若五分量及以上仍有这样的上冲，[从同一活动点出发的双臂](spur/barrier.md)联合质量除以单臂质量的平方，必趋零。等价地，一条后段必须几乎消去旧活动点到终点窗的相对响应。

## 三、四分量的振幅

[逐面读取振幅](discovery/plane.md)把无序对的非负响应投到已经读取的一侧，直接使用原图的单点预测。[同侧两枚磁端](discovery/front.md)由此给出**无需高斯反设**的下界。在三、四分量的二荷纪录上，每个固定非零非负光滑窗的四阶亏损至少为 $c (R b_R)^3/\log^{11/2}(2R)$。当实际时间为 $R^{2+o(1)}$ 时，排除了亏损的任何正幂衰减，尚允许它较慢地趋零。

针对逐面报告中的[两点协方差](cascade/README.md)，[同一实验中的两个磁开关](cascade/switch.md)和[共同的异常测量点](cascade/common.md)把尚需排除的增长限制到远切向。若再有 W 与零余核，则在快纪录上，[逐面选择的磁窗](cascade/window.md)和[振幅的两侧分割](cascade/partition.md)分别看到空间比例与两块独立的磁 Wick 平方。给定同一份报告，[过去块对未来点的响应](cascade/transfer.md)在各自选点时必须区分普通点与振幅点。

[每个位置只保留最初一段异常响应](cascade/count.md)再与[齐次小场](cascade/field.md)比较，把三、四分量下必须出现的稀疏厚尾限制到距切面至少 $R^{1/250}$ 的档。[同向普通磁场](cascade/power.md)给出齐次振幅场的一点响应上界 $C u^{2/125}$，任意固定有限 $N\ge3$ 则有 $C_N u^{1/125}$ 的版本，均不需 W。

[一份确定薄层场](cascade/plate.md)足以同时控制所有稀疏累加的原参数。对三、四分量及充分接近指数二的纪录，若磁四阶亏损 $D\to0$，则必须出现无量纲场强 $\lambda\ge D^{-A}$ 和有限薄层，使每点二次响应超过 $b_R\lambda^{1-\epsilon}$ 的任意固定倍数。$A>0$ 和 $\epsilon>0$ 预先任取，所需的纪录指数依赖这两数。

[对比普通场与振幅场](skew/field.md)和[在受益平面上使用投影方差](skew/potential.md)，把三、四分量的齐次二次场响应上界提高到 $C|h|^{1/32}$，仍未达到排除该必要增长所需的强度。

[在受益块多留一根横轴](skew/three.md)使任意固定 $N\ge4$ 有指数 $2/61$，不用振幅格条件。

[分块以后两键条件均值的反例](radiallaw/split.md)说明在任意维数分块下，完整点积的两个条件均值可负关联。四点例子只限制按分量递推的一种做法。

[在报告后比较两份附加振幅场](cascade/envelope.md)，结合[薄层场的响应上界](cascade/surface.md)，可去掉法向距离 $R^a$ 以内的末段，$a<4/127$。[对短端作缓冲](cascade/buffer.md)还说明异常点对的响应在测量该端前的 $R^{a'}$ 张面就必须出现，$a'<4/131$。

[按报告事后选择稀疏集合](cascade/menu.md)也不能解释开关量。法向档 $v\le R^{-\beta}$ 时，还允许[每个时刻重选](cascade/entropy.md)，每面上候选的面积比例至多 $v^\delta$、候选数的对数至多 $C v^{-\delta+\epsilon}$。特别可去掉任意 $v^{-1+\epsilon'}$ 个边长 $vR$ 的格。

[有号和的条件最大值](cascade/maximum.md)及[少数未来方格的总费用](cascade/scatter.md)说明每个测量点的影响必须在未来方向分散。因而[两枚未来点在共同停时的大协方差](cascade/separated.md)还可以要求这两点的切向间距大于 $R v^\theta$，两者距活动面都在 $[vR,2vR]$，所需协方差至少为 $b^2 v^{-1+\epsilon}$。

[三条同时过大的边](cascade/triangle.md)给出进一步的必要条件。要排除三、四分量的开关响应，只需证明[有限套稀疏累加](cascade/finite.md)的[确定时刻二阶最大值](cascade/second.md)有正幂衰减。通过[一列第二累加量的八阶矩](cascade/vector.md)，不再要求最大值的高阶矩衰减。每个对齐块内候选数是相对厚度倒数的固定次幂。

也可只看[单个未来目标对应的正权行](cascade/row.md)。按目标平均，在一个固定 $p>2$ 下把归一累加的 $p$ 次矩压到 $O(v^{1+\xi})$ 就够。权只取决于格内平均与当前振幅的协方差及既往计数。

[给定报告后的稀疏行方差](cascade/variance.md)在各固定阶都有二阶量级的上界。尚未排除典型后验中的稀有大值。[对稀疏行同步加正负小场](cascade/shadow.md)可把问题进一步化为控制这两份后验与原后验的一点均值差，要求减速后还保留足够多的实际报告。

[稍小参数下的平方积分](plateau/inside.md)已经能同时支付一批位置，尚未推进到用于选点的原参数。

任意报告选权下，[横向二荷](cascade/transverse.md)有确定权的偶矩上界。在 W 且零余核的可积纪录上，[趋零的确定剂量](cascade/local.md)已经能在任一开集局部恢复磁 Wick 平方。四分量时一份平衡分块报告就能同时恢复两块，三分量时能恢复其中一块。对全部无迹对角分量同时报告，两种维数都能恢复每根磁轴的 Wick 平方。这强迫[解析逼近的所有阶导数](cascade/flat.md)在给定单位内趋零。

由局部恢复，[实心盒中一份小剂量报告](cascade/gauss.md)与同均值、同协方差的高斯律的总变差距离必须趋于一。检验用两份独立噪声预测同一枚无原子的磁平方，再把两份报告正交合并。

[实际换色切口的报告密度](replica/report.md)因此必须出现很大的二阶矩，且恢复函数的增量集中到这类位置。对单轴四次函数，[整圈增量、异圈和同圈交错](replica/chord.md)给出共同旋转能量的非负分解。

对直接读实轴的线性报告，[横向混合三阶矩](replica/tilt.md)给出[未测轴二点矩阵](replica/weak.md)的算子范数稳定性。对任意固定总精度上界的[全轴自适应报告](replica/noise.md)，W 和可积纪录给出各固定阶后验张量在 Hilbert–Schmidt 范数下与匹配高斯回归趋同，具有全阶矩控制。只读一轴时，[各个移动根](replica/root.md)也有普通腿及带号一访的逼近，带分母的二阶误差仍需另证。

[单轴白噪声下的协方差差](plateau/white.md)及其[任意二荷比下的全迹](plateau/vertical.md)说明，在牛顿可积纪录上，W 迫使横纵协方差差出现许多很小的负特征值。有限图的两个例子表明白噪声下不能普遍照用同向源的矩阵序。 [区域间的互信息](replica/loopinfo.md)与穿两区圈数可能有差项，[受罚单实轴](replica/empty.md)可在保留磁多项式时检验多桥极点。

在一份确定实场或正秩一增边下，[纵横二点差的负谱](skew/band.md)也必须有固定的迹，并且可读出不同频带的份额。另有[高通有号磁源](skew/white.md)的极限，普通响应的上确界趋零时，整函数仍保留严格负的二次项。

任意固定有限 $N\ge3$，在 W 和可积牛顿纪录上做[全部轴的去均值报告](skew/report.md)。某个固定剂量下，尽管后验真实磁方差依概率紧，未接场的同窗桥质量仍须[依概率趋于无穷](skew/residual.md)。若能保住[双桥与单桥质量平方之比](skew/riccati.md)的正概率下界即可矛盾。

对此，[有界总边强的完全图](skew/complete.md)在最大单点外场也趋零、零场磁窗为高斯极限的情况下，确实能实现上述发散和比值的指数下降。证明用零维径向热方程给出有限差分，再比较两个实积分的最大值。要完成这条反证仍需最近邻模型的额外输入。

回到最近邻图，任意有限 $N\ge3$，分开同号两腿有[最短边上的严格缺口](skew/bond.md)。对 W 下可积二荷牛顿纪录，只需[最近邻梯度报告](skew/gradient.md)便可令未接场核以高概率至少按 $\exp(cR^\epsilon)$ 增长，$0<\epsilon<3/2-\rho$，后验仍为最近邻耦合加外场。

在同一分支上，[加权步数的条件均值](skew/distance.md)给出 $h>3$，足以把上述未接场核发散降到固定剂量。再由[两轴上分别作局部检验](skew/mark.md)，每条无向边算一次的最近邻无迹二荷和等于同点二荷和的 $h$ 倍加高阶小量，步数除以 $\beta$ 也与实际时间的 $h$ 倍在 $R^3b_R$ 单位下二阶相合。

用[删块均值的全剂量估计](replica/high.md)，原格点各轴的线性报告精度至多为 $tI$ 时，任一点条件磁化的均方至多 $C\sqrt t$，不需要 W。回到 W 与可积纪录，[按一访倾斜的报告](replica/visitnoise.md)与真空在总变差中趋近已不要求 $b_R/g_R$ 有正下界，允许任意固定磁单位剂量。

不假定 W，[单点磁预测与局部二点矩阵](replica/local.md)分别在 $t^{1/4}$ 和 $t^{-1}$ 单位下有任意 $1\le p<3$ 阶矩上界，局部盒边长取 $t^{-1/2}$。

在磁红外振幅不消失时，[给定单面真自旋的低频报告互信息](replica/surface.md)趋于对应高斯值。高频报告在每单位体积的熵代价可以压低，整格极限仍需控制同一厚带内的切向尾。

实场图上的[线性磁端](replica/lipschitz.md)和[二次磁端](replica/quadratic.md)对任意 Lipschitz 测试有逐点标记路上界。由此可把[整张面的条件报告熵](replica/dirichlet.md)推到所有格点，并将整格的额外要求降到原图留侧桥的切向尾一次矩。

[部分实轴报告](replica/tangent.md)若至少留下一个实分量不读，所需的另一项可换成给定已读轴全部真实自旋后的静态二点。

[任意次实色多项式](replica/analytic.md)与 Lipschitz 测试的协方差也有标记路上界。对于同号复色，[给定任意稀少的标记](replica/coefficient.md)以后，一枚额外普通端的相对换窗误差不含原标记质量的倒数。由此可将四荷响应的幂次下界归约为[两枚宏观窗之间的角流上界](replica/ward.md)，仍缺从真实近邻 Ward 流到两窗读数的估计。

在 W 下，对任意有限 $N\ge3$，可积二荷牛顿纪录兼有稍宽于三次幂的三荷内向比较时，[三荷磁投影有常数级下界](replica/visible.md)。证明在一条普通桥上[保留两根未用色](replica/vanishing.md)。对三、四分量，只要磁盒和的上指数为二，便可在一列 $[J/2,J]$ 中[选出正比例的共同档](replica/decade.md)。此处下界的分母为三荷的二点范数，还未推出磁四点亏损的下界。

对于一般分量，[同一条件圆周图中的端点时间](replica/affinity.md)还给出一项跨尺度充分条件。缺少两对端点的平均时间分布的重叠下界。

三、四分量沿进一步的共同档，[单处真三荷的全部普通系数](replica/pole.md)和[两侧的时钟](replica/threeclock.md)先给[四臂项的等式](replica/fourarm.md)。[两个分离真点](replica/paired.md)各自至多残留一根未定磁腿。由[两根直臂](replica/twoclock.md)拼回普通桥的相对连续性，[磁二次余项也为零](replica/almost.md)。因此两点同时带普通磁腿时，除完整的 Wick 三次式收缩，只可能剩与磁场无关的一项。

该常数已在这些共同档上排除。[限制实际删除圈留在镜面一侧](replica/stay.md)时，边界密度在二阶范数回到磁泊松预测的高斯二次指数。[把正势送到半空间 Dirichlet 条件](radiallaw/side.md)后，普通两点集中到相应的 Dirichlet 核。[逐份历史的真三荷比较](replica/fusion.md)随镜面移近压掉常数余项，故 $6a^2=1$，分离两点的三荷在自身单位下恰为 $G^3$。这并不估计其自身单位与 $g_R^3$ 的比值。

对任意固定有限 $N\ge3$，在具备相应三荷共同档的前提下，[从另一侧开小势](replica/transverse.md)可先去掉两端多项式中的垂直颜色依赖，这一步仅用普通场与二荷的删圈。

[真三荷与二荷的交错根比较](replica/majorization.md)在内端有三荷共同纪录时，把纪录传至任意磁振幅匹配的外端可积牛顿档。按普通磁腿归一的三荷与二荷振幅之比在这段上渐近不增，允许二荷比本身趋零。

在同样的共同纪录假设下，得到更精确的[三次方传递律](replica/cube.md)。记 $c_l=b_l/(\sqrt2 g_l)$、$\tau_l=\sqrt{k_l}/(\sqrt6 g_l^{3/2})$，则 $\tau_s/\tau_r-(c_s/c_r)^3\to0$。证明用[三条真前缀](replica/threeprefix.md)连同末图一根实轴的支配及[单桥上的磁平滑](replica/smoothing.md)。若二荷比趋零，结论中的误差仍是绝对量。另有[双远端的三荷二访](radiallaw/cubic.md)，可跨过按比例稀少的坏档。 若内端另有近档密度，还能在[任意普通外档](replica/cusp.md)得到一个未优化的多项式下界。

[双前缀的正差](replica/stoplaw.md)只需估计混合近远腿的总变差。改给[任意边集的定向角计数与横色实高斯](replica/reveal.md)时有同类停时结论及密度的强矩界。

在 W 和可积二荷牛顿纪录上，两座相距宏观、半径低阶的小盒的缝边资料，在[一端各一枚普通荷](skew/mixing.md)时，对任意两份各自筛选都渐近独立。[一端的多壳平均](arrival/count.md)把结论推广到真二荷、有共同纪录的真三荷及磁振幅匹配的缩窗二荷，并给出到远镜面的二阶强逼近。没有除以稀有筛选的质量。 [增长的一荷权](skew/weighted.md)给出四阶量相对于磁单位的绝对小量，仍缺换成真实横向读数的相对精度。 [一荷三腿的实横轴形式](skew/spectator.md)与原词之差必须送出三根穿透线。 [多壳的定量检验](skew/resonance.md)还需未筛选桥上的壳时间下尾。 对 [Laplace 磁窗的整面预测](skew/trace.md)，不假设 W，按相对磁振幅的损失计，高矩有固定幂增益。 另有[二维磁窗的四阶亏损](skew/surface.md)的相对幂估计。 [在面预测中插入任意固定阶普通磁窗](skew/product.md)可以保留原来的二阶量级。 [镜面磁多项式](skew/mirror.md)可由体积读数检验。[真点的相对上界](skew/sharp.md)与[分离增益](skew/separated.md)还去掉了二维磁窗的幂损失。[真点四阶的解析插值](skew/chart.md)可在同一单位下保留物理差分。

[两种空间奇性的衰减](skew/parity.md)对近面平方范数分别给出三次与五次幂。[两枚真点对同侧远窗的角差](skew/orbit.md)能保留缩短距离时的增益。 [多枚离点的 Laplace 插入](skew/peel.md)通过逐次反射另有相对幂增益，能把同侧互离远窗下的[宏观对角跳跃](skew/collar.md)限制到更小的近距。

另一种办法能保留[稀少同号表后的同点双标记](replica/reserve.md)。先以平滑权平均一处位置，再由[空带的解析平移](replica/strip.md)得到任意有限多个分离真点的联合质量。对 $k\le4$ 条起于原点的同向臂，在径向外壳下利用[六个轨道点](positive/orbit.md)，把换端响应由同一位置的实际时间上控。用[同根多臂的条件时间](summable/duration.md)，可把长区间上响应的上界压到只依赖二荷及较低一阶振幅对数的多项式。

[先保留一枚反号二荷](reconnect/relation.md)可以去掉条件时间估计中的对数。在六点轨道条件下，四荷取 $1<\rho<5/4$ 的可积牛顿纪录，外端取宽纪录且 $A_2\gtrsim c_r$ 即可。不要求 $r g_r$ 有正下界。

[从外窗向内删点](reconnect/backward.md)可去掉轨道和更小半径的条件。任取固定荷数、$1<\rho<3/2$，若两端都是可积牛顿纪录且普通和二荷相对振幅分别接近，则任意合格外窗的响应下界为内壳最小响应的固定倍数。有界倍率只须两端合格且接近牛顿。

当 $\limsup Rg_R>0$，[三个复零方向](replica/hit.md)给出一条两端都在外窗的普通桥的二访上界 $\mathbb E T_iT_j\lesssim(d/R)b_d^2$，$d=1\vee|i-j|_\infty$。因而对任一独立选取、穿过内盒的曲线，命中概率至少是 $c_{2^n}^2/\sum_{j\le n}c_{2^j}^2$ 的固定倍数，$R=2^n$。当分母发散时该下界不可和。这里尚须从独立抽样换到同一图的余图。

更一般地，[二元实稳定式的最高次项](replica/pencil.md)控制每一次数中含指定数目远腿的系数。在同一分支，任意固定 $m$ 个 $r$ 级互离的标记，逐位置的每种有序访问都有 $O_m((r/R)b_r^m)$ 上界，外窗尺度为 $R\ge r$。 每一阶可乘入该阶在近窗的真实质量。以几乎相同的外端零方向作检验，[同向双臂](reconnect/clock.md)在距起点 $t$ 的盒内，靠近的两点相距 $d$ 时，同一条臂的二访上界为 $C b_d^2d/t$，分属两臂时为 $C b_d^2(d/t)^2$。双臂质量未归一。

[幂零旋转的两份真实角流](replica/shear.md)把四荷通量写成两个截面间的配对，给出相对响应发散时的梯度费用下界。另用[同时改变两个平面荷和一个横色](summable/marked.md)，读完任意固定批同向旧桥以后，横色磁窗的第 $2\ell$ 个 Wick 系数由 $C_{k,\ell}\big(\lambda\sqrt{S_W(p,p)}+\sqrt{S_p(p,p)}\big)^\ell$ 上控。这里 $\lambda$ 是旧桥总质量对反端的对数方向导数，两枚新端都可以在近处。

[沿停留消耗半径的径向方程](replica/radial.md)给出保留同号表时前缀的精确密度、跳率和相对熵。杀率符号只在圆周图上使用。[两种反端的相对估计](reconnect/spectator.md)使一条新桥的两端可以分处不同尺度，任意固定条臂在同一格点的时间乘积也能相对比较。

[两窗流的分流项](replica/route.md)给出异常换窗比趋于无穷时，直达项至多对数增长及分流后余图的相对磁矩。

[真镜面的相对算子界](replica/mirror.md)可对任意固定有限批带荷标记插入普通磁窗。对至多 $k$ 枚正负标签乘积的非负线性组合，单个层窗的反射平方至多乘 $\max(1,4k)$ 倍该窗的方差，不损失原读数的反射质量。

若 $R g_R$ 有正下界，可在 $b_R/g_R\to0$ 时用[端点分布的鞅](replica/terminal.md)和[带一访分母的横向预测](replica/score.md)。对任意固定磁单位剂量，除去整程概率趋零的报告后，带权二阶误差趋零。仍须控制所去报告的贡献。

由[一访矩阵的最大特征值](replica/perron.md)，还得到[整段时间一致的相对预测](replica/uniform.md)。误差上确界的某个固定正幂矩趋零，这个幂可依赖剂量上限，尚不能取一次。

[高频部分的任意强度指数矩](replica/rough.md)使最大特征值对应向量足够集中时的增长有预定阶数的矩上界。这里先选阶数，再选固定的高通尺度及集中阈值。

在 $R g_R$ 有正下界的分支，[限制有限个块平均报告](replica/finite.md)即可得到预定任意阶的整程控制。[端点处的噪声](replica/low.md)还有无需截断的低频界，并可将真实端点同报告的渐近独立提升到[相对熵及已知端点时的张量收敛](replica/information.md)。

以绝对可和性选出 $d_R\log R\to0$ 的尺度，[中等实场](replica/moderate.md)及[固定低频的似然](replica/section.md)使有底磁窗下的[一访分母估计](replica/full.md)可取任意固定剂量、任意预定矩阶，无需低频截断。

利用有底窗中同点项的有限能量，[真报告下的一访负矩与整行校准](replica/calibrate.md)也扩展到任意固定倍率，仍沿上述选列。

[分块振幅下的一根弱外腿](amplitude/tilt.md)给同块条件磁矩在沿同块响应倾斜后的全部固定阶一致可积性。对另一块的条件磁矩，若原磁窗趋于 Wick，则该表的分布在倾斜前后趋于相同。两张条件矩表在无权联合聚点中独立。还需处理单块条件方差的涨落。

[平衡场和弱报告](symmetric/README.md)给三、四分量在 W 下的另一项检验。对两块按维数的平方根配纵场，每点振幅均值保持不变。若二荷上增长指数为二，在一批快纪录上，任意小的固定归一剂量都应能保留纵场参数的正 Fisher 信息，而全部二次多项式获得的信息随剂量消失。实际时间的独立相遇二阶矩上界对任意固定 $N\ge3$ 成立。

只读[两份独立样本的逐点和](reconnect/twin.md)即可在报告前定义一对非负的位置标记。若归一磁四阶亏损为 $D$，则在零场同窗设定中，两种标记之间任何保留固定正质量的[欧氏运输](reconnect/latent.md)，一次费用至少为 $c\sqrt{Y_R}D^{-1/4}$。这里需在报告前的真实和上耦合，尚无 $O(\sqrt{Y_R})$ 的反向费用。

[径向散度](reconnect/divergence.md)可配[任意给定的揭示次序](reconnect/prefixmark.md)。对[每个抽中位置只读一位](reconnect/bit.md)的判别，一切[固定次符号多项式](reconnect/expansion.md)都不足以区分两种标记。若把颜色位先混合再逐次[给出归属](reconnect/designation.md)，则可直接控制单输入报告的两组后验梯度的重合量。

[多份输入的平均报告](plateau/aggregate.md)将任意测试对一份输入的非线性余量压入中心梯度。要在任意慢增长的副本数下使用，仍有振幅幂次的损失。[聚合报告的反例](arrival/replicafield.md)说明三份以上输入时，即使报告精度乘信号协方差算子范数很小，单份后验也未必保留原来的正关联。

[保留差的多输入报告](arrival/paironly.md)同时要求给定报告未见指定差及格条件时，在所列假设下只能逐对耦合。[凸的分层恢复](arrival/rectify.md)可用于任意固定块维数，[三份位置律](arrival/gradient.md)下的梯度能分开，另有[两路递归](arrival/separate.md)给出指数误差和最小半径的关系。三、四分量的[正 Stein 核](plateau/stein.md)将两块分离的必要条件写成位置权、斜率以及导数的平方费用。尚未据此排除两块分离。

同一份凸恢复在[单磁标记](arrival/oneaxis.md)下的斜率也取端值。满足真三荷单点磁投影条件时，[三种实色各接一腿](arrival/triplearm.md)给三条布朗臂的振幅偏置，[在该标记下的斜率](arrival/triplelabel.md)可以读出平滑核的差别。三分量中，[第一色的正输运](cascade/orthogonal.md)对正交平面固定光滑窗的振幅差可以略去角分布的导数，支持位置的第一色斜率趋一，其余两色各自的斜率趋零。

在[三荷标记的旋转](reconnect/axial.md)里，几种相邻标签之间的正核乘上恢复函数的二阶导数，按此取点可逐段读出斜率的均匀分布。另一方面，[给定一座平面总半径再重抽角度](plateau/circle.md)时，两份条件独立二荷的近处乘积只剩零项，单份自己的平方仍给该平面的磁总平方。直接用[两份正交的实二荷](slow/extension.md)能以任意小的全变差 Lipschitz 常数恢复这个总平方。这使[给出局部无向自旋后的磁二点](slow/ward.md)必须有无界的绝对值放大，尚未控制其中有挫折的条件符号。 甚至只读[两枚共轴交乘](slow/jordan.md)也可以小斜率恢复三色 Wick 矩阵。

[同步多份条件圆周的实振幅差](slow/sync.md)给出以概率测度为变量的分部公式。给定同一半径和根点后，[两份独立普通桥的平滑交量](slow/cloud.md)在单桥自返单位下趋零。这使两份条件样本的小斜率恢复也适用于根点偏置，还缺边项的符号。 [按真实时间取一处切口](slow/interior.md)时同样能分开读出这些前臂。

三、四分量快纪录上的[磁四阶亏损](discovery/square.md)对大盒磁窗至少为 $c R^{3/2}b_R^2$，不带对数。证明用[无序对](discovery/gap.md)的单次重叠，也有[带重数的磁矩](discovery/charge.md)与[两个副本的重叠](discovery/overlap.md)上界。

任意固定 $N\ge3$ 的独立普通桥，在同窗磁端与计时盒之间有空带时，[两访逐点估计](symmetric/shell.md)将相遇二阶矩推进到 $1<\rho<3/2$ 的全部二荷纪录。用[混色差分](symmetric/chart.md)和[按实际访问次序给三种颜色](symmetric/fusion.md)，$1<\rho<6/5$ 时在同一批纪录上已有[所有固定阶的相遇矩和对角幂尾](symmetric/tree.md)，无需 W。

由此在 $1<\rho<6/5$ 的空带几何，[整份格点历史任意筛选后的时间矩](symmetric/compact.md)在位置二阶范数中强紧。沿 W 可得[两份独立样本的同格点相遇](symmetric/palm.md)收敛到参考占用测度的交点局部时间，牛顿平台还可在相遇处恢复两份真实时钟，允许读标记先后次序。这里区分了独立样本的相遇与同一张图上两桥的同点接触。

[随标记密度选取零向量](symmetric/angle.md)另给[相遇量的平方根指数矩](symmetric/exponential.md)。任意固定 $N\ge3$，只要普通轴值有向内上界 $g_l\lesssim(R/l)^\rho g_R$、$1<\rho<3/2$，就可用 $R^3g_R^2$ 作相遇量单位，无需 W。在 $b_R\gtrsim g_R$ 时这也给出整个可积范围内按二荷单位的平方根指数矩。端窗与计时盒可以重叠。

[真实桥与带噪报告](symmetric/channel.md)区分了独立平移和共同余图。若 $b_R\gtrsim g_R$ 且磁四阶亏损趋零，三、四分量时对任意足够小的固定归一剂量 $\tau$，两端染色各自的振幅报告对真实桥时间表的互信息至少为 $c/\tau$。独立加上一条同律桥时，报告律的全变差却至多 $C\sqrt\tau$。

在[同一张图的时间预算](symmetric/shared.md)下，两条同窗普通桥的同点接触量也有按普通单位的平方根指数矩。对每个格点，未归一接触均值与独立样本均值的比恰为同号荷源零点权的一个不重复抽样概率。牛顿平台上任一接触极限支在两条极限轨迹的交集，尚未证明其非零。

沿 W 和 $1<\rho<3/2$ 的纪录，[一点所有同号荷源](symmetric/root.md)在进一步子列上都是同一普通磁方向的一元函数。同一张图与独立样本的接触均值之比趋于一个与端窗、位置无关的常数。若 $b_R/g_R\to0$，同图接触在实际二荷单位下一次均值趋零。若 $b_R/g_R$ 有正下界，常数为零等价于一元极限只有至多三枚根且没有指数项。

[每个格点的严格接触损失](symmetric/loss.md)对任意有限图及 $N\ge2$ 都成立。两条同窗桥共用同一张图时，未归一的同点接触均值至多为独立样本的 $1-1/(N+2)$ 倍。损失的 $1/N$ 阶在全图类中不能改进。因而 W 下即使极限轨迹相互独立，仍须在从宏观交点局部时间回到同一格点时失去固定比例的均值，或在 $b_R/g_R\to0$ 时失去全部。还没有证明这种损失不能发生。

[钉住一个自旋](reconnect/pin.md)把两条桥的同点时间乘积上界改为最优常数 $N(N+2)/[(N+4)(N+6)]$，共同访问的最优常数为 $N/(N+2)$。允许各根外腿用不同非负窗，对任意条指定桥也有相应最优常数。给定共同访问、保留钉点外的配对线系而不读该点的配对，各桥时间和剩余量服从参数 $(1,\ldots,1,N/2)$ 的 Dirichlet 分布。比较均用仅除一次真空配分的指定配对质量。

[高荷的内部代价](reconnect/charge.md)在三维给 $k$ 枚离根至少 $C\sqrt k$ 的同号腿一个相对于各自一荷响应之积的 $\exp(-c k^{3/2})$ 上界。给定 W 下的单点极限，先取极限再增大 $k$，代价还至少为三向通量的变分值。因此二阶系数正时，同图两桥的最优常数在极限不能取等。另由[同号零方向的传递](reconnect/null.md)，一点的二阶对数曲率趋零可以传至任意固定有限位置的全自旋读数，并允许带响应有界的同号远腿。

由[额外根闭迹](reconnect/return.md)和[两臂时间移根](reconnect/spine.md)，任意固定有限分量的两条同根桥在宽纪录上、光滑远窗覆盖合格环带时，不会在无穷多步后返回固定点。此结论不需 W 或 $b_R/g_R$ 下界，W 下可用任意非零非负光滑窗。对三、四分量，[横向接线](reconnect/wired.md)还允许任意固定条同根桥和任意终端，适用于 $m_*(\beta)=0$ 的偶周期极限。

一般分量下，若固定 $m$ 的[同根多臂迟返](reconnect/drift.md)还有正概率，且多臂质量与各臂单独响应之积的比有正下界，则必有 $g_L,b_L\asymp L^{-1}$，并且按环带中的**同一格点终端**求和的双臂，有正概率在长度与 $L$ 同阶的时段内产生与 $L$ 同阶的位移。这个归约不需 W。

在上述归约中，[横向高斯场的判别式](reconnect/window.md)和[多层环平均](reconnect/rest.md)已排除这种线性位移。因此任意固定有限 $N\ge3$，只要同根固定条数的共图臂相对质量有正下界、各固定近窗的终端质量消失，便得到全部固定位置的迟返消失。此处不预设 W，证明在迟返迫使的 $g_L,b_L\asymp L^{-1}$ 情形下用遍历红外涨落推出 W。

对已由[二荷振幅消失](summable/charge.md)排除的 $g_r,b_r\asymp1/r$ 分支，[两条同根臂的中心读数](reconnect/score.md)还会要求加上第二条臂后，第一条臂的极限相对原来有正质量的奇异部分。保留该论证作为多尺度中心标记的应用。

用[独立自旋表的重叠指数矩](reconnect/overlap.md)控制[带一根远腿的切口余图](reconnect/kernel.md)，再作[横向场的 Hermite 比较](reconnect/hermite.md)，可在 W 下恢复固定条同根臂扣完后 $N-2$ 根横轴的全部磁矩。取两个 $p=1+\eta$ 纪录 $L\ll R$，内端另为可积纪录，只需 $b_L/g_L$ 和 $R g_R/(L g_L)$ 有正下界。允许近臂与远臂混合，在路径及余图合并后的测度中使用。

由[零方差方向的有限磁阶](reconnect/degree.md)可去掉上述两个比值限制及内端可积性，只保留首项横向磁矩的结论。用[一条远臂的核](reconnect/trace.md)和[任意条远臂的展开](reconnect/every.md)，内端可积时还得到平均二点在位置平方范数的强收敛。[一弱磁腿与内区谐波](reconnect/response.md)允许用局部位势读出弱端响应。

对[两个内点谐波](reconnect/pair.md)，一枚远腿作用于位势展开等于两点位势的同向平移导数再加直连项，磁源各色在一个实超平面内。若内端为可积牛顿纪录、$b_L/g_L$ 有正下界及 $C_m>0$，[同根任意条远臂](reconnect/occupation.md)的总平均占用在内尺度等于各臂参考值之和，不要求外端也在牛顿平台。

[横向二次读数的均值和方差](reconnect/variance.md)随同根臂中远臂的条数分别仿射、凹。对两条远臂和 $N\ge4$，这还恢复了余图的无迹磁 Wick 平方，给总时间方差以布朗上界。三分量暂保留合并后的方差上界。

在 W 的宽纪录上，[任意阶单点谐波的磁源依赖](paint/shift.md)只通过各自位置上的一份标量磁位势。用锥管在有实横场时以头两个导数控制高阶导数，再以磁源的多项式次数消去位势为零的方向。按普通单位 $g_R^{k/2}$，互离位置的[最高磁系数](paint/product.md)恰为各处单点系数之积。该单位在 $b_R/g_R\to0$ 时可能丢掉二荷和更高阶的非零信息。

[拆开两个标记](paint/contact.md)同时控制任意条指定桥的共同访问。各处的时间读数按到访后的分布中心化，至少多两条普通传播。[经验时间律](paint/scale.md)据此把单桥实际时间换成真实经过的不同点数，允许任意弱外端。在 $1<\rho<3/2$ 的二荷纪录上，两条桥的共同点数除以 $R^3 b_R^2$，与按同一单位缩放的同点时间乘积和相差一个确定因子和二阶范数中的正幂小误差。独立抽样因子为 $(N/2+1)^2$，同图为 $(N/2+2)(N/2+3)$。不需 W 或端窗空带。

在 W 的牛顿平台上，[小球命中判据](paint/measure.md)和[尖锐局部矩](paint/density.md)进一步给出同图接触测度极限 $H J$，其中 $J$ 是由同一对极限布朗轨迹构成的交点局部时间。按 $J$ 取样，密度 $H$ 在紧区有全部有限阶矩，给定相遇点和四个实际端点时均值恰为上述接触比。可以在同图格点接触处恢复两条轨迹的访问时刻。下文确定这个密度，但尚未证明它非零。

[接触处的四条臂](paint/arm.md)在同一假设下可检验总数不超过 $N-2$ 的有序时间。[多组接触和余图二次场](paint/field.md)再用[多组平均](paint/total.md)恢复任意阶的占用总和。因此给定交点、四端点及两条路径的总占用，接触密度 $H$ 的条件均值仍为同一个常数 $\vartheta$。同窗时 $\mathbb E[M(dx)J(dy)]=\vartheta\,\mathbb E[J(dx)J(dy)]$，其中 $M=HJ$。这些结论的推导无需先用二荷余核消失。

当 $\zeta=\lim b_R/g_R>0$，$M-\vartheta J$ 的[方差核](paint/noise.md)恰由两处四荷的二重收缩系数与 $72a_4^2 G^2$ 之差给出。格点上也可精确改写为同一枚真空圈与两条不同普通桥各接触一次的交叉矩。

**牛顿平台的同图接触。** [分散一侧的负荷](paint/star.md)后，反射及零余核给头两阶，实根性控制全部高阶，得到任意两处谐波的单线系数 $c_1(x,y;k,h)=kh\,a_k a_h G(x-y)$。于是[给定一条普通桥](plateau/spoke.md)后的接触预测强集中。用[宏观自返的矩界](plateau/seam.md)和[在一枚圈上消去第二次相遇](plateau/return.md)，得到 $H=\vartheta$ 几乎处处，亦即 $M=\vartheta J$。$\zeta>0$ 时 $\vartheta=a_4/a_2^2$，$\zeta=0$ 时 $\vartheta=0$。这个结果还允许同图接触在定标后消失。

若 $a_2>0$ 且 $\limsup R g_R>0$，[先送远腿再平均近腿](positive/mean.md)证明各固定 $a_m>0$，特别 $\vartheta>0$。一般的正接触分支下，[在同一枚圈上平均多条桥](plateau/average.md)，结合[实根式对高阶磁矩的限制](plateau/center.md)，可把磁矩及实指数的强集中推广至[给定任意固定数目的真空圈和普通桥](plateau/table.md)的完整格点历史之后。每枚圈取两访偏置。

若某阶正荷系数以后全部为零，[最高荷的弱腿多项式](positive/top.md)及[一枚普通腿的二荷系数](positive/clock.md)进一步限制零频原子。若 $a_2>0=a_3$，则先送远端、再平均近端的同号源函数只能是 $(1+t/2)^2$，尚未排除此例。

[单点与空间平均的根斜率](positive/slope.md)满足 $h_{2,1}=a_2(1-2\gamma)$，故 $a_2>0$ 时 $\gamma\le1/2$，等号当且仅当 $a_3=0$。在有限截断下，原单点和钉点的根都与平均后的根有双随机矩阵给出的一阶、二阶矩联系。

进一步用[两点二次作用](positive/quadratic.md)、[将短边还原为原图格路](positive/detour.md)及[错位壳平均](positive/shell.md)得到[平移平均生成式](positive/rank.md)的离散选择。若 $a_2>0$，则或者 $\gamma=0$ 且全部 $a_m>0$，或者 $\gamma=1/M$、$Q=(1+t/M)^M$ 且 $a_M>0=a_{M+1}$，整数 $M\ge2$。所以这时零接触仅可能在 $M=2,3$ 出现。

**排除有限截断。** [对同点二荷加随机实横场](arrival/jet.md)，用实根判别式证明[两条弱臂的亏损没有零频原子](arrival/atom.md)。在 W 下，内端为可积二荷纪录，外端为宽纪录，两端一访比趋于同一正数时，不用磁振幅下界就有 $\gamma=0$、$Q(t)=e^t$、所有 $a_m>0$。特别排除了前文的有限 $M$，但未处理一访比趋零的情形。内端为牛顿纪录时，[多根同号弱腿](positive/scale.md)可以同时换成内尺度牛顿壳，允许各取不同的匹配外尺度。

同样在两个一访比匹配到正值、内端为可积牛顿纪录的条件下，[横色方差](positive/variance.md)确定[两条接入桥各自的占用](positive/split.md)。用[带时间切口的两侧测度](positive/signature.md)及[两枚平面矩阵](positive/matrix.md)还能恢复[可见的路径次序](positive/order.md)，不限磁振幅比。直接远端桥仍须至少一枚紧支时间权。

读完一条内桥以后的[远端二点响应](positive/column.md)有二阶强极限。三、四分量中若磁振幅比还有正下界，两条接入桥下[第一条的实际前缀](positive/entrance.md)对相应的一条大内窗普通桥前缀一致绝对连续。

在相同的正一访比条件下，[磁位势的直连项](positive/source.md)及[不同颜色谐波的换腿](positive/rotate.md)允许计算给定旧桥后[追加普通桥](positive/bead.md)和[追加多条弱臂](positive/count.md)的[接触预测](positive/balance.md)。由[出盒以后换尾](positive/gate.md)，任意固定有限 $N\ge3$ 时均可按[总变差比较](positive/local.md)读一条臂的实际出界前缀，不限制磁振幅比。这里仍要求两端一访比趋于同一正数。

同一前提下，利用[任意固定批旧桥的响应](positive/tower.md)、[两处标记的弱臂数比较](positive/double.md)及[两次换尾](positive/dual.md)，还可按总变差同时恢复[两条臂的联合前缀](positive/joint.md)。这里仍保留两条路径共用的格点余量。

还可通过[直接外桥的余图](positive/direct.md)、[重复的接触](positive/repeat.md)及[跨过标记的两次换尾](positive/straddle.md)，把[两条臂的共同起点](positive/palm.md)取为单个真实格点。这个结论仍需两级的一访比有相同的**正**极限。

[等根情形的多点位势](positive/transfer.md)同时确定远端源与局部磁位势作用在单点群上的生成式，最后移动各点群作微观平均时，还得到任意有限多个点群的多项式公式。

此后还能[在相同的旧表上追加](plateau/append.md)任意固定条新增普通桥和二访真空圈，得到参考乘积的条件积分。另一方面，[多个远离的钉点](positive/pin.md)给出不要求 $R g_R$ 正下界的高荷比较。[两个点源同时缩放](positive/pair.md)则给全部收缩系数的上界。若 $a_m=0$，普通单位下该阶谐波的分离反射范数也为零。

有限图的[同窗多桥读数](plateau/score.md)把第零条桥的中心标记和其余各桥的接触相联。用[相反平移](plateau/shift.md)及改进的[两个实场的亲和度](plateau/affinity.md)，对任意 $N\ge2$，若 $X_f$ 的方差为一、四阶亏损为 $d$，读完一条普通桥后，剩余图上同窗方差和一的均方差至多 $Cd$。场强 $t$ 下未重归一的单桥边缘与零场桥的 Hellinger 距离平方至多 $t^2d/2$。

对三、四分量，施加[负的块不变四次球谐势](cascade/quartic.md)，磁四阶亏损的一阶响应精确给出负的四荷接触，二阶响应中四条内线的费用可以消去。尚缺一段势强上的曲率控制。 [保留各张背景图](cascade/background.md)以后，二阶上界只需三条和四条内线，四分量的两线项恰为零。

亲和度还给出[整行末图磁响应误差](plateau/current.md)。零场下扣去一条 $f\to f$ 桥，余图从 $f$ 到任意非负弱窗 $g$ 的响应，在一次绝对矩中的相对误差至多 $C d^{1/6}$。这里要求已扣掉的那条桥使用两份 $f$。

对局部二荷两侧各有一枚格点 Laplace 的几何，[重复带间隙的插入算子](plateau/planar.md)让两个外端各付一份 Laplace 反射范数，另有双对数代价。局部二荷可在远小于外端间隙的一只盒内任意平滑，允许不平滑。这个证明要求两外端位于相反的半空间。

**任意内窗的同尺度双 Laplace。** 将[一枚真点与普通窗的混合反射](plateau/spread.md)用于[同侧两枚 Laplace](arrival/side.md)，再按半正定性合并六个方向。任意内区概率 $p$ 包括单个格点，紧支环带的双 Laplace 费用绝对可和。对[带有号反端的三腿](reconnect/remote.md)估计远反射后，还可控制[两个尺度区间的通量交叉项](reconnect/flux.md)。

[净一荷的三腿反射](arrival/triple.md)与[单点平移族的极大值](plateau/maximum.md)去掉一个二进步上的加性距离误差。用[二元行列式](plateau/pencil.md)还可将任意区间三腿读数扣除内部收缩以后的远反射平方上界改用固定正源的三阶对数导数。

[高阶净一荷的一阶偏差](arrival/residue.md)用相邻两阶的乘积和一份对数曲率作上界，只是逐记录的代数结论。

这个三阶型有[任意多项式版本](plateau/power.md)，远反射主项由一枚正测度的平方积分控制。用[旋转镜面](reconnect/turn.md)、[一枚中间普通窗](arrival/front.md)和[两枚正根的混合估计](reconnect/mixed.md)，可缩短[整段反端的远反射](reconnect/far.md)中所需的尺度间隔。[保留二阶导数](reconnect/hessian.md)使较短间隔也能利用第三阶型。

[六阶与四阶分别估计](reconnect/fixed.md)后只需固定比例的空间间隔。由此可将[小亏损区间](reconnect/budget.md)的上界进一步改成 $C(m+l^4m^2)$，无附加误差。

对包围内窗的[净二荷盒缝](arrival/weight.md)，已能控制任意筛选下单条外腿的长区间通量。所得平方估计以多一对普通磁腿的响应作权。[把外面的三次乘积逐壳移近](summable/cubic.md)后，可在变差意义下扣去多出的一对。此处仍须注意除以小权重的误差。

[四枚外腿同时移近](reconnect/outer.md)配合[任意两根的反射](reconnect/screen.md)允许起点都是格点。在小权重记录上[保留筛选再取最大值](summable/collar.md)，能把镜侧两枚任意根换成体积窗的费用降到 $C\eta_t^2$，也允许固定多枚额外普通腿。这个平方改进只涉及镜侧替换。

[给定一块横向自旋](plateau/report.md)也能估计 $R_D=\mathbb E[z_P^2\bar z_D^2\mid\mathcal Y]$ 的正部，允许两枚内根都在同一个真点。权重按 $R_H$ 取高矩，$D=W-U,\ H=W+U$。在 $\limsup Rg_R>0$ 时，[两桥实际时间及余图二次读数](reconnect/transverse.md)给这类权重的一个来源。

对小亏损段，[真点的一次与二次响应](positive/jet.md)和[保留两条外腿之间的一次真实切口](reconnect/onecut.md)把正部费用压到 $m^{3/4}$ 加上涉及两项双腿增量的余项。在上述条件下尚不能去掉同点二荷的相对增量。

任意固定阶的[带权反射递推](reconnect/iterate.md)使上式中的带权估计只损失任意小的固定指数。另有[同侧正窗的 Harnack 比较](plateau/local.md)与[外侧根交错](plateau/ratio.md)。特别将[零和窗的带内算子](arrival/slab.md)再用于[多出一对普通腿](plateau/stair.md)的情形，得到[两级带权通量](arrival/amplify.md)。对盒缝外两枚相同的壳差 $D=v_s-v_r$，若盒内的一枚根 $Q$ 在内尺度作体积平滑，另一枚 $P$ 任意，则 $\int A(P,Q)|B(D,D)|\lesssim\gamma^{3/4}$，$\gamma$ 是单腿通量费用、端点的可和误差与 $S_Q(v_s,v_s)$ 之和。这里绝对值在盒缝积分里面。

在[最大值与条件 Cauchy 之间再作一次插值](arrival/exact.md)，镜侧两枚真根换成体积窗可以完全没有加性误差。两枚内根都任意时，$B(D,D)$ 的正部费用至多 $C(\gamma^{3/4}+\gamma^{1/4}S_{P+P'}(D,D))$。还要控制负部。

[显式阶数常数](reconnect/moment.md)、[用整层分担总质量](reconnect/slice.md)以及[切开径向窗时的二项式系数](reconnect/half.md)还可把[任意固定阶筛选反射](reconnect/uniform.md)的余项收回到可和量。相应单腿通量的分母只须在近壳权上另加一份总质量可和的正权。

[负部的局部比较](summable/pivot.md)把难点集中到内尺度本身。固定小盒缝，令 $e=\int (A(P,P)-K A(P,Q))_+ B(v_r,v_r)$，$P$ 任意，$Q$ 作固定比例的平滑。任意 $s\ge r$ 都有 $S_P(v_s-v_r,v_s-v_r)\lesssim_K\gamma^{3/4}+e^{1/32}$。尚需压低 $e$。

[稀疏选择与折半费用](summable/reset.md)说明为什么要保留四分之三次幂。若长度 $\exp(C\sqrt L)$ 的任一整段二进下标中，至少有一处 $e\lesssim L^{-128}$，则在 $\limsup Rg_R>0$ 分支有 $-\log(R b_R)=o(\log\log R)$。再有两窗角流上界就能排除此分支。两项仍属条件。

[反复增加普通对](summable/branch.md)可将混合根的绝对费用推进到任意 $C_\epsilon\gamma^{1-\epsilon}$。每层都对最初的二次读数作插值，再沿越过阈值的根比继续。若 $Q$ 也不光滑，右边只另付 $S_Q(D,D)+S(P,Q;D,D)$。

[把余项保留在小事件上](reconnect/move.md)后，比较可用许多半径的平滑根混合。只需 $K\le L^{1-\delta}$，$e_K\le C L^{-3}$。通过[记录缝后盒内新增桥的单侧比较](plateau/glean.md)，还可将这一要求换成[按剩余二点计权的首段时间下尾](reconnect/hazard.md)，仍有待证明。

[反向读取两种终点](replica/compensator.md)还可将沿途的分母换成终止前的后验概率。这给出一个包含回返限制的充分条件。上面的[全方向通量证明](summable/triangle.md)已直接给出二荷振幅的对数下界，不再需要先取得这个充分条件。

若把内盒换成[一张半整反射面](positive/plane.md)，在相对的帽窗下，$A(P,P)/A(P,Q)$ 的三分之一次幂有统一指数矩。困难仍在同时给出包围内区的全部面。

另有[三条桥的三角配对](plateau/triangle.md)的一侧估计。把 $P$ 到差窗 $D$ 的两条桥之一从近窗 $q$ 处切开，以两枚独立的 $q$ 作中间端，得到的有号积分在相应单位下至少是 $-\epsilon S_P(D,D)-C_\epsilon\gamma$。这里不加盒缝筛选。 对[指定的一种交换方向](plateau/direct.md)，近窗可以不同，也可在两枚真根以外作固定阶的 Wick 展开，保留真根自己接出的四点。

[三角配对的双侧界](plateau/both.md)再用四次实根多项式补出上界。两枚近窗 $f,g$ 可以不同，$|\Pi(P,D;P,f;g,D)|\lesssim\gamma+\sqrt{\gamma S_P(D,D)}$。在[双臂二访](reconnect/clock.md#一条臂有可观时间时的独立命中)中，任一事件在某个环带保留一条臂的正比例时间时，可让一条独立外窗桥以正概率在该事件上命中它。

[给盒内再放一对异号端](plateau/retain.md)，其中一枚的半径小于另一枚的固定小比例，可使盒外双差窗的绝对值积分至多为 $\epsilon S_P(D,D)+C_\epsilon m^{1-\epsilon}$。这里保留三条桥，新增的桥仍允许出盒。要用它替代原表还需下界。

[双臂一访与单臂一访的相对比较](reconnect/relative.md)给出 $| \int T_i^1\,d\Pi - V(P,U)\theta_{P,U}|\le 4\sqrt{S_P(U,U)}\,\theta_{P,U}$，逐位置成立。故在二荷亏损达到固定小常数以前，每个合适内环带的独立命中下界都有固定正比例。

另一种充分条件只看[真实外桥与真实预测的差](arrival/realgap.md)。若在小盒上预测 $U+W$ 所得方差减去相应桥命中量的差除以近尺度半径至多为 $m$，再合入端点和通量费用，则 $S_P(W-U,W-U)\lesssim m(1+\log_+(1/m))$，内根允许任意格点。尚需命中下界。

[转移能量](reconnect/energy.md)还可同时估计异侧测试的任意尺度和，不付尺度比或额外对数。要把两份转移能量用于四点，仍须控制插在两者之间的局部二荷。

[紧支 Laplace 插入和单个外点](plateau/border.md)的反射范数平方可按尺度求和。对从内区任意概率出发的单条桥，[首出前缀的未归一 Hellinger 距离平方](reconnect/prefix.md)可按任意内部不交的尺度区间求和。两项都无需 W 或二荷纪录。

对[整张割缝上的非负记录](plateau/edgeplane.md)，具有相同外部格点势的宏观二荷窗也有平方根距离可和的比较。将平面外的内部颜色改用[实高斯横场](plateau/seamfield.md)，每份确定缝资料下各侧的平面荷配分仍有稳定性。

两条桥同时从内区出发时，[相邻层的二次型](reconnect/twoprefix.md)允许任意内窗。若起点用固定小比例的[光滑概率窗](reconnect/annulus.md)，对两条首出前缀的联合测度也得到相邻层未归一 Hellinger 距离平方可和。仍需处理起窗比例趋零。

若 $\limsup R g_R>0$，以[一次访问处的平移平均](reconnect/palm.md)控制多出来的一条普通桥，[同一格点出发的双桥](reconnect/atom.md)也有相对亲和度估计。Hellinger 距离平方的上界还含反射替换误差及四阶亏损的小幂损失，尚未得到一次可和。

[任意多标号的根式交换](reconnect/exchange.md)可取常数一。由此在普通二点与红外单位可比的可积纪录上，[二荷的高阶矩范数](reconnect/power.md)在自身单位下随阶数至多多项式增长，普通桥的总时间有伸指数尾。[余图第三条桥的门槛](reconnect/threshold.md)因而从小幂改为双对数。

还可从一张表中[一次抽走任意一组同号标记](summable/group.md)，保留整组并只付总标号数的指数因子。同点根数从 $k-1$ 增至 $k$ 时，对反端的多次响应只需用一次本阶的对数导数，其余由较低一阶的对数导数支付。

通过[给孤腿保留原权](reconnect/hardy.md)，二荷矩范数和单面预测范数的多项式阶数界不再需要磁振幅或二荷纪录假设。总时间的伸指数上界则用 $\sqrt{|Q_R|\sum_{x\in Q_R}\langle z_0^2\bar z_x^2\rangle}$ 作分母。

任意固定 $N\ge3$，用[带场横向二点的逐行上界](plateau/row.md)及[三种配对质量](plateau/tilted.md)，即使场强增长至 $(\log R)^{1/4}$，中心标记之和的二阶矩仍为 $O(R^2\log R)$。配合亲和度，[两桥接触均值](summable/contact.md)在 $R^{-5/2}$ 磁窗下满足 $(A/R)^2\lesssim D\sqrt{\log(2R)}$，$D$ 为未重定方差的磁四阶亏损。

对带场多臂用[一枚独立反号源](summable/third.md)，可将这里的 $\log(2R)$ 换成 $H_R=1+\sum_{x\in Q_{CR}}\langle z_0^3\bar z_x^3\rangle/6$。下述二荷结论蕴含 $H_R=o(\log R)$。

[有界倾斜与实际轴值](discovery/tilt/axis.md)将上述逐面下界加强为 $c(R b_R)^3/\log^4(2R)$。[顺序时钟与切向点对](discovery/tilt/README.md)把时间上指数二的障碍限于切向带内异常放大的振幅协方差。[确定剂量的薄层检验](discovery/slab.md)则在每层只取一个依赖报告的方向。

在同一份逐面报告上，[一根普通腿](discovery/tilt/leg.md)直至读完自己的面，按 $\sqrt{g_R}$ 缩放后的后验变化在所有位置与时刻一致为 $O_{L^p}(\sqrt\tau)$，还有空间 Hölder 界。[两枚普通点](discovery/tilt/product.md)控制切向分离的普通二点和横向四点。因此在[剩余切向带](discovery/tilt/ratio.md)，至少一份振幅协方差必须超过同一后验普通二点平方和的 $K(b_R/g_R)^2 t^{-1/5}$ 倍，$K$ 可以任意固定。这里 $t$ 是法向间距除以盒径，同面取 $1/R$。

改成[两个坐标递归分块](cascade/corner.md)，另一个坐标整柱同时读，能把三、四分量快纪录的非高斯性归约为[无报告原图上一个固定差分的预测](cascade/difference.md)。若给定 $\{x_1\le-d\}\cup\{x_2\le-d\}$ 的真自旋，原点无迹二次场的四次格点 Laplace 的二阶预测范数只须受 $C d^{-8}$ 乘边长 $d$ 的二荷平均单位控制。对单个半空间成立，对并集尚缺证明。

[奇偶热浴的低谱检验](cascade/bath.md)给出另一充分条件，只用一枚固定格差在扩散时间后的自相关。所需的衰减仍待证明。

还可改用[一族严格凸的测量区域](cascade/advance.md)，将两个半空间的并集换成[一个小斜率的半空间](cascade/convex.md)，只须在任意小的固定斜率区间上平均。格点的整面反射不能直接用于一般斜率，所需消矩估计仍待证明。

改用[平移的 Fejér 核](cascade/angle.md)选择次序后，同一个八阶格差在小斜率半空间上的二阶预测平方只需有平均上界 $C d^{-16} B_d^2$，$B_d$ 为二荷盒和除以格点数后开平方。

[改以两张正交面](skew/wedge.md)作反射后，只须控制楔形区域的一份条件信息。还可允许[由较早报告挑出的稀疏位置](skew/early.md)，必要的放大只能发生在最后一段张面内。

各目标[在所有档共用一条切线](cascade/tangent.md)，所以可把斜率限制到任一正测度的小斜率集。由[斜格面的 Markov 性](cascade/markov.md)，只须让[三个方向的转移](cascade/ritt.md)满足 Ritt 估计。这里尚未证明后一个算子条件。 允许取固定子格时，[远距离不能接近完全反号](positive/oscillation.md)就能推出所需的算子估计，仍需证明反号间隙。对于直径固定的局部函数之和，[矩阵谱](reconnect/frequency.md)已能排除[近反号](reconnect/oblique.md)，并有[任意外域上的线性预测界](reconnect/localword.md)。若有[按格盒的分解](reconnect/bandspectrum.md)可放宽直径限制。允许任意读取[每根格柱](reconnect/columnword.md)直至[每个完整的台阶](reconnect/stair.md)再相加，仍有反号间隙。尚缺横跨多个台阶的任意联合函数。进一步用[两层投影余项](stair/residual.md)，可让每项读取[两相邻切面及其间的全部自旋](reconnect/doublestep.md)，允许两项共享一张整面。[面对角方向](stair/axis.md)可归到两条格轴。另有[相互分开、固定秩的斜带联合读数](reconnect/productgap.md)的反号间隙。[标签频率估计](stair/phase.md)和[沿斜线合计频率](stair/joint.md)可控制[相邻任意两级台阶的联合读数之和](stair/pair.md)。[固定个数条带的乘积](reconnect/factorfreq.md)可允许任意交叠，一般的反号向量则须在[去掉大量细长分支](reconnect/skeleton.md)后仍能预测。

另一种办法先作[两个坐标反射](cascade/leakage.md)，再用[两份原图](cascade/double.md)，只检验[分离报告间的散度](cascade/band.md)。进一步用[稀疏格盒填充](cascade/packing.md)与[三轴逐级反射](cascade/fold.md)，可将三、四分量的快纪录问题降至[一座格盒的局部信息条件](cascade/cube.md)。只需盒内固定剂量的振幅报告与固定比例外壳真自旋的联合律，相对于某份乘积参考律的正对数密度有某个 $p>6$ 的一致矩界。此条件仍待证明。

[每段只比较两个端点](cascade/end.md)可把所需阶数进一步降到 $p>3$。 对[多重壳的路径](cascade/link.md)，只需每一步的条件相对熵在外壳的自然分布下有 $p>3$ 的矩，尚未建立一致矩界。

另有[周期条带的 Schur 估计](cascade/thermal.md)。在热迹上界的假设下，两座可分离的真自旋盒相对某乘积参考有严格大于一的密度矩。[逐次折叠一份原图](cascade/face.md)所需的是一座有限盒对无限整层的相应估计，热迹条件及这个推论仍待处理。 在相同热迹假设下，用[稀疏阵列的条件相对熵](cascade/array.md)可以对一座有限盒与整张平面的互信息给出上界，尚未得到正幂矩。

对一张整面两侧的报告，[各自扣除本侧预测的线性创新](positive/innovate.md)有全迹上界。对任一有号振幅平均，[外积的增量估计](positive/wedge.md)将增加一批近处报告后的预测误差，压到对角积分增量的任意小于半次幂乘一个带高矩的终点量。该终点量仍含真面上的二阶范数。

[正交镜像的近项](positive/multiple.md)还适用于两、四、八份共用噪声的对称报告。对非负系数窗，撤掉一组位置使总对角积分减少 $\Delta$，则该组位置使镜像协方差增加的量至多为 $C_{p,m}\Delta^{1-2/p}P^{2/p}$。这里 $P$ 是在终点多插入一份 $2p+2$ 阶窗矩的同一对角积分。

改给振幅、开关或先前的独立振幅报告，不给整面真自旋，[局部互信息增量](positive/hidden.md)和[带号窗](positive/signed.md)只需先验高矩。对创新平方积分，可用同一笔增量控制[多窗最大值](positive/batch.md)与[多窗之和](positive/vector.md)。后一式给出 $m$ 个正窗平方平均的近 $m^{-1/2}$ 增益，须有归一总量矩。对法向档 $h$，[未来一面](reconnect/array.md)可放 $m\asymp h^{-2}$ 个窗，并有二阶算子范数及三阶以上累积张量的额外幂次改善。把这份改善带进创新平方积分仍有缺口。

[单行总量](reconnect/arrayline.md)及[两份条件副本的 Appell 投影](reconnect/arraygram.md)把 $d$ 阶累积量的平方和推进到临界幂 $(d-1)/2$ 加任意小损失。[一份额外的平滑窗报告](positive/probe.md)给出突破该幂次的充分信息条件，对额外报告后的分布不要求格条件。

[只在两个端点进行辅助模拟](positive/simulate.md)即可满足所需信息条件。[稀有的共同信号](cascade/group.md)给出一般格条件反例，说明仅凭行和、条件矩及短时间时钟不能推出这一改进。这个模型尚不能同时满足真实阵列的确定稀疏子集矩界。

[沿单轴彼此隔开的 Lipschitz 窗](positive/distant.md)有随窗数增长的显式高矩及浓缩。另一种[按子盒展开的确定精度报告](plateau/appell.md)只须控制前六阶条件 Appell 张量。利用近处分团，已把充分条件减为[一至三枚振幅向同心九倍外壳的预测](plateau/trio.md)。若这些估计成立，三、四分量在所用的快速二荷纪录上直接有常数级磁亏损，不须先取极限或加秩一作用。已知单面预测仍有几何差距。

在[不交格盒上只付一次混合矩](plateau/bundle.md)即可作六阶的报告递归。可改用[割边上的实色计数](plateau/port.md)分隔，第一阶正好是穿壳开链的时间色差。还可在附加报告之前做[有序耦合](reconnect/ordered.md)，参照样本的低尾仍有损失。 对确定张量方向，[定次 Appell 高矩](positive/power.md)的常数只需矩阶的固定次幂。

高阶报告可以归结为[二阶、三阶混合一次矩](plateau/pairing.md)。[保留无色配对](plateau/matching.md)时，四分量还有开放时间与二次内圈两份表的版本。对振幅报告，另有[先检测再耦合](positive/rising.md)的充分条件，以及[三向反射下的消矩差](positive/highpass.md)给出的[独立两份同面窗内积](positive/overlap.md)的小阶矩增益，尚未换成共用同一份报告的条件样本。 [预给各层无色配对](slow/frame.md)把全部条件换成一次开放时间的空间二范数。以[只改磁链颜色的背景报告](slow/blank.md)为参照时，只需当前盒及其外部，还要控制给定这份弱报告的占用预测。对附加报告还可在[后验均值第一次穿过中间区间](positive/annulus.md)时检验协方差。 还可在去掉磁链的[余图单位方向](slow/unit.md)上作报告。[同端磁链的两条真实前缀](reconnect/forward.md)给出单面一侧的带权二阶预测，并可[保留后方无向配对和两块色标](reconnect/bank.md)。 对自选的一条弧还有[整圈预测](reconnect/strand.md)和[前方小盒中各时刻、位置及弧的最大值](reconnect/peak.md)。

[随机排序三张投影](positive/sorting.md)排除了一直到接近全阵大小的重叠，把[首次穿越的障碍](positive/range.md)推到很大的协方差特征值。[先反射一行再沿面对角逐点分开](arrival/line.md)，可在单份原图上删去小概率例外，继续排除[一直到全阵大小的重叠](arrival/extreme.md)。由此独立先验下的额外报告能同时控制整族稀有事件，不再需要协方差特征值条件。给定同一份较早报告的两个样本仍待处理。

**给定同一份实际历史的进展。** 在辅助试验中把振幅逐点读完，所有有界方向的预测共用[一份二次变差上界](arrival/bracket.md)。它给出额外报告前后同时选择稀有事件的界及[两个实际端点间的对数似然](arrival/likelihood.md)。由[开关后验胜算的两端凸性](positive/endpoint.md)，当未来窗的半径在到过去的距离上多缩一个正幂时，额外报告的开关增益也衰减。把这个幂损失带回未归一的创新时尚未闭合。

**排除末档。** 将最后一段的全部逐点报告与额外报告[合并成一次报告](arrival/terminal.md)，可使开关预测增益在 $1\le hR\le R^{1/1001}$ 上一致衰减，允许窗径与间隙同阶。因而三、四分量在相应二荷纪录上，[这一段的全部切向位置](arrival/band.md)的创新平方积分归一后按档求和趋零；尚未覆盖 $R^{1/1001}<hR\ll R$。另一种[匹配高斯的比较](slow/compare.md)只要在辅助揭示下控制二次变差矩阵的行和平方和，可由[切向逐带揭示](slow/side.md)归结为给定实际历史及切向远处振幅后，对一枚窗口的预测。 在给定隐藏振幅后，[按高斯创新的次数分解](slow/noise.md)可控制直到对数阶的部分。 另可给出[逐项有序差的相对变化](reconnect/growth.md)。[一组有限有序信号](slow/clue.md)说明单凭两侧预测很小及格条件，还不能撤去噪声平滑。 单凭横向相关的逐项支配也有[两环反例](slow/cycle.md)。

[逐次多项式回归](positive/regression.md)把合并报告时的中间距离问题改成次数逐步上升的能量估计。给原信号加独立高斯后，[两种乘法费用](arrival/gram.md)都可由原信号各次 Appell 矩阵的上界控制，不用 Gram 矩阵逆的界。所需上界要对增长的次数及短段的条件律成立。 [用较大异常集内的不放回抽样](positive/sample.md)，只需一种指定大小的线性乘积，省去对每枚窗口截幅。 在两端各留一段确定距离后，由[投影约束秩](positive/rankgraph.md)、[逐层合并](positive/branching.md)及[镜像上的稀疏乘积](positive/orthogonal.md)得到回归初值。未给历史时还可控制[增长次数下的方向矩](positive/degreebound.md)。 [零场薄层的高阶平方和](positive/bulk.md)可以接到[同时观测的递推](positive/flow.md)或[按面依次观测的递推](positive/march.md)。在后者中，[稀疏乘积的预测](positive/predict.md)不再另外要求最高一次输入，振幅自身仍需给出最高次积分及早期报告后的初始界。

给定前侧历史后，[一枚高频标签](positive/frequency.md)或[多枚高频标签](slow/multiband.md)可逐个取得频率衰减，据此能用[低一次的方向矩](slow/spectral.md)预估下一次。在[间隙足够宽](positive/remote.md)时得到初始累积量的控制。

[附加一次粗格读数](slow/information.md)给出最高阶创新的时间积分上界。所需的 Appell 二阶矩可用[多副本重排](positive/shuffle.md)及[逐次抽出低阶项](slow/greedy.md)得到，前提是有低次条件及[粗格上的交叠估计](positive/coarse.md)。仍需接合更细格胞。 [按两个切向方向合并细格](slow/fine.md)可得频带乘积增益，再以[两处分辨率分解](positive/mosaic.md)合并粗格、细格及混合项。

只扣除前三阶累积量的递进可用于[同时报告](positive/transport.md)和[逐面报告](positive/phase.md)，还可[按标签间隙调整最高阶](positive/ladder.md)并[撤去一枚活动指标](positive/seam.md)。[按深度取细格](slow/stratum.md)、[三阶校正](slow/third.md)与[有号的时段截断](slow/triangle.md)处理相应的矩阵条件。[镜像分量分开计数](slow/doublet.md)使单层的细格费用降到 $j^{j/4}$，另有[允许一枚未投影的槽](slow/stitch.md)的终止界。仍需处理多层与混合粗细位置。

对[镜像中的标量外推](positive/polynomial.md)配[共同平移校正](slow/exchange.md)和[频带限制](slow/subspace.md)，可做粗细标签混用。将[筛选](positive/prune.md)保留到真面，[回到原空间](slow/fold.md)，再取[一个法向标记](slow/translate.md)，得到[有间隙时的终止界](slow/junction.md)。[在整条轨迹上条件化](positive/change.md)会给创新增加一项，尚待处理。[适应地删除样本](positive/dominance.md)时还可使用只在未来槽上成立的矩阵序。另有[按时间区间分开的四次和](positive/pinch.md)及[给矩阵的一侧添加低阶张量](positive/creation.md)的界。利用[递减的筛选权](positive/companion.md)可作双侧校正，另有[一侧在空带的矩阵估计](slow/far.md)。[双侧的矩阵递进](positive/controller.md)将[低阶插入](positive/insert.md)与[有空带时的一侧支配](slow/cap.md)分开。另有[远离已知真面的起点](slow/start.md)估计。[单份与双份同时停止](positive/single.md)得到带较宽初始空带的薄层估计。现在能按[真面预测落入的格胞](positive/cell.md)来筛选并[合并各格胞的停止读数](slow/pool.md)。

把[低次检验的筛选改用正权](slow/soft.md)，让全部法向档共用一次停止。每一短段以[截幅读数和频率分解](slow/micro.md)启动，对[单一指示的矩阵](positive/subset.md)和[附加读数的响应](positive/response.md)分别递进。由[互异位置的高阶矩](positive/retake.md)回到额外报告，再把停止落在该档的概率按目标面平均，[合并到开关试验](positive/finish.md)，得到本页开头的常数下界。此前关于终段和中间距离的缺口描述均是相应阶段的情况。

[八份同值钉扎](cascade/pin.md)给出有限周期的另一项充分条件。还可以只读[一份弱振幅报告](cascade/diagonal.md)，要求同一实参下镜像两盒报告密度的平方根积分在某个固定小剂量上有界，允许明确的几何损失。由[振幅累积量的生成树界](cascade/tree.md)可估计[任意固定阶 Appell 多项式的预测](cascade/appell.md)和[对角积分的全部固定阶起点导数](cascade/graph.md)。从零到正剂量的一致控制仍缺。

在同一热迹假设下，[两座分离格盒](cascade/pair.md)可以相对于适当的两份乘积参考取得二阶密度矩，代价的对数至多是 $C(1+s/d)^2$，$s$ 为边长上界，$d$ 为间隙。

若能把有限镜像格盒的密度矩指数提高到 $2+\delta$，则[双侧核的二阶比较](cascade/off.md)足以用于三、四分量的立方体开关。另有[两轴周期保持有限倍数的四盒估计](cascade/four.md)及选择乘积参考的相对熵公式，尚需热迹输入。

在同样的热迹假设下，[有限平面片](cascade/patch.md)与整张分离平面已有二阶密度矩界，片与其镜像有相对于适当乘积参考的密度上界。

[两张独立截面的转移核夹角](cascade/affinity.md)只要有一次合适的负矩，就能同时推出热迹与分离实心盒的密度矩。还可以在[半段处随机加正交扭角](cascade/seam.md)。这项负矩上界尚未证出。

在[立方体热迹有界](cascade/mode.md)的条件下，任意固定有限分量有 $\chi_L\lesssim L^2$、普通磁压强 $O(|h|^{6/5})$ 及二次压强 $O(|h|^{3/2})$。[有限窗磁化长度的负矩](cascade/cap.md)使其中的零模上界可只用一项实扭角代价。

另一条归约允许直接丢弃由报告识别的坏历史。[周期棋盘](cascade/visible.md)的对数价格只须有任意正阶矩。用[同向镜面之间的插值](cascade/octant.md)，可把周期重复改成原图上的两、四或八份同参报告。矩的上界仍待证明。

[每段用自己的报告决定何时停止](reconnect/alarm.md)，可以只对一枚目标估计停机概率。用[向前的消矩平均](positive/prism.md)与[按激活顺序求和](reconnect/tally.md)，近处报告的误差可直接从同一段的对角积分增量支付。尚缺带高矩的终点界及多张镜面上的远处估计。

若加上同一假设，[从压强转到普通振幅](cascade/logarithm.md)还可取 $2/3$ 次对数幂。另在四分量的可积牛顿纪录上，无需热迹假设，[削弱一根实轴](cascade/plane.md)后可把实际指数矩收敛延伸到高斯极点前的每个紧区间。这里仍缺同时削弱两轴时的上界。

[三分量削弱一轴](cascade/tilt.md)时，改在两个角度尺度上作旋转，也得到高斯极点前的压强收敛。在正秩一增边的图序列上，三、四分量各自已有一处有限剂量可检验两轴负势比较。

[两根负势的比较](cascade/rank.md)可在一份固定增边图列检验。对固定长度逐点作单调比较有星图反例，但对[总长度的指数平均](cascade/fourier.md)确有对数凹性。另在真空圈上，[扣掉每圈第一枚泊松标记](cascade/excess.md)把小圈涨落换成有限次矩的计数。

[向量长度的负矩](cascade/radius.md)适用每个 $0<\delta<(N-1)/2$。[共用终窗的普通桥](cascade/remaining.md)可保留这一范围和只依赖桥数的余图方差下界。同窗有[精确的 Beta 乘子](cascade/beta.md)，[任意固定条桥与任意探针](cascade/inverse.md)的未归一界只收各桥端的标准差乘积。

在同窗端，或各端共有一个正下包络时，[余图上留空一轴的反向比较](cascade/reverse.md)使这份记录在两边互相绝对连续，两个方向的密度有统一的大于一次的矩。允许再读同一报告通道及据其选择停时。

取任意多个起窗、同一终窗时，[含方向的 Beta 恒等式](cascade/direction.md)加强余图磁向量的负矩及密度估计。[按磁窗本身选择方向](cascade/axis.md)可把同窗桥归还到该方向，在奇数分量取 $(N-1)/2$ 条桥使原图一侧没有偏置。

[两枚无迹张量的联合预测](discovery/tilt/tensor.md)和[一段时钟的对偶估计](discovery/tilt/adjoint.md)给出[振幅点对的时间上界](discovery/tilt/delay.md)。对切向距离 $zR\le t^\theta R$ 的异常对，事先给定任意大 $L$，再把纪录指数选得足够接近一，仍可要求异常放大发生在读到较早一枚点前的最后 $O(t^L R)$ 张面。更远的切向对尚无此限制。

[自适应精度](discovery/budget.md)按线性读数的后验方差分配，给出所有函数的方差控制。在 W 下，[平衡大场的分割](discovery/split.md)须由[极多候选](discovery/selection.md)中选择，零场可同时分开[两块磁矩](discovery/table.md)。对同一份信号[独立重复](discovery/parallel.md)对数多次，联合报告须恢复固定正的信息量，单份最大相关平方之和却趋零。未排除这一现象。

[从振幅创新到远点对](discovery/README.md)把三、四分量 W 在零场的必要条件推进到只读振幅的后验三阶累积量。按列限制报告速率，几乎每一列仍须在无穷短时间内相对快纪录初值的自然上界大幅增长。可以先删去由历史选择的少量点对方向。平衡大场给出两份同形的协方差核与位置对的互信息下界。一般格条件和单次报告的最大相关约束允许此类信息增长。

## 温度无关的球面估计

[相对三腿下界](bubble/probe.md)对整数 $N\ge2$、任意非负窗与两个探针给出逐项四点下界及普通单访的严格损失。这里先取单分量核，转到路径时换点积核。[首达与末访](bubble/return.md)把正源方差延拓问题分解成同一份中段有源流上的重数涨落、重访代价和未出界余项。[三、四分量的稀疏删除](bubble/sparse.md)允许删去任意多的低相互作用点。要接[正源障碍](../large-charge/positiveobstacle.md)，仍缺临界大盒整面或相应随机集合上的延拓。

[加实场时横向二点的前缀集中](amplitude/transverse.md)适用于任意有限 $N\ge2$。给普通桥乘最终余图的纵向实场配分，以 $t$ 为磁窗单位的场强。固定两个受磁窗控制的横向探针，在全部前缀的余图中同时与原图相差 $O_{L^p}(1/t)$，允许任意弱的外腿。这里两边都要带场。从实场桥换回无场的直接密度上界还会随 $t$ 指数增长。

[平方振幅的稀疏报告](amplitude/sparse.md)适用于任意固定 $N\ge2$。若 $\sum_{Q_R}K\lesssim R^3 b_R^2\to\infty$，则在普通链时间单位 $R^3 b_R$ 的倒数乘任意固定常数的精度上，逐点读一块的平方振幅，Poisson 或高斯报告都趋于相应的纯噪声。任一事先指定的有界读数在全部报告前缀的后验均值同时集中。证明用独立圈颜色和在每份样本自己的大特征方向上截断。[带入普通桥](amplitude/carry.md)还能在此精度保留指定的链上切口及首臂衰减，估计为绝对误差。

## 与长柱电荷的关系

[早期的长柱研究稿](https://github.com/TheorySwampland/three-dimensional-o-n-model/blob/135e055b3af1fff3c887546d3639279aacabfbcf/research/ising-to-o-n/work/large-charge/proof.md)用[折返概率](../large-charge/return.md)表示 $E_{q+1}+E_{q-1}-2E_q$。两份同荷流在差方向重新配对，条件于左腿全部贯穿后才能用反向的两种相邻荷取样。选择停点时，未披露的配对仍须保留条件均匀性。有限图的终点比较与该公式都利用了可在探索途中改变后续的概率律。前者使用普通链的连续时间与剩余耦合，后者在指定净荷的两份流上使用方向反转。两种停止的代价不同。由[更新的电荷检验](../continuity/charge-slow.md)到场论仍缺能量增益，本文的局部损失未证明该项。
