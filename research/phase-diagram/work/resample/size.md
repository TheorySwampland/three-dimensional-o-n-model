# 标记所见同一根簇的格点体积

研究推导，待复核。沿用[喷洒图](spray.md)与[两大簇的近距离估计](near.md)，$N=2,3$，$\beta\in\mathcal D_N$，$m_*(\beta)=0$。记原模型单轴二点为 $K(x,y)=G(x-y)/N$，
$$
        X_R=\sum_{x\in Q_R}G(x),\qquad
        B_R=1+\sum_{j=1}^{4R}G(j e_1).
$$
$B_R\le C\log(2+R)$，对 XY 由[轴向严格幂](../xy/endpoint.md)可去掉对数。给每个位置独立地以概率 $1-e^{-1/n}$ 作标记，$A$ 是含标记的喷洒簇的并，$q=\Pr(0\in A)$。记 $\mathbb E^*_{s,n}$ 为条件于 $0\in A$ 的期望，即以 $w_{1/n}(C_0)/q$ 作密度。$C_0$ 是喷洒图中原点所在的簇，不要求经过体积筛选。

## 结论

存在 $\delta>0$，对几乎每个固定 $0<s<1$，所有 $n\ge2$ 及所有整数 $1\le R\le n^\delta$，
$$
       \boxed{\qquad
       \mathbb E^*_{s,n}\frac1{|C_0\cap Q_R|}
                    \le C_s \frac{\log^3(2n)\sqrt{B_R}}
                                      {\sqrt R\,X_R}.
       \qquad}                                                       \tag{1}
$$
例如在任意固定的多项式子尺度 $R=\lfloor n^u\rfloor$、$0<u\le\delta$，标记所见根簇以趋一概率满足
$$
        |C_0\cap Q_R|\ge
                   \frac{\sqrt R\,X_R}{\log^4(2n)\sqrt{B_R}} .
