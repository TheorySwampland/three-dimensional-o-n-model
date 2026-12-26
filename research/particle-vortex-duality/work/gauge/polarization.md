# 短距磁通、物质流与两个质量的谱和

**研究推导，待复核。** 取[高动量定理](ultraviolet.md)的固定耦合与真空。沿用 $Y=J/c_e$ 和整数物质流 $K$ 的记法。以下 $k\in\mathbb R^3$ 表动量，$p=|k|$，$r=|x|$，$n=x/r$。$\rho_t$ 是动能单位 $Y$ 的[质量谱](spectrum.md#从法向读数取零横动量)，$q_t$ 为采用同一加法中心的热场均值密度。

## 谱重

在每个这样的真空上，
$$
 \boxed{\quad
   \|\rho_t\|=1,\qquad
   \int_{[0,L]} M^2\,d\rho_t(M)\sim \frac{e^2}{8\pi}L,\qquad
   \rho_t([L,\infty))\sim \frac{e^2}{8\pi L}.
 \quad}                                                            \tag{1}
$$
因此磁通谱的非负次矩恰在次数小于一时有限。物质流的质量测度是 $M^2\,d\rho_t(M)/e^2$，没有另加的二次动量接触项。它的总质量无穷。对两种真空有
$$
    \lim_{L\to\infty}
           \int\frac{L^2 M^2}{L^2+M^2}\,d(\Delta\rho)(M)
                                = e\,\Delta q .
\tag{2}
$$
这是带有指定权的差，未断言将被积因子改为 $M^2\mathbf1_{[0,L]}$ 后仍有同一极限。

**证明。** 用[高动量式 (1)](ultraviolet.md#结论)，$f_t(+\infty)=1$，故 $\|\rho_t\|=1$。置 $d\nu_t=M^2d\rho_t$，有
$$
     \int\frac{d\nu_t(M)}{p^2+M^2}
                   =1-f_t(p^2)\sim\frac{e^2}{16p}.
$$
于是 $d\gamma_L(u)=L^{-1}d\nu_t(Lu)$ 满足
$$
              \int\frac{d\gamma_L(u)}{s+u^2}
                         \longrightarrow\frac{e^2}{16\sqrt{s}}
                              \qquad(s>0).
$$
用 $(1+u^2)^{-1}$ 乘这份测度后推送至 $z=(1+u^2)^{-1}\in[0,1]$。总质量一致有界，任一极限对 $[1+(s-1)z]^{-1}$ 的积分已知。于 $s=1$ 取导数给全矩，故极限唯一。常密度 $e^2\,du/(8\pi)$ 经同一变换给出该极限。未变换的 $[0,1]$ 上积分质量和 $[1,\infty)$ 上积分 $u^{-2}$ 在紧化后都是有界测试，唯一可能的跳点无原子。分别恢复即得 (1)。按同一个 Stieltjes 恒等式将[高动量差](ultraviolet.md#结论)乘 $p^2$，得 (2)。这些论证也适用于在固定质量紧段内变化的真空。

## 含接触项的窗比较

记 $Q_t(h)$、$Q^K_t(h)$ 分别为 $Y(h)$、$K(h)$ 的方差。以实 Schwartz 测试 $h$ 和 $h_r(x)=r^{-3/2}h(x/r)$ 为例，写
$$
                  A_j(h)=\int_{\mathbb R^3}
                 |k|^j|\Pi_T(k)\widehat h(k)|^2\frac{d^3 k}{(2\pi)^3}
                               \qquad (j>-3).
$$
某个 $\delta>0$ 下，
$$
 \begin{aligned}
        Q_t(h_r)&=A_0(h)-\frac{e^2r}{16}A_{-1}(h)+O_h(r^{1+\delta}),\\
       \Delta Q(h_r)&=-e\,\Delta q\,r^2 A_{-2}(h)+O_h(r^{2+\delta}),\\
         rQ_t^K(h_r)&= A_1(h)/16+O_h(r^\delta),\\
       \Delta Q^K(h_r)&=(\Delta q/e) A_0(h)+O_h(r^\delta).
 \end{aligned}                                                       \tag{3}
$$
由[物质流公式及动量余项](ultraviolet.md#结论)直接缩放，取 $\delta<1$ 使所有负阶权在原点局部可积。小动量处因 $0\le f_t\le1$，可放大常数沿用同一负阶上界。每式均可实极化，故允许重叠窗。尤其对物质流，实际短距测试是 $r^{-1}h(\cdot/r)$，由 $Q_t^K(h)\le C A_1(h)$ 还可延至横向齐次 $\dot H^{1/2}$ 中的二阶读数。这里没有由二点推出物质流的全律。

## 互离二点

记 $C^Y_t,C^K_t$ 为两个流的协方差核，则
$$
 \boxed{\begin{aligned}
   C^Y_t(x)&=\frac{3nn^{\mathsf T}-I}{4\pi r^3}
        -\frac{e^2nn^{\mathsf T}}{16\pi^2r^2}
                                         +O(r^{-2+\delta}),\\
   \Delta C^Y(x)&=-\frac{e\,\Delta q}{8\pi r}(I+nn^{\mathsf T})
                                         +O(r^{-1+\delta}),\\
   C^K_t(x)&=\frac{2nn^{\mathsf T}-I}{8\pi^2 r^4}
                                         +O(r^{-4+\delta}),\\
   \Delta C^K(x)&=\frac{\Delta q}{e}\frac{3nn^{\mathsf T}-I}{4\pi r^3}
                                         +O(r^{-3+\delta}).
 \end{aligned}}                                                     \tag{4}
$$
对任意固定阶导数仍成立，误差每次求导多付 $r^{-1}$，$\delta$ 可统一缩小一次。单位磁通 $J$ 的二点按 $c_e^2$ 乘前两式。注意第一式的首个修正在垂直于 $x$ 的分量上为零。最后一式的全分布主项仍用 (3) 中的横向投影来定。

**误差的 Fourier 反演。** [解析乘子](spectrum.md#从法向读数取零横动量)在 $p$ 的固定比例复邻域有一致有界性，因 $\operatorname{Re}(k\cdot k)>c p^2$。对每个高频壳 $p\asymp P$ 重标到单位环带，高动量式的第 $j$ 个未乘 $p^2$ 余项在实环带上为 $O(P^{-j-\delta_0})$，在复邻域内有界，$j=1,2$。任意固定阶导数可保留 $O(P^{-j-\delta_0/2})$：在实轴用高阶差分插值，差分步长取 $P^{-(j+\delta_0)/m}$，$m$ 为依赖导数阶的充分大整数，$m$ 阶导数界用 Cauchy 即可。乘上齐次零阶的 $\Pi_T$ 不改变这个估计。故二进壳上的反变换及 $b$ 阶位置导数至多
$$
              C_{m',b}P^{3+b-j-\delta_0/2}(1+P r)^{-m'}
$$
对任意固定 $m'$ 成立，物质流再乘 $P^2$。低频余项在零附近局部可积。对各壳求和得 (4) 所述误差。

**主项。** 在 $x\ne0$ 处，依次对 $1,\ p^{-1},\ p^{-2},\ p$ 乘 $\Pi_T$ 反演，得
$$
 \frac{3nn^{\mathsf T}-I}{4\pi r^3},\quad
 \frac{nn^{\mathsf T}}{\pi^2 r^2},\quad
 \frac{I+nn^{\mathsf T}}{8\pi r},\quad
 \frac{2(2nn^{\mathsf T}-I)}{\pi^2 r^4}.
$$
可从 $p^{-2}\leftrightarrow(4\pi r)^{-1}$、$p^{-1}\leftrightarrow(2\pi^2r^2)^{-1}$ 径向 Fourier 公式计算。二阶势分别取 $-r/(8\pi)$ 和 $-\log r/(2\pi^2)$，由负 Laplace 恢复前两份标量核。施加 $\partial_i\partial_j$ 后加标量对角项即得。最后一项是第二项的负 Laplace。于是 (3) 中各项的全频乘子给出 (4)，并未从互离核自行指定对角延拓。
