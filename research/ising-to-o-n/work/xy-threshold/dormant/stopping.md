# 源记录律下的温度比超鞅

沿用[边观测](observation.md)的原始通道。对三维最近邻 XY 铁磁自由极限，假设
$\beta_\chi<a_-<a<b<b+\eta<b_+<\beta_m$，并把观测停止半径与时间上界 $\epsilon$ 取充分小。令 $s\in[a,b]$ 表示原逆温度，
$d(r)=X_{2^j}(b_+)/2^{2j}$，$j=\lfloor\log_2 r\rfloor$。真空及源的记录律分别记为 $\mu,\nu$。考虑两种源。

* 零场取 $x-y$，设 $T=\log(2+|x-y|_\infty)$。
* 正场 $0<h\le1/2$ 取 $x-g$，即纵向单点磁化，设 $T=\log(2/h)$。

## 结论

给定不相交的边集 $H,I$。$H$ 为任意有限集，$I$ 中各边到源端点的距离至少为 $r$，正场下不计鬼点距离。真空条件核记为 $\mu(dI\mid H)$，全变差用事件上确界。则充分大 $r$ 有
$$
 \boxed{\quad
 \int_a^b
  \big\|\nu_{H\cup I}-\nu_H\,\mu(dI\mid H)\big\|_{\rm TV}\,ds
 \le C\left[(T d(r)^2)^{3/5}
               +\mathbf1_{\{h>0\}}\sqrt{T h^{1/30}}\right].
 \quad}                                                             \tag{1}
$$
右侧第二项只在 $I$ 含距 $x$ 超过 $h^{-1/6}$ 的边时需要。因 $j d(2^j)\to0$，即使 $r=\exp\sqrt{T}$，右端仍趋零。若 $\log r\ge cT$，第一项至多 $C_c T^{-3/5}$，在 $T$ 成等比增长的尺度上可和。允许给出整个先前观测 $H$ 后再读 $I$，下文只要求这两组边预先固定。本稿推导待复核。

## 比较的两套参数

实际观测记录用 $(\tau,\rho)$ 表示，$\rho$ 是停止半径，基准律不变。作比较时从 $s$ 升温度参数至 $t=s+\lambda$，$0<\lambda\le\eta$，同时把给定自旋的记录密度改为
$$
 B_{e,t}(\tau,\rho)=
       e^{-(t/s)\tau(1+C_e)}
       I_0\big(\sqrt{2(t/s)(1+C_e)}\,\rho\big).
$$
对每个 $t$，由指数鞅，此密度的积分仍是一。观测后的直接键是 $t(1-\tau/s)$，旁路两段是 $\sqrt t\,\rho/\sqrt s$。这正是[移温估计](harnack.md)中所需的参数形式，因 $s\ge a>0$ 可在一开始统一缩小 $\epsilon$。

给出任何有限历史 $\mathcal H$，在两套参数下都固定同一份记录。下一条边的真空条件律在 $t$ 下随机大于在 $s$ 下的条件律。事实上在有限图上给出下一条记录后，未归一密度是改图配分乘上各记录的常数补偿。取其关于 $t$ 的对数导数，除与新记录无关的项外为
$$
     -\tau/s+\sum_f (\partial_t J_f)\langle C_f\rangle .
$$
沿记录的全序，即 $\tau$ 减小、$\rho$ 增大，第一项和各非负 $\partial_tJ_f$ 均非减，所有能量期望也由 Ginibre 非负非减。故条件密度比递增，随机序成立。固定历史和新记录都只有有限个局部有界因子，取极限保留结论。

记 $U_t(\mathcal H)$ 为比较参数 $t$ 时给出 $\mathcal H$ 后的源均值，$U_s$ 为实际参数的相应量。则
$$
               Z_{\mathcal H}=\frac{U_t(\mathcal H)}{U_s(\mathcal H)}
                       \ge1
