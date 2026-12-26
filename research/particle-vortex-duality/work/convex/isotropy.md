# 有向局部压强和经验代价的全正交协变性

**研究推导，待复核。** 取[任意同向的连续压强](directional.md#结论)及其[连续局部扩展](survey.md#结论)。热场用共同加法中心，磁通 $J=*F/(2\pi)$。对 $O\in O(3)$ 写 $S_O=(\det O)O$，令 $O X$ 表把场 $X=(T,J)$ 以 $T$ 为标量、$J$ 为轴向量作空间变换，即在密度记法下为
$$
             (T(O^{-1}x),S_O J(O^{-1}x)).
$$
写 $O G(X)=G(O^{-1}X)$，$O\nu$ 为局部律的推前。

## 结论

所有固定实 $t$、固定实恒源 $H$ 或固定磁密度 $B$，有
$$
 \boxed{\begin{aligned}
         p(t,S_O H,O G)&=p(t,H,G),\\
         q(t,S_O B,O G)&=q(t,B,G).
       \end{aligned}}                                               \tag{1}
$$
$G$ 允许为有限组光滑紧支热、磁窗的 Lipschitz 函数，更一般地允许为 $H^{-s}_{\rm loc}$ 上连续、至多按一份局部 $H^{-s}$ 范数线性增长的函数，$s>3/2$。要求原格上取全格同向平移平均。相同变换下
$$
    \mathfrak I_{t;S_O H,O G}(O\nu)=\mathfrak I_{t;H,G}(\nu),
        \qquad
    \mathfrak I^{\rm fix}_{t;S_O B,O G}(O\nu)
                         =\mathfrak I^{\rm fix}_{t;B,G}(\nu).       \tag{2}
$$
特别，在热折点也有整份零代价律集合及其遍历分解的协变性。没有预设每一相在所有旋转下逐份不动。

## 从真空大球得到上界

在任一[单侧连续真空](../gauge/unique.md#结论) $\mathbb P$ 上，对任意实有界 Lipschitz 柱函数 $U$，
$$
   \limsup_{R\to\infty}\frac1{|B_R|}
      \log\mathbb E_{\mathbb P}
                  \exp\left\{\int_{B_R} U(\tau_x X)\,dx\right\}
                      \le c(U),\qquad c(U)=p(t,0,U)-P(t).          \tag{3}
$$
取可实现这份真空的 $t_N\to t$，沿每层充分大的共同整除偶周期。具体可先在固定的热可微点上证明 (3)，也可沿热可微参数趋于 $t$ 的一条对角列实现单侧真空。[全格压强收敛](directional.md#结论)在 $t$ 紧段局部一致，以下各格真空矩亦如此。

取 $L=d\,\ell!$，用边长 $L$、按 $d$ 网格对齐的立方铺满空间。只保留完全落在 $B_R$ 的立方，每只立方删去距边界小于测试半径加二的中心。损失至多 $C_U(L^2 n_R+O_L(R^2))$，$n_R$ 为保留立方数。固定 $L,R$ 时，在原格取内区全格平移和，沿所选真空极限得到上述积分。这里用平移测试的统一一阶矩和 Riemann 逼近，取指数前的量有与格距无关的上界。

原格上用[多盒棋盘](../diagonal/guard.md#反射复制)。环面其余各盒填常数一。每只非空盒给其单盒作用整张镜像复制后对数矩除以环面盒数。八种镜像下实际热窗为标量反射、磁窗为轴向量反射，格点和面心相应反射，见[磁通配对 (1)](../gauge/source.md#参数和测试)。采用经过原格站的壁，中心只在盒内取。沿壁位置取整和恢复全格半开胞求和，每体积多付 $O_U(1/L)$。每一镜像都具有同一个全格压强 $c(U)$，因为这八种坐标反射是原格真空对称，平移在全格中也无影响。

由[大块独立选型 (1)](arrangement.md#结论)，整张复制作用的每体积对数矩上极限至多 $c(U)+o_{\ell\to\infty}(1)$。此处 $t_N\to t$ 的误差亦可先在共同周期用凸性去掉，因为有界的附加作用使扣除仿射项后的对数配分在热紧段仍一致有界。故被积区域的总费用至多 $n_R L^3(c(U)+o_\ell(1))$，另加已述边带。固定 $L$ 送 $R\to\infty$，有 $n_R L^3/|B_R|\to1$。最后送 $\ell\to\infty$ 得 (3)。

## 两符号的局部平均

使用[平衡压强下界 (1)](balance.md#结论)中的 $G,G_\pm,W_D,\psi_D$。式 (3) 也适用于 $U=W_D$。给出传递细节，因为 $W_D$ 直接在连续平移上取平均。固定 $D$ 后，以网距 $\delta$ 的有限和、各格用 $\psi_D$ 的积分为权，得到有界 Lipschitz 柱函数 $U_\delta$。有
$$
      |U_\delta(X)-W_D(X)|\le C_D\delta\|\chi_m X\|_{H^{-s}}
$$
其中切口覆盖所有平移测试，来自光滑测试在 $H^s$ 中平移 Lipschitz。并且 $|U_\delta|,|W_D|\le\|G\|_\infty$。

在连续真空上有
$$
    \log\mathbb E_{\mathbb P}\exp
       \left\{\int_{B_R}\|\chi_m \tau_x X\|_{H^{-s}}\,dx\right\}
                           \le C_m |B_R|,\qquad R\ge1 .             \tag{4}
$$
对一份紧支单位幅度平滑测试，先把积分换成包含球的整立方铺分内的绝对值积分。按位置在一份固定网格内的偏移平均，Jensen 后只需估计同一偏移的和。网距大于支撑直径，符号展开按[热、磁指数矩](../gauge/thermal.md#结论)得 $C_m|B_R|$，允许任意固定倍数。按[符号 Fourier 逼近 (5)](survey.md#局部范数的指数界)再作 Jensen 和单调收敛即得 (4)。

由有界性，两份指数改权的熵至多 $2\|G\|_\infty |B_R|$。故用 (4) 和 Jensen 比较，(3) 左边相差至多 $C_{D,G}\delta$。右边也收敛，由[连续局部作用](survey.md#连续局部作用)在 $W_D$ 上加减 $C_D\delta$ 倍局部范数夹逼即可。这样得到 $W_D$ 的上界。

还需
$$
                         \lim_{D\to\infty}c(W_D)=c(G).             \tag{5}
$$
下界由完整变分式直接给出。对任何平移不变律 $\mu$，有 $\mu[W_D]\ge\mu[G]$。上界使用边长 $L$ 的立方均值版本
$$
             V_L(X)=\max_\pm L^{-3}
                     \int_{[0,L)^3}G_\pm(\tau_x X)\,dx .
$$
因原电荷共轭，$c(G_+)=c(G_-)$。按[择优上界 (4)](arrangement.md#平移窗口内择优)，$\limsup_{\ell\to\infty} c(V_{d\,\ell!})\le c(G)$。将 $\psi_D$ 与此立方均值卷积，核的 $L^1$ 差至多 $C L/D$。对两份卷积取最大不超过最大值的卷积，对任意平移不变 $\mu$ 得
$$
                       \mu[W_D]\le \mu[V_L]+C_G L/D .
$$
由变分式先送 $D\to\infty$ 再沿 $L=d\,\ell!$ 送 $\ell\to\infty$ 即得 (5)。

## 压强的真空表示

合并上述上界和[球内下界](balance.md#结论)，有
$$
 \boxed{\quad
   c(G)=\lim_{D\to\infty}\limsup_{R\to\infty}
       \frac1{|B_R|}\log
          \mathbb E_{\mathbb P}\exp\left\{\int_{B_R}W_D(\tau_x X)\,dx\right\}.
       \quad}                                                      \tag{6}
$$
内层也可用下极限。由于 $\mathbb P$ 的全正交协变性，球、径向平均及磁通变号的操作均保持该式的正交变换，故 $c(O G)=c(G)$。这里只用了存在一份正交协变的真空，未假设所有零代价律都有该对称。

把 (6) 的协变结论用于 $G$ 的有界 Lipschitz 截断，得到对允许线性增长的 Lipschitz 柱函数仍有 $c(O G)=c(G)$。确实[经验变分式 (3)](survey.md#结论)中，所有截断的最大值均在原率 $I=\mathfrak I_{t;0,0}$ 的同一紧子水平集上取得，因有 $\mu[|G|]\le \tfrac12 I(\mu)+C_G$ 且用原真空给共同下界。在紧集中局部一阶矩一致可积，故截断的期望一致收敛。现在由[经验率的上确界公式](survey.md#结论)
$$
                      I(O\mu)=I(\mu)
$$
对所有 $\mu\in\mathcal M$ 成立，因为旋转的柱函数仍在同一类中，旋转是局部负 Sobolev 空间的同胚，保留局部一阶矩。平移不变律的磁均值满足 $B_{O\mu}=S_O B_\mu$。于是[两种变分公式 (3)、(4)](affine.md#恒源与指定密度)直接得到一般 $G$ 的 (1)、(2)，非平移不变律的率都是无穷。正交推前也保留平移遍历性。证毕。
