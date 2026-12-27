# 少量自选符号及全表定次多项式共同读不到远对的大值

**研究推导，待复核。** 采用[两端挖孔](twinsparse.md)的三维 $N=3,4$、W 和二荷余核为零的近线性纪录。取定该页给出的 $t,r$ 及一张确定的稀疏位置表，符号均来自同一对独立零场样本。每个点对的可读位置仍是挖孔和截至较早端点以前的子表，$Q=Q^{\mathcal O}_{ij}$ 是给定全部这些位的远对密度。

## 可用的子空间

固定整数 $d\ge0$。对每一对 $i,j$ 各自任意选一棵事先给定的二元决策树，其深度至多
$$
                   k=\left\lfloor
                      \frac{1-44\eta}{\log 3}\log(1/t)
                             \right\rfloor .
$$
每一步可按此前符号决定接下来读取哪一位，允许提前停止。到一个叶子以后，允许输出对未查符号的任意总次数至多 $d$ 的多项式，系数可依赖叶子。**树固定**时所得全体实函数为线性空间。令 $\Pi Q$ 为在实际签律下到这一空间的二阶正交投影。位置表及树可随半径改变。

在[档平均](twinsparse.md#必须检出的异常量)下，令 $E=\{Q>t^{-1+27\eta}\}$，则有
$$
  \boxed{\begin{aligned}
       \mathcal A_{t,r}(|\Pi Q|\mathbf1_E)&\lesssim_{d,\eta,\theta} t^{8\eta},\\
       \mathcal A_{t,r}((Q-\Pi Q)\mathbf1_E)
                                  &\gtrsim_{\eta,\theta}\tau^{-1}t^{6\eta},\\
       \mathcal A_{t,r}((Q-\Pi Q)^2)
                                  &\gtrsim_{\eta,\theta}\tau^{-1}t^{-1+33\eta}.
  \end{aligned}}                                                     \tag{1}
$$
这里投影是分别在每对的实际输入律下进行，估计一致于树的选取。没有把不同树的空间取线性张成。

## 逐叶估计

对固定 $i,j$，令 $X=x_{ij}^{2\rho}\mathbb E[V_iV_j\mid U]/b^2$，则 $Q=\mathbb E[X\mid\mathcal O_{ij}]$。固定一个叶子所查的 $l\le k$ 枚不同符号和它们的值，叶事件记为 $A$。给定 $U$ 后它的概率在 $[4^{-l},(3/4)^l]$ 内，并与该路径之外的符号独立。对仅依赖其它符号的定次多项式 $f$ 有
$$
       \mathbb E[Q\mathbf1_A f^2]\le (3/4)^l\mathbb E[X f^2],
                   \qquad \mathbb E[\mathbf1_A f^2]\ge4^{-l}\mathbb E f^2 .
$$
由[远对加权的平方 (1)](twinpoly.md#结论)，取该页 $\epsilon=\eta$，
$$
                   \mathbb E[X f^2]\le C_{d,\eta,\theta} t^{-\eta}\mathbb E f^2 .
$$
确实 $Y/m^3\lesssim \tau$，读点与两端也达到 $m$ 的间距。以 $x_{ij}\ge r\ge t^{8\eta}/2$ 使用该页的界，$8\eta^2\le\eta$；$x_{ij}>1$ 时只需另付常数。两端互距至少 $m$ 用 $b_R\lesssim 1/R$、$\tau$ 充分慢及 $Rr\gtrsim R^{1-8\eta}$。

于是每份允许的读数 $F$ 都有
$$
       \mathbb E[Q F^2]\lesssim_{d,\eta,\theta}
                    3^k t^{-\eta}\mathbb E F^2 .
$$
取 $F=\Pi Q$，由投影恒等式及以 $Q$ 加权的 Cauchy，
$$
       \|\Pi Q\|_2^2=\mathbb E[Q\Pi Q]
         \le(\mathbb E Q)^{1/2}
                    \big(\mathbb E[Q(\Pi Q)^2]\big)^{1/2},
              \quad\text{故}\quad
                     \|\Pi Q\|_2^2\lesssim_{d,\eta,\theta} t^{-1+43\eta}.
$$
又 $\Pr(E)\lesssim t^{1-27\eta}$，得 (1) 首行。次行用[远对质量下界](twinsparse.md#必须检出的异常量)。平方平均可从 $\mathcal A_{t,r}(Q^2)\ge t^{-1+27\eta}\mathcal A_{t,r}(Q\mathbf1_E)$ 扣去投影的平方平均得到，故不因一次 Cauchy 损失 $\tau$ 的尺度。
