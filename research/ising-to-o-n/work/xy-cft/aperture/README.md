# 同场配偶与硬端斜率

三维最近邻自由 XY 在磁化率端点 $\beta_\chi$。W 为[全格距非零磁极限](../normalization.md)，H 为[标准柱曲率一致界](../../os/vector/twist.md)，U 为[固定剂量正场环检验](../winding/replace.md)。下列研究推导待复核。$\lambda_j$ 是[两硬端的一致指数](../smoothing/ladder.md)，$p_j$ 是[在磁场极限内得到的同号团主幂](../multiplication/exponent.md)。

| 编号 | 结论 | 条件与依赖 |
| --- | --- | --- |
| Ap1 | [保留同号配偶的一访](visit.md)。给原场再加按弱端二点安排的外环场，带真实时间权的换端误差有严格次一次幂 | W、H、[同场取阶](../marked/aperture.md)、[一访与两窗](../wire/field.md)、[真实场路换序](../tilt/mixed.md)。无时间权的改进见[近端标记](../hitting/mark.md) |
| Ap2 | [单条路的访问阶乘界](factorial.md)。用场配分比的有序下降计算同一路访问多目标的各阶矩，保留阶数常数 | 有限图用[正交场](../arm/orthogonal.md)、[相对角](../../lee/phase/angle.md)及[绝对时间切口](../../os/vector/suffix.md)。格盒版用 H，普通端因子加 W |
| Ap3 | [同图重设硬壳](charge.md)。U 失效时，全格零场的同号内团和外团磁矩必须服从增加一荷的界 | W、H、[随机首入面](../screening/face.md)、[有孔壳](../report/cut.md)、[共同转角](../wire.md)。[首入避让](../interior/entrance.md)把面积费用进一步压低固定正幂 |
| Ap4 | [增量与重数](slope.md)。硬端下凸包的斜率按横向长度计，包含每项物理增量 $p_m-p_{m-1}$ 及其重数。两离散凸共轭之差 $D$ 为非负凸函数 | W、H、[移动外腿](../report/increment.md)、[单端磁主幂](../multiplication/lower.md)、[定向数 Gram](../pole/gram.md)、[单镜到整壳](../screen/period.md) |
| Ap5 | [一座命中盒加入多荷](multiple.md)。U 失效时每个 $j\ge0,b\ge2$ 有 $\lambda_{j+b}\le p_j+\lambda_1+(2-\lambda_1)(b-1)^2$，故 $D$ 至少二次增长 | W、H、Ap3 的有限图损失、Ap4、[缩点的反向两荷](../screening/charge.md)、[双份 Ginibre](../../infrared/charged.md)、[磁团留盒](../twoleg/shell.md) |
| Ap6 | [任意条数的短场路](short.md)。U 失效时每个固定 $b$ 都有从同一缩点到实际场的 $b$ 条路，在指定厚环的合计归一时间有零点原子，质量下界是半径比的幂 | W、H、[一荷纪录](../screening/half.md)、[场路预删](../pruning/field.md)、[真实命中](../report/gate.md)、Ap5 的单荷估计 |
| Ap7 | [三半覆盖与弱端行和](cover.md)。U 失效时 $\lambda_{j+1}\le p_j+3/2-\Delta$，且 $\lambda_{j+b}\le p_j+\Delta+(3/2-\Delta)(b-1)^2$ 于 $b\ge2$ | W、H、Ap5、[独立平移给出的覆盖下界](../screening/translate.md)。两荷版另见[三半门槛](../screening/area.md) |
| Ap8 | [混合表的单腿夹角](angle.md)。共用任意同心窗背景，单腿变宽的归一镜像内积至少是 $c_k a_D/a_d$。多腿版用两侧交叉差，另有宽度增量的一阶上盖 | W、[混合反射](../twoleg/reflection.md)、[任意整数背景](../winding/quorum.md)、[双份 Ginibre](../../infrared/charged.md)。对数轮廓结论还用[一枚中介](../twoleg/mediate.md)和[两窗混合](../twoleg/mixture.md) |
| Ap9 | [镜距和窗宽的二维轮廓](rectangle.md)。镜距增量按硬壳指数收费，严格间隙区的矩形交叉差为零。允许原镜距参数的跳跃 | W、H、Ap8、[分离盒](../screen/period.md)、[同号团原格下界](../multiplication/lower.md)和[累积夹角](../twoleg/angle.md) |
| Ap10 | [纪录以下一整段的齐次质量](mass.md)。对任意 $0<A<B<1/[3(2-D_2)]$，纪录 $M=\Lambda_{\le s}=\Lambda_L(s)$ 充分大时，$s M^{-B}\le r\le s M^{-A}$ 整段都有 $r m_T(H_r)\le M^{-\delta}$，某个 $\delta>0$ | W、H、[自由环与横向指数质量](../operator/mass.md)、[外壳分片](../winding/crown.md)、[两团局部计时](../twoleg/local.md)。不依赖 Ap9 |
| Ap11 | [非均匀纵场的平均剂量](average.md)。单环直接曲率足够小时，$r m_T(C b_p)\gtrsim p-1$，$b_p^p=r^{-3}\sum_i w_i^p$，$1<p\le2$。Ap10 的整段上，若压强足够小，$a_r\sum_i w_i$ 按任意小的正次幂对数加权后必须是纪录的正幂量级或更大 | H、[两横号](../operator/pivot.md)、[格块链](../smoothing/mass.md)与[右半平面估计](../../lee/slit.md)。对数加权用 W 和[三组场比较](../../lee/phase/rayleigh.md) |
| Ap12 | [两硬壁之间的奇异纵场](singular.md)。中间场的 $\alpha$ 阶能量有界且 $\alpha>2\Delta$ 时，全部固定阶角配分随场的弱距离一致 Hölder 连续。允许面积测度 | W、H、[零场二点格差](../winding/slot.md)、[三组配偶](../operator/pivot.md) |

