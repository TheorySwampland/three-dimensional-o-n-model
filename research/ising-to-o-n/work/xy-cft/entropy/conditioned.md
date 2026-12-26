# 整个真外部下的固定精度报告和熵

三维自由 XY 在 $\beta_\chi$，取[非零全格距磁极限](../normalization.md)，并设[标准柱曲率](../../os/vector/twist.md)一致有界。用[严格阶乘矩](../arm/moment.md)及[固定真外端比较](../exit/pinning.md)。以下为条件推导，待复核。第一节可对任意指定的外角成立，第二节的紧性只在真实外部下平均。

在固定有界区 $B$ 上设格胞信号 $U_i=a^{3/2}\phi_a(i a)$，每点两色。$X_a$ 取离 $B$ 至少 $d>0$ 的任意真角表，包括完整的包围外部，或其私有通道输出。以 $Y_t=\sqrt t\,U+N$ 为完整磁场高斯报告，按格胞嵌入同一白噪声空间，记其给定 $X_a=x$ 后对纯噪声 $\gamma$ 的密度为 $h_{a,t}(x,y)$。固定 $T<\infty$。坐标投影及紧性用 $B$ 为有限并的球、轴平行长方体或立方壳，边界允许普通舍入。

## 全阶矩可以先固定外角

某个 $\epsilon>0$，对 $x$ 一致有
$$
 \boxed{\quad
     \|\mathbb E[U^{\otimes n}\mid X_a=x]\|_{\rm HS}
                      \le C^n(n!)^{1/2-\epsilon},\qquad n\ge1 .
       \quad}                                                       \tag{1}
$$
私有通道只要求几乎处处。令 $L$ 为任意确定的线性算子，$L^*L\le T I$，将报告换为 $LU+N$。报告密度 $h$、其倒数在 $\gamma$ 下有全部固定阶矩一致上界，且
$$
        \left\|
           \big\|E[U^{\otimes n}\mid x,LU+N=y]\big\|_{\rm HS}
             \right\|_{L^p(d\gamma(y))}
             \le C_{p,T}^n (n!)^{1/2-\epsilon}
                 \qquad(1\le p<\infty,\ n\ge1).                    \tag{2}
$$

