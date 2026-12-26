# 全报告下的点预测和后验算子有任意固定阶矩

**研究推导，待复核。** 在[两次读数](localmean.md)的条件下，三维共形 XY 候选场，$1<q=2\Delta<3/2$，$\beta=3-q$。取任意有限 $p$ 及 $0<\eta<3/4-\Delta$。则该文的[点值界 (1)](localmean.md#两次读数把全后验的局部能量提到四阶)仍成立，其中四阶可换成 $p$ 阶，
$$
          \boxed{\quad
    \|m(x)\|_p\le C_{p,\eta},\qquad
             \|m(x)-m(x')\|_p\le C_{p,\eta}|x-x'|^\eta .
           \quad}                                                  \tag{1}
$$
这是单位精度的白噪声报告及其任意降级。因而还可由 Kolmogorov 连续性取任意稍低指数的局部 Hölder 版本。下文的关键是提高预测增量的矩时只对条件似然的**坏集**使用上一级已经取得的矩。

## 一次增读的坏集

设 (1) 的点值界已知至 $p\ge4$，只需二幂。沿用[全部外部都可以保留](localmean.md#全部外部都可以保留)，$W$ 为 $B_r(x)$ 外的有噪报告，精度一，$0<r\le1$。在球内取任意有限个正交归一的信号坐标 $X$，作 $Y_t=tX+B_t$，$B_t$ 独立于场及 $W$。记 $\mathcal H_t=\sigma(W,Y_s:0\le s\le t)$，$M_t=\mathbb E[X\mid\mathcal H_t]$。对任意固定 $T\ge1$，有
$$
          \sup_{0\le t\le T}
                   \big\|\ |M_t|\ \big\|_p
                  \le C_p T^{\Delta/\beta} r^{3/2}.                \tag{2}
$$
因为精度 $T$ 的整张白噪声表可以模拟所给资料。按尺度 $T^{-1/\beta}$ 换单位后，逐点的已知 $p$ 阶界只乘 $T^{\Delta/\beta}$。对信号坐标用 Bessel 及空间积分，随后降级。布朗路径在给定终点后无额外信息。

以 $f_t$ 为给定 $W$ 后 $Y_t/\sqrt t$ 对标准高斯的密度，$D_t(W)$ 为该密度的熵，$A_t=\int_0^t |M_s|^2ds$。在真实律下，
$$
 \begin{aligned}
      \log f_t(Y_t/\sqrt t)
           &=\int_0^t M_s\cdot d\widetilde B_s+\tfrac12 A_t,\\
       D_t(W)&=\tfrac12\mathbb E[A_t\mid W] ,
 \end{aligned}                                                      \tag{3}
$$
其中 $\widetilde B_t=Y_t-\int_0^t M_sds$ 是 $\mathcal H_t$ 下的创新布朗运动。第一式由对条件平均
$\mathbb E[\exp(y\cdot X-t|X|^2/2)\mid W]$
的对数在 $y=Y_t$ 处用 Itô 公式得到，第二式再取条件期望。由 (2)，
$$
       \|D_t(W)\|_{p/2}+\|A_t\|_{p/2}
                           \le C_p T^{3/\beta} r^3,\qquad t\le T .
$$
鞅部分的 $p$ 阶矩由二次变差 $A_t$ 的 $p/2$ 阶矩控制。因此
$$
 \boxed{\qquad
    \Pr\left\{f_t(Y_t/\sqrt t)\notin[1/2,2]\right\}
                       \le C_{p,T}r^{3p/2} .
      \qquad}                                                      \tag{4}
$$
这里只在固定阈值上对 $A_t$ 用 $p/2$ 阶，对鞅部分用 $p$ 阶。没有对任意给定的外部数据断言同样界。

## 二阶到两倍指数

对 $|F|\le1$，记
$$
              g_t=\mathbb E[F\mid\mathcal H_t]-\mathbb E[F\mid W] .
$$
取 $a=2p-1$、$T=2a$，令 $u$ 是 $g_a$ 作为 $Y_a/\sqrt a$ 的函数，$\rho=1/\sqrt a$。在 $W$ 给定时，
$$
             f_1=P_\rho f_a,\qquad
                    g_1=P_\rho(f_a u)/f_1 .
$$
和[两次读数的四阶证明](localmean.md#小的条件熵和两次噪声)一致，先删去 $f_1<1/2$，再从分子中删去 $f_a>2$ 部分。因为增量有界，积分 $W$ 后这两份对 $2p$ 阶矩的费用均至多 $C_p r^{3p/2}$，由 (4) 即知。对剩余项，在 $f_1\ge1/2$ 时用
$$
   \int |P_\rho(f_a u\mathbf1_{f_a\le2})|^{2p}d\gamma
       \le\left(\int f_a^2 |u|^2\mathbf1_{f_a\le2}\,d\gamma\right)^p
       \le C_p D_{2a}(W)^{p/2}.
$$
第一个不等式是高斯二阶到 $2p$ 阶收缩，也可由[乘积公式 (7)](../exit/path.md#恢复乘积)取 $2p$ 个变量直接得到。第二个不等式只用[两次独立噪声的二阶结论 (2)](localmean.md#小的条件熵和两次噪声)。对 $W$ 积分，(3) 给
$$
           \boxed{\qquad \|g_1\|_{2p}\le C_p r^{3/4}.\qquad}        \tag{5}
$$
固定 $p$ 时费用与球内正交坐标数无关。故可让内表递增到全部内报告，再把 $F$ 换为统一次高斯测试，费用仍只多 $C_p\sqrt{\log(2/r)}$。

## 消矩和归纳

对宽 $\ell$ 的[归一消矩磁窗](localmean.md#一枚消矩磁窗) $F_{\ell,x}$，外部投影在二阶中是 $O_\psi((\ell/r)^{\Delta+k})$，在 $4p$ 阶中有一致的固定矩界。故在 $2p$ 阶有 $(\ell/r)^{(\Delta+k)/(2p-1)}$ 的幂。先取 $\alpha<1$ 使 $3\alpha/4>\Delta+\eta$，再取 $k$ 充分大，使 $(1-\alpha)(\Delta+k)/(2p-1)>\Delta+\eta$。在 (5) 取 $r=\ell^\alpha$，得
$$
            \|\mathbb E[F_{\ell,x}\mid Z]\|_{2p}
                                      \le C_{p,\psi,\eta}\ell^{\Delta+\eta}.
$$
仍用[相邻平滑层的差](localmean.md#点值及其空间差)求和给 (1) 的两项 $2p$ 阶结论。在不同 $p$ 采用不同平滑核所得版本相同，因为都在分布意义下实现同一个条件均值，且其二阶版本连续。从已证的四阶开始归纳即得任意固定有限阶。

## 逐点矩的一个增长界

还可以取得不追求最优的
$$
                     \sup_x\|m(x)\|_p\le C p^6\qquad(p\ge2).        \tag{6}
$$
这里常数只依赖基场，不随报告域和降级通道改变。给出细节以区别于逐个有限矩。记 $K_p\ge1$ 为 (1) 点值一项所需的常数，固定 $\eta>0$。在 (2)–(3) 有
$$
                \|A_t\|_{p/2}\le C K_p^2 T^{3/\beta} r^3 .
$$
对鞅 $N_t=\int_0^t M_s\cdot d\widetilde B_s$，有
$\|N_t\|_p\le C p\|A_t\|_{p/2}^{1/2}$。确实在 Itô 公式中用 $\sup_{s\le t}|N_s|^{p-2}$ 乘二次变差，再对上确界用 Doob，$(p/(p-1))^{p-2}$ 有界。先停下再取极限即可。因此 (4) 右端开 $2p$ 次根至多为
$$
              C p^{1/2} K_p^{1/2}T^{3/(4\beta)}r^{3/4}.
$$
好集部分开 $2p$ 次根只付 $C K_p^{1/2}T^{3/(4\beta)}r^{3/4}$。所以 (5) 可取 $C p^{1/2+3/(4\beta)}K_p^{1/2}$，其中 $C$ 绝对固定。

为控制消矩核的代价，在单位球内取固定的光滑非负权 $\sigma$，在以零为心的小立方体上有正下界。对总次数小于 $k$ 的多项式，在 $L^2(\sigma dx)$ 中取零点评价的 Riesz 表示 $P_k$。则 $\chi_k=\sigma P_k$ 积分一，并在其余低次上消矩，且
$$
                         \|\chi_k\|_2\le C k^{3/2}.
$$
只须在该小立方体用三维 Legendre 正交基展开。每维标准多项式在零点的值，奇次为零，偶次 $2a$ 的绝对值为 $4^{-a}\binom{2a}a\le C(a+1)^{-1/2}$，乘二阶归一因子后一致有界。至多 $k^3$ 项，Cauchy 给出评价范数。乘 $\sigma$ 恢复普通二阶只付固定倍数。

取 $k$ 为 $p$ 的足够大固定倍数。宽度一的核和相邻层的差核都有 $C k^{3/2}$ 的二阶范数，故其[磁矩的次高斯参数](../../os/field.md)至多同阶，因有界球内核的行和有限。宽度 $\ell$ 的归一差磁窗在 (5) 前截于 $C k^{3/2}\sqrt{p\log(2/\ell)}$，$2p$ 阶尾至多 $C k^{3/2}\sqrt p\,\ell^2$。外端二阶反射计算中的 Taylor 余项至多再多付 $C^k$，由核在 $|(\ell/r)^2|\le1/2$ 中的一致解析界得到；与 $4p$ 阶插值后这项有统一上界。当 $\ell$ 不足够小时直接取普通矩。相邻层的差还原到未归一磁平均后，求和遂有
$$
          K_{2p}\le C_\eta k^{3/2}\sqrt p\,
                      p^{1/2+3/(4\beta)}\sqrt{K_p}
                  \le C_\eta' p^3\sqrt{K_p} .
$$
用到 $\sum_{\ell=2^{-j}}\ell^{3\alpha/4-\Delta}\sqrt{\log(2/\ell)}<\infty$ 及 $\beta>3/2$。沿二幂归纳即得 (6)。

## 全表协方差的高矩

对[任意有限表](volume.md#给定全表后一个自然盒的后验能量)取 $D$ 为边长 $l$ 的任意一盒内一批窗。给定始终是**整张表**，在[布朗观测](../exit/bridge.md#真实观测及其微分)中用 $m_s,C_s$ 表示后验均值与协方差，$\Pi_D$ 为坐标限制。对 $p\ge2$，
$$
 \boxed{\begin{aligned}
  \left\|\int_0^{2t}\|\Pi_D C_s\|_{\rm HS}^2ds\right\|_p
            &\le C p^{13} l^3 t^{q/\beta},\\
  \left\|\sup_{t\le s\le2t}s\|\Pi_D C_s\Pi_D^\top\|_{\rm op}
                        \right\|_p
            &\le 1+C p^{12}l^3 t^{3/\beta}.
 \end{aligned}}                                                     \tag{7}
$$
事实上由 (6) 和[白噪声模拟](volume.md#从熵密度到局部条件均值)，$\||\Pi_D m_{4t}|^2\|_p\le C p^{12} l^3 t^{q/\beta}$。再用[后验鞅与未来一段观测](localmean.md#有限格表的后验协方差)。对前者以 $A_s=\int_0^s\|\Pi_D C_v\|_{\rm HS}^2dv$ 记二次变差，
$$
      \mathbb E A_u^p/p
          =\mathbb E\int_0^u A_s^{p-1}d|\Pi_D m_s|^2
          \le\mathbb E[A_u^{p-1}|\Pi_D m_u|^2].
$$
给出首行。第二行仍只付 Doob 的 $p/(p-1)$。同样由首行及积分 Cauchy，
$$
        \left\|\int_t^{2t}\|\Pi_D C_s\|_{\rm op}\,ds\right\|_{2p}
                           \le C p^{13/2}(l^3 t^{3/\beta})^{1/2}.
$$

因此在 $l\asymp t^{-1/\beta}$ 的自然尺度，即使按全部报告选取方向，三项也都有固定伸长指数的尾界。但这还没有给出[仅给定各自盒内报告时](../exit/path.md#结论)的任意阶指数矩，或沿许多尺度的共同指数估计。特别是一次直接对所有位置和尺度取并集，只能在上面的量中支付对数的固定次幂。由此不能直接推出[整体创新导数](innovation.md#只在直接观测上验尾)的多项式界。
