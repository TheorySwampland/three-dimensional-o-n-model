# XY 净流与齐次 GG 磁通

本目录是研究推导，结论均待复核。前半为 XY，[后半](#齐次-gg-磁通)为规范侧。XY 的起点为零场三维最近邻铁磁余弦 XY，先送自由体积，格距 $a=1/R$，临界逆温取自由磁化率阈值 $\beta_\chi$。升温指降低逆温。主线允许 $b_R\in[\beta_\chi/2,\beta_\chi]$，部分上界允许更小的非负耦合。除逐列说明外，长波主线假设 $\beta_\chi$ 的[标准柱固定端曲率](period.md)全尺度一致有界。本目录没有证明这一临界假设。规范侧的论证不使用该假设。

## 三种读数

* 单键角流为 $j_i(x)=b_R\sin(\theta_{x+e_i}-\theta_x)$。它的一次插入见[原格磁响应](../../../ising-to-o-n/work/ising-iii/current.md)。同键高次相位导数还含余弦项。用[共同极限](limit.md)中的响应定义才保留逐槽 Ward。
* $I$ 为 Fourier 整数净流，$X_R(F)=\sum_e I_e\int_{e/R}F$，$X$ 是其任一全格真空连续极限。它是实随机分布，单位荷为一。$m$ 次角流响应与该读数的 $m$ 次矩相差 $(-\mathrm i)^m$，参见[两次反射](fold.md)和[各次插入](limit.md)。净流的反射正性用负几何反射。实相位读 $\mathbb E e^{\mathrm i X(F)}$，实指数偏置读 $\mathbb E e^{X(F)}$。
* 实时间守恒流在共同反射空间和磁循环空间的关系见[重构](reconstruction.md)、[局部荷](charge.md)和[投影](projection.md)。真空净流的概率尾与实时间自伴截断荷的[真空尾](tail.md)须分开使用。这里没有把两种读数的联合概率律视为已给。

## 临界插入的入口

| 任务 | 可直接接续的推导 |
|---|---|
| 从一个全尺度二阶条件到带源矩 | [两道对径折叠](period.md)把标准柱、二进零绕数和周期正弦方差互换。[自由体积窗](torus.md)给实指数矩，[两张正交镜面](fold.md)再给任意磁词。 |
| 多流与接触 | [共同极限](limit.md)、[有隙板作用](slab.md)、[分离解析图](chart.md)、[分离旋转](rotation.md)、[接触唯一性](contact.md)。磁标签可以带白噪声质量。 |
| 实时间场 | [共同重构](reconstruction.md)、[荷交换子](charge.md)、[能量界](energy.md)、[强局域性](strong.md)、[磁空间压缩](projection.md)。用纯磁非零分离二点保障荷作用非平凡。 |
| 有损失的好列 | [平均选列](../current/average.md)接[曲率回代与局部荷](selected.md)。[压强及绕数的量词](return.md)、[密度](density.md)与[稀疏复返](sparse.md)分别使用。 |
| 一个周期 | [正弦压强](wave.md)接[单尺度指数矩](single.md)、[磁源插值](interpolation.md)、[弱插入](unbounded.md)、[单流](single-field.md)与[坐标楔](axis.md)。[尖峰的一次剂量](peak.md)经[点邻域](point.md)和[完整接触](union.md)可在同一孤立尺度完成。见[激活条件](activate.md)、[原格矩或相位读法](readout.md)、[有限周期读法](finite.md)、[单窗重建](synthesis.md)。 |
| 固定窗的非高斯性 | [四阶 Gram](fourth.md)、[带磁短偶极](phase.md)、[局部实相位](phase-local.md)、[单窗方差](dipole.md)、[仅磁输入的长波下界](lower.md)、[多频读数](frequency.md)。另有不要求可见磁腿的[三次增压](cubic.md)与[复零点计数](order.md)。 |

某一孤立周期的假设不能无条件替换后文所用的全尺度柱界。只在复返尺度运行的版本见[大剂量](recurrent.md)及[质量阈值](threshold-return.md)。

## 真空流确定热力学量

用 $\mu_R=Rm_{\rm ax}(b_R)$ 表原格轴向磁质量的物理值，$\mathcal G_R(s)=R^3g_{b_R}(s/R)$ 表在固定格距先取周期时间无穷、再取自由横截面无穷的化学势压强。有限自由盒内常向量是梯度，因此以下只读全格紧支测试。

1. [四个反射帽](annulus.md)和[直管首能量](pipe.md)给自由方环管的绕数概率；[长方形](rectangle.md)把两条长臂占比提至趋一。[时间板的开迹端点分组](guard.md)给出[单分量的阈值](threshold.md)。[有限横宽一致逼近](width.md)再接[长方环管全部荷的无损比较](recover.md)，用双平顶窗恢复整条压强。若全格真空流同列收敛，则同列 $\mathcal G_R$ 局部一致收敛到 $G=\mathcal G_X$，且 $\mu_R$ 也有扩展实数极限。
2. 更简洁的连续读法只要一枚[固定圆环窗](vortex.md)。任一光滑紧支 $F=u(r,z)e_\theta$ 都满足
   $$
          \lim_{L\to\infty} L^{-3}\log\mathbb E e^{sX(F(\cdot/L))}
                             =2\pi\int r\,G(su(r,z))\,dr\,dz .
   $$
   归一 $\|u\|_\infty=1$ 时，非负剂量的零区上端和[最近复零点的极限距离](edge.md)均为 $\mu=\lim\mu_R$，后者取 $\mu<\infty$。平顶足够宽时可逆求 $G$。证明先给[任意方向的锐上界](vector.md)，再由[长方周环量下界](circulation.md)取得角点环流取等，沿过轴平面反复折叠后得到圆周取等。
3. [平面大荷与单个绕数原子](canonical.md)的主项是 $G^*$。由[单变量高剂量公式](dilation.md)，在 $\mu<\infty$ 时甚至只用一枚平顶圆环窗在一个尺度的分布，就可求出单位立方环面的该主项到 $o(q^{3/2})$。临界若 $X$ 尺度不变，则 $G(s)=c_*|s|^3$，大荷系数为 $2/(3\sqrt{3c_*})$。这一步没有识别球面径向能量。
4. 反向长带的[任意横向轮廓](profile.md)及[完整横向大偏差](deviation.md)用同一 $G$。全三维在体积速度 $L^3$ 有[守恒率上界和环流下界](bulk.md)，代价为 $\int G^*(|Y|)$。一般散度零场的取等尚未证明。

## 正物理质量下的精确长波响应

设 $0<\mu<\infty$。记 $Z_L(F)=X(F(\cdot/L))$，
$d(F)=\inf_{\phi\in C_c^\infty}\|F+\nabla\phi\|_\infty$。主要终点是[整个磁隙管域](tube.md)。若 $d(\Re F)<\mu$，则在任意固定有限维复测试族的内紧集上，对数矩有任意有限阶的展开。对单个实窗和复数 $s$，在 $|\Re s|d(F)<\mu$ 内的开头两阶为
$$
 \begin{split}
   \log\mathbb E e^{s Z_L(F)}
      =&\ \frac{s^2 a_2 L}{2}\int|\operatorname{curl}F|^2\\
       &+\frac1L\left\{-\frac{b_2 s^2}{2}\int|\nabla\operatorname{curl}F|^2
                    +\frac{a_4 s^4}{24}\int|\operatorname{curl}F|^4\right\}
                  +O(L^{-3}).
 \end{split}
$$
$a_2,b_2>0$ 由二点正谱得到，$a_4\ge0$。有[可见磁腿](susceptibility.md)时 $a_4>0$。未将证明严格性的磁输入去掉。这个分量归一与物理磁通单位要在比较时同时换算。

| 步骤 | 依据 |
|---|---|
| 小实剂量 | [远圈二次矩](reach.md)、[无对数损失的增压](linear.md)、[单圈四次余项](maxwell.md)。 |
| 全部偶阶与固定复剂量 | [动量次数及局部项](coefficient.md)、[二次圈和的中心矩](series.md)、[削弱图最大误差处的实相位](real-angle.md)、[共同复圆盘](disk.md)。 |
| 推到磁隙内部 | [单分量开区间](subthreshold.md)、[扣方差的棋盘与有限次方向对齐](interior.md)、[壁上线性消失的余表](wall.md)、[扣方差后常数上界](bounded.md)，最后用[不放大剂量的复比较及解析延拓](tube.md)。 |
| 分布与密度 | [全频特征函数](density-law.md)只需 $\mu<\infty$。正质量时有[高斯尾比值](mills.md)、[联合密度逐阶修正](saddle.md)、[整个管域的范围](tube.md)及[高斯涨落至长度阶的大偏差](level.md)。 |

这些结论确定的是 XY 连续真空流对固定电荷单位的必要读数。与规范侧等同还要分别比较真空、外荷、质量单位和同键接触，以及明确体积与格距极限顺序。本目录没有从低阶系数的相同推出完整对偶。

## 齐次 GG 磁通

取[原格软标量及全部整数扇区](../lattice/maxwell.md)，实际磁通为 $J=*F_a/(2\pi)$，物理电荷 $e>0$，$C_e=e^2/(4\pi^2)$，$d$ 为最粗格距，$\epsilon=d5^{-N}$。$t$ 是在[共同质量中心](../gauge/unique.md)上加的物理质量平方。每层先取热力学极限。$L$ 为测试放大的物理长度。除明写在有限环面上取周期的命题外，以下读数均在全空间。点表 $q$ 的自身归一概率、除以无荷配分的 $[q;\cdot]$、再乘逐点定标的 $\Xi_q$ 是三个不同读数。

### 化学势和长波

| 目标 | 输入和结论 |
|---|---|
| 周期扇区 | [定层开盒与整数修复](repair.md)接[定层全空间大偏差](induction.md)。[大绕数](burden.md)给物理边长 $R$ 环面上 $-\log\Pr(K=k)\sim |k|^2/(2C_e R)$，需 $|k|/R^2\to\infty$ 及所述层体积门槛。[恒源唯一性](../convex/constant.md)给共同 $G(t,H)$ 及共轭 $A(t,B)$。 |
| 实磁通的物理极限 | [保留倾斜的开盒上界](variable.md)、[周期样本的精确重心和散度零分层](laminate.md)、[真实大盒重取](../current/large.md)给任意联合 $N,L\to\infty$ 的全空间压强、大偏差及旋转性。[从压强反推](exposed.md)允许非可微点。[固定中性荷](charged-pressure.md)下的自身归一概率有相同主项。 |
| 平台和谱底 | [定层平台](plateau.md)、[平面开口](prism.md)、[热端点](../current/chemical.md)接[连续大荷单位谱底](../current/width.md)。[一般环量判据](square.md)在旋转极限中以闭折线最大平均环量 $d(F)$ 给剂量半宽 $h_*(t)/d(F)$，$h_*=\lim_b m_b/b$。未证明 $h_*=m_1$ 或定层平台半宽的一般下极限等于 $h_*$。 |
| 实相位与复零点 | [最细格移位](seam.md)给附带尺度条件的幂次上界。[局部降质量](screen.md)去掉长度条件，得无荷真空 $L^{-3}\log E e^{i J(F_L)}\to0$。[内缘计数](fringe.md)及[全部质量下的二次计数](zero.md)辨认体积零点测度的最近支撑及斜率跳跃的线密度。正阈值时不排除内区的低阶零点。 |
| 大剂量 | [局部加质量](island.md)和[实际强实源](intensity.md)给任意 $L\ge1$ 上 $s\to\infty$ 的二次主项及高密度大偏差，可同时去格距，固定物理盒的中性荷也允许。 |

其中 $m_b$ 是连续点词总荷 $b$ 的谱底。圆环 $F=u(r,z)e_\theta$ 的长波压强为 $\int G(t,su e_0)\,2\pi r\,dr\,dz$，阈值对应 $h_*/\|u\|_\infty$。与 XY 的共同读数是圆环压强的形式、零区和带隙内的解析展开。固定物理电荷的 GG 大剂量对数矩及零点计数为二次阶，与上述有限物理质量 XY 的三次阶冲突，故在这些参数和固定单位换算下不能识别全分布。随参数变化的长距离窗口要另作比较。

### 稳定 Higgs 段

取 $g=e\sqrt d,\ \ell=-\log g$，要求各页所列的真实有隙稳定区及充分小 $g$。下列链条在固定物理参数先去格距后使用。

1. [有符号结构中的真实贯穿磁通](terminal.md)接[稀疏连通集尾](contour.md)，给平台半宽下界 $c/(d g\ell^3)$。这只是一份保证值。
2. [末层气体](gas.md)、[小场展开](weak-field.md)、[短脉冲](pulse.md)和[复管](corridor.md)给保证实剂量内区、任意固定虚紧集的解析控制。[固定点荷](dipole-shift.md)及[第一矩张量](moment-shift.md)接[全阶展开](higgs-series.md)，显示固定点荷的首偏移为 $-F(0)\cdot\sum d_i y_i$。尚未推至实际平台全部内区。
3. [反射小端](interval.md)与[多项式频段](bandpass.md)之后，[整密度](entire.md)给全部实频率，每个固定实质量均适用。结合有隙展开得[密度和尾比值](higgs-saddle.md)。各阶系数使用原 GG 定标，未认同为 XY 的系数。

### 面积阶与更密点阵

* [有界散度修正](frost.md)和[换核](implant.md)给点阵的实际体积下界。与[棋盘上界](../current/array.md)合成[给定散度的变分公式](../current/transport.md)，包括真实磁通的全场率函数。[任意格内位置](offset-array.md)只需物理间距有正下界。[有符号切口](cut.md)允许局部密集的正负点抵消。
* [可移动配对预算](budget.md)在同一大偏差中保留配对测度及真实流，接[普通步与配对步](cycle.md)得到起压条件。[位置变分极限及聚集反例](concentration.md)与[余下的 Coulomb 能](excess.md)说明，仅指定宏观散度不足以固定每个实现列的成本。达到最佳费用必须有固定物理平滑后的强 $\dot H^{-1}$ 收敛。
* [先固定密度的稀释和大密度](../current/dilution.md)分别读到 $h_*$ 和 $C_e$。按[中性分组和带源双副本](crowd.md)，在给定的局部计数或切口条件下，密度、长波、格距可同时进入高密度极限。[多尺度联合式](nested.md)保留通常密度及有限多个高密度集中区的不同视野，给出主阶费用和全场率的加和。
