# 三维临界球面自旋

[问题](ENTRY.md) · [简明进展与缺口](output/status.md) · [主要结论与条件](output/README.md) · [Ising I、II、III 的源码入口](input/README.md)

研究稿，尚待复核。最近邻三维 XY 采用零场自由态。$\beta_\chi$ 是自由磁化率首次发散点，$\beta_m$ 是固定角磁化阈值。两个端点均有[非零 Wightman 重构子列](work/os/field.md)。[双流换向](work/continuity/current.md)给出 $m^+(\beta_m)=0$，[有序区的延伸](work/continuity/order.md)给出全温度的[平移不变态分类](work/continuity/state.md)。尚未由此证明两阈值相同。

[镜面折叠](work/sector/fold.md)现已给出 XY 的反射差分下界。对 $\beta_\chi\le\beta\le\beta_m$，[保留首次失败后的远腿](work/xy-threshold/mirror.md)给出 $nG(ne_1)\sum_{k\le n} kG(ke_1)\to\infty$，从而 $X_R/R^{4/3}\to\infty$、$B_R/\log R\to\infty$。另有[同一列尺度](work/os/reflection.md)使 $X_r/X_R\le C(r/R)^{3/2}$ 对所有 $1\le r\le R$ 成立。还要把指数严格推过 $3/2$ 并去掉子列限制。

在 $\beta_\chi$ 的三维零场自由 XY 中，[普通二点严格幂次上界](work/large-charge/magneticpower.md)给出 $G(x)\le C(1+|x|)^{-1-\varepsilon}$。另有[荷二幂次与高荷可和性](work/large-charge/chargedrop.md)，$G_2(x)\le C(1+|x|)^{-2-2\tau}$，且所有 $|q|\ge3$ 的 $G_q$ 具有一致的 $2\tau$ 阶加权和。这些上界尚未给出普通平方泡图与末尺度量的比较。

**同一子列上的所有固定整数荷。** 对 $\beta_\chi\le\beta\le\beta_m$，用[共同正规尺度](work/embedding/association/harmonic-power.md)及[成对的辅助荷](work/embedding/association/harmonic-all.md)，各个 $q\ne0$ 的格点谐波按自身轴向二点归一后，分离数据给出同一实时间理论中的非零温和场，具有唯一真空线、共同不变词域、闭前锥谱和类空交换。[有限维转角轨道](work/embedding/association/harmonic-orbit.md)尚未给出一般高荷的洛伦兹标量性。另在[附加的合格条件](work/embedding/association/harmonic-complete.md)下，一、二荷有联合标量 Wightman 重构且相应三点非零。可另读[二点的自旋限制](work/embedding/association/harmonic-spin.md)及[一荷高斯反设的交换关系](work/embedding/association/harmonic-commutator.md)。这些结论不等于一荷非高斯性。

[固定普通端的任意外荷](work/xy-threshold/dormant/ladder.md)在上述闭温带有相对极限。把原点一荷或中性空表换成同总荷固定模板，只须其余固定数的标号都趋远，它们可任意重合，磁矩比趋于一荷系数或原中性矩。[任意固定阶的分离端](work/xy-threshold/dormant/matching.md)逐端替换即得乘积。参看[候选温区的读数](work/xy-threshold/dormant/README.md)和[荷数窗口](work/embedding/association/charge-window.md)。[直径受限版本](work/xy-threshold/order.md)及[平移比和空窗](work/xy-threshold/power-window.md)另有定量误差。这些读数没有把分母换成 Wick 和。[同向非负外场](work/xy-threshold/dormant/ambient.md)允许任意多趋远的场点，局部弱场在一阶另给显式卷积。[确定外角](work/xy-threshold/dormant/exterior.md)的高次谐波以齐向磁化为标尺。

[自适应 Wick 泛函](work/embedding/association/probe-wick.md)给出[单流触面估计](work/embedding/association/probe-root.md)。任意有限零场铁磁 XY 反射图上，普通根闭迹触及公共镜面的概率平方不超过根与镜像的二荷关联。证明对任意实平面场直接比较协方差算子范数和不使用外场腿的单路质量。结合[固定点融合系数](work/xy-threshold/zero.md)，在上述整个温度区间，距镜面 $r$ 处的普通根闭迹触面概率为 $o(G(2r e_1))$。这个上界不排除固定正窗的高斯极限。

[两流解耦](work/continuity/decouple.md)配合[镜像质量层](work/infrared/barrier.md)证明[零动量刚度为正当且仅当自发磁化为正](work/continuity/onset.md)。在 $\beta_\chi$ 与 $\beta_m$ 均有 $\mathcal T_R=o(R)$、$\operatorname{Var}W_n=o(n)$。还需要将次线性加强为有界。

**任意有限 $N\ge2$ 的 Lee–Yang 定理。** [波算子闭包](work/continuity/cone-heat.md)用实根簇在首次碰撞时的平方偏差控制齐次多项式的演化。应用于[球面单点积分](work/continuity/cone-source.md)，在任意有限图上，只要第一坐标的边强不小于其余作用矩阵的算子范数，就有 $\operatorname{Re}h_{i1}>|\operatorname{Im}h_{i,\perp}|$ 的多变量无零区。还有两种独立平面荷源的实稳定多项式逼近及允许定向权的版本。另有[四分量的高斯行列式表示](work/dimer-hit/complex.md)。未由此得到任意两键的正关联。

在[分量数对给定图大小充分大](work/dimer-hit/saddle-guide.md)时，两键正关联已覆盖任意非负作用强度。分量阈值依赖顶点数，尚未得到固定 $N$ 下的一般图结论。在[充分弱耦合](work/dimer-hit/direct.md)下，任意固定顶点数及 $N\ge1$ 都有两键协方差的锐夹逼。用[割点拼接](work/dimer-hit/glue.md)可以接任意强度的桥。另有[平方重权高斯树](work/dimer-hit/tree-heat.md)上两个非负源与任意有符号测试的混合四阶界。[十二点环](work/dimer-hit/cubic/xy-cycle.md)已否定混号方向的全图推广，即使 $N=2$ 也是如此。这个反例没有否定真正的两键正关联。[热核图的边时间](work/dimer-hit/metric.md)给出一个等价判据。

**任意有限 $N\ge2$ 的严格电荷凸性。** 对非空有限连通截面、每条纵边耦合正且层间重复的零场球面柱，[整数荷扇区能量](work/continuity/charge-face.md)满足 $E_{j-1}+E_{j+1}>2E_j$。从三分量起，可在第三轴乘四个独立的[仿射因子](work/longitudinal-zero/symbol.md)，用等号所迫的四点相消与首态聚簇矛盾。[定量版](work/continuity/charge-quantitative.md)根据下一档曲率、当前扇区内谱隙和一次跃迁振幅，给出了当前曲率的下界，未给截面增长时的一致下界。

同一无零区给[只留一根轴的估计](work/continuity/last-axis.md)。任意有限 $N\ge2$ 可在其余 $N-1$ 个坐标上加任意实场和负半定单点二次项，任意两点协方差矩阵的算子范数仍恰为剩余一轴的二点函数。还有对全部正交坐标作带噪观测时，磁窗平方的预测增益与四阶亏损的比较。

**全体有限 $N\ge2$ 的平移不变态与临界重构。** [磁化长度定理](work/continuity/sphere.md)给出每个正温度全部平移遍历 Gibbs 态的磁化长度相同，且随温度连续。给定方向的最大磁化态唯一。全体平移不变态恰是它们的混合。对 $N\ge4$，证明的关键是[稀疏单点权的淬火变分式](work/continuity/quenched.md)和[单点球谐正性](work/embedding/charge-axis.md)。在稀疏变分式中可以只处理[单点边缘的紧性和尾条件期望](work/continuity/marginal.md)。三分量用[稀疏铁磁改动与压强延拓](work/continuity/anneal.md)。等长推出连续性及支撑面唯一推出面对角反射正性各有一条[有限周期证明](work/continuity/periodic.md)。

在[周期磁化率端点](work/continuity/endpoint.md) $\beta_*$ 与[体磁化起点](work/continuity/boundary.md) $\beta_{\rm ord}$，均可固定温度、取偶周期立方体。无限体积极限是唯一平移不变 Gibbs 态且为纯态，方差归一磁场具有非零 Wightman 重构子列。[两种荷源和斜镜反射](work/os/angular.md)给多分量场的分离旋转，[接触配对](work/os/contact.md)在任意收敛网格上延拓到所有联合矩，三阶及以上连通矩无对角质量。[同一插入间距的截断链](work/os/time.md)直接给出任意混合词的全复时间延拓、增长界及正实时间复原。普通自由盒在 $N\le4$ 时也有[同一深内点极限](work/ising-ii/positive.md)，一般 $N$ 可[选择趋近中心的观测点](work/os/vector/root.md)。尚未证明两端点相等。[四点刚性](work/dimer-hit/rigidity.md)把非高斯性化为一个正窗的严格四阶缺口。

