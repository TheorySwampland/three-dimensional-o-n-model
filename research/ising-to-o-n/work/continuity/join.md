# 从局部加场到体压强的无对数估计

三维最近邻单位球面铁磁模型，固定 $2\le N<\infty$ 和 $\beta>0$。记 $X,Y$ 为两正交分量，$p(h)$ 为全格齐次 $X$ 场的单位体积压强减去 $p(0)$，所以重新记号后 $p(0)=0$。记 $m=p'_+(0)$。取零场可逼近态 $\mu$，定义见[固定温度比较](../os/vector/fixed.md)，即局部由有限零场铁磁图逼近。设它平移不变，令
$$
 D_R=\{1,\ldots,R\}^3,\qquad
 F_R=\sum_{x\in D_R}X_x,\qquad
 P_R(h)=\log\mu(e^{hF_R}),\qquad G_R=\mu(F_R^2).
$$

**结论。** 存在 $C_\beta<\infty$，使 $0<h\le1$ 时
$$
 \boxed{\qquad
 \left|p(h)-R^{-3}P_R(h)\right|
       \le C_\beta\frac{\sqrt h}R .
 \qquad}                                                               \tag{1}
$$
对趋零的场有更强的估计。对每个固定 $a>0$，
$$
 \boxed{\qquad
 \limsup_{R\to\infty}
 \left|m-\frac{P_R(a/R^2)}{a R}\right|
 \le C_\beta\sqrt{\frac ma}.
 \qquad}                                                               \tag{2}
