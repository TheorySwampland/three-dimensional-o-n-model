# 有序分支上的纵向系数余项与变温连续模

沿用[横向谱](spectrum.md)的三维模型、$2\le N<\infty$、有序紧区间 $J$ 与记号。令
$$
 d_\beta=\frac{N-1}{16\pi}(m_\beta/\rho_\beta)^{3/2},\qquad
 A_\beta=m_\beta^2/\rho_\beta,\qquad R=h^{-1/2}.
$$
这里 $d_\beta$ 为[纵向响应系数](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/coefficient.md)，区别于[开链](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/confinement.md)中的无限访问密度。本页为研究推导，待复核。

## 结论

对每个 $0<b<1/7$，在 $J$ 上一致地有

$$
 \boxed{\begin{aligned}
       M_\beta'(h)&=d_\beta h^{-1/2}+O(h^{-(1-b)/2}),\\
       M_\beta(h)&=m_\beta+2d_\beta\sqrt h+O(h^{(1+b)/2}).
 \end{aligned}}                                                     \tag{1}
$$

对任意 $0<\gamma<16/23$ 和 $0<\eta<2/23$，在 $J$ 上有

$$
 \boxed{\qquad m\in C^\gamma,\qquad
                  \rho,A,d\in C^\eta .\qquad}                        \tag{2}
$$

此处 $C^\gamma$ 指 Hölder 连续。此前磁化在 $J$ 上的模为 [$o(t^{2/3})$](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/temperature.md)。对同一有序分支内 $m$ 不趋零的紧区间，这里给出严格更大的幂次。

## 纵向响应的平方积分

