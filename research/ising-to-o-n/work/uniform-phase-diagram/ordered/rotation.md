# 两阶共同旋转导数和局部涨落的大小

三维最近邻单位球面模型，固定有限整数 $N\ge2$ 和有序逆温度 $\beta$，$m>0$。取沿 $T$ 的齐次场，横向向量记作 $z$。先取边长 $L$ 为二次幂的周期立方体，
$$
                        L^{-2}\le h\le h_0 .
$$
$\mu$ 为相应 Gibbs 律。下述估计也适用于无限格中 $0<h\le h_0$ 的平移不变态及 $h=0$ 的选向纯态。每次消去均值用所在的态。以下为研究证明，待复核。

记 $D_a$ 为使 $D_a z_b=\delta_{ab} T,\ D_aT=-z_a$ 的共同旋转，$1\le a,b\le N-1$。令 $U_x$ 是各自支在 $Q_l(x)$ 的光滑实函数，$l$ 固定，六阶以内范数一致不超过一。它们可以随 $x$ 及体积而变。令 $|f_x|\le1$ 支在边长 $R\ge1$ 的格立方体内，有限周期时 $R\le L$，记
$$
                U(f)=\sum_x f_x U_x,\qquad [U]=U-\mu U,\qquad
                         r=\min(R,h^{-1/2}).
$$
零场用 $r=R$。对每个固定 $p<\infty,\ p\ge1$ 有
$$
 \boxed{\quad
   \|[U(f)]\|_p\le C_{p,l} R^{3/2}
       \begin{cases}
            r,&\text{无条件},\\
            \sqrt r,&\mu D_a U_x=0,\\
            \sqrt{\log(2+r)},&\mu D_a U_x=\mu D_b D_a U_x=0 .
       \end{cases}
       \quad}                                                        \tag{1}
$$
条件均逐点、逐指标要求。第三行的平方根见[对数的求和](logarithm.md)。二阶条件允许很一般的非标量，例如具有三次横向荷的局部多项式。对共同正交不变量，二阶矩已有[无对数损失的算子界](invariant.md)。

