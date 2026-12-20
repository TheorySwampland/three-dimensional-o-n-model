# 双流分量的删除与两条桥的关联

取有限零场铁磁 Ising 图，边强 $J_e\ge0$。非负外场也可并入一个自由鬼点。$V$ 表示包括鬼点在内的顶点全集。写 $Z_D$ 为诱导子图 $D$ 上按均匀概率先验的配分。记
$$
   G_{ij}^D=\langle\sigma_i\sigma_j\rangle_D,\qquad
   D^D_{ij;kl}=\operatorname{Cov}_D(\sigma_i\sigma_j,\sigma_k\sigma_l).
$$
任何所需顶点不在诱导子图中时，该读数取零。下文省略上标时取全图。允许 $i,j,k,l$ 重合，亦允许另两点 $a,b$ 相等。

每份整数重数 $n$ 的权为 $w(n)=\prod_e J_e^{n_e}/n_e!$，源表读奇度数点的集合，标签按奇偶相消。写 $\mathbb P_{ab,\emptyset}$ 为两份独立重数，第一份带 $a,b$ 两标签，第二份无源。只在 $G_{ab}>0$ 时使用此概率。若 $a=b$ 则两份都无源，点 $a$ 仍保留。取并图的连通分量，孤立点本身算一个分量。

## 删除随机分量

取 $C$ 为 $\mathbb P_{ab,\emptyset}$ 下包含 $a$ 的整个分量。它也含 $b$。则
$$
 \boxed{\qquad
      \mathbb E_{ab,\emptyset}\,D^{V\setminus C}_{ij;kl}
                                 \le D_{ij;kl}.
 \qquad}                                                          \tag{1}
$$
这里的非负性及不等式都无温度、维数或度数要求。

在 $D_{ij;kl}>0$ 时另取两份重数，源为 $i,j,k,l$ 和空，条件于并图中 $i,j$ 不连通。记该概率为 $\mathbb P_*$，记 $U$ 为包含 $i$ 或 $j$ 的两个分量的并。各分量各含 $k,l$ 两枚标签之一。则更精确地有
$$
 \boxed{\quad
   G_{ab}\,\mathbb E_{ab,\emptyset}\,D^{V\setminus C}_{ij;kl}
               =D_{ij;kl}\,\mathbb E_*G^{V\setminus U}_{ab}.
 \quad}                                                           \tag{2}
$$
尤其在 $a=b=g$ 时左边就是
$D_{ij;kl}\,\mathbb P_*(g\notin U)$。

为证，先使用切换
$$
  Z_V^2 D_{ij;kl}
      =\sum_{\partial n=ijkl,\ \partial m=\emptyset}
         w(n)w(m)\,\mathbf1_{\{i\not\leftrightarrow j\}} .
$$
事实上在每条边固定总重数并编号后，每份分色等权。在有连接时，依并图的一条确定连接路互换两色，给出源表 $k,l$ 及 $i,j$ 的所有情形，恰对应相减的一项。

对 (2) 左侧乘 $Z_V^2$，先指定 $C$ 及其中两份重数。剩余权中的 $Z_{V\setminus C}^2$ 恰将剩余图的协方差换成切换式的未归一和。对右侧也乘 $Z_V^2$，改为先指定 $U$ 和其中的重数，再在余图读 $a,b$。两次计数均要求 $C$ 与 $U$ 不交，所有分量之间的边重数为零，余者全为无源分量。两次用的重数标号在同一颜色，故权完全相同。若 $D_{ij;kl}=0$，相同计数给零。对右侧用 Griffiths 的增边比较，即有 (1)。

## 一条桥与两条桥

在 $\mathbb P_{ab,\emptyset}$ 中写 $N=n+m$。对边 $e=ij$，令 $B_e$ 表示它的总重数恰为一，且删去这枚副本后 $a,b$ 不再相连。则
$$
                \Pr(B_e)=\frac{J_e D_{ab;ij}}{G_{ab}} .              \tag{3}
$$
确实该副本必属第一色。删去后得到源 $a,b,i,j$ 及空，条件 $a,b$ 不连通，恢复时必有 $i,j$ 分居两侧，所以可逆。式 (3) 还给出了[自由鬼点读数](haar.md)的梯度解释。在固定振幅上对第一色 Ising 图取 $a=o,b=g$，对任一内点 $x$ 有
$$
      2t_x\partial_{t_x}\log A
           =\mathbf1_{\{x=o\}}+\mathbf1_{\{x=g\}}
                     +\sum_{e\ni x}\Pr(B_e).
$$
因为实际边强是 $\beta r_xr_y$，每个关联边的对数导数相同。这里 $o\ne g$。

在 $B_e$ 上，删去该桥后以 $S,T$ 记分别包含 $a,b$ 的分量。对另一条边 $f=kl\ne e$，写 $G_f=G_{kl}$。则
$$
 \boxed{\begin{aligned}
    \frac{J_e J_f}{G_{ab}}\partial_{J_e}\partial_{J_f}G_{ab}
        &=\Pr(B_e\cap B_f)\\
        &\quad+2J_f\,\mathbb E_{ab,\emptyset}
           \Big[\mathbf1_{B_e}
             (G_f^{V\setminus S}+G_f^{V\setminus T}
                   -G_f^{V\setminus(S\cup T)}-G_f)\Big].
 \end{aligned}}                                                     \tag{4}
$$
这是一份不同边的公式。边强为零时按连续性理解，不需要条件于不可能的桥。

事实上，微分 (3) 时，$J_f$ 的对数导数在未归一权上给 $N_f$，而 $Z_V^2$ 上给 $2J_fG_f$。故左侧等于
$\mathbb E[\mathbf1_{B_e}(N_f-2J_fG_f)]$。
在 $B_e$ 上，计算 $N_f$ 时可以先数两端在 $V\setminus S$ 的副本，再数两端在 $V\setminus T$ 的副本，最后扣去两端都在 $V\setminus(S\cup T)$ 的副本。一条连接 $S,T$ 的其它格边没有副本。

第一部分只固定 $S$ 和内重数，另一个区域是带剩余两枚标签及空的独立双流。因而 $N_f$ 的期望为 $2J_fG_f^{V\setminus S}$ 加上 $f$ 在余图分开那两枚标签的单副本桥概率，这是由 (3) 对两份流的归一化作一次微分所得。第二部分同理。被扣去的部分固定 $S,T$ 后只读双真空。两个桥项之和正好给 $B_f$ 的指示在 $B_e$ 上的积分，因为若 $f$ 也是桥，它在 $S,T$ 中恰有一侧。合并即证。

在 (4) 中，若 $f$ 任一端处在 $S\cup T$ 内，则括号非正，用诱导子图比较即可。两端均在外时，删除两分量的交错差不必逐图非正。例如有 $k,l$ 间两条内部顶点不交的二步链，各自单独的端点相关为 $b\in(0,1)$，删集各含一枚不同的中点且不含两端。此差为 $2b-2b/(1+b^2)>0$。该例只说明逐删集的障碍，没有给出 (4) 中平均后正负的判定。
