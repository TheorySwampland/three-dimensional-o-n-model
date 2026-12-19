# 任意多个弱耦合二端网络的平方根比较

## 结论

在[接缝问题](../seam.md)的有限图上，平面未观测点 $x_i$ 各以强度 $0\le c_i\le1/4$ 接一个共同记录 $m_{j(i)}$。每个 $x_i$ 还通过单独的有限铁磁 XY 网络 $D_i$ 接一个上半记录点 $z_{k(i)}$。网络内部允许任意分支、回路和非负边权。除了所列两个端点，这些网络没有外接边，$x_i$ 不再有其他邻接。不同网络可共用 $m$ 或 $z$ 坐标。其他区域仍允许任意有限铁磁图。假设各网络**单独**取零外场自由态时

$$
\langle s_{x_i}\cdot s_{z_{k(i)}}\rangle_{D_i}\le 1/32 .
$$

则有逐对的平方根比较

$$
\frac{\int A_z(m) A_{z'}(m)\,dm}{\int A_0(m)^2\,dm}
\le\frac{\int B_z(m) B_{z'}(m)\,dm}{\int B_0(m)^2\,dm}.\tag{1}
$$

这个形式允许二端图而非仅通路。它仍然要求网络通过单一 $z$ 端口与外部相接，且 $x_i$ 之间没有直接边。下文的正核还可与[单邻点星形](star.md)和[通路](chain.md)的正核同时使用。

## 二端权重

固定一个 $D$，写 $x,z$ 为两个端点的角。积分内部后得到 $T(x-z)$，略去常数令其角均值为一。其 Fourier 系数记为 $\kappa_n$。由[两源相对角的实根定理](../../lee/phase/angle.md)，$T(\theta)$ 是因子 $1-p+p\cos\theta$（$0\le p\le1/2$）之积经归一化后的极限。具体地，删去两个端点后，内部各点与两端的边强组成该定理的 $u,v$。两端直接相连的边再给出 $e^{J\cos\theta}$，可用 $(1+J\cos\theta/n)^n$ 逼近。

令 $a=\kappa_1$。每个因子对应支撑在 $\{-1,0,1\}$ 的对称非负对数凹系数序列。卷积保持对数凹性，可由对应双边 Toeplitz 矩阵的二阶子式非负以及乘积子式公式得到。因此
$$
0\le\kappa_n\le a^{|n|},\qquad 0\le a\le1/32.
$$
以下设 $c a>0$，退化情形由连续性或直接代入。记 $u=ca\le1/128$，$D_n=(\kappa*\kappa)_n$，$V(m)=\int e^{c\cos(x-m)}T(x)dx$，$P(m)=\int e^{2c\cos(x-m)} T(x)^2 dx$，$A=\sqrt P$，$B=V^2$。令 $z,z'$ 的中点为零，写成 $\pm\alpha$，其中 $|\alpha|\le\pi/2$，$q=\cos\alpha$。用 $B^{[\alpha]}(m)=V(m-\alpha)V(m+\alpha)$，并采用双边 Fourier 系数

$$
V_n=I_n(c)\kappa_n,\qquad P_n=I_n(2c)D_n,\qquad
\widehat B^{[\alpha]}(n)=B_n\beta_n(q).
$$

与[通路中的中央项估计](chain.md)相同，$B_n\le P_n/2$ 对 $n\ge1$ 成立。$B_0\le P_0$ 由 Cauchy 得到。

## 角度系数

如[通路的实根论证](chain.md)，$\beta_n$ 是非负整数随机变量的概率生成函数，次数与 $n$ 同奇偶。适用理由是二端权重的每个有限逼近在补偿 Laurent 次数后具有实负根。它与 $e^{c\cos m}$ 的逼近逐系数相乘仍保留实负根，先用 $p<1/2$ 逼近端点情形即可。两次反向相位平移后，每个根的贡献化为 $t^2+2rq t+r^2$，$-r$ 为该根。所得角系数非负，收敛由 $I_n(c)$ 的绝对可和上界保证。对 $n\ge1$，

$$
\beta_n'(1)
=\frac{\sum_{k\in\mathbb Z}(n-2k)^2 V_k V_{n-k}}{B_n}\le1.04n .\tag{2}
$$

事实上，$0\le k\le n$ 时的权重除以 $\binom nk\kappa_k\kappa_{n-k}$ 和与 $k$ 无关的常数后，在 $[1,e^{c^2/2}]$ 之间。此处使用 $1\le I_k(c)k!/(c/2)^k\le e^{c^2/(4(k+1))}$。由 $\kappa$ 对数凹，$\kappa_k\kappa_{n-k}$ 向中央增大，故中间段的比值至多 $e^{1/32}n$。两侧尾项用 $V_k\le e^{1/64}(u/2)^k/k!$ 和 $V_{n+j}/V_n\le(u/2)^j/(n+1)^j$。分母只用 $V_0 V_n$，故两尾总贡献至多

$$
2e^{1/64}\sum_{j\ge1}\frac{(n+2j)^2}{j!}\left(\frac{u^2}{4(n+1)}\right)^j
\le 8e^{1/64}(n+1)\sum_{j\ge1}\frac{j^2}{j!}(u^2/4)^j
<0.001n.
$$

由 Jensen 得 $1-\beta_n(q)\le1.04(1-q^n)$。当 $n=0$ 时直接用
$$
0\le B_0-\widehat B^{[\alpha]}(0)
=2\sum_{j\ge1}V_j^2(1-\cos(2j\alpha))
\le 8(1-q)\sum_{j\ge1}j^2 V_j^2\le2.1u^2(1-q).
$$

## 保持正性的辅助核

取 $C=9/8$，$r_0=1-C(B_0-\widehat B^{[\alpha]}(0))/P_0$，故
$$
1-0.001(1-q)\le r_0\le1.
$$
令 $s=q/r_0\le1$，对 $n\ge1$ 定义
$$
r_n=r_0\left(\frac35s^n+\frac25
\begin{cases}
1& n\text{ 为偶数},\\
s& n\text{ 为奇数}.
\end{cases}\right),\qquad
Q_\alpha(m)=\sum_{n\in\mathbb Z}P_n r_{|n|}e^{inm}.
$$

即 $r_n/r_0$ 是圆周上一个概率分布的 Fourier 系数。它取权 $3/5$ 的 Poisson 核和权 $2/5$ 的两点分布，后者位于 $0,\pi$ 且余弦均值为 $s$。特别地 $r_1=q$，$Q_0=P$。由此

$$
P(\phi-\theta) Q_\alpha(\phi+\theta)
$$
是半正定核。因为 $P$ 是两个上半网络沿 $x$ 合并、外部端点同取一个角时的普通铁磁配分，故每个固定平移 $\delta$ 下的 $P(\phi-\theta) P(\phi+\theta-\delta)$ 由[双角积分](twist.md)给出半正定核。现在只需取正的混合。

还得到逐阶的优良残差
$$
\begin{aligned}
\widehat Q_\alpha(0)-C\widehat B^{[\alpha]}(0)&=P_0-CB_0,\\
|\widehat Q_\alpha(n)-C\widehat B^{[\alpha]}(n)|&\le P_n-CB_n,\qquad n\ne0.\tag{3}
\end{aligned}
$$
对于正阶，写 $\lambda_n=C B_n/P_n\le9/16$。一方面，$1-s\ge0.999(1-q)$ 且 $s\ge q$，故
$$
1-r_n\ge (3/5)r_0(1-s^n)\ge0.598(1-q^n)\ge\lambda_n(1-\beta_n(q)).
$$
另一方面偶数阶有 $r_n\ge2r_0/5$，故 $1+r_n\ge\lambda_n(1+\beta_n(q))$。奇数阶用 $r_n\ge 2q/5$ 和 $\beta_n(q)\le q$ 得到相同结论。两式合并即得 (3)。

## 点态上界

要证明

$$
A(m-\alpha)A(m+\alpha)\le Q_\alpha(m).\tag{4}
$$

以下各数值均留有余量，用于说明小耦合范围。首先
$$
D_n\le a^n(n+1.002)\quad(n\ge0),\qquad
P_n\le 1.033(n+1.002)u^n/n!\quad(n\ge1).
$$
第一式用两个外尾的 $2a^2/(1-a^2)$，第二式用 Bessel 级数。于是
$$
\max P\le1.11,\qquad \frac12u^2\le P_2\le1.54u^2,\qquad
\sum_{n\ge k}n^2P_n\le6.4u^k\quad(k=2,3).
$$
最后一界由上述级数求和即得，其中 $k=2,3$ 的首项系数均小于 $6.21$，后续相邻比小于 $1/40$。$P_2$ 下界只取 $D_2\ge a^2$，上界使用 $I_2(2c)\le c^2e^{1/48}/2$。视 $A,V$ 为 $t=\cos m$ 的函数，撇号表示对 $t$ 求导。由 $P_1\ge2u$ 及 Chebyshev 多项式导数界，
$$
A'\ge\frac{2u-6.4u^2}{\sqrt{1.11}}\ge1.84u,\qquad
|V'|\le e^{1/64}u(1+u/2)e^{u/2}\le1.03u.
$$

令 $R=P-CB$，暂取
$$
Q_*(m)=C B^{[\alpha]}(m)+\tfrac12(R(m-\alpha)+R(m+\alpha)).
$$
由斜率下界，与 (4) 左侧之差满足
$$
Q_*(m)-A(m-\alpha)A(m+\alpha)
\ge2\cdot2.18 u^2 (1-q^2)\sin^2m .\tag{5}
$$
这是对两个角的 $A$ 之差平方减去 $C$ 倍 $V$ 之差平方，再除以二。

写 $d_n=\widehat Q_\alpha(n)-\widehat Q_*(n)$。有
$$
d_0=0,\qquad
d_n=P_n(r_n-\cos n\alpha)-C(\widehat B^{[\alpha]}(n)-B_n\cos n\alpha).
$$
$|d_1|\le0.006u^2(1-q^2)$，因为 $r_1=q$ 且
$$
|\widehat B^{[\alpha]}(n)-B_n\cos n\alpha-
\mathbf1_{n=2}\,2 V_1^2(1-q^2)|
\le 4(1-q^2)\sum_{j\ge1}j(n+j)V_j V_{n+j}\qquad(n=1,2).
$$
这里配对卷积中的 $k=-j,n+j$，用余弦差乘积公式。右侧求和乘 $4$，代入 $V_j\le e^{1/64}(u/2)^j/j!$，在 $n=1,2$ 时分别不超过 $0.53u^3$ 和 $0.14u^4$。又有
$$
|r_2-\cos(2\alpha)-1.4(1-q^2)|\le0.001(1-q^2).
$$
这是因为差为 $(r_0-1)(0.4-0.6q^2/r_0)$。由 $u/2\le V_1\le0.504u$，可得
$$
0.12 u^2(1-q^2)\le d_2\le1.61u^2(1-q^2).\tag{6}
$$

最后，对 $n\ge3$，$1-\cos(n\alpha)$、$1-r_n$ 和 $1-\beta_n(q)$ 都在 $[0,n^2(1-q)]$ 内，故
$$
\sum_{n\ge3}|d_n|\le1.6(1-q)\sum_{n\ge3} n^2P_n\le0.08u^2(1-q^2).
$$
把 $2d_2\cos(2m)$ 加到 (5)，所得下界除以 $2u^2(1-q^2)$ 后在 $\sin^2m=0,1$ 的两个端值都至少为 $0.12$，足以支付其余项合计的 $0.086$。这证明了 (4)，$q=1$ 时直接取等号。

## 还原各网络

先对每个二端网络同时作 (4)，在完全对齐时均是等式。再逐一把 $Q_\alpha$ 换回 $B^{[\alpha]}$。对其余正核因子组成的背景记边缘为 $\nu$，全对齐时为 $\nu_0$。如[通路还原](chain.md)，由 (3) 和双角比较，
$$
\nu(Q_\alpha-C B^{[\alpha]})\le\nu_0(P-CB),\qquad
\nu(B^{[\alpha]})\le\nu_0(B).
$$
这里 $\nu_0(B)\ge1$ 而 $\max P\le1.11<C$，故
$$
\frac{\nu(Q_\alpha)}{\nu(B^{[\alpha]})}\le\frac{\nu_0(P)}{\nu_0(B)}.
$$
以此还原所有网络即证 (1)。如果再有一条[多邻点通路](fan.md)，可先插入本页的辅助核，再按多邻点结论清除那条通路，最后逐一还原。
