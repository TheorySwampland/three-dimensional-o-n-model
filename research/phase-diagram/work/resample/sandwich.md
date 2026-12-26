# 任意递增测试的两块近邻响应都由单点控制

研究推导，待复核。有限无自环简单图，真实等向零场铁磁作用 $\sum_{ij\in E} J_{ij}s_i\cdot s_j$。沿用[两块转动](rotation.md)的 $N=k+l,\ q_i,\ K_{ij},H_{ij},\ T_{ij}=K_{ij}H_{ij},\ \alpha=N/(2kl)$。这里 $J$ 已含逆温度，取 $k,l\in\{1,2\}$。记 $m_n(x)$ 为 $n$ 维单位球面在单轴场 $x$ 下该轴的均值。对任意有界逐点不减的表函数 $F(q)$，置
$$
        C_i=\operatorname{Cov}_\mu(F,q_i),
     \qquad A_{ij}=\operatorname{Cov}_\mu(F,K_{ij}),\qquad
            B_{ij}=-\operatorname{Cov}_\mu(F,H_{ij}).
$$

## 一条边

对任意 $J_{ij}=x>0$，有
$$
 \boxed{\begin{gathered}
       A_{ij}\ \ge\ \frac{g_{ij}}k C_i,\qquad
       B_{ij}\ \ge\ \frac{g_{ij}}l C_i,\qquad
                   g_{ij}=\mathbb E(s_i\cdot s_j),\\
       A_{ij}+B_{ij}\ \le\
          2\alpha\left(\frac1{m_k(x)}+\frac1{m_l(x)}
                                     +\frac2x\right) C_i .
 \end{gathered}}                                                     \tag{1}
$$
同样适用于 $j$。当 $x$ 在给定正紧区间时，
$$
            C_i\asymp C_j\asymp A_{ij}\asymp B_{ij}
$$
的常数不读其它边强、图大小、度数和测试。事实上单边角矩下界给 $K_{ij}\ge m_k(x)q_i q_j/k$。用 $\mu q_i=k/N$ 和表的 FKG 即得 $g_{ij}\ge k m_k(x)/N$。

和[单轴比较](../axis/comparison.md#标量比较)对照，(1) 的圆周块也允许任意递增表函数。所用的转动要求两块在真实等向点。特别地，改变全部实际边强的方向为实表 $\dot J$ 而固定 $F$ 时，
$$
  \left|\frac{d}{dt}\mu_{J+t\dot J}F\bigg|_{t=0}\right|
       \le C\sum_i C_i\sum_{j\sim i}|\dot J_{ij}|,                   \tag{2}
$$
其中只要求被改变的边强在给定正紧区间。此处尚无沿正温度方向的符号。

## 将交叉项改到有利的方向

先取光滑 $F$，写 $F_v=\partial_{q_v}F$。绕第一块和第二块各一根轴作全体同时转动，用[转动分部](rotation.md#对每条真实边的上下界)得到
$$
   \frac{A_{ij}+B_{ij}}2
       =\mu\sum_v F_v K_{iv} H_{jv}
       =\mu\sum_v F_v K_{jv} H_{iv},\qquad
            \mu\sum_v F_v T_{iv}=\alpha C_i .
$$
关键是将前两式的相等也用于 $q_iF$，移去 $q_i$ 的导数。得到
$$
 \begin{aligned}
   \frac{A_{ij}+B_{ij}}2
      &=
     \mu\sum_v F_v\big[(1-q_i)K_{iv}H_{jv}
                          +q_i K_{jv}H_{iv}\big]+R_{ij},\\
   R_{ij}
      &=\mu F\left[\frac{1-q_i}{l} K_{ij}
                                 -\frac{q_i}{k} H_{ij}\right].
 \end{aligned}                                                       \tag{3}
$$
这里 $\mu F[\cdots]$ 表示乘积的期望。两份交叉项分别带有恰好所需的一份长度平方。具体地，单位角点积记为 $G^X$，则
$$
     G^X_{iv}\ge G^X_{ij}G^X_{jv},
      \qquad G^X_{ij}\ge m_k(x\sqrt{q_i q_j})
                                \ge m_k(x)\sqrt{q_i q_j}.
$$
第一式在标量块用 Griffiths。在圆周块
$G^X_{iv}=\langle\cos(\theta_i-\theta_j)\cos(\theta_j-\theta_v)\rangle
-\langle\sin(\theta_i-\theta_j)\sin(\theta_j-\theta_v)\rangle$
的第二项需要注意符号。将 $\theta_j$ 固定为零，余图带同向非负余弦场，第一项用 Ginibre。正弦乘积的期望非正，因为固定余弦后正弦的符号是零场铁磁 Ising，且第二个正弦带负号。第二式用单边图及 $m_k(z)/z$ 不增。第二块同理。所以逐表有
$$
       q_i K_{jv}\le K_{iv}/m_k(x),\qquad
      (1-q_i) H_{jv}\le H_{iv}/m_l(x).
$$
这以 $\alpha C_i(1/m_k(x)+1/m_l(x))$ 控制 (3) 第一项。

## 余项正好带有 Beta 权

给定 $q_i=s$，用 $\mu_s,\operatorname{Cov}_s$ 记条件律和协方差。记 $p_i(s)=\mu_sF$。由全体转动，
$$
   \mu_s K_{ij}=s g_{ij}/k,\qquad
   \mu_s H_{ij}=(1-s)g_{ij}/l .
$$
给定 $q_i$ 后仍有 FKG，$K_{ij}$ 递增而 $H_{ij}$ 递减。因此条件协方差的符号给出 (1) 的两条下界。又 $R_{ij}$ 中的条件均值项相消。由[固定一点后的正分解](../doubling/share.md#一般测试的真实变温)，
$$
 \begin{aligned}
 p_i'(s)&=\mu_s F_i+
        \frac12\sum_{j\sim i}J_{ij}\left[
       \frac{k}{s}\operatorname{Cov}_s(F,K_{ij})
                -\frac{l}{1-s}\operatorname{Cov}_s(F,H_{ij})\right],\\
    \sum_{j\sim i}J_{ij}R_{ij}
       &=\frac2{kl}\int_0^1 s(1-s)\big[p_i'(s)-\mu_s F_i\big]\,d\pi(s)
          =2\alpha C_i-2\mu[T_{ii} F_i].
 \end{aligned}                                                       \tag{4}
$$
这里 $\pi=\mathrm{Beta}(k/2,l/2)$ 是真实的 $q_i$ 边缘律。最后一步用
$(s(1-s)\pi(s))'=(k-Ns)\pi(s)/2$ 的分部公式。特别
$0\le x R_{ij}\le2\alpha C_i$。代回 (3) 即证 (1)。一般递增测试可在方盒内通过正核卷积按 Lebesgue 几乎处处逼近，先将函数用各坐标截到 $[0,1]$ 的方式单调延拓。表律绝对连续，故有界收敛给出 (1) 和 (2)。

式 (4) 比单边上界多留下一份本点显式梯度，还给出
$$
             \sum_{j\sim i}J_{ij}R_{ij}
                    =2\mu\sum_{v\ne i}T_{iv} F_v .
$$
因此在分别估计各条边时，余项只须按其分摊的非对角权支付。它的符号和大小仍未确定 $kA_{ij}-lB_{ij}$ 的方向。
