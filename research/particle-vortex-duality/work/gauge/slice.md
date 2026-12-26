# 一张时间切片上的磁通与线性质量

**研究推导，待复核。** 仅用[场界与守恒](source.md)及[共同反项下的结论 (1)–(2)](family.md#共同结论)。记 $d=\delta_0$、$\mu=m/d$、$c_e=e/(2\pi)$。本页的 $J$ 为单位磁通流，时间为坐标 2，法向分量在时间反射下为偶。

## 切片的构造

取实空间窗 $\psi\in H^1(\mathbb R^2)$。令 $\eta_s$ 是支在 $[-s,s]$、非负、积分一的光滑近似单位，设

$$
j_\psi(t)=\lim_{s\downarrow0}J\big(\psi(x_0,x_1)\eta_s(x_2-t)e_2\big).
$$

极限在所有有限 $L^r(\mathbb P)$ 内存在，与近似单位无关，而且

$$
\begin{aligned}
\|j_\psi(t)-j_\psi(u)\|_2^2
&\le c_e^2 |t-u|\|\nabla\psi\|_2^2,\\
\|j_\psi(t)\|_2^2
&\le \tfrac12 c_e^2\int_{\mathbb R^2}|p|\,|\widehat\psi(p)|^2\,\frac{d^2p}{(2\pi)^2}.
\end{aligned} \tag{1}
$$

这里 Fourier 变换取 $e^{-ipx}$，不含归一因子。两式都可将左端的 $L^2$ 改为 $L^r$，右端加因子 $C r$，$r\ge1$。

**证明。** 对法向源 $e_2\psi(x_0,x_1)\eta(x_2)$，横向投影后的平方范数为

$$
\int\frac{|p|^2}{|p|^2+\omega^2}
|\widehat\psi(p)|^2|\widehat\eta(\omega)|^2\,
\frac{d^2p\,d\omega}{(2\pi)^3}.
$$

$\widehat\eta_s$ 模至多一且趋于一，$\omega$ 积分产生 $|p|/2$。由支配收敛与[源界 (2)](source.md#极限和全阶界)得第二式及存在性，亦可将定义延至所有 $H^{1/2}$ 窗。两时刻差在极限中的 $\omega$ 积分产生 $|p|(1-e^{-|p||t-u|})\le |p|^2|t-u|$，得第一式。等价地，$t>u$ 时守恒给出

$$
j_\psi(t)-j_\psi(u)
=J\big(\mathbf1_{(u,t)}(x_2)(\partial_0\psi,\partial_1\psi,0)\big).
$$

用光滑逼近区间指标，在两端分别取切片即可。特别地，$j_\psi$ 是时间连续的随机变量族，且 $J(\psi\phi e_2)=\int\phi(t)j_\psi(t)\,dt$ 对紧支有界时间窗成立，积分在 $L^r$ 中取。式 (1) 和高阶矩的 Kolmogorov 连续性判据给任意局部 Hölder 指数 $<1/2$ 的连续版本，此处 $\psi\in H^1$ 固定。上述构造依赖法向投影，未给切向电流分量的同样时间零限制。

## 谱与质量

写 $C_\psi(t)=\mathbb E[j_\psi(0)j_\psi(t)]$。存在有限正测度 $\rho_\psi$ 使得

$$
\boxed{\quad C_\psi(t)=\int_{[\mu,\infty)} e^{-\lambda |t|}\,d\rho_\psi(\lambda),
\qquad
\int\lambda\,d\rho_\psi(\lambda)\le\tfrac12 c_e^2\|\nabla\psi\|_2^2 .
\quad} \tag{2}
$$

**证明。** 在正时间字符和的反射半内积中除去零空间并完备化。时间平移 $T_t$ 在此空间对称，因反射把平移变为反向平移。真空向量固定，[中心化隙估计](family.md#共同结论)使其在正交补上有算子范数至多 $e^{-\mu t}$。这同时保证零空间不变。由源连续性在稠密集上得强连续性，且 $T_t=T_{t/2}^2\ge0$。故 $T_t=e^{-tH}$，$H$ 在真空正交补上至少为 $\mu$。

正时间多项式用字符差商实现，$j_\psi(0)$ 先在严格正时间逼近。普通 $L^2$ 收敛蕴含反射范数收敛，因反射保持普通概率律。法向反射偶，$j_\psi(0)$ 中心化，故其反射范数平方等于普通二阶矩，谱定理给第一式。由

$$
2\int(1-e^{-\lambda t})\,d\rho_\psi(\lambda)
=2(C_\psi(0)-C_\psi(t))
=\|j_\psi(t)-j_\psi(0)\|_2^2
$$

除以 $2t$ 送 $t\downarrow0$，单调收敛和 (1) 给第二式。

取[共同的帐篷窗](family.md#共同结论) $\psi=\tau(x_0/d)\tau(x_1/d)$。有 $\|\psi\|_2^2=4d^2/9$、$\|\nabla\psi\|_2^2=8/3$。因 $J(h_*)=d^{-3/2}\int_0^d j_\psi(t)\,dt$，Cauchy–Schwarz 给

$$
C_\psi(0)\ge d\,\mathbb E J(h_*)^2\ge c_e^2 c_1 d.
$$

以 $M_\psi=\inf\operatorname{supp}\rho_\psi$ 记这个窗的最慢谱率，$M_J$ 为全部单流正时间测试态的谱支撑下端之下确界。切片是这类向量的极限。由 (2) 和 Jensen 不等式，

$$
\begin{aligned}
\mu\le M_J\le M_\psi
&=-\lim_{t\to\infty}t^{-1}\log C_\psi(t)
\le \frac{4}{3 c_1 d},\\
c_e^2 c_1 d\,\exp\left(-\frac{4|t|}{3c_1d}\right)
&\le C_\psi(t)\le C_\psi(0)e^{-\mu|t|}.
\end{aligned} \tag{3}
$$

对数极限来自任意 $[M_\psi,M_\psi+\varepsilon)$ 都有正谱质量。此下界在任意两个分离时间窗上给**同一个**非零二点见证，取非负非零的时间测试即可。欲取光滑空间窗，可固定一个充分接近帐篷窗的光滑紧支 $H^1$ 逼近，保留 $C_\psi(0)$ 下界的一半并相应调整常数。该结论证明一个线性流态非零。它给全理论谱隙的上界，未断言单流达到全理论谱底，也未断言谱底为原子。

## 固定有限套分离四点测试

这里把[同一个四阶累积量下界](family.md#共同结论)传给严格分离时间层，保留一套可在不同聚点上共同检验的测试。令

$$
K(t_1,t_2,t_3,t_4)=\operatorname{cum}(j_\psi(t_1),j_\psi(t_2),j_\psi(t_3),j_\psi(t_4)).
$$

四阶累积量取四点减去三种二点乘积。由 (1)、Hölder 和四线性，全部聚点的 $K$ 在 $[0,d]^4$ 上有公共界及公共 $1/2$ 阶 Hölder 常数。由时间积分恒等式，

$$
d^{-4}\int_{[0,d]^4} K(t)\,d^4t
=d^2\operatorname{cum}_4 J(h_*)\ge d^2 c_e^4 k=:b>0.
$$

将区间等分为 $L$ 份，取中点网格。对某个足够大且与聚点无关的 $L$，中点平均与积分平均相差至多 $b/4$。有重复时间指标的网格点比例不超过 $6/L$，按公共界可再使其贡献至多 $b/4$。因而对每个聚点，至少有一组严格递增的四个中点使 $K\ge b/2$。这里用了累积量的置换对称。

用每个中点附近半宽小于 $d/(4L)$ 的光滑非负时间近似单位，再用同一个光滑紧支空间窗逼近 $\psi$。由 (1) 的 $L^4$ 版本，所有网格读数的变化可一致小于 $b/4$。这就给出固定 $L$ 个法向光滑源，其中某四个按时间严格分离，正截断四点至少为 $b/4$。成功的四元组可依赖聚点。该证据排除纯接触四点，未识别带磁荷的粒子态。
