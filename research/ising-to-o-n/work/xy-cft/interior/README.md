# 完整盒中的任意弱根

三维最近邻零场自由 XY 在 $\beta_\chi$。W 是[非零全格距磁极限](../normalization.md)，H 是[标准柱曲率界](../../os/vector/twist.md)。下列推导待复核，外部均允许原格删弱。$M_1(s)$ 是[单根硬钉费用](../screening/single.md#单根条件)。

| 编号 | 结论 | 依赖 |
| --- | --- | --- |
| I1 | [弱根格差](regular.md)。完整盒中任意固定阶的相对位置格差，在盒单位下至多付 $C_{k,\epsilon} M_1(s)^\epsilon$。零阶给任意小幂的对数损失 | W、H、[单镜至壳](../witten/propagate.md)、[单点下界](../arm/point.md)。对数版另用[分层选阶](../marked/layers.md)及[对数幂命中](../fractal/series.md) |
| I2 | [分离一访](visit.md)。标记点与普通端两组坐标的全阶格差也只付 $M_1(s)^\epsilon$。任意固定 $\delta>0$，在距普通端至多 $c_\delta s M_1(s)^{-\delta}$ 的区域，一访已逐点双向可比 | I1、[同位二腿](../witten/pair.md)、[双弱端上矩](../wire/pair.md)、[单点换位](../saddle/average.md#在远处标记一次) |
| I3 | [固定点的方向时间](cone.md)。全程的多档指数折扣可从略小的半径开始。单点迟返另有保持 $\sqrt{b_s/b_r}$ 的版本 | I1、I2、[逐档删圈](../arm/fixed.md)、[晚到切口](../arm/weaktail.md) |
| I4 | [固定点前缀](prefix.md)。至半径 $h$ 首达的真前缀与全格单臂的总变差为 $O_\epsilon(M_1(s)^\epsilon(h/s)^\sigma)$，$\sigma>0$ 固定。首达前的定向下尾也只付任意小幂费用 | I1、I2、[混合裂腿](../arm/inherit.md)、[真实换端](../amplitude/fresh.md)、[小接线](../smoothing/pin.md)。不依赖 I3 |
| I5 | [窗口前缀](window.md)。按体窗或面窗的真实质量选起点后，I4 的费用可完全去掉。另有同一窗上的相对平移平均幂界 | W、H、I4 的换端步骤、[弱窗矩](../arm/weak.md)。不用 I1–I3。平移平均单独只需 W |
| I6 | [迟返与首达前时间](return.md)。体窗及面窗的两项均不付硬端费用。固定起点亦有 $M_1(s)^\epsilon$ 版本，下尾指数不随 $\epsilon$ 变化 | I4 或 I5、[全格迟返](../amplitude/first.md)、[全格方向时间](../arm/cone.md)、[双弱端上矩](../wire/pair.md) |
| I7 | [首入避让](entrance.md)。若 U 失效，单根纪录首入面上可令所有硬壳的增长指数至多 $2-\Delta-\kappa$，$\kappa>0$ 固定。固定入口层也可用。自由切到同阶距离的软响应还有 $1/A$ 增益 | I6、[删圈保护](../fractal/protect.md)、[重拼](../erasure/entrance.md)、[面窗传递](../arm/plane.md)、[局部覆盖](../screening/face.md)、[有孔壳](../report/cut.md)。末段另用[重设硬壳](../aperture/charge.md) |
| I8 | [尺度比增长](growth.md)。若统一内点比较失败，则每个充分大的尺度比均有 $M(K)\ge c\log K$ | W、H、[远处一次标记](../saddle/average.md)、[删圈保护](../fractal/protect.md)。不依赖 I1–I7 |
| I9 | [连通子集的覆盖](arc.md)。一条路支撑内任何宏观连通子集都需要至少 $K^{1+\sigma}$ 座相对尺度 $1/K$ 的小盒，例外质量相对硬端至多 $C\exp(-c\sqrt K\log K)$。允许所计区域也任意删弱 | H、[任意阶命中](../aperture/factorial.md)、[小接线](../smoothing/pin.md)。不依赖 I1–I8 |
| I10 | [同位二荷附普通腿](fusion.md)。格点二荷体窗和 $j$ 枚普通正腿的单镜范数及真壳一阶预测，固定倍率 $K$ 先取格距极限，至多 $C_j K^{-p_{j+2}}$ | W、H、[近对预测](../witten/pair.md)、[真二荷识别](../pole/harmonic.md)、[严格上端](../endpoint/coincidence.md)、[伸缩展开](../separated/spectrum.md)、[磁团主幂](../multiplication/lower.md) |
| I11 | [时间标记处的余图](mark.md)。扣路后仍保留高荷普通磁团响应的标记质量，以远处硬端为单位，在倍率上有任意负幂 | I10、[同场一访](../arm/pairing.md)、[分离预测](../screen/period.md)、[两团留盒](../twoleg/shell.md)。阶数随所需幂次选取 |
| I12 | [倍率与格距同时变化](uniform.md)。改用同宽镜像磁窗，扣路前后相对响应和时间标记的乘积平均在任何尺度比上有任意负幂，须在给定区间内选一枚镜距。标记位置可逐点指定 | [共同背景的同号上界](../../embedding/association/harmonic-fold.md)、[宽度](../twoleg/width.md)、[镜距选择](../twoleg/height.md)、I11 的真实切口。不依赖 I10 的极限论证 |
| I13 | [逐路混合半径](content.md)。同时为每一宏观连通子集给出 $1+\sigma$ 阶分散概率。保有正曲率的删弱环在任意 $1+\sigma+\xi$ 阶有正内容，$\xi<\lambda_2$，点数至少 $c l^{1+\sigma}/b_l$ | H、I9 的多目标估计。环结论另用 W、[一盒命中](../hitting/radial.md) |
| I14 | [两流的共同资料](current.md)。搬运一张荷表时，共边总流的全部测试可用荷矩缺额及一个二阶矩控制。带任意双背景时给出相应缺额 | 有限图、[双定向计数](../../switch/identity.md) |
| I15 | [删图的中间尺度](dense.md)。端点自由二点若几乎不降，原图和删图的实际桥在局部平滑线积分上的差有平方和界。若 U 失效，同一小块中可同时有任意小的点数比例及中间尺度的逐盒必经质量下界 | H、I14、[单镜到壳](../screen/period.md)、[逐键和体积流](../smoothing/volume.md)。U 失效项另用 W、[两端低磁化](../pruning/bilateral.md)、[最佳分区](../kelvin/bond.md) |
| I16 | [同时释放两枚端角](release.md)。通量方差 $T$ 趋大时，只要线性读数四阶矩有界，分别释放两端造成的协方差损失为秩一回归项加 $O(T^{-1/2})$。固定净荷后的特征函数比较只需二阶矩 | 有限图、[端角乘积](../../lee/phase/angle.md)、[合并双流四阶恒等式](../../continuity/cumulant.md) |
| I17 | [四次桥平均](bridge.md)。共形只须第四外幂的双端桥平均有某个略高于一阶的多项式矩，亦可只看光滑准确四形式 | W、H、(P)、[固定频带](../hodge/fixed.md)、[弱矩界](../hodge/band.md)、[桥反演](../exit/bridge.md)。所需矩尚未证明 |
| I18 | [四维切片](slice.md)。若不共形，则任意高负幂概率的事件上可留下第四外幂一阶矩的固定负幂质量。几乎每个四维方向上相应收缩的雅可比都须在固定负幂体积内小于任意预定负幂 | I17 的三形式、[凸输运及一阶矩](../exit/monge.md)。尚未排除这一现象 |
| I19 | [切片内的整球](chord.md)。I18 的压缩可发生在一个固定负幂半径的整球上，原凸收缩还须将一条直线段压至任意预定负幂 | I18、部分 Legendre 变换的凸性 |
| I20 | [发散长度](length.md)。该线段长度可取至少 $aL^\kappa$，$1/12<\kappa<3/16$，四次一阶矩可集中在连此宽度的邻域都极罕见的位置 | I18、[有界标签和整球误差](../sampling/bridge.md)、[固定频带重建](../hodge/fixed.md) |
| I21 | [仿射逼近](rank.md)。按逆输运的第 $k$ 外幂一阶矩取点，小高斯球的整像至任意预定幂都可放在一张 $k$ 维仿射面附近 | 只用固定 $k$、凸性、逆映射增长和 I19 的混合坐标估计 |
| I22 | [至多五组典型信号](branch.md)。加入整份真信号和给定平移的五次张量幂报告后，在同一小高斯球内至多有五组可分的典型信号。可在四个方向扰动抽取，边缘密度只多固定幂 | I18、I20、I21。输运须在扩充后的报告上重新计算 |
| I23 | [每组独立抽平移](trajectory.md)。各组内部有对乘积参考的多项式密度上界时，分别独立选位后的给定核有有号集中估计，组间可任意耦合 | H、[小接线](../smoothing/pin.md)、[多盒删边](../../ising-ii/annulus/twist.md)。未将同步平移改成逐组独立抽取 |
| I24 | [典型信号的矩凸组合](barycenter.md)。计入已有噪声后，坏点的五次矩槽位近于至多五个典型标签的矩凸组合。原报告上的加权方差至少 $a^2L^{2\kappa}/8$ | I20–I22、高斯扰动及凸梯度单调性 |
| I25 | [两处并列的局部质量](selector.md)。稠密表中可逼出两组各有 $1/5-o(1)$ 以上的分量，固定小球内加权质量同为最大值到任意预定负幂，且有线性个胞内发生固定幅度差或边沿平方差总量至少线性 | I24、[同时改值](../pulse/tube.md)。投影与输运都重新选择，未排除这种现象 |
| I26 | [优先匹配](priority.md)。普通高斯下，几座互远盒内测量可近于各自独立的最优匹配，允许在同一表中另加读数 | 有限维最优性。磁场应用要求 W、H、I23 的删边上盖 |
| I27 | [坐标位移](resolvent.md)。凸输运扣除原高斯后，每个等方差空间上的位移都在相应信号的闭凸包内 | 有限维高斯卷积及[凸梯度收缩](../exit/monge.md) |
| I28 | [互远盒中的共同上界](separate.md)。按归一化输运的第 $k$ 外幂加权，在主报告对应高斯的小邻域内、任意多项式有界的辅助报告上，至多 $k$ 座互远主盒失去比较 | I26、I27。主坐标保持原单位，辅助块须先除以充分大的 $a$。未给恢复原单位的误差上盖 |
| I29 | [确定性逆热流的速度](speed.md)。若不共形，沿该流以精度为时间积分前四个协方差特征值，在整个线性区间有 $l^{-C_\epsilon}e^{-(1+\epsilon)u/2}$ 的尾概率下界（事件为积分至少 $u$）。另给终端伸长的分层必要条件 | W、[格架试验](../pulse/gaussian.md)、[移动参数](../sampling/analytic.md)、[虚轴反演](../sampling/speed.md)。联合路径与布朗时钟不同 |
| I30 | [整张白报告上的确定性流](white.md)。I29 的概率下界可用齐次立方体白表。沿同一末表反推时，所有固定阶后验累积量的时间积分有高矩网格幂次误差 | I29、[单时刻投影差](../sampling/continuum.md)。仍缺一处严格超过 $1/2$ 的指数上尾 |
| I31 | [近端重抽](remote.md)。普通高斯下的主盒优先匹配误差，不付辅助管全长，远端按平方 Hellinger 距离的近一次幂计费 | I26、[正距模板](../report/wire.md)、[整表方差](../exit/annulus.md)。对单管另见[保留主盒的全格耦合](../multiplication/tube.md) |
| I32 | [给定整面的弱 Poincaré 估计](plane.md)。与平面保留正隙 $\delta$ 的上下两侧原格白报告，固定容差 $\eta$ 所需精度幂至多 $C_\eta\delta^{-2}$。另给任意联合事件在扩大间距后的幂上盖 | [原格尺度界](../twoleg/design.md)、[真外部格差](../aperture/kernel.md)、[整层转移](../../ising-ii/plane.md)、[投影高频似然](../isolation/project.md)。[共同标签检验](../screening/gradient.md)的贴面层尚未处理 |

[尺度比上的增长下限](../saddle/average.md)取遍全部原格半径。I1 尚不能把只依赖 $s$ 的任意小对数幂费用换成只依赖尺度比的费用。[无标记的单端检验](../pruning/window.md)要求给定分隔带与终端窗留出固定正间隙。I6 的方向时间允许根到观测区有截断，但截断与盒半径之比仍进入误差，因此尚不能推出该检验。
