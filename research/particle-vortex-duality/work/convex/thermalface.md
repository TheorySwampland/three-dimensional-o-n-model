# 固定整份热场经验律的磁代价

**研究定理，推导待复核。** 原 GG 任意实质量 $t$，取[全周期热磁经验率](survey.md) $I$。以 $\nu_T$ 表 $\nu$ 的热场边缘，磁均值记为 $B_\nu$。定义
$$
  \mathcal D_t=\{\nu_T:I(\nu)=0\},\qquad
       \eta_\pm=(P_{t\pm})_T,\qquad
       \sigma_\pm=c_e^2 w_{t\pm},\qquad c_e=e/(2\pi).
$$
$\mathcal D_t$ 是热场局部一阶矩拓扑下的紧凸集。对任意 $\eta\in\mathcal D_t$，
$$
   A_\eta(B)=\min_{\nu_T=\eta,\ B_\nu=B} I(\nu),\qquad
      G_\eta(H)=\max_{\nu_T=\eta}\{H\cdot B_\nu-I(\nu)\}.
$$
空集下界取无穷。这两份函数是[只固定热均值](dualheat.md)的细化。

## 结论

只用单侧真空就有全磁源界
$$
     \boxed{\quad
       \tfrac12\sigma_\pm|H|^2\le G_{\eta_\pm}(H)\le G(t,H),\qquad
        A(t,B)\le A_{\eta_\pm}(B)
                         \le |B|^2/(2\sigma_\pm).
     \quad}                                                       \tag{1}
$$
零系数时最后上界仅在 $B=0$ 有内容。特别在 $\sigma_+>0$ 时，对每个 $B$，都有一份平移不变的热磁联合律，磁均值为 $B$，**整份热场边缘就是零源右真空的热场边缘**，且其代价不超过 $|B|^2/(2\sigma_+)$。当 $B\to0$ 时，这样约束下的最小代价与不约束热场的最小代价之比趋于一。

对所有 $\eta\in\mathcal D_t$ 有
$$
     Q_\eta(H)=\lim_{a\downarrow0}\frac{G_\eta(aH)}{a^2}
        =\inf_{a>0}\frac{G_\eta(aH)}{a^2},\qquad
     0\le Q_\eta(H)\le \tfrac12\sigma_+|H|^2 .
                                                                    \tag{2}
$$
$Q_\eta$ 是凸、偶、二次齐次函数。若 $\eta$ 旋转不变，则是 $|H|^2$ 乘一个常数。一般不预设它是二次型。每个固定 $H$ 的 $G_\eta(H),Q_\eta(H)$ 都对 $\eta$ 的任意概率混合仿射。在 $\eta_+$ 处，(2) 上界取等。

## 实际条件及对偶