对于任意有限 $N\ge2$ 的零场偶周期极限，只要二点不可和，[多次切链和短弦计数](work/periodic-threshold/chord.md)给出 $X_r/r\to\infty$、$r^2g(r e_1)\to\infty$，并且 $\sum_{j\ge0}(2^j/X_{2^j})^{1+\epsilon}<\infty$ 对每个 $\epsilon>0$ 成立。两个端点各自满足此前提。在零磁化时，[四枚同号标记的开链估计](work/os/vector/late.md)还给出任意远端方向的固定平移比值一。先无限体积再将一条开链的终点送远，所有固定窗的访问次数都无迟到损失，沿链逐步削弱后的剩余二点对每个固定点几乎必趋零。[移根恒等式](work/os/vector/suffix.md)进一步确定给定整条无穷链的剩余自旋律，根点剩余时间有 $\mathrm{Beta}(N/2,1)$ 分布，剩余磁化率的期望无穷。XY [正融合分支](work/xy-threshold/remaining.md)下对几乎每条链，剩余磁化率本身无穷。当 $N\ge3$，[整层总变差估计](work/periodic-threshold/strip.md)和[周期倍增](work/periodic-threshold/doubling.md)给出每个充分大的偶周期边长上的 $\chi_L\ge cL/\log L$。若还无磁化，[带噪梯度](work/periodic-threshold/gradient.md)检出微增逆温度后某个趋零外场上梯度方差的发散。[两窗分解](work/periodic-threshold/factor.md)和[两图比较](work/periodic-threshold/metric.md)允许同时改变场和铁磁边，在内区有共同正场时定量控制根点均值的相对误差。[正场传播](work/periodic-threshold/interior.md)将 $cR/\log R$ 推到任意有限铁磁外图固定根的内区二点和。[三窗估计](work/periodic-threshold/triangle.md)还给出[横向核平方根在两张图上的比较](work/periodic-threshold/transport.md)，以及周期极限的[磁化率平方倒数](work/periodic-threshold/inverse.md)在正紧逆温度区间上的 Lipschitz 连续性，约定发散时取零。[盒内符号与正场压强](work/periodic-threshold/field.md)进一步给出 $P(h)/h^{3/2}\to\infty$。若 $N\ge3$ 两端点分离，则在中间温区必须有[长键响应与近邻响应之比的超线性放大](work/periodic-threshold/response.md)，以及[长开链的净边数补偿](work/periodic-threshold/chain.md)。还可分别用[一条轴线上的标架](work/periodic-threshold/frame.md)和[两副本的开链接触](work/periodic-threshold/contact.md)检验。

对于 $N\ge3$ 的零磁化温度，[三层单轴反射](work/periodic-threshold/reflection.md)给出一种只看零场配分的检验。三层间各加铁磁竖边 $t$，把一组竖边的一个坐标反号，所得压强损失除以 $t^3$ 在 $t\downarrow0$ 时恰趋于原单层单坐标二点的三角和的两倍。极限无穷当且仅当磁化率无穷。[两档格点噪声](work/periodic-threshold/variance.md)还有磁化率平方的极限公式，其他检验见[周期阈值索引](work/periodic-threshold/README.md)。尚无对所有严格低于磁化起点的温度统一适用的有限性证明。

在零场模型的[格点梯度中加独立高斯噪声](work/periodic-threshold/recovery.md)，通过[整函数消元](work/periodic-threshold/entire.md)能恢复任意固定有界局部读数，任意线性和的[条件残差有与系数平方和配套的次高斯上界](work/periodic-threshold/observable.md)。利用[一列参考边](work/periodic-threshold/edge.md)，单自旋在精度 $t\le1$ 下的[次高斯参数平方](work/periodic-threshold/exponential.md)至多为 $Ct^{-3}$。[双副本](work/periodic-threshold/contrast.md)和[保留边缘的熵正则输运](work/periodic-threshold/balance.md)也有这个代价。[梯度观测的演化](work/periodic-threshold/filter.md)可以检测发散的磁化率。大响应所用的[方向](work/periodic-threshold/direction.md)须由记录本身选择。若直接把独立高斯边噪声的散度作为[淬火外场](work/periodic-threshold/quenched.md)，任意固定噪声强度 $\sigma>0$ 下，所有有限 $N\ge2$、所有有限逆温度均无自发磁化，且[弱场磁化](work/periodic-threshold/pin.md)至多为 $C\exp(-c\sigma\sqrt{\log(1/h)})$。[同时撤去噪声与均匀场](work/periodic-threshold/weak.md)时，$h=o(\sigma^{12})$ 使磁化趋零，而 $\sigma^4=o(h)$ 使磁化趋于纯模型的 $m_*$。零均匀场下，任一平移不变联合 Gibbs 律的[条件单点均值](work/periodic-threshold/equivariant.md)随环境共同旋转。对于偶周期盒，$L\sigma^2\to\infty$、$\sigma\downarrow0$、均匀场趋零时，[环境与自旋的四阶熵](work/periodic-threshold/channel.md)和[两个尺度的选态](work/periodic-threshold/selection.md)表明，条件自旋律在分布中的每个聚点几乎必是单个平移纯态。恰取零均匀场时，若纯模型有序，则方向均匀随机。更弱的[磁化轴窗口](work/continuity/axis-window.md) $\sigma^2L^{3/2}\to t<\infty$、$L^3h\to H$ 则有显式随机混合律。其取向密度正比于 $\exp(m_*H\cdot e+t\sqrt{d_\beta}\,e^{\mathsf T}W e/2)$，$W$ 为实对称高斯矩阵。若 $H=0$，正反取向仍等权。在 $\sigma^2 L^{3/2}\to\infty$ 而 $L\sigma^2=O(1)$ 时，[环境二次型的主特征轴](work/continuity/axis-selection.md)确定了零均匀场下的磁化轴。取 $\sqrt{L^3}\,h/\sigma^2$ 趋于非零向量时则得到唯一的有向极大点。[对数配分的环境涨落](work/continuity/noise-wave.md)在有序区的主轴窗口与无磁化温度有不同的极限律。

在 XY 模型每个固定 $\beta<\beta_m$，[正场与零场的混合 Gram 估计](work/xy-threshold/field.md)给出 $\sum_{n\ge1}(2^n M(2^{-n})^5)^{1/2}<\infty$。若 $\beta_\chi<\beta_m$，由[根闭迹的两个平方恒等式](work/xy-threshold/closed.md)得到几乎每个中间温度在正下密度的场尺度上有[超对数的损耗放大](work/xy-threshold/criterion.md)。[二访三角界](work/xy-threshold/erasure/triangle.md)与[全阶标记](work/xy-threshold/erasure/potential.md)控制了单条根闭迹的加权耗时。[温度积分](work/xy-threshold/donor.md)和[多条闭迹的重叠](work/xy-threshold/overlap.md)各给出另一种检验。[独立删迹下界](work/xy-threshold/erasure/intersection.md)说明直接分别取样时，配分比代价可能很大。若中间温带存在，在其中几乎每个逆温度，[小场差商的局部极限](work/xy-threshold/quadrupole.md)只能保留总荷 $\pm2$，并满足线性的零场 Gibbs 条件方程。[边界读数](work/xy-threshold/boundary.md)给出这份响应的密度二阶下界。尚未排除这种放大。在几乎每个正逆温度，[固定中性余弦](work/xy-threshold/tilt.md)有单侧次高斯估计，在其中的无磁化区间还有[全矩白噪声极限](work/xy-threshold/transfer.md)，后者用 $R^{-3/2}$ 定标。如果中间温区存在，在其中几乎每个逆温度，固定一荷模板的[远距离相关](work/xy-threshold/rank.md)等于两端系数乘自旋二点再加平方可和的余项。同一组系数也给[小场磁化的线性项](work/xy-threshold/marked.md)。利用[反号偶读数的平方和界](work/xy-threshold/even.md)及[混合模板的温度变差](work/xy-threshold/exception.md)，可将逐点余项改善为任意 $\epsilon>0$ 下的 $O(|x|^{-2+\epsilon})$，并将所有有界局部读数的磁化尺度投影推广到除 Hausdorff 零维集外的整个闭区间。进一步，[极分离壳与预留半键](work/xy-threshold/separation.md)在**每个** $\beta_\chi\le\beta\le\beta_m$ 都给出了全方向的一荷二点比值极限、同一组小场系数和全矩局部磁投影，无须假设两阈值不同。这个定温结论没有给出上述几乎处处的误差速率。早先的[能量检验](work/xy-threshold/record.md)只用固定最近邻能量与普通磁窗平方的协方差。[单键三次磁读数](work/xy-threshold/star.md)的系数已能在整个区间无例外确定。假如有中间温区，其中几乎每点还有[单荷通量的统一场近似](work/xy-threshold/profile.md)。[磁化率阈值研究](work/xy-threshold/README.md)把同一组系数传到高温磁化率、低温自发磁化和零场周期盒。重要推论是[有源物理流两端局部独立](work/xy-threshold/arm.md)，适用于每个临界端点及任意趋远方向。

