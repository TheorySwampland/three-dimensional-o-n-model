# 逐层细格上的三阶校正张量

**研究推导，待复核。** 在[各槽按自己的深度取频带](stratum.md)的条件下，除了 Appell 表，也可以只在生成函数中扣除头三阶累积量。四阶起的剩余部分保留了完整的 Hilbert–Schmidt 估计。以下结论不包括粗格槽。

## 设定与结论

采用[移动面估计](stratum.md#结论)的三维最近邻铁磁球面、$N=3,4$、周期端点、二荷纪录、$Q=q/\sqrt Y$ 和实际历史。令
$$
             V_s(z)=\log E_s e^{z\cdot Q},\quad
             K_{j,s}=\nabla^j V_s(0),\qquad
             P_s(z)=\sum_{j=1}^3
                   \frac{\langle K_{j,s},z^{\otimes j}\rangle}{j!}.
$$
假设取给定实际历史后的 $a$ 份独立副本之和 $U$，$a\ge1$。定义
$$
        \mathcal W_L^{[a]}=
                  \left.\nabla_z^{\otimes L} e^{z\cdot U-a P_s(z)}
                              \right|_{z=0} .
$$
特别 $\mathcal W_L=\mathcal W_L^{[1]}$，且 $E_s\mathcal W_L$ 是 $e^{V_s-P_s}$ 在零处的相应导数。每个槽限到距离 $W_i\le x-t(s)\le2W_i$ 处，$n_i=R/W_i\ge n_0$，$d_i\le W_i n_i^{-\epsilon}$，投影 $H=\bigotimes_i(1-P_{d_i})$ 同所引证明。在系数表中 $P_{d_i}$ 指奇偶类上的多项式空间投影，在指数中 $P_s(z)$ 始终是校正用的三次式。

任取 $P>0$ 和固定正整数 $p$，除概率 $O_P(n_0^{-P})$ 外，所有时刻、$1\le L\le n_0^{\epsilon/4}$、$a\ge1$ 及全部这些选择同时满足
$$
 \boxed{\begin{aligned}
    \sup_{\|T\|_{\rm HS}\le1}
        \|\langle H T,\mathcal W_L^{[a]}\rangle\|_{2p,s}
            &\le (C(a+L))^{C L}\prod_{i=1}^L
                         n_i^{\rho-1}(d_i/W_i)^{c_*},\\
             \|H K_{L,s}\|_{\rm HS}
            &\le (C L)^{C L}\prod_{i=1}^L
                         n_i^{\rho-1}(d_i/W_i)^{c_*}
                                    \qquad(L\ge4).
 \end{aligned}}                                                     \tag{1}
$$
$c_*=10^{-14}$，$C$ 允许依赖固定参数。故在 $\rho-1<c_*\epsilon/8$ 且 $a,L\le n_0^\kappa$ 时，固定 $\kappa>0$ 充分小，任意 $|F|\le1$ 都有
$$
                \| E_s[F H\mathcal W_L^{[a]}]\|_{\rm HS}
                  \le \prod_{i=1}^L (d_i/W_i)^{c_*/2}.
                                                                    \tag{2}
$$
只用张量范数的对偶性及 Hölder 即可。$F$ 不必在报告中可测。不要求控制 $K_{2,s}$ 或 $K_{3,s}$ 的完整平方和。

## 四阶以上的零场项

在[零场任意分组的证明](fine.md#无真面的算子)内，从单一尺度 $l$ 的矩阵块改为整张表的 Hilbert–Schmidt 范数。展开过的偏移固定以后，在当前基点的直径 $[l,2l)$ 内，非空矩阵块至多有 $C(1+R/l)^3$ 个。
因为两组各自第一枚都在同一量级的格盒内，选好一边的格盒后另一边至多有常数种选择。故平方和再开根，对本档只须付
$$
     (C_\epsilon L)^{C_\epsilon L}
       (l/R)^{((3-2\rho)L-3)/2}
                      \prod_{i=1}^L \min(1,d_i/l)^{10^{-10}} .
$$
$l=1$ 的重合表同样成立。$L\ge4$ 时上面的 $l/R$ 指数大于 $L/10$。留下 $\prod_i (d_i/R)^{10^{-10}}$ 后仍可用几何级数求和。因此 (1) 第二行中若将 $K_{L,s}$ 换为零场累积量，不需要真实前方或任何频带与深度的关系，就有同一上界，且可把各 $n_i^{\rho-1}$ 全部去掉。

## 其余项

写
$$
            V_s(z)=\log\mu e^{z\cdot Q}
                       +\log\frac{E_s e^{z\cdot Q}}{\mu e^{z\cdot Q}} .
$$
在[同时容纳移动的观测面](stratum.md#同时容纳移动的观测面)中，第二项内商的各次导数都是用 Hilbert–Schmidt 范数估计的，在取对数前仍保持这种范数。每个子表都能使用所引界。取对数后的每项是若干子表的张量积重排，频率因子各出现一次，系数绝对和至多 $(C L)^{C L}$。结合零场界即得 (1) 第二行。

最后对
$$
       e^{z\cdot U-aP_s(z)}
             =e^{z\cdot U-aV_s(z)}
                            e^{a(V_s(z)-P_s(z))}
$$
取 $L$ 次导数。第二因子的各项均由四阶以上的当前累积量相乘得到，故可用 (1) 第二行。每一块只多付一次 $a$。将这些槽与系数表收缩，余槽上用[纯细方向 (1)](stratum.md#结论)。还是每枚原标签恰好付一次相应因子，合计即得 (1) 首行。

例如若不限制每个槽所处的深度，在每个时刻只要求各槽都落在按其深度指定的细格子空间内，可以先按二进深度及格胞分档，使用 (2) 再作三角。对一枚槽，$W$ 档内的 $d$ 求和至多为 $C(R/W)^{-\epsilon c_*/2}$，再对 $R/W\ge n_0$ 作二进求和，至多为 $C_\epsilon n_0^{-\epsilon c_*/2}$。因而每枚槽仍有一个固定正幂的收益。