$$
左侧还允许每个 $R$ 选不同的平移不变可逼近态。因此在每个这样的态中
$$
 \boxed{\qquad m^2\le C'_\beta\liminf_{R\to\infty}R^{-5}G_R .\qquad}       \tag{3}
$$
在 $m=0$ 时 (2) 给所有固定 $a$ 的 $P_R(a/R^2)=o(R)$，包括红外二点振幅可能为正的情况。(3) 中的 $m$ 是所有同温度平移不变 Gibbs 态可能达到的最大磁化，不限于可逼近态。

## 一次合并

设 $U,V$ 是沿一个面相邻的两个长方体，即分界面两侧各有一个长方体，长方体每条边的格点数在 $[L,2L]$。设 $H=t\mathbf1_U+s\mathbf1_V$，$0<t,s\le1$。用 $\langle\ \rangle_H$ 记从 $\mu$ 出发加入有限 $X$ 场后归一化，$m_i(H)=\langle X_i\rangle_H$，$K_{ij}=\langle Y_iY_j\rangle_H$。令 $P(t,s)$ 表示该加权的对数配分比。由[协方差支配](../ising-ii/lorentz.md#任意分量数的协方差支配)及 [XY 的同轴情形](../ising-ii/signed.md)，
$$
 ts|\partial_t\partial_s P|\le
 ts\sum_{i\in U,j\in V} K_{ij}=T(t,s).
$$
对任意有限支撑的实函数 $f$ 有
$$
 T(t,s)\le
 \beta\sum_{i\sim j}(f_i-f_j)^2+
 t\sum_{i\in U}m_i(H) f_i^2+
 s\sum_{j\in V}m_j(H)(1-f_j)^2 .                                        \tag{4}
$$
边只计一次。确实，令 $V$ 的场在 $XY$ 平面共同旋转角 $\theta$，对数配分的负二阶导数在零处为
$s\sum_V m_i-s^2\sum_{V,V}K_{ij}=T$，最后一步由全局旋转 Ward 公式 $m_i=\sum_j K_{ij}H_j$。先把各点自旋同时转过 $f_i\theta$ 再求导，扔掉被减的方差，边上 $\langle X_i X_j+Y_i Y_j\rangle_H\le1$，即得 (4)。这些式子可先在有限图使用。固定 $U,V,f$ 时局部极限足够，不要求逼近图的远处耦合有界。

令 $t\le s$，记 $w=t^{-1/2}$。若 $w\ge L$，可在有限图用常数一作共同旋转，等价地直接用 Ward 公式和 $K\ge0$，得 $T\le t\sum_U m_i\le 8 L^3 t\le8L^2\sqrt t$。若 $w<L$，取
$$
 f_i=\big(1-\operatorname{dist}_\infty(i,V)/w\big)_+.
$$
它在 $V$ 上为一，变化只在厚度至多 $\lceil w\rceil$ 的壳层，故 (4) 给
$$
 T\le C\beta L^2/w+C t L^2 w\le C_\beta L^2\sqrt t.
$$
交换 $U,V$ 得 $T\le C_\beta L^2\sqrt{\min(t,s)}$。于是
$$
 \begin{aligned}
 |P(h,h)-P(h,0)-P(0,h)|
 &\le C_\beta L^2\int_0^h\int_0^h
              \frac{\sqrt{\min(t,s)}}{ts}\,dt\,ds
 =8 C_\beta L^2\sqrt h .                                                \tag{5}
 \end{aligned}
$$
这里两个积分均在零端可积。只把右边的曲率换成与 $t,s$ 无关的容量上界会失去此性质。

## 趋零场和任意 Gibbs 态

先说明最大磁化的说法。压强存在可由有限盒平铺得到，改动边界最多付出每条边 $2\beta$ 的对数误差。对任何固定 $h$，最近邻 Gibbs 条件律给
$$
 p(h)=\lim_{L\to\infty}L^{-3}\log\nu(e^{h F_L})
$$
对任一零场 Gibbs 态 $\nu$ 都成立。若 $\nu$ 还平移不变，Jensen 给 $\nu(X_0)\le m$。反向取正场趋零，再对每个场取足够大的自由盒，使单位体积对数配分差除以场强与 $p(h)/h$ 相差趋零。由凸性，盒内的平均磁化至少为该比值。对这些盒的观察点取均匀平均，任一聚点均为平移不变零场 Gibbs 态，故磁化恰为 $m$。整体旋转给任意方向的同一结论。

固定 $b>m$。当场的上界趋零时，在任意最短边长趋于无穷的长方体内，$m_i(H)$ 的平均上极限至多 $m$，一致于背景 Gibbs 态和场的分布。否则取反例列，按相应长方体平均观察点。场一致消失且观察窗的平移边界可忽略，任一子列极限又是平移不变零场 Gibbs 态，与上界矛盾。特别是该平均最终至多 $b$。

在 (5) 中取 $h=a/R^2$，$L\ge R$。把过渡宽度改取 $w=(bt)^{-1/2}$，仍先假设 $t\le s$。若 $w\ge L$，整块平均界给 $T\le8btL^3$。若 $w<L$，在 $U$ 中 $f$ 可能非零的地方用邻近分隔面的厚度 $\lceil w\rceil$ 的完整长方体覆盖，此厚度至少 $R/\sqrt{ba}$。因 $m_i(H)\ge0$，可使用整条带平均界，故 $T\le C\beta L^2/w+CbtL^2w$。于是充分大的 $R$ 上，
$$
 |P(h,h)-P(h,0)-P(0,h)|\le C_\beta L^2\sqrt{b h}.                        \tag{6}
$$
常数不依赖 $a,b$，开始适用的 $R$ 可依赖它们。

## 逐层合并

从边长 $L$ 的八个立方体开始沿三轴依次两两合并，每步满足上述形状条件。由平移不变性和 (5)，
$$
 \left|\frac{P_{2L}(h)}{(2L)^3}-\frac{P_L(h)}{L^3}\right|
 \le C_\beta\frac{\sqrt h}{L}.
$$
取 $L=2^jR$ 求和至无穷得 (1)。以 (6) 代替 (5)，先固定 $R$ 求和再除以 $h$，得
$$
 \left|\frac{p(a/R^2)}{a/R^2}-\frac{P_R(a/R^2)}{aR}\right|
 \le C_\beta\sqrt{b/a}.
$$
令 $R\to\infty$ 后令 $b\downarrow m$，得 (2)。

最后，由[半圆上界](../ising-ii/semicircle.md#逐点停止给出任意向量扰动)，$P_R(h)\le h^2G_R/2$。若 $m>0$，在 (2) 中取 $a=4(1+C_\beta)^2/m$，有
$$
 m/2\le\liminf_R \frac{P_R(a/R^2)}{aR}
 \le \frac a2\liminf_R\frac{G_R}{R^5}.
$$
这给出 (3)。证明不要求正场场强改变时磁化逐点递增。

## 在临界选态上的后果

对于[高温侧端点](../os/vector/fixed.md#从高温侧直接选取临界纯态)，其零场内部不变态 $\mu$ 是平移遍历的。由[全尺度红外涨落](ergodic.md)，有
$$
 \lim_{R\to\infty} R^{-5}G_R
 = A_{11}\int_{[0,1]^3}\int_{[0,1]^3}
                  \frac{dx\,dy}{4\pi |x-y|}.
$$
盒指示函数可用光滑函数逼近，误差由该文格林核方差界一致控制。由内部对称性 $A=A_{11}I$。所以有以下二分。

* 若任何一个这样的端点态有 $A=0$，则所有平移不变 Gibbs 态的单点磁化都为零。这也适用于它们的遍历分量。于是[两窗判据](window.md#独立旋转)给每个平移不变可逼近态的纯性。[周期磁化率](../os/vector/fixed.md#固定端点温度)及[非零重构](endpoint.md#方差单位和场)适用于固定端点的一切偶周期盒聚点，也适用于[普通自由盒的移点聚点](../os/vector/root.md)中平移不变的那些态。这还没有识别不同聚点。
* 若存在平移不变的正磁化 Gibbs 态，则每一个高温侧端点态都有一致正的 $A_{11}$，以 $R^{-5/2}$ 为单位沿���序列给出非退化高斯自由场。因而在任何一个高温侧端点态中得到非高斯子列就足以排除这种共存。

反向没有证明 $A_{11}>0$ 必伴随正磁化。另见[固定边界比较](../os/vector/shell.md)，它允许未作平移不变假设的局部极限。