[固定窗一阶长波 (8)](../../continuity/factorial.md#有序态的系数)已经确定严格零场 $R^{-5/2}$ 归一的投影。这里第一阶相消后得到下一阶的一致上界，再用一次同样的相消就可以辨认[下一阶极限](hessian.md)。

## 一　完整读数到条件导数

记 $D$ 为支撑立方体。在周期图上沿用[不变量第一节](invariant.md#一隐去纵向符号后的源)的
$$
 F=\mu(U(f)\mid z),\quad b_i=m_i\partial_{z_i}F,\quad
 a_i=\operatorname{Cov}(U(f),T_i\mid z),\qquad m_i=\mu(T_i\mid z).
$$
这里 $r_i=|T_i|$ 与长度 $r$ 无关。对任意固定 $q\ge2$ 有
$$
 \begin{aligned}
   \|U(f)-F\|_q&\le C_q R^{3/2},\\
   \|b_i/m_i\|_q+\|a_i/r_i\|_q
             &\le C_q e^{-c_q\,\mathrm{dist}(i,D)^\kappa},\\
   \|r_i\partial_{z_i}b_j\|_q
             &\le C_q e^{-c_q\,\mathrm{dist}(i,j)^\kappa},
 \end{aligned}                                                       \tag{2}
$$
$\kappa=1/4$ 即可。首行用[条件累积量 (5)](window.md#一任意源的块和)，将每个单点符号换成读有界个符号的有界函数，分组距离扣掉 $2l$ 即可。第二行是所引不变量文 (2)，这两个步骤均不需旋转不变性。

第三行说明一个导数细节。沿用该文先对 $\sigma_j=\operatorname{sign}T_j$ 求和的写法，得到局部期望与局部协方差的和。读数及得分关于 $r_j$ 都先成为偶函数，对 $r_j^2$ 求导后，其关于各半径及各显式横向变量的一阶导数仍一致有界。为此先在球面邻域用光滑延拓，离球面用截断，对偶函数在 $r_j=0$ 作 Taylor 展开即可。所用局部函数不再读 $\sigma_j$，可回到完整的条件符号律。再作 $r_i\partial_{z_i}$，显式导数仍为有界局部测试，期望微分引入与 $\sigma_i(h+\beta\sum_{k\sim i}T_k)$ 的协方差，协方差微分引入三阶累积量。与[局部微分 (5)](force.md#二局部微分)一样，横跨三组的累积量按直径付拉伸指数，求和只损失常数及指数前的常数。显式导数只能在相应支撑附近出现，$m_j$ 本身的导数也按距离衰减。这证明 (2)。本节前三式实际只用四阶光滑界，第一、二行只用到二阶。

对各边长至多 $n$ 的长方体 $C$，写 $b(C)=\sum_{i\in C}b_i$，有
$$
 \boxed{\quad
     \left\| b(C)-\mu\left(\sum_{x\in C} f_x D U_x\ \middle|\ z\right)
                                                            \right\|_q
                   \le C_q n^2 .
          \quad}                                                     \tag{3}
$$
$D U_x$ 在这里指各 $D_a$ 的向量。用[完整分部 (3)](invariant.md#一隐去纵向符号后的源)，令
$$
     S=\sum_{i\in C}\big(b_i-\mu(\mathcal R_i U(f)\mid z)\big),
      \qquad w_i=\mathbf1_C(i)|S|^{2k-2}S ,
$$
$\mathcal R_i$ 只转动第 $i$ 点。除了 (2)，还有
$$
  \|r_i\partial_{z_i}\mu(\mathcal R_j U(f)\mid z)\|_q
                        \le C_q e^{-c_q\,\mathrm{dist}(i,j)^\kappa}
$$
直接由局部测试的微分得到。按[力的块抵消 (6)](force.md#三对完整自旋和投影分别分部)，散度项给 $C_k n^3\|S\|_{2k}^{2k-2}$，边项给 $C_k n^2\|S\|_{2k}^{2k-1}$，从而 $\|S\|_{2k}\le C_k n^2$。重组各单点转动，只有距边界 $l$ 以内的 $O_l(n^2)$ 个位置不能直接换成共同转动。这给 (3)。有限光滑阶时可先在每个固定图上光滑逼近再取极限。

## 二　从一个阶数传给下一个

先给出所需的求和规则。若对 $n\le r$ 的每个上述 $C$ 都有
$$
                 \|b(C)\|_q\le C_q n^{3-\sigma},
                       \qquad \sigma=0,\ \tfrac12,\ 1,              \tag{4}
$$
则对前两个值有 $\|[F]\|_p\le C_p R^{3/2}r^{1-\sigma}$。对最后一个值逐级取三角不等式先得 $C_p R^{3/2}\log(2+r)$。

确实，对 $n\le r$ 的二次幂铺砌有
$$
       \sum_{C\in\mathcal B_n}\|b(C)\|_q^2
                                   \le C_q R^3 n^{3-2\sigma}.
$$
接触 $D$ 或距 $D$ 不超过 $n$ 的块用个数界 $C(R/n)^3$。更远部分用 (2) 和块内 Cauchy，至多 $C_q n^3 R^2 e^{-c_q n^\kappa}$。用[乘子估计 (4)](weighted.md#二分部测试的乘子)做到不超过 $r$ 的最大二次幂 $n_0$，起点移动给 $O_p(R^{3/2})$，每级给 $C_p R^{3/2} n^{1-\sigma}$。

* $r=R$ 时，从 $n_0$ 起可用 $\sum_{C\in\mathcal B_{n_0}}\|b(C)\|_q\le C_q R^{3-\sigma}$，由 (2) 控制整个 $D$ 外的 $O_q(R^2)$ 尾即可。用三角不等式传至所有更大块，乘 $n^{-1/2}$ 求和。顶层因 $(hV)^{-1/2}\le L^{-1/2}$ 而同样成立。
* $r=h^{-1/2}$ 时，在 $n_0$ 块直接用代表点的质量项。具体地置 $u_i=w_{p_i}$ 如所引乘子证明。每个块平均的模平方至多
$$
      \frac{C_K}{h|C|}\left(\frac1{|C|}\sum_{i\in C}m_{p_i}^{-1}\right)
                       \sum_{j:\,\mathrm{dist}(j,C)\le K}h m_j|w_j|^2 .
$$
  代表点逆矩与邻域的有界重叠给这一级的费用至多
$$
       C_p h^{-1/2} n_0^{-3/2}
            \left(\sum_{C\in\mathcal B_{n_0}}\|b(C)\|_{2p}^2\right)^{1/2}
                         \le C_p R^{3/2}r^{1-\sigma}.
$$

乘子仍可按该文取成中心化读数模的幂次，给各阶矩，$p<2$ 用二阶。以上是求和规则。

现在对无条件的局部读数，(2) 逐项相加给 (4) 的 $\sigma=0$。合并首行的条件误差就有 (1) 第一行。若 $\mu D U_x=0$，对 (3) 中的完整共同旋转读数用刚证的第一行，系数改为 $f_x\mathbf1_C(x)$。其支撑在边长至多 $n$ 的立方体内，条件 Jensen 给 (4) 的 $\sigma=1/2$，遂有 (1) 第二行。若二阶也相消，同一处用第二行，得 $\sigma=1$。每次传递只损失一阶导数，故所述六阶范数足够。按[空间平均的抵消](logarithm.md)作最后一次求和即得 (1) 第三行。

## 三　体极限中的条件

对固定支撑、固定 $h>0$ 送 $L\to\infty$。若需要在有限体积使一、二阶条件精确成立，可对每个读数减去线性及二次横向单项式。令 $M_\mu=\mu T_0$，$a_\mu=\mu(T_0^2-z_{0,1}^2)$，则
$$
 \begin{aligned}
    \mu D_a z_b&=M_\mu\delta_{ab},&\quad \mu D_aD_b z_c&=0,\\
    \mu D_a(z_c z_d)&=0,&
    \mu D_a D_b(z_c z_d)&=a_\mu(\delta_{ac}\delta_{bd}
                                      +\delta_{ad}\delta_{bc}).
 \end{aligned}                                                       \tag{5}
$$
$\mu D_a D_b U_x$ 对称，因交换子为横向旋转。$M_\mu$ 和 $a_\mu$ 对所有充分小的场和充分大的图一致有正下界，由[选向](torus.md#一零频的选择)中同一经验更新论证及[角的整数电荷界 (2)](../../embedding/charge-axis.md#整数电荷的二次幂下界)得出。具体地，若 $h\downarrow0$、$hV\ge L$，极限为零场选向纯态，由正场倾斜压低整个磁化方向的偏差及零场等长，然后用最大面唯一性。而且有限图上给定 $(T,z_1)$ 平面外的投影，角满足齐向场的圆周模型，原点半径 $u\in[0,1]$。用该界及 Jensen 有 $a_\mu=\mathbb E(u^2 C_2)\ge\mathbb E (u C_1)^4\ge M_\mu^4$，二分量时 $u=1$。也可只用两次极限，在 $L\to\infty$ 后再取小场。所减系数在目标条件成立时趋于零。严格零场再沿 $h\downarrow0$ 用相同校正。由此所有结论传到所述无限体积。
