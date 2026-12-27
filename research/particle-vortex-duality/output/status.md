# 三维 XY 与单位电荷标量 QED₃ 的粒子–涡旋对偶

**研究推导，待复核。** [已证输入及固定版本](../input/README.md)、[依赖图](../RESULT.md)与[本轮交接](../HANDOFF.md)分列。以下只选能独立使用的结论，各处条件随原命题保留。

**标准齐次模型的完整对偶仍然开放。** 余弦 XY 已有非平凡单流和一批尺度上的严格两流下界。加上磁共形极限和两项格点控制后，可同时读取真整数荷与重叠流源。在齐次规范模型上，已有有隙窗口、正 Maxwell 留数的半轴及在热压强可微点唯一的分离点单极联合律。在 S12 的自旋条件下，若固定质量的单位单极纯核已有临界 XY 极限，[P44](../work/match/sharp.md) 给小恒磁源三次系数的精确下界。反向界仍缺，也尚须在有限物理质量段内找到满足前提的临界端点，证明同列流的红外极限相同。特选周期二次势另有一族确切的格点比较。

## 从单位点到临界流

以下用 S12 的自旋条件，见下文临界真整数荷一节。GG 每层先送体积，去格距取可微点或指定单侧，最后以物理长度 $R$ 观察。令 $S_{t,1}(R)$ 为包含点间 Maxwell 因子的真实单位反荷二点。**纯核匹配**指每张固定有限互异中性 $\pm1$ 表，逐腿除以 $\sqrt{S_{t,1}(R)}$ 后在互离紧集一致趋于 XY 的单位磁点核。

* [P38](../work/match/packet.md) 在同列纯核匹配与[正方形幂界](../work/match/square.md)下，将原磁代数的有界局部操作传给 GG，保留荷和伴随。[P57](../work/realpacket/lift.md) 另给只用中间二点小尾的双锥判据。固定质量的全倍率纯核匹配自动满足 P38 所需的正方形条件。
* [P48–P51](../work/match/record.md) 在固定质量全倍率纯核匹配下，只加[一个双锥的内部行列式实热迹上界](../work/match/trace.md)。则真空磁通在观察单位的完整二点乘子趋于 $|p|/(32B_J)$ 乘横向投影，含接触。这里 $B_J$ 由磁四点读取。无需实源压强上盖。
* [P52](../work/match/unitary.md) 与 [G271](../work/dopant/boost.md) 把法向真空向量收敛传到实时间三分量酉群。[P53–P55](../work/match/resolvent.md) 给欧氏法向相位板两向强收敛。换轴到任意相位板的 [P59](../work/match/oblique.md) 留在收缩界，尚未证强收敛。
* [P58](../work/dopant/contact.md) 允许实紧段内的移动质量。沿 $R\in d\mathbb N$，在 P38 输入、[选频上盖](../work/critical/wave.md)和全部光滑紧支法向真空向量强匹配下，全部互离单位荷与任意重叠穿点流窗的联合读数收敛，含有限复参数和固定阶源导数。此处可用 P52 的[局部收缩高斯宽度](../work/phasebox/width.md)恢复法向向量。没有在实际齐次 GG 质量列上验证这些条件同时成立。

## 使用同一个电荷单位

自旋取三维零场最近邻余弦模型的自由耗尽，临界记号 $\beta_c=\beta_\chi$ 只指自由磁化率端点。格距 $1/R$，$X_R=\sum_{x\in[-R,R]^3}\langle s_0\cdot s_x\rangle_{\beta_\chi}$，临界磁窗用 $(R^3 X_R)^{-1/2}$ 乘格点和。正向键 $e=(x,y)$ 取 $j_e=\beta\sin(\theta_y-\theta_x)$，流窗系数为沿键的线积分。

