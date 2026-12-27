# 任意正标记向相邻点传递

**研究推导，待复核。** 对两块维数 $d,e$ 各为一或二的振幅模型，将格条件的最近邻项保留下来。在任意单点附加因子下，响应的逐边比较只付接收点自己的局部单点费用。下文也用于双本和的滤过，不需要预先固定所读的近点集合。

## 单份振幅

取有限零场铁磁球面图，最大度有界，已连边的耦合在 $[J_-,J_+]\subset(0,\infty)$。写 $r_i=|P_A s_i|^2$，$q_i=r_i-d/N$，各点另乘正因子 $f_i(r_i)$。记 $\pi$ 为新律，$c_i^P=\operatorname{Cov}_\pi(P,q_i)$。$P$ 可取任意给定振幅后条件均值逐点不减的读数，且协方差存在。

若 $\sup f_i/\inf f_i\le L$，则存在 $c=c(L)>0$，只另依赖于维数、度界和耦合界，使
$$
            \boxed{\quad c_i^P\ge c\sum_{j\sim i}c_j^P .\quad}       \tag{1}
$$
不对邻点或其它位置要求相同的 $L$。可先取处处连续的正因子，或对有限可积乘积直接计算。

相对于独立的 $\operatorname{Beta}(d/2,e/2)$ 律，原振幅密度是两个条件角配分的乘积，见[振幅格条件](../../os/vector/cluster.md#振幅单调差与正链权)。设 $Z_A$ 为第一块，边作用为 $J_{ij}\sqrt{r_i r_j}\,\sigma_i\cdot\sigma_j$。在开立方体上，任意两个不同点有 $\partial_{r_i}\partial_{r_j}\log Z_A\ge0$，因为求两次导数时，边作用一次导数的协方差由 Griffiths 或圆周 Ginibre 非负。若为邻点，两次导数打在同一条边还给
$$
   \partial_{r_i}\partial_{r_j}\log Z_A
       \ge \frac{J_{ij}}{4\sqrt{r_i r_j}}
               \langle\sigma_i\cdot\sigma_j\rangle_{A,r}
       \ge c_0>0 .
$$
后一项删去其余边，单边的内积均值除以耦合在 $[0,J_+]$ 上有严格正下界，在零点取连续极限。第二块改用 $1-r$，两次求导符号相消。单点因子不影响上述混合导数。

令 $m_i$ 表给出其余振幅时 $r_i$ 的条件均值。其单点条件密度相对于 Beta 律在两个正常数之间，常数只需 $L$ 及上述参数。确实改变 $r_i$ 只改变角配分中的邻边，故归一化前后的比均有界。因此 $\operatorname{Var}_i r_i\ge c_L>0$。对 $j\ne i$，其余点的单点因子在条件化后消失，
$$
    \partial_{r_j} m_i
        =\operatorname{Cov}_i\big(r_i,\partial_{r_j}\log(Z_A Z_B)\big)
        \ge c_0\mathbf1_{j\sim i}\operatorname{Var}_i r_i .
$$
这由减去相应线性项后仍随 $r_i$ 不减得到。故 $m_i-c\sum_{j\sim i}r_j$ 随其余各点不减。现在以 $P$ 的条件均值代替 $P$。先在单点取协方差得 $c_i^P\ge\operatorname{Cov}_\pi(P,m_i)$，再用全局正关联即得 (1)。

## 两份输入的和

取[双本记号](twinscan.md#先验和速率)，只对 $U=(q+q')/\sqrt2$ 乘逐点的对数凹因子 $g_i(U_i)$。当前点满足 $\sup g_i/\inf g_i\le L$。则
$$
        \boxed{\quad
        a_i^P\ge c\sum_{j\sim i}a_j^P,\qquad
        R_{ik}\ge c\sum_{j\sim i}R_{jk}\qquad(\text{任意 }k).
                 \quad}                                             \tag{2}
$$
事实上用序坐标 $(r,1-r')$。两个因子之间的混合对数导数非负，即由 $g_i$ 的对数凹性得到，也可先作光滑逼近。每枚坐标关于本份邻点的混合下界保持。分别把上节单点论证用于第一份的 $r_i$ 和第二份的 $1-r'_i$，共同测试取 $P^-$ 或 $V_k$，它们给定两份振幅的条件均值都不减。相加后由交换性得 (2)。对读一位时的 $1+\theta\xi_i U_i$，只要 $0<\theta\le1/(2\sqrt2)$ 就可取 $L=3$。

在三维最近邻 $N=3,4$ 的原温度偶周期极限，有限位置及其单点正连续因子和有界局部物理矩可从有限图传递。因此 (1)、(2) 可逐记录应用于本文所用的两振幅报告。局部权界可只在传递路径上使用。沿 $k$ 步最近邻路传递的费用至多 $c^{-k}$，下文取 $0<c<1$。目前这不是尺度无关的比较。
