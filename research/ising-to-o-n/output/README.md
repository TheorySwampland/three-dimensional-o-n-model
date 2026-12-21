# 三维 XY 临界自旋场

[一般分量的简明进展与缺口](status.md)

本页是研究入口。未特别说明时取单位圆最近邻铁磁零场自旋，从有限盒自由边界取无限体积极限。以自由磁化率首次发散点 $\beta_\chi$ 作为临界点。它也是指数衰减阈值。与外场磁化阈值的比较单独处理。尚未证明本模型的非高斯共形极限与局部应力张量。下列推导是研究稿，未独立复核。

## 已得格点估计

* [两尺度估计与非退化子列](../work/infrared/scale.md)以 $G(x)=\langle s_0\cdot s_x\rangle$ 记点积二点函数。写 $X_R=\sum_{|x|_\infty\le R}G(x)$，$B_R=\sum_{|x|_\infty\le R}G(x)^2$。已有 $X_R/R^2\le C X_r/r^2$（$R\ge r\ge1$）及沿同一列半径的正反射块下界。全尺度平方泡图上界 $B_R\le C X_R^2/R^3$ 等价于 $X_R/X_r\ge c(R/r)^{3/2+\epsilon}$，此加强尚缺。
* [镜面折叠](../work/sector/fold.md)以随机连续参数刻画镜面访问，独立重复一次后得到 XY 的 Duminil-Copin–Panis 型反射差分下界。[尺度推论](../work/os/reflection.md)给出 $X_R/R^{4/3}\to\infty$、$B_R\gtrsim\log R$，以及 $\limsup(\log X_R)/\log R\ge3/2$。若严格大于 $3/2$，则可抽出有平方泡图上界且小半径平方质量一致消失的尺度。单用这些空间二点估计不能排除白噪声子列，见[质量混合核](../work/os/mixture.md)。
* 在 $\beta_\chi$ 的三维零场自由 XY 中，[普通二点严格幂次上界](../work/large-charge/magneticpower.md)给出 $G(x)\le C(1+|x|)^{-1-\varepsilon}$。另有[荷二幂次与高荷可和性](../work/large-charge/chargedrop.md)，$G_2(x)\le C(1+|x|)^{-2-2\tau}$，且所有 $|q|\ge3$ 的 $G_q$ 具有一致的 $2\tau$ 阶加权和。这些上界尚未给出普通平方泡图与末尺度量的比较。
* [全阶跨组配对](../work/os/cluster.md)以 $G/2$ 为单分量协方差。任意两组自旋单项式的协方差绝对值受含跨组边的 Wick 配对之和控制，常数为一。回到 Ising 时用两份独立副本作正交变换。
* [固定内区混合](../work/ising-ii/mixing.md)从投影簇与幅度单调性推出固定区域和全部远外部的总变差混合，给出自由态的尾平凡性。内区随尺度扩大时没有同样的一致估计。
* [双副本](../work/switch/identity.md)把同分量负四阶累积量写为同图上两次配对的端点分割不同的正权和。直接把四条外腿合到一个顶点可证严格下界，但在相互距离相当的四点上只给出 $G^4$ 量级。[四副本](../work/triality/identity.md)用同一张图上的定向与 Walsh 变换提取四条独立臂和平方泡图代价，所需平均比较仍待解决。
* [平移荷](../work/ward/charge.md)以闭面附近格点自旋构造任意多重嵌套的平移 Ward 插入，适用于所有 $N\ge1$。荷在闭面上可含远程配对，直接平方有指数方差障碍。

## 有序相

对每个 $N\ge2$ 的有序平移遍历态，长波磁涨落有[恰好 $N-1$ 个等振幅横向自由场](../work/continuity/transverse.md)。对 XY，在[同向弱场](../work/lee/resolvent.md)的尺度上，[二阶位移矩的一致可积性](../work/continuity/scalar-variance/mass.md)确定了全尺度极限的扩散系数为 $\rho/m$。

**任意有限分量的非齐次弱场。** 在固定有序温度，令同向场为 $R^{-2}a_{R,i}$，其中 $0<c\le a_{R,i}\le C$，格胞延拓局部弱星收敛到 $a$。自由穷竭下按各点真实均值中心化，$R^{-5/2}$ 磁窗沿[全部尺度](../work/continuity/weak-profile.md)趋于 $N-1$ 个独立横向高斯场，协方差为 $m(-(\rho/m)\Delta+a)^{-1}$，纵向为零。用局部磁化的长度约束对横向场微分两次，给出核随纵向场变化的方程。

**齐次场与任意观察尺度。** 对上述全部有限分量有序相，[联合低频公式](../work/continuity/crossover.md)控制 $h+|k|^2\to0$。若 $hR^2\to a<\infty$，磁窗与全部角流联合高斯，角流为横向磁场梯度的 $m/A_T$ 倍加上独立白噪声。若 $hR^2\to\infty$，磁窗另乘 $\sqrt{hR^2}$ 后成为与角流独立的横向白噪声。角流的白噪声项在两段相同。

**纵向的下一阶涨落。** 在同一非齐次弱场下，按 $R^{-2}$ 定标纵向和，任意紧子列极限都是[横向 Wick 平方之和乘 $-1/(2m)$ 再加独立余项](../work/continuity/next-square.md)。即使无紧性也有方差下界及特征函数模上界。齐次外场下 $\liminf_{h\downarrow0}\sqrt h\,M'(h)\ge (N-1)(A_T/m)^{3/2}/(16\pi)$，若一列达到此下界，沿该列 $R=h^{-1/2}$ 的极限中余项消失。尚未证明普遍取等。

**严格零场的纵向窗。** [紧性与正向指数矩](../work/continuity/massless-square.md)将上述独立分解延至 $h_R R^2\to a\ge0$，包括严格零场。对非负紧支测试，紧性蕴含所有正向指数矩一致有界，任一非零测试的聚点都非高斯。无需紧性就有正向 Laplace 变换及方差的下界。若 $M(h)-m=O(\sqrt h)$，则沿全部尺度紧。若首项为 $(N-1)(A_T/m)^{3/2}\sqrt h/(8\pi)$，则全部尺度上纵向场恰趋于横向 Wick 平方之和乘 $-1/(2m)$。这两个上界条件仍待证。

**纵向频谱。** [联合下界](../work/continuity/longitudinal-spectrum.md)适用于 $h+|k|^2\downarrow0$ 的任意比例，严格零场有 $\liminf_{k\to0}|k|\widehat L_0(k)\ge (N-1)(A_T/m)^2/16$。同一尺度上若有任一非零频率的缩放谱有界，则极限二点在 Wick 平方项之外只允许非负接触项及正的 Yukawa 核混合。一处取等即确定整场。

**有序相的体电荷系数。** 对任意有限 $N\ge2$ 和固定 $m>0$ 的温度，$g(\mu)\sim m^2\mu^2/(2A_T)$，$e(x)\sim A_T x^2/(2m^2)$。证明用[随机反射](../work/continuity/fold-spectrum.md)把均匀偏移分散到体频率，再由[条件方差](../work/continuity/pressure-stiffness.md)控制体压强的二次系数。后一上界也适用于 $m=0$，不依赖增边单调性。

**磁化球面上的代价。** 固定有序温度、磁化 $mn$ 和垂直于 $n$ 的荷平面，联合压强的[凸对偶](../work/continuity/magnetization-cost.md)满足 $\limsup_{x\downarrow0} I(x,mn)/x^{3/2}\le4\sqrt\pi/(3\sqrt{N-1})$。若按全极限取等，则纵向的下一阶场恰为横向 Wick 平方，尚未证明取等。

