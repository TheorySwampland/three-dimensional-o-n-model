# 横向通量逐样本的一次矩和正系数输运

**研究推导，待复核。** 使用[一个周期的冻结符号](ward.md)。记 $G^X,G^Y$ 为两色实际的完整二点，$C^X,C^Y$ 为正边界协方差。$M_j,N_j$ 为两色正边界磁化，$L^X_{ij},L^Y_{ij}$ 采用该文的 $L$，第二色要把 $r,u$ 互换及 $\partial_i$ 改成 $-\partial_i$。$b_{il}=\beta u_i r_l\mathbf1_{i\sim l}$。

## 不在平均前相消的估计

第一色的矩阵 $P$ 取 $C^X$，第二色 $Q$ 可以取 $G^Y,C^Y$ 或 $G^Y-C^Y$。令 $o$ 固定，$f_R$ 是[同一个横向对数截断](ward.md#定义和结论)。则
$$
   \boxed{\qquad
     \eta\left[r_o\left|
            \sum_{i,l}(f_R(l)-f_R(i))b_{il} P_{lo}Q_{io}
                         \right|\right]\le\frac{C_{\beta,v}}{\sqrt{\log R}}.
             \qquad}                                                 \tag{1}
$$
也可对调两色。和在绝对值以内，先对每个样本作空间求和。每个固定 $R$ 的这份加权和绝对可积，故从中选取 $\log R$ 的平方根倒数可和的任意子列时，原通量也几乎必然趋零。

确实，先用任一有限支撑 $\chi$ 和有限格线点集 $B$，对当前样本的每个根 $j\in B$，令 $a_j$ 为对应有限通量的符号。取 Gram 向量 $P_{ij}=p_i\cdot p_j,Q_{ij}=q_i\cdot q_j$。各根的绝对值乘 $r_j$ 之和就是
$$
 \left\langle\sum_{i,l}(\chi_l-\chi_i)b_{il}p_l\otimes q_i,
                    \sum_{j\in B}a_j r_j p_j\otimes q_j\right\rangle.
$$
第一个向量的均方范数由 $P\preceq G^X,Q\preceq G^Y$ 及[物理电流](ward.md#电流对照)，至多为 $\beta\sum_{i\sim l}(\chi_l-\chi_i)^2$。第二个向量的均方范数至多为
$$
           \sum_{j,k\in B}\eta(r_j r_k C^X_{jk})\le C_\beta |B|.
$$
第一步用 $|Q_{jk}|\le1$ 及 $C^X$ 逐项非负。第二步再用半正定序及参考态普通二点沿直线可和。因此符号 $a_j$ 可以在看过全部样本后指定，无须作分部积分。

令 $B=\{o+kv:1\le k\le m\}$，取 $\chi$ 为在时段 $[1,m]$ 内的 $f_R$，其它位置为零。对刚才两个向量作 Cauchy，除以 $m$，再送 $m\to\infty$。按[各行的绝对收敛](ward.md#各行的绝对收敛)，$\sum_k\eta(r_o r_{l+kv} C^X_{l+kv,o})$ 在每条固定平行线上有限。这也控制了上式的逐样本绝对和的一次矩。对距两端足够远的根，去掉时段截断的误差只用可和序列的尾项，先让 $m$ 趋无穷，再让这段距离趋无穷即可。端面代价消失，侧面给出 (1)。

## 两个正协方差的输运

取 $Q=C^Y$。记
$$
      U_i=C^X_{io}C^Y_{io}\ge0,\qquad
      B_i=L^X_{io}C^Y_{io}-C^X_{io}L^Y_{io}.
$$
令 $H$ 是 $\alpha$ 的连续可微柱函数，支在 $0<\alpha_o<\pi/2$ 内一个紧子区间。则
$$
    \boxed{\qquad
       \lim_{R\to\infty}\sum_i f_R(i)\eta[H B_i]
                       = -\sum_i\eta[U_i\partial_i H].
                  \qquad}                                          \tag{2}
$$
右端仅有限项。对每个固定 $H$，(2) 的截断误差为 $O_H((\log R)^{-1/2})$。$U_o$ 还有一致正下界，因为有限边强给 $M_o,N_o\le\tanh(6\beta)$。

用[一次分部积分](ward.md#一次分部积分)中的 $Q_X,Q_Y$。两列之间有
$$
                     Q_X C^X=L^X,\qquad Q_Y C^Y=L^Y.
$$
令 $Q_X$ 作用于第一列乘横向截断，把所得向量与第二列乘 $H$ 配对。因 $H$ 在根角的两端均消失，非根位置也有对应一色的非对角协方差在端点为零，不出现角边界项。得到
$$
 \sum_i f_R(i)\eta[H B_i+U_i\partial_i H]
          =-\eta\left[H\sum_{i,l}(f_R(l)-f_R(i))
                                      b_{il} C^X_{lo} C^Y_{io}\right].
$$
可先用沿直线的有限截断。左侧的 $B_i$ 用 $H$ 支撑内 $r_o,u_o$ 的正下界及两种[逐行可和](ward.md#各行的绝对收敛)，右侧用第一节的绝对收敛去掉纵向截断。最后用 (1) 及 $|H|\le C_H r_o$，即得 (2)。若要把 $H$ 换成读条件核的函数，只要逐个 $\partial_i$ 仍可作有限改动分部积分，并另能控制导数和的截断。

(2) 的正方向速度由两个正边界核的协方差乘积给出。两个非负的源项取差，第一项中出现第一色实际亏损，第二项中出现另一色，尚未得到任一源项在全格上的绝对可和性或相消后的符号。
