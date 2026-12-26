# 从终时四阶总量中去掉事后选择的稀疏三元组

**研究推导，待复核。** [逐组固定外腿](shield.md)用一根预定磁窗控制局部三元组。若外腿可以读整份后验，改用三元组多项式的协方差算子。这样能在[真实首达集合](survivor.md)上，更换所有位置的选择规则，同时去掉任意一批逐点次数不大的三元组。

## 任意外腿的后验上界

任意有限零场铁磁单位球面图，给出[全色同速的自适应报告](pass.md#自适应报告的分隔作用)，用 $S$ 表有限报告集，终时记作 $\tau$。令 $q_i=\sqrt2 s_i$，$V(i,j)$ 为一根实轴上的初始磁二点，$K(i,j)$ 为给定终时报告后 $i,j$ 间的未接场标记核，路径不加限制。由[逐路超鞅](current.md#有限图上的试验)，
$$
                 K(i,j)\ge0,\qquad \mathbb E K(i,j)\le V(i,j).
$$
取任意给定报告后的平方可积实变量 $F$，不要求预先指定其系数或对自旋线性。对由 $m$ 个位置组成的有序表集 $\mathcal E\subset S^m$，定义
$$
    n_i=\#\{(a,\xi):\xi\in\mathcal E,\ \xi_a=i\},\qquad
    J_\xi=\kappa_\tau(F,q_{\xi_1},\ldots,q_{\xi_m}).
$$
可重用位置，$\|J_\xi\|$ 计全部 $N^m$ 个颜色。任意固定 $m\ge1$，有
$$
   \boxed{\qquad
       \sum_{\xi\in\mathcal E}\|J_\xi\|^2
          \le C_{m,N}\operatorname{Var}_\tau(F)
                 \left(\sum_{i,j\in S} n_i n_j
                                K(i,j)\right)^{1/2}.
         \qquad}                                                    \tag{1}
$$
此式逐份报告成立，表集也允许在报告以后再选。

### 两个多项式

对有序位置颜色表 $\xi$，以 $Q_\xi$ 表按该表求导并在零取值的多项式
$$
             \frac{\exp(z\cdot q)}{\mathbb E_\tau\exp(z\cdot q)} .
$$
则 $J_\xi=\operatorname{Cov}_\tau(F,Q_\xi)$，直接由对数导数或累积量分组可见。$Q_\xi$ 的系数和模都有固定阶统一界。展开两组变量有
$$
   \boxed{\quad
       |\operatorname{Cov}_\tau(Q_\xi,Q_\eta)|^2
            \le C_m\sum_{a,b=1}^m K(\xi_a,\eta_b).
         \quad}                                                     \tag{2}
$$
右边只看位置。

事实上，对取两份参数的归一指数作乘积再取条件均值，其对数是
$$
 \log\mathbb E_\tau e^{(z+w)\cdot q}
       -\log\mathbb E_\tau e^{z\cdot q}
       -\log\mathbb E_\tau e^{w\cdot q}.
$$
混合求导的乘积公式中，每一组都含两表各至少一枚标签。取其中任一组内的一对跨表标签 $i,j$，该组累积量是相应二点协方差对其余场的混合导数。若导数总阶为 $l\ge1$，在其余各参数的单位实区间内，二点协方差都至多为 $C_m K(i,j)$。确实[实场比较](../../continuity/real-wick.md#被标记的一条路)适用于每一份实场，且有限个有界单点场变动只使逐路的余图配分和原配分各自改变有界倍数。所需更高阶实导数也有固定阶一致界，因各点模长有界。

按[实差分提取](shield.md#从二阶提取任意固定阶)用步长 $u$，各参数先按到 $l$ 次的插值求一次导数，将整个函数 Taylor 到 $2l-1$ 次即可。保留的单项式在每个变量都至少一次，故任一变量次数至多 $l$。结果上界为
$$
                   C_m\big(K(i,j)u^{-l}+u^l\big).
$$
取 $u=\min(1/l,K(i,j)^{1/(2l)})$；$K=0$ 用极限，$K$ 有固定正下界时直接用有界性。于是该组的平方至多 $C_m K(i,j)$，$l=0$ 时用协方差本身的有界性和实场比较。其余各组只用有界性。对有限个分组求和给出 (2)。

由条件 Cauchy，$\sum_\xi\|J_\xi\|^2$ 至多为 $\operatorname{Var}_\tau(F)$ 乘所有 $Q_\xi$ 的 Gram 算子范数。再以 Hilbert–Schmidt 范数及 (2) 控制该范数即得 (1)。以上也能先在给定 $R$ 的偶周期图取极限，此时只需要下式的期望界。事实上可先把 (1) 两边除去条件方差，约定分母为零时比值为零。对所有表集取最大后平方，
$$
   \mathbb E\sup_{\mathcal E\ne\varnothing}
      \left(\frac{\sum_{\xi\in\mathcal E}\|J_\xi\|^2}
              {\operatorname{Var}_\tau(F)\max_i n_i}\right)^2
                   \le C_{m,N}\sum_{i,j\in S} V(i,j) .              \tag{3}
$$
还可在左边允许 $F$ 的上确界，因为同一 Gram 算子已作统一控制。此版本只读有限位置的条件矩，按[重放报告](pass.md#自适应报告的分隔作用)传递即可。可先直接对所有表集的 Gram 范数取最大，以避开条件方差的零点。

## 保留下来的四阶

取[任意厚度的初值](startup.md)的三维零场最近邻单位球面，固定 $N\ge3$，周期端点的选态、W、宽二荷纪录和多质量。用[四阶保留集合 (1)–(2)](survivor.md#试验)中的报告和 $D$，令 $F=U+b_\tau^\top q$。记 $x$ 为普通盒和的上增长指数，取任意 $x'>\max(x,1)$。若
$$
                    t^2 R^{(1+x')/2}\,\Delta_R\to0 ,
$$
则在仍有固定正概率的成功报告上，同时对所有 $\mathcal E\subset D^3$ 满足 $\max_i n_i\le\Delta_R$，有
$$
    \boxed{\qquad
          t^2 \sum_{\xi\in D^3\setminus\mathcal E}
                \|\kappa_\tau(F,q_{\xi_1},q_{\xi_2},q_{\xi_3})\|^2
                          \ge c \delta d .
           \qquad}                                                 \tag{4}
$$
事实上各位置 $V(i,j)\lesssim(1+|i-j|)^{x'-3}$，由[普通盒和及轴值](../twoplane/regular.md)的比较。每一层上的行和至多 $C_{x'} R^{x'-1}$，从而 $\sum_{i,j\in S} V(i,j)\le C d^2 R^{x'+1}$。因此 (3) 给出的稀疏贡献乘 $t^2$ 后为 $o_{\mathbb P}(d)$，其中 $\operatorname{Var}_\tau(F)$ 在成功条件下紧，由原窗的二阶矩及反馈方差上界即可。这里 $\delta>0$ 取固定小量。

例如 $d=\lfloor R/\log R\rfloor,\ t=(\log R)^2/R$ 时，任何 $\gamma<(3-\max(x,1))/12$ 都可以去掉直径不超过 $R^\gamma$ 的全部三元组。因为每点被这类表使用至多 $C R^{6\gamma}$ 次，可先取 $x'$ 略大。这也允许把三元组按已见到的报告和路径移动，只须保留逐处次数限制。仍须处理大量相互分离的三元组。
