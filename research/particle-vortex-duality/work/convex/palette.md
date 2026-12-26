# 指定局部读数和精确零磁密度的周期表

**研究推导，待复核。** 接[平衡球内的周期数据](balance.md#一份带有局部权的周期数据)。这次在同一张有限表中给定多个局部经验读数，只在整张表的凸组合上要求平均磁通精确为零。全部局部窗口保持各自原方向。

## 结论

固定 $t$，写 $I=\mathfrak I_{t;0,0}$ 为[无源真空的全周期经验率](survey.md#结论)。给定 $I(\nu)<\infty$，$B_\nu=0$。选定有限个实有界 Lipschitz 柱函数 $G_1,\ldots,G_k$，记
$$
                   z=(\nu[G_1],\ldots,\nu[G_k]).
$$
给定 $\eta>0$。可先取 $a_j$ 充分小，再取固定物理胞边长 $D_0\in d\mathbb N$ 充分大。其后对每个充分大的 $h>j$，存在一张有限表，各行是[有三向磁密度的可复制周期数据](../current/cell.md#一份固定的周期数据)。写 $P_i$ 为周期，$\mathcal C_i$ 为数据类，$b_i$ 为磁通密度，$\pi_h$ 为开盒真空常数。置
$$
        c_i
             =\pi_h-P_i^{-3}\log\int_{\mathcal C_i}
                         e^{-\sum_x V_h^\infty(x,Y_h)}\,d\mathrm{vol}.
$$
$P_i$ 可同时取成 $D_0$ 的倍数并超过在固定 $h$ 后的任意下限。各 $|b_i|,|c_i|$ 一致有界，界可依赖 $\eta,\nu$ 和所读函数。

每行有有界向量 $y_i$。具体地，对每个物理 $D_0$ 胞 $C$，令 $U_h(C,Y_h)$ 为 $G_1,\ldots,G_k$ 的**向量**胞作用。它在同一 $a_j$ 网格上带体积元求和，删去胞壁固定宽度边带，热、磁槽均换成[固定高度读数](weighted.md#结论)的极限插入，**不做高斯平滑**。则
$$
  \sup_{Y_h\in\mathcal C_i}
          \left|P_i^{-3}\sum_{C\subset [0,P_i)^3}
                                      U_h(C,Y_h)-y_i\right|\le\eta .
                                                                    \tag{1}
$$
存在一批非负权 $\alpha_i$，使
$$
 \boxed{\quad
   \sum_i\alpha_i=1,\qquad
   \sum_i\alpha_i b_i=0,\qquad
   \left|\sum_i\alpha_i y_i-z\right|\le\eta,\qquad
   \sum_i\alpha_i c_i\le I(\nu)+\eta .
 \quad}                                                             \tag{2}
$$
精确零磁密度将用来在球中拼接而在外部保留真空。对经验读数只要求任意给定的精度。

## 有限个方向

给定 $K>0$，稍后选取。记 $M_0=(\sum_j\|G_j\|_\infty^2)^{1/2}$，取 $S=2K M_0+1$。在 $|s|\le S$ 写
$$
                   p_s(H)=p(t,H,\sum_j s_j G_j)-P(t) .
$$
由[全周期变分式 (4)](affine.md#恒源与指定密度)，
$$
               p_s(H)\ge s\cdot z-I(\nu).
$$
还可取充分大的固定 $T$，使球面 $|H|=T$ 上
$$
                  p_s(H)\ge S M_0+2 \qquad(|s|\le S).
$$
由 $p_s(H)\ge G(t,H)-S M_0$ 和[实恒源二次下界](../insertion/burden.md#结论)即可。这里 $G(t,H)$ 是恒源压强增量。

给定很小的 $\delta>0$，对 $|H|\le T,|s|\le S$ 的任意固定有限网，按每个网点选一行，使
$$
      H\cdot b_i+s\cdot y_i-c_i\ge p_s(H)-\delta,\qquad
                        c_i\ge |b_i|^2/(2C_e)-\delta .             \tag{3}
$$
$|y_i|\le M_0$。具体地，按[周期数据式 (2)](balance.md#一份带有局部权的周期数据)在同一网格、胞及高度中使用 $\sum s_jG_j$，同时保留 $H$ 的恒源项。加上恒源后，[实际高层替换 (1)](weighted.md#结论)仍成立，整数周期在终点完整保留，故定在某一磁密度组时每体积只多 $H\cdot b_i$。
在每个网点的整张表上，额外按 (1) 中的实际向量值分有限格，格宽取小到 $\min(\eta,\delta/(10S))$ 以下，选择配分最大的一类。仍取 $y_i$ 为其中一个向量值。选类所付对数常数除 $P_i^3$ 可任意小。由于平滑前后整个**胞对数作用**一致接近，可以先用平滑作用比较配分，在终点取回未平滑的向量，再读 $s\cdot y_i$。其余损失依次取得足够小即给 (3) 第一式。对同一份数据类不用附加权，按[原子上界和周期选择 (2)](../insertion/laminate.md#一张有限的周期表)有第二式。

式 (3) 给所有行的 $|b_i|$ 及 $|c_i|$ 共同界，只依赖 $S,T,M_0,t$，可对 $\delta<1$ 同时使用。因此将网预先取充分细，在整块参数上有
$$
         \max_i(H\cdot b_i+s\cdot y_i-c_i)\ge p_s(H)-2\delta .
                                                                    \tag{4}
$$
这只用所列界和 $p_s(H)$ 在给定紧集的一致连续性。所有参数先于停止高度选择。

## 约束重心

对每个 $|s|\le S$，式 (4) 左边在 $H=0$ 时至多 $S M_0+\delta$，在 $|H|=T$ 时至少 $S M_0+2-2\delta$。取 $\delta<1/4$，则极小点在球内，其活跃斜率的凸包含零，否则沿严格分离方向下降。由此既得
$$
       \mathcal A=\{\alpha_i\ge0:\sum_i\alpha_i=1,\,
                                       \sum_i\alpha_i b_i=0\}
                         \ne\varnothing ,
$$
也得
$$
    \max_{\alpha\in\mathcal A}
            \big(s\cdot\bar y-\bar c\big)
                    \ge s\cdot z-I(\nu)-2\delta ,                 \tag{5}
$$
其中横线表示按 $\alpha$ 的平均。确实在极小点取一份活跃行的零重心组合，$H$ 项抵消，式 (4) 及 $p_s(H)$ 对 $z$ 的下界即可。

在紧集 $\mathcal A$ 上极小化
$$
                      \bar c+\tfrac K2|\bar y-z|^2.
$$
取极小点，令 $s=K(z-\bar y)$，则 $|s|\le S$。沿任意可行线段取右导数可知这份权达到 (5) 的最大值。代回即得
$$
                  \bar c+K|\bar y-z|^2\le I(\nu)+2\delta .
$$
因 $\bar c\ge-\delta$，预先取 $K>(I(\nu)+1)\eta^{-2}$ 及 $\delta<\min(1/4,\eta/2)$ 即得 (2)。
