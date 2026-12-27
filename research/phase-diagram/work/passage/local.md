# 正场下任意半径的角磁词截断

研究推导，待复核。有限图，度数有界，固定半径 $0\le r_i\le1$，$P_i=r_i e^{\mathrm i\theta_i}=X_i+\mathrm i Y_i$，普通角键 $J_{ij}P_i\cdot P_j$，$0\le J_{ij}\le L$，各点同加 $hX_i$，$0<h\le1$。用 $\langle\ \rangle$ 表此图的角期望，记
$$
          m_i=\langle X_i\rangle,\quad
       \mu_i=\langle\cos\theta_i\rangle,\quad K_{ij}=\langle Y_iY_j\rangle .
$$

## 按步数的指数尾

在[真实横向开路](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)中对第二端以 $h$ 求和。由 Ward，所得从 $i$ 至场的总质量为 $m_i$。对任意 $n\ge0$，
$$
   \boxed{\quad
       h\sum_j\int\mathbf1_{\{\text{至少 }n\text{ 步}\}}\,d\mu_{ij,h}
                      \le (1-ch)^n m_i .
       \quad}                                                       \tag{1}
$$
常数只读度界和 $L$。这是带全部实际半径的结论。

确实，在[逐步削弱 (4)](../../../ising-to-o-n/work/lee/transverse.md#有限图证明)两侧乘 $r_i r_j h$ 后求和，写 $r'$ 为只将 $r_i$ 乘 $\sqrt u$，$\mathcal R=Z_{r'}(h)/Z_r(h)$，则
$$
 m_i(r)= \tfrac12 h r_i^2\int_0^1\mathcal R\,du
       +\tfrac12 r_i^2\sum_{y\sim i} J_{iy}
                             \int_0^1 \mathcal R\,m_y(r')\,du .
$$
这两项正是当场终止和先走一步的质量，因继续时原来 $j=i$ 的 $\sqrt u$ 吸入了余端。$\mathcal R$ 在两个正定常数之间。由此 $m_i\le C r_i^2$ 且当场终止至少为 $c h r_i^2$，对任意削弱后仍然成立。对第一步递推即得 (1)，不需要下界 $r_i\gtrsim1$。

## 磁词对边的响应

固定带 $k$ 个实腿的 $F=\prod X_{x_l}$，允许同点重复，$e=ij$。有
$$
    0\le\operatorname{Cov}(F,P_i\cdot P_j)
            \le \sum_{l=1}^k(K_{x_l i}+K_{x_l j}).                   \tag{2}
$$
下界是 Ginibre。上界逐项按实色配对，在 $F$ 的标号与额外两枚标签之间有相配的一项时，先读这条真路。只能是第一色，消去配偶后余端实矩至多一。若没有这样的配对，则从 $F$ 的标号出发的路都配在本组内或接到场。先把它们全部读出，余下的两个实色项合在一起，是**同一张**削弱图的点积。由角 Ginibre 不超过原点积，故与乘积项相减后不能给正贡献。

每枚 $X$ 写成两种角荷后，所有余弦词的协方差非负，因而 $F$ 可换成任意指定正负号的带半径余弦词，右边再乘 $2^k$。在三维格上，删掉离支撑距离至少 $l$ 的边，对任意这样的期望，改动至多为
$$
                        C_{k,L}h^{-1}e^{-chl} .                     \tag{3}
$$
逐条同时插值时，所有改动边在同一参数的和由 (1) 控制，每个点最多计固定次。更大的外图也可以先同时删去公共盒的出边。因此可在任意给定半径表取自由极限，周期上的磁词随表局部收敛也传到同一极限，$l\ge h^{-2}$ 时损失比任何 $h$ 的幂都小。

## 一次场导数

还可反过来把两个普通标签作为一组，把场导数的新标签作为另一组。指定一枚跨组配对以后剩余的是削弱图上的一枚磁腿，由角 Ginibre 不超过原值。因而
$$
 0\le h\partial_h\langle X_i X_j\rangle\le 2m_i m_j,\qquad
 0\le h\partial_h\langle P_i\cdot P_j\rangle\le4m_i m_j .          \tag{4}
$$
第一条用了两次 Ward 行和，第二条由 $2X_iX_j=P_i\cdot P_j+\Re(P_iP_j)$ 和 Ginibre。同理 $0\le h\partial_h m_i\le m_i$。故 $h\partial_h\langle\Re P_i^2\rangle\le4m_i^2$，且一般的 $k$ 腿余弦词在 $h\partial_h$ 下有 $C_k$ 绝对上界。
