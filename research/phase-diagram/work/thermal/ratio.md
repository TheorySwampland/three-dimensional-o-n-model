# 实际变温时各阶球谐的共同项

三维最近邻单位球面，$2\le N<\infty$。固定有序集内任意紧区间 $J$，使用[三阶相消后的体积估计](third.md)。本页为研究推导，待复核。

令 $s_0$ 为单点自旋，$T$ 为场轴，$X$ 为一根横轴。对整数 $l\ge1$ 置
$$
    A_l(\beta,h)=\langle\Re(T_0+\mathrm i X_0)^l\rangle_{\beta,h},
    \qquad q_l=\frac{l(l+N-2)}{N-1},\qquad M=A_1.
$$
$h=0$ 用沿 $T$ 的零场纯态，故 $M(\beta,0)=m_*(\beta)$。在 $h\ge0$ 充分小时，**不随场恶化的温度 Lipschitz 界**为
$$
 \boxed{\qquad
  \left|\frac{A_l(\beta',h)}{M(\beta',h)^{q_l}}
       -\frac{A_l(\beta,h)}{M(\beta,h)^{q_l}}\right|
                       \le C_{J,l,N}|\beta'-\beta|.
        \qquad}                                                      \tag{1}
$$
特别 $a=\nu_{\beta,0}(T_0^2-X_0^2)$，则 $a/m^{2N/(N-1)}$ 以及 $m/a^{(N-1)/(2N)}$ 在 $J$ 上 Lipschitz。也可把 $a$ 换成最近邻球谐 $b=\nu_{\beta,0}(T_0T_{e_1}-X_0 X_{e_1})$，见下文。这里没有用磁化在 $\beta$ 上是否逐点可微。

## 单点证明

在[三阶相消](third.md)的二次幂周期图上先用有限图期望。把 $\Re(T+\mathrm iX)^l$ 在固定 $T$ 的正交子群上平均，得归一化带状球谐 $F_l$。它在北极取一，期望仍为 $A_l$。令 $v$ 为单位方向，磁化轴转成 $v$ 时 $F_l$ 的期望为 $A_l F_l(v)$。这也可直接在固定 $v\cdot s_0$ 后将其余角平均，保留该阶一维的轴对称调和多项式。球面 Laplace 本征值是 $-l(l+N-2)$，故
$$
          \mu D_aD_b F_l=-q_l A_l\,\delta_{ab}.
$$
奇数次的横向转动导数均值为零，由全部横轴同时反射即可。于是
$$
                     F_l-\frac{q_l A_l}{M}T
$$
满足[三阶相消 (1)](third.md#结论)的全部条件。此处 $n=1$，$M$ 在所用大图小场上有正下界。该读数的全图总和与全部格边点积和的方差均至多为常数乘体积，后者由[不变量方差](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/invariant.md)。协方差 Cauchy 给
$$
       |\partial_\beta A_l-q_l(A_l/M)\partial_\beta M|\le C_{J,l,N}.
$$
即先对两份期望分别求导再取线性组合。除以 $M^{q_l}$ 后所得正是商的导数上界。沿 $J$ 积分，先固定场送体积趋于无穷，再送场趋零即证 (1)。

## 固定多点的推广

设 $P$ 为任意固定有限窗内的自旋多项式。给单位方向 $v$，用 $A_P(v)$ 表示把有限图磁化轴转到 $v$ 后的均值。若 $P$ 关于固定 $T$ 的子群不变，且 $A_P(v)=A_P(e_T)F_l(v)$，则上述结论仍成立。该条件只须在所用有限图各自成立。例如在 $l=2$ 时取任意固定位移 $d$，
$$
           P=T_0 T_d-\frac1{N-1}\sum_{i=1}^{N-1}X_0^i X_d^i
$$
即满足此条件，$X^i$ 为横轴，故均值为相应的纵横差。二阶矩张量在转向后为恒等阵加 $vv^{\mathsf T}$ 的线性组合，收缩即得所需的角依赖。

为说明固定窗时的方差界，令
$$
      U=\sum_x(P-q_l A_P(e_T) T/M)\circ\tau_x .
$$
[完整旋转估计 (2)](third.md#只用完整旋转源的一次估计)在 $j=0$、$n=1$ 仍给
$$
                 \|[U]\|_2\le C_P(\sqrt V+\mathcal B_4(\mathcal R U)).
$$
确实其[条件量的估计](third.md#条件量的大小)对固定窗已由[两阶旋转 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md#一完整读数到条件导数)给出。对边长 $r$ 的块，$\sum_{i\in B}\mathcal R_i U$ 与 $B$ 内各个读数的共同旋转导数之和只差边界上的固定宽度项，若仅取其绝对值会多出对数。实际可在[移到代表点后的分部](third.md#先移到代表点再分部)中，直接把每个 $P\circ\tau_x$ 的所有 $\mathcal R_i$ 项改在同一个代表 $u_x$ 上测试。所需的 $u_i-u_x$ 沿固定长度的格路取差，读数导数有界、路径重叠有界，按[相邻代表的电阻估计 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/weighted.md#一到达壳或付出点质量)总费用至多 $C_P\sqrt V\|\mathcal L\psi\|_2$。于是 $\mathcal B_4$ 内可换成原读数共同旋转导数的逐点表。这些导数逐个均值为零，并且再转动一次、两次的均值也为零。由[二阶相消的对数界](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md)其 $r$ 块和四阶范数至多 $C_P r^{3/2}\sqrt{\log(2+r)}$。故
$$
       \mathcal B_4\le C_P\sqrt V\left(
               \sum_{r\text{ 二次幂}} r^{-1/2}\sqrt{\log(2+r)}
                    + L^{-1/2}\sqrt{\log(2+L)}
                          \right)\le C_P'\sqrt V .
$$
顶层用 $h\ge L^{-2}$。这给固定多点所需的界。常数允许依赖窗口大小。

## 终止率的实际变温

原单元[弱场开链终止率](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/confinement.md)为 $\alpha=m/(6\beta b)$。由 (1) 的最近邻推广，
$$
       \alpha\,m^{(N+1)/(N-1)}=\frac{m^{2N/(N-1)}}{6\beta b}
$$
在 $J$ 上 Lipschitz 且离开零。这里 $b\ge a\ge m^4$ 可用[严格质量](../../../ising-to-o-n/work/phase-diagram/strict.md)。因此在这个区间内，
$$
    \left|\log\frac{\alpha_{\beta'}}{\alpha_\beta}
        +\frac{N+1}{N-1}\log\frac{m_{\beta'}}{m_\beta}\right|
                                  \le C_J|\beta'-\beta|.            \tag{2}
$$
在磁化温度变化比线性大的尺度，所有固定窗的归一化球谐和终止率只剩同一个变化量。对 $m$ 趋零时这个量的符号及 $C_J$ 是否可积，本页仍没有上界。
