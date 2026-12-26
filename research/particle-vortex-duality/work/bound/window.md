# 二倍磁质量上方任意固定相对窄窗的原格谱权

**原格定理，研究推导待复核。** 使用[单点磁端的近光锥估计](causal.md)和[交换子频谱的定量传播](../thermal/propagate.md)。本页去掉临界标准柱曲率输入，代价是保留一个未优化的磁质量幂。格点上先有估计，再让质量下降。与只知道[固定温度谱底](../mass/threshold.md)相比，这里控制谱权随温度的退化。

## 结论

三维最近邻零场 XY 全格自由态，$0<\beta<\beta_\chi$。用磁点积的轴质量 $m=m(\beta)$，单键谱的归一化为
$$
       N(n)=\int e^{-(n-1)E}\,d\nu_N(E),\qquad
       U(n)=\int e^{-nE}\,d\nu_U(E).
$$
对每个固定的 $\epsilon>0$，存在 $C_\epsilon,m_\epsilon>0$，使 $0<m\le m_\epsilon$ 时
$$
 \boxed{\qquad
     \min_{\nu=\nu_N,\nu_U}\nu([2m,(2+\epsilon)m])
                                   \ge m^{C_\epsilon}.
 \qquad}                                                            \tag{1}
$$
特别对一切整数 $n\ge1$，
$$
       m^{C_\epsilon}e^{-(2+\epsilon)mn}
            \le \min\{N(n),U(n)\}
            \le \max\{N(n),U(n)\}
            \le C e^{-2m(n-1)} .                                    \tag{2}
$$
因而若 $m\downarrow0$、$mn/\log(1/m)\to\infty$，则两轴的 $-\log N(n)/(mn)$、$-\log U(n)/(mn)$ 均趋于二。这里没有断言在 $mn$ 固定的标度极限中仍能检测到这个阈值。

## 传播几何和参数次序

只须 $0<\epsilon\le1$。以 $R=1/m$、$\ell=\log R$ 为尺度。先对法向谱取
$$
                        \lambda=\nu_N([2m,(2+\epsilon)m])^{1/2}.