$$
这给出至少 $R^{3/2-o(1)}$ 的下界，见[近线性尺度计数](../../../ising-to-o-n/work/periodic-threshold/chord.md#结论)。在 XY 的假设开温带内，由[倒数和下界](../../../ising-to-o-n/work/infrared/inverse.md#结论)，相应得到至少 $R^{2-o(1)}$。起点按含标记条件化，不是说原图每个固定根都有这样大的簇。

## 允许随已接通集选磁窗

对非空有限集 $E$，记
$$
 \mathfrak c(E)=\max_{\substack{g\ge0,\ \operatorname{supp} g\subset E\\
                                       g\ne0}}
                 \frac{\sum g_i}{\sqrt{K(g,g)}} ,
                  \qquad \mathfrak c(\varnothing)=0 .
$$
在有限周期盒先用相应周期核定义这些量。对所有能内嵌 $Q_{2R}$ 的 $R$，
$$
       \frac{X_R}{R^3}\mathbb E\mathfrak c(A\cap Q_R)
                 \le C(\partial_s q+q).                            \tag{2}
$$
确实，对任一个 $x\in Q_{2R}$ 作[单根微分](spray.md#一个依赖实际记录律的微分界)，再给 $x\in A$ 的事件补回至多 $q$。由[磁窗下界](spray.md#用原模型二点或独立簇下估)，任给非负 $g$ 支撑在 $A\cap Q_R$ 且 $K(g,g)=1$，
$$
        \partial_s q+ C q\ge c\,\mathbb E K(x,g).
$$
$g$ 可以看到 $A$ 再选，空集取零，$x\in A$ 时的补偿也够用，因为 $K(x,g)\le1$。选择达到 $\mathfrak c$ 的向量，求和 $x\in Q_{2R}$，每个支撑点至少给 $X_R/N$，即证 (2)。

对任何有限多个 $R$，先取 (2) 左端除以 $q$ 后的最大值，再积分 $0<s<1$。用 $q\ge 1-e^{-1/n}$ 得上界 $C\log(2n)$。固定 $n$、固定观察窗的标记集分布能传到体极限，因为探索至半径 $l$ 的簇若仍未读完，未中标的条件概率至多 $e^{-l/n}$。核和有限集上的 $\mathfrak c$ 也收敛，后者可将 $\sum_i g_i$ 归一为一，分母一致离零。因此送体极限后可对全部 $R$ 取上确界。取 $n=2^j$，再除以 $(1+j)^3$ 求和，对几乎每个 $s$，
$$
            \mathbb E\mathfrak c(A\cap Q_R)
                    \le C_s q\,\frac{R^3\log^3(2n)}{X_R}           \tag{3}
$$
对所有二进 $n$ 和所有 $R$ 同时成立。

## 同一簇的穿出

若 $A$ 中一条簇由 $Q_{\lfloor R/2\rfloor}$ 穿到 $Q_R$ 的外侧，就在各个中间最大范数层上各有一点。令 $g$ 在这些所选点上为一，其余为零。由[轴向比较 (3)](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)，相距 $j$ 层的两点的 $G$ 至多为 $G(j e_1)$，故
$$
           \mathfrak c(A\cap Q_R)\ge c\sqrt{R/B_R}.
$$
于是 (3) 给这种穿出事件概率的上界 $C_s q R^{5/2}\sqrt{B_R}\log^3(2n)/X_R$。由[零磁化的盒和上界](../../../ising-to-o-n/work/continuity/endpoint.md) 和同一轴向比较有 $X_R\le CR^2$、$B_R\le C\log(2+R)$。

记 $\mathcal E_R(x)$ 为 $x\in A$、$C_x$ 穿出 $x+Q_{2R}$ 且 $x+Q_{2R}$ 内没有别的中标簇。对一张固定图及标记，
$$
 \sum_{x\in Q_{\lfloor R/2\rfloor}}
             \frac{\mathbf1_{\mathcal E_R(x)}}{|C_x\cap(x+Q_{2R})|}
    \le \mathbf1_{\{\text{有中标簇从 }Q_{\lfloor R/2\rfloor}
                              \text{ 穿出 }Q_R\}} .
$$
若有一项非零，则该项的簇含所有参与求和的中标点，分母至少为这些点的总数。取期望并用平移不变性，得到 (1) 在 $2R$ 处、只取 $\mathcal E_R(0)$ 部分的界。这里用 $X_{2R}\le C X_R$，由轴向比较及 $R^3G(R e_1)\le C X_R$ 得到。

## 付掉两种失败

若中标的原点簇未穿出 $Q_{2R}$，则大小至多 $C R^3$。由[随机钉扎下界](pin.md#每个无磁化发散点)，在偏置律下这一项的概率至多
$$
                       C_s R^3 n^{-(1-\eta_N)} .
$$
若 $Q_{2R}$ 内另有中标簇，对全部 $y\in Q_{2R}$ 用[移位式 (7)](near.md#并簇和温度积分)求和。故该项在偏置律下的概率，对 $0<s<1$ 积分至多
$$
                       C R^{9+3k}\log(2n)/n ,
$$
其中 $k$ 是[局部割半径](near.md#局部割的下界)中的常数。一次取到 $R=\lceil n^\delta\rceil$，两种失败的概率上界对更小半径均有效。选 $\delta>0$ 使 $(9+3k)\delta<1/2$、$3\delta<1/2-\eta_N$ 且 $(5/2)\delta<1/4$。在二进 $n$ 上，第二项乘 $n^{1/4}$ 后的积分仍可和。于是对几乎每个 $s$，两项在所有所需半径上都是 $O_s(n^{-1/4})$，可由 (1) 的右端吸收。奇数半径用前一偶数半径，$R=1$ 直接。最后相邻二进 $n$ 的偏置密度互相在固定常数倍内，必要时取更大的二进值，即得全部 $n$ 的结论。
