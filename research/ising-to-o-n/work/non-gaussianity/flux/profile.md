# 以紧化角流谱上的对数矩替代幂历史

**研究推导，待复核。** 在[逐个磁原子](spectrum.md)的格点及磁场假设下，以下只给当前列的横向谱界
$$
                    \limsup_R R c(1/R)<\infty .
$$
用[任意分量角流矩阵](../../../../phase-diagram/work/neutrality/edge.md)的固定低质量测度 $\sigma$。在紧化的质量半轴 $[0,\infty]$ 上取共同子列
$$
       \nu_R(dM)=\frac R{1+M^2}\,\sigma(d(M/R))
              \ \Longrightarrow\ \nu_*
$$
其中 $\sigma(d(M/R))$ 表推前。记 $\rho=(1+M^2)\nu_*$ 于有限轴，$c_\infty=\nu_*(\{\infty\})$。这些有限测度确有子列极限，因为
$$
        R c(u/R)\to \mathcal C(u)=
           c_\infty u^2+
              \int_{[0,\infty)}\frac{u^2}{u^2+M^2}\,d\rho(M),
                    \qquad u>0.                                   \tag{1}
$$
确实原轴上 $2-2\cos(u/R)$ 换为 $u^2/R^2$ 只有一致相对误差 $O_u(R^{-2})$，一以上的原格质量对左边只给 $O_u(R^{-1})$。先取 $u=1$ 得总质量有界，再对每个固定 $u$ 取限。$\rho$ 恰为[正时间法向谱](../frequency/mass.md#法向分量)，直接在所引全分量公式中令距离为 $tR$ 乘 $R^4$ 可见，无穷远端不进入。

置
$$
      W(x)=[1+\log(1+x)]^2[1+\log(1+\log(1+x))]^2 .
$$
若某一份 $\nu_*$ 满足
$$
                c_\infty=0,\qquad
                \int_{[0,\infty)} W(M)\,d\nu_*(M)<\infty ,
                                                                    \tag{2}
$$
则 $\sum_{m\in\operatorname{supp}\mu}(1+m)^{-1}<\infty$，而且[逐质量谱下界 (3)](spectrum.md#结论)在当前磁场子列的每份角流谱上都成立，包括其它未给出 (2) 的聚点。

事实上，由固定低质量表示及 $\nu_R$ 质量有界，对 $1\le n\le R$ 有
$$
     n^4 C_J(n)
          \le C n \int(1+nr)e^{-nr}\,d\sigma(r)+C
          \le C R/n .
$$
末步用 $\sup_{M\ge0}(1+M^2)(1+nM/R)e^{-nM/R}\lesssim (R/n)^2$。故在有互异支撑点的倒数和以后，[逐原子推导](spectrum.md#结论)可用历史指数一。

为取得倒数和，仅在满足 (2) 的进一步子列上使用[近线性计数](count.md)。由 $U(1/u)=\mathcal C(u)/u\lesssim u$ 于 $u\ge1$，按 $1+m$ 的二进档求和，得
$$
 \begin{aligned}
  \sum_{m\in\operatorname{supp}\mu}\frac1{1+m}
    &\lesssim 1+\sum_{j\ge1}
              j[1+\log(1+j)]^2\,4^{-j}\mathcal C(2^j)\\
    &\lesssim 1+\int_{[0,\infty)} W(M)\,d\nu_*(M).
 \end{aligned}
$$
代入 (1)，被积项中的 $4^{-j}\mathcal C(2^j)$ 只需用乘子 $(1+M^2)/(4^j+M^2)$。在 $2^j\le1+M$ 时它至多一，在更大处几何下降。由 (2) 即得所需结论。

这里要求对数矩的是角流的弱极限，不要求原格紧化测度的加权质量一致可积。若投影到单个质量时已有倒数和，(2) 也可直接省去。
