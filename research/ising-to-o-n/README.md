# 三维临界球面自旋

[问题](ENTRY.md) · [主要结论与条件](output/README.md) · [Ising I、II、III 的源码入口](input/README.md)

研究稿，尚待复核。最近邻三维 XY 采用零场自由态。$\beta_\chi$ 是自由磁化率首次发散点，$\beta_m$ 是固定角磁化阈值。两个端点均有[非零 Wightman 重构子列](work/os/field.md)。[双流换向](work/continuity/current.md)给出 $m^+(\beta_m)=0$，[有序区的延伸](work/continuity/order.md)给出全温度的[平移不变态分类](work/continuity/state.md)。尚未由此证明两阈值相同。

[镜面折叠](work/sector/fold.md)现已给出 XY 的反射差分下界。对 $\beta_\chi\le\beta\le\beta_m$，[尺度推论](work/os/reflection.md)有 $X_R/R^{4/3}\to\infty$、$B_R\ge c\log R$，并有同一列尺度使 $X_r/X_R\le C(r/R)^{3/2}$ 对所有 $1\le r\le R$ 成立。还要把指数严格推过 $3/2$ 并去掉子列限制。

[两流解耦](work/continuity/decouple.md)配合[镜像质量层](work/infrared/barrier.md)证明[零动量刚度为正当且仅当自发磁化为正](work/continuity/onset.md)。在 $\beta_\chi$ 与 $\beta_m$ 均有 $\mathcal T_R=o(R)$、$\operatorname{Var}W_n=o(n)$。还需要将次线性加强为有界。

**全体有限 $N\ge2$ 的平移不变态与临界重构。** [磁化长度定理](work/continuity/sphere.md)给出每个正温度全部平移遍历 Gibbs 态的磁化长度相同，且随温度连续。给定方向的最大磁化态唯一。全体平移不变态恰是它们的混合。对 $N\ge4$，证明的关键是[稀疏单点权的淬火变分式](work/continuity/quenched.md)和[单点球谐正性](work/embedding/charge-axis.md)。三分量用[稀疏铁磁改动与压强延拓](work/continuity/anneal.md)。等长推出连续性及支撑面唯一推出面对角反射正性各有一条[有限周期证明](work/continuity/periodic.md)。

在[周期磁化率端点](work/continuity/endpoint.md) $\beta_*$ 与[体磁化起点](work/continuity/boundary.md) $\beta_{\rm ord}$，均可固定温度、取偶周期立方体。无限体积极限是唯一平移不变 Gibbs 态且为纯态，方差归一磁场具有非零 Wightman 重构子列。[两种荷源和斜镜反射](work/os/angular.md)给多分量场的分离旋转，[接触配对](work/os/contact.md)在任意收敛网格上延拓到所有联合矩，三阶及以上连通矩无对角质量。[同一插入间距的截断链](work/os/time.md)直接给出任意混合词的全复时间延拓、增长界及正实时间复原。普通自由盒在 $N\le4$ 时也有[同一深内点极限](work/ising-ii/positive.md)，一般 $N$ 可[选择趋近中心的观测点](work/os/vector/root.md)。尚未证明两端点相等。[四点刚性](work/dimer-hit/rigidity.md)把非高斯性化为一个正窗的严格四阶缺口。

对于任意有限 $N\ge2$ 的零场偶周期极限，只要二点不可和，[多次切链和短弦计数](work/periodic-threshold/chord.md)给出 $X_r/r\to\infty$、$r^2g(r e_1)\to\infty$，并且 $\sum_{j\ge0}(2^j/X_{2^j})^{1+\epsilon}<\infty$ 对每个 $\epsilon>0$ 成立。两个端点各自满足此前提。当 $N\ge3$，[整层总变差估计](work/periodic-threshold/strip.md)和[周期倍增](work/periodic-threshold/doubling.md)给出每个充分大的偶周期边长上的 $\chi_L\ge cL/\log L$。若还无磁化，[带噪梯度](work/periodic-threshold/gradient.md)检出微增逆温度后某个趋零外场上梯度方差的发散。[两窗分解](work/periodic-threshold/factor.md)和[两图比较](work/periodic-threshold/metric.md)允许同时改变场和铁磁边，在内区有共同正场时定量控制根点均值的相对误差。[正场传播](work/periodic-threshold/interior.md)将 $cR/\log R$ 推到任意有限铁磁外图固定根的内区二点和。[三窗估计](work/periodic-threshold/triangle.md)还给出[横向核平方根在两张图上的比较](work/periodic-threshold/transport.md)，以及周期极限的[磁化率平方倒数](work/periodic-threshold/inverse.md)在正紧逆温度区间上的 Lipschitz 连续性，约定发散时取零。[盒内符号与正场压强](work/periodic-threshold/field.md)进一步给出 $P(h)/h^{3/2}\to\infty$。若 $N\ge3$ 两端点分离，则在中间温区必须有[长键响应与近邻响应之比的超线性放大](work/periodic-threshold/response.md)，以及[长开链的净边数补偿](work/periodic-threshold/chain.md)。还可分别用[一条轴线上的标架](work/periodic-threshold/frame.md)和[两副本的开链接触](work/periodic-threshold/contact.md)检验。