$$
用[两条类时线](../thermal/propagate.md#扩维与两根轴线)的几何，取
$$
     b'=1+\epsilon/8,\qquad s_0=1+\epsilon/4,\qquad
     d'=2+3\epsilon/4 .
$$
在 $(\omega,k,z)$ 中，从 $(b'-K,\pm K,0)$ 各连直线段到 $(d',0,0)$。固定足够大的 $K$，使 $K^2+s_0^2<(K+s_0-b')^2$。由于 $d'-s_0>s_0$，平面 $\omega=s_0$ 内的盘 $k^2+z^2\le s_0^2$ 被两线段的开双锥覆盖。取 $K_0=K+10$，固定充分小的 $\sigma>0$，使两线段在 $z=0$ 内各加 $[-\sigma,\sigma]^2$ 后仍位于[频谱余量 (3)](causal.md#所需读数)的开域。常数可依赖这些固定参数。

接下来依次取三个固定大数 $D,T,P$。令
$$
            j=\lceil\ell\rceil,\qquad N_*=\lceil D\ell\rceil,\qquad
                            J=100N_* .
$$
用[近光锥读数](causal.md#所需读数)得到 $D_R,D_{R,0},H_*,v$。以下证明中所有这些量都在 $T,P$ 取定后才需要构造。空间求和在 $(vR)^{-1}\mathbb Z$ 上，不乘格距。

## 分开控制时间导数和频率导数

取实偶 Schwartz 函数 $\psi$，$0\le\psi\le1$，$\psi(0)=1$，Fourier 支撑在 $[-\sigma/4,\sigma/4]$。例如取一枚非负偶光滑紧频窗的逆变换平方再归一化。记 $\operatorname{sinc}(t)=\sin(t)/t$，在零取一，置
$$
 \begin{aligned}
   S_p(t)&=\operatorname{sinc}(\sigma t/(8p))^{2p},\\
   \eta(t)&=\psi(t) S_j(t) S_J(t),\\
   \chi(x)&=\frac{\mathbf1_{[-3T\ell,3T\ell]}*(\psi S_J)(x)}
                              {\int_{\mathbb R}\psi S_J}.
 \end{aligned}
$$
两枚乘子均为 Schwartz 函数，Fourier 支撑都在 $[-\sigma,\sigma]$ 内。这里卷积先在实线上做，再取格点值。$\chi$ 在零与一之间，$\int\eta$ 和分母均有固定正下界，只用原点的小邻域即可。$S_j$ 用于角频率尾，较高次的 $S_J$ 控制所有待用频率导数取矩后的截断误差。

具体地，取 $T$ 大于 $D$ 的固定大倍数，写 $q_T=(C_0 D/T)^J$，$C_0$ 充分大而不依赖 $D,T$。在 $0\le n\le N_*+1$ 有
$$
 \begin{aligned}
  \int (1+|t|)^n\eta(t)\,dt
                 &\le C (C T\ell)^n,\\
  \int_{|t|>T\ell} (1+|t|)^n\eta(t)\,dt
                 &\le C (C T\ell)^n q_T,\\
  \sum_x (1+|x|)^n\chi(x)&\le C R T\ell (C T\ell)^n,\\
  \sup_{|x|\le T\ell+3}|1-\chi(x)|&\le C q_T.
 \end{aligned}                                                       \tag{3}
$$
确实 $S_J(w)\le\min(1,8J/(\sigma |w|))^{2J}$。用其中 $J$ 次幂支付矩，另 $J$ 次在 $|w|>T\ell$ 上给 $q_T$。给 $\chi$ 求和时，对每个卷积平移先用 $\sum_x|\psi(x-y)|\le C R$，再积长 $6T\ell$ 的平移区间。最后一式来自积分区间之外的距离大于 $T\ell$。

## 截断波与电荷

定义光滑函数
$$
 W(\omega,k,z)=\sum_x
    \int_{\substack{|t|\le T\ell\\ |x|\le |t|+3}}
       D_R(t,x)\eta(t)\chi(x)e^{i\omega t-ikx}
                     \cos\!\left(z\sqrt{t^2-x^2}\right)\,dt .
$$
余弦用整幂级数，在 $t^2<x^2$ 也有意义。有 $W_{\omega\omega}=W_{kk}+W_{zz}$，且关于 $z$ 偶。由[整面跳跃 (2)](causal.md#所需读数)及 (3)，
$$
 W(0,0,0)=i H_*\int\eta +O(R^4 q_T)+O(R^{-\infty}).
$$
把 $\chi$ 换成一的误差只在已截断的锥内计算，每个点至多 $R^2$。故 $T$ 充分大时，按[磁端下界](causal.md#所需读数)有
$$
                              |W(0,0,0)|\ge R^{-3}.                  \tag{4}
$$

## 线段上的导数

令 $F$ 取 $W$ 及三枚一阶偏导中的任一种。对两根线段上的点和任一总阶 $n\le N_*$ 的偏导，有
$$
          |\partial^n F|\le
            R^5 (C T\ell)^{n+1}
                  \left(\lambda+R^{-P}+q_T+O(R^{-\infty})\right).   \tag{5}
$$
先把 $z$ 导数换成 $t,x$ 的幂。奇数阶给零，偶数阶用 $(x^2-t^2)^a$，绝对系数和至多 $2^a$。撤去时间截断由 (3) 给 $q_T$ 项，在 $|t|\le T\ell$ 撤去锥截断由[近光锥 (2)](causal.md#所需读数)给任意幂小量。尽管 $n$ 增长，已把所有矩的费用放在 $(C T\ell)^{n+1}$ 中。余下的完整积分只用两根线段的固定频率邻域。乘以 $t,x$ 的幂不会扩大乘子的频率支撑，故可把 $D_R$ 换成 $D_{R,0}$。其上确界结合 (3) 得 (5)。此步对空间求和使用离散测度的连续 Fourier 变换，不将其误作普通函数。

## 只有对数多个圆谐

对盘中任一点，选取覆盖它的线段。按[扩维波的坐标变换](../thermal/propagate.md#扩维与两根轴线)将线段化为时间轴一段，新坐标记作 $(\tau,X,Z)$，目标点为 $(\tau,\rho\cos\theta,\rho\sin\theta)$。此时 $[\tau-\rho,\tau+\rho]$ 在该轴段内，$\rho$ 和坐标变换范数有固定上界。写变换后的 $F$ 为 $u$，圆谐系数为 $u_l(\tau,\rho)$。

[轴向平均公式 (4)](../thermal/propagate.md#低阶圆谐由轴上的导数直接给出)将 $\rho^{-|l|}u_l$ 表为轴段上
$$
      \frac{(\partial_X\mp i\partial_Z)^{|l|}u}{2^{|l|}|l|!}
$$
的概率平均。保留阶乘，并在 (5) 中只用阶数至 $N_*$ 的导数。因此
$$
      \sum_{|l|\le N_*}|u_l|
         \le R^6(C T)^{N_*}
                            (\lambda+R^{-P}+q_T+O(R^{-\infty})).    \tag{6}
$$
确实 $\sum_{n\le N_*}(C T\ell)^n/n!$ 在 $T$ 足够大时至多为末项乘 $N_*+1$，且 $N_*!\ge(N_*/e)^{N_*}$。这里 $T$ 固定后 $(C T)^{N_*}$ 只是 $R$ 的固定幂。

为估计 $|l|>N_*$，在 $W$ 的积分内先取第 $j$ 阶角导数。按[圆上 Cauchy 估计](../thermal/propagate.md#高角频的统一尾)将余弦写成两枚指数。在实角上其模至多 $e^{C\sqrt{1+|t|}}$，因为锥截断内 $(x^2-t^2)_+\le C(1+|t|)$。复角放宽 $\zeta\le1$ 时只另付 $e^{C\zeta(1+|t|)}$。取 $\zeta=j/(j+1+|t|)$ 用 Cauchy，所得代价至多
$$
         [C(j+1+|t|)]^j e^{C\sqrt{1+T\ell}} .
$$
一阶偏导另付 $C(1+|t|)$。由 $|t|^j S_j(t)\le (8j/\sigma)^j$，空间格点数至多 $C R(1+T\ell)$，且固定 $T$ 时 $e^{C\sqrt{1+T\ell}}=R^{o(1)}$，得到
$$
           \sup_\theta|\partial_\theta^j u|\le R^5(Cj)^j,\qquad
           \sum_{|l|>N_*}|u_l|\le R^6(C/D)^j .                     \tag{7}
$$
最后的常数不依赖 $T$，允许 $R$ 的起始值依赖 $T$。这正是分开两枚正弦幂的用处。

## 取常数及回到单键

先取 $D$ 大使 (7) 至多 $R^{-10}$。再取 $T$ 大使 $R^6(C T)^{N_*}q_T\le R^{-10}$，且满足 (4)。可行是因为 $J=100N_*$ 而 $q_T=(C_0 D/T)^J$。最后取 $P$ 大使 (6) 中的 $R^{-P}$ 贡献也至多 $R^{-10}$。此后按[近光锥构造](causal.md#所需读数)取外端参数 $B$。盘内的 $W$ 与一阶导数遂都至多 $R^{C_\epsilon'}\lambda+O(R^{-10})$。

由[二维波方程的回传公式](../thermal/propagate.md#回到零频率)，$|W(0,0,0)|$ 至多为这些上界的固定倍数。结合 (4)，$\lambda^2\ge R^{-C_\epsilon}$，增大常数即可吸收固定倍数。这给出 (1) 的法向部分。对切向用[联合谱支配 (3)](../../../ising-to-o-n/work/infrared/normal.md#转移空间上的恒等式)中的能窗示性，得 $\nu_N(I)\le C\nu_U(I)$。这也可通过格点守恒式把真空上的法向键写成两枚切向键乘联合谱锥上的有界乘子看出。

由两轴的[原格谱底](../mass/threshold.md)均为 $2m$ 和谱质量一致有界得 (2) 的上界，下界只保留 (1) 的区间。在 $mn/\log(1/m)\to\infty$ 时先固定 $\epsilon$，对 (2) 取对数再令 $\epsilon\downarrow0$，得所述极限。若要在 $mn$ 有界时保留格距四次方量级的谱权，仍可使用[标准柱曲率输入下的阈值估计](../thermal/weight.md)；此处的多项式损失尚不足以给出该量级。