$$
在**实际的源记录律 $\nu$** 下是超鞅。若 $\mathcal H'$ 比 $\mathcal H$ 多出下一条记录，则
$$
 \begin{aligned}
  \mathbb E_\nu[Z_{\mathcal H'}\mid\mathcal H]
   &=\frac{\mathbb E_{\mu_s}[U_t(\mathcal H')\mid\mathcal H]}
            {U_s(\mathcal H)}\\
   &\le\frac{\mathbb E_{\mu_t}[U_t(\mathcal H')\mid\mathcal H]}
            {U_s(\mathcal H)}=Z_{\mathcal H}.
 \end{aligned}                                                       \tag{2}
$$
这里 $U_t(\mathcal H')$ 对新记录递增。相同计算允许下一条边依已经给出的记录选取。超鞅从给出任何记录之前开始。

## 截停与条件全变差

先令 $I$ 有限。依次读 $H$ 和 $I$，设事件 $E$ 为过程中某时 $Z>2$，包括第零步。对 $Z-1$ 用非负超鞅最大不等式，
$$
      \nu(E)\le \min(1,Z_{\varnothing}-1)\le C\log Z_{\varnothing}.
$$
零步 $U_s$ 为齐次 $G_s(x-y)$ 或 $M_s(h)$，均在 $[e^{-CT},1]$ 内，后者用[场下界](../../lee/transverse.md#结果)，前者用[点态下界](../../infrared/inverse.md#结论)。对单调有界的 $\log U_s(\varnothing)$ 作移位积分得
$$
                     \int_a^b\nu(E)\,ds\le C\lambda T.              \tag{3}
$$

构造一份律 $\widehat\nu$。其 $H$ 边缘取 $\nu_H$，此后若 $Z$ 曾经超过二，就始终用真空条件律给出后续记录，否则用 $\nu$ 的条件律。因此
$$
           \|\nu_{H\cup I}-\widehat\nu\|_{\rm TV}\le\nu(E).
$$
在 $I$ 内仍用源条件律的各步，由[单步相对变化](harnack.md#一次新记录的相对变化)，新旧源均值比 $L$ 满足
$$
          |L-1|\le C\,d(r)^3/\sqrt\lambda
$$
或在正场下距 $x$ 超过 $h^{-1/6}$ 时，由[整片边估计](observation.md#温度积分)中 $\delta=1/30$ 的逐边界有 $|L-1|\le C h^{1/30}$。这里用到 $d(r')\le C d(r)$ 对 $r'\ge r$ 成立。

应用[单步相对熵与源平均](observation.md#荷源下取平均)的 (4)、(6)、(7)，其中 (6) 的振幅界换成刚得到的界。链式法则只对尚未切换为真空律的历史计费，这些历史在 $\widehat\nu$ 下和 $\nu$ 下的限制一致。上界中的改图响应非负，所以去掉这一限制后仍可用 (7)。于是
$$
 D\big(\widehat\nu\,\big\|\,\nu_H\,\mu(dI\mid H)\big)
    \le C\left[\frac{d(r)^3}{\sqrt\lambda}
          +\mathbf1_{\{h>0\}}h^{1/30}\right]\sum_{e\in I} b(e),
$$
其中 $b(e)$ 是未观测时的源均值关于该键强度的对数导数。有限图微分再取极限给 $\int_a^b \sum_e b(e)\,ds\le CT$。故由 (3)、Pinsker 和 Cauchy–Schwarz，(1) 左侧至多
$$
    C\left[\lambda T
       +\sqrt{T\,d(r)^3/\sqrt\lambda}
       +\mathbf1_{\{h>0\}}\sqrt{T h^{1/30}}\right].
$$
取 $\lambda=T^{-2/5}d(r)^{6/5}$ 即得 (1)，充分大的 $r$ 保证 $\lambda\le\eta$。任意 $I$ 按有限子集穷竭，用全变差在递增信息上的收敛得证。截停只给出了全变差估计，不能去掉截停直接把最后的相对熵界用于 $\nu$。
