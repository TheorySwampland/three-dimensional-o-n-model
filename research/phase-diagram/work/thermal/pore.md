# 真实变温是点时间余量的变化

三维最近邻 $N\ge3$，固定有序点 $\beta$，沿 $T$ 选向的纯态 $\nu$，$m=\nu T_0$。本页用[定向轨迹](trajectory.md)及[点时间](return.md)重新计算 $m'(\beta)$。与[半径微分](radial.md)相同，给每点独立的半径平方参数 $\lambda_i$，以 $x_i=\sqrt{\lambda_i}s_i$ 为物理自旋，作用取每条边一次 $x_i\cdot x_j$，在 $\lambda_i\equiv\beta$ 处求导。以下为研究推导，待复核。

## 物理时间和外分量

写 $q_i=\sqrt\beta z_i$、$b_i=(\beta-|q_i|^2)^{1/2}$。给每支普通入箭 $a$ 物理时间 $\tau_{i,a}=b_i d_{i,a}$。两个空位的总余量为 $d_i^*=b_i-\sum_a\tau_{i,a}$。定义
$$
       W_i=\sum_{a\text{ 属于无限轨迹}}\tau_{i,a},\qquad
       F_j=\frac1{b_j}\left(\frac1{d_j^*}-
                                      \sum_{k\sim j}b_k\right).
$$
$W_i$ 的均值为 $\sqrt\beta m$。则
$$
      \boxed{\quad
       m+2\beta m'=\sqrt\beta\sum_{j\in\mathbb Z^3}
                                        \operatorname{Cov}(W_0,F_j).
             \quad}                                                  \tag{1}
$$
该和绝对收敛。右侧没有在求导时另外修正被观察的轨迹。原因是已将每支箭分得的**物理时间**作为变量固定。

在 $N=3$ 时，令 $U_i=d_i^*/\sqrt\beta$ 为两个空位的份额和。由[单点不同轨迹数](hit.md)，(1) 化为
$$
  \boxed{\quad
        2\beta m'=\sum_j\operatorname{Cov}
                    \left(\frac{J_0}{J_0+2},n_j\right)
          =\sum_j\operatorname{Cov}
                    \left(\frac{J_0}{J_0+2},U_j^{-1}\right).
            \quad}                                                  \tag{2}
$$
这里 $J_0$ 是到达零点的不同无限轨迹数，不是入度。第一项 $j=0$ 有精确值
$$
    \operatorname{Cov}\left(\frac{J_0}{J_0+2},n_0\right)
       =m\left(6\beta(1-\nu(s_0\cdot s_{\mathbf e_1}))-2\right).
                                                                    \tag{3}
$$
(2) 尚未给出远点之和的符号。$U_j^{-1}$ 通常没有二阶矩，所以不应直接对两侧使用方差界。

## 分母消去

先在有限图，以 $b_i=(\lambda_i-|q_i|^2)^{1/2}$ 记内三维半径。球面先验沿外部 $q_i$ 的密度是常数乘 $\lambda_i^{1-N/2} b_i$，三分量时相应乘积为一。条件于 $q$，自旋量展开每边给 $(2b_i b_j)^{k_{ij}}/k_{ij}!$ 和原作用到展开作用的补偿 $e^{-b_i b_j}$。把 Dirichlet 中的两个空位合并，把其余 $n_i$ 份换成实际时间 $\tau_{i,a}$，密度为
$$
           (n_i+1)!\,(b_i-\textstyle\sum_a\tau_{i,a})_+
                                                /b_i^{n_i+1}.
$$
故点分母和所有显含幂次的 $b_i$ 均抵消。完整权为
$$
   \prod_i \lambda_i^{1-N/2}
     \prod_{ij}\frac{2^{k_{ij}}}{k_{ij}!}
     \ 2^{\#\mathrm{闭圈}}\,
       e^{\sum_{ij}(q_i\cdot q_j-b_i b_j)}
            \prod_i (b_i-\textstyle\sum_a\tau_{i,a})_+
                        \ d\mathbf q\,d\boldsymbol\tau .            \tag{4}
$$
各 $q_i$ 限在 $|q_i|<\sqrt{\lambda_i}$。若用沿 $T$ 的实际场 $h$ 乘物理分量 $x_i^T$，另有场副本 $k_{ig}$，在点时间中计入其入箭，乘 $\prod_i(2h)^{k_{ig}}e^{-h b_i}/k_{ig}!$。开迹都取正色。此时 $W_i$ 换成全部开迹的时间和，期望恰为 $\langle x_i^T\rangle$。

在 (4) 固定 $q,\tau$ 求 $\lambda_j$ 导数，点余量截断处的函数值为零，所以无边界项。去掉归一抵消的常数后，对数导数为 $(F_j-h/b_j)/2$。可先逐个重数积分，再对 $b_j=0$ 和 $d_j^*=0$ 的邻域作截断。事实上给定 $q$ 和图，
$$
                 \mathbb E[(d_j^*)^{-1}\mid q,\text{图}]
                                     =(n_j+1)/b_j .
$$
各点重数条件指数矩有一致上界，而点半径 $b_j$ 在零附近有密度上界 $C b_j^2$，因为内三维及自旋单点 Gibbs 密度有界。因此导数可积，截断误差一致趋零。更具体地，对任意 $1<p<3/2$，合并后的空位份额负 $p$ 次矩至多 $C_p(n_j+1)^p$，由 $\operatorname{Beta}(2,n_j)$ 或零入度时份额一可见，配合 $\mathbb E b_j^{-2p}<\infty$ 给上述分数一致的 $p$ 次矩。这些估计在基点的紧邻域仍成立。逐项微分可由在此邻域沿参数积分绝对导数、再由一致可积取回连续导数完成，零半径处 $b_j$ 按正部开方延拓。

先取体极限再撤场，用[实际无限标记的识别](trajectory.md#有限圈不能在撤场时补出无限轨迹)及一致可积性，得到
$$
              2\partial_{\lambda_j}\langle x_0^T\rangle
                                    =\operatorname{Cov}(W_0,F_j).
$$
等式左边只用有限点的真实指数重权，正场附加的导数在撤场时消失。由[单点半径的求和](radial.md#为什么边界项不能删掉)得绝对收敛和 (1)。

## 三分量的点读数

三分量时 $F_j=U_j^{-1}/\beta-6$。给定图，$U_j^{-1}$ 条件均值为 $n_j+1$。若 $j\ne0$ 可与 $W_0$ 分开平均。若 $j=0$，由 Dirichlet 合并先固定两空位总份额，再把余下份额在入箭间均分，得
$$
    \mathbb E[W_0 U_0^{-1}\mid\text{图}]=\sqrt\beta\, n_0^\infty,
        \qquad
    \mathbb E[W_0\mid\text{图}]
                       =\sqrt\beta\,n_0^\infty/(n_0+2).
$$
多出的一项条件协方差恰为后式，均值 $\sqrt\beta m$，正好抵掉 (1) 左边的 $m$。再对零点双射作条件平均，用[命中数 (2)](hit.md#给定点外的全部双射)即得 (2)。最后由 $\mathbb E n_0^\infty=12\beta m$ 及 $\mathbb E n_0=6\beta(1+\nu(s_0\cdot s_{\mathbf e_1}))$ 可得 (3)。