以 $\partial$ 表净流出，$z_x=e^{i\theta_x}$，$q$ 为外荷表。按 [Bessel 展开](../work/lattice/cosine.md)把背景角 $A$ 加入正向角差。用 $[q;\cdot]$ 表权 $\prod_e I_{N_e}(\beta)$、约束 $\partial N=q$、除以零荷配分的积分。由[全阶扭转公式](../work/current/start.md#扭转响应与角流的区别)，
$$
 [q;N_e]=i\langle z^q j_e\rangle,\qquad
 [0;N_eN_f]=\mathbf1_{e=f}\,\beta\langle\cos(\theta_y-\theta_x)\rangle
                          -\langle j_e j_f\rangle .
$$
角流在互离的 $p$ 个槽要乘 $i^p$。槽重叠时应对背景角求导，保留所有同键块。文中若取 $d^*N=q$，其中 $d^*$ 为终点减起点的伴随，则同时将荷标号反向。

规范侧取 $(0,1,2)$ 正定向，时间为 $2$。单位电荷联络 $b$ 的实面场 $F=db+2\pi m$ 给 $X=*F/(2\pi)$，分量依次为 $(F_{12},-F_{02},F_{01})/(2\pi)$。外单极令 $dm=q$，故 $\partial X=q$。Goldstein–Guevara 的[动能归一](../work/gauge/source.md)用 $J=(e/2\pi)*F_{\rm kin}$。每一格距先送体积，随后去格距。最后才可另取长波极限。

## 临界流能做到哪一步

* **单次 Ward**　[S2](../work/current/start.md) 直接在已有非高斯磁列再抽。可任意重叠的磁窗上有单位荷 Ward，分离两窗给非零性。[S6](../work/current/port.md) 另给任意固定外荷表的逐面控制。单次配对尚未定义流的反射范数。
* **单列上的分离下界**　[B24](../work/current/band.md) 仅用一对正距磁见证，就在同一列给某个固定距离带上的两种流严格下界。允许逆温随格距改变，允许磁二点另含原点接触。证明依次使用[镜面闭迹的条件尾界](../work/current/loop.md)、[带额外荷的端口](../work/current/extra.md)、[双端同时反射](../work/current/wedge.md)及[八点置换轨道](../work/bound/orbit.md)。严格分离的镜像窗已能检测非零下极限。还须另证该窗有有限上界。
* **无附加假设的分离下界**　取 $N(l)=-\langle j_0(0)j_0(le_0)\rangle$、$U(l)=\langle j_1(0)j_1(le_0)\rangle$。[B17](../work/current/coverage.md) 给某个 $c>0$，使满足
    $$
             \inf_{2^j\le l\le2^{j+1}}
                       l^4\min\{N(l),U(l)\}\ge c
    $$
    的二进步 $j$ 在原点前缀中下密度严格大于 $3/4$。这一比例使用[临界磁轴值的严格三半幂下界](../../ising-to-o-n/work/xy-cft/axis/strict.md)。在每份无磁接触且正距可见的极限上，[一次短边碰撞](../work/bound/collision.md)直接给某个固定比例距离的严格流下界，允许变温。另一条证明分别以[触面双访](../work/bound/visit.md)和[高斯磁场上的总向探针](../work/bound/probe.md)处理非高斯复返点及高斯点。若 $\limsup X_{\lfloor R/2\rfloor}/X_R<1$，下界覆盖全部充分大距离。仍须排除只见磁白噪声的长区间。
* **含同键项的全频下界**　[B80](../work/separation/floor.md) 在 $\beta_\chi/2\le b\le\beta_\chi$ 令 $d_i=2\sin(p_i/2)$，$\Pi(d)$ 为到 $d^\perp$ 的正交投影，$m=m_{\rm ax}(b)$。无需柱界或磁极限，所有非零动量均有 $\widehat K_b(p)\succeq c|d|^2\Pi(d)/(m+|d|)$。若再有 $R\widehat K_{b,00}(0,1/R,0)$ 有界且 $Rm\to\mu<\infty$，则完整二点极限的质量谱底为 $2\mu$。[B83](../work/separation/channel.md) 在临界柱界及 $\mu>0$ 下给 $0<\rho([2\mu,2\mu+d])\le C d$，$0<d\le1$，因而阈值没有原子。
* **多流和局域实现**　一个充分条件是临界[标准柱曲率](../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体) $\sup_R\mathcal T_R<\infty$。取 $[-R,R]\times[-4R,4R]^2$，自由侧壁，两端面施强度 $\beta_\chi$ 的同向场。$\mathcal T_R$ 是两端横向自旋的跨面相关和乘 $\beta_\chi^2$。[I8](../work/insertion/period.md) 也可改检周期绕数为零的概率或一个横向正弦模。由[全阶响应](../work/insertion/limit.md)、[共同重构](../work/insertion/reconstruction.md)及[局部酉旋转](../work/insertion/strong.md)可得非零局域流。[压到磁空间](../work/insertion/projection.md)保留单次插入，保全部有序多流另看反射范数是否取等。只沿稀疏列也有[单剂量波形判据](../work/insertion/peak.md)。
* **长区间上的稀疏条件**　[H40](../work/shell/banach.md) 允许只在任意长的一批平移区间中有正比例的二进步满足同一柱界。选列得到有序重构，普通磁场可见还需同批磁盒和的比例增长。[H41](../work/shell/fourth.md) 给分离四流非 Wick，[压缩流](../work/shell/magnetic.md) 保留单次有序插入，未给这种稀疏条件下的任意重叠接触或自伴性。
* **单窗的非高斯性**　有正距磁见证时，[一枚有旋窗方差有界](../work/insertion/dipole.md)可推出每枚光滑紧支有旋窗的净流四阶累积量有严格正下极限，允许磁接触。未假设全部流矩有界，故不从该结论直接认定任意弱聚点的四阶累积量。
* **共形磁场的荷谱**　若单条磁子列已共形且 $1/2<\Delta<1$，无需标准柱条件就有[荷谱底](../work/shell/local.md) $L_q\le C|q|^{3/2}$ 及[固定荷态数](../work/shell/count.md) $\log N_q(E)\ge cE^{2/3}$，后者取 $E$ 充分大且 $|q|\le cE^{2/3}$。再加一个[可比周期的波形增压界](../work/shell/packet.md)可得 $L_q\asymp |q|^{3/2}$。识别维二局域初级的额外假设见[径向推导](../work/radial/README.md)。

**临界真整数荷和接触项。** 假设非零全格距共形磁极限、$1/2<\Delta<1$、标准柱界与[单盒磁分箱恢复](../../ising-to-o-n/work/xy-cft/entropy/grid.md#同一立方体的镜像二次式)。由[每个固定荷的真谐波](../../ising-to-o-n/work/xy-cft/harmonic.md)及[维二极向量唯一性](../../ising-to-o-n/work/xy-cft/stress/onlycurrent.md)可得下列结论，不另设应力系数严格正。

* [S11](../work/current/exponential.md) 和 [S12](../work/current/harmonic.md) 取 $u_k(R)=\langle z_0^k\bar z_{R e_1}^k\rangle^{1/2}$。全部固定整数荷 $z^k/u_k(R)$ 在互异位置能与任意重叠流窗、全部固定阶接触及有限复源同读，沿全格距收敛。任一 $k$ 荷和反荷的单流三点式由通量 $k$ 确定。单位荷和二荷还可彼此重叠涂抹。
* [S13](../work/current/sphere.md) 给上述处方包括接触的共形协变，可直接在 $S^3$ 读取每个外荷表的净流正测度。另在较弱假设下，[S10](../work/current/gram.md) 给实流的条件密度。若若干窗的旋度在一开集线性无关，即使给定外部净流，它们仍有处处为正的整密度。

* 在非零全格距共形磁极限下另加[整格中间正场检验](../work/current/screened.md)，就有[逐荷严格凸性](../../ising-to-o-n/work/xy-cft/surface/strict.md)和[真荷及同号团的识别](../../ising-to-o-n/work/xy-cft/surface/tree.md)。[S19–S21](../work/current/fusion.md) 给另一套归纳。另在 $B>0$ 的磁应力检验下，[R85](../work/screen/dilation.md) 由标准柱界把原键流的任一分离极限分解为几何磁流和与磁词独立的余项。[R86](../work/screen/result.md) 在上述全格距共形、$B>0$ 和整格中间正场检验下消去余项，得到 S12–S13，无需另加单盒预测或反射取等。

**平面压强、球面能量和大荷流。** 用正时间键偏移 $-iu/R$，$g$ 为原格相对零偏移的单位体积增压，先送周期时间再送两横宽，可用自由或周期横截面。设 $G_{\rm X}(u)$ 为 $R^3g(u/R)$ 的同列极限。以 $L_k$ 表磁场径向空间中荷 $k$ 的能量底。

* [S14](../work/current/rung.md) 和 [S16](../work/current/carpet.md) 只取临界标准柱界与一条共形磁子列，$1/2<\Delta<1$。$\sqrt{4\pi}L_k/k^{3/2}$ 的下极限至少为 $2/(3\sqrt{3\underline c})$，其中 $\underline c$ 是任一同列压强聚点 $G_{\rm X}(u)/u^3$ 向零的对数平均下极限。上极限不超过普通磁窗的[宽板费用](../work/thermal/planar.md) $I_{\rm mag}(1)$。
* [S15](../work/current/stereo.md) 取 S13 的假设。[S18](../work/current/projection.md) 另只需一条共形磁子列、临界柱界和单流由维二磁初级实现且反射范数取等。[S22](../work/current/positive.md) 只需一条共形磁子列和临界整格中间正场检验，免去单流实现。三种情形均有
    $$
      G_{\rm X}(u)=c_*|u|^3,\qquad
      \lim_{k\to\infty}\frac{L_k}{k^{3/2}}
                     =\frac{2}{3\sqrt{12\pi c_*}}.
    $$
    S18 单独使用时不认同 $z^k$ 的真实格点极限。
* [S17](../work/current/flux.md) 回到 S13，先对每个固定 $k$ 取连续极限。给定两点 $a,b$ 的出流 $k\delta_a-k\delta_b$，归一正律下 $X/k$ 以速度 $k^{3/2}$ 指数集中到 $|\nabla p|\nabla p/(4\pi)$，其中 $p(x)=\log(|x-a|/|x-b|)$。允许窗穿过端点。偏离费用已有整个球面强对偶的闭集上界。
* [S23–S25](../work/current/overlap.md) 用正纵场下横色收缩及普通磁腿的正性得到高荷最低态与单位球面 $k$ 枚磁腿的积分重叠，取对数为 $O(k\log(2+k))$。[S30](../work/current/boundary.md) 用真角预测给球面最低态的上确界 $e^{C(1+k)}$。[S31](../work/current/wall.md) 在任意远端角条件下保持无约束的局部三次增压上界。
* [S26–S29](../work/current/deviation.md) 另取非高斯与[自由域旋转夹逼](../work/thermal/oblique.md#自由域的旋转夹逼)。在同一球面强对偶上，S17 的两点费用给完整好大偏差原理，任意实光滑一形式倾斜后仍有唯一集中场。[I73](../work/thermal/flow.md) 和 [I79](../work/thermal/through.md) 给真空、平板及多球面磁腿阵列的变分公式。两点实验先对每个固定 $k$ 去格距，阵列则在每一端放多枚单位荷。
* **多点大荷。** [I80–I81](../work/thermal/orientation.md) 用全格旋转和不同实偏置下的共同端点消去绕过了自由域假设。[S32–S34](../work/current/many.md) 只需 S12 三项输入，覆盖任意固定有限个互异点，整数荷逐次精确中性且 $n_i/k\to b_i\ne0$。先去格距再送 $k$，$X/k$ 在球面强对偶有速度 $k^{3/2}$ 的完整好大偏差。未归一费用是三半次场能量扣去每端 $l_*\lvert b_i\rvert^{3/2}\log(1/r)$ 的有限部分。零窗给全部同阶高荷分离核的首阶对数。特取两点给出 S29 的原公式，免去单独的非高斯和自由域旋转假设。

## 质量取极限的三种次序

| 读数 | 结论 | 所需条件 |
| --- | --- | --- |
| 原格，先令距离趋于无穷 | [M1](../work/mass/threshold.md) 两种角流的指数率均为磁质量 $m(\beta)$ 的两倍，[M2](../work/mass/inversion.md) 给无序侧唯一逆温 | $0<\beta\le\beta_\chi$ 固定 |
| 原流，先取 $R m(\beta_R)\to\mu<\infty$ | [M16](../work/thermal/edge.md) 两种分离流的每个极限谱底均为 $2\mu$。[M17](../work/thermal/rate.md) 还给全距离双边界 | 临界标准柱曲率一致有界，$\beta_R\in[\beta_\chi/2,\beta_\chi]$。未要求极限磁场可见 |
| 极限磁空间中的一流两磁 | [M15](../work/current/threshold.md) 从分离三点读出投影谱底 $2M_{\rm vis}$ | 有非零磁二点、谱锥、型局域性和单位荷交换子。$M_{\rm vis}$ 是单磁场在极限中可见的谱底，可能高于 $\mu$ |

后两行使用[因果交换子的谱界](../work/thermal/commutator.md)。M16 另在原格用[带荷平面片](../work/thermal/plate.md)保住阈值附近的谱权。[M19](../work/current/filter.md) 允许发散系数的短支撑读数时，可无柱条件选出各荷的低能向量。这类序列能看见的阈值未必由固定磁窗取得。

[M84–M85](../work/thermal/planar.md) 用每对一枚正负普通磁窗组成面积阶阵列。纵距 $L$，横宽 $AL$，先在每个固定阵列上取连续极限，再送 $L$，最后送 $A$。每体积负对数极限 $I_{\rm mag}(b)$ 为面密度 $b$ 的凸函数，原点右导数为 $M_{\rm vis}$，且 $I_{\rm mag}\ge G_{\rm X}^*$。[M91](../work/thermal/ladder.md) 在 S18 条件下给等号。[M92](../work/thermal/warmplate.md) 另加 [R16](../work/radial/purity.md) 的实际升温条件，紧热剂量列也保留该等号和 $M_{\rm vis}=\mu$。这一步沿固定物理横宽先制备每个整数荷的柱底，不需要柱能级在连续极限中不简并。

[M93](../work/current/slit.md) 给真实柱荷能量关于物理横宽的一致平方根模。[M94](../work/current/screened.md) 将临界中间正场检验传入紧剂量升温的全部小尺度。[M99](../work/current/hard.md) 据此用普通磁窗读出真柱荷能量，给出谱带的定量下界、$I_{\rm mag}=G_{\rm X}^*$ 及 $M_{\rm vis}=\mu$。临界只需上述正场检验，升温另加热磁尺度条件。检验本身尚未证明。

**从 Ising 迁来的温度形变。** [T19](../work/thermal/sparse-flow.md) 只假设临界柱曲率超过大门槛的下密度足够小。由磁增长纪录、单键热预测和积分热对选出一条共同列及单位 $T_R$。每个有限 $t\ge0$ 取 $\beta_R(t)=\beta_\chi-t/T_R$，临界磁单位不变，保留非高斯磁场、非零局部流、接触和连续不减的 $\mathfrak m(t)=\lim Rm(\beta_R(t))$。两流谱底为 $2\mathfrak m(t)$。尚缺真实临界柱条件，也未证有有限 $t$ 使 $\mathfrak m(t)>0$。逆质量选温可以预设 $\mu$，不能据此推断热剂量有限。若有统一柱界与热尺度，某个 $1<y<2$ 使 $(Rm)^y$ 在每个紧剂量段[一致 Lipschitz](../work/thermal/lipschitz.md)，且质量本身的剂量导数在 $L^p$ 中强收敛，$1\le p<y/(y-1)$。另有[正质量磁场的无零盘](../work/mass/zero.md)，仅用实际磁化率与相关长度，无须柱条件。各档条件见[温度形变](../work/thermal/README.md)和[磁质量](../work/mass/README.md)。

**全格距热形变。** [T30–T32](../work/crossover/law.md) 在 S12 及去真空内部单态谱底 $d<2$ 下，令 $p_R$ 为临界平行单键能量协方差的平方根，$T_R=R^3p_R$。磁、热与流的联合响应沿全格距确定，$Rm_{\rm ax}\to Mt^{1/(3-d)}$。未知 $M$ 是否严格正。[T34](../work/crossover/response.md) 给普通磁二点和完整净流方差的低阶热响应，区分 $d$ 在 $3/2$ 的两侧及对数边界。[T37](../work/crossover/word.md) 与 [T38](../work/crossover/flow.md) 在每个正剂量处以全空间热插入表示有限单位磁词及净流协方差的导数。有旋窗的方差严格递减，保留同键项。这里求导作用在极限上，无隙时没有认定原格逐点导数收敛。

**去掉热标量底小于二的条件。** [T41–T43](../work/crossover/floor.md) 在 S12 的自旋输入下给 $d<\min(4\Delta,11/4)$。以平行热键的临界协方差定义 $p_R$，令 $y=3-d$。[T44](../work/crossover/cumulant.md) 对真空累积量作有限阶减除，[T45](../work/crossover/wider.md) 对 $t_R\to t$、$t_R\ge0$ 的真实升温 $\beta_\chi-t_R/T_R$ 得到全格距磁律。轴质量乘 $R$ 与可见磁质量都趋于 $Mt^{1/y}$，分离流的两个谱底均为其两倍。[T46–T47](../work/crossover/phase.md) 给实际同键接触与 Ward。[T48](../work/crossover/slope.md) 另在 $M>0$ 时给原格质量的单侧剂量导数。$M>0$ 等价于单位剂量磁化率有限，这个条件尚未证成。[T50](../work/crossover/unbounded.md) 在零质量分支排除了同时满足新尺度单盒恢复的第二个非零全倍率共形磁极限。

固定无序格温时，[I128](../work/thermal/oz.md) 给全方向 Ornstein–Zernike 渐近，[I134](../work/thermal/first-shell.md) 和 [I135](../work/thermal/vertex.md) 识别整个一荷空间的孤立首带及前向单位荷。余隙没有趋临界的一致下界。

**判据与可见阈值。** [M39](../work/mass/probe.md) 对任意无序温度列，无须柱界，给出 $\liminf R m>0$ 的充要检验。它同时检查一个缩放正场的横向质量和零场附近的压强二差。若已有同列压强极限，后一项可改成原点的四阶 Peano 展开。[M49](../work/mass/fixed.md) 在 $R m$ 有正下界和有限上界、当温一个倍率的接线曲率有界时，只要归一整层磁和有非零的正质量谱极限，其可见谱底处就有正原子。尚需额外输入才能认定它在 $\lim Rm$，也未断言它孤立。

**用净流读出磁质量。** 加临界柱界且 $\beta_R\ge\beta_\chi/2$，全格真空净流的连续极限决定同列的 $\lim Rm$。给定非零的光滑紧支圆环切向窗 $F=u(r,z)e_\theta$，[I41](../work/insertion/vortex.md) 用各倍率同一形状的窗求得 $L^{-3}\log\mathbb E e^{sX(F(\cdot/L))}$ 的极限，正剂量零区端点为 $\lim Rm/\|u\|_\infty$。这和由一流两磁读出的可见谱底使用不同的测量。对 $0<\lim Rm<\infty$，[I43](../work/insertion/maxwell.md) 还给出小剂量下的长度阶首项及高斯涨落。

## 标准规范模型的窗口

[原 Maxwell 积分的精确变换](../work/lattice/maxwell.md)给带涡线权的 Villain 角模型。固定半径也会留下涡线代价。[规范侧导读](../work/gauge/README.md)列明深 Higgs 构造中两套量词。[D22](../work/diagonal/unique.md) 在指定周期耗尽、反项校准、格距序列及有隙窗口内给连续磁通律唯一性的推导。[D23](../work/diagonal/reconstruct.md) 在同一窗口加入真实质量导数场。两项均使用新增的逐层估计，超出已形式化声明。沿[全部实质量](../work/gauge/thermal.md)可同取联合聚点，另有从给定基线[逐块改权至全空间](../work/gauge/exhaustion.md)的极限。两种顺序有[同一份压强](../work/gauge/limit.md)。在[压强](../work/diagonal/bulk.md)可微的每一点，**热场与磁通的[全部联合律](../work/gauge/unique.md)唯一**。所有有限实质量至多留下可数个可能折点，在折点向左或向右逼近各有唯一联合律。尚未证明折点确实存在，也未认定不同相的分界必是折点。

[全轴严格响应](../work/current/strict.md)给压强在紧区间上强凸，每个非零横向窗的方差有正斜率下界。每个这样的窗在全部周期聚点都有严格四阶。压强可微点与折点的两侧真空有[共同局域热场与守恒流](../work/gauge/local.md)，未假设这些质量下有正隙。这里的反射空间由中性场生成，带荷扩张另见下文。

**同一配平处方的固定格距结论。** 对 Goldstein–Guevara 的原齐次模型，取固定 $\kappa$ 和所需的充分小 $d,e>0$，$\epsilon=d5^{-N}$，$g_N=e\sqrt\epsilon$。在每层冻结的中心上加 $\tfrac12t\epsilon^2\sum_x\rho_x^2$。[L37](../work/lattice/gap.md) 从两个方向的中性磁通隙推出非零磁荷的指数率下界。[L38](../work/lattice/condensation.md) 和 [L39](../work/lattice/stiffness.md) 的早期回路估计给两个阈值相同的首阶裸质量，余项换成物理质量平方单位仍可发散。进一步，在同一处方下已有以下一致界。

* [G61](../work/current/floor.md) 给全频横向方差正下界的阈值 $t_{{\rm C},N}$ 一个有限的物理质量上界。[L63](../work/current/ordered.md) 用固定大小的[单极核心](../work/diagonal/core.md)和[绕孔的联络](../work/current/frame.md)把裸单极长程序也推进到固定物理质量。存在有限 $t_0$，对所有充分细层有
    $$
                 t_{N,{\rm H}}\le t_{{\rm M},N}\le t_{{\rm C},N}
                       \le t_{{\rm mon},N}\le t_0 .
    $$
    其中新增的中间界用 [G93](../work/current/modulus.md) 从零动量留数控制恒磁源压强的强凸性，$t_{{\rm M},N}$ 是正宽度平台消失的门槛。左端是[已控制的有隙参考层](../work/gauge/coulomb.md#正响应的阈值)，有有限的校准极限。对 $t\ge t_0$，固定 $N$ 及端点先沿所有正方偶环面送体积，再对端距取下确界，单位反荷二点下界 $b_N>0$ **允许依赖层数**。
* [D44](../work/diagonal/penetration.md) 对充分大且固定的 $t$，在每层沿共同容许的周期边长给贯穿磁通配分比的离散高斯上下界。单位周期代价线性增长、逆边长衰减及恒磁源平台三个阈值也在有界物理质量段。此项保留原文的容许边长条件。[D45](../work/diagonal/magnet.md) 在固定参数下另给指定三向磁密度的凸自由能。
* 这些界未证明各阈值聚并或各自唯一收敛。即使固定格距上已有长程序，也不能从 $b_N$ 推出去格距后有非零点状单极。[L53–L55](../work/lattice/sector.md) 在带荷谱底有物理上界后构造连续磁通表示，在有隙真空的额外条件下由[无穷远磁通](../work/lattice/infinity.md)区分整数荷。带荷态的[短距定位代价](../work/lattice/recovery.md)与[时间零磁通双交换子](../work/lattice/commutator.md)已有计算，仍需把局域带荷场和单位荷的 XY 磁场对应起来。

**真正单个细胞的点单极。** 写 $q=\sum_i b_i\delta_{x_i}$，$G$ 为单位格正 Laplace 的 Green 函数，$c_N=e^2\epsilon/(4\pi^2)$，$z_N(q)$ 为带荷与无荷配分比。下列比较所用的 $G(0)$ 和完整能量不同。

* [L73](../work/convex/lower.md)、[L80](../work/convex/upper.md) 与[负质量延拓](../work/guard/plate.md#负质量与逐站夹逼)在实紧质量段、固定物理盒内给出
    $$
        e^{(q,Gq)/(2c_N)} z_N(q)\asymp e^{-\mathcal D(q)} .
    $$
    $\mathcal D(q)$ 是[无质量复标量的磁行列式差](../work/lattice/determinant.md)。比较常数在给定有限整数荷表后与层数、点的位置及合并方式无关。
* [D49](../work/diagonal/platform.md) 另给全部充分大正质量、充分细格距及**所有**端距上的统一下界。每点乘 $\epsilon^{-\Delta_b}\exp(b^2 G(0)/(2c_N))$ 后，单位反荷二点的零能平台跨层一致严格正。[逐荷指数](../work/lattice/index.md)对单位荷为 $\Delta_1\simeq0.0968074$。

* [L82](../work/current/puncture.md) 每层取任一单侧真空，再共同抽取格距。互异物理点的全部固定整数荷与热场、磁通的整函数有非零联合极限，包含任意重叠、反射正性和精确单位 Ward。这里另按[每点有限常数](../work/lattice/fusion.md#逐点常数和全表公式)定标。[L83](../work/lattice/monopole.md) 在配平点给改变扇区的算子。异号二点在物理间距 $r\downarrow0$ 按 $r^{-2\Delta_b}\exp(\pi b^2/(e^2 r))$ 增长，**不具备跨碰撞的普通分布延拓**。这限制了固定电荷处与 XY 的配对方式。分离联合聚点本身尚未给出临界红外匹配。

* [L84–L85](../work/bound/sandwich.md) 在点单极两侧留固定正时间时给全扇区有界性。[L91](../work/bound/fusion.md) 在非负紧质量段的相应板上给算子范数合并。各簇需补回其内部 Coulomb 项和回路项。另见[大正质量的远距平台](../work/diagonal/lock.md)。
* **[L93](../work/current/unique.md) 消去可微点的子列选择。** 在每个热压强可微点，包括 $t\le0$，任意选温 $t_N\to t$ 和逐层任意正方偶周期聚点给相同的带荷联合律。真实点单极只取互异位置。将每份律除以自己的带荷配分之后，热磁通联合律对任意整数荷的合并和抵消连续。关键是[零增量的带荷律](../work/lattice/background.md)、[两种质量的奇磁通测试](../work/current/swap.md)和[以无源反射平方恢复有源合并](../work/current/merge.md)。折点保留单侧读法。[L104](../work/convex/endpoint.md) 只需无荷热均值达到相应端点，允许每层任意偶正方周期。[L111](../work/convex/mixture.md) 给经验均值落在两个端点的相应部分，未排除有中间均值的遍历分量。

**磁荷的局域实现。** 在配平的有隙基线，[L96](../work/lattice/real.md) 以带荷点词作实时间重构，[L99](../work/bound/beurling.md) 允许时间上的二阶 Beurling 测试。[L101](../work/bound/unitary.md) 在任意小实时间盒内给出酉换荷，并交织因果补区的磁通和热场。这些是有指定测试空间的算子结论，与点单极的欧氏碰撞奇性相容。[R72](../work/radial/rotation.md) 以归一化直管逼近得到所有整数单极与热磁源的联合旋转协变候选证明，适用于齐次质量的可微点和指定单侧。两阶局部修正及正积分中的相对误差尤其待复核。[P34](../work/wallfield/neutral.md) 进一步由直管逼近把整份中性点词空间认作磁通生成的真空空间。[P35](../work/lattice/wedgeall.md) 在上述各实质量处方中得到类空双锥间实时间点单极的强交换，含极分解。[L166](../work/lattice/causalcharge.md) 允许在半径 $R$ 的双锥类空补改动总荷读数，真空噪声平方的下确界是 $2c_e^2 w_t R$。没有 Maxwell 原子时可在全部整数扇区上按强预解收敛读出总荷。

**先取连续律的两端。** 设 $Y=J/c_e$，$c_e=e/(2\pi)$。左右单侧真空有[动能单位的质量谱](../work/gauge/spectrum.md)，协方差为 $\Pi_T(p)\int |p|^2/(|p|^2+M^2)\,d\rho_t(M)$。记 $w_t=\rho_t(\{0\})$，$\chi_t=c_e^2\int M^{-2}d\rho_t(M)$。下表的 $W$ 为三分量标准白噪声，$P_T$ 为横向投影。各项均在去格距后送 $L\to\infty$。

| 单侧真空的条件 | 磁通长波律 | 已有的收敛 |
| --- | --- | --- |
| $\chi_t<\infty$ | [G63](../work/guard/normal.md) 给 $L^{-1/2}J(h(\cdot/L))\Rightarrow\sqrt{\chi_t}\,W(\operatorname{curl}h)$ | 联合律和二阶矩。无需正隙，允许平方可积且旋度平方可积的窗 |
| 任意 $t$ | [G55](../work/current/boost.md) 给 $L^{-3/2}Y(h(\cdot/L))\Rightarrow\sqrt{w_t}\,W(P_T h)$ | 每份单侧真空方差确定，任意平方可积窗，含联合矩与有限源整函数 |

[G54](../work/current/coulomb.md) 给出两个有限的连续质量边界 $t_{\rm fin}\le t_{\rm C}$。前者以下 $\chi_t<\infty$，后者以上 $w_t>0$，任意周期连续聚点在后一开区间也有全横向方差下界。故 $L^{-1}J(h(\cdot/L))$ 的非退化有限二点匹配只可能发生在两界之间或端点。[G91](../work/guard/response.md) 在每个正动量给出随质量的严格增量，对开区间内的有限 $\chi_t$ 和正 $w_t$ 也分别给出严格增量。尚未证明边界重合。P51 在附加匹配与实热迹条件下给 $c_e^2\rho_t([0,M])\sim\pi C_J M$，$C_J=1/(16\pi^2 B_J)$。没有无条件证明这项谱渐近。这些连续边界与上面的固定层边界尚不能互换。

[大正质量的谱重](../work/convex/residue.md)给 $1-w_{t\pm}\sim e^2/(24\pi\sqrt t)$，并给全部动量的首项。热场与整数物质流的[联合短距律](../work/gauge/joint.md)共用一份布朗回路集，在短距 $r\downarrow0$ 与 $r\sqrt t\to m$ 的[有质量窗口](../work/gauge/crossover.md)中出现相应质量因子。[单极背景](../work/gauge/monopole.md)给出短距相对读数，未取代固定物理间隔的带荷极限。

## 恒磁源和真实磁通的大偏差

取物理边长 $R$ 和三向整数周期 $K$。以 $R^{-3}\log E\exp(R H\cdot K)$ 的极限定义 $G(t,H)$。先送体积再去格距。[G110](../work/convex/constant.md) 给出实质量和三向磁源紧集上的唯一极限及磁密度 $K/R^2$ 的凸共轭代价 $A(t,B)$。关键的[高层修复](../work/convex/descent.md)保留全部三个周期。

[G124](../work/current/large.md) 在全空间给 $L^{-3}J(F(\cdot/L))$ 以 $L^3$ 为速度的好大偏差，率为散度零平方可积场上的 $\int A(t,v(x))\,dx$，其它场为无穷。允许与去格距同时按任意速度取极限，也可先取连续真空或先在每层取长波。$G,A$ 均有完整旋转不变性。任一非零的光滑紧支圆环切向窗 $F=u(r,z)e_\theta$ 有
$$
   \lim_{L\to\infty} L^{-3}\log E e^{sJ(F(\cdot/L))}
         =2\pi\int r\,G(t,su(r,z)e_0)\,dr\,dz .
$$

[G107](../work/current/fugacity.md) 和 [G122](../work/current/width.md) 给出 $G(t,\cdot)$ 的零集恰是半径
$$
             h_*(t)=\lim_{b\to\infty}m_b(t)/b
                         =\inf_{b\ge1}m_b(t)/b
$$
的闭球，其中 $m_b$ 是先去格距后的磁荷谱底。两份热端点给同一半径。圆环的剂量半宽正是 $h_*/\|u\|_\infty$，可与 XY 的 I41 直接比较。尚未认定半径等于 $m_1$。此外 [G128](../work/guard/physical.md) 和 [G139](../work/guard/equality.md) 将零源 Hessian 精确识别为 $c_e^2w_{t+}$ 倍单位矩阵，包含热折点。仍只有 $\limsup_N U_{N,t_N+}\le w_{t+}$，格距与零动量留数尚未交换。

[G135–G137](../work/convex/survey.md) 给固定物理平滑热场与磁场的平移经验律。实恒源或指定三向磁密度下，体积率由有方向的局部增压读出。[G143–G145](../work/convex/isotropy.md) 给平移不变混合上的仿射性与全正交协变。[G152–G154](../work/insertion/zero.md) 另给光滑有旋窗复零点的分布检验。固定非零观察长度时，GG 单窗矩母函数为二阶，XY 在柱界和有限缩放质量下为三阶。

**面积阶单极与一般流窗。** [G129–G133](../work/current/transport.md) 将给定点荷的散度留在大偏差中。每个物理半径 $r$ 的球内荷量至多 $C(1+r^2)$，点间有统一正物理距离。对 $L^{-2}\sum b_i\delta_{x_i/L}\rightharpoonup f$ 的中性阵列，真实点定标后的配分比给
$$
     \lim -L^{-3}\log \Xi_q[1]=D_t(f)
                   =\min_{\operatorname{div}v=f}\int A(t,v).
$$
带荷归一律的率就是上式中散度约束的积分减 $D_t(f)$。可与格距同时或先连续。相同点数与标号的两表可直接取距离配分比。[G132](../work/current/dilution.md) 的稀释一次项是 $h_*$ 乘最小总运输距离，二次比值为 Newton 能除以 $2c_e^2 w_{t+}$，允许无穷。[G134](../work/current/concentric.md) 以两张同心球壳读出整条磁密度代价。

**定标处方和局部聚集。** [U47](../work/localcost/limit.md) 允许紧集内任意总变差 $O(L^2)$ 的中性整数荷表，包括任意碰撞。此时按整表消去 Coulomb 能和格行列式，未归一好率是[U43](../work/localcost/measure.md) 的 $\mathcal E^\#_{\rho,t}$。在有界整数荷和固定正物理间距下，[U49](../work/step/residue.md) 回到逐点定标。若极限 $\rho\in\dot H^{-1}$，按固定物理长度平滑的荷差有残余平方范数 $E<\infty$，未归一费用多出 $E/(2c_e^2)$。这说明仅靠宏观荷弱收敛不总能消去微观聚集费用。

## 磁荷质量和线性磁通隙

* **先送距离。** 固定 GG 层，$h_{*,N}$ 为时间向恒源的格步压强平台半宽，$M_{b,N}$ 为格步点单极质量。[G87](../work/current/chemical.md) 用[开口长柱](../work/insertion/prism.md)与[恒源平台的局部律](../work/current/tilted.md)，对每个质量、每份正方偶周期聚点给
    $$
       h_{*,N}=\inf_{b\ge1} M_{b,N}/b=\lim_{b\to\infty}M_{b,N}/b .
    $$
    未认定下确界在单位荷处取得。
* **先送格距。** 取可微点或连续单侧律。以 $m_b$ 记总磁荷 $b$ 的点词空间谱底。[M62](../work/mass/packet.md)、[M65](../work/current/visible.md) 由每一张同总荷纯点表的镜像配对都可看见这个底。[R51](../work/radial/direction.md) 允许任意方向、不同端形以及补偿后的组内合点。在相应逐层单侧实现列上，
    $$
        \limsup_N\epsilon^{-1}h_{*,N}\le\inf_{b\ge1}m_b/b,
                     \qquad
        \limsup_N\epsilon^{-1}M_{b,N}\le m_b .
    $$
    两项都还缺反向界。
* **同一长度单位的比较。** [M64](../work/mass/flux.md) 给线性真磁通的谱底 $m_J\le2\inf_{b\ne0}m_b$，删任意有限枚正质量后依然成立。[M72–M74](../work/mass/corridor.md) 将有正二倍质量等式的匹配限制在一个校准后的窄区间。固定允许的 $\kappa,d$，物理电荷 $e$ 充分小。取[校准中心](../work/diagonal/calibration.md#单位磁通和质量坐标) $t_e^\diamond$，令 $s=t_e^\diamond-t$。在 $s\ge A_- e^4$ 时有
    $$
          m_J\asymp\sqrt s,\qquad m_b\asymp s|b|/e^2,\qquad
                    m_J<2\inf_{b\ne0}m_b.
    $$
    在 $s\le -A_+ e^4$ 时，两种质量都为零，单位荷有正平台。因此若以同一长度比匹配一份满足两倍质量等式的无序 XY 磁场和单流，必要条件为 $|s|\le C e^4$。若只知 M16，还须认同缩放磁质量与可见磁质量，方可使用这项排除。
* **经典涡旋的主项。** [M80](../work/mass/vortex.md) 在 $t=0$ 先取指定的连续族再令 $e\downarrow0$，得到 $\sup_{b\ge1}|e^2m_b-E_b|/b\to0$，$E_b$ 是[二维经典涡旋能量](../work/mass/classical.md#连续的变分数)。$0<\kappa\le1/8$ 时，$e^2h_*(0)\to2\pi\sqrt{2\kappa}$。[M82](../work/mass/binding.md) 在 $0<\kappa<1/8$ 时给 $m_1-h_*(0)\ge c_\kappa/e^2$。此处比较同一连续族的单位荷与大荷斜率。[M88](../work/mass/mesh.md) 允许格距与弱电荷联动。[M97–M98](../work/mass/heavy.md) 的先固定格距深冻结则有另一种量词，不能由其二倍质量等式推回连续配平点。

**匹配的必要条件。** 在观察长度 $L_l$ 下，设带单位荷的局部单极可按所述端点整饰，支持缩为一点，匹配同一 XY 列的分离二、四点，并有正距磁见证。由 [L20](../work/lattice/scale.md)，
$$
         e_l^2L_l\longrightarrow\infty,\qquad
                   \limsup_l M_lL_l\le 2 M_{\rm vis}.
$$
第二项假设相应中性局部反射空间有隙下界 $M_l$。只比较真空流时，[完整四流](../work/match/scale.md)及[附条件的分离两流](../work/match/pair.md)有独立的尺度检验。固定深 Higgs 选数给不出所需尺度分离。若只要求严格分离的二点匹配，有正距磁见证且没有磁原点接触，则 [P8](../work/current/atom.md) 也强制 $e_l^2 L_l\to\infty$。只用正距磁见证时，[B24](../work/current/band.md#同一条磁列上的读法) 单独给出 $M_l L_l=O(1)$。这保留了向临界调质量后再取红外极限的可能。长波二阶归一后仍可比较[有隙 XY 四阶旋度系数](../work/insertion/susceptibility.md)和[深 Higgs 的系数](../work/gauge/coefficient.md)，尚无两者相等的论证。

保留接触时，[P9](../work/match/order.md) 只检验一枚有旋窗。临界标准柱有界且缩放质量有界时，若从任意固定阶数起，每个 $2d$ 的倍数阶流累积量逐项匹配，则 $e_l^2L_l\to\infty$。任给有限上限，都有可预先指定的有限阶数表和正误差下界。允许两端改动有限阶的对数源多项式。

* **有隙窗口的排除检验。** [M117](../work/mass/long-shape.md) 在给定分离质量表示的正质量 XY 极限上，用一个大间距和三个镜像二点排除与弱耦合深 Higgs 窗口的匹配，允许另选长度比及共同实振幅。[M118–M122](../work/mass/pair-spin.md) 研究双矢量阈下的质量和极化。[M123–M125](../work/mass/mixed-cut.md) 在 $0<\sqrt{8\kappa}<2$ 时得到一次磁通的第二离散壳及混合阈值附近连续谱。这些结论限于相应弱耦合窗口。

## 两相各自的长波对应

均从单位荷的源 $L^{-1}\mathcal I(h(\cdot/L))$ 出发，$L$ 按各自的长度单位计。以下 $\lambda\to\infty$，温度或质量在取长波前选定。两个极限用相反的附加因子。

* **无序与有限横向系数。** [P10](../work/match/finite.md) 取固定 $0<\beta<\beta_\chi$ 的自由净流，或在标准柱界下取 $Rm\to\mu\in(0,\infty)$ 的连续净流。与 GG 中 $\chi_t<\infty$ 的连续单侧律比较。各以自己的横向二次系数 $\chi$ 取 $L=\lambda\chi$，再乘 $\sqrt\lambda$，两侧的有限组读数都在二阶 Wasserstein 距离下趋于 $W(\operatorname{curl}h)$。只匹配一枚有旋窗的非零有限方差也能确定长度比。极限协方差仅含对角项。
* **有序与正 Maxwell 留数。** [P11](../work/match/ordered.md) 取有正磁化的自由 XY 和 $t\ge t_0$ 的充分细固定 GG 层，各取 $L=\lambda/\sigma$。$\sigma$ 分别是自旋刚度和单位电荷磁通的零动量横向系数。再除以 $\sqrt\lambda$，两侧均得 $W(P_T h)$。同时插入相距趋于无穷的任意有限个整数荷，以各自远距二点振幅定标，极限为一枚独立的均匀圆周相位的相应幂。该对应保留流窗与端点重叠及全部固定阶流插入。[L94](../work/match/exchange.md) 使质量门槛对所有固定整数荷相同。
* **有序侧先去格距。** [P16](../work/match/phase.md) 将同一联合对应传给原 GG 的两份连续热端点，只需逐点定标后的单位单极平台为正，这在所有充分大固定质量均成立。长度取 $L=\lambda/(c_e^2w_t)$，磁通按 $J=*F/(2\pi)$，其源为 $h(\cdot/L)/(\sqrt\lambda L)$。[P14](../work/match/plateau.md) 和 [P15](../work/match/remote.md) 还允许点距、波长趋于无穷同时格距趋零，任意相对速度下均有相位因子化。这个次序中，真空极限同为上述高斯律当且仅当定层零动量系数趋于 $w_t$。

* **有序角涨落。** [D67–D68](../work/diagonal/compare.md) 按两侧刚度换算，以真实整数外荷的有限符号和测角源。一次角源导数与全部固定阶流导数的联合响应相同，整份公式匹配还要 GG 角系数等于一。[D72–D74](../work/diagonal/pointwise.md) 单列无平台荷的 $L$ 倍远点对与重叠磁通，允许首项为零。

* **有序大荷。** [U97](../work/determinant/duality.md) 在 XY 正磁化和 GG 的 $\liminf_N A_{1,N}>0$ 下，以真实平台振幅逐点定标，大荷先按 $L^2$ 增长，再将相对距离倍率 $T$ 送到无穷。用 $\rho_\beta/(c_e^2 w_{t+})$ 换算长度，两边在速度 $L^3/T$ 得到相同的未归一流费用。[U99](../work/determinant/compare.md) 对中性带号源的自归一律只需 GG 右侧留数正。[U110](../work/determinant/origin.md) 处理非中性选相读数，保留单位荷平台条件。
* **无序两排端团。** [U100](../work/dilution/passage.md) 和 [U109](../work/dilution/joint.md) 以 $h_*=\mu=M>0$ 校准长度，按原文的升温列和端团条件，比较扣线性项后的横向动能率。对所有 $\sqrt D\log D\ll W\ll D$ 的相同费用与实窗公式，所需 GG 端部检验是 $U_c(R)=O(\log^2 R)$。尚未在候选临界形变列上核定。

## 宏观带荷检验与红外极限

[P17](../work/match/sheet.md) 对照两张宽板。在 XY 的一个长度对应 GG 的 $\lambda$ 个物理长度时，GG 给每面积每长度费用 $\lambda^3 A(t,b e_0/\lambda^2)$。若同时匹配两个模型的单位荷谱底和稀释后每单位荷的费用，就要有 $m_1=h_*$。在前述 M82 的区间与配平点，这两项不能同时成立。

先求每个固定 $\lambda$ 的长波体积率，再送 $\lambda\to\infty$。[P18](../work/match/conformal.md) 在此顺序将一种固定正密度的临界宽板检验等价地化为 $G(t,H)\sim c_*|H|^3$ 于 $H\to0$，并等价地给出完整的宏观散度与实窗费用。[P19](../work/match/ends.md) 随后把两张球壳缩向两点，GG 的完整大偏差率与 S17 的 XY 闭集上界相同，两侧指数集中到同一确定场。规范侧仍是多枚单位荷。

[P20](../work/match/ring.md) 仅用一张没有平顶的光滑真空圆环窗，固定振幅，得到与上述小源条件等价的长波检验。在 S29 的输入下，该检验给两点实验完整的共同大偏差和实偏置公式，真空与异号平板也可对照。尚未在齐次 GG 上证明圆环检验本身成立，仍缺与固定窗红外极限的交换。

**单点大磁荷。** [U21–U25](../work/match/pointlaw.md) 先只看真实齐次 GG。任意固定物理质量 $t_N\to t$，令 $n_i/k\to b_i\ne0$，$L=\sqrt k$。每个端点只放一枚整数磁荷，位置按 $LT$ 放大。每层先取任意无偏正方偶周期聚点，固定 $T>0$ 时允许去格距和增大 $k$ **任意联动**，也可先去格距。以距离 $LT$ 的同模反荷对作单位二点归一。速度 $L^3$ 下，配分主项和完整磁通大偏差由[连续磁密度费用的单点有限部分](../work/match/part.md)给出，无需小源假设。关键是[高磁密度的余项斜率](../work/localcost/growth.md)和[内球法向数据的消去](../work/match/seam.md)。

[U39](../work/determinant/absolute.md) 与 [U41](../work/step/absolute.md) 分别由压缩点对及内球积分得到逐点绝对定标版，免去距离 $LT$ 的参考对。荷为 $n$ 的点使用 $e^{n^2 G(0)/(2c_N)+b[n]}\epsilon^{-\Delta_n}$，在原未归一费用上加各点的有限常数。[U65](../work/dilution/motion.md) 另对已经连续的同一质量，在 $k\to\infty$、$D/\sqrt k\to\infty$ 任意相对速度下有 $-\partial_D\log S_k(D)/k\to h_*$。

[P27](../work/match/mountain.md) 在上述圆环检验及 S12 下，最后送 $T\to\infty$。$J_N(F(\cdot/(LT)))/(TL^3)$ 有与 S34 一致的未归一多点核主项、实偏置公式和强缓增分布大偏差。[P21–P23](../work/match/summit.md) 先在定层增大 $k$，另给 $N,T$ 同取的一种条件。两条路线都未证明固定整数荷的连续红外匹配。

**固定单位荷对恒磁源的约束。** 固定一份连续 GG 的质量与单侧。只要某一整数荷二点 $S_l$ 的二倍距比有正下界，且交替正方形四点 $T_l(r)\le C S_l(r)^2$，[P37](../work/match/square.md) 就给 $G(t,H)\gtrsim |H|^3$ 于零。若在 S12 条件下，互异紧集上任意固定阶中性 $\pm1$ 纯单极表按 $S_1(R)^{1/2}$ 逐腿归一后，在所有 $R\to\infty$ 收敛到 XY 的单位磁点核，则 [P44](../work/match/sharp.md) 给
$$
 \liminf_{H\to0}\frac{G(t,H)}{|H|^3}\ge c_*,
 \qquad \limsup_{B\to0}\frac{A(t,B)}{|B|^{3/2}}\le
                    \frac{2}{3\sqrt{3c_*}} .
$$
这一步只把[XY 的近最优局域换荷](../work/shell/channel.md)逐份传给[同一荷单位的 GG 操作](../work/match/instrument.md)，未用磁通匹配。它给 P20 圆环检验的下界，尚缺上界。固定阶重叠流的匹配另有[平分板检验](../work/radial/compare.md)，须补互离流或偶极读数。

[G246](../work/dopant/state.md) 将压强聚点的切线斜率表示为化学势基态的单位磁通密度。移入 XY 局部正规表示还需要 [L203](../work/phasebox/pressure.md) 等额外条件。[P46–P47](../work/match/flip.md) 给密度唯一的充分检验，[H64](../work/shell/strip.md) 仍需制备薄边带。三次系数的反向不等式由此归结到具体但尚未解决的状态比较。

## 可实现的格点对应

[L27](../work/lattice/physical.md) 使用规则立方格、一份单位电荷软标量、标准跳跃和全格统一的 Maxwell 与四次系数。**二次势有特选的周期结构。** 细格距 $a=1/(kR)$，$k$ 随 $R$ 双指数增长。只改变作用量中的 $a^2\tau\sum_x|\varphi_x|^2$，在固定紧段 $-T\le\tau\le0$ 同列得到 $\beta(0)=\beta_\chi$、$\beta'(\tau)>0$。中央平均且去自能的单极对应 $z$，穿过粗面的实磁通总和对应 $N$，保留固定阶混合读数、荷重合和逐配置散度。

* [L28](../work/current/mass.md) 和 [L29](../work/current/vacuum.md) 先在原格求真实局部质量导数，再比较 XY 温度响应。纯真空另有显式块内与表面减除。
* [L34–L36](../work/current/mesh.md) 把粗面总和换为通常的逐细面光滑线积分。互离窗的每槽一次插入直接对应，重叠时先按[自由块的双线性型](../work/current/face.md)去掉一项 Maxwell 接触。其裸方差在有旋窗中发散。实相位比较允许任意固定个磁窗，在真实热微分条件下也保留各阶热流混合接触。
* [P12–P13](../work/match/split.md) 使用更快细分，把每个整数荷放在单个中心细胞。在 S12 下，粗面总通量与细面局部投影在同一正律中趋于同一净流。真实逐细面剩余除以 $\sqrt{ck/R}$ 得一份独立白噪声旋度，协方差系数为单位正方形上 Dirichlet 解 $-\Delta u=1$ 的积分。
* [L30](../work/current/space.md) 在给定增长类中比较双向分离局部读数和反射内积。可为每个 $\mu\ge0$ 选一条真实质量列，连续时间子空间的荷 $q\ne0$ 谱底为 $|q|\mu$，去真空中性谱底为 $2\mu$。这里使用可随格距变动的局部函数与反射空间超积。
* [L33](../work/lattice/homogeneous.md) 用固定邻域的光滑密度相互作用允许每个细步的平移，保留质量方向和指定磁通、单极读数。[L32](../work/lattice/order.md) 说明这种局部周期分层与两类细步反射正性不能兼得。

**齐次规则格的冻结列。** [L192](../work/uniform/visible.md) 是另一份参数极限。以 $M(c_R)$ 为冻结 Villain 磁质量，令 $RM(c_R)\to\mu>0$、$v/R\to\infty$、$\lambda v^2\ge L_0$。在原文的面对角反射真空中，逐层先读无穷距离率，两向真实线性单面率乘 $R$ 都趋于 $2\mu$，非零荷的单位荷率和恒源平台半宽乘 $R$ 趋于 $\mu$。[L200](../work/uniform/pressure.md) 给更强半径条件下周期极限的局部唯一性。该比较没有识别余弦与 Villain 全律，也没有在固定物理耦合 GG 先连续后红外的次序得到同样结论。

L27–L36 的比较沿着物理电荷发散、物理四次系数趋零的特选正则化。下一步要在齐次单点势和标准耦合下找到可比较的调温列，同时控制真实细面磁通的局部项、单极定标及极限次序。各替代作用能保留的读数见[格点构造](../work/lattice/README.md)。
