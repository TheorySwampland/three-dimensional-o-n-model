# 条件角二点的负矩也保留真实二点的衰减幂

研究推导，待复核。取[两平面温带 (A)](interior.md#结论)，$q\in(0,q_*)$ 满足[全部正矩](upper.md)和[真实中性响应](budget.md)。这只舍去零测集。记 $P=\lambda_q$，$C=C^a$ 为给定半径的无场、无易轴、原强度 $\beta$ 的全格自由角差余弦，$A(x,y)=r_xr_y C(x,y)$，$G(y-x)=P A(x,y)$。距离取欧氏范数。

## 结论

存在 $d>0$，使一致于 $R=|y-x|\to\infty$ 有
$$
              \boxed{\qquad
                 P\left(\frac{G(y-x)}{A(x,y)}\right)^d
                                     \le R^{o(1)} .
                  \qquad}                                           \tag{1}
$$
因而 $\log A(x,y)=\log G(y-x)+o(\log R)$ 依概率及任意有限阶平均成立。特别对任一给定的二进远点列，这个结论也几乎必然成立。这里没有把小的负幂直接用于一个大盒内所有点对的并集。

证明只用**一次正倾斜**，将倾斜后大读数的近端改动通过普通表的短连接支付。先有不计真实幂次的粗界，对某一 $0<d_0<1$ 和所有 $i\ne j$，
$$
               P A(i,j)^{-d_0}\le C (1+|i-j|)^2.                    \tag{2}
$$
这是在有限自由角图上用[正矩转负矩 (1)](negative.md#结论)从 $q=0$ 比较到当前 $q$。先送周期极限，必要时截断负幂，再放开自由角图。因 $0<A\le1$，零点参数下的 $d_0$ 次正矩至少是一次矩，后者用[真实两点 (1)、(2)](interior.md#结论)在 $q=0$ 的版本。该处真场为零，不用 $q=0$ 的定量上、下表收敛。

## 倾斜与外部改动

下文 $G$ 略去位移时指 $G(y-x)$。取 $a^-\sim P$，$a^+\sim P'=A(x,y) P/G$。按[改动点耦合](upper.md#全表上倾斜)的单点界有序耦合，不需要在此处再取一点的导数。给定充分大的固定 $B$，在 $D=x+Q_{\lceil R^B\rceil}$ 内的改动点数 $N_D$ 满足
$$
       E N_D\le C\sum_{i\in D}\frac{\operatorname{Cov}_P(A(x,y),a_i)}G
                                   \le C\log^C(2R).                 \tag{3}
$$
末步用[表条件识别 (1)](interior.md#结论)及[温带响应 (5)](budget.md#同时移动有限枚磁腿)，这里 $F=P_x\cdot P_y$。$D$ 外的改动可以无穷多。由[自由截断 (2)](interior.md#结论)且 $dP'/dP\le1/G\le C R^2$，取 $B$ 足够大使
$$
             P'\{ A(x,y)-A_D(x,y)>R^{-5}\}\le R^{-5}.
$$
以下只在 $D$ 的自由角图上改动。

固定 $0<\delta\le1/8$，取 $l=\lfloor R^\delta\rfloor$。由 (3) 及正倾斜本身的定义，
$$
    \Pr\{N_D>R^{\delta/16}\}+\Pr\{A^{a^+}(x,y)<G R^{-\delta/16}\}
                                         \le C_\delta R^{-\delta/32}.
                                                                    \tag{4}
$$
由 $a^+$ 将两端 $x+Q_l,y+Q_l$ 以外的表换回 $a^-$，得到 $w$。证明除去概率至多 $O_\delta(R^{-\delta/32})$ 后，
$$
                                C_D^w(x,y)\ge \tfrac12 G R^{-\delta/16}.
                                                                    \tag{5}
$$

每一星边下降的费用由[两段乘积 (6)](upper.md#改回远处的星边)控制，且各角读数可取在 $a^+$ 的全格图。按该处方式写 $U,V$ 分别为较近和较远因子，$s$ 为较小距离，$t$ 为较大距离。取 $\eta=\delta/32$。除去概率至多 $R^{-3}$ 后，所有候选项均有
$$
                         U\le R^\eta g_q(s),\qquad V\le R^\eta g_q(t).
$$
这是[全部正矩 (1)](upper.md#全表上倾斜)及 Markov，取充分大的固定矩阶，足以支付 $dP'/dP\le C R^2$ 和 $D$ 中 $O(R^{3B})$ 个位置。各距离在 $cR^\delta$ 与 $C R^B$ 间，故其中任意小幂的余量仍可吸收。若 $s\le R/\log^2 R$，则 $t\ge R-s-1$，有 $g_q(t)\le C G$ 且 $g_q(s)\le C R^{-\delta}$。若 $s>R/\log^2 R$，用 $t\ge R/3$ 及轴向对数凸性，有
$$
      g_q(s)\le C R^{-1}\log^2 R,\qquad
      g_q(t)\le g_q(R/3)
         \le g_q(R/6)^{4/5} g_q(R)^{1/5}
         \le C R^{4/5}G.
$$
最后用 $G\ge c R^{-2}$。在后一种情形中，即使 $G$ 只有 $R^{-2}$ 阶且未证明两点有严格大于一次的衰减幂，仍然获得五分之一次的余量。两种上界都使 $R^{\delta/16} U V=o(G R^{-\delta/16})$。合并 (4)、自由图截断及至多 $6N_D$ 条星边，就有 (5)。

## 只付普通表的短程负矩

按[退出两个端盒 (7)](upper.md#改回远处的星边)用于 $D$，由 (5) 必有两处外邻层点 $i,j$ 满足
$$
                          C^{a^-}(i,j)\ge G R^{-5\delta}.
$$
对 $x$ 及其外邻层上的每一 $i$，由 (2)
$$
               P\{A(x,i)<R^{-6\delta/d_0}\}\le C R^{-4\delta}.
$$
$y,j$ 同理。总计只须并 $O(R^{2\delta})$ 处。以[角距离三角式](../resample/mass.md#平移不变态中的轴向距离)在普通表上连接，
$$
      A^{a^-}(x,y)
         \ge A^{a^-}(x,i)\, C^{a^-}(i,j)\, A^{a^-}(j,y).
$$
故对固定 $C_0=6+12/d_0$ 和任意固定 $0<\delta\le1/8$，有
$$
        P\{G/A(x,y)>R^{C_0\delta}\}\le C_\delta R^{-\delta/32}.
                                                                    \tag{6}
$$
不要求 $C_\delta$ 随 $\delta$ 有界。

取 $\delta_j=2^{-j}/8$，$0<d<\min(d_0/4096,1/(128 C_0))$。当 $G/A>R^{C_0\delta_0}$ 时，(2)、(6) 和 Hölder 给 $d$ 次矩在此处的积分至多 $C R^{2d/d_0-\delta_0/64}$。在相邻的 $\delta_{j+1},\delta_j$ 两阈值之间，积分至多为 $C_j R^{C_0 d\delta_j-\delta_{j+1}/32}$。这些指数均为负。只加至任一固定 $J$ 后，对剩余部分用 $R^{C_0 d\delta_J}$ 上估。最后令 $J\to\infty$ 即证 (1)。
