# 中点比较只需沿观测轨道的协方差

取三维最近邻零场单位球面自由柱，有限整数 $N\ge2$，固定 $\beta>0$，两端距离 $2L$。沿用[中点比较](geodesic.md)的 $p=p_{j-1},q=p_j,r=p_{j+1},s_j=S(p,q)$。横层点集为 $\Lambda$，维数 $d=N|\Lambda|$。每个层变量在 $\mathbb R^d$ 中的长度都是 $\sqrt{|\Lambda|}$。以下只用实向量场。

## 充分条件

在中层边缘 $q$ 的自耦合
$$
           \Gamma_{qq}(dx,dy)=C(x,y)\alpha_q(dx)\alpha_q(dy)
$$
中取配平测度 $\alpha_q$。记 $\mu_h$ 为按 $\exp(h\cdot x)$ 倾斜并归一化后的 $\alpha_q$，置
$$
 m(h)=\mu_h x,\qquad H(h)=\operatorname{Cov}_{\mu_h}(x),\qquad
                    M_j=\beta\sup_{h\in\mathbb R^d}\|H(h)\|_{\rm op}.
$$
则有
$$
 \boxed{\qquad
 S(p,r)\ \le\ [1+3\,E(M_j)](s_j+s_{j+1}),
 \qquad E(M)=e^{2M} .
 \qquad}                                                            \tag{1}
$$
特别地，若沿一列各边同阶的自由柱，存在固定 $c>0,K<\infty$ 使
$$
                    \sum_{2\le j<L/2:\ M_j\le K}1/j\ge c\log L ,
