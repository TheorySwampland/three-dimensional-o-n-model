# 真实温度微分的活动圆周公式

研究推导，待复核。三维最近邻偶立方周期，$N=3,4$，$\alpha=N/2$，$\beta>0$。本页研究实际各向同性变温，场 $hX$ 在活动平面 $P=(X,Y)$ 内，$h\ge0$，$Q$ 为余块，$a_i=|P_i|^2$。记 $p_L,P_L=p_L(\beta,h)-p_L(\beta,0)$ 分别为每点压强及增量，$M_L=E_h X_0$。用[垂直圆周公式](../neutrality/thermal.md#一个固定平面的余项)的 $T_i$ 表经过根 $i$ 的不同场路数，重访不重复计。以下给出该公式的另一个方向，需扣除的项仅计根有没有被任何场路访问。

## 只有一个根的角响应

固定活动半径平方表 $a$，写
$$
  Z_P(a,h)=\int
      \exp\left(\beta\sum_{j\sim k}\sqrt{a_j a_k}
                                       \cos(\theta_j-\theta_k)
                            +h\sum_j\sqrt{a_j}\cos\theta_j\right)d\theta ,
                  \qquad B_i^h(a)=\partial_{a_i}\log Z_P(a,h).
$$
邻边各计一次，角先验归一。以 $E_h[\cdot\mid a_i=z]$ 表给定一个根的完整模型，连续延拓至两端。定义
$$
       G_h(z)=E_h[B_i^h(a)\mid a_i=z]-3\beta E_0(s_0\cdot s_{e_1}).
$$
有
$$
  \boxed{\begin{aligned}
     G_h(z)&\ge0\qquad (0\le z\le1),\\
          \beta\partial_\beta P_L+\tfrac12 h M_L
              &= E_h G_h(a_i)-(\alpha-1)\Pr_h(T_i>0).
  \end{aligned}}                                                   \tag{1}
$$
进一步 $G_h(z)$ 随 $h$ 不减。给定 $a_i=z$ 时，其余表为
$Z_P(a,h)Z_Q(1-a)$ 乘积 Beta 先验后的条件律，满足 FKG。$B_i^h$ 随其余各个 $a_j$ 和 $h$ 都不减，由圆周 Ginibre，且 $Z_P(a,h')/Z_P(a,h)$ 在 $h'\ge h$ 时随表递增。这证明条件均值单调。$h=0$ 时按整个自旋 $s_i$ 条件化，$E_0[s_j\mid s_i]=E_0(s_i\cdot s_j)s_i$，因而 $G_0(z)=0$。分母 $a_i$ 在零点的奇性由角展开消去，$Z_P$ 对各 $a_i$ 有非负整幂级数，且改变一处只花有界配分比。

给定 $T_i=t$ 的单点平均公式见[根的配对](../neutrality/thermal.md#边界密度)，这时 $a_i$ 条件分布为 $\operatorname{Beta}(1+t,\alpha-1)$，因为本处 $X$ 在活动平面。特别 $a_i$ 的边缘密度在零处为 $(\alpha-1)\Pr_h(T_i=0)$。对一维密度乘 $(1-a_i)$ 后在 $a_i$ 上分部，得
$$
       E_h[(1-a_i) B_i^h(a)-(1-a_i) B_i^Q(1-a)]
                           =(\alpha-1)\Pr_h(T_i>0),
$$
其中 $B_i^Q(b)=\partial_{b_i}\log Z_Q(b)$。上端消失，即使三分量先验在上端发散。另一方面 $E_h[a_i B_i^h+(1-a_i) B_i^Q]$ 就是三倍 $\beta$ 乘最近邻点积再加 $h M_L/2$。相加并减掉零场值得 (1)。与[原垂直圆周式 (3)](../neutrality/thermal.md#两个温度条件)相加整理，还得到
$$
       E_h G_h(a_i)+D
                = E_h T_i+(\alpha-1)\Pr_h(T_i>0),                  \tag{2}
$$
右端只读根场路，$D$ 是该处横向圆周的平均导数损失。

## 按全部实场路数分辨一侧增益

置 $p_t=\Pr_h(T_i=t)$，$b_t=(\alpha)_t/t!$，$F(z)=\sum_{t\ge0} b_t p_t z^t$。给无量纲的根星参数 $\lambda$，只把该根普通入射键和本点实场乘 $\sqrt\lambda$。写
$$
           r_t=\left.\partial_\lambda\log(Z_h^\lambda p_t^\lambda)
                         \right|_{\lambda=1},
              \qquad r_*=3\beta E_0(s_0\cdot s_{e_1}).
$$
$Z_h^\lambda$ 是整图配分，只对 $p_t>0$ 定义 $r_t$。有
$$
      \boxed{\quad
       F(z)G_h(z)=(1-z)F'(z)
                     +\sum_t b_t p_t z^t (r_t-r_*) .
                          \quad}                                   \tag{3}
$$
为证，根用实际长度 $\sqrt\lambda$。固定该根**实际被动平方** $b=1-z$，活动平方为 $\lambda-b$。根的先验对 $db$ 的密度正比于 $\lambda^{1-\alpha} b^{\alpha-2}$。$a_i$ 的归一化自变量则为 $1-b/\lambda$。因此未归一边缘密度在减掉先验之后为
$$
        Z_h^\lambda\sum_t b_t p_t^\lambda(1-b/\lambda)^t .
$$
在 $\lambda=1$ 的对数导数即 $E_h[B_i^h(a)\mid a_i=z]$，因为固定 $b$ 后只有活动平方发生变化。直接微分便得 (3)，可先在 $0<z<1$ 上做，端点由有限图阶乘尾延拓。

这里 $r_0$ 是把根固定在垂直场方向后的半星能量，$r_0\le r_*$。由[实际荷系数 (1)](../neutrality/coefficient.md#根处系数)及[根星缩放的严格差](../neutrality/interlace.md)，成立
$$
             c t\le r_t-r_0\le t\qquad(t\ge1)
$$
下界的适用域取 $0<\beta\le b$、$m_*(b)=0$、$0<h\le1$、充分大周期，常数可依赖 $b$。上界适用任意温度。式 (3) 将这些实场系数与各 $z$ 上非负的活动条件导数放在同一个幂级数恒等式中。

## 温度检验

设 $J$ 为正紧段。若有 $w_h\ge0$，$\sup_h\int_J w_h<\infty$，沿一列 $h\downarrow0$ 对各充分大偶周期和几乎处处 $\beta\in J$ 有
$$
        E_h G_h(a_i)\ge
             (\alpha-1)\Pr_h(T_i>0)-w_h(\beta) h M_L ,
                                                                    \tag{4}
$$
则在该段上任何有序点右方仍有序。确实 (1) 给 $\beta\partial_\beta\log P_L\ge-1-2w_h$，用 $hM_L\le2P_L$。在紧段积分，先取体极限，再沿所给场列送零即可。

若在低磁化区域将 (4) 右端再增加 $c h M_L(M_L/h)^\eta$，固定 $c,\eta>0$，则可同时传递发散点。这里把低磁化区域限定在
$$
     M_L\le h^\epsilon,\qquad M_L/h\ge C_0,\qquad
                    0<\epsilon<1/d,\quad d>135/7
$$
即可。令 $u=P_L/h^2$，则该范围内 $\beta u'\ge c u^{1+\eta}-(1+2w_h)u$，且 $u\le M_L/h\le 2u$。若定点 $\beta_0\in\mathcal D_N$，先取小场使初值任意大，之后再取充分大周期。初值发散用[真实弱场下界](../disorder/average.md)或直接用割线。按 (4) 的积分下界，$u$ 在其右侧直到段末始终高于门槛。乘积分因子消去负线性项后，由于该因子有统一上下界，只能在任意短距离内离开低磁化区域。此时 $P_L/h\ge h^\epsilon/2$，按 (4) 继续向右，得到在每个 $\beta>\beta_0$ 处 $P_L/h\ge c' h^\epsilon$。送体积极限，若目标点 $m_*=0$ 则与[实场上界 (2)](../anisotropy/combine.md)矛盾。本页尚未证 (4) 或低磁化加强。
