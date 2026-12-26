# 无序 XY 与深 Higgs 的长波流涨落

**研究推导，待复核。** 两侧先各自取原来允许的全空间态。这里取得一个共同的红外涨落极限，保留所有重叠源上的联合矩。它只匹配大于质量长度的长波涨落，尚不识别有限质量的两份场。

## 共同极限

以下用 $\mathcal I$ 表示实守恒流，$\Xi>0$ 表示其横向二次系数。对 $h\in C_c^\infty(\mathbb R^3;\mathbb R^3)$ 写 $h_L(x)=h(x/L)$。

* **XY。** $0<\beta_0\le\beta<\beta_\chi$，无限自由态，格距一。$\mathcal I(h)=\sum_b I_b\int_b h$ 为[整数净流](../current/start.md#扭转响应与角流的区别)，包含扭转源处方的接触项。取[横向系数](susceptibility.md) $\Xi=\Xi_\beta$ 和磁长度 $r=\lceil\max(1,m(\beta)^{-1})\rceil$，置
  $$
  D_\beta=\max(1,r^2/\Xi_\beta),\qquad B_\beta=D_\beta\log(2D_\beta).
  $$
* **Higgs。** 取[共同反项下的连续磁通流](family.md#共同结论) $\mathcal I=J$，$\Xi=\chi$ 为[低动量系数](momentum.md#实解析性与低动量展开)。固定 $\kappa,d=\delta_0$ 后取[充分弱的耦合](axis.md)，可令 $e$ 改变或趋于零。取 $r=\lceil\max(1,d/m)\rceil$，$m/d$ 为[整份流多项式的隙下界](family.md#共同结论)，置 $B_{\rm G}=1$。常数可依赖 $\kappa,d$，不依赖允许的热力学层族、连续聚点和充分小的 $e$。

在各自的单位中，若 $L/r\to\infty$ 且 $B(r/L)^3\to0$，则
$$
\boxed{\qquad
Z_L(h)=\frac{\mathcal I(h_L)}{\sqrt{\Xi L}}
\ \longrightarrow\ W(\operatorname{curl} h),
\qquad} \tag{1}
$$
其中 $W$ 为三分量独立的标准实白噪声。收敛指任意有限组光滑紧支测试上的联合律与全部固定阶矩。具体地，对固定窗有
$$
\begin{aligned}
\mathbb E Z_L(h) Z_L(g)
&=\int\operatorname{curl} h\cdot\operatorname{curl} g +O_{h,g}((r/L)^2),\\
|\operatorname{cum}(Z_L(h_1),\ldots,Z_L(h_n))|
&\le C_{h_1,\ldots,h_n}\big[B(r/L)^3\big]^{n/2-1},
\qquad n\ge4\text{ 为偶数}.
\end{aligned} \tag{2}
$$
奇阶为零。以下估计取 $L\ge r$。对 $\beta\uparrow\beta_\chi$，由[横向系数下界](susceptibility.md#近临界下界)，任意固定 $\epsilon>0$ 下 $L\ge r^{4/3+\epsilon}$ 已足够。[伸展指数矩的加强](#用伸展尾缩短窗口)还给某个 $\epsilon_0>0$ 下 $L\ge r^{4/3-\epsilon_0}$。另有一条可只取 $L/r\to\infty$ 的[条件结论](#较短的条件窗口)。

**共同的尺度选择。** 取两侧同一个 $\lambda\to\infty$，令
$$
L_{\rm X}=\lambda\Xi_\beta,\qquad L_{\rm G}=\lambda\chi .
$$
各自作单位电荷对应的源换算 $L^{-1}h_L$，再同乘 $\sqrt\lambda$ 放大涨落，恰得 (1)。固定两侧参数时总能这样取。若同时令 $\beta\uparrow\beta_\chi$ 与 $e\to0$，充分条件为 $\lambda\ge r_{\rm X}^{1/3-\epsilon_0}$ 和 $\lambda e^2\to\infty$，因为 $\Xi_\beta\ge r_{\rm X}^{1-o(1)}$，且 $\chi\gtrsim_{\kappa,d}e^2$。这里 $\epsilon_0$ 可任取小于下文严格磁幂增益的三分之一。未经共同放大的流读数趋于零。所得高斯流核支在对角，未保留有限距离的带电态与分离截断四点，和[全尺度匹配障碍](../match/scale.md)相容。

## 一个长度块的矩

考虑任意支在半径 $C_0 r$ 盒内的实光滑向量测试 $f$，满足
$$
\|f\|_\infty+r\|\nabla f\|_\infty\le A.
$$
对 $p\ge2$ 固定，有
$$
\boxed{\quad
\|\mathcal I(f)\|_p\le C_p A\sqrt{\Xi r}\, B^{1/2-1/p}.
\quad} \tag{3}
$$
常数允许依赖 $C_0$。

规范侧由[次高斯界](source.md#极限和全阶界)，左端至多 $C_p A c_e r^{3/2}$。用 $\chi\gtrsim_{\kappa,d}c_e^2$ 且 $r$ 只依赖固定参数即得。XY 侧由[全动量二次上界](susceptibility.md#结论)及 Parseval，二阶矩至多 $C A^2\Xi_\beta r$。因为对应键表 $a_b=\int_b f$ 的一阶格差至多 $A/r$，有至多 $C r^3$ 项。

对其余阶数令 $U=\mathcal I(f)/(A r^{3/2})$，只处理 $A>0$。由 Fourier 权转回角积分，取绝对值得
$$
\log\mathbb E e^{tU}
\le\beta\sum_b\big[\cosh(t a_b/(A r^{3/2}))-1\big]\le C t^2,
\qquad |t|\le r^{3/2}.
$$
先作有限自由盒再取极限。这里整数流源中 $|e^{i\theta}|=1$，角积分中的实部为 $\cos(\nabla_b\theta)\cosh(t a_b/(A r^{3/2}))$。故 $\mathbb P(|U|>u)\le 2\exp[-c\min(u^2,r^{3/2}u)]$。二阶矩至多 $C/D_\beta$，这里也用了原格裸方差上界。取 $T=C'\sqrt{\log(2D_\beta)}$，因 $D_\beta\le C r^2$，充分大 $r$ 时 $T\le r^{3/2}$。在 $|U|\le T$ 上付 $T^{p-2}\mathbb E U^2$，其余用尾积分并选足够大的 $C'$，得
$$
\mathbb E |U|^p\le C_p D_\beta^{-1}\log(2D_\beta)^{p/2-1}.
$$
有界 $r$ 直接调整常数。恢复尺度即得 (3)，当 $D_\beta=1$ 时用 $\Xi_\beta\ge r^2$。

## 两组分离时直接用净流的矩

若两组测试沿某坐标由空带宽 $s$ 分离，记 $P,Q$ 为各组流变量的乘积。两侧都满足
$$
|\operatorname{Cov}(P,Q)|\le C e^{-c s/r}\|P\|_2\|Q\|_2 . \tag{4}
$$

规范侧用坐标反射把左组读在正时间，右组平移至半空间边界，应用[中心化隙估计](family.md#共同结论)。反射范数不超过普通二阶范数。

XY 侧须处理同键项。若 $P=\prod_{k\in S}(I,a_k)$，置
$$
V_P=i^{-|S|}\left.\prod_{k\in S}\partial_{t_k}
\,U_{\sum_{k\in S}t_k a_k}\right|_{t=0},
\qquad
U_A=\exp\left\{\beta\sum_b[\cos(\nabla_b\theta+A_b)-\cos\nabla_b\theta]\right\}.
$$
于是 $\langle V_P\rangle=\mathbb E P$。两组键支撑互离时 $\langle V_P V_Q\rangle=\mathbb E[PQ]$，因为密度比分解，允许各组内部有任意重复。每个 $V_P$ 是局部的自旋反号偶多项式。对一张与其镜像之间留下至少一格间隙的坐标面，反线性自旋反射给
$$
\|\,[V_P]\,\|_{\rm OS}^2
=\mathbb E[(\Theta_I P)P]\le\mathbb E P^2.
$$
$\Theta_I$ 按轴向量反射净流，额外的负号来自 $i^{-|S|}$ 的共轭，净流整体反号保持真空律。减去均值只减小反射范数。把左、右组分别在相邻空带中取一张格点镜面后，用[全偶部转移界](../mass/threshold.md#谱的下限)，所得传播长度至少 $s-O(1)$。因为 $m$ 在所取温度区间有上界，取整损失由常数吸收。空带不足固定格步时用普通 Cauchy–Schwarz。这证明 (4)，没有使用 $V_P$ 的普通方差作近临界上界。

## 块上截断核与局部消去

取非负光滑偶函数 $\rho$，紧支且 $\sum_{k\in\mathbb Z^3}\rho(x-k)=1$，例如用偶的紧支正帽除以其平移和。记 $\rho_z(x)=\rho((x-z)/r)$，$z\in r\mathbb Z^3$。写
$$
T_n(f_1,\ldots,f_n)=\operatorname{cum}(\mathcal I(f_1),\ldots,\mathcal I(f_n)).
$$

若 $f_i$ 各在 $z_i$ 附近的块内并满足 (3) 的形状界 $A_i$，则
$$
|T_n(f_1,\ldots,f_n)|
\le C_n e^{-c_n\operatorname{diam}\{z_i\}/r}
(\Xi r)^{n/2}B^{n/2-1}\prod_i A_i. \tag{5}
$$

在直径最大的轴上，排序中心后有一条间隙至少为直径除以 $n-1$。把两个半组改为独立，整个截断量变零。逐项比较矩的分拆式，每个受影响的矩由 (4) 给指数增益。为保留 $B$ 的恰当幂次，具体使用如下估计。若一个混合矩左右各有 $a,b\ge1$ 个因子，则
$$
\|P\|_2\|Q\|_2\le
\prod_{i\in P}\|\mathcal I(f_i)\|_{2a}
\prod_{i\in Q}\|\mathcal I(f_i)\|_{2b},
$$
二者合付的 $B$ 次幂为 $(a+b)/2-1$。其它块按各自大小用 Hölder，单点均值零，总代价不超过 (5) 的幂次。若中心间隙不足测试支撑宽度加固定格步，直接用 (3)。这里 $B\ge\log2$，负的固定幂差可并入常数。

锚定末槽于 $z$ 块，其余槽可换成任意固定次多项式，按上述分片求和，(5) 给绝对收敛。其余任一槽若为常向量，$T_n$ 即为零。事实上用 $\nabla[(u\cdot(x-z))\eta((x-z)/R)]$ 逼近常向量 $u$，$\eta$ 在原点附近为一且光滑紧支。两侧对这种梯度逐样本为零，XY 用逐键积分保证精确消去。差只在距离至少 $cR$ 处出现，按 (5) 求和后趋零。相同证明允许其它非锚定槽有多项式增长。额外的分片不改变紧支槽原来的读数。

## 伸缩与二点定标

置 $\delta=r/L\le1$。将末槽写成 $\rho_z(h_n)_L$ 的和，只需 $O_{h_n}(\delta^{-3})$ 个中心。在每个中心附近以 $y=(x-z)/r$ 为变量作 Taylor 展开
$$
h_i(z/L+\delta y)
=h_i(z/L)+\delta\,(\nabla h_i)(z/L)y+
O_{h_i}\big(\delta^2(1+|y|)^2\big).
$$
余项及其关于 $y$ 的一阶导数有同样界，允许升高固定多项式权。按 (5) 求和，所有这样的权都可吸收。前 $n-1$ 槽的常数项为零，若全取一次项而末槽取常数乘 $\rho_z$，则该项在关于 $z$ 的反演下为奇。两侧都反演不变，极向量或轴向量在偶数个槽上的整体符号相同，故该项为零。这样仅在 $z$ 分块的未缩放截断量有因子 $\delta^n$。求和并除以 $(\Xi L)^{n/2}$，得 (2) 的高阶结论。

二阶时继续展开到三次，余项有 $\delta^4$，一次与三次都由同一反演消去。二次项在求和与归一后形如有限项
$$
c_{\mathcal I,r}\,\delta^3\sum_{k\in\mathbb Z^3}
(\partial^\alpha h_i)(\delta k)(\partial^\gamma g_j)(\delta k),
\qquad |\alpha|+|\gamma|=2 .
$$
系数为只含块、单项式和原态的配对除以 $\Xi r$，由 (5) 一致有界。$r$ 取整数，故平移给每块同一系数。余项总代价为 $O(\delta^2)$。中点求积把上式改为相应积分也仅损失 $O(\delta^2)$。

为识别这一组积分，临时固定当前的模型、参数、聚点和 $r$，单独让 $L\to\infty$。规范侧用[低动量展开](momentum.md#实解析性与低动量展开)及 (1) 的动量界，即得极限 $\int\operatorname{curl}h\cdot\operatorname{curl}g$。XY 侧用[式 (1)](susceptibility.md#结论)，线积分等于中点纵向平均后的采样，按 $p\mapsto p/L$ 重标时 Fourier 和除 $L^3$ 后趋于 $\widehat h(p)$，在 $[-\pi L,\pi L]^3$ 上有任意多项式衰减，逐坐标差分求和即可。故同样得到此极限。这一步逐个识别系数合成的积分，前面的误差界始终一致，证明 (2) 第一行。

全部矩由截断量恢复，极限高斯矩确定分布，得 (1)。

## 用伸展尾缩短窗口

在 XY 侧令 $\mathcal B_r=\sum_{|x|_\infty\le r}\langle s_0\cdot s_x\rangle_\beta^2$，置
$$
D'=\max\left(1,\frac{r\sqrt{r\mathcal B_r}}{\Xi_\beta}\right),\qquad
B'=D'(1+\log D')^6 .
$$
在 (1)–(2) 中可以取 $B=\min(B_\beta,B')$。

对 (3) 的块测试加强形状界为再有 $r^2\|\nabla^2f\|_\infty\le A$。由[平滑缝流的伸展指数矩 (1)](../../../ising-to-o-n/work/infrared/tail.md#只控制每个变量一次差分)，有
$$
U'=\frac{\mathcal I(f)}{A r(r\mathcal B_r)^{1/4}},\qquad
\|U'\|_p\le C p^3 .
$$
逐键积分只是沿键方向对中点测试作平移平均。这里说明原证明的温度一致性。其 (3) 的泡图比较由坐标压缩与二进卷积给出，[点态归纳](../../../ising-to-o-n/work/infrared/fourth.md#另一种点态证明)中平面绝对和只付有界的 $\beta$，起步取 $K\preceq \beta_\chi I$ 和 $X_h\ge1$。块间估计用[联合谱锥](../../../ising-to-o-n/work/ward/flux/cone.md#联合谱的下界)的几何常数和条件期望收缩。[触面计数](../../../ising-to-o-n/work/infrared/count.md#结论)的镜像增边只把权乘 $\beta\le\beta_\chi$，单层指数矩也只用此上界。截断时间和自由盒取到多大可以依赖温度，各次放宽因子固定。因此上式及其 $e^{-cu^{1/3}}$ 尾界可在所取区间一致使用。

由块二阶估计与上式有 $\mathbb E|U'|^2\le C/D'$。在高度 $C'(1+\log D')^3$ 截断，仿 (3) 的证明得
$$
\mathbb E|U'|^p\le C_p (D')^{-1}(1+\log D')^{3(p-2)}.
$$
这给出用 $B'$ 的 (3)。由此到 (5) 的论证不变，Taylor 余项关于 $y$ 的二阶导数也有相应阶的多项式界。故 (2) 成立。由单调性与[严格磁幂](../../../ising-to-o-n/work/large-charge/magneticpower.md#结论)，$\mathcal B_r\le Cr^{1-2\varepsilon}$，$\varepsilon>0$ 固定。结合 $\Xi_\beta\ge r^{1-o(1)}$ 得 $B'\le r^{1-\varepsilon+o(1)}$，这证明开头的加强，任意 $0<\epsilon_0<\varepsilon/3$ 都可以。

## 较短的条件窗口

若另有[周期正弦模条件 (S)](../insertion/torus.md#一个二阶输入)，则每个块测试有 $\|\mathcal I(f)\|_p\le C_p A r$。从中点读数到线积分，沿相应坐标平均测试即可，$C^{0,\alpha}$ 控制由块的一阶界给出。若热磁二点在长度 $r$ 上可见，使 $\Xi_\beta\gtrsim r$，则 (3) 可以用 $B_\beta=1$，以后每一步不变。于是只要 $L/r\to\infty$。没有从临界磁场非高斯本身推出此周期条件或热磁二点可见性。