[反射与拼接](work/continuity/glue.md)使每个平移遍历分量都是纯态。减去各自磁化后的[红外涨落](work/continuity/ergodic.md)以 $R^{-5/2}$ 定标，在全部尺度上趋于允许退化的高斯自由场。每个有限 $N\ge2$ 的有序平移遍历态恰有 $N-1$ 个[独立等振幅的横向自由场](work/continuity/transverse.md)。在 $1/(4\pi|x|)$ 的牛顿核归一化下，每个正磁化有序态满足[严格振幅界](work/embedding/association/port-shift.md#三维有序态的严格振幅界) $m^2<\beta a_T<1$。由[最近邻能量与球谐反射代价](work/embedding/association/port-onset.md)，$\beta_{\rm ord}<G_0(N-1/10)$，其中 $G_0$ 是每条边权为一的正 Laplace 算子的原点格林核，XY 还得到 $\beta_{\rm ord}<0.48$。

[任意有限窗的联合极限](work/continuity/local-wave.md)把强对偶上的依律收敛和二阶矩收敛推广到所有平方可积局部读数，振幅允许为零。对有界 Borel 读数，[相反的阶乘估计](work/continuity/factorial.md)还给出全部混合矩收敛。先对相邻两层控制一个方向的平移差，再按总次数分解读数。向内消两层只付一个阶乘，向外更新则得到一个阶乘分母，插值后的可用矩指数倒数关于厚度成有界凸列。这个定标下的结论容许临界时为零，方差定标下的临界非高斯性另待证明。

有限图上的两键正关联已覆盖可沿两点粘合成树的[四点图及两端替换](work/longitudinal-zero/tree.md)，其中 $N\ge3$。当 $N\ge4$，[共根两键](work/longitudinal-zero/apex.md)只须删去公共根后有此结构，包含五点完全图的共根情形。这里的两键读数用底点内积，尚未覆盖一般立方格。

[单分量的对应结论](work/continuity/scalar.md)可用[两色换流](work/continuity/scalar-phase/index.md)和平移不变正边界态的[截断二点估计](work/continuity/scalar-variance/main.md)得到。有序集恰为 $(\beta_{\rm ord},\infty)$ 在 $N=1,2$ 成立。一般 $N$ 已知该集开、含充分大的逆温度，仍须排除重入。[非负动量占据数](work/lee/momentum.md)把重入与一个混合协方差的区间积分发散联系起来。另有[齐次零场周期格的两窗检验](work/continuity/radius.md)。

**任意有限分量数的 Goldstone 极限。** 对 $N\ge5$，在任意固定 $\beta>0$ 和任一零场平移遍历 Gibbs 态中，若磁化为 $me$、$m>0$，则[斜轴的稀疏观测](work/longitudinal-zero/proof.md)给 $a_L=0$，$m^2\le\beta a_T\le1$，所有单点多项式的长波也都由这 $N-1$ 个模式决定。证明将[后验观测的高频消去](work/longitudinal-zero/sparse.md)与有符号权的条件方差比较合用。任一斜轴上若有两种独立的长波，一至三次读数会迫使 $\nu(X^2-Y^2)=m$，与同点上界 $m^2<m$ 矛盾。另有[仅用三个倾角和四次以内多项式的短证](work/longitudinal-zero/short.md)，不需无穷路径的重配对。还可用[直线段上的稀疏观测](work/longitudinal-zero/line.md)和[多结果记录](work/longitudinal-zero/product.md)，使格轴上任意两点的[有界读数](work/longitudinal-zero/edge.md)在二阶意义下只剩均值旋转导数指定的横向部分。进一步，[任意有限窗的后验估计](work/longitudinal-zero/window.md)与[单轴重构](work/longitudinal-zero/local.md)处理 $N\ge5$，[双组振幅](work/longitudinal-zero/low.md)处理 $2\le N\le4$。因此在每个正磁化平移遍历态中，**全部固定有限窗**的平方可积读数只剩相同的横向自由场，系数由[均值转动导数](work/continuity/factorial.md#有序态的系数)给出。任意有界局部读数有全矩收敛。[高分量的直接证明](work/longitudinal-zero/direct.md)和[二至四分量的倾角证明](work/longitudinal-zero/tilt.md)均可省去有序态无穷路径。[零磁化时的判据](work/longitudinal-zero/critical.md)仍含条件矩阵比较。特别地，最近邻点积的这一长波为零。此前的[严格纵横差](work/embedding/association/gap.md)、[双端比较](work/longitudinal-zero/pair.md)、[局部改动](work/longitudinal-zero/maximum.md)另有有限图应用。

[平面外的自适应高斯观测](work/longitudinal-zero/localization.md)在保留一个实期望的同时，把非负平面铁磁作用降至带实场和负平方权的三分量问题。这给出[有实背景时的微分界](work/longitudinal-zero/pencil.md)和[四阶量控制下的响应](work/longitudinal-zero/reciprocal.md)。对零场球面铁磁图、任意 $N\ge2$、两非负窗 $f,g$ 与平面坐标 $z=X+\mathrm iY$，记 $D_n=\langle z_f^n\bar z_g^n\rangle/(n!\langle z_f\bar z_g\rangle^n)$，分母为正。[高荷下界](work/longitudinal-zero/charge.md)给出 $D_n\ge\prod_{k=1}^{n-1}(1-k(1-D_2))_+$。[场夹角曲率](work/longitudinal-zero/angle.md)在直径 $O(R)$、相距至少 $cR$、二阶矩有界且交叉二点一致为正的两个窗口上，给出窗和的 $1/R$ 量级归一化四阶缺口下界，尚缺与尺度无关的正下界。

对 $N\ge5$ 的有序平移遍历态和正交横轴 $Y,Z$，固定原点插入 $Y_0 Z_0$。[两条横向腿的极限](work/os/vector/ray.md)允许两个外点的涂抹尺度各自趋于无穷，核是 $\gamma G(x)G(z)$，其中 $G(x)=1/(4\pi |x|)$。由[无穷路的重配对](work/os/vector/splice.md)、[三点下界](work/os/vector/vertex.md)及[同点严格亏损](work/os/vector/deficit.md)，有 $0<\gamma<a_T^2$。两个内点重合，这与横向自旋本身的高斯极限相容。由[反射正性下的条件期望](work/os/vector/isolate.md)，给定全部自旋长波后，该二次场的条件均值恰为 $\gamma/a_T^2$ 倍的 Wick 乘积。[无限路径上的局部访问](work/os/vector/decorate.md)给出[横向长波空间的一维性](work/os/vector/one.md)，从而 $\gamma=a_T^2\nu(X_0^2-Y_0^2)/m^2$，其中 $X$ 沿磁化方向。

对[所有有限 $N\ge2$](work/os/vector/low.md) 的有序平移遍历态，取任意有界可测局部读数 $F$，减去它在磁化方向稳定子下的共同旋转及反射平均 $PF$。[全部这类读数的长波](work/continuity/observable.md)都是同一组 $N-1$ 个横向自由场的线性组合，各系数是期望的旋转导数除以 $m$。沿所有实尺度有强 Schwartz 对偶联合依律收敛和混合矩收敛。一般的 $PF-\nu F$ 由上面的全有限窗结论处理。结合纵向消失，[单标号磁化路径](work/os/vector/share.md)上的纵向导数鞅实际恒零，另见[有限闭路判据](work/os/vector/detour.md)。[连续时钟](work/os/vector/clock.md)把横向二点写成单腿路径的带权停留时间。

**有序 XY 的非齐次弱场。** 固定 $m>0$ 的温度，$\rho$ 为[齐次正场刚度的零场极限](work/lee/stiffness.md)。施加同向场 $R^{-2}a(x/R)$，其中 $a$ 连续且 $0<c\le a\le C$。在自由穷竭态中减去各点磁化，按 $R^{-5/2}$ 定标，[带标签的角度输运](work/continuity/scalar-variance/transport.md)和[二阶矩尾界](work/continuity/scalar-variance/mass.md)把[非齐次弱场定理](work/lee/resolvent.md)推到全部尺度。纵向为零，横向为协方差 $m(-(\rho/m)\Delta+a)^{-1}$ 的高斯场。对齐次场 $h$，按 $hK_h(x)/M(h)$ 抽取的终点在乘 $\sqrt h$ 后有[任意阶矩收敛](work/continuity/displacement.md)。

**任意有限分量的非齐次弱场。** 在固定有序温度，令同向场为 $R^{-2}a_{R,i}$，其中 $0<c\le a_{R,i}\le C$，格胞延拓局部弱星收敛到 $a$。自由穷竭下按各点真实均值中心化，$R^{-5/2}$ 磁窗沿[全部尺度](work/continuity/weak-profile.md)趋于 $N-1$ 个独立横向高斯场，协方差为 $m(-(\rho/m)\Delta+a)^{-1}$，纵向为零。用局部磁化的长度约束对横向场微分两次，给出核随纵向场变化的方程。

**齐次场与任意观察尺度。** 对上述全部有限分量有序相，[联合低频公式](work/continuity/crossover.md)控制 $h+|k|^2\to0$。若 $hR^2\to a<\infty$，磁窗与全部角流联合高斯，角流为横向磁场梯度的 $m/A_T$ 倍加上独立白噪声。若 $hR^2\to\infty$，磁窗另乘 $\sqrt{hR^2}$ 后成为与角流独立的横向白噪声。角流的白噪声项在两段相同。

**纵向的下一阶涨落。** 在同一非齐次弱场下，按 $R^{-2}$ 定标纵向和，任意紧子列极限都是[横向 Wick 平方之和乘 $-1/(2m)$ 再加独立余项](work/continuity/next-square.md)。即使无紧性也有方差下界及特征函数模上界。齐次外场下 $\liminf_{h\downarrow0}\sqrt h\,M'(h)\ge (N-1)(A_T/m)^{3/2}/(16\pi)$，若一列达到此下界，沿该列 $R=h^{-1/2}$ 的极限中余项消失。尚未证明普遍取等。

**严格零场的纵向窗。** [紧性与正向指数矩](work/continuity/massless-square.md)将上述独立分解延至 $h_R R^2\to a\ge0$，包括严格零场。对非负紧支测试，紧性蕴含所有正向指数矩一致有界，任一非零测试的聚点都非高斯。无需紧性就有正向 Laplace 变换及方差的下界。若 $M(h)-m=O(\sqrt h)$，则沿全部尺度紧。若首项为 $(N-1)(A_T/m)^{3/2}\sqrt h/(8\pi)$，则全部尺度上纵向场恰趋于横向 Wick 平方之和乘 $-1/(2m)$。这两个上界条件仍待证。

**纵向频谱。** [联合下界](work/continuity/longitudinal-spectrum.md)适用于 $h+|k|^2\downarrow0$ 的任意比例，严格零场有 $\liminf_{k\to0}|k|\widehat L_0(k)\ge (N-1)(A_T/m)^2/16$。同一尺度上若有任一非零频率的缩放谱有界，则极限二点在 Wick 平方项之外只允许非负接触项及正的 Yukawa 核混合。一处取等即确定整场。

**有序相的体电荷系数。** 对任意有限 $N\ge2$ 和固定 $m>0$ 的温度，$g(\mu)\sim m^2\mu^2/(2A_T)$，$e(x)\sim A_T x^2/(2m^2)$。证明用[随机反射](work/continuity/fold-spectrum.md)把均匀偏移分散到体频率，再由[条件方差](work/continuity/pressure-stiffness.md)控制体压强的二次系数。后一上界也适用于 $m=0$，不依赖增边单调性。

**磁化球面上的代价。** 固定有序温度、磁化 $mn$ 和垂直于 $n$ 的荷平面，联合压强的[凸对偶](work/continuity/magnetization-cost.md)满足 $\limsup_{x\downarrow0} I(x,mn)/x^{3/2}\le4\sqrt\pi/(3\sqrt{N-1})$。若按全极限取等，则纵向的下一阶场恰为横向 Wick 平方，尚未证明取等。

**固定中心的增压条件。** 对 $N\ge5$ 的零磁化温度，任意同向场的[两端面相对角曲率](work/center-plane/tilt-cost.md)已一致为 $o(S/n)$，$S$ 为截面积、$n$ 为端距，要求端距和方形截面边长都趋于无穷。若 $\limsup_{\mu\downarrow0}2g(\mu)\log(1/\mu)/\mu^2<1/16$，普通自由立方盒的原点沿全列收敛。尚缺该对数增益或同稿 (6) 的三点积分。若在二进周期立方体上，[净绕数等于 $\lceil L\log L\rceil$ 的概率](work/center-plane/winding-test.md)负对数除以 $L\log^3 L$ 的下极限大于 $32$，也足以推出同一固定中心结论。[平滑旋转](work/continuity/smooth-charge.md)给出 $\lfloor N/2\rfloor F(k)\le (1+\epsilon)2g(\eta)/\eta^2+C_\epsilon(k/\eta)^2$，$F$ 为单平面静态曲率。若反向能在任一 $1/\lfloor N/2\rfloor<\alpha<1$ 上把 $2g(\mu)/\mu^2$ 控制在 $F(\mu^\alpha)+o(1/\log(1/\mu))$ 内，即得所需增益。

**变温的红外极限。** 在正磁化开集内，任意有限 $N\ge2$ 的横向振幅和刚度均连续，允许[温度、实场、频率和观察尺度同时趋于极限](work/continuity/thermal-limit.md)。$N=2$ 或 $N\ge4$ 的刚度在全部正温度连续。两个临界端点的 $R^{-3/2}$ 角流都是独立于方差规范磁场的高斯白噪声，尚未确定 $R^{-1}$ 尺度。

**全温度的零动量公式。** [横截面随机分块](work/continuity/pressure-reverse.md)给出反向比较。对所有有限 $N\ge2$ 和 $\beta>0$，$\lim_{\mu\to0}2g(\mu)/\mu^2=\inf_{\mu>0}2g(\mu)/\mu^2$，等于各平移遍历态在非零频率趋零时的最大相位曲率，因而随温度上半连续。在 $N=2$ 或 $N\ge4$，零磁化时它为零。

**正交平面的电荷合并。** 任意有限连通截面上，[同时指定各平面荷的首能量](work/continuity/charge-sum.md)等于只在一个平面指定荷数绝对值之和的首能量。因此当实场垂直所有这些平面时，多化学势增压只读最大的绝对值。结合零磁化时两平面曲率相加，对 $N\ge4$ 得到 $\rho_*>0$ 当且仅当 $m>0$。三个分量仍缺零磁化到零刚度的方向。[单色配对圈](work/continuity/third-loop.md)把这一步归约到一份给定振幅的 Ising 图，已证明代数和不超过块边长平方根任意固定倍的圈对极限刚度没有贡献。若仍有正刚度，则[连接任意两个宏观球的圈数](work/continuity/loop-spread.md)依概率趋于无穷。

**磁场与多个电荷的联合极限。** [方向选择公式](work/continuity/charge-direction.md)同时取化学势 $t\lambda$、实场 $t^2H$。固定 $m>0$ 时，体增压除以 $t^2$ 趋于 $\max_{|n|=1}[m H\cdot n+\rho |T_\lambda n|^2/2]$。零磁化时则为 $\rho_*\sum_j\lambda_j^2/2$。因此 $N\ge4$ 仅用两个正交旋转平面的零场压强能区分两相，$N\ge3$ 也可用一个平面加正交实场。

**齐次弱场的全部位移矩。** 对每个固定有序温度和全部有限 $N\ge2$，记 $K_h$ 为单位横向二点，$M(h)$ 为齐次场磁化。则[正场刚度](work/continuity/warm.md) $h^2\sum_x x_1^2K_h(x)/2$ 在 $h\downarrow0$ 时趋于 $\rho=m^2/A_T$，且按概率 $hK_h(x)/M(h)$ 取样的 $\sqrt h\,x$ 连同各阶矩收敛到 Fourier 变换为 $1/(1+(\rho/m)|p|^2)$ 的位移律。[两组背景共用横向探针](work/continuity/probe-field.md)可以把均匀场在远端改为可和场，保留零场的锐常数。

**全部有限 $N\ge2$ 的有序态刚度。** 对每个固定温度和任一磁化 $me$、$m>0$ 的平移遍历态，[零场刚度张量](work/continuity/stiffness.md)在反对称生成元 $T,S$ 上等于 $(m^2/A_T)(Te\cdot Se)$，其中 $A_T$ 是单位横向磁窗的牛顿核系数。角流与全部横向磁窗有联合高斯极限，减去磁场导数后只余独立白噪声。证明将[平面旋转](work/continuity/ordered-current.md)用于倾斜的内部平面，再用[选择格边端点](work/continuity/span.md)及[变半径能量估计](work/continuity/variable.md)处理二维投影半径接近零的位置。

**有序 XY 的刚度等号。** 对每个固定有序温度，[严格零场的横向振幅](work/continuity/scalar-variance/equality.md)满足 $\rho A_T=m^2$。证明以两种方式计算同一个平面预测的旋转响应。[面上密度平方根的高斯刚性](work/continuity/orbit-score.md)和[局部配对](work/continuity/scalar-variance/slice.md)确定有界区域的极限。[两色逆矩](work/continuity/stem.md)、[外壳能量衰减](work/continuity/scalar-variance/shell.md)和[在源区消去带权总量](work/continuity/balance.md)给出[远带平方和](work/continuity/strip-tail.md)，允许撤掉空间截断。这项证明无需先证明标记核本身趋于常数。

[局部终点概率](work/continuity/road.md)和[全格平方和](work/continuity/square.md)处理 $hR^2\le1$ 的小窗。[短程扣除](work/continuity/scalar-variance/potential.md)在严格零场仍给标记势的任意阶矩。另有[两色核的协方差](work/continuity/macro-potential.md)、[象限角扩散的热方程极限](work/continuity/scalar-variance/evolution.md)及[块热浴的截面估计](work/continuity/scalar-variance/bath.md)。

## 临界 Gibbs 态

任取 $m_*=0$ 的固定温度。[分块长度](work/center-kernel/partition.md)把任意 Gibbs 态与平移不变态的总变差保留在整体正交旋转平均后的少量实读数上，每个格点只需 $\lceil(N-1)/4\rceil$ 个数。给定绝对值后的条件符号若另有唯一性，见[纯态的实场扰动](work/center-kernel/pure.md)。固定中心问题另有[自由柱判据及记录](work/center-kernel/README.md)。

固定 $\beta=\beta_{\rm ord}$。对任意有限 $N\ge2$，[平行层的反向相对熵](work/os/vector/bridge.md)将唯一性从平移不变态扩到在任意两条坐标轴方向平移不变的 Gibbs 态，无须有限图逼近。首要问题是去掉剩余平移条件，证明任意确定性外自旋下固定内盒边缘的总变差直径随外盒扩大趋于零。

[表面积以下的相对熵](work/os/vector/surface.md)给出每个固定局部测试偏离 $\pi$ 超过固定量的根点数是 $o(L^2)$，一致于所有 Gibbs 态。整格总变差可由[任一奇偶子格上的余维一投影](work/ising-ii/scalar.md)完整保留。两者都允许稀疏异常。因而[两个线性无关格平移](work/os/vector/surface.md#局部偏差的计数)已足以保证唯一性。XY 任意外角下固定窗的[非中性密度](work/continuity/mirror.md#固定窗的密度)一致由全对齐磁化控制。对全部矩，另可处理[同一闭半圆内的任意远处外角](work/lee/phase/exterior.md#共同半平面及其有限偏差)。

对全体边界和普通自由盒都可用[原点的单坐标判据](work/continuity/probe.md)。只在不含原点的两个相邻层加任意小的固定局部试验，所需上界分别为 (1) 和 (2)。另一种方法只读[共同单轴绝对值](work/continuity/magnitude.md)，对原态作一次整体随机转动后，各有限窗内一个坐标的绝对值联合律足以识别 $\pi$。在 $N=2,3$，[这个投影还保留整格总变差](work/ising-ii/overlap.md)。对 XY，只要[任一非零中性电荷的 Fourier 模长](work/ising-ii/prism/strict.md#复-fourier-模长的唯一最大化)达到 $\pi$ 的值，就已强制全态相同。即使另一端任意远移，[相对缺损](work/ising-ii/remote.md)也控制固定端点的邻边差。用[双角正弦的一步递推](work/ising-ii/prism/sine.md)，若存在其它 Gibbs 态，任一根的同一径向测试都使指定二次型严格为负，且可容许加上任意固定倍的加权梯度误差。一般重数向量上无法证明所需的反向不等式。

任意 $N$ 的[有限点削弱配分比](work/embedding/association/dilation.md)已能确定所有内积的联合律。对 XY，若有异于 $\pi$ 的极端 Gibbs 态，任取正交轴，在固定绝对值并给定符号尾后，[两色符号](work/embedding/association/split.md)都须在每点有非零条件均值，且每一色都须同时有正负无穷簇。只在[远处有限环层重抽振幅](work/embedding/association/annulus.md)还须能以正概率同时逼近两份反号核。此过程要求[每个大壳有固定的偶读数差距](work/embedding/association/barrier.md)，也要求[任意多层绝对值与一张外壳符号](work/embedding/association/relay.md)协同传递同一符号。

任取有限盒及确定性外角，固定一根轴并给出盒内各点在该轴的投影绝对值。若原自旋律趋于 $\eta$，则中心[条件符号均值在零点的极限质量](work/ising-ii/prism/atom.md)恰为 $1-\|\eta-\pi\|_{\rm TV}$。全体有限分量数另有[两个可能的分支](work/ising-ii/prism/atom.md#任意有限分量数的分支)。对 XY，若固定内盒有定量偏差，则任意正交基的[两轴折叠配分交比](work/ising-ii/prism/quadrant.md)至多是全对齐边界中心磁化平方的固定倍。

固定振幅后，[两份 Ising 符号的比较](work/embedding/association/sandwich.md)用单点磁化给出了任意外符号与全正外符号之间二点差的上下界。最近邻下界在三维重抽局部振幅后有统一的严格改进。[协方差的半正定序](work/embedding/association/hessian.md)还给出一个单位球表示。给每点附加独立的带噪符号观测，还得到[带磁化权的屏蔽不等式](work/embedding/association/screen.md)。即使先验场 $b$ 变号，只要 $B\ge |b|$，截断二点的逆矩阵增量仍在半正定序下支配对角增量 $\sinh^2 B-\sinh^2 b$。[局部折叠](work/embedding/association/fold.md)的负对数可用[割集上的双向响应](work/embedding/association/gate.md)控制。若它沿一列至多为有效尺度的对数平方阶，则[两色无穷簇的共同邻域](work/embedding/association/logarithm.md)常返。[互伴随的角方程](work/embedding/association/adjoint.md)仍有势项，不能只靠常返得到唯一性。[连续边上的角增量](work/embedding/association/cable.md)、[局部重抽](work/embedding/association/star.md)和[条件信息](work/embedding/association/fisher.md)给出控制角流的几种办法。

若上述局部交比沿一列至少为半径减半后的对齐磁化平方的固定倍数，[单轴磁化加权](work/embedding/association/palm.md)给出[逃逸点的局部极限](work/embedding/association/escape.md)。沿任何远离原点的点列，局部律都趋于 $\pi$。还可在[同一份整格振幅耦合](work/embedding/association/coupling.md)中使两份记录的绝对差形成常返网络。这些结论允许固定点仍有偏差。另一条路线用[共同增边图](work/embedding/association/merge.md)检验远环振幅改变符号的代价。

单轴磁化加权后，有两种方向相反的振幅输运。[连续路径](work/embedding/association/trajectory.md)从交换两色的振幅律出发，独立指数时刻回到原加权律。[有限簇增长](work/embedding/association/growth.md)从原律出发，每步只改变一个有限连通集，终点得到交换律。[逐簇求和](work/embedding/association/continuous.md)消去了第一色磁化导数的全部[远处余项](work/embedding/association/defect.md)，故第一色最大态磁化沿连续路径局部绝对连续。[自适应屏蔽](work/embedding/association/neumann.md)给出[速度上界](work/embedding/association/speed.md)。若第一色有序事件有正质量，[有序入口](work/embedding/association/entrance.md)要求对数导数发散，另有正概率使第二色在起点瞬时失去磁化，不要求两事发生在同一路径上。瞬时失磁时，[一条加权级数](work/embedding/association/passage.md)必然发散。保留冻结核的正磁化分支另有[从根角零开始的增长过程](work/embedding/association/chronology.md)和[常返网络上的角电流](work/embedding/association/drift.md)。尚未排除该分支。

保留[两份符号核](work/embedding/association/marked.md)或[两色开边](work/embedding/association/front.md)可分别描述运动及[终点的开边律](work/embedding/association/exit.md)。还有一条[逐边转色的无穷开迹](work/embedding/association/trail.md)。在完整的单轴加权极限上，换色后的[所有振幅与两色重数](work/embedding/association/reversal.md)恰与起点交换两色同律。[按同一份配对再换一次](work/embedding/association/involution.md)给出有序事件的对应，另有[首返公式](work/embedding/association/stack.md)和[双向无穷轨道的访问上界](work/embedding/association/return.md)。

若非参考极端态的局部折叠交比满足上述下界，[一条无穷迹以外的比较](work/embedding/association/ray-cover.md)把它的单轴振幅及开边在同一耦合中逐点、逐边压到一份对参考态绝对连续的记录之下，例外仅在这条迹上。实际的正号和负号无穷开路均须无限多次访问这条迹，尚未由此排除共存。[同一环境中的两条独立开迹](work/embedding/association/intersection.md)具有[无穷多个公共路段](work/embedding/association/splice.md)，[两色似然的乘积](work/embedding/association/evidence.md)还约束了在实际开边上读出的两个后验。

[无色配对图的逐事件比较](work/embedding/association/aligned.md)把这一分支转到普通全对齐盒。[不同轴的有序投影](work/embedding/association/tensor.md)配合[二次谐波](work/embedding/association/harmonic-readout.md)，迫使给定全部无向直线的共同正交轨道后，原点纵向均值的一阶绝对矩与对齐磁化之比沿子列趋于无穷。[较强的二阶矩判据](work/embedding/association/director.md)还需有限盒中的实际符号磁化下界。[中间窗比较](work/embedding/association/wired.md)可将这一步换成二端读数。若强二阶矩下界成立，还会迫使[投影后验的角变差](work/embedding/association/angular-cost.md)无界，可进一步只检验[振幅交叉导数](work/embedding/association/field-derivative.md)。给鬼点也保留[共同转角](work/embedding/association/haar.md)时，嵌入的零场 Ising 模型有[四点响应的路径余量](work/embedding/association/ursell-path.md)。若第二对有直接边强 $J$，其点积协方差的任意增边导数至多为两种交叉配对之和的同一导数乘 $1/\cosh(2J)$，这是[树上取等的最优系数](work/embedding/association/ursell-edge.md)。[振幅平均](work/embedding/association/strict-average.md)后仍保留严格因子。一般图上的[双真空比较](work/embedding/association/two-vacuum.md)有反例。

[任意有限分量数的单轴重构](work/embedding/association/projection.md)可去掉随机转动。甚至只在[固定厚度的一个平板](work/continuity/cap.md)内报告同一根轴的投影平方，每点只在任一预定的正测度纬带内报告数值，也足以识别临界态。尚待比较这份记录本身。对 $m_*=0$ 的 XY 模型，只记偶点第一坐标符号、奇点第二坐标符号，[每点一位且容许独立误报](work/embedding/association/bit.md)，仍有后验指数混合，给出[与一个二态规格的双向对应](work/embedding/association/bit-dual.md)。由[二值 Ward 恒等式](work/embedding/association/bit-current.md)和[螺旋报告](work/embedding/association/bit-helix.md)，在同一报告下，[梯度角流的方差](work/embedding/association/bit-energy.md)保留和损失的部分都至少占固定正比例。[任意边表](work/embedding/association/bit-edge.md)也有与其平方和配套的保留与损失下界。对两种一致小的扭转，报告的[双向相对熵](work/embedding/association/bit-twist.md)至少为两张扭转表之差的平方和乘正常数。相对于参考态，任意[逐点旋转](work/embedding/association/bit-rotation.md)后报告律的绝对连续部分由原态的参考分量及两种奇偶约定下的 Dirichlet 能量确定。若 [XY 单星 Fourier 比值矩阵](work/embedding/association/star-ratio.md)在一定有限阶内半正定，即有全律相等，但[远边削弱](work/embedding/association/star-obstacle.md)表明有限范围的 Ward 和双角正性尚不足以给此条件。全 $N$ 的[一二阶矩标记](work/embedding/association/matrix-tag.md)可检测任意矩阵边强差，且有[独立随机正交变换的单星检验](work/embedding/association/matrix-mixture.md)。在[有限字母的逐点观测](work/ising-ii/random.md)下，给定记录后的边界影响按距离指数衰减，尚待控制记录律本身。

在[严格高温的一个显式区域](work/continuity/many-trace.md)，固定有限 $N$ 有全体 Gibbs 态唯一和任意外自旋的指数混合。充分条件是 $\beta/N\le G_0-\delta$ 及 $N\delta^2\ge C\log^2(2N)$。证明由[任意半径的有质量上界](work/continuity/many-gap.md)和[投影方差](work/continuity/many-variance.md)控制方向空间的逐层损失，再[按小立方体计数](work/continuity/many-mix.md)作耦合。尚未到临界点。

[分量数和边界距离同时趋于无穷](work/continuity/many-component.md)时，在 $\beta_{\rm ord}(N)$ 或 $\beta_*(N)$，任意外自旋的固定内窗都在最大弦长的 $W_p$ 距离下趋近同一组 Haar 随机转动的向量，$1\le p<\infty$。其 Gram 矩阵是三维单位对角的无质量格林核。两个极限不要求相对速率。关键是[无限矩阵唯一性](work/continuity/many-component.md#二无平移假设的无限矩阵唯一性)，允许矩阵有负项。[球面分部积分](work/continuity/score.md)与[一列核的调和试验](work/continuity/many-column.md)给出任意外自旋在边界距离 $r$ 处的固定窗 $W_2$ 直径上界 $C_A(N^{-1/5}+r^{-1/2})$。该结论没有给出固定有限 $N$ 的唯一性。

[同时增大的临界场](work/continuity/many-field.md)以 $\sqrt{N}R^{-5/2}$ 乘自旋和。观察尺度 $R\to\infty,\ R=o(\sqrt N)$，普通自由盒半径 $L/R\to\infty$，则任意固定个分量沿全列趋于独立的无质量高斯自由场，含 Schwartz 强对偶和混合矩。相同结论适用于上述两个端点的平移不变态。任意外自旋版本要取共同 Haar 转动并将尺度限于 $o(N^{2/5})$。固定有限 $N$ 的临界非高斯性仍开。

[单点传播](work/switch/period.md)和[零场星边判据](work/switch/hub.md)把两个问题分别化为同一类检验。在原点与固定厚度平板的有限多个点之间加任意弱的正耦合，比较原点两条镜像近邻键的能量差。对普通自由盒只比较它与周期态，对全体 Gibbs 态还要在任意确定性外自旋下一致比较。

对每个固定有限窗，沿三根轴比较窗口边缘移动一步前后的总变差。任意 $s>2$ 时，[这些差的 $s$ 次幂和](work/continuity/slope.md)由稍大区域的相对熵控制。在 $m_*=0$ 时，所有 Gibbs 态于 $Q_L$ 上的该和一致为 $o(L^2)$。对[任意有限零场铁磁外图](work/ising-ii/prism/binary.md)，任意固定温度还能给 $O(L\log^2(2L))$，在 $N=2$ 给 $O(L)$。证明用[保留 $N-1$ 个坐标的密度比较](work/ising-ii/prism/hyperplane.md)和一棵固定树上的二值边读数恢复测试期望。仍需从这些和式估计走到指定点。

[按时钟逐点生长的截面](work/continuity/growing-cut.md)用相邻同心立方体上的信息增量直接支付边界梯度平方和，避开截面积因子。对普通自由盒，若沿一面延长一格后的零场参考律在半径 $l$ 的这些壳上满足常数 $O(l)$ 的对数 Sobolev 不等式，就能固定原点、沿全部整数半径收敛。对全体 Gibbs 态唯一，同温周期纯态上的一个充分条件是对大熵测试有 $o(l)$ 界。两个函数不等式仍待证明。去掉大熵限制后的 $o(l)$ 界与临界二点不可和矛盾。

另一目标是普通零场自由立方盒固定原点、全部整数半径的极限。[任意弱观测带](work/center-plane/record.md)给出一个只读远带的新判据。若有固定中心异常，则给厚度与 $L$ 同阶的远带各点独立加单位高斯噪声，只保留 $\sqrt{\log^3(2L)/L}$ 倍自旋信号，仍能以一致正优势辨别柱长相差一格的两根真实自由柱。它使用[全分量的配对路上界](work/continuity/real-wick.md)和[给定记录后的指数衰减](work/continuity/noisy-path.md)。

由[垂直平面恢复](work/center-plane/diamond.md)，只要一张固定的中心坐标平面上所有有限窗与参考态同律，就能确定全律。这个判据利用立方体的镜面对称和反射正性。对全部有限 $N\ge2$，在 $\beta\le\beta_{\rm ord}$ 时给定相邻两层后，[中间一层](work/center-plane/layer.md)对任意两侧自旋都有统一指数混合。[多标号球面回路](work/continuity/return.md)把它等价地化成有限支撑顶点削弱的配分比单侧界 (2)。$N\ge5$ 时，[分块半径](work/ising-ii/quartet.md)可把与平移不变态的整格总变差精确保留到每点 $\lceil N/4\rceil-1$ 个实数上，也可用同样个数的[非负整数](work/embedding/association/count.md)。若走[自由端配分](work/ising-ii/center.md)，把 $O(L\log^2 L)$ 改成 $o(L\log L)$ 即足够。[两键正关联的等价问题](work/continuity/permanent.md)另给一条有限矩阵路线，在[树宽至多二](work/continuity/series.md)时已由[球面卷积](work/continuity/convolution.md)证明。

若自由盒固定中心有异态，则在有限削弱后给一个点连出一组微弱的远程边，必有[两条共端点键出现定量负关联](work/switch/spoke.md)。排除这种情形的一条充分路线是证明[全部标记高斯矩阵上的共端点不等式](work/continuity/trace.md#只要共端点时)。[精确计算](work/continuity/trace.md#五个公共指标)处理了至多五个公共指标，另有允许[公共指标数随参数线性增长](work/longitudinal-zero/permanent.md)的证明及[按两圈交点求和](work/longitudinal-zero/bridge.md)的加权判据。球面极限需要在参数固定时允许标记数趋于无穷。任意阶的[路径端点公式](work/continuity/terminal.md)给出一组行和与行平方范数条件下的解析证明。有限图另可处理[两条跨割键](work/dimer-hit/bridge-index.md)、[一条任意强度测量键和小总余场](work/dimer-hit/anchor.md)及[顶点数固定、分量数充分大](work/dimer-hit/cubic/uniform.md)的任意非负耦合。双副本的[局部换线公式](work/dimer-hit/contact.md)给出各阶接触系数，但[固定和差线路后](work/dimer-hit/turn.md)已有严格负项。[任意两端图的全阶导数及球谐对数凹性](work/longitudinal-zero/terminal.md)与[乘法矩阵的二阶全正性](work/longitudinal-zero/jacobi.md)允许在两键传递中接入无树宽限制的两端旁图。[沿固定射线的最大值原理](work/switch/ray.md)还可处理一类多层增边图。

对 $N\ge4$，在固定温度 $m_*=0$ 时，若内盒有趋零的非负同向场且 $\liminf Lh_L>0$，则[两层切口估计](work/switch/wall.md#强度只需任意固定倍的逆边长)给固定中心选择 $\pi$。也可在[单个切口的稀疏网](work/switch/membrane.md)上加场。回到零场，若原自由盒中心有异态，在固定削弱后必有一列 $k_L\to\infty$、$k_L=o(L^2)$，从指定远壳均匀无放回选 $k_L$ 条等强星边再加一条，某固定近邻键的[平均下降量](work/switch/mask.md#均匀抽取固定个数)乘 $L^2$ 趋于无穷。另有[齐次均场扰动](work/switch/uniform.md)下两条不相交真键的负协方差条件。

用[有序辅助盒和等强路径](work/switch/bridge.md)可把反例放到同一强度 $\beta$ 的某个固定维数整数格子图上，两键任意远且负量一致离零。若另取任一三维有序强度 $B$，则所有有限图上的两键非负性等价于[四维固定厚度的诱导子图](work/continuity/stack.md)上远隔竖键的协方差负部一致趋零，所有边都用 $B$。这两个条件尚未排除负相关。

更强的[远处壳层公式](work/lee/mass.md#单层隔离和任意内区)用一层删除加壳外额外削弱，恢复任意零场可逼近态与 $\pi$ 的整格总变差。若不同，必有[二点和的超线性增长](work/embedding/association/damping.md#任意零场可逼近态的交叉行和)。直接的自由盒判据还有[相邻层的单点后验](work/switch/propagate.md)。[半步相对熵](work/switch/fold.md)已控制中央厚块的累计损失，仍可能集中在指定位置。用[共同参考臂](work/switch/compare.md)可以在单条接缝把局部反对称偏差归到两个有向相对熵。[中央接缝](work/switch/seam.md)把固定大小的反对称读数超过阈值的位置数压到 $O(\log^2 L)$。[正转移核反例](work/continuity/excursion.md)说明，仅有逐核支配和半步正性时，即使 $q_L/L\le2\log L-K$，也可能出现单个中央异常。[分数步端向量](work/ising-iii/fine.md)给出另一组仅需 $O(\log L)$ 个检验的条件。若中心异常，[中间场下的守恒流](work/ising-ii/prism/mass.md)必须有超过对数的能量损失，另有[确定的齐次中场检验](work/ising-ii/prism/uniform.md)，要求按弱响应加权后的开迹平均长度仍是 $o(n^2)$。同一障碍还有一个[球面输运版本](work/infrared/hodge.md)。两个方向的瞬时速率平方之和相对有限转角的距离平方必须发散。用[径向积分构造速度](work/infrared/velocity.md)，其二次代价要求两条同终点路径在增长的终点球外仍有相邻或相交。另可用[折叠角流](work/infrared/sharpness/angle.md)直接保留跨截面的二阶矩。[截面三角矩阵](work/infrared/sharpness/triangle.md)给出一个对数增益和逐尺度的一阶矩条件。

若中心异常，[真实层输运](work/center-kernel/rigid.md)说明任意耦合在一段长度至少 $cL$ 的远带上都须付出至少 $cL\log L$ 的期望平方距离。[只读一臂](work/center-kernel/gap.md)的估计还在同一张柱上比较相隔 $k$ 步的相邻层之和，给出 $k(R_{k/2}-V_0)$ 量级的输运下界。[端角响应的精确变分式](work/longitudinal-zero/variational.md)将带场的单样本估计变成四项非负代价的上界。[逐次删边的试验速度](work/center-plane/sign-speed.md)消去了最后一项，还需估计速度及其导数的二阶矩。

对 $N\ge5$ 的自由柱，[单侧荷源与端场锁定](work/center-plane/lock.md)和[截面净流](work/center-plane/current.md)已将固定中心的一个充分条件压到[两端共同的荷损失 (4)](work/center-plane/one-end.md#剩余量的符号)。单端误差已降至横截面积除以距离。[单端切面](work/center-plane/cut-charge.md)还可只看一端有负荷时的远带增压与切面反向重叠。后者由[条件圆周增边](work/center-plane/radial-cut.md)控制。用[四维半径](work/infrared/four-radius.md)代替远带时，[菱形反例](work/infrared/sharpness/diamond.md)在充分大的固定 $\beta$ 推翻了扩大半柱后的逐点单调性，临界温度的情形未决。

独立的[转移能量](work/center-kernel/README.md)路线给出一条必要条件。固定 $m_*=0$ 的正温度，若立方盒中心沿一列局部趋于异态，则对每个 $\epsilon\in(0,1)$，沿这列有概率一致离零的事件。在此事件上，[三根轴同时](work/center-kernel/cube.md)在所有 $(\log L)^{K_\epsilon}\le j\le L$ 上，较高端的层能量读数都比中心大至少 $(2-\epsilon)\log j$。还有[与各内层用同一函数比较](work/center-kernel/flux.md)的版本。现有上界仍允许该落差。另一条[转移对数路线](work/center-time/README.md)研究短虚时间的采样。

固定 $N\ge2$。对任意有限零场球面铁磁图，[开路径删标](work/dimer-hit/path-split.md)把两键协方差负部的有限常数交叉界与[两非负磁窗平方模的锐绝对值界](work/dimer-hit/amplification.md)证明为等价条件。同维度的普遍两键正关联也足以推出后者。这些条件对一般 $N$ 仍未证明。

## 临界刚度与非高斯性

**任意有限分量的非高斯判据。** 取 $\beta_{\rm ord}$ 或 $\beta_*$ 的平移不变态。若[正场相关体积](work/continuity/response-volume.md) $hM(h)\xi(h)^3$ 在零附近有界，$\xi$ 为横向二阶矩长度，则任一二点含非接触部分的标度极限在每个非负非零实 Schwartz 窗上都有严格负的四阶累积量，且存在非高斯重构子列。对每个这类窗，$\lim_{t\to\infty}2t^{-2}\log\mathbb E e^{t\Phi(f)}$ 恰为该分量二点的接触原子乘 $\|f\|_2^2$。体积上界仍待证。

**二进尺度的频率。** 若每个临界子列都满足四点 Wick 分解，则对每个固定常数 $B$，$Q(2^{-j})>B$ 和 $2^{3i}g(2^{-i})>B$ 的[指标下密度](work/continuity/volume-frequency.md)分别至少为 $1/100$ 和 $1/150$。$N=2,3,4$ 可取 $1/2$ 和 $1/3$，XY 自由磁化率端点可取 $8/13$ 和 $4/9$。任何一项失败都给出无接触的非高斯重构子列。

**轴向质量与电荷。** 固定任意正温度和 $N\ge2$，允许垂直于荷平面的实场 $H$。体化学势的[零增压区间](work/continuity/charge-mass.md)恰为 $[-\tau_H,\tau_H]$，$\tau_H$ 同时等于平面自旋二点的轴向指数衰减率、周期截面一荷能量极限和体能量在零密度的右导数。区间内部的平面磁化率等于原二点的指数加权和。

**增长荷数的检验。** 在同一 Wick 假设下，给定 $4/3\le\alpha<2$、$\epsilon>0$，对至少占上述第二个下密度的二进边长 $L$，[从一荷到 $L^\alpha$ 荷](work/continuity/charge-band.md)的每次边际能量都小于 $\epsilon L^{\alpha/2-1}$，自由或周期截面同时成立。故例如只需周期截面 $E_L(\lceil L^{4/3}\rceil)\gtrsim L$ 就足以给出非高斯子列。等价地，只需在周期立方体上证明[单个净绕数](work/continuity/heat-cost.md) $W_1=\lceil L^{4/3}\rceil$ 的概率至多为 $\exp(-cL^2)$。在 $N=2$ 或 $N\ge4$ 时，该概率负对数除以 $L^{5/3}$ 已趋于无穷。对 $N\ge3$，[平滑反射](work/continuity/charge-reflect.md)把单荷检验降到 $q=\lceil L^{2/3}d_N(L)^{2/3}\rceil$ 和 $E_L(q)\gtrsim d_N(L)$，其中 $d_{3,4}(L)=1$，更高分量取 $\log^2(2L)$。也只需在周期立方体上有 $\Pr(W_1=L)\le e^{-cL^{3/2}}$。这些全尺度检验都能给出[体增压三次上界](work/continuity/charge-test.md)，只检验指定荷处的最后一次加荷代价也够。

**正荷背景的低能谱。** 在面积 $A=L^2$ 的周期截面，$N\ge3$，第 $q-1$ 荷、关于指定余轴为奇的[最低能量](work/continuity/charge-wave.md)在零动量为 $E_q$，第一非零横动量处高出至多 $8\pi^2\beta/q$，适用于 $q\ge8\pi^2\beta$。还给出了降荷生成元的谱权和热迹中的重数。$N\ge4$ 时可在第二平面补上一荷，使总荷保持为 $q$。固定正荷密度 $q/A\to x_0\in(0,1]$、$1\le q\le A$ 时，在这个[总荷扇区](work/continuity/charge-entropy.md)中，能量不超过 $E_q+v A$ 的本征值数按重数至少为 $\exp(c A\sqrt v)$，先固定充分小的 $v>0$ 再放大截面。进一步，若至少两荷各占正比例，[把每个平面的整数荷分别固定](work/continuity/charge-split.md)后仍有这个下界。

**定荷态的大窗读数。** 正荷密度 $x>0$、各个荷占比趋于 $p_i$，若 $x=g'(\mu)$，则各个增长窗口上的[归一化荷生成元](work/continuity/charge-order.md)按有界幺正插入共同读出同一个秩一矩阵 $xww^*$，$w_i=\sqrt{p_i}e^{\mathrm i\theta_i}$，相位独立均匀。允许不同窗之间有任意时间间隔。若 $g$ 在对应化学势不可微，另有等时间的共同方向结论。对 $N\ge4$，在[密度趋零的尺度](work/continuity/charge-dilute.md)仍有相同结论，要求压强割线条件且窗口面积乘 $\mu x$ 趋于无穷，窗口边条作平滑处理。若所有临界磁场极限都满足四点 Wick 公式，可取窗口边长与 $\sqrt L$ 同阶。把荷集中在第一平面，另对[横向生成元的量子涨落](work/continuity/charge-weyl.md)以窗口平均荷的平方根归一，有序的幺正插入给出 Weyl 真空泛函。时间间隔须比窗口平均荷的阶小。对[有限时间热迹](work/continuity/charge-thermal.md)，指定两个非负荷，总和 $q\le L^2$ 不变。分荷之差的绝对值增大至少 $2\delta L^2$ 时，热迹比至多为 $C_\delta\exp(-c_\delta L^2 e^{-C_\delta a})$，$a$ 为正整数时间周期。先固定 $L$ 送 $a\to\infty$，同一比值趋于一。取任意 $N\ge2$ 的 $d$ 个平面，给定总荷 $q>0$，固定横截面先送时间趋于无穷，[非零绕数的分拆](work/continuity/charge-cycle.md)趋于 $q$ 个标号上的 Ewens 律，参数为 $d$。再送 $q\to\infty$ 得 $\mathrm{PD}(0,d)$。对同一条绕圈，[两种长度](work/continuity/charge-length.md)在各自的绕圈总量中所占的份额都趋近其绕数除以 $q$。若 $N\ge3$ 且随后 $q/L^2\to0,\ q/L^{3/2}\to\infty$，[两种宏观圈长的系数](work/continuity/charge-length-limit.md)由零场纯态的键和单点二次矩给出。零磁化时只要求 $q/L^2\to0$，两个系数均为零。对 $N\ge2$ 的周期横截面，$|q|=o(L^2)$ 时，[固定时空窗的多层读数](work/continuity/charge-local.md)的任何聚点都是平移不变 Gibbs 概率。零磁化时全列收敛，含两个临界端点。有序相若另有 $|q|/L^{3/2}\to\infty$，则极限是磁化方向在指定平面内均匀分布的纯态混合。对[定荷周期盒](work/continuity/charge-box.md)，$a,L$ 可同时任意趋于无穷，分别指定各平面整数荷且绝对值之和为 $o(L^2)$。零磁化时同样有固定窗密度全列收敛，含 $a=L$。有序相 $N\ge3$、偶周期截面、$q=o(L^2)$ 时，[首能量渐近](work/continuity/charge-ordered.md) $E_L(q)\sim q^2/(2\rho L^2)$ 和首态的平面内选态只需 $|q|/L\to\infty$（$N=3,4$）或 $|q|/(L\log L)\to\infty$（$N\ge5$）。在同一范围，[分别定荷](work/continuity/charge-plane.md)时，极限中每个平面的磁化模平方占比等于其绝对荷占比，各平面相位独立均匀。[有序 XY](work/continuity/charge-xy.md) 在 $L\ll |q|\ll L^2$ 有相同的首能量公式，允许自由及周期侧壁。在 $N\ge4$、共同化学势 $\mu$ 大于轴向质量时，[两平面化学势之差的响应](work/continuity/charge-cusp.md)在每个固定时间周期都有零一阶导数，先送周期趋于无穷则有压强尖点。

**临界时的分荷热迹检验。** 取 $N\ge4$。若所有方差规范的临界磁场极限都满足四点 Wick 公式，则在正下密度的二进尺度上，$L^{4/3}\le q\le C_\beta L^{5/3}$ 中必有一个总荷，使两平面各取近半时[扣掉首能量的对数热迹](work/continuity/charge-window-trace.md)超过任意预定常数乘 $L^{1/3}$。时间长度为 $L$。尚缺能排除此结论的上界。

**体电荷能量。** [固定密度极限](work/continuity/density-energy.md) $e(x)=\lim_{|B|\to\infty,\ q/|B|\to x} E_B(q)/|B|$ 对全部有限 $N\ge2$ 存在。上述两个临界温度均有 $\liminf_{x\downarrow0}e(x)/x^{3/2}<\infty$，零场化学势增压在正下密度的对数尺度上至少有三次量级。若这个下极限严格正，就有前述相关体积上界。尚缺严格正性。

**三维 XY 的固定点二荷融合。** 对全部 $\beta_\chi\le\beta\le\beta_m$，[二荷融合系数为零](work/xy-threshold/zero.md)。普通单臂访问远点的概率是 $o(G(x))$，并且 $K(x)=o(G(x)^2)$。证明用[无向切口](work/embedding/association/undirected-cut.md)和[两个时刻的切链](work/embedding/association/ordered-time.md)，使正融合反设下的二荷读数在同一批尺度上满足[不相容的两条界](work/xy-threshold/third.md)。因此 $(\beta_\chi-s)\chi(s)\to\infty$ 且 $M_{\beta_\chi}(h)^3/h\to\infty$。固定点融合的消失仍允许荷二二点和有幂次增长。尚未排除所有四点极限均为 Wick 的情形。

在同一闭温带，单源与真空在[一根轴的投影平方](work/xy-threshold/dormant/axis.md)上互奇。只记[带噪的单色半度数](work/xy-threshold/dormant/count.md)也可在任意远区把两者分开。反之，若两阈值严格分离，在开区间内几乎每个温度，充分弱的[有噪点积记录](work/xy-threshold/dormant/equivalence.md)给等价的两律。所用记录不同，还未由此排除中间温区。

在 $\beta_\chi$ 的 XY 自由态，[普通二点越过有界端点](work/large-charge/strictendpoint.md)给 $\limsup_R R^{3/2}G(0,Re_1)=\infty$。结合[从普通二点传到荷二](work/large-charge/outerleg.md)，若有双边纯幂比较就得到非高斯重构子列。由[双对数幂下界](work/large-charge/loglog.md)，到半径 $N$ 前的最大值至少是 $(\log\log N)^\epsilon$ 的固定倍。再由[四点行列式](work/large-charge/conedrop.md)，若 $\limsup\log X_R/\log R>5/3$，也有非高斯重构子列。尚未无条件排除缓变修正。

在边长 $n=2^k$ 的周期立方体，给每条边取整数净流 $I_e$，权重为各边修正 Bessel 函数 $I_{|I_e|}(\beta_\chi)$ 的乘积，各点守恒。$W_n$ 是一个方向上穿过任一完整截面的总净流。**证明 $\inf_{k\ge2}\Pr(W_{2^k}=0)>0$。** 这是尚未得到的估计。也可只攻[同一温度的中性剩余力](work/large-charge/slab.md)上界 $\Pi_n=O(n^{-3})$，其余前提已满足。

[零绕数比较](work/ising-ii/winding.md)和[同号双盖](work/embedding/cover.md)已将它与 $\sup_k\operatorname{Var}W_{2^k}<\infty$、周期立方体压强误差 $O(n^{-3})$、固定端扭转曲率有界相互化归。[Ising 检验](work/continuity/ising.md)用已有格点输入得到三维临界 Ising 压强误差 $\asymp n^{-3}$。

[大电荷能隙](work/large-charge/proof.md)给出偏离估计所必需的温度与接缝窗口。可在[折返公式](work/large-charge/return.md)中对两条活动迹选择探索次序。已由电荷压强积分得[周期压强下界的尺度分布](work/continuity/scale.md#无条件的对数平均)。

[两层自旋与相对角信息](work/continuity/overlap.md)给出同一个判据的观测版本。均匀随机转动第二层，已知相隔半周期的两层自旋后，对转角得到的互信息是否有界。无条件的[任意块最大相关界](work/continuity/maximal.md)已适用于全格自由态，但没有直接给出周期两层的信息上界。

## 推进方向

* **非高斯性。** 在 $\beta_\chi$，另有[荷二二点和的判据](work/large-charge/chargecriterion.md)。若 $\sum_{x\in Q_R}\langle z_x^2\bar z_0^2\rangle$ 的对数除以 $\log R$ 的上极限严格正，就有非高斯重构子列。上面的刚度条件经[联合压强](work/continuity/pressure.md)推出[正场判据](work/lee/volume.md)，排除所有二点非接触的高斯子列。另可攻[双层压力](work/dimer-hit/subtraction.md)或[镜面标记](work/sector/README.md)。
* **唯一性与共形性。** [热迹与平面信息](work/ising-ii/thermal.md)接[整层 Markov 性](work/ising-ii/plane.md)和[外部信息](work/ising-ii/rate.md)。任意混号场的同图比较在[横向](work/ising-ii/background.md)及[纵向](work/continuity/longitudinal.md)均有反例。
* **应力与 Ward。** [一次内部旋转流](work/ising-iii/current.md)及[平移荷](work/ward/charge.md)无需共形假设。对各有限 $N\ge2$ 的高温侧端点有[法向角流下界](work/ward/peak.md) $R^{-4-o(1)}$。[局域双自旋与接触推导](work/ising-iii/README.md)仍需磁场共形极限、径向谱控制和正的自旋二读数。[强竖向的各向异性临界线](work/ising-iii/plateau/README.md)上已有单轴平移通量。

各页区分 $G_{xy}=\langle s_x\cdot s_y\rangle$ 与单分量核 $G_{xy}/N$。另见三、四分量的[高温侧端点](work/os/vector/endpoint.md)和[树上单泡定理](work/sector/tree.md)。
