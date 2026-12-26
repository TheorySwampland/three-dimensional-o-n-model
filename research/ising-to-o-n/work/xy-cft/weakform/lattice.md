# 正振子在磁点上的谱格和一个正和式

**研究推导，待复核。** 在[复时间带](strip.md)的三维零场自由 XY、$\beta_\chi$ 和 W 下，沿用 $K=\mathsf M^2/4+R^2$、$d=\Delta-1/2$。令 $\nu$ 为磁点 $\gamma$ 在 $K$ 上的谱测度，除以 $c=\langle\gamma,e^{-\mathsf M^2/4}\gamma\rangle$，即
$$
         A(z)=\int_0^\infty e^{-z\lambda}\,d\nu(\lambda),
             \qquad G(z)=(\sinh z)^d A(z)\quad(\Re z>0).
$$
该测度可在每个有界谱段上以 $\gamma$ 的投影定义。由 $A(x)\sim x^{-d}$ 当 $x\downarrow0$，有 $\nu([0,T])\lesssim 1+T^d$。

## 结论

设
$$
       a_\lambda=\tfrac{\lambda-d}2,\qquad
       W_d(\lambda)=
          \sin^2(\pi a_\lambda)
                         \frac{\Gamma(a_\lambda)}
                              {\Gamma(1+(\lambda+d)/2)} ,
$$
在 $\lambda=d$ 取连续值零。有绝对收敛的等式
$$
 \boxed{\qquad
       \int_{[0,d)} |W_d(\lambda)|\,d\nu(\lambda)
             =\int_{(d,\infty)} W_d(\lambda)\,d\nu(\lambda).
       \qquad}                                                       \tag{1}
$$
左侧权重在 $[0,d)$ 严格为正，右侧在 $d$ 以上除 $d+2n$（$n=1,2,\ldots$）外严格为正。在 $\lambda\to\infty$ 处权重相当于 $\lambda^{-1-d}\sin^2(\pi a_\lambda)$。

因此以下条件等价。

* $\nu([0,d))=0$。
* 在 $d$ 以上，$\nu$ 只支在 $d+2n$。
* $G\equiv1$。此时磁点的测度恰为
$$
      \nu=2^d\sum_{n=0}^{\infty}
         \frac{\Gamma(d+n)}{\Gamma(d)\,n!}\,\delta_{d+2n}.
                                                                    \tag{2}
$$
* $G''(0)=0$。

任一条件都给全阶磁矩共形。这提供了[低谱判据](../copy/oscillator.md#结论)的另一证明，不经过该文的高斯误差数值估计，允许 $0<d<1$。只限制磁点看到的谱，不断言整个振子的谱是离散的。没有由 W 证明以上任一条件。

## 用一个时间区间

由[时间带中的实边相位](strip.md#结论)，在 $0<t<\pi$，
$$
        \lim_{\epsilon\downarrow0}
        \Im\big(e^{-i\pi d/2} A(\epsilon-it)\big)=0.
$$
乘以 $(\sin t)^d$ 积分。带内的有界性及 $|\sinh(\epsilon-it)|\ge\sin t$ 允许支配收敛。先固定 $\epsilon>0$，交换谱积分和时间积分。用
$$
  \int_0^\pi(\sin t)^d e^{i\lambda t}\,dt
       =\frac{\pi\,e^{i\pi\lambda/2}\Gamma(1+d)}
        {2^d\,\Gamma(1+(d+\lambda)/2)\Gamma(1+(d-\lambda)/2)} .      \tag{3}
$$
确实取 $s=t-\pi/2,\ x=\tan s$，撤去相位后被积式为 $(1+ix)^{-1-(d-\lambda)/2}(1-ix)^{-1-(d+\lambda)/2}\,dx$。在 $|\lambda|<1+d$ 时用两份 Gamma 密度的 Fourier 变换及 Plancherel，再由整函数延拓得到 (3)。

除掉相位 $e^{i\pi d/2}$ 后取虚部，反射公式给出
$$
        \int_0^\pi(\sin t)^d\sin(\lambda t-\pi d/2)\,dt
                   =\frac{\Gamma(1+d)}{2^d}W_d(\lambda).
$$
尾部的 Gamma 商为 $O(\lambda^{-1-d})$，由 $\nu$ 的增长界在二进段上求和可积。故撤掉 $e^{-\epsilon\lambda}$ 后得到 $\int W_d\,d\nu=0$。由 Gamma 函数在 $(-1,0)$ 和 $(0,\infty)$ 上的符号，即得 (1)。

## 只要低谱或格外谱一边消失

由 (1)，这两种消失等价，任一种都给 $\nu$ 支在 $d+2\mathbb N_0$。因此 $A(z+i\pi)=e^{-i\pi d}A(z)$ 在右半平面成立。$\log\sinh z$ 的同一次增量为 $i\pi$，故 $G(z+i\pi)=G(z)$。由[偶解析延拓](strip.md#结论)，将整个 $|\Im z|<\pi$ 的带及其各个 $i\pi$ 平移粘合，得到周期整函数。对 $\Re z=x\ge1$，
$$
             |G(z)|\le C e^{dx} A(x)\le C e^d A(1)
$$
由谱下界得到。左半面用偶性，其余用周期性。因此 $G$ 为常数，$G(0)=1$。展开 $(\sinh z)^{-d}=2^d e^{-dz}(1-e^{-2z})^{-d}$ 并用 Laplace 唯一性得 (2)。反之 (2) 当然给所述谱支撑。

最后若 $G''(0)=0$，由[曲率积分](strip.md#原点二阶系数)知外楔交对一次的半径平方差为零。按[同阈值谱序](../atlas/causal.md#三种半径)，对每个一次半径二阶矩有限的 $f$，每层尾概率之差都非负，积分为零遂逐阈值为零，先取共同连续点再用右连续性。记一次嵌入为 $J$，一次半径乘 $r$。已有
$$
           J\mathbf1_{r\le a}f=\mathbf1_{R\le a}J\mathbf1_{r\le a}f .
$$
对支在 $r>a$ 的 $f$ 同样的尾概率相等给 $\mathbf1_{R\le a}Jf=0$，按稠密性延至整个一次空间。因此 $J$ 交织半径的全部谱投影。质量也原已交织，故 $K$ 在该子空间就是一次正振子。对[一次高斯](../copy/oscillator.md#高斯向量和半径误差)，
$$
             e^{-tK}\gamma=(\cosh t)^{-d}Jg_{\tanh t}.
$$
右侧在 $t>0$ 直接按 $H g_s=-g'_s,\ r^2g_s=s^2g'_s+ds g_s$ 微分满足热方程，在 $t\downarrow0$ 以 $K$ 的形式域对偶趋于 $\gamma$。最后一条因 $g_s\to\gamma$ 在质量形式域对偶且 $H\le K$，可在有界 $K$ 谱带内解方程再去掉谱截断。与 $\gamma$ 配对得 $G(t)=1$。这补上全部等价。共形推论见[曲率积分](strip.md#原点二阶系数)。
