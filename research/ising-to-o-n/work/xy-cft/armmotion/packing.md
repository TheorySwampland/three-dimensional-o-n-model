# 由另一色选出稀疏同号组后的实际亏损

**原格推导，待复核。** 用[标号回路 (1)](tag.md)和[一圈的混合界 (1)](mixed.md)。这里的疏度对任意子集要求，非只检查原格步或最细档。以下把一次选出的一批全部放在任意多个不同尺度。

## 结论

取[指定回路](mixed.md#结论)的原格、远端 $F$、另一色亏损 $f^\circ_{Y,i}$ 及 $\gamma>1/2$。候选盒 $U_i=x_i+Q_{s_i}$ 在 $Q_R$ 内或以其中一点为中心，$1\le s_i\le vR$，$0<v\le1/128$。对每个二进 $s$，任一半径 $t\ge s$ 盒内有 $s\le s_i<2s$ 的候选中心至多 $C_0(t/s)^2$ 个。取固定 $\delta>0,\ B\ge1,\ 0\le d_*<2\gamma$。对一份样本任选指标集 $I$，要求

* 对每个 $i\in I$ 有 $f_{Y,i}^\circ\ge\delta$。
* 中心距 $l_{ij}\ge A\max(s_i,s_j)$，$i,j\in I,\ i\ne j$。
* 在 $I$ 的中心内任取一批两两相距至少 $u$ 的点，对任一 $t\ge u$，任一半径 $t$ 盒内这批点数至多 $B(t/u)^{d_*}$。

令 $L_I$ 为给定振幅后只在每只 $U_i$ 内要求各自的 $X$ 号全同。不同盒保留不同公号。对任意 $0<\eta<4\gamma-2$，$A$ 足够大时有
$$
          \boxed{\quad
          E\left[\sup_I f_X(L_I,F)\right]\le C v^\eta .
                     \quad}                                       \tag{1}
$$
允许在 $Q_{8R}^c$ 给无号开闭记录，$F$ 取那里的任意一批外端分量。不先指定其正负号。上确界里含空集，故不需要样本总有可用位置。
特别地在[远端有限号的设置](../density/anchor.md#记录)下，对实际 $X$ 号表 $b$ 若 $R_0\ge\delta_1>0$，则均有 $M_X(L_I,F)\ge 1-2 f_X(L_I,F)/\delta_1$。证明同[无号合并估计 (1)](../density/anchor.md#一次无号合并的最大损失)，所有指定号词的傅里叶系数在给 $L_I$ 后按 Griffiths 只会增加。因此 (1) 可直接用于两色的实际号及振幅已全看过后选择的稀疏族。这里只保住了 $L_I$ 的质量，还没有在任意给定的紧集上找到满足疏度的整套覆盖。

## 链的卷积

以下 $0<v<A^{-1}$，否则由一的上盖即可。取
$$
         0<\kappa<\gamma,\qquad
          d_*<2\kappa,\qquad
           p=2\gamma+2\kappa>2+\eta .
$$
在一条[指定回路 (1)](mixed.md#结论)的内根集 $J\subset I$ 中写
$$
       D_{ij}=(s_i s_j/l_{ij}^2)^\kappa,\qquad D_{ii}=0.
$$
对内根的矩阵 $k$，由[串联后的上盖](cycle.md#互离小盒)有 $k_{ij}\le C(s_i s_j/l_{ij}^2)^\gamma$。对不同 $i,j$，
$$
      \sum_{h\in J} k_{ih}D_{hj}\le \tfrac12 D_{ij}               \tag{2}
$$
在 $A$ 足够大时成立。事实上单项除以 $D_{ij}$，由三角式上盖为
$$
     C (s_i s_h/l_{ih}^2)^{\gamma-\kappa}
           \big[(s_h/l_{ih})^{2\kappa}+
                (s_h/l_{hj})^{2\kappa}\big] .
$$
先计第一项。在 $l_{ih}\asymp u$ 上，有
$$
 \sum_{h:\,l_{ih}\asymp u} (s_h/u)^{2\kappa}\le C B A^{-2\kappa}.
$$
只要将 $s_h$ 从 $Cu/A$ 起按二进递减分档，每档中心互距至少 $A$ 倍档宽，由 $d_*<2\kappa$ 求和。再乘 $(s_i/(A u))^{\gamma-\kappa}$ 并对 $u\gtrsim A s_i$ 求和，总和至多 $C B A^{-2\gamma}$。第二项在 $l_{hj}\ge l_{ih}/2$ 时同样。否则 $l_{ih}\asymp l_{ij}$，按 $l_{hj}\asymp u\lesssim l_{ij}$ 分档，用上界 $(u/(A^2 l_{ij}))^{\gamma-\kappa}$ 乘刚才绕 $j$ 的计数，得到同样总和。这证 (2)。
从 $i$ 到 $j$ 的简单链只经过内根时，由 (2) 按链长归纳，总权至多 $C D_{ij}$。只对简单链使用，避免要求 (2) 控制对角。若终点为零根，置 $D_{i0}=(s_i/R)^\kappa$，同一归纳只需上式第一项。内根间的简单链若经过零根，在那里拆为两条。乘积至多 $C D_{i0}D_{j0}\le C'D_{ij}$，因 $l_{ij}\le2R$。于是[指定回路](mixed.md#结论)中 $H$ 的整个乘积至多
$$
                 C^r \left(\frac{\prod_{i\in J}s_i}
                         {R\prod_{j=1}^{r-1}l_{i_j i_{j+1}}}
                             \right)^{2\kappa} .
                                                                    \tag{3}
$$
这里 $r=|J|$。

## 全部访问顺序

固定 $J$。对全部排列把 (3) 相加，至多为
$$
                C_B^r\left(\frac{\prod_{i\in J}s_i}
                         {R\prod_{ij\in\mathcal T}l_{ij}}
                            \right)^{2\kappa} ,                    \tag{4}
$$
$\mathcal T$ 是 $J$ 上的最小生成树。每次找剩余点的最近对，取其中一个点 $x$ 删去，最近距离记 $u_x$。将 $x$ 重新插入任一访问序列，一次插在 $i,j$ 间，距离权的倍率至多为
$$
                 C(l_{ix}^{-2\kappa}+l_{jx}^{-2\kappa}) .
$$
两头的位置只需其中一项。相加时每个点出现至多两次，且剩余点两两 $u_x$ 分开。按疏度在半径 $2^\ell u_x$ 求和得 $C B u_x^{-2\kappa}$。将每个删去点接回最近的剩余点，得一棵生成树。其边长之积至少是最小树的边长之积，因严格递增地换成对数权，最小树仍是最小树。逐次相乘得 (4)。

## 对所有位置及尺度

把[标号回路 (1)](tag.md#一圈标号)逐项放开到所有满足三个条件的 $J$。各 $J$ 在[混合界 (1)](mixed.md#结论)中只需有这一份 $J$ 的所有远端要求。结合 (4)，上确界的期望至多为
$$
      \sum_{r\ge1} C_*^r \sum_{|J|=r}
              \left(\frac{\prod_{i\in J}s_i}
                    {R\prod_{ij\in\mathcal T}l_{ij}}\right)^p .     \tag{5}
$$
此处常数与 $A$ 无关，只要 $A$ 达到 (2) 的门槛。在第二个和中保留逐对距离下界，放掉其余限制。

按[粗到细求和 (3)](../density/forest.md#按粗到细的顺序接回)将每个较细盒接回此前的最近前驱，等尺度取确定次序。因 $l_{ij}$ 已经大于两边尺度，距离不用截断。原最小树换成这棵树至多损失 $C^r$。根位置的和至多
$C v^{p-2}$。固定父点 $i$，子点和满足
$$
          \sum_{\substack{s_j\le s_i\\l_{ij}\ge A s_i}}
                    (s_j/l_{ij})^p
              \le C\sum_{\ell,m\ge0}(2^m A 2^\ell)^{2-p}
              \le C' A^{2-p}
$$
由全体候选的二维计数，$s_j\asymp 2^{-\ell}s_i$，$l_{ij}\asymp 2^m A s_i$。每个集合赋有 $r!$ 种编号，编号的有根树至多 $r^r$ 棵，故 (5) 至多为
$$
           C v^{p-2}\sum_{r\ge1}(C'_* A^{2-p})^{r-1} .
$$
最后才选 $A$ 足够大。由 $p>2+\eta$ 得 (1)。