$$
则沿该列每个中心聚点都沿柱方向平移不变。也允许在这样的指标上 $M_j\le(1/2-\epsilon)\log\log L$，只需某个 $\epsilon>0$。事实上此时 $E(M_j)\le(\log L)^{1-2\epsilon}$，故[累积判据](../center-kernel/action.md#三跨两步比较的累积)中的 $\mathcal L_R$ 至少为常数乘 $(\log L)^{2\epsilon}$。下文可把上确界换成沿两条指定轨道的加权均值。只用终点距离的推导已更正，这里控制整条轨道的漂移差。

## 配平测度与真实半柱

条件于实际中层 $Y=y$，左邻或右邻一层 $X$ 的律具有
$$
              \operatorname{Law}(X\mid Y=y)
                   \ \propto\ e^{\beta y\cdot x}\,\alpha_a(dx),
                    \qquad a=-,+ .                                  \tag{2}
$$
$\alpha_a$ 为两侧各自从该处断开以后的半柱端面自由边缘。这直接来自两部分原 Gibbs 权的乘积。用 $a=0$ 表示 $\alpha_0=\alpha_q$ 时同一公式，这给自耦合条件。写 $m_a(h)$ 为对应的倾斜均值，$m_0=m$。注意 $\alpha_q$ 一般并非两张真实半柱中的任一张，但它不是任意先验。写 $v_a(y)=\int e^{\beta y\cdot x}d\alpha_a(x)$，以 $\sigma$ 表示单层球面先验乘积，则
$$
     d\alpha_q(y)\ \propto\
        e^{B(y)}\frac{v_-(y)v_+(y)}{v_0(y)}d\sigma(y),                  \tag{3}
$$
其中 $B$ 是全部层内边指数。事实上对 $q$ 分别计算实际边缘与自耦合边缘即可。

## 同一布朗运动的两条路

先抽 $Y\sim q$，再取独立的 $\mathbb R^d$ 标准布朗运动 $W$。对 $a=-,+,0$ 用同一份噪声解
$$
 \begin{aligned}
  Z^a_0&=0,\qquad h_t^a=\beta Y+\sqrt\beta Z_t^a,\\
  d Z_t^a&=dW_t+\sqrt\beta\,m_a(h_t^a)\,dt,\qquad 0\le t\le1 .
 \end{aligned}                                                       \tag{4}
$$
固定体积时漂移有界且全局 Lipschitz，故可逐条连续路径解积分方程。给定 $Y=y$，$Z^a$ 的分布也可由 (2) 抽 $X$ 后取 $\sqrt\beta\, t X+\widetilde W_t$ 得到，其中 $\widetilde W$ 为另一份独立布朗运动。因为观察到时刻 $t$ 时，$X$ 后验密度正比于
$$
    \exp\{(\beta y+\sqrt\beta Z_t^a)\cdot x-t\beta |x|^2/2\}\,d\alpha_a(x).
$$
最后一项与 $x$ 无关。减去条件漂移积分后是连续鞅，协变差为 $tI$，故是布朗运动。由此
$T^a=\sqrt\beta\,Y+Z_1^a$
在 $a=-,+$ 时分别有[两个高斯中点律](geodesic.md)，在 $a=0$ 时有自耦合中点律。

记
$$
              e_t^a=\sqrt\beta[m_a(h_t^a)-m(h_t^a)],\qquad a=-,+ .
$$
两份路径的似然比只读终点，因给定终点的布朗桥与常漂移无关。故
$$
 \frac12\int_0^1\mathbb E|e_t^a|^2\,dt
   =D(\operatorname{Law}(Y,T^a)\Vert\operatorname{Law}(Y,T^0)).
$$
也可直接对两份后验归一因子之比取对数。沿 (4) 用 Itô 公式，
$\log v$ 的一阶导是均值，二阶迹是 $|\Lambda|-|m|^2$，所以对数似然的漂移为 $|e_t^a|^2/2$，鞅项均值为零。由[条件中点的熵界](geodesic.md#柱上的一个充分条件)得
$$
             \sum_{a=-,+}\int_0^1\mathbb E |e_t^a|^2dt
                         \le4(s_j+s_{j+1}).                           \tag{5}
$$

## 沿途协方差

令 $D_t^a=Z_t^a-Z_t^0$，$b_t^a=D_t^a/|D_t^a|$，在零点令 $b_t^a=0$。沿两场之间的线段取
$$
 H_t^a=\beta\int_0^1 H((1-u)h_t^0+u h_t^a)\,du,\qquad
 \kappa_t^a=(b_t^a)^{\mathsf T}H_t^a b_t^a,\quad
 \eta_t^a=|H_t^a b_t^a| .
$$
相减 (4)，使用均值对场的导数为协方差，几乎处处有
$$
 \dot D_t^a=e_t^a+H_t^aD_t^a,\qquad
 \frac{d}{dt}|D_t^a|\le |e_t^a|+\kappa_t^a |D_t^a| .
$$
于是
$$
 \boxed{\quad
 |\dot D_t^a|\le |e_t^a|+\eta_t^a\int_0^t
          \exp\left(\int_s^t\kappa_v^a\,dv\right)|e_s^a|\,ds
                    =:R_t^a .
 \quad}                                                               \tag{6}
$$
方向方差 $\kappa$ 控制沿途放大，最后还要一次协方差向量的范数 $\eta$，不能直接用前者代替后者。用 $\kappa,\eta\le M_j$，卷积核 $M_j e^{M_j t}\mathbf1_{[0,1]}(t)$ 的一范数为 $e^{M_j}-1$。因此
$\int_0^1 (R_t^a)^2dt\le e^{2M_j}\int_0^1|e_t^a|^2dt$。

[同步观测](geodesic.md#给定共同中层的同步观测)的路径只须在 (4) 中给 $Z_t^a$ 加上 $\sqrt\beta\,tY$。两侧漂移差恰为 $\dot D_t^- -\dot D_t^+$。故
$$
   \mathcal A\le2\sum_{a=-,+}\mathbb E\int_0^1(R_t^a)^2dt
               \le8e^{2M_j}(s_j+s_{j+1}).
$$
代入[中点比较 (1)](geodesic.md)，得本页 (1)。也可把 $E(M_j)$ 换成
$$
      K_j=\frac{\sum_{a=-,+}\mathbb E\int_0^1(R_t^a)^2 dt}
                       {\sum_{a=-,+}\mathbb E\int_0^1|e_t^a|^2 dt}.      \tag{7}
$$
若分母为零，两条轨道与参考轨道重合，约定 $K_j=1$。

还有一个不作指数放大的读数。令
$$
       I_j=\sum_{a=-,+}\int_0^1\mathbb E |H_t^aD_t^a|^2dt .
$$
由 $\dot D=e+HD$ 和 (5) 直接得
$$
               \mathcal A\le 16(s_j+s_{j+1})+4I_j .                  \tag{8}
$$
因而也只需在上述有对数权重的一组指标上有 $I_j\le C(s_j+s_{j+1})$。这里协方差作用的方向取决于观测，不可当作独立于场的确定性方向。此处尚未得到 $\beta_{\rm ord}$ 下的 (7) 或 (8) 所需上界。
