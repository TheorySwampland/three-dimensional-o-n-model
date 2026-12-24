# 不同二平面上的斜率乘积

**研究推导，待复核。** 同[整份振幅的三个比例](../plateau/portion.md)的四分量、偶周期磁化率端点 $\beta_*$、W 和可积牛顿纪录，使用正秩一增边后的磁极点有限图列。这里在同一张图上同时取不同的正交分解。对读数作若干次外微分再外乘，混合项不需斜率的微分估计。

## 结论

$P$ 是 $\mathbb R^4$ 的秩二正交投影，设
$$
      r_{P,i}=|P s_i|^2,\quad M=\sum f_i s_i,\quad U_P=|P M|^2,\qquad
      F_P=F_*(r_P),\quad
      S_{P,i}=\partial_i F_*(r_P)/w_i .
$$
$F_*$ 用[磁极点上的递增逼近](../plateau/lipschitz.md#秩一增边后)，$w_i=0$ 时 $S_{P,i}=0$。令 $A,B$ 为 $P$ 的像和核，用相应两块的[第三种概率](../plateau/portion.md#选区可以读哪些资料)作平均，记
$$
                c_P=\nu_P(S_P)\in[0,1] .
$$
这是只依赖 $r_P$ 的随机数。各个投影可取同一份 $F_*$，也可分别选取。记 $\mathcal B$ 为全部自旋的 Gram 矩阵生成的资料。

取 $1\le k\le3$ 及一批固定投影 $P_1,\ldots,P_k$，使得对于几乎每个 $m\in\mathbb R^4$，列
$$
                       m,\ P_1m,\ldots,P_km
$$
线性无关。则对任意连续且至多多项式增长的 $g$，
$$
   \boxed{\quad
      \left\|\mathbb E\left[
          g(M)\prod_{j=1}^k(c_{P_j}-\tfrac12)
                                \ \middle|\ \mathcal B\right]\right\|_1
                                      \to0 .
        \quad}                                                      \tag{1}
$$
特别，对任一 Grassmann 流形上有界密度的概率 $\lambda$，可取相同的读数对全部投影作平均，有
$$
      \int c_P\,d\lambda(P)\longrightarrow \tfrac12
                                      \qquad\text{于二阶均方}.       \tag{2}
$$
允许 $\lambda$ 支在任意小但固定的投影邻域。这还没有给固定单个 $c_P$ 的方差消失。

## 同一个转角群

对每份固定样本在紧群 $\mathrm{SO}(4)$ 上作用，$d$ 只对这一共同旋转取外微分。记
$$
                E_P=F_P-U_P/2 .
$$
在群上取不变度量，群变量按 Haar 概率积分，加上原图平均，任意固定有限阶 $p$ 下有
$$
             \|E_P\|_p\to0,\qquad
       \|dE_P-(c_P-\tfrac12)dU_P\|_p\to0 .                           \tag{3}
$$
第一式即 Lipschitz 逼近，第二式对任何一根跨组生成元都是[斜率的计算](../plateau/portion.md#取两份递增逼近的斜率)。具体 $X\in A$ 转向 $Z\in B$ 的导数为
$$
        2\sum_i w_i S_{P,i} X_i Z_i - X_f Z_f
                                  =(2c_P-1) X_f Z_f+o(1).
$$
两块各自内部转动的导数直接为零。这六份足以控制整个微分的范数。由原律的旋转不变性，在群上积分的误差范数没有增加。另由 $c_P\in[0,1]$ 及磁矩可知 $dE_P$ 有所有固定阶范数的一致上界。

令 $\omega=dU_{P_1}\wedge\cdots\wedge dU_{P_k}$，$\lambda_E=dE_{P_1}\wedge\cdots\wedge dE_{P_k}$。由 (3)，
$$
    \left\|\lambda_E-\omega\prod_{j=1}^k(c_{P_j}-\tfrac12)\right\|_p
                       \longrightarrow0 .
$$
对任意光滑紧支 $a$，在群上将 $\lambda_E$ 与 $a(M)\omega$ 作内积再积分。用 Hodge 星算子，积分为
$$
          \int dE_{P_1}\wedge dE_{P_2}\wedge\cdots\wedge dE_{P_k}
                                  \wedge *[a(M)\omega] .
$$
将第一份微分移到最后一份，因其余微分均闭合而无额外项。绝对值被 $C_a$ 乘
$\int|E_{P_1}|\prod_{j\ge2}|dE_{P_j}|$ 上控。该界再对原图取期望趋零。

在这些式子里始终可乘任一 $\mathcal B$ 可测且模至多一的函数，因为它在整个群上不变。由原律不变性，所得正是 (1) 中取 $g(M)=a(M)|\omega|^2$ 的结论。这里在单位元处计算 $|\omega|^2$，是 $M$ 的多项式。切映射 $T\mapsto T M$ 从反对称矩阵到 $M^\perp$ 满射，故所给列独立当且仅当 $\omega\ne0$。$M$ 收敛到标准高斯向量，所以其零集在极限为零概率。先截去这个零集的小邻域，除以 $|\omega|^2$，再用紧支光滑逼近与磁高矩去截，得到 (1)。

条件对一对不相等、不互补的固定投影总成立。确实，若三列在每个 $m$ 下都相关，写 $m=x+y$，$x,y$ 分别在第一个投影的像与核中，均非零。则 $P_2(x+y)\in\operatorname{span}\{x,y\}$。分别改变两份长度，知 $P_2 x,P_2 y$ 也在该平面。再遍历另一份方向，得 $P_2 x\in\mathbb R x,\ P_2y\in\mathbb R y$。线性及投影性质使 $P_2$ 在第一个像和核上各为零或恒等，只有重合和互补两种情形。故对其它二元组，零集是一份非零多项式的零集。(2) 现在直接将 (1) 的 $k=2,g=1$ 在两投影上用支配收敛即可，实际上只要概率没有原子。对三元组的条件在 Haar 独立抽取时也几乎处处成立，因为给定非零 $m$ 后，$P m$ 在 $m^\perp$ 的非零投影方向均匀。

本页的 (1) 也可把中心化乘积换成 $\prod_j c_{P_j}-2^{-k}$，因为每个非空子表仍有列独立的条件。式 (2) 要求选择可测，对同一份 $F_*$ 只需在不同投影上可测地选择两组基，最终的 $c_P$ 也不依赖这些基。