在零场模型的[格点梯度中加独立高斯噪声](work/periodic-threshold/recovery.md)，通过[整函数消元](work/periodic-threshold/entire.md)能恢复任意固定有界局部读数，任意线性和的[条件残差有与系数平方和配套的次高斯上界](work/periodic-threshold/observable.md)。利用[一列参考边](work/periodic-threshold/edge.md)，单自旋在精度 $t\le1$ 下的[次高斯参数平方](work/periodic-threshold/exponential.md)至多为 $Ct^{-3}$。[双副本](work/periodic-threshold/contrast.md)和[保留边缘的熵正则输运](work/periodic-threshold/balance.md)也有这个代价。[梯度观测的演化](work/periodic-threshold/filter.md)可以检测发散的磁化率。大响应所用的[方向](work/periodic-threshold/direction.md)须由记录本身选择。

在 XY 模型每个固定 $\beta<\beta_m$，[正场与零场的混合 Gram 估计](work/xy-threshold/field.md)给出 $\sum_{n\ge1}(2^n M(2^{-n})^5)^{1/2}<\infty$。若 $\beta_\chi<\beta_m$，由[根闭迹的两个平方恒等式](work/xy-threshold/closed.md)得到几乎每个中间温度在正下密度的场尺度上有[超对数的损耗放大](work/xy-threshold/criterion.md)。[二访三角界](work/xy-threshold/erasure/triangle.md)与[全阶标记](work/xy-threshold/erasure/potential.md)控制了单条根闭迹的加权耗时。[温度积分](work/xy-threshold/donor.md)和[多条闭迹的重叠](work/xy-threshold/overlap.md)各给出另一种检验。[独立删迹下界](work/xy-threshold/erasure/intersection.md)说明直接分别取样时，配分比代价可能很大。若中间温带存在，在其中几乎每个逆温度，[小场差商的局部极限](work/xy-threshold/quadrupole.md)只能保留总荷 $\pm2$，并满足线性的零场 Gibbs 条件方程。[边界读数](work/xy-threshold/boundary.md)给出这份响应的密度二阶下界。尚未排除这种放大。在几乎每个正逆温度，[固定中性余弦](work/xy-threshold/tilt.md)有单侧次高斯估计，在其中的无磁化区间还有[全矩白噪声极限](work/xy-threshold/transfer.md)，后者用 $R^{-3/2}$ 定标。如果中间温区存在，在其中几乎每个逆温度，固定一荷模板的[远距离相关](work/xy-threshold/rank.md)等于两端系数乘自旋二点再加平方可和的余项。同一组系数也给[小场磁化的线性项](work/xy-threshold/marked.md)。这个满测集结论不能直接用于指定临界点。

[反射与拼接](work/continuity/glue.md)使每个平移遍历分量都是纯态。减去各自磁化后的[红外涨落](work/continuity/ergodic.md)以 $R^{-5/2}$ 定标，在全部尺度上趋于允许退化的高斯自由场。每个有限 $N\ge2$ 的有序平移遍历态恰有 $N-1$ 个[独立等振幅的横向自由场](work/continuity/transverse.md)。[任意有限窗的联合极限](work/continuity/local-wave.md)把强对偶上的依律收敛和二阶矩收敛推广到所有平方可积局部读数，振幅允许为零。对有界 Borel 读数，[相反的阶乘估计](work/continuity/factorial.md)还给出全部混合矩收敛。先对相邻两层控制一个方向的平移差，再按总次数分解读数。向内消两层只付一个阶乘，向外更新则得到一个阶乘分母，插值后的可用矩指数倒数关于厚度成有界凸列。这个定标下的结论容许临界时为零，方差定标下的临界非高斯性另待证明。

