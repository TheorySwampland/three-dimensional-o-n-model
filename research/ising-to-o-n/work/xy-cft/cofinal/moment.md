# 预读真角后信息密度的全部矩

**研究推导，待复核。** [既有指数矩](../surplus/seam.md#结论)已更强地给出下式 (1)。这里保留 (2) 的报告构造，支持范围离真角图有一份固定逆幂余量，可同时把剩余信息降到任意逆幂。 在[原格信息密度矩](../guard/tail.md#一次回推已给出高于一阶的矩)的全格自由 XY 设定，预读 $J$ 落在固定张数、固定厚度的 Lipschitz 图上。$P\subset Q_R,\ Q\subset Q_{2R}^c$ 读真角。任给 $1\le a<\infty$，
$$
                  \|i(P:Q\mid s_J)\|_a\le C_a .                   \tag{1}
$$
因此[远端量子测量后的分离 (1)](event.md)可取任意 $0<\beta<1$，常数依赖于 $\beta$。同样[余面纯态熵 (4)](../guard/tail.md#纯态熵的小量)可用任意小于一的正幂。此处的外部条件不含白表。

## 在真角图外做任意多段

存在固定 $\alpha_0,\alpha_1>0$，对任给 $D>0$，当 $N=R/r$ 充分大，$r$ 为二幂且 $R\ge N^{\alpha_0}$，可选一组只读 $U$ 的独立逐点高斯报告 $Y$，使
$$
 \begin{aligned}
        U&\subset Q_{2R}\setminus Q_R,\qquad
        \operatorname{dist}(U,J\cup Q_R)\ge c_D R N^{-\alpha_1},\\
        I(P:Q\mid s_J,Y)&\le C_D N^{-D}.                            \tag{2}
 \end{aligned}
$$
沿用[每道壳按剩余信息计费 (9)–(10)](../twoleg/ramp.md#每道壳按剩余的信息计费)。取 $\alpha_0=1+2\sigma$，$\sigma$ 如[白表计划](../twoleg/design.md#结论与精度)，$\alpha_1=3\beta_0$，$\beta_0$ 为[候选真盒避让指数](../twoleg/ramp.md#辅助报告与一次分隔)。$J$ 的回避和贴边估计按[固定张图的说明](../guard/square.md#先测任意面片后的经典费用)。可取两端为完整表。

取 $n$ 道相接的壳，在第 $j$ 道中部选定全部候选母盒与磁窗的确定范围 $U_j$，离 $J$ 至少 $c_n R N^{-3\beta_0}$。令 $U=\bigcup U_j$，第 $j$ 道仅在 $U_j$ 中加 $t_j L(R,r)/X_R$ 的点精度，$1\le t_j\le2$。所引的 (9) 只在 $U_j$ 用导数下界。更直接地，记 $H_j$ 为真角预读和截至第 $j$ 道的报告，$Z_{j-1}$ 为本壳内侧起线以外的真角，$J_{j-1}=I(P:Z_{j-1}\mid H_{j-1})$。则
$$
              I(P:s_{U_j}\mid H_{j-1})\le J_{j-1}.
$$
信息密度预算用[有白表时的低矩 (2)](../twoleg/ramp.md#两个不含指数极限的局部界)，只付 $N$ 的固定幂。对 $U_j$ 直接用[单次预算 (4)](../twoleg/design.md#结论与精度)，得
$$
          \int_1^2 I(P:\mathcal A_j\mid H_j)\,dt_j
              \le C_{D,n} N^{-\eta} J_{j-1}+C_{D,n} N^{-D},
                                                                    \tag{3}
$$
$\mathcal A_j$ 含真盒计划及其读数，$\eta>0$ 与 $n,D$ 无关。

每道两侧辅助分隔无须 $R$ 超过依赖于 $D$ 的幂次。若 $R$ 大到能取 $N'\asymp N^{c(D)}$ 使 $R/N'$ 为二幂，$R\ge(N')^{1+2\sigma}$，则按原文用一次回推 (4)，令 $c(D)$ 充分大，使底表精度和误差均合要求。否则 $R\le C N^{c(D)(1+2\sigma)}$。此时两侧子间隙各选一层完整分隔面，给精度 $u=N^{b(D)}/X_R$。按[终端只改穿面边](../transmission/notch.md#回推及真端信息上界)，误差至多
$$
             C R^2 u^{-1/2}\le C R^3 N^{-b(D)/2}\le C_D N^{-D}
$$
只须 $b(D)$ 充分大。不论哪种情形，两表精度乘 $X_R$ 至多为 $N$ 的固定幂。因而[两份辅助表 (7)](../twoleg/ramp.md#辅助报告与一次分隔)都能将 $I(P:Z_j\mid H_j,\mathcal A_j)$ 估成 $O_{D,n}(N^{-D})$。这些辅助表不列入 $Y$。由 (3) 得同一 (10)，起始预算由[预读真角的经典上界 (2)](../guard/square.md#先测任意面片后的经典费用)控制。取 $n\eta>D$，逐次积分后选参数即得 (2)。这里 $D$ 固定以后才要求 $N$ 充分大，$\alpha_0,\alpha_1$ 不随它增长。

## 只在正距的真端上使用乘积上盖

$P,s_J$ 与 $s_U$ 有 (2) 的空隙，按[缩小间隙的乘积支配](../transmission/cost.md#只在空隙中付高斯代价)和[全部尺度的压强](bound.md)有某个固定 $b$，使
$$
        P_{P,s_J,s_U}\ \le\ \exp(C_D N^b)\,\mu\otimes\nu .
$$
覆盖 $U$ 的小格块和外层的片数至多是 $N^{\alpha_1}$ 的固定幂，故 $b$ 与 $D$ 无关。若间隙不及格长，$R\le C_D N^{\alpha_1}$，可用有限能量直接上盖。两份参考 $\mu,\nu$ 不要求是真实边缘。在实际律下，改换参考时加上的两个负对数似然比的正尾均至多 $e^{-v}$。又
$$
        i(P:s_U\mid s_J)=i(Ps_J:s_U)-i(s_J:s_U).
$$
最后一项的负尾也至多 $e^{-v}$。因此 $\|(i(P:s_U\mid s_J))_+\|_q\le C_{q,D} N^b$ 对任意有限 $q\ge1$ 成立。

照[原格信息密度链式](../guard/tail.md#一次回推已给出高于一阶的矩)，令 $i=i(P:Q\mid s_J)$。在实际联合样本中
$$
 i\le i(P:s_U\mid s_J)_+
           +i(P:s_U\mid s_J,Y)_-
           +i(P:Q\mid s_J,Y)_+
           +i(P:Y\mid s_J,Q)_- .
$$
两项负部有统一指数尾。余下第三项按 (2) 及 Pinsker 的一阶矩至多 $C_D N^{-D/2}$。因而对 $t\ge1$，
$$
            \Pr\{i>t\}
                 \le C_{q,D}(N^b/t)^q+C_D N^{-D/2}/t .            \tag{4}
$$
取 $N$ 在 $[t^\epsilon,2t^\epsilon]$ 使 $R/N$ 为二幂，$\epsilon>0$ 固定到 $b\epsilon<1/2$ 且 $2\alpha_0\epsilon<1$。若 $R<N^{\alpha_0}$，删去 $Q_R$ 的穿面边，给定 $s_J$ 以后两侧即独立。恢复边给 $i\le C R^2<t$ 对充分大 $t$ 成立。其余情形在 (4) 取 $q,D$ 足够大便给任意预定尾幂，积分得 (1)。无限点表按[原格信息密度矩](../guard/tail.md)的相同截断和条件鞅极限通过。

两端有固定比例间隙且一端在有界框内时，逐块展开，预读及此前的块只要仍落在固定张数的图内，就得相同的任意阶矩乘块数。代入[谱估计 (3)](event.md#量子项直接截谱)即得开头的两个推论。
