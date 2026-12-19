# 二点函数、相位曲率和净流

以零场三维最近邻圆自旋的无限体积自由态为主。有限图、固定角边界和周期环面的结论分别注明。下列各页是研究推导，尚待复核。$\beta_\chi$ 是自由磁化率发散阈值，$\beta_m$ 是齐向边界正磁化的阈值。

## 电流

$K$ 表示相位曲率，即 Fourier 整数流的协方差。在不同边上，它是实自旋电流关联的负值。同轴读数记为 $L(t)=K_{00}(te_0)$。

* [任意温度的无限体积估计](decay.md)给 $K_{ij}(x)=O((1+|x|)^{-3})$。对 $0<\alpha<2$，单线 $L(t)=O(t^{-3-\alpha})$ 等价于谱为 $O(|k|^\alpha)$，也等价于所有位移有该点态衰减。
* [主项与方向](stiffness.md)给 $\widehat K(k)=\rho(\mathbf1-kk^{\mathsf T}/|k|^2)+o(1)$，其中 $\rho$ 等于齐次正场的零场极限刚度，且 $2\pi t^3 L(t)\to\rho$。[平面求和](plane.md)把 $\rho$ 与化学势增压的二次项及自旋二点相连，特别在 $\beta<\beta_m$ 有 $\rho=0$。
* [镜像质量层](barrier.md)与[两流解耦](../continuity/decouple.md)共同排除零磁化高斯自由场分支上的正刚度。由[刚度阈值](../continuity/onset.md)得到 $\rho>0$ 与自发磁化为正等价。[斜条带的累计谱界](strip.md)把柱体曲率估计传至周期立方体的一整段频率。特别地，在 $\beta\le\beta_m$，周期体积的横向频率趋于零时，相应角流曲率一致趋于零。
* [触面迹](sharpness/terminal.md)给出条件定向的二阶比较及正刚度下的弹道必要条件。若原归一化磁场为非零高斯自由场，[零容量删边](sharpness/capacity.md)及[指定端点的开迹](sharpness/short.md)给出进一步的有条件检验。
* [四点相位探针](square.md)给相反方向的限制。在 $[\beta_\chi,\beta_m]$ 上，纵向单线不可能有 $L(t)=O(t^{-4-\epsilon})$，任意 $\epsilon>0$ 均如此。若平方泡图在全部尺度有 $B_R\lesssim X_R^2/R^3$，则 $\widehat K_{00}(0,p,p)\gtrsim p$。
* [偶周期立方环面](current.md)上，单线 $t^{-4}$ 的统一上界足以控制横向正弦电流的方差。[带限波形提升](sharpness/amplification.md)把此方差转为带限电流的全部固定指数矩。[双盖等价](../embedding/cover.md)说明只用立方体绕数方差即可推出固定端曲率有界，[稀疏尺度](sharpness/sparse.md)给出只为得到一个非高斯子列所需的密度条件。

临界点的统一绕数方差上界仍未证明。无限体积谱估计不自动传至周期环面的最低频率。反过来，若有正弦方差上界和适当的泡图正则性，可由[电流标度形状](stiffness.md#消失主项后的标度形状)得到无限体积单线 $t^{-4}$ 的双边量级。

## 温度与尺度

* [滑动红外界](scale.md)覆盖高温区及 $\beta_\chi$，[自由谱扩展](sharpness/extension.md)说明到 $\beta_m$ 的延伸。
* [单位流](sharpness/flow.md)、[标号边](sharpness/edge.md)及[条件定向界](../os/direction.md)给出[二点函数倒数和](inverse.md)。在三维 $\beta>\beta_\chi$ 时 $r^{3/2}G(r e_1)\to\infty$，且 $B_R/(\log R)^2\to\infty$。这一步没有覆盖等号。另有[一荷柱体](sharpness/cylinder.md)、[电荷二](sharpness/charge.md)、[易轴各向异性](anisotropy.md)及[正场电压](sharpness/voltage.md)的响应估计。
* [局部时间](occupation.md)、[首次访问交换](exchange.md)及[带荷余图](charged.md)均是有限图恒等式或不等式。[单份闭迹](excursion.md)和[双份补偿](sharpness/compensation.md)给三维的充分条件，仍需长闭迹的定量损耗界。[平方泡图有限](sharpness/bubble.md)时可闭合相应温度微分，给出四维及以上的锐性证明。
* [轨道有限性](sharpness/orbit.md)、[条件熵](entropy.md)及[正边界扇区](sharpness/single.md)与[双流换向](../continuity/current.md)相关。平移不变态的分类和磁化连续性见[相应推导](../continuity/state.md)。

在三维，还没有由这些条件得到 $\beta_\chi=\beta_m$，也没有得到全部尺度的平方泡图比较。
