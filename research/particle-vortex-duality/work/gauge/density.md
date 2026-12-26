# 弱耦合单流谱的低能部分

**研究推导，待复核。** 令 $Y=J/c_e$，$c_e=e/(2\pi)$，$e=\exp(-\ell)/\sqrt d$。记 $\mu=\sqrt{8\kappa}$，$\tau=1+\mu$，按质量 $M$ 写[单流谱表示](../diagonal/spectrum.md#谱测度)
$$
\Sigma_Y(p)=(|p|^2I-pp^\mathsf T)
\int \frac{d\rho_\ell(M)}{M^2+|p|^2}.
$$
使用[末层展开](expansion.md)、[二阶修正](self.md)及[两条传播线的系数](dispersion.md)的共同参数和反项。每个电荷先取任意允许的热力学层族及连续聚点，然后令 $\ell\to\infty$。

## 定理

固定 $\kappa>0$。给定任意**预先选定**的有限 $R>\tau$，存在 $d_0(\kappa,R)>0$，使对所有固定 $0<d\le d_0$ 及实连续紧支 $f$，$\operatorname{supp}f\subset [0,R)$，有
$$
\boxed{\quad
\lim_{\ell\to\infty}\frac1{e^2}
   \int f(M)(M-1)^2\,d\rho_\ell(M)
=\int_{\tau}^R f(M)\,
  \frac{1+E(M)^2}{2\pi(M+1)^2}\,dM,\qquad
E(M)=\frac{M^2+1-\mu^2}{2M}.
\quad} \tag{1}
$$
特别地，若 $f$ 的支撑避开 $1$，则
$$
\boxed{\quad
\lim_{\ell\to\infty}\frac1{e^2}\int f(M)\,d\rho_\ell(M)
=\int_{\tau}^R f(M)\,
\frac{1+E(M)^2}{2\pi(M^2-1)^2}\,dM.
\quad} \tag{2}
$$
这些极限对允许的聚点一致。式 (2) 在刚越过 $\tau$ 的区间与[三流态给出的单边下界](branch.md#定理)相等。那个下界的证明只用粗面四阶主项和六阶余项，本页还用二阶修正的空间局域性。式 (1) 在质量一处把自由质量的贡献去掉，也排除了该加权极限在此点残留原子。对 $J$ 而言，原谱测度为 $c_e^2\rho_\ell$。

本页直接证明时 $R$ 在选择 $d$ 和反项之前固定。[同一反项的高度重排](restriction.md#全部有限质量区间)另外证明可在同一原族上依次用任意固定的较细末层，故 (1) 实际适用于整个半轴上的紧支测试。由此仍未判定固定 $e$ 下的谱型或实际谱底。

## 受控的矩

用[对称时间差分](dispersion.md#要计算的量)中的 $A(t)$，$t=nd$。设 $W(M)$ 为[单流的零空间动量权](branch.md#零粗格空间动量)，
$$
W(M)=\frac{|w(0)|^2}{d^2}\frac M2 L(M)^2 e^{-2dM},\qquad
\mathcal D_d(M)=2\cosh(dM)-2\cosh d.
$$
当 $t$ 足够大时，真实测度给
$$
A(t)=\int W(M)\mathcal D_d(M)^2 e^{-(t-2d)M}\,d\rho_\ell(M).
\tag{3}
$$
因在两侧作时间差，即把每个时间指数各乘一次 $\mathcal D_d(M)$。这里使用落在物理 Hilbert 空间中单流质量谱的表示，先在空间零粗动量上去掉非零倒格像，时间权只来自一个真实法向为 $e_0$ 的面窗。$W(M)>0$ 对 $M>0$ 成立。

在[比较式 (1)](dispersion.md#要计算的量)中，对 $B(t)$ 的积分作角平均，$1+q_1^2$ 改为 $(1+E_q^2)/2$，$|q|\,d|q|=E_q\omega_q\,dM/M$，$M=\Lambda_q$。得
$$
B(t)=\int W(M)\mathcal D_d(M)^2 e^{-(t-2d)M}\,d\rho_*(M),
\qquad
d\rho_*(M)=
\mathbf1_{\tau\le M\le\Lambda_K}
\frac{1+E(M)^2}{2\pi(M^2-1)^2}\,dM .
\tag{4}
$$
$\Lambda_K=\sqrt{1+K^2}+\sqrt{\mu^2+K^2}>R$。式 (4) 是两条低能线贡献的表示，$\Lambda_K$ 只作证明中的截断。

取足够大的固定 $n_0$，$b(M)=W(M)\mathcal D_d(M)^2 e^{-(n_0-2)dM}$。由 (3)–(4) 和比较式，对每个 $k\ge0$，
$$
\limsup_{\ell\to\infty}
\left|\int e^{-kdM} b(M)\left(\frac{d\rho_\ell(M)}{e^2}-d\rho_*(M)\right)\right|
\le C_{d,R} e^{-kdR}.
\tag{5}
$$
特别 $k=0$ 时得到正测度 $b\,d\rho_\ell/e^2$ 的一致总量上界。

## 由矩的指数率确定低能区

把 (5) 中两份测度按 $x=\exp(-dM)$ 推前到 $[0,1]$，取任意弱收敛子列。两极限之差记 $\sigma$，则
$$
\left|\int x^k\,d\sigma(x)\right|\le C_{d,R} a^k,\qquad a=e^{-dR}<1 .
$$
这迫使 $\sigma$ 支在 $[0,a]$。确实，$\int (z-x)^{-1}d\sigma(x)$ 在 $|z|>1$ 的幂级数延拓到 $|z|>a$，并在实轴 $z>a$ 取实值。与原 Cauchy 变换从上下半平面接续。对任意支在 $(a,\infty)$ 的实光滑紧支测试，沿 $z=x+i\varepsilon$ 的虚部积分趋零；另一方面取负虚部除 $\pi$ 是 Poisson 核逼近恒等，故该测试对 $\sigma$ 的积分为零。

可见 $M<R$ 上任一聚点皆为 $b\,d\rho_*$。在真实谱上有共同正下界 $m_0=m/d>0$，可把 $m_0$ 再与 $1/2$ 取小，$\rho_*$ 同样支在此界以上。因 $\mathcal D_d$ 在 $M=1$ 有简单零点，$(M-1)^2/b(M)$ 在 $[m_0,R]$ 可延拓成有界连续函数。除掉权得 (1)。再对支撑避开一的测试除以 $(M-1)^2$ 得 (2)。

## 阈下的速率

对每个 $0<b_0<\tau$ 与 $0<\eta<2(\tau-b_0)/\tau$，
$$
\boxed{\quad
\int_{[0,b_0]}(M-1)^2\,d\rho_\ell(M)\le C_{b_0,\eta} e^{2+\eta}.
\quad} \tag{6}
$$
这里右端是电荷的 $2+\eta$ 次幂。给定任意 $0<\zeta<\mu/(1+\mu)$，单流不变质量谱到 $1$ 的距离因而为 $O(e^{1+\zeta})$。

为得到速率，再看[二阶修正的加强](self.md#二阶余项的加强)。对 $t=nd$ 且 $t\le C_0\ell$，所用粗格直径仍小于 $\ell^2/100$，截去的空间尾及局部项的估计没有变化。因此对一切充分大的这些 $t$，有
$$
0\le A(t)/e^2\le B(t)+C_{d,R}e^{-Rt}+C_{d,R}(1+\ell)^K e^{-2\ell}.
$$
$B(t)\le C e^{-\tau t}$。取 $t$ 为 $2\ell/\tau$ 最近的 $d$ 的倍数。在 (3) 的 $[m_0,b_0]$ 上，$W(M)\mathcal D_d(M)^2$ 下界为 $c_{b_0}(M-1)^2$，保留这段非负谱并撤去时间指数，得
$$
e^{-2}\int_{[0,b_0]}(M-1)^2\,d\rho_\ell(M)
 \le C(1+\ell)^K\exp[-2(1-b_0/\tau)\ell].
$$
吸收多项式得 (6)。最后取 $b_0>1$ 足够靠近一，使 $2\zeta<2(1-b_0/\tau)$，由[无权谱集中](vector.md#命题)知此区间总质量趋于一，于是得到谱距离。未给出中心质量的精确位移。
