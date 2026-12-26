# 平面角势与实格距选择

三维最近邻自由 XY 在 $\beta_\chi$，未认同磁化阈值。以下为研究推导，待复核。**全列唯一与共形仍未得出。** 本目录分两种量词。第一种要排除任意晚的格距偏离，第二种只在若干长前缀上取一条兼具非高斯性和角势取等的列。

**原格上的定量结论。** [近展开角的幂次收缩](power.md)给出 $\rho>0$，在任何前缀 $0\le t\le k\log 2$，近展开角一阶矩、直臂小角积分、双肩力和作功的代价均至多为 $C b^\rho P_k$，实际有限割线的损失积分至多为 $C v^{\rho/(3+3\rho)}P_k$。无需压强均值界。下表仍列出通向这个结论的较弱估计，幂次证明只使用其中的几何比较和原格恒等式。

## 结果与依赖

| 结论 | 直接输入 | 条件与未决项 |
|---|---|---|
| [局部压强选角 (5)](transport.md#同一张表的斜率)在同一时间窗、同一半径试验上给全时间斜率下界，留下作功和可换到任意内部实角的角导数 | [原格角输运](../modular/angle.md)、[有号原始函数](../modular/variation.md)、[公共顶弧](../modular/shelf.md)、[割线](../modular/secant.md) | 需一个很慢的指数包络有限。二进压强前缀均值有界足够，仍未证。[单侧上界 (6)](transport.md#用未来一侧的稀疏读数给共同上界)另给只须一列时刻的共终判据 |
| [全列选择](endpoint.md)只要求固定相对臂长的下极限再送臂长趋零，不要求收敛速率 | 上一项、[角势正部](../modular/top.md)、[场律轨道](../normalization.md)、[完美子集](../isolation/passage.md) | 需共终上界、完整条带下界、取等识别、同场物理试验、等式族的局部条件。[只比较一次访问内的端点](endpoint.md#只比较一次访问内的端点)，其势差只须遗漏任意小的一列数，亦可[只识别整段平静中的场](endpoint.md#只识别整段平静中的场)。若下界误差按几何臂长可和，平静窗内各有一个压强受控时刻就可换回固定开角的比较顺序 |
| [快速缩角的圆盘选择](disk.md)把角势、导数和作功直接换成圆盘读数，并能先固定臂长再沿平静列取等 | [切盘和半圆盘](../modular/trapezoid.md)、[双肩变分](../modular/fillet.md)、[三档半径](../fixed/kernel.md) | 幂次上界为原格结果。全列斜率需固定臂长下界，不需压强前缀均值，共终上界只须一列 $H_j$ 受控。快速缩角时离切线高度已小于一格，若压强增长足够慢可令[实际高度仍发散](disk.md#切点高度仍趋无穷的开角)，同场端点须另证 |
| [多边形的角度变分 (2)](polygon.md#结论)将固定二进边数的熵差写成同一方形基准及无限凸角积分 | [端点积分](../modular/trapezoid.md)、[平均矩形](../modular/mean.md)、[平带起步](../action/start.md) | 原格，误差对数时间积分按实际压强计费，常数可依赖边数 |
| [前缀恒等式 (2)](prefix.md#选择前缀)把平均割线减条带率精确写成 $c_*/\pi-2\alpha=y-x-j_0$。非负时，零角原子和角作功的均值均消失 | 上一项、[同高延伸](../secant/extension.md)、[圆角径向式](../secant/round.md)、[正向删角](../modular/secant.md)、[角输运](../modular/angle.md) | 只需压强前缀均值的下极限有限。[方环闭口 (6)](../secant/ring.md#有号的完整前缀)将负部精确分成方环条件信息的一次增长率和近展开角导数，第二项由下述两折点比较消去。另有[按压强计的版本](prefix.md#当前缀均值发散时) |
| [一端靠近顶点的条件信息](corner.md#不同距离的代价)给 $\alpha$ 的精确读数，两边距顶点可比的接触对 $\alpha$ 贡献为零 | 上两项及原格两点条件互信息 | 两折点比较还排除距离比趋零时的集中 |
| [双肩作功的分解](work.md)给任意有界标签的共同两尺度费用。总量平衡时，作功均值的缩角极限恰为零角质量，方环闭口没有一次增长 | [圆角](../secant/cap.md)、[等半径作功](../secant/work.md)、[闭口](../secant/ring.md)、前缀恒等式 | 两尺度上盖为原格式，平均分解使用前缀下极限条件。缩角后作功的均值由下述两折点比较消去 |
| [同侧和异侧的薄带](same.md)在固定横向间距下，沿直线给定半平面时，条件信息的前缀积分为 $o(h)P_k$，$h$ 为相对带宽 | [直线带](../action/start.md)、[角的局部式](../secant/corner.md)、凸角积分的角带差 | 原格，按压强计。异侧时在两带间挖去一段同厚的带，改用另一条平行线 |
| [两相反折点 (1)](straight.md)给 $m_b(k\log 2)\lesssim (1+\lvert\log b\rvert)^{-q}P_k$，$q=(1-\sigma)^3/64$。在所选前缀上 $\alpha=j_0=p_*=0$，所以 $x-f(0+)=x-y=n_*$ | 上一项、两侧折线截断、拉开两折点的阶梯熵差和双肩分解 | 第一项为原格定理，推论使用前缀下极限条件。仍须控制方环闭口的增长率 $n_*$ 和局部时间窗中的抵消 |
| [直臂零角、割线和双肩作功 (1)、(2)](tip.md)对每个 $k$ 给出同样的对数下降率，控制角带积分、$Y-F_v$ 的积分、可比半径的末端力及作功积分 | 上一项、[孤立角转动](../secant/line.md)、[圆角割线](../secant/round.md)、[作功的一致公式](../secant/work.md) | 原格，除数为整个前缀的实际费用 $P_k$，在指定平移根上仍须另控 |
| [可和的角度误差](shift.md)在 $L_b=1+\lvert\log b\rvert$ 下给 $C e^{-c L_b^{1/3}}P_{k+\lceil C L_b^{2/3}\rceil}$，用于凸角积分和阶梯差。直臂、割线、力和作功只需 $C e^{-c L_b^{1/3}}P_k$ | [可斜着延伸的一端](same.md#允许一端斜着延伸)、近远两翼换参考线、阶梯熵差和单侧圆角替换 | 原格。直臂、割线、力和作功在取极限前已可将角误差乘任意对数幂求和 |
| [原格的正幂 (1)、(7) 至 (9)](power.md)还给最薄一翼高度 $hR$ 时，任意长两翼的同侧、异侧条件信息积分至多为 $C h^{1+\rho}P_k$ | 长臂截断、对向阶梯、近远两翼换参考线、角带差的有限次平均 | 指数只取存在性，允许很小。按实际前缀付费，不推出 $P_k=O(k)$ |
| [下降中的良时刻选择](good.md)只在局部费用受控的平静中心比较固定角试验，不另假设每个平静窗内有良时刻 | 角度误差的可和性、[一次访问与完美子集](../isolation/passage.md)、总量盘势 | 需 $P_k=O(k)$、单位平静场固定或[整段的严格单调量](good.md#只在整段平静场上使用严格单调量)、完美集条件及二倍时间段上盘势负变差的一致绝对连续性，后者可由 $m'(t)\ge-C/t$ 保证 |
| [一枚指数核的平均负部](window.md)给同一条非高斯复返场的完整局部平衡、零角无原子及一列平静实角窗 | 前缀恒等式、[双向复返](../../non-gaussianity/recurrence/window.md)、[有限窗口](../modular/selection.md)、[两种零点](../secant/limit.md) | 需前缀下极限有限及文中的一次负部检验。仍须将取等接到磁场 |

## 与 Ising II 的关系

[主定理](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/UniqueLimit.lean#L29)先调用 [plane_endpoint](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/AngularEndpoint.lean#L28) 选表和等式场，再在同一族上验证局部选择条件。下游的[全列定理](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/HereditaryLimit.lean#L21)只用斜率及共终上界、[等式集](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Selection/PotentialEquality.lean#L23)上的固定和刚性、[同表同场端点差](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Selection/PotentialEndpoint.lean#L39)。每张表允许不同加常数。

* [原格输入](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/AngularInput.lean#L32)中的输运、保留角减条带的晚期下界和固定角上界分别有不同职责。XY 的角输运和多边形已能支付删角费。这里把试验先放进势中，避开再换标签所需的各半径导数上界。[斜率式](transport.md#同一张表的斜率)仍保留 $G_v$ 的真实符号。
* Ising 的[等式场固定](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/AngularFixed.lean#L62)同时取得重构网上的条带取等。这是对实际格距列和指定磁场的识别。XY 的[矩阵接触](../modular/contact.md)保留外部磁代数对易代数的负项，[固定矩形的条带率](../modular/rate.md)保留压强与连续极限的条件。单凭两者不能认定两份读数相等。
* Ising 的[回路试验](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/LoopExperiment.lean#L32)通过两种角度修补把端点势差换成 $J-P$ 的差。[固定角比较](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Selection/Loop/Column.lean#L58)还需要整个角区间的模量。[本目录的端点 (9)](endpoint.md#只比较固定开角)只完成由随动开角到实角读数和零作功的转移，两次修补、局部接触和同场读数的识别尚缺。也可以直接证明[端点 (3)](endpoint.md#三项条件与选择)。