先在[横向谱](spectrum.md#有限图输入与块平方)的小场环面上计算。以下 $k$ 是该环面的频率。取 $n_0$ 为不超过 $R^{5/7}$ 的最大二次幂，$n_1$ 为不超过 $R$ 的最大二次幂。由该页 (4) 和[纵向方差 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/goldstone.md#结论)，

$$
 V^{-1}\operatorname{Var}(T_\Sigma)=V^{-1}\operatorname{Var}(G_{n_0})
                                     +O(\sqrt{n_0 R}).
$$

直接对 $G_{n_0}$ 用四阶累积量上界会丢失幂次。沿 $n=n_0,2n_0,\ldots,n_1$ 定义
$$
    D_n=G_n-G_{2n},\qquad w_n=W_n-W_{2n}
$$
并在最后一级取 $D_{n_1}=G_{n_1},\,w_{n_1}=W_{n_1}$。有 $\sum D_n=G_{n_0}$，$\|[D_n]\|_2\le C\sqrt{V n}$，这是因前面各级均可减去同一份 $T_\Sigma$，最后一级另用其方差。$0\le w_n\le W_n$ 由两倍块卷积或余弦平方因子得到，$n<n_1$ 时 $w_n\le C\min(1,n^2|k|^2)$。

对任意两级 $n,l$，写 $Q=Q_{h,L}$。用[四阶界 (3)](spectrum.md#有限图输入与块平方)，交叉配对后有

$$
 V^{-1}\operatorname{Cov}(D_n,D_l)
       =\frac{N-1}{2M_L^2 V}\sum_k w_n(k)w_l(k)Q(k)^2+E_{nl},
 \qquad |E_{nl}|\le C\frac{R^6}{n^3 l^3}.
$$

确实 $V^{-3}$ 乘两份频率权的和及 $CVR^6$ 即为右端误差。这也说明为何采用所有平移的平均。另一方面，协方差项由 Cauchy 至多 $C\sqrt{nl}$。交叉配对项有更小的 $C\min(n,l)$ 上界。若较小的一级是 $n<n_1$，由 (2) 的红外界，
$$
 V^{-1}\sum_{k\ne0} w_n(k)Q(k)^2
          \le C V^{-1}\sum_{k\ne0}\frac{\min(1,n^2|k|^2)}{|k|^4}
          \le C'n .
$$
若两级同为最后一级，按 $1/R$ 分频，$V^{-1}\sum Q^2\le C R$。故有

$$
  |E_{nl}|\le C\min\left(\sqrt{nl},\frac{R^6}{(nl)^3}\right)
                 \le C R^{6/7}.
$$

求和并用 $1-W_{n_0}^2\le C\min(1,n_0^2|k|^2)$ 去掉剩余窗口，得到

$$
     M'_{h,L}
       =\frac{N-1}{2M_L^2}\,\frac1V\sum_k Q_{h,L}(k)^2
                                  +O(R^{6/7}\log^2(2R)).             \tag{3}
$$

这里撇号总对实际场 $h$ 求导，$M'_{h,L}=V^{-1}\operatorname{Var}(T_\Sigma)$。

由[有限尺寸比较 (6)](spectrum.md#从有限周期传到体谱)，左边换成 $M'(h)$ 只有任意幂小误差。具体地，用间距 $L^{-j}$ 的右差商，(6) 的误差可任意提高阶数以支付 $L^j$。有限图和体压强关于 $h$ 的三阶导数一致为 $O(h^{-2})$，可由同页 (3) 后的圆盘证明及[齐次正场压强的解析传递](../../../ising-to-o-n/work/continuity/thermal-limit.md#二有序相的两个矩)得到，所以差商误差为 $O(L^{-j}h^{-2})$。先选 $j$ 足够大即可。右端平方和由 Parseval 等于周期格上的 $\sum K_{h,L}^2$。由 (6) 证明中的近区比较和远区尾界，它与体极限的 $\sum K_h^2$ 之差同样任意幂小。用 $M(h)-m=O(R^{-1})$ 后得

$$
 M'(h)=\frac{N-1}{2m^2}\int_{[-\pi,\pi]^3}
                Q_h(k)^2\,\frac{d^3k}{(2\pi)^3}
                       +O(R^{6/7}\log^2(2R)).
$$

把谱换成[横向谱 (1)](spectrum.md#结论)的主项，平方差积分是 $O(R^{1-b})$。确实两谱之和至多 $C R^2(1+R|k|)^{-2}$，相乘后的衰减次数 $2+12/7>3$。主项平方的积分区域延为全空间只多付常数。写 $\lambda=m/\rho$，全空间积分等于

$$
       A^2\int_{\mathbb R^3}
            \frac{1}{(|k|^2+\lambda h)^2}\,\frac{d^3k}{(2\pi)^3}
                       =\frac{A^2 R}{8\pi\sqrt\lambda}.
$$

这证明 (1) 第一行，积分一次即得第二行。

## 两档撤场

令 $\Delta=|\beta'-\beta|$，取 $\beta,\beta'\in J$。真实变温由[有序温区的能量界 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/temperature.md#一均匀二阶估计)和纵向方差界给出

$$
           |M_{\beta'}(h)-M_\beta(h)|\le C\Delta R^{1/2}.
$$

事实上在有限图中对 $\operatorname{Cov}(T_\Sigma,U)/V$ 用 Cauchy，$U$ 为每条无向近邻边计一次的点积之和。先积分再取体极限。由 (1)，
$$
        m_\beta=\frac{\sqrt2 M_\beta(h)-M_\beta(2h)}{\sqrt2-1}
                                +O(R^{-1-b}).
$$
两档相消，得到
$$
            |m_{\beta'}-m_\beta|\le C(\Delta R^{1/2}+R^{-1-b}).
$$
取 $R=\Delta^{-1/(3/2+b)}$，得指数 $(1+b)/(3/2+b)$，可任意接近 $16/23$。同样地，
$$
         d_\beta=\frac{R}{2(\sqrt2-1)}
                      \big(M_\beta(2h)-M_\beta(h)\big)+O(R^{-b}).
$$
于是 $|d_{\beta'}-d_\beta|\le C(\Delta R^{3/2}+R^{-b})$，同一选取给指数 $b/(3/2+b)$，可任意接近 $2/23$。$m,\rho$ 在 $J$ 上连续且离零，故用 $d$ 的定义得其余两项。

## 开链热响应

为与[远点开链的比较 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/confinement.md#一个点的温度积分)接上，另记
$$
       D_\beta=3\beta\,\nu_{\beta,0}(T_0T_{\mathbf e_1}-Y_0Y_{\mathbf e_1}),
       \qquad \alpha_\beta=\frac{m_\beta}{2D_\beta}.
$$
由[球谐比较 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/harmonic.md#结论)，$D_\beta/m_\beta^{2N/(N-1)}$ 在 $J$ 上 Lipschitz 且严格正。因而，对 $s,t\in J$，$s<t$，

$$
 \log\frac{\alpha_t}{\alpha_s}
       =-\frac{N+1}{N-1}\log\frac{m_t}{m_s}+O_J(t-s)
       = O_{J,\gamma}((t-s)^\gamma),\qquad \gamma<16/23.
$$

本式在整段温区使用实际热响应，保留了场撤去后低频的主要抵消。它没有给出趋近有限有序右端时一致的上界。特别地，若有这样的右端，块平方证明中的局部电阻常数和选向所需的尺度都可能发散，不能直接把 $J$ 换成到达右端的闭区间。
