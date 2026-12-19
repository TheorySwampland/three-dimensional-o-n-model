# 二点函数、相位曲率和净流

以零场三维最近邻圆自旋的无限体积自由态为主。有限图、固定角边界和周期环面的结论分别注明。下列各页是研究推导，尚待复核。$\beta_\chi$ 是自由磁化率发散阈值，$\beta_m$ 是齐向边界正磁化的阈值。

## 电流

$K$ 表示相位曲率，即 Fourier 整数流的协方差。在不同边上，它是实自旋电流关联的负值。同轴读数记为 $L(t)=K_{00}(te_0)$。

* [任意温度的无限体积估计](decay.md)给 $K_{ij}(x)=O((1+|x|)^{-3})$。对 $0<\alpha<2$，单线 $L(t)=O(t^{-3-\alpha})$ 等价于谱为 $O(|k|^\alpha)$，也等价于所有位移有该点态衰减。
* [主项与方向](stiffness.md)给 $\widehat K(k)=\rho(\mathbf1-kk^{\mathsf T}/|k|^2)+o(1)$，其中 $\rho$ 等于齐次正场的零场极限刚度，且 $2\pi t^3 L(t)\to\rho$。[平面求和](plane.md)把 $\rho$ 与化学势增压的二次项及自旋二点相连，特别在 $\beta<\beta_m$ 有 $\rho=0$ 和各分量的绝对可和性。
* [镜像质量层](barrier.md)与[两流解耦](../continuity/decouple.md)共同排除零磁化高斯自由场分支上的正刚度。由[刚度阈值](../continuity/onset.md)得到 $\rho>0$ 与自发磁化为正等价。[斜条带的累计谱界](strip.md)把柱体曲率估计传至周期立方体的一整段频率。特别地，在 $\beta\le\beta_m$，周期体积的横向频率趋于零时，相应角流曲率一致趋于零。
* [触面迹](sharpness/terminal.md)给出条件定向的二阶比较及正刚度下的弹道必要条件。若原归一化磁场为非零高斯自由场，[零容量删边](sharpness/capacity.md)及[指定端点的开迹](sharpness/short.md)给出进一步的有条件检验。
* [四点相位探针](square.md)给相反方向的限制。在 $[\beta_\chi,\beta_m]$ 上，纵向单线不可能有 $L(t)=O(t^{-4-\epsilon})$，任意 $\epsilon>0$ 均如此。若平方泡图在全部尺度有 $B_R\lesssim X_R^2/R^3$，则 $\widehat K_{00}(0,p,p)\gtrsim p$。
* [偶周期立方环面](current.md)上，单线 $t^{-4}$ 的统一上界足以控制横向正弦电流的方差。[带限波形提升](sharpness/amplification.md)把此方差转为带限电流的全部固定指数矩。[双盖等价](../embedding/cover.md)说明只用立方体绕数方差即可推出固定端曲率有界，[稀疏尺度](sharpness/sparse.md)给出只为得到一个非高斯子列所需的密度条件。

