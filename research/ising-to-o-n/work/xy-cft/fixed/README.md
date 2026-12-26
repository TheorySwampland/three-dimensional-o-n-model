# 角势平静处的伸缩律

三维自由 XY 在 $\beta_\chi$。以下为研究推导，待复核。输入为[物理角试验](../selection/endpoint.md)中的同一条格距列及[欧氏磁场的任意聚点](../../os/field.md)。未预设全格距唯一性 W。**尚未由原格证明平静场满足单窗取等，也没有证明运动切口的全部几何比较。**

## 最短的场论判据

在[整段平静的极限](past.md#整段取等与纯不动场)中，只看二点的半径 $r\le1$ 球质量受某一正幂 $Cr^\gamma$ 控制的场。常数和幂可依赖场。以下两种检验任选其一。

* [一根正欧氏时间柱](resolvent.md)在原格用真实转移读 $x_N=N^{-2}\sum_{j\ge1} j e^{-j/N} A^jS_N\Omega_N$。用第一色过去时间轴的实窗逼近，先固定有限表取格距极限，再增加表的大小，所得平方距离为 $d$。要求 $d>0$ 且添入任一份过去锥内总角荷 $\pm1$ 的自伴磁单项词后，距离仍为 $d$。
* [一枚非负实时间轴窗](outer.md#只看两份实投影和窗的范数)给同类检验，向量改用 $i\xi_g$。只需检验两份有界实投影相等且小于整向量的平方范数。可用一枚固定的窗，不要求沿伸缩轨道另作有号平均。

两种条件都直接给该场的分离二点纯幂、全部分离磁矩共形及无接触时的伸缩协变。结合[整段选择](past.md)、[一次访问端点](../selection/endpoint.md#只比较一次访问内的端点)和[完美集的局部访问](../isolation/passage.md#轨道和角势)可接 W。若白噪声在不动场中，其端点仍用全局同场势差条件。这里的正幂不需要在原格直至一格成立。

若在所有整段平静极限上试验，可以允许经过白噪声或混有接触项的场，甚至允许部分整段平静轨道并不伸缩不动。[连续单调量的选择](order.md)把这类过渡保留到最后排除。以下四个入口可各自给出所需的单调量。

* [一个窄能窗](poisson.md)只须一次正部积分趋零。能量中心在 $(1,2)$ 内，宽度可沿子列，只测过去轴上添一份磁单项词的两次实投影。每份词可各用一列宽度。
* [热导数](packet.md)只测两列预定的轴二点式与一枚全词测试。第一列取热时间二的二阶导数，加实时间正弦与余弦，第二列取热时间 $k$ 的 $k$ 阶导数。高阶磁词只在第一列的实时间零处加入。
* [时间柱两次实投影](half.md)用固定正时间段上的任意有限实柱和，两项投影平方之和只须由柱本身的平方范数上盖。
* [角均值](axis.md)在全部非白场用轴一次空间的角读数，在无接触纯幂二点时再用[全词的同一窗](word.md)。

## 依赖和缺口

| 结论 | 直接依赖 | 额外输入或范围 |
| --- | --- | --- |
| [实时间整向量与原格局域酉](entire.md) | [磁矩配对](../../os/field.md#接触质量与连通矩)、[复隙](../../os/time.md)、[原格复热隙](../stress/heat.md)、[单位速度方窗](../stress/unitary.md) | 任意磁场聚点。原格支撑按最大范数的传播区 |
| [时间零磁型](source.md) | 反射正性、接触分解、有限宽欧氏源 | 分离二点在远处沿轴可积。近端不要求时间零二点可积 |
| [虚源补偿与矩阵有序积分](contact.md) | [整个反射商](source.md#反射空间和有限宽插入)、接触分解 | 任意聚点。没有断定扣除高斯因子后仍为概率律 |
| [单窗纯幂检验](projection.md) | [全指数一次模共轭](word.md#一次空间的双曲时间)、[单外腿相位](../modular/phase.md)、整向量 | 将[因果反卷积](../modular/causal.md)扩至 $1<2\Delta<3$，给出半轴上的显式余项 |
| [单窗定谱](outer.md) | [时间轴谱](../modular/axis.md)、[半轴外因子](../axis/outer.md)、上行的卷积论证 | 单个实投影取等且有非零余量。余量排除谱隙，平行轴二阶差强制质量累计为纯幂 |
| [原格时间柱](resolvent.md) | 单窗定谱、原格复热隙 | 两次实逼近 (3)，先格距后精化 |
| [两次实投影的上界](half.md) | 轴谱外因子、单窗定谱、原格时间柱 | 所有有限实柱和的 (1)，给连续单调量及高阶取等 |
| [两列热导数](packet.md) | 轴谱外因子、[法向导数](half.md#法向导数的符号)、单窗纯幂检验 | 两个轴谱极限及一枚热准备的 (2)，给同一单调量 |
| [窄能窗](poisson.md) | 轴谱外因子、[接触恢复](half.md#恢复接触项和严格性)、单窗纯幂检验 | (1) 的负部积分给同一单调量和高阶取等，可逐份[单项词](poisson.md#每次只添一份单项词)检验 |
| [整段选择](past.md) | [双向复返](../../non-gaussianity/recurrence/strict.md)、一次访问 | 上述指定场的取等，端点及局部访问 |
| [轴窗单调量](axis.md) | [带下界](../modular/strip.md)、[对数角下界](../recurrent/outer.md)、[正核](../recurrent/convex.md) | 一次空间的轴角上界，允许混合接触和无低能幂 |
| [全词同一窗](word.md) | 整向量、[一次正差](../modular/one.md)、单外腿相位 | 无接触纯幂二点上，全词角均值的误差为 $O(a^{-1/2})$ |
| [两次排除下降](order.md) | 整段平静的定义、一次访问 | 严格单调量和不动场上的端点及局部访问。上两行给出所需单调量 |
| [三档半径恢复预算](kernel.md) | [原格输运](../selection/transport.md)、整段平静、[有限磁读数](../modular/contact.md) | $G_{v_j}\to0$ 局部可积意义下成立，局部有界的条带缺额给有限预算 |
| [接触代数与四模比较](matrix.md) | 整向量、[一侧有限输出](../modular/matrix.md)、[四切分](../equality/compression.md) | 同列[带权压强](../equality/phase.md)或紧内有限矩阵逼近。原格接触另有圆盘负项 |
| [标准楔的薄口](edge.md) | 接触代数、[楔推进](../action/pair.md#有序词的实闭包) | 只要一份固定深度的有限初值。可用保留底片的局部双副本交换和一致能量界，尚未构造 |
| [直臂极限与脉冲](pulse.md) | 三档预算、[原格直臂凹性](../modular/sweep.md) | 直臂本身不要求代数重切。取等还需运动路径局部替换、条带修正及八段符号 |
| [有限臂的传递](transfer.md) | 三档预算、直臂凹性 | 反向试验达到条带率。若另有两次切分公式则取得全部有限臂 |

## 与 Ising II 的衔接

[角势取等](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/AngularEquality.lean#L62)先取同一格距列的场、费用和网络预算。[预算饱和](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/MaskedSaturation.lean#L39)比较脉冲与条带，再用同一网的[双锥读数](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/Height.lean#L24)推出[取等场不动](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/AngularFixed.lean#L36)。本组把可以单独使用的原格直臂极限、接触量和磁场投影分开。若要按这条几何路线接回上表，还须使原格负项和运动切口在同一可用网中相合，见[薄口比较](../armmotion/window.md)、[八段增长](../armmotion/growth.md)及[周期脉冲](../armmotion/period.md)。尤其未把平面直臂取等直接当成两处光向改动的四模等式。
