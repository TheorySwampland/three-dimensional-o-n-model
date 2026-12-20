# 多个相隔环层对同一符号的共同作用

设 $\mu$ 为[条件符号](split.md)中的 XY 非参考极端态。固定一根轴和一个点 $i$。本页只用一根轴的标量 $X_x=r_x\sigma_x$，在已知 $r$ 和符号尾时记第一色条件极端核为 $K$。由该文的必要条件，
$$
        S=\operatorname{sgn}(K\sigma_i)\in\{-1,1\},\qquad
        \mu(S=1\mid\mathcal R)=1/2 .
$$
取内盒大小 $n$，记
$$
 H_n=2\mathbf1_{\{\gamma_n^r\sigma_i>0\}}-1,\qquad
 \Sigma_n=Q_{n+1}\setminus Q_n .
$$
这里 $\gamma_n^r$ 是在 $Q_n$ 内用第一色冻结耦合及实际外符号作的 Ising 更新。因此 $H_n$ 只读 $Q_{n+1}$ 的振幅和 $\Sigma_n$ 的符号。由逆鞅，$\mu(H_n\ne S)\to0$。

## 任意多个环层和一张外壳

给定 $\epsilon>0$ 和任意整数 $k\ge1$。可以取
$$
                b_0=n+1<b_1<\cdots<b_k
$$
使下列结论成立，且 $n$ 的下界不必依赖 $k$。基础记录为 $B=r_{Q_{b_0}}$。另有 $k+1$ 份记录
$$
      A_j=r_{Q_{b_j}\setminus Q_{b_{j-1}}}\quad (1\le j\le k),
                       \qquad A_{k+1}=X_{\Sigma_{b_k}} .
$$
即最后只读取**一张外壳上同一根轴的有符号标量**。有
$$
 \boxed{\quad \mu(H_n\ne H_{b_k})<\epsilon,\qquad
  \left\|\mu(H_n\mid B,(A_j)_{j\in J})\right\|_1<\epsilon
     \quad(J\subsetneq\{1,\ldots,k+1\}).\quad}                       \tag{1}
$$
所有记录在手时可以读出 $H_{b_k}$。缺掉任意一份时，预测 $H_n$ 的最优成功率小于 $(1+\epsilon)/2$。特别是只缺一个环层振幅时，即使还给出该环层外部**所有完整自旋**，结论也成立。对条件互信息，漏去任意一份后的值至多 $\epsilon\log 2$，全部保留时至少 $(1-\epsilon)\log 2-h(\epsilon)$，这里取 $\epsilon<1/2$，用二值熵 $h$。这些值都指 $H_n$ 与所留记录在给定 $B$ 后的互信息。下界由二值判错率与条件熵，另一方向用 $h((1+t)/2)\ge (1-|t|)\log 2$ 即可。

证明只须先使 $\|H_m-S\|_1<\epsilon/3$ 对所有 $m\ge n$ 成立。依次选 $b_j$ 充分大，使
$$
   \big\|\mu(S\mid \mathcal R_{Q_{b_{j-1}}}
                         \vee\mathcal F_{Q_{b_j}^c})\big\|_1
                         <\epsilon/3 .
$$
这是[有限振幅的尾交换](annulus.md#有限个振幅读数与原尾)及 $S$ 对整份振幅的独立性。漏掉第 $j$ 个环层时，其余所有数据都在该条件域中。漏掉最外壳时只剩振幅。用条件期望压缩和三角不等式即得 (1)。

## 删去无穷多个环层

有一个对一般极端 Gibbs 态都成立的版本。取任意 $N\ge2$，任意极端 Gibbs 态 $\nu$，不要求其内部对称，也不要求无自发磁化。固定一个逐点 Borel 记录 $r_x=r_x(s_x)$，记 $\mathcal R_A=\sigma(r_x:x\in A)$。则存在确定的递增整数列 $b_0<b_1<\cdots$，使得每个确定的格点集 $A$ 只要满足
$$
         A\cap(Q_{b_j}\setminus Q_{b_{j-1}})=\varnothing
                    \quad\text{对无穷多个 }j ,
$$
就有模 $\nu$ 零的等式
$$
     \boxed{\qquad
       \bigcap_l(\mathcal R_A\vee\mathcal F_{Q_l^c})
                     =\mathcal R_A .\qquad}                          \tag{2}
$$
同一列半径适用于所有这些 $A$，模零的例外集可随 $A$ 变化。

事实上，对每个固定有限 $D$ 都有
$\bigcap_l(\mathcal R_D\vee\mathcal F_{Q_l^c})=\mathcal R_D$，证明仍是删除触及 $D$ 的有限边，再按内外独立性用逆鞅。取 $L^1(\nu)$ 中稠密的可数有界柱函数族 $F_1,F_2,\ldots$。逐次使 $b_j$ 充分大，当 $D\subset Q_{b_{j-1}}$ 且 $a\le j$ 时同时有
$$
 \|\nu(F_a\mid\mathcal R_D\vee\mathcal F_{Q_{b_j}^c})
                  -\nu(F_a\mid\mathcal R_D)\|_1<2^{-j}.
$$
每一步只有有限个要求。在所列空环层上取 $D=A\cap Q_{b_{j-1}}$，此时第一个条件域等于
$\mathcal R_A\vee\mathcal F_{Q_{b_j}^c}$。
沿这些 $j$ 分别用逆鞅和递增鞅收敛，使 (2) 两边对于每个 $F_a$ 的条件期望相同。由稠密性和条件压缩即证等式。

在开头的 XY 情形，此时
$$
   \mu\left(\sigma_i\,\middle|\,
          \bigcap_l(\mathcal R_A\vee\mathcal F_{Q_l^c})\right)=0
$$
由共同反号给出，与完整记录时几乎必然不为零相对照。允许独立于自旋随机删除环层，只要几乎必然有无穷多次删除。还可令 $b_j/b_{j-1}\to\infty$，对任意既定 $\delta>0$ 逐层以概率 $\delta$ 独立删除。此时每点保留的边缘概率至少 $1-\delta$，但 (2) 对几乎每个给定的掩码成立。这里的删除在同一环层内完全相关，没有得到逐点独立删除的结论。

本页没有排除 (1) 的现象。对一般极端态，(2) 直接来自有限记录与尾部的交换，完全没有给出所选环层需要的宽度上界。
