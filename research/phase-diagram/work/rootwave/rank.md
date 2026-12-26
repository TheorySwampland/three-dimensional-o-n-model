# 任意次线性根序号都能分辨三个区域

研究推导，待复核。沿用[实场增压与有限盒](pressure.md)的三维偶环面，$N\ge2$ 固定，$V=L^3$，$r_{a,L}$ 为齐次场的第 $a$ 个正虚根模长。选任意确定的正整数列 $a=a(L)=o(V)$，不必趋于无穷。$j_a$ 是单点第一分量特征函数的第 $a$ 个正零点。令 $D=D_N(L)$ 如所引页。

## 三种区域

对每个固定温度，
$$
   \boxed{\quad
      \frac{j_a}{V r_{a,L}}\longrightarrow m_*(\beta),
      \qquad
      r_{a,L}\to0\ \Longleftrightarrow\ \beta\in\mathcal D_N.
       \quad}                                                       \tag{1}
$$
更准确地，$m_*(\beta)>0$ 时 $r_{a,L}\sim j_a/(V m_*)$。$\beta\notin\mathcal D_N$ 时 $\inf_L r_{a,L}>0$。若 $m_*=0$ 且 $\beta\in\mathcal D_N$，$a/V\ll r_{a,L}\ll1$，两个比值都严格发散。给出后一情形的幂次。取任一可用的 $\alpha>0$ 使 $P(h)\le C h^{1+\alpha}$，例如[弱场幂界](../sampling/sparse.md)中的选择。写
$$
        \vartheta=\frac{\alpha}{1+\alpha},\quad
        w=\max(a/V,D/L^2),\quad p=16/11,\quad
        b=\frac{2-p}{p(1-\alpha)} .
$$
在这一情形 $\alpha\le p-1$，且
$$
       \boxed{\qquad
          c(a/V)\,w^{-\vartheta}\ \le\ r_{a,L}\ \le\ C w^b .
        \qquad}                                                      \tag{2}
$$
若有更好的下界 $P(h)\ge c h^{p}$，$1<p<2$，可用相应 $b$。对首根另有[更强的上界](scale.md)。这里的好处是可同时用任意 $a=o(V)$，包括数目远大于面积阶的根。特别 $\beta\in\mathcal D_N$ 当且仅当极限根分布在零点的每个邻域有正密度的根，这里的密度按体积计。

## 有序时的所有前段

先取 $a\to\infty$。对于任意 $h=h(L)\to0$ 且 $Vh\to\infty$，
$$
             \frac{P_L(h)}h\to m,\qquad M_L(h)\to m .
                                                                    \tag{3}
$$
第一式上界以任一固定 $t>0$ 的 $P_L(t)/t$ 夹住后送 $t\downarrow0$。下界在 $m>0$ 来自[全盒球面极限](../../../ising-to-o-n/work/phase-diagram/loop.md)，因为零场平均第一分量大于 $m-\varepsilon$ 的概率有固定正下界。$m=0$ 时无需下界。第二式由凸性取 $h/2,2h$ 的割线。由紧性和磁化连续性，两式在每个正紧区间上一致，允许 $\beta_L\to\beta$。

令 $\sigma_L=(Vh)^{-1}\sum_b\delta_{r_{b,L}/h}$，按 Lee–Yang 乘积取导数即得对每个 $s>0$，
$$
            2s\int\frac{d\sigma_L(x)}{x^2+s^2}=M_L(s h)\to m .
$$
这些式子确定了 $\sigma_L$ 在有界区间上的极限 $m\,dx/\pi$。确实 $M_L(s h)\le1$ 给 $\sigma_L([0,s])\le s$，故尾部对任一上述核一致可积。对任一局部弱极限，以 $x^2$ 作变量即得 Stieltjes 变换，唯一性也可将系数 $(1+x^2)^{-1}$ 乘到测度上，在 $s=1$ 附近展开，得到有界区间内 $1/(1+x^2)$ 的全部矩。直接积分检验常密度即得。

取 $h=a/V$，有序时在 $s$ 略小于和略大于 $\pi/m$ 两点比较根数，得到 $V r_{a,L}/a\to\pi/m$。$m=0$ 时对每个固定 $s$ 均不足 $a$ 个，故 $V r_{a,L}/a\to\infty$。单点 $j_a/a\to\pi$ 也可用同一证明，只把 $h\to0,Vh\to\infty$ 换成单点 $V=1,h\to\infty$，单点磁化趋于一。当 $a$ 有界，用全盒球面极限在复紧集的收敛及小圆周数根。合用两种子列即得 (1) 第一式。

## 零磁化下的上、下界

若 $\beta\notin\mathcal D_N$，直接用[周期无零区](../disorder/stable.md)。在零磁化周期发散点，由[实际小场下界](../disorder/average.md)得 $P(h)\ge c h^p$。下界是[实场根数 (5)](pressure.md#零磁化点的整盒磁矩和根数)的两段合并。为证上界，取足够大的固定 $C_0$ 和 $t=C_0 w^{1/p}$。由[周期增压 (1)](pressure.md#全温度的实场)，
$$
         t M_L(t)\ge P_L(t)\ge c t^p\ge 4a/V .
$$
令 $u=C_1 t^{(2-p)/(1-\alpha)}$，常数 $C_1$ 充分大。因 $\alpha\le p-1$，有 $u\ge t$ 且 $u^{1+\alpha}\gtrsim w$，故 $P_L(u)\le C u^{1+\alpha}$。对 $t M_L(t)$ 中 $r_{j,L}>u$ 的部分有
$$
    \frac{2}{V}\sum_{r_{j,L}>u}\frac{t^2}{t^2+r_{j,L}^2}
            \le \frac{4t^2}{u^2} P_L(u)
            \le C t^2 u^{\alpha-1}\le c t^p/2 .
$$
其余各根最多付 $2/V$，故至少 $a$ 个根不超过 $u$，得 (2)。同一证明也允许 $a=\lfloor\varepsilon V\rfloor$，只须 $\varepsilon>0$ 固定充分小。若要直接定义极限根分布，在正实场固定 $h$，以 $V^{-1}$ 归一后同样使用上节的 Stieltjes 唯一性与尾界即可。

## 对有限右端的检验

取有序分支内 $\beta_0$ 及该分支的有限右端 $\beta_1$。$a/V=o(1)$ 时，(1) 与 (2) 给
$$
    \int_{\beta_0}^{\beta_1}
                \partial_\beta\log r_{a,L}(\beta)\,d\beta
                     \ge\vartheta\log(1/w)-C .
                                                                    \tag{4}
$$
特别 $a\le L D$ 时，右端为 $2\vartheta\log L-O(\log\log L)$。积分沿每个固定盒的同一根作，由[连通图的单根性](../../../ising-to-o-n/work/phase-diagram/simple.md)没有换根项。还可在被积函数中只保留根在
$$
          (a/V)\,[w^{-\vartheta_1},\,w^{-\vartheta_2}],
               \qquad 0<\vartheta_1<\vartheta_2<\vartheta
$$
内的温度，下界相应换成 $(\vartheta_2-\vartheta_1)\log(1/w)$。这是将对数截断到所写区间再积分得到的等式。这样实际首根的反向估计只须覆盖一个中间尺度，允许有 $o(\log(1/w))$ 的累计损失。还没有证明这一单侧界。
