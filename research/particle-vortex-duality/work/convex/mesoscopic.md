# 任意中间尺度的局部律分布

**研究定理，推导待复核。** 取[任意正方偶周期上的局部平衡](unrestricted.md)，包括无荷真空和[面积增长点阵](bulk.md#条件和读数)。记 $\mathcal X=H^{-s}_{\rm loc}$，$s>3/2$，$\mathcal M$ 为[带局部一阶矩的联合律空间](survey.md#结论)，$I$ 为无源全周期经验率。设 $r_L$ 为物理长度，可按格距和点阵选定，只要求
$$
                     r_L\longrightarrow\infty,\qquad r_L/L\to0 .
$$
若先去格距，则在每个 $L$ 固定 $r_L$。以中心 $Lx$ 的物理立方 $C_{r_L}(Lx)$ 定义
$$
     \mu_{L,x}=r_L^{-3}\int_{C_{r_L}(Lx)}
                              \delta_{\tau_y X_N}\,dy,\qquad
     \Theta_L(dx,d\mu)=dx\,\delta_{\mu_{L,x}}(d\mu).
$$
这里每个小窗仍是原物理尺度的观测，$\mu_{L,x}$ 记录在这只中间尺度盒中平移所得的整份经验律。允许盒子相互重叠。写 $Y_L$ 为同时观测的[真实长波磁通](mosaic.md#位置和读数)。

## 结论

一般位置测度写成 $\Theta(dx,d\mu)=dx\,\pi_x(d\mu)$。在每个固定位置立方 $Q$ 上取弱收敛并要求下列积分皆有限且收敛，
$$
            \int_Q dx\int\pi_x(d\mu)\,
                                   \mu[\|\chi_m X\|_{H^{-s}}] .
$$
使用可数个立方和光滑切口耗尽空间。$\Xi_q$ 下 $(\Theta_L,Y_L)$ 以 $L^3$ 的速度有[同一意义的未归一大偏差上、下界](equilibrium.md#联合大偏差)，好凸代价为
$$
 \boxed{\quad
   \mathscr T_{t,f}(\Theta,v)=\int dx\int\pi_x(d\mu)\,I(\mu),
     \qquad v(x)=\int B_\mu\,\pi_x(d\mu),\qquad \operatorname{div}v=f .
        \quad}                                                       \tag{1}
$$
若积分为无穷或约束不满足，代价为无穷。有限代价要求几乎每个所用 $\mu$ 平移不变，但允许同一 $x$ 有多种密度 $B_\mu$。散度约束只施加给平均磁通 $v$。

在实际倾斜 $\mathbb P_{q,F}$ 下取[同一归一和实源修正](equilibrium.md#联合大偏差)，即从 (1) 减去 $\langle F,v\rangle$，再加 $\max_{\operatorname{div}w=f}\{\langle F,w\rangle-\int A(t,w)\}$。特别地，结论不依赖指定中间尺度趋于无穷的速度。关于其零集与局部响应见[磁密度的分辨](resolution.md)。

## 重心和紧性

以
$$
           \bar\Gamma_\Theta(dx,dX)=dx\int\pi_x(d\mu)\,\mu(dX)
$$
表示取局部律重心后的测度。此操作在上述拓扑连续。更有，若一列重心测度相对紧，则原列相对紧。说明后一个方向。限制到一只位置立方，除以体积使成为概率。重心的联合场边缘有共同紧性和各局部范数的一致可积性。对任意给定 $\delta>0$，可选紧集 $K_i\subset\mathcal X$，各切口的阈值 $A_{m,i}$，使
$$
 \begin{aligned}
 \int\mu(K_i^c)\,d\Theta&\le \delta 2^{-i-1}/i,\\
 \int\mu[(\|\chi_m X\|_{H^{-s}}-A_{m,i})_+]\,d\Theta
                            &\le\delta 2^{-m-i-1}/i .
 \end{aligned}
$$
这里 $i,m\ge1$，$\Theta$ 暂用所限的归一测度。故除去 $\delta$ 质量，其余 $\mu$ 同时满足左侧每个被积函数至多 $1/i$，由紧性和一阶矩条件，这些 $\mu$ 在 $\mathcal M$ 内相对紧。又
$$
    \big(\mu[\|\chi_m X\|_{H^{-s}}]-A\big)_+
                  \le\mu[(\|\chi_m X\|_{H^{-s}}-A)_+]
$$
给出了所需一阶矩的一致可积性。逐位置立方对角即可。

对实际的 $\Theta_L$，取重心只是把固定物理窗的 $\Gamma_L$ 在位置 $x$ 上用边长 $r_L/L$ 作立方平均。因此沿任意确定样本列，若 $\Gamma_L\to\Gamma$，则 $\bar\Gamma_{\Theta_L}\to\Gamma$。确实以连续紧支位置测试计算时，只是将系数换为一致逼近本身的函数。局部一阶矩在各固定立方上一致有界，取立方指标时再由极限的一阶矩在位置上绝对连续去掉窄边带。重心紧性于是给每列 $\Theta_L$ 的聚点。每个聚点几乎处处只用平移不变的 $\mu$。给固定有界连续的场读数 $Z$ 和有限位移 $u$，有确定上界
$$
       |\mu_{L,x}[Z\circ\tau_u-Z]|
                       \le C\|Z\|_\infty |u|/r_L .
$$
取可数决定族和有理位移，再用连续性，即得此结论。

当 $\pi_x$ 只用平移不变律时，由[任意混合的仿射性 (1)](affine.md#结论)，
$$
                 \mathscr T_{t,f}(\Theta,v)
                              =\mathscr J_{t,f}(\bar\Gamma_\Theta,v).
                                                                    \tag{2}
$$
其中 $\mathscr J$ 为[上一层位置测度代价](mosaic.md#位置和读数)。否则由 $I$ 的定义及其有限率必要条件，$\mathscr T$ 为无穷。只用平移不变律是闭条件，故由 (2)、重心紧性和 $\mathscr J$ 的好率性质，$\mathscr T$ 有紧子水平集。凸性也由 (2) 得到。任何给定极限下还可以保留 $\Gamma_L$ 本身，只需另加 $\Gamma=\bar\Gamma_\Theta$。

## 上界和下界

对 $(\Theta_L,Y_L)$ 的闭集 $C$，取 $a<\inf_C\mathscr T$。可先在[任意高代价界对应的强紧集](mosaic.md#紧性)限制 $Y_L$。该集上拓扑可度量，由可数测试决定。只要 $(\Gamma_L,Y_L)$ 在 $\{\mathscr J\le a\}$ 的充分小邻域内且 $L$ 充分大，就不可能有 $(\Theta_L,Y_L)\in C$。否则取反例列靠近该紧集，先令 $(\Gamma_L,Y_L)$ 收敛，再取 $\Theta_L$ 的聚点，按上一节和 (2) 矛盾。应用 $\mathscr J$ 的闭集上界即得所需上界。空子水平集时直接用全部空间的上界。

下界只需对有限个以下读数证明，
$$
             \int\eta(x)\,\phi\big(\mu[G_1],\ldots,\mu[G_k]\big)
                                                        \,d\Theta ,
                                                                    \tag{3}
$$
其中 $\eta$ 光滑紧支，$G_i$ 是有界 Lipschitz 联合柱函数，$\phi$ 是有界 Lipschitz 实函数。具体见[两层分区](hierarchy.md)。取一份可数决定族，靠近前若干项并去掉任意高率例外集即足以落入给定开集。理由是上节在 $\{\mathscr J\le a\}$ 邻域中的紧性，$a$ 取大于目标代价。若不成立，取前缀增大、误差与该邻域同时缩小的反例，然后取聚点。全部 (3) 确定 $\Theta$，且 $Y$ 由其重心确定，矛盾。由此得下界。最后按[实磁窗的指数去尾](equilibrium.md#从有限组窗口到联合开集)取倾斜，即得归一结论。