**固定中心的增压条件。** 对 $N\ge5$ 的零磁化温度，任意同向场的[两端面相对角曲率](../work/center-plane/tilt-cost.md)已一致为 $o(S/n)$，$S$ 为截面积、$n$ 为端距，要求端距和方形截面边长都趋于无穷。若 $\limsup_{\mu\downarrow0}2g(\mu)\log(1/\mu)/\mu^2<1/16$，普通自由立方盒的原点沿全列收敛。尚缺该对数增益或同稿 (6) 的三点积分。若在二进周期立方体上，[净绕数等于 $\lceil L\log L\rceil$ 的概率](../work/center-plane/winding-test.md)负对数除以 $L\log^3 L$ 的下极限大于 $32$，也足以推出同一固定中心结论。[平滑旋转](../work/continuity/smooth-charge.md)给出 $\lfloor N/2\rfloor F(k)\le (1+\epsilon)2g(\eta)/\eta^2+C_\epsilon(k/\eta)^2$，$F$ 为单平面静态曲率。若反向能在任一 $1/\lfloor N/2\rfloor<\alpha<1$ 上把 $2g(\mu)/\mu^2$ 控制在 $F(\mu^\alpha)+o(1/\log(1/\mu))$ 内，即得所需增益。

**变温的红外极限。** 在正磁化开集内，任意有限 $N\ge2$ 的横向振幅和刚度均连续，允许[温度、实场、频率和观察尺度同时趋于极限](../work/continuity/thermal-limit.md)。$N=2$ 或 $N\ge4$ 的刚度在全部正温度连续。两个临界端点的 $R^{-3/2}$ 角流都是独立于方差规范磁场的高斯白噪声，尚未确定 $R^{-1}$ 尺度。

**全温度的零动量公式。** [横截面随机分块](../work/continuity/pressure-reverse.md)给出反向比较。对所有有限 $N\ge2$ 和 $\beta>0$，$\lim_{\mu\to0}2g(\mu)/\mu^2=\inf_{\mu>0}2g(\mu)/\mu^2$，等于各平移遍历态在非零频率趋零时的最大相位曲率，因而随温度上半连续。在 $N=2$ 或 $N\ge4$，零磁化时它为零。

**正交平面的电荷合并。** 任意有限连通截面上，[同时指定各平面荷的首能量](../work/continuity/charge-sum.md)等于只在一个平面指定荷数绝对值之和的首能量。因此当实场垂直所有这些平面时，多化学势增压只读最大的绝对值。结合零磁化时两平面曲率相加，对 $N\ge4$ 得到 $\rho_*>0$ 当且仅当 $m>0$。三个分量仍缺零磁化到零刚度的方向。[单色配对圈](../work/continuity/third-loop.md)把这一步归约到一份给定振幅的 Ising 图，已证明代数和不超过块边长平方根任意固定倍的圈对极限刚度没有贡献。若仍有正刚度，则[连接任意两个宏观球的圈数](../work/continuity/loop-spread.md)依概率趋于无穷。

**磁场与多个电荷的联合极限。** [方向选择公式](../work/continuity/charge-direction.md)同时取化学势 $t\lambda$、实场 $t^2H$。固定 $m>0$ 时，体增压除以 $t^2$ 趋于 $\max_{|n|=1}[m H\cdot n+\rho |T_\lambda n|^2/2]$。零磁化时则为 $\rho_*\sum_j\lambda_j^2/2$。因此 $N\ge4$ 仅用两个正交旋转平面的零场压强能区分两相，$N\ge3$ 也可用一个平面加正交实场。

**齐次弱场的全部位移矩。** 对每个固定有序温度和全部有限 $N\ge2$，记 $K_h$ 为单位横向二点，$M(h)$ 为齐次场磁化。则[正场刚度](../work/continuity/warm.md) $h^2\sum_x x_1^2K_h(x)/2$ 在 $h\downarrow0$ 时趋于 $\rho=m^2/A_T$，且按概率 $hK_h(x)/M(h)$ 取样的 $\sqrt h\,x$ 连同各阶矩收敛到 Fourier 变换为 $1/(1+(\rho/m)|p|^2)$ 的位移律。[两组背景共用横向探针](../work/continuity/probe-field.md)可以把均匀场在远端改为可和场，保留零场的锐常数。

**全部有限 $N\ge2$ 的有序态刚度。** 对每个固定温度和任一磁化 $me$、$m>0$ 的平移遍历态，[零场刚度张量](../work/continuity/stiffness.md)在反对称生成元 $T,S$ 上等于 $(m^2/A_T)(Te\cdot Se)$，其中 $A_T$ 是单位横向磁窗的牛顿核系数。角流与全部横向磁窗有联合高斯极限，减去磁场导数后只余独立白噪声。证明将[平面旋转](../work/continuity/ordered-current.md)用于倾斜的内部平面，再用[选择格边端点](../work/continuity/span.md)及[变半径能量估计](../work/continuity/variable.md)处理二维投影半径接近零的位置。

**有序 XY 的刚度等号。** 对每个固定有序温度，[严格零场的横向振幅](../work/continuity/scalar-variance/equality.md)满足 $\rho A_T=m^2$。证明以两种方式计算同一个平面预测的旋转响应。[面上密度平方根的高斯刚性](../work/continuity/orbit-score.md)和[局部配对](../work/continuity/scalar-variance/slice.md)确定有界区域的极限。[两色逆矩](../work/continuity/stem.md)、[外壳能量衰减](../work/continuity/scalar-variance/shell.md)和[在源区消去带权总量](../work/continuity/balance.md)给出[远带平方和](../work/continuity/strip-tail.md)，允许撤掉空间截断。这项证明无需先证明标记核本身趋于常数。

[局部终点概率](../work/continuity/road.md)和[全格平方和](../work/continuity/square.md)处理 $hR^2\le1$ 的小窗。[短程扣除](../work/continuity/scalar-variance/potential.md)在严格零场仍给标记势的任意阶矩。另有[两色核的协方差](../work/continuity/macro-potential.md)、[象限角扩散的热方程极限](../work/continuity/scalar-variance/evolution.md)及[块热浴的截面估计](../work/continuity/scalar-variance/bath.md)。

## 对照

[Ising 证明入口](../input/README.md)列出三组精确量词。格点同分量的四阶亏损、共同格距子列上的场重构、所有格距的唯一极限，以及从磁场极限到局部应力插入是分开的任务。个别文件采用方差为一的 $\sqrt2\,s^1$，涉及四阶量时与单位圆坐标 $s^1$ 差因子四。

## 场论结果

**任意有限分量的非高斯判据。** 取 $\beta_{\rm ord}$ 或 $\beta_*$ 的平移不变态。若[正场相关体积](../work/continuity/response-volume.md) $hM(h)\xi(h)^3$ 在零附近有界，$\xi$ 为横向二阶矩长度，则任一二点含非接触部分的标度极限在每个非负非零实 Schwartz 窗上都有严格负的四阶累积量，且存在非高斯重构子列。对每个这类窗，$\lim_{t\to\infty}2t^{-2}\log\mathbb E e^{t\Phi(f)}$ 恰为该分量二点的接触原子乘 $\|f\|_2^2$。体积上界仍待证。

**二进尺度的频率。** 若每个临界子列都满足四点 Wick 分解，则对每个固定常数 $B$，$Q(2^{-j})>B$ 和 $2^{3i}g(2^{-i})>B$ 的[指标下密度](../work/continuity/volume-frequency.md)分别至少为 $1/100$ 和 $1/150$。$N=2,3,4$ 可取 $1/2$ 和 $1/3$，XY 自由磁化率端点可取 $8/13$ 和 $4/9$。任何一项失败都给出无接触的非高斯重构子列。