将 Ap7 的选盒用到 Ap6 可以把[时间零原子的下界 (7)](short.md#用三半覆盖和原图行和改善幂)加强为 $c_b K^{-(3/2-\Delta)b^2}$。

在 W、H 下，[普通桥命中常数一致有界](../screening/layer.md)等价于 U。Ap4、Ap5 排除了只有有限个额外斜率的失效情形。Ap6 和 Ap7 对新增荷数的费用仍是二次。后来的[单根网格估计](../twoleg/grid.md)与[柱纪录的入口](../comparison/entry.md)直接由 W 推出 H、U，故此处失效情形只保留为方法记录。

## 全尺度增长

* Ap13 [齐次场](history.md)。若真二荷磁化率有全尺度正下幂，则 $M(h_s)\asymp a_s$、$U(h_s)\asymp b_s$，全正边界也有按实际一荷选径的二荷定标。依赖[纪录传递](../winding/record.md)、[普通历史](../pole/history.md)、[弱磁化层](../amplitude/layer.md)、[横向行和](../pulse/bound.md)及[局部二荷斜率](../surplus/local.md)的原格推导，不要求 W。

* Ap14 [双弱端的乘积命中与时间](product.md)。普通盒和有全尺度超三半增长、磁场无高斯弱聚点时，零场普通桥的 $\Lambda_L$ 一致有界。依赖[完整窗与一枚良远端](../column/history.md)、[第一份前缀的网格](../twoleg/grid.md)、[差向交换](../../large-charge/dipole.md)和[双副本乘积下界](../recurrent/stopping.md)。不要求 Ap13。

* Ap15 [任意区间的二荷增长](interval.md)。普通盒和有超一次增长、磁场无高斯弱聚点、普通桥命中常数有界，推出真二荷磁化率有全尺度正下幂。依赖[标记迟返](../axis/marked.md)、[单侧时间](../endpoint/clock.md)、[两头回接](../wire/hard.md)和[反向配偶](../virial/couple.md)。若超三半可直接用 Ap14。

  合并[大响应窗的分类](../screening/potential.md)和[高斯列的亏损放大](../recurrent/chain.md)，真二荷磁化率全尺度正下幂、普通盒和全尺度超三半增长、普通盒和全尺度超一次增长且磁场没有高斯弱聚点三者等价。

* Ap16 [两弱端的真时间](thin.md)。单个真二荷近纪录处，普通响应乘积小于放大盒命中质量时，桥的平均时间有相对幂降。依赖[单个近纪录的两弱端矩](../column/pair.md)、[稀疏集估计](../../non-gaussianity/fourarm/sparse.md)及[同号三角](../../large-charge/collisionlimit.md)。不要求其它尺度有正下增长。

* Ap17 [首越筛选与命中常数](height.md)。在任意对数区间比较单根命中常数的增量和普通盒和增长。全高斯区间满足历史紧性、右端合格及命中常数无负漂移时，普通增长率为二。依赖[多层首越](../column/height.md)、[一次倾斜](../../non-gaussianity/recurrence/repeat.md)和[高斯保留率](../virial/record.md)。

* Ap18 [近纪录的全部长后缀](record.md)。右端接近单根命中纪录时，普通增长率有统一严格超三半下界。依赖 Ap17、[两次单根线性化](../screening/linear.md)、[跨档比较](../twoleg/jump.md)、[两个近纪录](../column/pair.md)、[区间小幂](../column/height.md)、[荷比与非高斯](../virial/slope.md)及[同号点裂](../kelvin/orbit.md)。

* Ap19 [同盒亏损修正的纪录](drift.md)。Ap18 及[高斯聚点的亏损放大](../recurrent/chain.md)给单根命中常数一致有界、普通盒和全尺度超三半增长以及磁场无高斯弱聚点。接 Ap14、Ap15、Ap13 得真二荷全尺度正下幂、齐次场的自然尺度和[柱曲率上界](../column/history.md)。不需要先给全列极限。

## 原格真盒

* Ap20 [接线谐波与真盒条件密度](kernel.md)。两阶谐波及完整外部预测保留原格单位，真盒核用一荷主积近似时平方 Hellinger 损失的各固定阶至多 $C_p(b_R/b_s)^2g_s/g_R$。依赖 Ap15、Ap19、[普通严格幂](../operator/drop.md)、[正场环分隔](../twoleg/annulus.md)、[内外角模板](../report/wire.md)、[完整外部高矩](../channel/mesoscopic.md)及[半周商的平方根比较](../replica/entropy.md)。

* Ap21 [穿带钉扎与真盒回避](mesh.md)。按 $d>\log_N(b_r/b_R)$ 留固定正余量，真盒漏掉普通桥的未归一质量受全格端距二点乘任意固定负幂控制。依赖 Ap14–16、Ap20 的两阶尺度、[稀疏集与命中](../twoleg/annulus.md)、[薄片内接线](../separated/plate.md)和[删圈保护](../fractal/protect.md)。不依赖极限存在。

* Ap22 [移动真长方体的一面](layer.md)。内侧长方体和开外部各增加 $k$ 层时，对距盒正比例的远端增加的信息至多 $Ck/n$。只依赖[整层 Markov](../../ising-ii/plane.md)与[预给真角的信息界](../twoleg/ramp.md#辅助报告与一次分隔)。

* Ap23 [所有磁聚点的单盒预测](cube.md)。每个轴向长方体及开外部，对任意正距远端的真角预测可由本侧任意薄层的磁分箱恢复。两端联合密度及互信息收敛，每个半径都有 (P)。依赖 Ap20、Ap22、[原格分段分隔](../twoleg/ramp.md)、[固定精度报告紧性](../pressure/report.md)及[真角两端有限划分](../../ising-ii/compact.md)。

* Ap24 [磁记录的局部性](local.md)。有隙多盒强投影、条件分解、开区 Markov 分隔、长方体两侧共同芽及高精度白报告恢复。互信息和预测平方在磁聚点律之间连续。依赖 Ap22–23、[细缝估计](../entropy/gap.md)与[有限截面](../entropy/domain.md)。

* Ap25 [逐片向内平移](germ.md)。每个有界 Lipschitz 域与其开外部都有单侧边界连续性、共同边界记录和强预测收敛。包括所有球面。给定重叠区后只用条件绝对连续性交换一次交与并。依赖 Ap21、Ap23–24、[穿带真角界](../twoleg/ramp.md)和[单调宽度传递](../twoleg/stationary.md)。

* Ap26 [真边缘的一荷主项](principal.md)。内盒的无穷远一荷响应与外部的中心磁化预测给统一的平方根密度展开和任意两份私有报告的互信息主项。两因子在每份磁聚点的共同边界记录都有强极限。依赖 Ap20、Ap23–24 与[普通历史](../pole/history.md)，不要求共形或任何精确幂律。

* Ap27 [位置可变的局部读数](window.md)。支撑半径 $s=o(R)$ 时，任意有界真盒测试按一荷单位作和等于确定位置系数的线性磁场，余项有相对正幂。半周偶测试按二荷单位作和强预紧，聚点为本地磁场函数，荷 $0,\pm2$ 之外有正幂。依赖 Ap20、Ap23、Ap26。

* Ap28 [趋于球心的三列检验](sphere.md)。任一磁聚点中，半径任意的球只在 $t_n,2t_n,3t_n$ 的三个偏心比序列检验一实分量的内外预测取等，便等价于整场共形。$t_n$ 可任意快地趋零。一阶小量已给二点纯幂。依赖 Ap25–26、[单腿远根](../mirror/tube.md)与[尺度平均](../mirror/logarithm.md)。球心本身的取等及偏心提升均未证明。

* Ap29 [五个单点互信息](entropy.md)。球面预测的 Cauchy 缺口加精确二点尺度差，可由两个单点与球域、三个单点对的互信息读出。对一份平稳概率的非正平均强迫支集全阶共形，在整段平静集上的非正卷积平均给[严格单调量](../fixed/order.md)。依赖 Ap20、Ap25–26、Ap28。未证平均上界。

* Ap30 [近切球面的二阶缺口](tangent.md)。令互为球反演的单点相距固定、球半径趋于无穷。若预测的对数 Cauchy 缺口沿子列是曲率平方的小量，在一组有正聚点的距离成立，就有二点及四点共形。依赖 Ap20、Ap25、Ap28–29、[分离核解析](../../ward/flux/chart.md)。上界未证，升到全阶另需[自旋二正性](../mirror/scalar.md)。

* Ap31 [切平面的解析圆盘](disk.md)。固定接收球，令偏心比趋一。沿不满足 Blaschke 可和性的序列取等，或在任意稀疏薄层的正比例位置有式 (1) 的小误差，即得整场共形。依赖 Ap20、Ap25、Ap28–29 与[整层 Markov](../../ising-ii/plane.md)。未证两种边界上界。

* Ap32 [避开一条大圆](equator.md)。球面共同记录由去掉赤道细带的局部记录递增生成。缝内整条直线上的单腿配对实解析，故只要在趋向球面的任意稀疏序列上 Cauchy 缺口比一切幂小，即得本球上的全取等。依赖 Ap20、Ap25、Ap28、Ap31、[细缝删边](../entropy/gap.md)和[有隙平移](../channel/band.md)。未证缺口上界。

* Ap33 [只需一只固定接收球](offset.md)。一只球的外腿在整单位盘有共同解析展开，即得全部磁矩共形。沿欧氏时间移球心，在任意小等时表上开始[相位传播](../surface/propagation.md)，接[长圆柱](../mirror/annulus.md)。依赖 Ap25、Ap28、Ap31–32。特别 (2) 只验一个半径，检验本身未证。

* Ap34 [光面测度的凸序](parabola.md)。对[共同仿射试验](../fixed/tomography.md)的原测度取一阶矩和二阶矩。二阶矩夹在[外楔交](../action/moment.md)与[磁外网](../pulserow/join.md)的截锥生成元之间，所有凸函数读数上盖外楔交，差可只测一个折角。用[整圆盘速度](../cofinal/speed.md)与[凸片提升](../pulserow/convex.md)。剩余差未证消失。

* Ap35 [固定纵深的光带](strip.md)。$\mathcal N(\{0<u<d,\ v>0\})$ 对任意 $d>0$ 即整个平楔。依赖[任意列的三次延伸](../selection/chart.md)、[矩形极限](../fixed/chart.md)及[固定片上盖](../fixed/reduction.md)。
* Ap36 [切圆盘的近光约化](cap.md)。真实圆盘前缘在源坐标作有界区紧支改动，撤去推进后，磁输入的两槽图与模群恰取对应截锥切口的值。依赖[固定格距列双向实现](../fixed/reduction.md)。
* Ap37 [截锥与二次增长剖面](quadratic.md)。对每份磁聚点有 $\mathcal N(F_d)=\widehat{\mathcal A}_{y^2/d}$，任意连续至多二次增长的切口由同一光面群实现。依赖 Ap35–36、[有界剖面](../fixed/fold.md)、[四切分群关系](../fixed/cross.md)、[局部角度估计](../selection/chart.md)与[光面共同测度](../action/moment.md)。Ap34 为单独的测度比较，非本证明前提。没有将外网换成原磁网。

* Ap38 [移动楔的一枚磁窗](boost.md)。W 下真实单向轨道的推进模能量增量除以 $b$ 等于加权光向能量积分，下极限上盖[热损失](../weakform/probe.md)。正移楔内的支撑余量或其负部平均条件足以推出共形，条件本身未证。依赖[精确二次项](../action/speed.md)及[流动截断](../weakform/outward.md)。

* Ap39 [双锥内单点](diamond.md)。W 下双锥的真实点磁模中点平方不超过一次值。若非共形，相对缺口在两空间角附近精确为距离的一次量级，其余区域有严格缺口。依赖 Ap37、[一次双锥核](../modular/projection.md)、[磁高斯两端](../weakform/coefficient.md)。尚未证明达到上界。

* Ap40 [原格圆盘的一枚自旋](site.md)。W 下时间零圆盘约化密度的平方根与单点自旋的交错迹，除以 $g_R$，收敛到 Ap39 的真实点值。去平均的误差估计无需 W。依赖 Ap20、Ap39、[全补因子交换](../action/defect.md)、[有界片约化](../fixed/reduction.md)及[谱锥](../../ward/flux/cone.md)。

* Ap41 [四次伸缩与真得分](score.md)。线性倍率的四次导数可只用相对位置，原格上仅损失共同平移的任意幂误差。正向积分给真实一阶得分，整表的增删比较可用[单窗代价](../pulse/heat.md)。仍要处理积分内的两种采样律。

* Ap42 [短表上的换律](transport.md)。把实际有限表伸缩得分加入折扣峰后，Ap41 的正向积分可在旧输出上作[双网](../pulse/rigid.md)的局部裁剪，任意预给误差幂只需选一次折扣。尚无单根相对非退化结论。

* Ap43 [保留整体转动的二阶式](casimir.md)。每一根由特殊共形、伸缩和转动三种得分的导数组成，和为 $(3D-D^2+\mathcal C)F$ 加共同平移误差。按角次数反演后得到原格伸缩一阶得分。每根在共形不动场上逐输出为零。依赖 Ap41 的周期估计。

* Ap44 [相对球面预测](relative.md)。在趋于共形不动场的原格列上，将局部得分和裁剪差加入折扣步长。Ap43 的积分根经根强度和步长定标，在任意固定正距的真角外部可强抽取，得到相容的球面共同芽。依赖 Ap20、Ap23–24、Ap42–43、[镜奇差分](../oddgain/table.md)及[双网增删](../pulse/rigid.md)。尚未证明非零性。

* Ap45 [网距交界的整片](belt.md)。在另一张网按光滑概率增删时，原格积分根的整片外部预测仍有相对步长界。冻结局部保留概率以使用镜奇增益。依赖 Ap44。
* Ap46 [变网距的有限表](ring.md)。逐层向内加密时用整表的增删差换伸缩原点，在全部报告只有对数幂个时仍可作相对换律。真实伸缩得分分为各距离档的整片、测点核和可忽略的外截断。依赖 Ap42–45 和[双网保护](../pulse/rigid.md)。

* Ap47 [真实格距的磁点差商](response.md)。趋于一份共形不动场时，按 Ap44、Ap46 增强步长的折扣上盖定标，可抽取同一径向三次标量 $z$，使所有互离磁点矩在固定正负时间段的差商趋于 $t\mathcal V_z$。依赖 Ap44–46、[球面入口](../pulse/direction.md)及 Ap26。未排除 $\mathcal V_z=0$。

* Ap48 [无接触的磁窗转换](contact.md)。加入混合窗宽的高斯表得分后，Ap47 的时间差商在任意重叠磁窗上唯一延伸，伸缩导数与任一固定高斯表得分在步长单位下收敛。磁点响应全零等价于全部这类固定表得分极限零。尚缺大表的相对尾及特殊共形得分的控制。

* Ap49 [实际转动的相对误差](rotation.md)。按相同的增强折扣上盖定标，原格互离磁点矩的整体转动差是 $o(\epsilon)$，固定高斯表转动得分同样成立。用 Ap43 的未反演根和增删的二次补偿，依赖 Ap44–48。

* Ap50 [一次齐次的特殊共形得分](vector.md)。在 $\mathcal V_z=0$ 时，原格归一得分在固定表上有平移不变的极向量极限 $S$。几何齐次性与时间不变性兼容。其单窗位置梯度 $Q_i$ 满足两条逐输出式，迹的插入为 $6z$。依赖 Ap43–49，步长增加固定阶模板导数和裁剪差。

* Ap51 [反对称插入与特殊共形微分](axial.md)。$\mathcal V_z=0$ 时，原格特殊共形微分除以步长趋于 $2\int y\langle z(y)F\rangle dy$。用 Ap50 的逐输出式提取反对称矩阵，它的零次积分及反演给可逆的 Fourier 符号。合用[一次矩单射性](../pulse/moment.md)，固定表中伸缩与特殊共形两类得分共同检测 $z$。尚缺全体增强读数的相对尾。

* Ap52 [两圈细网的相对尾](refine.md)。有共同空带的整网内，假定整表得分只付几何多项式乘步长，则远端增删双差和增删的远条件均值均有空间指数尾乘同一步长。依赖[整网逐棵计数](../pulse/rigid.md)和 Ap50 的整表几何权。未覆盖无公共空带的双网。

* Ap53 [对齐整网的盒长上界](growth.md)。由 Ap52 及加细后再取边缘，单网任意子表的真实得分至多为步长乘盒长五次及对数幂，故有相对大盒尾。仍需控制两网和辅助表的几何权。

* Ap54 [两组补读的平方和](exchange.md)。沿矩形曝光次序，正差只付条件最大相关系数的行列和及一次坏事件并上的真实得分能量。给有限字母及实际混合的概率版本，未从小概率推出同阶能量小。

* Ap55 [相对熵交换](divergence.md)。两组实际律在矩形前缀上的相对熵正差可只用参考端条件相关及真实端坏事件费用控制，不必给混合律作后验分隔。短间隔的相对坏费用尚未消去。

* Ap56 [额外噪声与坏路径](resample.md)。条件独立的块通道有统一最大相关收缩时，少量保留后仍指数罕见的事件上，投影得分有同阶指数上界。给定任意外角下验证高斯通道收缩。实际坏路径的条件概率与坏事件表示仍须另证。

* Ap57 [坏标记含真角](strength.md)。Ap56 的局部重抽假设若包括所用真角，则对实际强度 $1\le t\le2$ 积分可保持同阶，二阶费用为 $O(\log m/m)$ 乘较强报告的平方能量。未取得该重抽假设和两侧的耦合覆盖。

* Ap58 [正场补偿到整表的连续性](modulus.md)。以正场步长包络 $E_+$ 控制全部单位表的加权步长 $E$，给出 $\exp[-c(\log_+(1/E_+))^\xi]$ 上界，调整矩阶权后 $\xi$ 可取任意小于 $1/3$ 的正数。若 $E_+/E\to0$，各固定矩阶的贡献皆为 $o(E)$。依赖 Ap52–53 及[正场补偿](../column/compensate.md)、[单位窗](../column/unit.md)。未排除矩阶趋于无穷的相对尾。

* Ap59 [两色异号的单轴配分比](semicircle.md)。任意外角时的中性亏损只付改变一色合成场符号的实际配分比，另一色保留全部正负。接[有噪磁表](../risk/even.md)得任意有限秩高斯表的参考 $L^p$ 误差 $O(\sqrt{\Lambda}K^{-\alpha})$。配分比尚无一致上盖。

* Ap60 [任意外场的逐次数 Gram](gram.md)。自环正定化后，削弱变量的每个次数均给正半定的磁矩阵。降次数公式给直接路与到边界路的精确内积，任意非负磁窗二次矩可按直接量的平方除以直接量与双路交叠项之和作下盖。直接量已由无场值减硬壁磁化平方控制，尚缺交叠上盖。