临界点的统一绕数方差上界仍未证明。无限体积谱估计不自动传至周期环面的最低频率。反过来，若有正弦方差上界和适当的泡图正则性，可由[电流标度形状](stiffness.md#消失主项后的标度形状)得到无限体积单线 $t^{-4}$ 的双边量级。

## 镜面谐波与法向流

取三维临界自由 XY，$N(t)=K_{00}(te_0)$、$U(t)=-K_{00}(te_1)$，$t\ge1$。

* [法向与同缝比较](normal.md)从零散度的转移向量式给 $N(t)\le C U(t+1)$。用两次散度及同缝正性还得 $U(\lceil(1+\delta)t\rceil)\le C\delta^{-3}N(t)$，$0<\delta<1/4$、$t\ge C/\delta$。因此 $cN(t)\le U(t)\le C(\log t)^3N(t)$ 对所有大 $t$ 成立。[近四次下界](../ward/peak.md)与[正下密度的四次下界](../ward/density.md)都传到 $U$。
* [同缝谐波比较](sector.md)把上述同缝结论推广至任意两种固定正整数谐波，亦可只读取两个正弦的符号。任意可积奇角读数的相关上界只需各自的一范数。对于固定非零荷，镜面反对称谐波二点与该荷二点的横向格差同阶。若 $g_k(t)$ 是 $k$ 荷轴向二点，偶数 $k>0$ 都满足 $g_k(t)\ge t^{-k^2-o(1)}$。
* [按通量加权的定向数](cross.md)给 $m$ 荷与 $2m$ 荷之间的条件概率读数 $P_m(t)$。若 $P_1(t)\gtrsim t^{-1/2}$，则 $g_1(t)\gtrsim t^{-3/2}$ 及 $X_R\gtrsim R^{3/2}$ 在全部尺度成立。尚缺所需的概率下界。
* [镜像双层的四副本比较](walsh/README.md)区分清分母后的各级系数与真实耦合。[强形式](walsh/saturation.md)在一般同址竖边网络上失败。[串接圈](walsh/cycle.md)保留弱平方比较，而[固定水平总方向](walsh/direction.md)可破坏此比较。[二边割](walsh/transfer.md)给相应的传递判据。尚未在整个格点上解决平方比较。

## 平滑缝流与带源计数

在零场无限体积自由态，固定 $0<\beta\le\beta_m$，记 $B_R=\sum_{Q_R}G(0,x)^2$、$L_R=(R B_R)^{1/4}$。$F$ 是直径 $O(R)$ 的光滑截面净流，体积电流测试另乘 $1/R$。

* [远处触面迹](wall.md)与[磁场的镜像墙](../ward/wall.md)排除磁场为非零高斯自由场且角流同时具有相同比例的正刚度核。[共同下降](../ward/step.md)把这一排除推到角流谱与磁谱的逐尺度比较。[薄层与高阶标记](seam.md)在局部幂上界下单独给出缝流平方的一致可积性。
* [双标记的精确系数](fourth.md)给无幂律假设的 $\mathbb E F^4\le C R B_R$。[高阶矩](moment.md)利用切向半空间预测与消去时间矩的平均。[触面数的上尾](count.md)与[带限平均](tail.md)进一步给 $\|F\|_p\le C p^3 L_R$。同阶界适用于体积测试。
* [连续截面迹](trace.md)给增量 $\|F_m-F_0\|_p\le C p^5 L_R (|m|/R)^{1/4}$。以 $L_R$ 归一后，三个方向的迹均在局部 $C^\gamma_t H^{-s}$ 紧，其中 $0<\gamma<1/4$、$s>7/4+\gamma$。体积场的任一弱子列极限决定沿该子列的全部迹。
* [两个磁窗](source.md)给带源净流的截面与体积测试矩界，允许两个源位置任意，磁窗以各自的二阶范数控制。[带源截面增量](moving.md)保留 $1/4$ 的时间指数，包含两源与截面重合的情形，并在 $s>3$ 时给带源迹相同的紧性。对任意阶磁插入与电流测试分居一个坐标切口两侧的情形，另有[单侧的直接比较](source.md#单侧磁插入)。

这些矩界尚未达到 $L_R$ 换成常数的强度。使用这一归一时，带源守恒式的源项趋零，未由此构造带非零接触项的标度电流。

## 局部涨落

* [角流与能量的白噪声](noise.md)用重合点的分拆和小块到半空间的最大相关。体积平方根定标下，$\beta\le\beta_m$ 的角流与任意磁场子列联合收敛到独立高斯白噪声和该磁场，覆盖带接触项的磁场。最近邻点积有有限温度导数时，中心化能量也是独立的白噪声。
* [中性可和性](neutral.md)在几乎每一温度给任意两种固定局部 $O(2)$ 不变三角多项式的平移协方差绝对可和，并有全方向一致的 $o(|x|^{-3})$ 衰减。[两条边](local.md)把任意两条最近邻差的整数线性组合的余弦提升到全部混合矩，允许次近邻点积、同边高次谐波和两边点积的乘积。在特定临界点上没有以满测集断言代替证明。

## 温度与尺度

* [滑动红外界](scale.md)覆盖高温区及 $\beta_\chi$，[自由谱扩展](sharpness/extension.md)说明到 $\beta_m$ 的延伸。
* [单位流](sharpness/flow.md)、[标号边](sharpness/edge.md)及[条件定向界](../os/direction.md)给出[二点函数倒数和](inverse.md)。在三维 $\beta>\beta_\chi$ 时 $r^{3/2}G(r e_1)\to\infty$，且 $B_R/(\log R)^2\to\infty$。这一步没有覆盖等号。另有[一荷柱体](sharpness/cylinder.md)、[电荷二](sharpness/charge.md)、[易轴各向异性](anisotropy.md)及[正场电压](sharpness/voltage.md)的响应估计。
* [任意整数谐波的同侧反射](reflection.md)与[倍荷的多端行列式](multiple.md)给出高荷二点间的温区比较。特别地，[荷二点态下界](harmonic.md)对 $0<\beta<\gamma\le\beta_m$ 给 $\sqrt{k_\gamma(r)}\gtrsim (\gamma-\beta)\sup_{n\ge128r}n g_\beta(n)^2$，其中 $k$ 为荷二，$g$ 为荷一，常数在正紧温区一致。[同温估计](density.md)把荷二与荷一的比较移到同一温度的密度一尺度集，[跨尺度估计](chain.md)给出以二者比值为权的内壳和。
* [局部时间](occupation.md)、[首次访问交换](exchange.md)及[带荷余图](charged.md)均是有限图恒等式或不等式。[单份闭迹](excursion.md)和[双份补偿](sharpness/compensation.md)给三维的充分条件，仍需长闭迹的定量损耗界。[平方泡图有限](sharpness/bubble.md)时可闭合相应温度微分，给出四维及以上的锐性证明。
* [轨道有限性](sharpness/orbit.md)、[条件熵](entropy.md)及[正边界扇区](sharpness/single.md)与[双流换向](../continuity/current.md)相关。平移不变态的分类和磁化连续性见[相应推导](../continuity/state.md)。

在三维，还没有由这些条件得到 $\beta_\chi=\beta_m$，也没有得到全部尺度的平方泡图比较。