**轴向质量与电荷。** 固定任意正温度和 $N\ge2$，允许垂直于荷平面的实场 $H$。体化学势的[零增压区间](../work/continuity/charge-mass.md)恰为 $[-\tau_H,\tau_H]$，$\tau_H$ 同时等于平面自旋二点的轴向指数衰减率、周期截面一荷能量极限和体能量在零密度的右导数。区间内部的平面磁化率等于原二点的指数加权和。

**增长荷数的检验。** 在同一 Wick 假设下，给定 $4/3\le\alpha<2$、$\epsilon>0$，对至少占上述第二个下密度的二进边长 $L$，[从一荷到 $L^\alpha$ 荷](../work/continuity/charge-band.md)的每次边际能量都小于 $\epsilon L^{\alpha/2-1}$，自由或周期截面同时成立。故例如只需周期截面 $E_L(\lceil L^{4/3}\rceil)\gtrsim L$ 就足以给出非高斯子列。等价地，只需在周期立方体上证明[单个净绕数](../work/continuity/heat-cost.md) $W_1=\lceil L^{4/3}\rceil$ 的概率至多为 $\exp(-cL^2)$。在 $N=2$ 或 $N\ge4$ 时，该概率负对数除以 $L^{5/3}$ 已趋于无穷。对 $N\ge3$，[平滑反射](../work/continuity/charge-reflect.md)把单荷检验降到 $q=\lceil L^{2/3}d_N(L)^{2/3}\rceil$ 和 $E_L(q)\gtrsim d_N(L)$，其中 $d_{3,4}(L)=1$，更高分量取 $\log^2(2L)$。也只需在周期立方体上有 $\Pr(W_1=L)\le e^{-cL^{3/2}}$。这些全尺度检验都能给出[体增压三次上界](../work/continuity/charge-test.md)，只检验指定荷处的最后一次加荷代价也够。对 XY，[任意慢增长的电荷](../work/continuity/charge-slow.md)也可检验。例如取 $q=\lceil\log\log L\rceil$，三次上界等价于 $\Delta E_L(q)\gtrsim\sqrt q/L$，也等价于 $\Pr(|W|\ge q)\le e^{-c q^{3/2}}$。后一个条件用整个尾部。在 $\beta_\chi\le\beta\le\beta_{\rm ord}$，此例只需通过检验的二进尺度[上密度大于 $1/3$ 或下密度大于 $1/4$](../work/continuity/charge-frequency.md#临界区间上的密度加强)就有非高斯子列。

**正荷背景的低能谱。** 在面积 $A=L^2$ 的周期截面，$N\ge3$，第 $q-1$ 荷、关于指定余轴为奇的[最低能量](../work/continuity/charge-wave.md)在零动量为 $E_q$，第一非零横动量处高出至多 $8\pi^2\beta/q$，适用于 $q\ge8\pi^2\beta$。还给出了降荷生成元的谱权和热迹中的重数。$N\ge4$ 时可在第二平面补上一荷，使总荷保持为 $q$。固定正荷密度 $q/A\to x_0\in(0,1]$、$1\le q\le A$ 时，在这个[总荷扇区](../work/continuity/charge-entropy.md)中，能量不超过 $E_q+v A$ 的本征值数按重数至少为 $\exp(c A\sqrt v)$，先固定充分小的 $v>0$ 再放大截面。进一步，若至少两荷各占正比例，[把每个平面的整数荷分别固定](../work/continuity/charge-split.md)后仍有这个下界。

**定荷态的大窗读数。** 正荷密度 $x>0$、各个荷占比趋于 $p_i$，若 $x=g'(\mu)$，则各个增长窗口上的[归一化荷生成元](../work/continuity/charge-order.md)按有界幺正插入共同读出同一个秩一矩阵 $xww^*$，$w_i=\sqrt{p_i}e^{\mathrm i\theta_i}$，相位独立均匀。允许不同窗之间有任意时间间隔。若 $g$ 在对应化学势不可微，另有等时间的共同方向结论。对 $N\ge4$，在[密度趋零的尺度](../work/continuity/charge-dilute.md)仍有相同结论，要求压强割线条件且窗口面积乘 $\mu x$ 趋于无穷，窗口边条作平滑处理。若所有临界磁场极限都满足四点 Wick 公式，可取窗口边长与 $\sqrt L$ 同阶。把荷集中在第一平面，另对[横向生成元的量子涨落](../work/continuity/charge-weyl.md)以窗口平均荷的平方根归一，有序的幺正插入给出 Weyl 真空泛函。时间间隔须比窗口平均荷的阶小。对[有限时间热迹](../work/continuity/charge-thermal.md)，指定两个非负荷，总和 $q\le L^2$ 不变。分荷之差的绝对值增大至少 $2\delta L^2$ 时，热迹比至多为 $C_\delta\exp(-c_\delta L^2 e^{-C_\delta a})$，$a$ 为正整数时间周期。先固定 $L$ 送 $a\to\infty$，同一比值趋于一。取任意 $N\ge2$ 的 $d$ 个平面，给定总荷 $q>0$，固定横截面先送时间趋于无穷，[非零绕数的分拆](../work/continuity/charge-cycle.md)趋于 $q$ 个标号上的 Ewens 律，参数为 $d$。再送 $q\to\infty$ 得 $\mathrm{PD}(0,d)$。对同一条绕圈，[两种长度](../work/continuity/charge-length.md)在各自的绕圈总量中所占的份额都趋近其绕数除以 $q$。若 $N\ge3$ 且随后 $q/L^2\to0,\ q/L^{3/2}\to\infty$，[两种宏观圈长的系数](../work/continuity/charge-length-limit.md)由零场纯态的键和单点二次矩给出。零磁化时只要求 $q/L^2\to0$，两个系数均为零。对 $N\ge2$ 的周期横截面，$|q|=o(L^2)$ 时，[固定时空窗的多层读数](../work/continuity/charge-local.md)的任何聚点都是平移不变 Gibbs 概率。零磁化时全列收敛，含两个临界端点。有序相若另有 $|q|/L^{3/2}\to\infty$，则极限是磁化方向在指定平面内均匀分布的纯态混合。对[定荷周期盒](../work/continuity/charge-box.md)，$a,L$ 可同时任意趋于无穷，分别指定各平面整数荷且绝对值之和为 $o(L^2)$。零磁化时同样有固定窗密度全列收敛，含 $a=L$。有序相 $N\ge3$、偶周期截面、$q=o(L^2)$ 时，[首能量渐近](../work/continuity/charge-ordered.md) $E_L(q)\sim q^2/(2\rho L^2)$ 和首态的平面内选态只需 $|q|/L\to\infty$（$N=3,4$）或 $|q|/(L\log L)\to\infty$（$N\ge5$）。在同一范围，[分别定荷](../work/continuity/charge-plane.md)时，极限中每个平面的磁化模平方占比等于其绝对荷占比，各平面相位独立均匀。[有序 XY](../work/continuity/charge-xy.md) 在 $L\ll |q|\ll L^2$ 有相同的首能量公式，允许自由及周期侧壁。在 $N\ge4$、共同化学势 $\mu$ 大于轴向质量时，[两平面化学势之差的响应](../work/continuity/charge-cusp.md)在每个固定时间周期都有零一阶导数，先送周期趋于无穷则有压强尖点。

**临界时的分荷热迹检验。** 取 $N\ge4$。若所有方差规范的临界磁场极限都满足四点 Wick 公式，则在正下密度的二进尺度上，$L^{4/3}\le q\le C_\beta L^{5/3}$ 中必有一个总荷，使两平面各取近半时[扣掉首能量的对数热迹](../work/continuity/charge-window-trace.md)超过任意预定常数乘 $L^{1/3}$。时间长度为 $L$。尚缺能排除此结论的上界。

**体电荷能量。** [固定密度极限](../work/continuity/density-energy.md) $e(x)=\lim_{|B|\to\infty,\ q/|B|\to x} E_B(q)/|B|$ 对全部有限 $N\ge2$ 存在。上述两个临界温度均有 $\liminf_{x\downarrow0}e(x)/x^{3/2}<\infty$，零场化学势增压在正下密度的对数尺度上至少有三次量级。若这个下极限严格正，就有前述相关体积上界。尚缺严格正性。

**同一子列上的所有固定整数荷。** 对 $\beta_\chi\le\beta\le\beta_m$，用[共同正规尺度](../work/embedding/association/harmonic-power.md)及[成对的辅助荷](../work/embedding/association/harmonic-all.md)，各个 $q\ne0$ 的格点谐波按自身轴向二点归一后，分离数据给出同一实时间理论中的非零温和场，具有唯一真空线、共同不变词域、闭前锥谱和类空交换。[有限维转角轨道](../work/embedding/association/harmonic-orbit.md)尚未给出一般高荷的洛伦兹标量性。另在[附加的合格条件](../work/embedding/association/harmonic-complete.md)下，一、二荷有联合标量 Wightman 重构且相应三点非零。可另读[二点的自旋限制](../work/embedding/association/harmonic-spin.md)及[一荷高斯反设的交换关系](../work/embedding/association/harmonic-commutator.md)。这些结论不等于一荷非高斯性。

[欧氏极限与重构](../work/os/field.md)给出沿一条共同子列的非零两分量场、混合矩、OS 性质与非零 Wightman 重构。使用了 [Qiu 的连续场旋转定理](https://arxiv.org/abs/2612.26587)。以 $(n^3X_n)^{-1/2}$ 乘格点自旋和，$n=\lfloor 1/a\rfloor$。每一条格距序列都可再抽出非零弱场极限，每个非零有符号实 Schwartz 测试的方差均为正。二点纯接触的极限会是白噪声，重构退化。排除一切此类子列等价于某个正幂的全尺度磁化率下比界。若其他正标量归一化沿某序列有非零弱极限，则上述规范场在原序列上收敛，归一化之比也收敛到唯一正数。全格距唯一性另待证明。

[四阶判据](../work/os/gaussian.md)表明，在每个既定极限上，整个向量场非高斯、某个正测试窗的同分量四阶累积量严格为负、所有正测试四元组的严格负性、同分量 Wightman 四点非 Wick 这四件事等价。因此可直接攻一个固定窗口，正的归一化亏损上极限给出存在性，正的下极限给出所有子列的非高斯性。

## 单泡与局部响应

* [实际开迹的单访和双访](../work/ising-i/trace.md)在同一个随机访问集合上得到精确一阶矩和常数为二的二阶矩界。若要接上 Ising I，还需从相交中选出可由物理四点亏损支付的部分。[一维反例](../work/loop/obstruction.md)同时否定 XY 与 Ising 的单配对全相交比较。
* [二分图完美匹配](../work/sector/matching.md)从 Bessel 零点乘积得到不同的交替路及删路二阶矩。[残余核极化](../work/sector/residue/polarization.md)给出固定两条同号外腿的亏损核正半定性。它不推出全部配对张量正半定。
* [逐点磁响应](../work/lee/response.md)提供另一条路径。若正边界磁化在相应半径有 $O(\sqrt{X_R/R^3})$ 上界，则两个分离窗口的协方差下界可转为严格四阶缺口。所需的正边界估计仍待证。

## 平面与应力

[整层 Markov 性与平面平方根态](../work/ising-ii/plane.md)把 Ising II 的平面输入推广到球面自旋，热力学极限中的信息控制目前针对固定内区。平方根态纯性另用尾平凡性。

[局部接触插入](../work/ward/contact.md)实现平移和任意光滑向量场的一阶自旋变分，并给出内部旋转流。在另有全局共形律时，[闭面荷](../work/ward/collar.md)实现嵌套或互离的积分 Ward 作用。[共形单应力](../work/ising-iii/anchor.md)在其所列磁场假设下给出格点上的非局域代表与三点读数。即便有标准三点系数也不能据此推出局部应力或正的应力二点系数。

## 临界点与分量数

[磁化阈值的扩展](../work/infrared/sharpness/extension.md)表明，对 $\beta_\chi\le\beta\le\beta_m$ 的每个固定温度，三维 XY 自由态都满足重构所需的二点输入。由此，上述非零重构子列、一般正归一化和四阶等价判据也适用于固定角磁化阈值处的自由态。这里不需要先识别两阈值。文中未主张任意 Gibbs 态唯一，也未排除两个阈值之间有区间。

在 $N=3,4$，[多分量配对和聚簇](../work/os/vector/cluster.md)与[高温侧端点](../work/os/vector/endpoint.md)给出另一种选态下的非零 OS 子列。先在周期磁化率一致有界的高温区取热力学极限，再从下方趋向其端点并选局部极限。由后来的[全分量分类](../work/continuity/sphere.md)和[固定正场比较及去边](../work/ising-ii/positive.md)，这两个分量数在端点固定温度的普通自由盒也有同一深内点极限。

[正场横向核](../work/lee/transverse.md)给出 XY 的 $m(h)\ge c h^{1/3}$（自由磁化率发散时）与树图上界。[相对角配分函数](../work/lee/phase/angle.md)把两正源的混合压强控制在一次横向耦合读数的常数倍以内。[温度导数](../work/infrared/sharpness/flow.md)将对数二点函数的导数化为随机多重图上的单位流能量。三者提供不同的判据，未直接给出正边界磁化的目标上界。

[有限树](../work/sector/tree.md)上已得到所有整数 $N\ge1$、任意非负边权的单泡估计，常数 $9/5$ 采用该页的径向亏损约定。[带符号回归](../work/os/regression.md)给出 XY 在树上对增边方向的二次型估计。环路使一般格点问题多出实质条件。

## 红外尺度的二分与应力条件

[红外归一化](../work/os/vector/infrared.md)下，$R^{-5/2}\sum_x f(x/R)s_x$ 沿全部 $R\to\infty$ 收敛到零场或无质量高斯自由场。这里 $N=2,3,4$，采用上节的高温侧端点态。若有任何非高斯子列，则必须 $X_R=o(R^2)$，并由内部 Ward 估计推出在该端点正边界磁化为零。二分结论没有确定实际所处的分支，在零场分支还需研究放大后的极限。

[局域双自旋模板](../work/ising-iii/pair.md)在共形磁矩和紧的径向表示下消去标量后裔并提取自旋二。还需单个四磁腿读数 $B>0$。另有最低磁层单纯性时，[接触论证](../work/ising-iii/contact.md)给出单应力对任意重叠磁窗的 Ward 恒等式及 $C_T=9\Delta^2/(64\pi^2 B)$。[两副本重叠](../work/ising-iii/vector.md)在附加二点 $L^2_{\rm loc}$ 收敛下处理最低层，适用于 XY 和 Ising。此模板在物理空间局域，所用格步数可增长。未证明格点模型满足全部输入。

[对称无迹梯度](../work/ward/strain.md)上的多重 Ward 恒等式不决定一般应力插入。[最近邻星的障碍](../work/ward/star.md)也排除了逐点条件居中且逐配置为散度的非零不变标量源。至于平面上的信息估计，[相反背景反例](../work/ising-ii/background.md)说明任意钉扎时的逐分量比较会失败。[两层屏的平均信息界](../work/ising-ii/screen.md)给出另一个可用目标。

## 正边界磁化连续性

[双流的无限轨道](../work/continuity/current.md)给出一条新的完整推导，尚待复核。若自由态二点函数的盒平均趋零，则自由态和固定角态的全部有限支撑 $O(2)$ 不变量同律。特别地，三维最近邻 XY 在 $\beta_m$ 的正边界磁化为零，压强在该点可微。证明同时使用自由流和正边界流。独立翻转合流的无限轨道，有限盒的相对熵只付出边界量级，从而翻转后仍可在任意有限块重配轨道。这个性质迫使红蓝差的轨道平均为零，唯一无限轨道则由二点估计排除。这里没有假设两类单份流本身都只含有限圈。

## 温度与 Gibbs 态

[有序区的加强](../work/continuity/order.md)把自由与齐向边界的 $O(2)$ 不变读数比较扩展至全部 $0<\beta<\infty$。正磁化时用四单位电荷在合流中产生至少两条无限轨道的正概率事件，并用红色遍历性及蓝色条件能量的下界在该事件上读取无条件能量。由此得到[平移不变 Gibbs 态分类](../work/continuity/state.md)与三维磁化的全温度连续性。这里不分类破坏平移的界面态。

## 扭转与非高斯性

在三维 XY 的两个候选临界点，有以下相互衔接的判据。

* 对两个分离正窗，[四阶亏损乘柱体扭转曲率](../work/os/vector/twist.md)有正下界，前提是按窗口方差归一化后互协方差不消失。[接线串联](../work/lee/series.md)已给扭转本身的全尺度正下界。仍需曲率的上界。
* [电荷压强](../work/lee/potential.md)表明，全尺度曲率有界等价于实化学势的单位体积增压 $g_\beta(\mu)=O(|\mu|^3)$，也等价于大整数荷的有限截面能量条件。[屏蔽估计](../work/lee/screen.md)给出一个充分条件 $m_T(h)\gtrsim(hM(h))^{1/3}$，其中 $m_T$ 是正场横向质量。已得到的反向估计有对数损失。
* [一般实相位的二次上界](../work/walsh/finite/opposite.md)从零相位曲率控制扭至对向的代价，给出分离面补偿的加权估计。[任意角度的全对齐比较](../work/ising-ii/annulus/twist.md)用同一类量控制分离区域的经典信息。[复源恒等式](../work/walsh/finite/route/complex.md)给出开迹上的方差解释。
* 在适当尺度，[双层压强](../work/dimer-hit/volume.md)于高斯极点的一致有界性同时检测平方泡图上界和正的四阶亏损。[四副本局部锁定](../work/loop/pin.md)已在全部点强制相位约束时提供所需正性，尚缺部分约束或去权版本。

[三、四分量专页](../work/os/vector/README.md)另列不同端点、四阶判据及其分量限制。[有向源的矩阵比较](../work/embedding/magnetic.md)及其[谱表示](../work/embedding/pencil.md)涉及同号微分，未完成一般有符号迹协方差比较。

## 刚度阈值

[两流解耦](../work/continuity/decouple.md)说明在磁二点无接触质量的任何联合子列上，按体积平方根归一的角流，在给定全部宏观磁窗后的均值与二阶矩都是常数。证明以分组平移传播反射零范数，再用高频振荡和两变量的散度恒等式处理全部碰撞部位。这里没有断言两类随机场独立。

[镜像质量层](../work/infrared/barrier.md)据此排除了零磁化临界点的正刚度。[两种有序性的阈值](../work/continuity/onset.md)给出三维 $\rho(\beta)>0$ 当且仅当 $\beta>\beta_m$，且 $\rho$ 在 $\beta_m$ 连续。在 $\beta\le\beta_m$，$\mathcal T_R=o(R)$、电流协方差 $o(|x|^{-3})$、周期压强误差 $o(n^{-2})$。由[平板极限](../work/large-charge/slab.md)，现仅需同一温度的中性剩余力 $\Pi_n=O(n^{-3})$ 即得下节的全部等价条件。目前只得到 $\Pi_n=o(n^{-2})$。

## 环面与平面信息

[双盖恒等式](../work/continuity/winding.md)把归一化热迹的二进增量写成配对圈无奇绕事件的负对数。[单角与零绕数](../work/ising-ii/winding.md)和[纯虚同号双盖](../work/embedding/cover.md)接起来，证明下列条件等价。这里只要求同一个固定温度，尚未判定三维 XY 临界点是否满足它们。

* 二进边长 $n$ 的周期立方体上，第一方向净绕数 $W_n$ 取零的概率有统一正下界。也可以只测 $\pi/2$ 的实扭角，要求配分比一致远离零。
* $\sup_n\operatorname{Var}W_n<\infty$。等价地，有一个一致的小指数矩，或每个固定指数矩均一致有界。定量形式见[绕数尾界](../work/embedding/association/tail.md)。
* 立方体每点对数配分函数的误差 $p_n-p_\infty=O(n^{-3})$，或固定比例立方体的归一化热迹一致有界。另见[无条件下界](../work/continuity/scale.md)。
* 全尺度固定端柱体扭转曲率有界，或 $g_\beta(\mu)=O(|\mu|^3)$。

[横向正弦测试](../work/continuity/wave.md)另给只用一个非零横向频率的充分条件。由[有限体积电流谱](../work/infrared/current.md)，要证明绕数方差上界，只需控制一条直线上相距 $t$ 的电流协方差为 $O(t^{-4})$，$1\le t\le n/2$。无限自由态的[零动量系数](../work/infrared/stiffness.md)等于正场刚度极限，又由[压强的联合凸性与二次比较](../work/continuity/pressure.md)等于 $\lim_{\mu\to0}2g_\beta(\mu)/\mu^2$。即使该系数为零，尚不足以推出所需的有限体积估计。

[平面信息估计](../work/ising-ii/thermal.md)由热迹控制两个可用直条带分隔的方块的量子互信息，适用于一般球面自旋。再由[条带熵率与面积律](../work/ising-ii/area.md)及[切口的尺度差](../work/ising-ii/rate.md)控制同心圆盘对整个远外部的二进平均信息。混号场下同图的**纵向**连通二点也可比零场大指数倍，见[交错场环](../work/continuity/longitudinal.md)。

[双盖回到临界 Ising](../work/continuity/ising.md)利用已有的分别接线、单臂、协方差和滑动估计，得到 $p_n-p_\infty\asymp n^{-3}$、立方热迹上界与正下界、第一奇扇区能隙 $O(n^{-1})$。因而热迹到平面信息的条件在该模型中可以满足。这里没有假定自旋临界指数存在。

## 内部流与空间应力

[一次内部流](../work/ising-iii/current.md)由折叠正性和整面通量得到 $a^{-2}j_i(x)$ 与任意有限磁窗的共同子列极限，允许磁窗互相重叠。该极限满足内部旋转 Ward 恒等式，二点非接触时非零。这个无条件结果只涉及一次插入。[电流的壳预测](../work/ising-iii/current-shell.md)给出了得到两流界并排除异常幂律高斯场的附加条件。

空间应力另见[构造入口](../work/ising-iii/README.md)。由[多环弱重叠](../work/dimer-hit/chain.md)和[径向指数作用](../work/ising-iii/flow.md)，若全格距共形磁极限与紧的径向表示成立且 $1/2\le\Delta<1$，则 XY 的最低磁向量层单纯，无需先证局部平方收敛。仍需给出磁场共形极限、径向输入及自旋二的正读数。

## 温度、平方泡图与双层读数

[定向偏差的平方界](../work/os/direction.md)给出 $|j|\le p^2$，$j$ 是各标号副本的定向均值，$p$ 是它落在源开迹上的条件概率。[多尺度温度积分](../work/infrared/inverse.md)由此得到三维 $\beta>\beta_\chi$ 时 $\sum_k 2^{-3k}/G(2^k e_1)^2<\infty$，故 $r^{3/2} G(r e_1)\to\infty$。证明没有覆盖端点 $\beta=\beta_\chi$。仅用逐图长度和电流作更强比较有[分叉反例](../work/continuity/channel.md)。[有限平方泡图下的响应](../work/infrared/sharpness/bubble.md)另给四维及以上的阈值相等，三维问题仍在。

在 $X_s/X_R\le C(s/R)^{3/2}$ 的共同纪录尺度上，[双层压强的扣除公式](../work/dimer-hit/subtraction.md)给出
$$
 F_R(1)-\frac N2\operatorname{tr}K_R^2=\frac N4\log(1/d_R)+O(1).
$$
这里 $K_R$ 是将单分量协方差按算子范数归一化后的矩阵，$d_R$ 是其最高模的四阶亏损除以三。适用 $N=1,2$，无需平方泡图上界。右侧是否一致有界正是非高斯性问题的一种形式。[正场回归检验](../work/switch/diagonal.md)给另一种检测法。

## 电荷差与尺度窗口

[电荷能隙](../work/large-charge/proof.md)把固定端曲率的无界性转成一列温度与接缝窗口中对多个荷差同时成立的上界。[两迹折返](../work/large-charge/return.md)把 $E_{q+1}+E_{q-1}-2E_q$ 写成两条差方向迹在长柱中均能贯通的概率衰减率。所需的累计折返损失下界仍缺。[同尺度化学势与高斯判据](../work/large-charge/mass.md)已经证明，若二点非纯接触的子列是高斯，则同一列对某个固定 $s$ 有 $R^3g_\beta(s/R)\to\infty$。

由[压强积分推论](../work/continuity/scale.md#无条件的对数平均)，在 $\beta_\chi$ 的二进周期立方体，$n^3(p_n-p_\infty)<\delta$ 的尺度上密度至多 $C\sqrt\delta/(1+\log(1/\delta))^{3/2}$。这项下界不提供临界压强误差的上界。

[自由投影簇的一臂概率](../work/continuity/arm.md)与齐向边界磁化在 $g_\beta(s)=o(s^3\log(1/s))$ 时都有轴向点积二点一半的上下指数。若进一步扭转曲率有界，[纯接触子列](../work/lee/plateau.md)必须在每个固定比例周期立方体中使磁场读数与电荷渐近解耦。两项都是条件结论。

## 周期原子、自由薄层与带荷路径

* [层磁化与原子](../work/continuity/atom.md)用荷一的有界乘算子处理三维 XY 偶周期立方体。在有序区 $\operatorname{Var}W_n\asymp n$，$\Pr(W_n=0)\asymp n^{-1/2}$，且绕数质量的平方根有离散梯度界。在零磁化区，$\sqrt n\,\Pr(W_n=0)\to\infty$。[纪录尺度判据](../work/large-charge/record.md)只需控制刷新纪录的平板长度上的中性损失。
* [自由薄层](../work/embedding/association/slab.md)给 $\beta\le\beta_m$ 时任意固定厚度的横向指数衰减，允许相关长度为厚度的高次幂。[无接触读数和 Wolff 簇](../work/os/disintegration.md)在曲率一致有界时把全部接触质量解释成独立的白噪声。
* [分段折返](../work/sector/slab.md)、[消圈后的匹配](../work/loop/contact.md)和[有向吸收概率](../work/loop/absorption.md)提供带荷穿越的局部估计。[开迹占用](../work/lee/density.md)和[逐路删谱](../work/dimer-color/spectrum.md)分别从双层压强和匹配零点控制多荷状态。尚缺足够大的相遇损失。
* [三、四分量的重叠压强](../work/dimer-hit/vector.md)以及[两个横向颜色](../work/dimer-hit/transverse.md)用振幅分组检验多分量迁移。平面信息及接触的不同目标见[唯一性路线](../work/ising-ii/README.md)和[平面自旋二判据](../work/ising-iii/plane.md)。

## 任意块混合与纯态涨落

[有限块标量](../work/continuity/block.md)与[任意块最大相关](../work/continuity/maximal.md)只用平移混合、立方对称以及坐标、面对角反射正性。在三维，半径 $r,s$ 两个立方体的中心距离 $D\ge4(1+\max(r,s))$ 时，全部平方可积函数的最大相关至多 $C\sqrt{(1+r)(1+s)}/D$。同样得到单块至远半空间的平方根衰减。这里没有给定第三组观测，亦未以此控制全部外部联合信息。

[齐向态](../work/continuity/spin-wave.md)在任一固定逆温度先减去磁化再按 $R^{-5/2}$ 定标，纵横分量沿全部尺度趋于独立的、允许退化的高斯自由场。其证明结合[牛顿协方差的四点检验](../work/continuity/free.md)与[有符号背景行列式](../work/walsh/finite/pencil.md)。有序相 $m>0$ 时 XY 横向振幅满足[刚度等号](../work/continuity/scalar-variance/equality.md) $\rho A_T=m^2$，[振幅秩一与转动](../work/continuity/transverse.md)给出每个有序温度的纵向振幅均为零。结合[斜轴观测与纵向消失](../work/longitudinal-zero/proof.md)，在每个有限 $N\ge2$、每个固定 $\beta>0$，任一磁化 $me$、$m>0$ 的平移遍历 Gibbs 态都沿全部正实尺度给出恰好 $N-1$ 个独立等振幅的横向自由场，$m^2\le\beta a_T\le1$。

[相对角信息与 Hellinger 亲和](../work/continuity/overlap.md)把临界热迹问题等价为周期体积相隔半周期两层自旋的互信息有界。也可只测一个额外的整体转角携带的信息。在有序相，该角信息为 $\tfrac12\log n+O(1)$。

## 平板、路径与平移通量

* [端层碰撞](../work/ising-ii/force.md)、[热核积分](../work/ising-i/heat.md)和[相同标签回返](../work/ising-i/return.md)分别解释中性力与两端压强。[弱场替代](../work/ising-ii/weak.md)、[分片接线](../work/walsh/finite/block.md)及[逐端口释放](../work/embedding/release.md)减小所需的边界强度或连线范围。
* [电荷切缝](../work/dimer-color/diagram/seam.md)给整缝 $1/R$ 量级的无对数扰动窗口。[路由损失](../work/loop/loss.md)将累计代价联系到吸收概率的分散，[随机标记](../work/sector/gate.md)利用多次共访。[横向质量](../work/lee/marginal.md)与[跨截面一荷投影](../work/lee/cylinder.md)给出部分幂次增益。
* [强竖向临界 XY](../work/ising-iii/plateau/README.md)在竖耦合 $v\ge21/20$ 时有一个轴的局域转移生成元和分离磁窗上的闭面平移公式。这没有包括各向同性临界模型。[回到 Ising](../work/ising-iii/plateau/flow.md)则在所有各向同性正逆温度给出转移对数的算子范数局域性。另见[无磁荷自旋二](../work/ward/README.md)的条件排除与[平面局域性](../work/ising-iii/lift.md)。

## 平板与电荷的进一步估计

* [中层条件图](../work/ising-i/middle.md)用同一幅图上的逐标号平方和与总和的条件方差分别表示中性压强差和角曲率差。式 (4) 只需两者的相对比较再有一个双对数增益。[端角最大值原理](../work/embedding/cone.md)允许一侧各点的端角相异。[端口混合子式](../work/embedding/contact.md)和[单向有限增边](../work/walsh/finite/bond.md)把中性测试改为局部接线或有限能量响应。
* [横放窄柱](../work/lee/tube.md)在 $\beta_\chi$ 给出全部截面半径 $R$ 与整数 $q\ge1$ 的严格能量曲率下界 $E_{q+1}+E_{q-1}-2E_q\ge(2R)^{-Cq\log(2q)}$。这还达不到 $1/R$ 的尺度。[共同访问](../work/sector/chain.md)控制整块二阶矩，[闭圈链](../work/loop/circuit.md)允许沿多条不共用的实际闭迹折返。几何障碍见[路径索引](../work/loop/README.md)。
* [三、四分量的端点角比较](../work/ising-ii/vector.md)给源强单调性、环带与标准柱的比较、稀薄大荷判据。任意 $N\ge3$ 还可用转移本征值的旋转重数从热迹控制绕数矩。对于应力，[校正后的平面能量](../work/ising-iii/calibrated.md)用切向差分保持平面平移荷，在文中共形与分隔假设下定标同一个局域模板。

## 各端角与三分量自旋

[逐点力矩](../work/continuity/torque.md)对每个端角作同一参数的 Cayley 变换，把 $\log Z$ 的另一端角导数变成上半平面函数。对 $|\theta_i|\le\pi/2$，端角压强损失至多 $4\sum_i t_i\log\sec(\theta_i/2)$，$t_i$ 为全对齐时从该点流向另一端的曲率份额。[同时释放](../work/continuity/release.md)据此把片内接线的误差主项降至 $C_\beta s_l\log(2n)/b$，要求片长 $b\ge C_\beta\log^2(2n)$。另见[相关高斯角](../work/embedding/correlated.md)。

[三分量 Heisenberg 的实稳定逼近](../work/continuity/heisenberg.md)由二态交换的部分对称化、矩阵拼接和自旋对称子空间投影得到。它允许两个独立复平面荷源和任意实第三场。在各向同性模型，结合[端角最大值原理](../work/ising-ii/cone.md)，得到逐点角压强界、带背景的两源压强估计和任意有限连通截面的转移能量对整数荷的凸性。未由此推断普通三分量内边的单调性。

[同点首投影与双点谱](../work/lee/center.md)区分反转一条或两条末段。两份电荷相差二时只反转一条会留下指数因子，原先的同点乘积和下界在一般连通截面失效。允许两个插入位置不同可恢复激发能隙的曲率检验，临界方柱还可直接在中心点给出随能量窗口变化的下界。

## 反射奇性与体积涨落

[块的反射奇性](../work/ward/parity.md)将最大相关界的单端幂次从 $1/2$ 分别提高至 $3/2$ 和 $5/2$，后者包括空间对称无迹二阶张量。[角流白噪声](../work/infrared/noise.md)说明在零磁化区，$R^{-3/2}$ 定标的微观角流沿任一磁场极限列均为与磁场独立的高斯白噪声。它不决定 $R^{-1}$ 定标的守恒流在分离点的极限。最近邻点积可微时，体积平方根定标的中心化键能量也有独立白噪声极限。另见[几乎处处的中性可和性](../work/infrared/neutral.md)。

## 正间隙预测、倍荷与应变

[近处的反射配对](../work/continuity/prediction.md)足以控制任意远处的半空间预测，无需两次插入重合处的方差。在 $\beta\le\beta_m$，各整数荷的轴向相关统一满足 $g_m(R)\le C(r/R)g_m(r)$。[同侧反射](../work/infrared/reflection.md)和[倍荷温度积分](../work/infrared/multiple.md)据此控制荷一与荷二的温度响应，特别是 $\beta_\chi<\beta\le\beta_m$ 时 $r^4g_2(r)\to\infty$。在 $\beta_\chi$，若能证明[平面角流的有号比较](../work/os/plane.md)，即可得到所有半径的 $g_1(r)\gtrsim r^{-3/2}$。参见[正交磁窗上的后验交叉响应](../work/switch/visit/transverse.md)和[双簇割](../work/switch/visit/diameter.md)。

[无迹键能量](../work/ward/white.md)在体积平方根定标下收敛到与磁场独立的非退化白噪声，无需热容假设。离接触的[五次齐次项](../work/ward/leading.md)只能是 $\kappa\partial_i^2\partial_j^2(4\pi |x|)^{-1}$，$\kappa\ge0$，XY 与 Ising 均适用。[原场](../work/ward/primitive.md)与[谱修正](../work/ward/filter.md)可以保持整面配对，但依赖整张平面，尚缺横向局域性。

## 任意分量数与任意平移不变态

[稀疏改动层间核](../work/continuity/plane.md)利用周期转移算子的范数，得到任意平移不变最近邻球面 Gibbs 态的坐标反射对称性及正性。[按尾事件耦合两份自旋](../work/continuity/glue.md)证明尾事件域等于平移不变事件域，进而沿斜面交替拼接，并以熵比较恢复原态，得到面对角反射正性。包括 $N=1$。

因此三维每一平移遍历 Gibbs 态都有[全尺度自由涨落](../work/continuity/ergodic.md)。令 $m$ 为该态的磁化向量，取 $R^{-5/2}\sum_x f(x/R)(s_x-m)$，极限协方差为 $A/(4\pi|x-y|)$，其中
$$
  |m|^2 I-mm^{\mathsf T}\preceq \beta A\preceq I .
$$
高斯性使用中心化高斯支配、反射零范数和聚簇，不需要四点不等式。遍历态分类另见[磁化长度定理](../work/continuity/sphere.md)。这个归一化下若零场临界遍历态有非退化极限，它必为自由场，故要找有不同涨落律的临界场，仍需在零振幅方向用方差重新定标。

[量子核的 Lorentzian 收缩](../work/ising-ii/lorentz.md)及[逐点弦定位](../work/ising-ii/annulus/chord.md)给任意 $N\ge3$、外场共用余维至少二的子空间时，该子空间内的两点协方差算子范数不超过一个未受场分量的两点函数。[半圆插值](../work/ising-ii/semicircle.md)给出任意 $N\ge2$、有符号同轴背景下逐点独立选方向的次高斯压强界。另见[力矩与压强的联合圆盘](../work/ising-ii/torque.md)。

[真实软场释放](../work/embedding/soften.md)以每个外标签初始的传输份额分别计费。[长边层级](../work/embedding/hierarchy.md)用有限面密度的增强实现压强误差 $Cs_l/J$，增强本身的中性压强仍待控制。[弱场频率响应](../work/lee/logistic.md)给有序区的配对终点方差消失与尺度方程。

## 周期端点与统一定标

对所有整数 $N\ge2$，[切面不等式](../work/continuity/cut.md)从任意有符号纵场的协方差支配得到两个交叉配对和的上界，再用[单点钉扎](../work/dimer-hit/pin.md)得到无度数限制的 $g_{ai}\ge g_{ab}g_{bi}$。对两个固定大小、耦合度有界的窗，若跨窗点积二点至多 $\delta$，[联合密度与乘积密度的比](../work/continuity/window.md)一致为 $1+O_\epsilon(\delta^{1-\epsilon})$。

[周期磁化率端点](../work/continuity/endpoint.md) $\beta_*$ 有内部不变的平移遍历 Gibbs 态。[固定温度比较](../work/os/vector/fixed.md)表明 $\beta<\beta_*$ 时普通自由立方体与偶周期立方体收敛到同一纯态，$\beta\uparrow\beta_*$ 时的任意聚点均可用于上述端点定理。在 $\beta_*$ 和趋向该值的任意温度列，偶周期盒磁化率均趋于无穷。[自由盒移点](../work/os/vector/root.md)可在固定温度选出平移不变的局部极限，仍需排除端点整体磁化。

高温侧端点态满足 $X_R\ge cR$，沿纪录半径可得无接触的场和非零 Wightman 重构。[四点刚性](../work/dimer-hit/rigidity.md)将整个向量场高斯性化为任意给定单一非负非零测试的第四累积量为零，也等价于一对非负非零窗的异轴四点缺口为零。未证明存在严格的极限缺口。

## 磁场与角流的尺度分离

在三维临界 XY，若 $R G(Re_1)$ 与 $R^3 K_{11}(Re_1)$ 在同一振幅上呈非零牛顿核及其二阶导数，并满足相应小尺度上界，[镜像质量层](../work/ward/wall.md)使平滑缝流趋于零，而[远处的触面迹](../work/infrared/wall.md)给出相反的概率下界。[谱下降计数](../work/ward/step.md)将矛盾传回二进尺度。没有排除角流振幅相对磁振幅趋零的情形。另有[平滑净流的四阶上界](../work/infrared/fourth.md)，量级至多 $C R B_R$。

在有序区，[非齐次弱场](../work/lee/resolvent.md)取 $R^{-2}a$，在共同子列以 $m(D+a)^{-1}$ 表示横向高斯协方差。[弱场与纯态的流](../work/lee/ward.md)给出联合高斯性。由[终点矩](../work/continuity/scalar-variance/mass.md)与[平面旋转](../work/continuity/scalar-variance/equality.md)，沿全部尺度有 $D=-(m/A_T)\Delta$。

## 一般分量数的选态

[对数凹权与随机激活](../work/os/vector/activate.md)首先确定任意正场平移不变 Gibbs 态的余维二投影联合律。余下角变量在给定投影后是随机耦合的圆周铁磁。[双流在平稳环境中的延伸](../work/continuity/environment.md)恢复全部条件律，得到[正场、零场最大磁化及联合支撑面的唯一性](../work/continuity/face.md)。若最大磁化为零，全部平移不变 Gibbs 态相同。适用任意有限 $N\ge2$，不要求点积随所有耦合单调。

[相邻盒合并](../work/continuity/join.md)给出盒场压强与体压强之差至多 $C\sqrt h/R$。若两种磁化长度共存，[弱场路径](../work/os/vector/branch.md)在有零磁化可逼近纯态时会实现全部中间长度。[一般分量数的分类](../work/continuity/sphere.md)已经排除这种共存。

在 $N\ge4$，可用[淬火变分](../work/continuity/quenched.md)将[固定一个磁化坐标的约束](../work/embedding/association/constraint.md)施加在纯态上。[带状球谐](../work/embedding/charge-axis.md)的符号使短磁化态和最大磁化态不能同时存在。配合二、三分量结论，得到全部 $N\ge2$ 在[体磁化起点](../work/continuity/boundary.md)及周期磁化率端点处都有唯一平移不变态。两处分别固定温度取偶周期盒即可得到临界纯态和非零重构子列。对固定温度下的普通自由盒，$N\le4$ 时[任意深内点](../work/ising-ii/positive.md)也成立。

## 法向角流与光滑截面

对任意固定 $2\le N<\infty$，在上述高温侧端点态中取一对正交分量 $X,Y$，写 $j_i(x)=\beta_*(X_xY_{x+e_i}-Y_xX_{x+e_i})$。由[平移磁腿的格点 Ward 估计](../work/ward/peak.md)，
$$
 -\langle j_1(0)j_1(Re_1)\rangle\ge cR^{-4}
                    \exp(-C\sqrt{\log R\log\log R}) .
$$
在临界自由 XY，右端可在一组[有正下密度的二进尺度](../work/ward/density.md)上取为 $c R^{-4}$。这里没有对磁场高斯性或临界指数作先验假设。对实非零光滑紧支 $\xi$，真空整数流单缝 $\sum_{z\in\mathbb Z^2}\xi(z/R)I_1(0,z)$ 的[方差至少为 $c_\xi\log R$](../work/ward/trace.md)。这与周期绕数不同，也不妨碍沿法向再平均。对后者，[六个厚面窗](../work/dimer-color/pressure.md)给出了由每个固定实参数的真空指数矩一致有界推出四阶缺口的判据，指数矩输入仍缺。

## 三分量的磁化长度与固定端点

对 $N=3$，从[量子位的实稳定性](../work/os/vector/qubit.md)和[每个正磁化可逼近纯态的纵向零振幅](../work/embedding/association/longitudinal.md)，经[稀疏激活方差](../work/continuity/activation.md)、[退火压强的一阶项](../work/continuity/anneal.md)和[淬火压强延拓](../work/embedding/quenched.md)，得到同温度全部平移遍历 Gibbs 态有同一磁化长度。该长度连续，$\beta_*$ 处为零。固定此温度时的一般自由盒无需选择移动根，远离边缘即可，总有与高温侧相同的临界极限。该态的非零场论重构仍取子列。对 $N=4$，纵向零振幅及场与激活强度之比充分大时的退火一阶式也成立，这里使用的复场延拓只覆盖三分量。

## 自由盒、纵向模与四阶缺口

* 对全部有限 $N\ge3$ 的固定零场温度，允许原格外面接任意有限零场铁磁图。[含噪边观测与刚性](../work/ising-ii/rigid.md)给出内区离平移及内部均不变的参考态有固定局部差距的点至多为 $O(R\log^2(2R))$。[嵌套投影](../work/ising-ii/prism/joint.md)给出全自旋内外互信息的同阶上界。对 $N\ge5$，精确中心仍有[采样条件](../work/ising-ii/prism/comb.md)。
* 在 $N\ge4$ 的有序平移遍历态，[两个横向反号](../work/os/vector/shear.md)排除非标量、非向量的长波。[单轴平方](../work/os/vector/recover.md)给出任一非正交方向线性波的恢复公式。恢复使用全格平方记录。排除纵向波还可用[稀疏观测的高频消去](../work/longitudinal-zero/sparse.md)及其[条件方差应用](../work/longitudinal-zero/proof.md)。另有[三点核的矩阵序](../work/embedding/association/response.md)。
* 对 XY 的两个不交非负磁窗，仅用一种[电荷分配的四阶缺口](../work/dimer-color/shape.md)，乘以两端接线曲率就至少为归一交叉二点除以 $4e^2$。在平方泡图和行平方和受控的常数窗上，若磁窗极限高斯，[易轴传播](../work/lee/easy.md)和[多角度推广](../work/lee/phase/mixed.md)说明给同号二次型加入小倾斜后，受该窗支配的磁读数仍联合高斯。中性点积扰动只得到[有限阶消失](../work/lee/energy.md)。

## 任意分量的实外场与随机观测

[张量形式的自适应 Wick 泛函](../work/dimer-hit/color-wick.md)与[一个实方向的相位选择](../work/continuity/real-wick.md)给出所有整数 $N\ge1$ 的任意实场协方差估计。在通常铁磁图上，$N\|\operatorname{Cov}(s_i,s_j)\|_{\rm op}$ 至多为插入点积后两腿互连且不用场腿的权，不要求有公共的无场方向。证明也容许任意实矩阵边和单点负半定二次项。对零场反射图，普通单份根闭迹的触面概率平方由二阶球谐的归一化镜像二点控制。另有[圆周的完整路径解释](../work/embedding/association/probe-mirror.md)。

在每点以任意固定正强度作一次独立的全分量高斯观测，[条件互信息](../work/continuity/noisy-path.md)在原图距离上指数衰减，可另行告知任意确定集的真实自旋。三维零场铁磁图局部极限的后验态几乎处处尾平凡。这是在真实记录下平均得到的结果。它没有比较不同原态产生的记录律，尚不推出零场全体 Gibbs 态唯一。