[单分量的对应结论](work/continuity/scalar.md)另列已有 Ising 定理的输入。有序集恰为 $(\beta_{\rm ord},\infty)$ 在 $N=1,2$ 成立。一般 $N$ 已知该集开、含充分大的逆温度，仍须排除重入。[非负动量占据数](work/lee/momentum.md)把重入与一个混合协方差的区间积分发散联系起来。另有[齐次零场周期格的两窗检验](work/continuity/radius.md)。

**任意有限分量数的 Goldstone 极限。** 对 $N\ge5$，在任意固定 $\beta>0$ 和任一零场平移遍历 Gibbs 态中，若磁化为 $me$、$m>0$，则[斜轴的稀疏观测](work/longitudinal-zero/proof.md)给 $a_L=0$，$m^2\le\beta a_T\le1$，所有单点多项式的长波也都由这 $N-1$ 个模式决定。证明将[后验观测的高频消去](work/longitudinal-zero/sparse.md)与有符号权的条件方差比较合用。任一斜轴上若有两种独立的长波，一至三次读数会迫使 $\nu(X^2-Y^2)=m$，与同点上界 $m^2<m$ 矛盾。另有[仅用三个倾角和四次以内多项式的短证](work/longitudinal-zero/short.md)，不需无穷路径的重配对。还可用[直线段上的稀疏观测](work/longitudinal-zero/line.md)和[多结果记录](work/longitudinal-zero/product.md)，使格轴上任意两点的[有界读数](work/longitudinal-zero/edge.md)在二阶意义下只剩均值旋转导数指定的横向部分。进一步，[任意有限窗的后验估计](work/longitudinal-zero/window.md)与[单轴重构](work/longitudinal-zero/local.md)处理 $N\ge5$，[双组振幅](work/longitudinal-zero/low.md)处理 $2\le N\le4$。因此在每个正磁化平移遍历态中，**全部固定有限窗**的平方可积读数只剩相同的横向自由场，系数由[均值转动导数](work/continuity/factorial.md#有序态的系数)给出。任意有界局部读数有全矩收敛。[高分量的直接证明](work/longitudinal-zero/direct.md)和[二至四分量的倾角证明](work/longitudinal-zero/tilt.md)均可省去有序态无穷路径。[零磁化时的判据](work/longitudinal-zero/critical.md)仍含条件矩阵比较。特别地，最近邻点积的这一长波为零。此前的[严格纵横差](work/embedding/association/gap.md)、[双端比较](work/longitudinal-zero/pair.md)、[局部改动](work/longitudinal-zero/maximum.md)另有有限图应用。

[平面外的自适应高斯观测](work/longitudinal-zero/localization.md)在保留一个实期望的同时，把非负平面铁磁作用降至带实场和负平方权的三分量问题。这给出[有实背景时的微分界](work/longitudinal-zero/pencil.md)和[四阶量控制下的响应](work/longitudinal-zero/reciprocal.md)。对零场球面铁磁图、任意 $N\ge2$、两非负窗 $f,g$ 与平面坐标 $z=X+\mathrm iY$，记 $D_n=\langle z_f^n\bar z_g^n\rangle/(n!\langle z_f\bar z_g\rangle^n)$，分母为正。[高荷下界](work/longitudinal-zero/charge.md)给出 $D_n\ge\prod_{k=1}^{n-1}(1-k(1-D_2))_+$。[场夹角曲率](work/longitudinal-zero/angle.md)在直径 $O(R)$、相距至少 $cR$、二阶矩有界且交叉二点一致为正的两个窗口上，给出窗和的 $1/R$ 量级归一化四阶缺口下界，尚缺与尺度无关的正下界。

对 $N\ge5$ 的有序平移遍历态和正交横轴 $Y,Z$，固定原点插入 $Y_0 Z_0$。[两条横向腿的极限](work/os/vector/ray.md)允许两个外点的涂抹尺度各自趋于无穷，核是 $\gamma G(x)G(z)$，其中 $G(x)=1/(4\pi |x|)$。由[无穷路的重配对](work/os/vector/splice.md)、[三点下界](work/os/vector/vertex.md)及[同点严格亏损](work/os/vector/deficit.md)，有 $0<\gamma<a_T^2$。两个内点重合，这与横向自旋本身的高斯极限相容。由[反射正性下的条件期望](work/os/vector/isolate.md)，给定全部自旋长波后，该二次场的条件均值恰为 $\gamma/a_T^2$ 倍的 Wick 乘积。[无限路径上的局部访问](work/os/vector/decorate.md)给出[横向长波空间的一维性](work/os/vector/one.md)，从而 $\gamma=a_T^2\nu(X_0^2-Y_0^2)/m^2$，其中 $X$ 沿磁化方向。

对[所有有限 $N\ge2$](work/os/vector/low.md) 的有序平移遍历态，取任意有界可测局部读数 $F$，减去它在磁化方向稳定子下的共同旋转及反射平均 $PF$。[全部这类读数的长波](work/continuity/observable.md)都是同一组 $N-1$ 个横向自由场的线性组合，各系数是期望的旋转导数除以 $m$。沿所有实尺度有强 Schwartz 对偶联合依律收敛和混合矩收敛。一般的 $PF-\nu F$ 由上面的全有限窗结论处理。结合纵向消失，[单标号磁化路径](work/os/vector/share.md)上的纵向导数鞅实际恒零，另见[有限闭路判据](work/os/vector/detour.md)。[连续时钟](work/os/vector/clock.md)把横向二点写成单腿路径的带权停留时间。

## 临界 Gibbs 态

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

[任意有限分量数的单轴重构](work/embedding/association/projection.md)可去掉随机转动。甚至只在[固定厚度的一个平板](work/continuity/cap.md)内报告同一根轴的投影平方，每点只在任一预定的正测度纬带内报告数值，也足以识别临界态。尚待比较这份记录本身。对 $m_*=0$ 的 XY 模型，只记偶点第一坐标符号、奇点第二坐标符号，[每点一位且容许独立误报](work/embedding/association/bit.md)，仍有后验指数混合，给出[与一个二态规格的双向对应](work/embedding/association/bit-dual.md)。由[二值 Ward 恒等式](work/embedding/association/bit-current.md)和[螺旋报告](work/embedding/association/bit-helix.md)，在同一报告下，[梯度角流的方差](work/embedding/association/bit-energy.md)保留和损失的部分都至少占固定正比例。在[有限字母的逐点观测](work/ising-ii/random.md)下，给定记录后的边界影响按距离指数衰减，尚待控制记录律本身。

[单点传播](work/switch/period.md)和[零场星边判据](work/switch/hub.md)把两个问题分别化为同一类检验。在原点与固定厚度平板的有限多个点之间加任意弱的正耦合，比较原点两条镜像近邻键的能量差。对普通自由盒只比较它与周期态，对全体 Gibbs 态还要在任意确定性外自旋下一致比较。

对每个固定有限窗，沿三根轴比较窗口边缘移动一步前后的总变差。任意 $s>2$ 时，[这些差的 $s$ 次幂和](work/continuity/slope.md)由稍大区域的相对熵控制。在 $m_*=0$ 时，所有 Gibbs 态于 $Q_L$ 上的该和一致为 $o(L^2)$。对[任意有限零场铁磁外图](work/ising-ii/prism/binary.md)，任意固定温度还能给 $O(L\log^2(2L))$，在 $N=2$ 给 $O(L)$。证明用[保留 $N-1$ 个坐标的密度比较](work/ising-ii/prism/hyperplane.md)和一棵固定树上的二值边读数恢复测试期望。仍需从这些和式估计走到指定点。

另一目标是普通零场自由立方盒固定原点、全部整数半径的极限。[多标号球面回路](work/continuity/return.md)把它等价地化成有限支撑顶点削弱的配分比单侧界 (2)。$N\ge5$ 时，[分块半径](work/ising-ii/quartet.md)可把与平移不变态的整格总变差精确保留到每点 $\lceil N/4\rceil-1$ 个实数上，也可用同样个数的[非负整数](work/embedding/association/count.md)。若走[自由端配分](work/ising-ii/center.md)，把 $O(L\log^2 L)$ 改成 $o(L\log L)$ 即足够。[两键正关联的等价问题](work/continuity/permanent.md)另给一条有限矩阵路线，在[树宽至多二](work/continuity/series.md)时已由[球面卷积](work/continuity/convolution.md)证明。

若自由盒固定中心有异态，则在有限削弱后给一个点连出一组微弱的远程边，必有[两条共端点键出现定量负关联](work/switch/spoke.md)。排除这种情形的一条充分路线是证明[全部标记高斯矩阵上的共端点不等式](work/continuity/trace.md#只要共端点时)。[精确计算](work/continuity/trace.md#五个公共指标)处理了至多五个公共指标，球面极限需要标记数趋于无穷。任意阶的[路径端点公式](work/continuity/terminal.md)给出一组行和与行平方范数条件下的解析证明。有限图另可处理[两条跨割键](work/dimer-hit/bridge-index.md)、[一条任意强度测量键和小总余场](work/dimer-hit/anchor.md)及[顶点数固定、分量数充分大](work/dimer-hit/cubic/uniform.md)的任意非负耦合。双副本的[局部换线公式](work/dimer-hit/contact.md)给出各阶接触系数，但[固定和差线路后](work/dimer-hit/turn.md)已有严格负项。[沿固定射线的最大值原理](work/switch/ray.md)还可处理一类多层增边图。

对 $N\ge4$，在固定温度 $m_*=0$ 时，若内盒有趋零的非负同向场且 $\liminf Lh_L>0$，则[两层切口估计](work/switch/wall.md#强度只需任意固定倍的逆边长)给固定中心选择 $\pi$。也可在[单个切口的稀疏网](work/switch/membrane.md)上加场。回到零场，若原自由盒中心有异态，在固定削弱后必有一列 $k_L\to\infty$、$k_L=o(L^2)$，从指定远壳均匀无放回选 $k_L$ 条等强星边再加一条，某固定近邻键的[平均下降量](work/switch/mask.md#均匀抽取固定个数)乘 $L^2$ 趋于无穷。另有[齐次均场扰动](work/switch/uniform.md)下两条不相交真键的负协方差条件。

用[有序辅助盒和等强路径](work/switch/bridge.md)可把反例放到同一强度 $\beta$ 的某个固定维数整数格子图上，两键任意远且负量一致离零。若另取任一三维有序强度 $B$，则所有有限图上的两键非负性等价于[四维固定厚度的诱导子图](work/continuity/stack.md)上远隔竖键的协方差负部一致趋零，所有边都用 $B$。这两个条件尚未排除负相关。

更强的[远处壳层公式](work/lee/mass.md#单层隔离和任意内区)用一层删除加壳外额外削弱，恢复任意零场可逼近态与 $\pi$ 的整格总变差。若不同，必有[二点和的超线性增长](work/embedding/association/damping.md#任意零场可逼近态的交叉行和)。直接的自由盒判据还有[相邻层的单点后验](work/switch/propagate.md)。[半步相对熵](work/switch/fold.md)已控制中央厚块的累计损失，仍可能集中在指定位置。用[共同参考臂](work/switch/compare.md)可以在单条接缝把局部反对称偏差归到两个有向相对熵。[中央接缝](work/switch/seam.md)把固定大小的反对称读数超过阈值的位置数压到 $O(\log^2 L)$。[正转移核反例](work/continuity/excursion.md)说明，仅有逐核支配和半步正性时，即使 $q_L/L\le2\log L-K$，也可能出现单个中央异常。[分数步端向量](work/ising-iii/fine.md)给出另一组仅需 $O(\log L)$ 个检验的条件。若中心异常，[中间场下的守恒流](work/ising-ii/prism/mass.md)必须有超过对数的能量损失，另有[确定的齐次中场检验](work/ising-ii/prism/uniform.md)，要求按弱响应加权后的开迹平均长度仍是 $o(n^2)$。同一障碍还有一个[球面输运版本](work/infrared/hodge.md)。两个方向的瞬时速率平方之和相对有限转角的距离平方必须发散。用[径向积分构造速度](work/infrared/velocity.md)，其二次代价要求两条同终点路径在增长的终点球外仍有相邻或相交。另可用[折叠角流](work/infrared/sharpness/angle.md)直接保留跨截面的二阶矩。[截面三角矩阵](work/infrared/sharpness/triangle.md)给出一个对数增益和逐尺度的一阶矩条件。

## 临界刚度与非高斯性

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
