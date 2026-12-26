# XY 多流、真空净流与热形变

本目录是研究推导，结论均待复核。起点为零场三维最近邻铁磁余弦 XY，先送自由体积，格距 $a=1/R$，临界逆温取自由磁化率阈值 $\beta_\chi$。升温指降低逆温。主线允许 $b_R\in[\beta_\chi/2,\beta_\chi]$，部分上界允许更小的非负耦合。除逐列说明外，长波主线假设 $\beta_\chi$ 的[标准柱固定端曲率](period.md)全尺度一致有界。本目录没有证明这一临界假设。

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
