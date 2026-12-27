# 三维最近邻球面模型的非高斯性接续

**结论尚未闭合。** 本页接续本目录在 `972564b` 时的 [README](README.md)。以下 $N\ge3$ 的新结论为研究推导，待独立复核，未经 Lean 验收。目标为每个固定有限 $N$ 取得一条非零、非高斯的磁场标度子列。阈值的等价性、不同边界条件下的选态等价性不在本次论证中使用。

## 入口

* [Ising I 的迁移分析](../ising-i/transfer.md)说明随机流切换如何把有效接触概率直接换成四阶亏损。球面桥在同点可以有多种接合，仅有时间交叠还不够。
* XY 已在自由磁化率阈值 $\beta_\chi$ 给出[正式定理](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/3d4a9c060eb9c0616d7eec50ee7ea73653be00c3/ONModel3D/QuantumFieldTheory/SpinField/NonGaussian/Result.lean#L17)。[形式化路线](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/3d4a9c060eb9c0616d7eec50ee7ea73653be00c3/research/xy-non-gaussian/work/ROUTE.md)和[原研究稿](growth/README.md)可对照阅读。与一般球面最直接的分歧在[首越下界](height/record.md#由首越得到底层质量)，XY 的角关联单调性使已走过的路径不会增加剩余终端响应。
* 一般 $N$ 使用[偶周期磁化率端点](../continuity/endpoint.md) $\beta_*=\inf\{\beta>0:\sup_{L\ {\rm even},\,L\ge4}\chi_L(\beta)=\infty\}$ 及该文所取平移不变态。先取热力学极限再缩格距。W 表示方差定标后每一条磁场极限的四点都取 Wick 值，包含可能的接触极限。

取 $z=s^1+\mathrm i s^2$，$G(i,j)=\langle z_i\bar z_j\rangle$，$g_R=G(0,Re_1)$，$X_R=\sum_{j\in Q_R}G(0,j)$，$b_R^2=\langle z_0^2\bar z_{Re_1}^2\rangle$。写 $m_R=R^3 b_R$，$p=\limsup\log_R m_R$，$x=\limsup\log_R X_R$。二荷纪录指沿所取半径对全部 $1\le l\le R$ 有 $b_l\le C_0(R/l)^\rho b_R$，常数不随 $R$ 变。$G_q$ 表将实际桥前段各处时间从单位平方半径中扣除，得到表 $q$ 后的普通磁二点，端腿含实际半径。

## 接续进展

[研究结果与依赖](RESULT.md)按直接前提列出续稿以后的推导。另见[简要索引](onset/README.md)。当前对全部固定有限分量有 [$p\ge9/8$](returnpath/midpoint.md)，可取任意 $15/8<\rho<2$ 的纪录。不要求 W 即有 [$x=2\Rightarrow p=2$](newton/relay.md)，在 W 下有 [$p\ge2x-2$](newton/magnetic.md)，三四分量加强到 [$p\ge3x/2-1$](newton/minor.md)。在 W 和可积二荷纪录下，全部分量强场余图的两块瓶颈与端点密度两个缺口已补齐。全部分量得到[全耦合双层压力公式](onset/entropy.md)，尚未推出矛盾。

* [任意朝向的两团](onset/pin.md)在分离距离和两处团宽分别满足纪录时给同号四点逐点双边界。[跨距式](onset/ratio.md)在内端 $3/2<\rho<3$ 纪录、外端 $X_s\lesssim s^3g_s$ 下给 $b_s/g_s^2\gtrsim b_r/g_r^2$。这些界均无需 W，可用于[指定真桥小盒占时](onset/visit.md)。
* [真桥小盒二访](frame/saturation.md)在 W 下只需内盒尺度 $t$、外距 $R$ 与端距 $s$ 满足 $3/2<\rho<2$ 的宽纪录。指定桥在盒中占时与 $t^3b_t$ 可比的概率为 $\asymp b_R^2/(b_s b_t)$，合点根取 $b_s=1$。二访过小迫使放大后的二荷核整张饱和，而[单轴 Walsh](fock/walsh.md)对所有固定有限分量排除了这一点。这个下界尚未转给带首达筛选的续桥。四分量另有[两平面真实二次势](blocktilt/product.md)下的[磁极点前延拓](forecast/branch.md)，见[依赖入口](frame/README.md)。
* [多层虚角报告](frame/fan.md)和[分离二荷的 Wick 公式](frame/rigid.md)在 W、所有固定有限分量和 $3/2<\rho<2$ 的宽纪录上给 $K=G^2$、$\alpha=1/\sqrt2$。在一张真面后的任意正距分离词也有二阶条件公式。依赖 C137 至 C142。未控制接触项，也不推出格点 $b_R/g_R$ 有正下界。
* 在此基础上，[四分量真实配分](frame/determinant.md)扣二次项后在同向磁极点的发散阶精确为一，[变平面](frame/orbit.md)也可用到同向阈值之前。全分量另得[单轴 Walsh 的偶词反射矩](frame/word.md)和[远双腿的内盒极限](blocktilt/horizon.md)，见 C143 至 C148。
* 宽纪录间 $d_R=b_R/g_R$ 有[共同极限](blocktilt/floor.md)。[所有球谐](blocktilt/sphere.md)都可写出分离的 Wick 式，但系数可能为零。另一种归一是用磁四点亏损本身除四阶累积量。[实场定向](frame/orient.md)和[行质量排序](frame/rowmass.md)消去有号报告中的迹修正。[归一四点差](forecast/four.md)于是有三份磁势乘一次积分的上界，见 C158 至 C165。
* [实场双窗不等式](frame/response.md)在任意有限图控制同号根表。C167 至 C171 把它和[逐阶相乘](duplicate/scaled.md)接到大窗。内极限普通磁核[总积分无穷](frame/shell.md)且 $d_s/d_r$ 的极限小于一时，[实场响应](frame/escape.md)给 $\Delta_s g_r/g_s\to\infty$。这里 $\Delta_s$ 是大窗磁亏损。若 $d_R\to0$，[全部高次微观系数](duplicate/boundary.md)在 $g_R^{p/2}d_R^{p-1}$ 单位趋零。
* 所有固定有限分量的[两窗不等式](harmonic/resonance.md)将两端磁亏损都保留下来。在 W 下，[尺度判据](axispair/scale.md)只需 $\Delta_s\sqrt{\Delta_r}\,g_r/g_s\to0$ 即有 $d_s/d_r\to1$。两端相隔任意远时还可用[多阶响应与大窗实场斜率](duplicate/slope.md)。[真三荷](blocktilt/absolute.md)有自己的传递下界，见 C175 至 C179。
* [真首达当前图](fock/spike.md)在未动开侧的二点偏差至多沿活动端的一行作秩一修正，收敛按格点平方和，见 D129。三四分量上该修正为零。可积纪录的另一条路是 A30 至 A31 的[零场棋盘矩](frame/board.md)，需要很多盒的[高频估计](frame/high.md)。
* [另走固定批桥](fock/contact.md)后在正首根分支可辨认一访增量，见 D141。另一方面 B108 的[真桥中段](armmass/paired.md)允许两头都带普通磁窗。三四分量在两次访问间距为宏观量级时，跨切口的二荷费用至多 $C R^6 b_R^{22/5}g_R^{-6/5}$。它在 $p=x=9/8$ 恰到零幂，还需控制近距离和同一点。
* [真层角指标](frame/circle.md)在 W 下给所有宽纪录的完整[反射磁矩](frame/arc.md)，对侧磁平方的[吸收界](frame/absorber.md)适用全部可积纪录及[四分量全部宽纪录](frame/glue.md)。首达后在可积纪录上有[一次拼接](overlap/trace.md)及其[额外跳率界](overlap/levy.md)。至少五分量的所有宽纪录也有[零方向换端](fock/align.md)。见 C183 至 C184、D145 至 D147。
* [任意方向的远点](harmonic/infinity.md)在 W 下给同一局部有号极限，由此定义[无穷远普通桥](harmonic/infinite.md)。[离开大盒以后回访](harmonic/late.md)给每个固定区域全部访问的收敛。[增长盒首出前](harmonic/shell.md)可将远宽纪录终点换到无穷远，按全部步列的总变差。无死亡时[无限桥的可见律](harmonic/process.md)为完整的换时布朗运动，见 C196、C200。
* 三、四分量的[固定比例空带](frame/stay.md)在真前缀后给任意弱端的高矩与[小集上界](frame/adjacent.md)，定时概率和同级换胞在四分量成立，[三分量](fock/dwell.md)可取 $\rho<2$。在 $3/2<\rho<2$ 时，[未动侧角词](frame/chamber.md)给普通窗联合位置的绝对误差。向外幂已放宽到任意 $1+\delta>1$，只计有效尺度。见 B115 至 B118、B120 至 B123、C201。
* 在上项条件及 W 下，[磁行平方和](frame/array.md)和[真二荷系数](frame/baseline.md)接[一访取等](frame/restart.md)。三四分量任意弱端到未动侧本地窗的新桥有精确的前两阶有序时间，真实终点附近无零时间份额。见 C204、C205。仍需控制旧桥围住内盒或另一端也很弱时的同类试验。
* [真面首达和无穷远桥](harmonic/arrival.md)在所有固定有限分量的 W 宽纪录上，对开侧时间标记与全部入面历史同时取总变差。这里不用向外幂。与[可见过程](harmonic/process.md)不同，尚未把标记挪到刚到达的真格点。见 C200、C203。
* [跨面条件律](matched/sector.md)在 W 和宽纪录下允许任意有限张真面。若磁谱有至少两种质量，[时间消元](matched/hidden.md)产生与所有格点一次型严格正交的变量，磁单位下任意固定精度的整盒观测不能预测它。[相邻壳的平均](matched/box.md)在大而固定比例的有限盒中近似实现，梯度平方和只需 $O(R^{-2})$。还缺相应的方差上界。
* 若 $p=9/8$，则三、四分量所有尺度都要有[一至三荷等幂](fock/row.md)，初始角二点在[零场桥真迹上的算子范数](fock/five.md)也要达到上界的幂。全分量的磁盒和指数都要在[窄区间](fock/collision.md) $(153/140,183/160)$ 内，进一步约束可尝试[带标记的平行臂比较](onset/harmonic.md)。这一饱和情形仍待排除。
* [逐图阶乘界](nullcone/diagram.md#高次项)已用辅助虚磁源及实根倒数平方和修复。旧证明以二次系数除以可选对数，只得到 $O(M^2)$。[单圈柱矩 (8)](nullcone/weight.md#单圈的柱矩)先固定层和阶数，再取热力学、格距极限，合计全部循环次序后至多 $B^{p+1}(p!)^2$。此处的 $p$ 是矩阶。
* [块二次倾斜 (1)–(5)](onset/block.md)对任意固定有限 $N\ge3$ 把方差单位亏损的正上极限等价为临界剂量下块方差放大倍数的有限下极限，也可换成任意弱外腿的相对响应。该界尚待证明。文中区分了两种取态次序与两种场单位，在 $N=3,4$ 说明条件高斯自由场结论的前提为何不成立。

三、四分量的旧路后弱端现有两种几何。C205 在[前方半空间](frame/restart.md)的有效尺度允许任意弱端。C224 在[完整盒](fock/minimum.md)要求外壁磁化平方远小于当前普通二点。二者都能在宽纪录上恢复一访、有序二访及实际终点附近的正时间。前者在可积纪录上经 C222、C223 得到[无序占时与避锥](frame/propagate.md)和[分段占时](overlap/channel.md)。C240 至 C243 在四分量有效空带给出[任意弱桥的避锥幂](frame/lamp.md)，去掉二荷可积性。三四分量都已取得[整张弱腿矩](overlap/total.md)。C244、C245 用共轭薄层控制闭圈，得到[三分量的对应幂界](forecast/bell.md)。C246、C247 将[全部混色词](fock/palette.md)及上述避锥幂接到[两种几何](fock/hall.md)。C248、C252 还给出[第 $N$ 阶公共余项](harmonic/rankword.md)和[占时的双向唯一性](fock/timed.md)。C254 在四分量、原点附近二倍区间的磁核比接近 $r^{-15/8}$ 的幂比时将[避锥指数](mellin/cone.md)提高到 $0.126$，已超过 $9/8-1$。C261、C262 延拓[三分量正圈公式](mellin/ray.md)，在相同核条件下给[单臂指数 $0.063$](mellin/third.md)。C255 至 C260 取得[两组近壳](harmonic/twoshell.md)及[常规时间](duplicate/subclock.md)的全序列上界，只计常规时间时保留显式正差。若能排除[末段全奇异](duplicate/lastclock.md)，即恢复任意弱桥的全阶有序时间。还要处理一般磁核、首达筛选所留的实际区域，以及与另一臂共表时的分布。

### 两个弱端的入口

在 W、$3/2<\rho<2$ 宽二荷纪录、严格向外幂和[有效图](frame/baseline.md)上，三四分量任取两根非负外端 $U,P$。令 $F$ 为边长 $s$ 的格胞 $D$ 中的常数窗，格点高度 $1/(s^3\sqrt{g_s})$。$A$ 为 $U$ 到 $P$ 的普通直连桥在 $D$ 的实际时间除以 $s^3 b_s$ 后的未归一积分，$M$ 为 $U,P$ 各去 $F$ 的两条共表普通桥的质量。均按真实配法，不除弱腿之间的二点。

* C310、C314 至 C318 给 $M\lesssim A$。[直连二访](rise/double.md)在 $A$ 单位消失、$M=o(A)$、一访几乎全在体积分数趋零的点集，三者等价。若发生，两个单臂的一访行都必须在直连切口处[趋于无穷](rise/joint.md)。
* [真面入口](rise/entry.md)给出全部格步和已读时间后，若入口面和另一端与候选胞在法向分开至少 $R^\eta s$，则在切口质量下只付任意逆幂的报告例外，直连一访密度为有界次多项式加格点一致小量。这一步适用于全部固定有限分量；三四分量可在有效入口得到 $M\asymp A$ 及同桥的正时间。
* C319 至 C327 在此几何以及分离核 $G$ 无死亡时给[精确常数](rise/outside.md) $M/A\to\sqrt2$，单臂及直连切口在胞内均趋于均匀，两臂对称终点联合趋于独立均匀。[同臂两访](rise/gram.md)可按位置选择三个不同上界。证明只读同一个 $s$ 的极限。不必预设二荷比正底。
* C335、C336 只需[直连一访](rise/one.md)的多项式，在同一切口给出[对数幂间隔](rise/polylog.md)的版本，允许任意少比例例外，三四分量有效档且无死亡时两单端行分别归一后都强一次趋于常数。幂次间隔的[全分量分离词](duplicate/clearance.md)及[单臂时间](duplicate/gatehouse.md)已有 B191 至 B193。
* C329 至 C334 给四分量的[分开两枚终点](rise/middle.md)，二荷比有正底时[两臂有序律](harmonic/pairedorder.md)全阶。三四分量都可把[直连的前后段](harmonic/middlelink.md)转到两臂，中段另付弦权。要让费用对小壳一致，或先得直连一访下的磁窗末图集中。
* C338 至 C342 在四分量长空带、正二荷比及无死亡时接通直连路。按停留时间取切口，先送格距再扩大平均盒，[前后的全部时间](harmonic/steady.md)独立。可以[逐胞先取绝对值](rise/environment.md)，还允许一份依赖真实步列的[单调时间权](rise/select.md)。[单侧避锥](rise/palm.md)取得磁盒和比的平方根费用，双侧取得一次幂。高分量的两端时间已有 [B194](duplicate/carriage.md)。C343、C344 用[纯荷最高项](rise/pure.md)和[三次表](rise/tensor.md)补上[单强度检验](duplicate/wideroot.md)的平方和输入，在幂次入口给出全分量 $M\lesssim A$。仍缺反向和有序比较。
* 接下来要让误差相对于筛选后的质量可忽略，控制固定倍率或整盒入口。仅有两端点的联合律尚不能直接支付[多段费用](forecast/greed.md)。四分量在共同三荷纪录已有[单弱端到普通窗的全阶时间](rise/read.md)。至少五分量要补幂次空带以外的有效性和双端的比较。

### 下轮最短接口

* 全分量先从 C344 接[真面报告上的两向比较](rise/entry.md)。适用任何非负外腿的 C344 只给双臂上界。可尝试用[同点三角](rise/joint.md)的乘积余项和[普通边残差](duplicate/deduct.md)控制实际切口集中，避免对高分量使用两块 FKG。
* 四分量 C342 现在允许每一条实际桥一份任意随时间单调的权，空间平均后每胞先取绝对误差。若要沿[多段筛选](forecast/greed.md)累加，关键是前段只保留极小比例，且下一次停法要在当前过筛后才报告。前段权若是同一座大胞内共同的旧势，已经满足单调性；仍缺相对于其实际剩余质量的误差。
* 三分量的同类移植要先接 C333 中的两臂各自有序钟。四分量用到四个独立零方向，三色下[同臂二访](rise/gram.md)只在不同区域给不同上界。二荷比趋零时另缺高次响应的定标。

## 已有的强结论

| 范围 | 本轮可用结论 | 还不能推出什么 |
| --- | --- | --- |
| 固定有限 $N\ge3$ | [红外单位下消失](summable/vanish.md)给 $Rg_R\to0$，不需要 W | 按自身方差定标后仍须检测四点 |
| $N=3,4$ | [常数下界短证](positive/active.md)及[原证](positive/finish.md)在 $\rho\le1+\eta_*$ 的快纪录上给任意固定非负非零光滑体积磁窗的四阶亏损正下限 | 未知这类纪录是否有无穷多个 |
| $N=3,4$ | [跨尺度合并](summable/strict.md)给 $X_R\lesssim R^{2-\epsilon}$，$g_R\lesssim R^{-1-\epsilon}$，故 $1\le p\le x<2$。不需要 W，也不需要快纪录无穷多 | 该结论排除了上指数二，不能再靠假定上指数二来找快纪录 |
| 固定有限 $N\ge3$ | [分离高荷](armmass/commonthird.md)、[任意荷的末图算子](stair/terminal.md)、[两胞总质量](arrival/rectangle.md)允许高概率同时选取固定数目的时段 | 对每次选取，整张矩阵仍用同一张余图 |

四阶亏损的规范是 $1-\mathbb E M_R^4/[3(\mathbb E M_R^2)^2]$，$M_R$ 取一根实轴。若快纪录可用，取该列的共同矩极限即可保留亏损。若假设 W，则这类纪录只能有限多。不能用任意 $\rho>2$ 的[宽纪录存在性](twoplane/current.md)替代快纪录的假设。

## 首达面前的响应变差

设桥从 $w$ 走到远端窗 $f$，$\mathcal F_t$ 为已读资料，当前格点 $i=I_t$，$h_t=G_{q_t}(i,f)$。候选首达点是 $y$。把 $|i-y|_\infty\in[L,2L)$ 且此前最高层一直低于 $y_1-d$ 的时刻记作 $J_y(d,L)$，$f$ 支在 $x_1\ge y_1+d$。对三、四分量，[首达前的加权变差 (1)](arrival/frontcost.md#在真点检验)给
$$
 \mathbb E\max_y\int_{J_y(d,L)}
     \frac{q_t(i)}{h_t}\left|\frac{d}{dt}G_{q_t}(y,f)\right|dt
       \lesssim_\epsilon R^\epsilon L^{3(p-1)/2}d^{(x-3)/2}.
$$
精确的盒内截断和端窗规范见原文。这里的最大值允许到达以后才选真点。推导先在真平面前对 $y$ 作[格点局部平均](stair/local.md)，再以[选择概率的鞅](stair/adaptive.md)传到同一张末图，最后用分离格胞的一侧占时和另一侧计数。

* 当 $L\asymp d$ 且 $3p+x<6$ 时，已有负的距离幂。仍须处理 $h_t/q_t(i)$ 这个因子。
* 真正失败在 $L\gg d$。此前已到离目标面很近的位置，当前步可以又离目标很远。取 $d=1$ 时，右侧随 $L$ 没有衰减。[指数扰动](arrival/backcone.md)可以把先前近高点限制在首越附近，但这个高度没有真平面的反射性。它还不保证此前曾经到达近高点的路径之后不会走远。
* 另一条路是直接控制[跨切口的密度比 (5)](armmass/middle.md)。若在有足够质量的首越上能把对数密度比正部压到 $o(\log R)$，则可排除任意固定正幂的后段响应放大。按[两外段先读](stair/outer.md)或中段先读，二次积分里每对时刻给出不同的 $q(t,s)$。即使 [二荷算子](stair/terminal.md) 在 $p\le3/2$ 时对每一个区间同时只付 $R^\epsilon$，也不能逐项换区间，且 $R^\epsilon$ 本身不足以作为对数费用。

## 接手时优先判断的命题

1. **在 W 下反驳首达点附近的时间消失。** [真实前缀换端](replica/witness.md)及[首达比较 (3)](replica/faceprobe.md)能保证前方概率小窗的响应不低于固定倍数的远窗响应，误差按未除筛选质量的原测度计。令 $\Phi(r)$ 为[参考过程的时间尺度](replica/hazardwall.md)，$y$ 为首达面上的定标点，$\pi_{r,y}$ 为其正侧半径 $r$ 的概率小窗，$g$ 为固定前方终窗。[近场上界 (2)](replica/earlyrow.md)把
   $$
       \limsup_R\mathbb E_{w,g}
       \left[\mathbf1_{\{y\in K\}}
          \frac{V_q(Ry,\pi_{r,y})}{V_q(Ry,g)}\frac{r^3}{\Phi(r)}\right]
   $$
   控到 $C_\delta r^{1-\delta}/\sqrt{\Phi(r)}$。若某一列 $\Phi(r)\gtrsim r^\nu$，$\nu<2$，此值趋零。在同一列证出正下限即可矛盾。[真面投影](positive/port.md)还没有给出所需的 $\Phi(r)/r^3$ 增益。格点上指数 $p$ 与这里的 $\nu$ 不可直接等同。
2. **若走高度筛选，须同时说明起点和每段的代价。** [实际时间切口](twoplane/cut.md)和[对数预算](twoplane/budget.md)已经给出要超过的总量。还需逐段保留率，含任意弱外腿和前段筛选。[一侧指定格胞](larger/side.md)已允许任意小的固定幂次间隙。固定倍率的[移动镜面](arrival/mirror.md)和[二荷一访](larger/wall.md)仍带向外条件、荷比或整带谱条件。
3. **更高分量需要独立的快速增长论证。** [确定剂量归约](slow/leaner.md)列出零场矩、粗格交叠和终时条件协方差的输入。[实锥下的混合四阶](skew/triple.md)和[两项约束](skew/lock.md)缩小了终时比较的缺口，尚未同时取得正的磁预测方差并付清两项误差。只在[纯牛顿平台](plateau/selector.md)成立的方向合并、熵和稀疏观测不能直接用于一般的 Yukawa 混合。

## 提交定位

* 全分量的真面条件二阶矩、宽纪录上的整盒磁回归、反侧预测与任意强度的根闭迹上界分别见 `ca75a3c63`、`f2623b481`、`c87c482f2`、`de851d52d`。分离多圈同时去掉荷比下界见 `7e4f3df1a`。

* 常数下界、短证和严格幂分别见 `d12c2c92`、`06ca6caa`、`67f0640a`。
* 首达条件时间、近场上界和移动镜面见 `b3a80251`、`eeb110c3`、`b4b024ae`。分离格胞的幂次间隙见 `f9613d02`。
* 小盒二访的合并见 `f43be383c`，两项直接输入是 `2fc54adf7` 的三点相容性和 `82cf48ebb` 的终点壳。
* 先前的首越几何、全分量多荷估计、首达变差、条件观测和强场分支依次见 `ed8ae3f0`、`170eb6a1`、`3d89ae62`、`0ccc22b0`、`58b8ad9e`。更细的路线与失败记录见 [README](README.md)。