在原格全周期的热场平移经验律接近 $\eta$ 时作条件。先按[实际经验律](survey.md#结论)的次序，再将开球邻域缩至 $\eta$。此时 $\mathsf B=K/R^2$ 的速度 $V=R^3$ 好率为 $A_\eta$，条件对数矩除以 $V$ 为 $G_\eta$。这是因为条件事件本身的代价为零，按[热均值约束](dualheat.md#真实热密度约束)的同一缩并和指数去尾即可，允许 $A_\eta$ 有无穷值。开球取在热场边缘的一阶矩拓扑，映射 $\nu\mapsto\nu_T$ 连续。$A_\eta$ 好凸，$G_\eta=A_\eta^*$，故也可反向取共轭。

还有
$$
    G_\eta(H)=\inf_U\{p(t,H,U)-P(t)-\eta[U]\},                      \tag{3}
$$
只需遍及有界 Lipschitz 热柱函数。确实固定有限份热柱函数期望为 $\eta$ 的相应数值，极大化 $H\cdot B_\nu-I(\nu)$，由[磁源和局部作用的变分式](affine.md#恒源与指定密度)及有限维闭凸对偶得到所限子空间的下确界。闭性因为 $|B_\nu|^2\le2c_e^2 I(\nu)$，所以一切接近最大值的律落在一份紧子水平集。逐次增添一个可数决定族，同一紧性给 (3)。

## 在一份真空上同时读热和磁

固定 $\eta=\eta_\pm$，任意 $H$ 和上述 $U$。证明
$$
        p(t,H,U)-P(t)\ \ge\ \eta[U]+\tfrac12\sigma_\pm |H|^2.       \tag{4}
$$
令 $D$ 为单位立方，$\zeta$ 为 $D$ 内实光滑函数，$|\zeta|\le1$。在真空 $P_{t\pm}$ 的大盒中取
$$
      X_L=J((H\zeta)(\cdot/L)),\qquad
      Z_L=\int_{LD} U(\tau_x T)\,dx .
$$
因磁源反号不改变热作用，$p(t,sH,U)$ 在 $-1\le s\le1$ 的最大值为 $p(t,H,U)$。据[局部热磁作用 (3)](equilibrium.md#磁窗倾斜下的固定物理读数)先逐点去掉无散约束，
$$
   \limsup_L L^{-3}\log E\exp(X_L+Z_L)
                                \le p(t,H,U)-P(t).
$$
因 $U$ 有界，硬立方切口可按 $L^1$ 任意逼近。另一方面，在实现该真空的有限环面上，$Z_L$ 只用模长。给定模长，$X_L$ 的条件均值为零，条件对数矩不小于条件二阶矩的一半，见[条件实磁源界](joint.md#先固定全部标量模长)。因此 Jensen 给
$$
     \log E\exp(X_L+Z_L)\ge E Z_L+\tfrac12 E X_L^2 .
$$
固定 $L$ 后可取连续极限，因 $Z_L$ 有界且为连续平移积分，磁槽有真空指数矩。于是由平移不变性和[零质量原子](../current/coulomb.md#结论)，
$$
          p(t,H,U)-P(t)\ge
                \eta[U]+\tfrac12\sigma_\pm\|P_T(H\zeta)\|_2^2 .
$$

可以使最后的范数平方任意接近 $|H|^2$。取光滑实周期函数 $b$，均值零，绝对值至多一，平方均值接近一。令 $k$ 为垂直于 $H$ 的单位向量，取 $\zeta_m(x)=\chi(x)b(m k\cdot x)$，其中 $0\le\chi\le1$ 是立方内逼近一的光滑紧支切口。由周期平均 $\|\zeta_m\|_2^2$ 趋于 $\|\chi\|_2^2$ 乘 $b$ 的平方均值。其纵向部分趋零，因为 $b$ 的每一非零 Fourier 模只将 $\widehat\chi$ 平移到 $m k$ 的相应倍数，纵向投影作用于 $H$ 逐点趋零，系数绝对可和。先送 $m$，再取平方均值和切口积分趋一，证明 (4)。用 (3) 和磁共轭即得 (1)。


## 二次极限与逆向代价

由 (3) 把热作用写成 $a^2 U$，用[联合极限 (2)](parabola.md#联合极限)，
$$
 \begin{aligned}
       \frac{G_\eta(aH)}{a^2}
           &=\inf_U\{F_a(0,H,U)-\eta[U]\},\\
       Q_\eta(H)&=\inf_U\{\Gamma_t(0,H,U)-\eta[U]\}.
 \end{aligned}                                                       \tag{5}
$$
每个 $U$ 的 $F_a$ 都趋向其下确界，故第二行同时是第一行的下界和上极限的上界。凸性、偶性和齐次性随即得到。上界用 $G(t,aH)$ 的[精确二次项](../guard/equality.md#结论)。对称性若需要，按[有向作用的旋转](isotropy.md#结论)即得。

因此有
$$
       \boxed{\qquad
       \lim_{a\downarrow0}a^{-2} A_\eta(a v)
          =\sup_{a>0}a^{-2} A_\eta(a v)=Q_\eta^*(v).
        \qquad}                                                     \tag{6}
$$
上界由 (2) 反向取共轭。下界在 $aH$ 试探，再令 $a\to0$ 后遍取所有 $H$。若同时让 $\eta_a\to\eta,\ v_a\to v$，则下极限界仍成立，因为每一份固定的 $U$ 都在 (5) 第一行给出上界。这里允许极限为无穷，如 $\sigma_+=0,\ v\ne0$ 的情形。

## 热场遍历分量

令 $\eta=\int\xi\,\pi(d\xi)$ 为平移不变热场律的一份混合。若 $\eta\in\mathcal D_t$，则 $\pi$ 几乎处处 $\xi\in\mathcal D_t$，且
$$
       G_\eta(H)=\int G_\xi(H)\,\pi(d\xi),\qquad
       Q_\eta(H)=\int Q_\xi(H)\,\pi(d\xi).                          \tag{7}
$$

证明用一次遍历分组。任取 $\nu_T=\eta,\ I(\nu)<\infty$。把 $\nu$ 按[遍历分解](affine.md#遍历分量)写为遍历热磁律 $\gamma$ 的混合。热边缘 $\gamma_T$ 是平移因子，仍遍历。故其分布必是 $\eta$ 的遍历分解。另一方面先取 $\xi$ 再按 $\xi$ 的遍历分解取 $\delta$，所得 $\delta$ 的分布也必相同。这里分解核可测，因为它在可数有界决定族上的有限维分布是平移平均的极限。取 $\gamma$ 给定 $\gamma_T=\delta$ 的正则条件分布，把它接在 $(\xi,\delta)$ 之后。于是在此联合律下按 $\xi$ 对 $\gamma$ 取条件重心 $\nu_\xi$，有
$$
         (\nu_\xi)_T=\xi,\quad
       \int\nu_\xi\,\pi(d\xi)=\nu,\qquad
      \int I(\nu_\xi)\,\pi(d\xi)=I(\nu),
$$
最后用[任意概率混合的仿射性](affine.md#结论)。取一份零代价的 $\nu$，即知几乎每个 $\xi$ 属于 $\mathcal D_t$。取 $G_\eta$ 的极大律，得到第一式的上界。反向由 (3) 的下确界直接得出。第二式用 (2) 及有界收敛。

## 共同极限的热场表示

对[联合极限](parabola.md#联合极限)有
$$
   \boxed{\quad
     \Gamma_t(u,H,U)=\max_{\eta\in\mathcal D_t}
                \{u r_\eta+\eta[U]+Q_\eta(H)\},
             \qquad r_\eta=-\eta[T(\phi)]/(2e),\quad\int\phi=1 .
        \quad}                                                     \tag{8}
$$
下界在每个 $a$ 先固定热边缘。为证反向，用 $F_a$ 的极大律 $\nu_a$。由
$$
     H\cdot B_{\nu_a}/a\le I(\nu_a)/(2a^2)+c_e^2|H|^2,\qquad
      |u r_{\nu_a}+\nu_a[U]|\le I(\nu_a)+C
$$
及 $F_a$ 的固定下界，知 $I(\nu_a)=O(a^2)$。故沿任意子列可再取使其收敛至零代价律的子列，其热边缘记为 $\eta$。对每个有界 Lipschitz 热柱函数 $W$，
$$
       H\cdot B_{\nu_a}/a-I(\nu_a)/a^2
                     \le F_a(0,H,W)-\nu_a[W].
$$
取上极限再对 $W$ 用 (5)，即得 (8)。此处的 $U$ 仍可线性增长，因为热柱一阶矩连续。

特别地，固定任一单位向量 $n$，
$$
       \lambda_t(r)=2\max_{\eta\in\mathcal D_t,\ r_\eta=r}
                                             Q_\eta(n).
$$
这是对 (8) 用一次热斜率对偶。右端上半连续且凹，由 (5)、(7) 及紧性即知。按[零源端点刚性](selection.md#可微点与热端点)，两端点有 $\lambda_t(r_\pm)=2Q_{\eta_\pm}(n)$。若 $r_-<r_+$ 且 $\mathcal D_t$ 中只有两种遍历热场律，则 $\lambda_t$ 在整个区间仿射。反过来，若 $\lambda_t$ 在某一点严格高于两端连线，必有第三种遍历热场律，也就有热密度严格居中的遍历零代价热磁联合律。这里并未把 $\lambda_t(r_-)$ 直接认作 $\sigma_-$。
