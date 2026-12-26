# 一次项生成元的两端谱传输

**条件定理，研究推导待复核。** 取[有界相位试验](pulse.md)的 W 及 $H=P_u,\ p=P_v,\ Q=P_{y^2},\ G_t=e^{itD}$，$T_r=e^{irH}$。另设角向一次项有[自伴核心](../modulus/sum.md#附加的算子条件)且在 $\mathcal D$ 上有算子表示，$Z_t$ 双向保持 $\operatorname{Dom}\sqrt H$，紧时间段有统一图界。由[有限相对界](../weakform/operator.md#两个结论)及[物理图界](../weakform/energy.md)可得这些条件。令
$$
        Z_t=e^{-itA}
$$
为[含零端的角向群](../modulus/criterion.md#同一个楔自同构群)，$\sigma=\pm1$，记 $E^\sigma_N=\mathbf1_{(N,\infty)}(\sigma A)$。

## 判据

若有一枚物理测试使 $\sigma(H[\xi]-\mathcal R(\xi))>0$，则对每个 $r>0$ 及任意 $N>0$ 有
$$
      \boxed{\qquad
             \|E^\sigma_N T_r E^{-\sigma}_N\|=1.
              \qquad}                                              \tag{1}
$$
这里**只用一个固定的算子 $A$**。故若上式左侧在一对 $N,r$ 处严格小于一，则 $\sigma=+1$ 时 W 给全阶磁共形，$\sigma=-1$ 时再加[二进压强前缀均值界](../entropy/mean.md)也给共形。后者使用[单向收缩的逐窗比较](row.md)，前者用[曲率下界](curvature.md)。

在[质量重数空间](../atlas/causal.md#三种半径) $\mathcal K$ 上，以 $A_*$ 记去掉 $p,k$ 后的 $A$，用 $E_{*,N}^\sigma$ 表相同的谱投影。(1) 等价于
$$
             \|E^\sigma_{*,N}e^{i\mathsf M^2}E^{-\sigma}_{*,N}\|=1 .
                                                                    \tag{2}
$$
因为 $T_r$ 在固定 $p,k$ 的纤维上除标量相位外为 $e^{ir\mathsf M^2/(4p)}$，而 $S_t$ 与 $A_*$ 交换且可将该正系数变为一。特别若在任意有限阈值上 (2) 中的算子本质范数小于一，也足够。因为在其两端再乘更远的谱投影，任意紧算子的相应范数趋于零。这并未由角向形式的一阶界证明所需的传输缺口。

## 零时刻的特征函数

取[配平所用的光滑向量](pulse.md#先取得一份均值严格移动的向量)，为区分记号，此处记该页的数值为
$$
          a(\xi)=\langle\xi,D\xi\rangle-L[\xi],\qquad
             L[\xi]=\tfrac12(H_+[\xi]-H_-[\xi]).
$$
对这样的向量及其 $T_r$ 平移均有
$$
       \langle\xi,Z_t\xi\rangle=1-it a(\xi)+o(t)
                  \qquad(t\to0,\ \|\xi\|=1).                       \tag{3}
$$
这里不必断言 $\xi\in\operatorname{Dom}A$。

确实 $p$ 支在正紧段时，$G_t Z_t$ 在横向重心上作伸缩，在质量空间作[径向伸缩](drift.md#径向一次项)。在 $\operatorname{Dom}\sqrt H\cap\operatorname{Dom}\sqrt Q$ 上后者满足该处 (4) 的弱导数公式。只需双向图界及一次项实现，无须严格的收缩率。横向伸缩亦有弱导数，因该图域控制 $Y\xi$ 和 $k\xi$，生成元 $(Yk+kY)/2$ 的形式（按所用 Fourier 号取相应符号）在共同图域连续。可先在光滑紧支函数上积分微分式，再在图域取极限，伸缩群在紧时间段上一致有界。两部分和就是 $L$，由 $Q=p(Y^2+R^2)$ 分两份展开相位即可。于是
$$
           \langle\xi,G_t Z_t\xi\rangle=1+itL[\xi]+o(t).
$$
再将 $G_{-t}$ 移入第一槽，用 $\xi\in\operatorname{Dom}D$ 得 (3)。

## 复制到两端

按[镜像配平](pulse.md#镜像配平)取 $v=\xi\otimes JT_r\xi$，令 $v'=T_r^{\otimes2}v$。在 $v,v'$ 上由 (3) 及 $J A J=-A$，$Z_t^{\otimes2}$ 的期望依次为
$$
                    1+it\sigma\alpha+o(t),\qquad
                    1-it\sigma\alpha+o(t),\qquad \alpha>0 .
$$
取 $n$ 份并以 $t/n$ 代入，得到两端的 $A$ 总和除以 $n$ 的谱律分别弱趋于 $-\sigma\alpha$ 和 $\sigma\alpha$ 的点质量。这里只用特征函数的连续性定理，不用 $A$ 的二阶矩。

在两端各以连续函数取 $\sigma A/n$ 在 $\pm\alpha$ 附近的截断，支在离开零的相应半轴。用[光向复制](pair.md#算子词的复制)把这两个截断夹住 $T_r$ 的范数下界传到单份。$n$ 充分大时，单份两个截断的支撑分别落在 (1) 的两端内。所得下界趋于一，证明 (1)。
