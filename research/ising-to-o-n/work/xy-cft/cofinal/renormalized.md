# 圆柱传播的同一有限部

**研究推导，待复核。** 在[任意系数的中间带](resonance.md)下，给出[有序圆柱变分](ordered.md#圆柱径向隙)在 $\lambda=\lambda_A$ 不为零时所需的减项。$W(z)$ 有 $k\ge1$ 个磁点，均可先在球面上光滑涂抹，记 $S(z)=\langle\Omega,W(z)\Omega\rangle$。设 $T(z)$ 表[原传播总和 (2)](ordered.md#圆柱径向隙)形式上不扣除发散的式子，包括首末两份 $D^{-1}$。本文只使用以下两类有截断的值。

## 两种截断

* 在每次插入 $V$ 处，记其左右能量为 $x,y$，把该矩阵元乘上 $\widehat\rho(\epsilon(x-y))$。$\rho$ 为实偶光滑紧支单位质量窗，$\widehat\rho(u)=\int e^{iut}\rho(t)\,dt$。所得值为 $T^\rho_\epsilon(z)$。
* 在正欧氏实隙 $z_j>0$ 时，删去每个磁点径向时刻左右半宽 $\epsilon$ 的开区间，只在余下部分插入 $V$。所得值为 $T^{\rm gap}_\epsilon(z)$。令 $\epsilon$ 充分小使区间互不相交。

记 $q_l=3/2+2l$，
$$
   c_\epsilon(\varphi)=4\pi\lambda
                       \sum_{l\ge0}\frac{\varphi(\epsilon q_l)}{q_l} .
$$
这是在某一磁点某一侧的减项。

在 $\Re z_j>0$ 下存在局部一致的全纯极限
$$
    \boxed{\quad
          T^\circ(z)=\lim_{\epsilon\downarrow0}
             [T^\rho_\epsilon(z)-2k c_\epsilon(\widehat\rho) S(z)] .
               \quad}                                              \tag{1}
$$
它与 $\rho$ 无关，在实隙上等于
$$
           \lim_{\epsilon\downarrow0}
                 [T^{\rm gap}_\epsilon(z)
                           -2k c_\epsilon(e^{-\,\cdot})S(z)] .       \tag{2}
$$
此外 (1) 在 $z_j=i(t_j-t_{j+1})$ 的紧支光滑时间测试上也成立，即可先取实时间边值再送正则化趋零。

## 分带减项

沿用[两个新传播带的公式 (3)、(4)](ordered.md#右端的分带求和)及该文的两种收敛约定，另一种为紧支实时间测试上同时允许 $\Re z_j\in[0,1]$。后一种只用于 (1)。二进窗仍写成 $\rho_M$，同实时间的 $\rho$ 无关。为使 $1/x$ 避开真空，可在首窗的相应项内加一个在真空旁为零、所有非零能级和 $q_l$ 上为一的固定光滑因子。记
$$
      c_{\epsilon,M}(\varphi)=4\pi\lambda
                \sum_{l\ge0}\frac{\rho_M(q_l)\varphi(\epsilon q_l)}{q_l}.
$$
这些数一致有界，每一固定带送 $\epsilon$ 至零有共同极限。

对首末的两个外端分别减去 $c_{\epsilon,M}S$，$M$ 为新增带。此时 $\varphi$ 是光滑时窗的变换或 $e^{-\,\cdot}$，因为外侧是真空。由[中间带 (1)](resonance.md#结论)乘 $M^{-1}$，余式至多为 $C M^{-\gamma}$ 乘外带号的固定幂；实际用的带内窗 $\rho_M(x)\varphi(\epsilon x)M/x$ 在 $x/M$ 上有共同光滑界。所有原有隙仍按原法取得任意逆幂。

对内部一个隙，记左带为 $M$、能量 $x$，右带为 $N$、能量 $y$。$S_N$ 表未插入的原 $S$ 在这一传播上多乘 $\rho_N(D)$。对该对带减去
$$
             c_{\epsilon,M} S_N + c_{\epsilon,N} S_M .               \tag{3}
$$
这正好逐隙产生两项。两带可比时按原文保留凸组合的指数，(1) 的时窗只多两个实时间酉，(2) 只缩短积分区间。测试后有任意阶下降，(3) 的两项也一样。

取 $M>16N$。使用[传播的分差](ordered.md#右端的分带求和)，含 $e^{-zx}$ 的一项有 $M$ 的任意阶下降，(3) 的第二项也是。剩余传播的乘子为
$$
         \rho_M(x)\rho_N(y)\frac{e^{-zy}}{x-y}\,\varphi(\epsilon(x-y)).
$$
对于 (2) 这是 $e^{-(z-\epsilon)y-\epsilon x}$ 的写法。
用
$\rho_M(x)\rho_N(y)e^{-zy}\varphi(\epsilon x)/x$
代替。新式减去 (3) 的第一项，按[中间带](resonance.md#结论)有 $M^{-\gamma}$ 的增益，只多收 $N$ 和其余普通带号的固定幂。说明代换误差也可和。剥去 $e^{-zy}$ 后的乘子误差，在变量 $u=x/M,v=y/N$ 上及任一固定导数阶下至多
$$
                               C\frac{N}{M^2}.
$$
确实 $u-(N/M)v$ 留在固定正紧区间，可对 $N/M$ 取一次导数。两种 $\varphi$ 都满足 $\sup_{t\ge0}t^a|\varphi^{(a)}(t)|<\infty$。对 $v$ 展开 Fourier 级数，关于 $u$ 的任意给定有限阶范数之和也在此界内，右端相应的酉不增加范数。在左端的 $Y_j$ 与 $V$ 之间用[未扣除时由 (1) 得到的 $O(M)$ 界](resonance.md#结论)，代换误差便至多为 $C N/M$，再乘外带号和 $N$ 的固定幂。剩余 $e^{-zy}$ 给 $N$ 的任意逆幂，故可和。反向 $N>16M$ 完全同理。

以此分带，所有剩余项都有一致可和的上界，且每一组固定带的截断极限相同。两外端和 $k-1$ 个内部隙共计 $2k$ 份减项。因而得 (1)、(2)，以及 (1) 的实时间断言。
