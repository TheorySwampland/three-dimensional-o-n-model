# 独立紧支项之和中的高斯分量

**有限维推导，待复核。** 取实线上的紧支、偶、光滑概率密度 $b$，方差一。令 $f_n$ 为 $n$ 份独立同律之和除以 $\sqrt n$ 的密度。给定 $0<\sigma<1$，有 $c,C>0$，使充分大的 $n$ 时存在一个概率律 $\mu_n$，满足
$$
   \boxed{\quad
       f_n(x)\,dx\ \ge\ (1-Ce^{-cn})\
       \big(\mu_n *\mathcal L(\sigma G\mid |G|\le c\sqrt n)\big)(dx).
   \quad}                                                         \tag{1}
$$
$G$ 为标准正态。故可以先抽一枚成败标记，失败率指数小，成功时有一项独立的截断高斯。取固定维数下的乘积仍有此结论，截断改为立方体。截断对于紧支原律必需。

## 只在原点附近撤去一份高斯

记 $\phi(z)=\int e^{izx}b(x)dx$，$\psi(z)=\phi(z)e^{\sigma^2z^2/2}$。$\phi$ 是整函数。在零附近固定小圆盘上有解析对数，$K(\lambda)=\log\psi(-i\lambda)$ 在实轴为实函数，$K''(0)=1-\sigma^2>0$。因而对固定的充分小 $\delta>0$，当 $|u|\le2\delta$、$|\lambda|\le2\delta$ 时，
$$
    \Re\log\psi(u-i\lambda)\le K(\lambda)-c u^2,\qquad
           c\le K''(\lambda)\le C .
$$
取实偶光滑截断函数 $\zeta$，在 $[-\delta,\delta]$ 为一，支撑在 $[-2\delta,2\delta]$ 内，置
$$
     g_n(x)=\frac{\sqrt n}{2\pi}
          \int e^{-iu\sqrt n x}\zeta(u)\psi(u)^n\,du .
$$
它为实值、积分一。因 $|\phi(u)|<1$ 对所有非零实数成立且在无穷远快速下降，
$$
           \|f_n-g_n*\gamma_\sigma\|_\infty\le Ce^{-cn},             \tag{2}
$$
$\gamma_\sigma$ 为方差 $\sigma^2$ 的高斯密度。这是对 Fourier 变换在 $|u|>\delta$ 上取一次绝对积分的结果。

## 正性

令 $x=s\sqrt n$。先只取 $[-\delta,\delta]$ 中的积分，其余部分的上确界至多 $Ce^{-cn}$。$|s|\le a$ 时令 $\lambda$ 解 $K'(\lambda)=s$，$a$ 固定充分小。将积分段下移到 $u-i\lambda$，若 $\lambda<0$ 则向上移动。两条竖边上振荡因子的模为 $e^{-ns\lambda'}\le1$，且 $|\psi(\pm\delta-i\lambda')|\le e^{-c\delta^2/2}$，因为 $|\lambda'|\le|\lambda|\ll\delta$。移段后主项为
$$
   \frac{e^{-n(\lambda s-K(\lambda))}}{2\pi}
     \int_{-\delta\sqrt n}^{\delta\sqrt n}
        \exp\big(n[K(\lambda+i v/\sqrt n)-K(\lambda)
                                        -i s v/\sqrt n]\big)\,dv .
$$
积分中的模至多 $e^{-c v^2}$。在任何固定紧区间上指数为 $-K''(\lambda)v^2/2+O(|v|^3/\sqrt n)$，余项对 $s$ 一致。故整个积分有一致正下界，且为实数。由于 $0\le\lambda s-K(\lambda)\le C s^2$，选择 $a$ 足够小即有
$$
                     g_n(x)\ge c e^{-C x^2},\qquad |x|\le a\sqrt n .
                                                                    \tag{3}
$$

对于 $|s|\ge a$，取同号且固定模长的小 $\lambda$，使 $\lambda s-K(\lambda)\ge c_a>0$。同样移段得到 $|g_n(x)|\le Ce^{-c_a n}$。另将 Fourier 积分分部两次，有 $|g_n(x)|\le C/(1+x^2)$。确实在 $t=\sqrt n u$ 坐标下，乘子及前两阶导数被 $C(1+t^2)e^{-ct^2}$ 控制，因为 $(\log\psi)'(0)=0$。两界取几何插值并积分得
$$
                \int_{|x|\ge a\sqrt n}|g_n(x)|dx\le Ce^{-cn}.
$$
对任意更小的固定正 $a$ 仍成立，只改变指数常数。

## 取真子概率

取固定 $0<a'<a$，令 $q_n$ 为将 $g_n$ 限制到 $[-a'\sqrt n/2,a'\sqrt n/2]$ 的非负密度。它的质量与一相差至多 $Ce^{-c_{a'}n}$。由 (2) 及负部的积分界，
$$
                 f_n\ge q_n*\gamma_\sigma-Ce^{-c_*n},
$$
其中 $c_*>0$ 不依赖 $a'$，因为只支付 $|x|>a\sqrt n$ 时可能有的负部。在 $|x|\le a'\sqrt n$ 时，(3) 对 $[-1,1]$ 的下界给 $q_n*\gamma_\sigma\ge c\exp(-C(a')^2 n)$。把 $a'$ 取到 $C(a')^2<c_*/2$ 即可吸收减项，并将 $\gamma_\sigma$ 限制到 $[-a'\sqrt n/2,a'\sqrt n/2]$。截断后的卷积在所用区间外为零。两个因子分别归一得到 (1)。