实际 $U'$ 为同外角下条件独立的一份，按[两副本增边 (1)](../exit/pinning.md#两副本的增边)，对每个 $\lambda\ge0$，
$$
 \begin{aligned}
   \sum_{n\ge0}\frac{\lambda^n}{n!}
      \|\mathbb E[U^{\otimes n}\mid x]\|_{\rm HS}^2
      &=E[e^{\lambda\langle U,U'\rangle}\mid x]\\
      &\le C_d\sum_{n\ge0}\frac{\lambda^n}{n!}
                                   \|E U^{\otimes n}\|_{\rm HS}^2\\
      &\le C_d \exp\{C(1+\lambda^{1/(2\epsilon)})\}.
 \end{aligned}                                                       \tag{3}
$$
第二行的两副本已独立，只是同一格点上相接。最后一行按[全阶磁矩 (1)](../arm/moment.md#全阶与报告)及阶乘估计即得。取 $\lambda=n^{2\epsilon}$，保留第 $n$ 项，得到 (1)。原格可先在有限自由图算，读数为无限外部时条件于一张更近但仍有正隙的完整真层，由有限记录传递及条件平均处理。

对报告的第 $m$ 阶 Hermite 系数，用 (1) 在 $n+m$ 阶估计，正如[条件磁张量](../arm/moment.md#全阶与报告)，得到 $h E[U^{\otimes n}\mid x,y]$ 的同一界。特别 $h$ 在任意精度及任意固定正阶都有同样的上界。负矩在固定 $x$ 下用[高斯降剂](../arm/report.md#整盒报告的负矩)，因为上式在每个更高的固定精度及纯白噪声参考下对 $x$ 一致，故可取全部固定负阶。最后用 Hölder 去掉 $h$。同样有报告的对数似然的全部固定阶矩和任意固定阶白噪声导数的 $L^p$ 界，导数范数用 Hilbert–Schmidt。只须先对 $h$ 的 Hermite 展开求导，每个固定导数阶增加至多 $m$ 的固定次幂，再用负矩。

## 在报告坐标取有限维

对任一固定 $n$，令 $S_{a,n}(x)=E[U^{\otimes n}\mid X_a=x]$。用 $P_k$ 为递增的有限维光滑正交投影，穷尽白噪声的信号空间。则
$$
       \lim_{k\to\infty}\limsup_{a\downarrow0}
         E\|(1-P_k^{\otimes n}) S_{a,n}(X_a)\|_{\rm HS}^2=0 .       \tag{4}
$$
无需预设 $X_a$ 的极限。给定 $X_a$ 后取两份条件独立的原格信号 $U,U'$。其联合律对原先两独立先验之积有统一 $3/2$ 阶矩界。确实 [真角分隔 (2)](../../ising-ii/compact.md#真实边缘下的可积性)先对 $(U,X_a)$ 给出该界，再把 $X_a$ 经后验通道换成 $U'$。而 (4) 左侧的被估量恰是这份两样本律下
$$
       \left\langle U^{\otimes n},
                     (1-P_k^{\otimes n})U'^{\otimes n}\right\rangle
$$
的期望。在独立先验下，这个量的平方期望是 $E U^{\otimes 2n}$ 看成矩阵后，两端同时投到 $1-P_k^{\otimes n}$ 的 Hilbert–Schmidt 范数平方，故由固定阶二阶强收敛趋零。四次期望一致有界，因为把四份投影作用于 $E U^{\otimes4n}$ 的四组指标，只会缩小其范数。插值到三阶再用 Hölder 给 (4)。

因此整个 $h_{a,t}$ 的[有限维紧性 (2)](probe.md#条件密度作为随机函数)对 $t\le T$ 一致成立，且适用于任意固定阶白噪声导数。先用 (1) 消掉高 Hermite 阶，再对有限阶用 (4)。同一结论还可用在固定低维信号的增删及若干完全分离的报告区上，只要它们的并离真角仍有固定间隔。

## 一端无噪的强极限

再加[一只真盒比较 (C)](projection.md)。取 $X_a$ 为 $Q_s$ 内或外的全部真角，$X$ 为相应开域内的全部连续磁记录。$B$ 位于另一侧且有正隙。由[真盒](projection.md)及[开外部](outside.md)两种投影的强收敛，固定 Hermite 阶的固定坐标系数强收敛。由 (1)、(4) 可放开阶数和坐标。于是对 $t_a\to t<\infty$，
$$
 \boxed{\qquad
     h_{a,t_a}\longrightarrow
                 h_t=\frac{d\mathcal L(Y_t\mid X)}{d\gamma}
        \quad\text{在每个固定 }L^p,\ 1\le p<\infty,\text{ 中}.
       \qquad}                                                       \tag{5}
$$
收敛按磁耦合乘独立白噪声理解。任一固定正负幂、对数和固定阶白噪声导数也有同样收敛，因所有较高阶矩已有一致上界。无条件报告密度由相同证明取平凡 $X_a$ 即得。由此特别有
$$
           I(X_a:Y_{t_a})\longrightarrow I(X:Y_t)
$$
及反向相对熵收敛，用报告真实边缘作参考也有联合密度的全部正负矩及相应积分收敛。

在 $X_a$ 一侧用固定有限磁分箱 $V_{a,k}$ 递增至 $X$，则 $I(X_a:Y_{t_a}\mid V_{a,k})$ 在先送格距再送 $k$ 时趋零，由 (5) 或有限表逼近即可。若 $X_a$ 是开外部，当前结论在外部磁分箱的支撑上未设共同上界，尚不能指定为紧贴界面的任一有限厚度开壳。
