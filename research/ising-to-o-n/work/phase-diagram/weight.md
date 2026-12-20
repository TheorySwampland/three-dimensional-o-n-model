# Q1　用横向磁化率加权的振幅响应恒等式

将[单轴输运](../embedding/association/trajectory.md)中的磁化加权思路用于各向同性 $O(N)$ 的两轴。本页允许任意 $N\ge3$。先取有限铁磁图、任意同轴非负场 $h_iY_i$。用 $p_i=Y_i^2$ 表示纵向平方振幅，$q_i=X_i^2$ 表示一条横轴的平方振幅。给定全格各分量绝对值后，各轴符号是独立的铁磁 Ising 模型，只有 $Y$ 轴有场。

所有下列小写量及带上标的核都是条件符号读数，外层 $\mathbb E$ 表示真实振幅平均。写
$$
 g_i(p)=\langle Y_i\rangle_p,\quad
 C^p_{ij}=\langle Y_i Y_j\rangle_p-g_i g_j,\qquad
 K^q_{ij}=\langle X_i X_j\rangle_q,\quad
 H_i(q)=\sum_l h_l K^q_{il}.
$$
设 $D_{jk}=\partial_{p_k}g_j$，求导时只动条件 $Y$ 符号模型中的平方振幅，包括本点场 $h_k\sqrt{p_k}$ 和观测因子。它和上述四个读数均非负。记
$$
      m_i=\mathbb E g_i,\qquad K_{ij}=\mathbb E K^q_{ij},\qquad
      b_{ij}=\langle Y_iY_j-X_iX_j\rangle .
$$

## 一　任意有限图上的等式

有
$$
 \boxed{\begin{aligned}
    \mathbb E H_i &= m_i,\qquad \mathbb E H_i g_j=b_{ij},\\
    K_{ij}&=\mathbb E C^p_{ij}
          +2\sum_k\mathbb E[K^q_{ik}g_k D_{jk}].
 \end{aligned}}                                                    \tag{1}
$$
乘 $h_i$ 后对 $i$ 求和得
$$
       \boxed{\quad
        2\sum_k\mathbb E[H_k g_k D_{jk}]
                =m_j-\sum_i h_i\,\mathbb E C^p_{ij}
                \le m_j .
       \quad}                                                      \tag{2}
$$
因此以 $H_k g_k$ 作为第 $k$ 点平方振幅的扰动速度，平均的全部条件磁化响应不超过原磁化的一半。权的均值恰为本点纵横二阶差 $b_{kk}$。

证明用全局无穷小旋转 $DX=Y,\ DY=-X$。对 $X_iF(p)$ 乘 Gibbs 权求导并积分，作用在原边能量上的项为零，得到
$$
   \mathbb E[(g_i-H_i)F(p)]
              =2\sum_k\mathbb E[K^q_{ik}g_k\,\partial_{p_k}F].       \tag{3}
$$
这里 $F$ 可以是任意光滑函数。常数给第一式。对 $X_i Y_j$ 做同一计算给 $\mathbb E H_i g_j=b_{ij}$，因为 $\langle X_i X_l Y_j\rangle=\mathbb E[K^q_{il}g_j]$。最后将 $F=g_j$ 代入 (3)，左侧为
$$
           \mathbb E g_i g_j-b_{ij}=K_{ij}-\mathbb E C^p_{ij}.
$$
$g_j$ 对闭立方体上的 $p$ 光滑，因有限图的分子和分母在每个 $\sqrt{p_k}$ 上皆偶，分母严格正。由符号 Griffiths，$D_{jk}\ge0$。这证明 (1)–(2)。

特别若 $m_i>0$，按 $g_i$ 或 $H_i$ 加权后得到两个归一化律。由 (3)，前者的整个纵向振幅记录随机支配后者，且二者的 $g_j$ 均值之差恰为 $(K_{ij}-\mathbb E C^p_{ij})/m_i$。

## 二　零场纯态的可和估计

在三维最近邻模型取纯态磁化 $m e_Y$，$m>0$。$g_j$ 改用给定 $p$ 的正极限，$C^p$ 用同一极限的协方差，$K^q$ 用给定 $q$ 的唯一符号态。由[联合条件律](rotation.md#二条件符号给出速度)，这些都是实际条件读数。$D_{jk}$ 为正极限磁化对单点 $p_k$ 的偏导。于是
$$
    \boxed{\qquad
       2\sum_k\mathbb E[K^q_{ik} g_k D_{jk}]
         \ \le\ K_{ij}-\mathbb E C^p_{ij}
          =\mathbb E[g_i g_j]-b_{ij}
         \ \le\ K_{ij}.
       \qquad}                                                     \tag{4}
$$
特别是 $i=j$ 时，右侧可用 $\mathbb E g_i^2-a$，其中 $a=\nu(Y_i^2-X_i^2)$。即使真实横向磁化率发散，左侧仍然可和。

给出不在无限体积交换温度导数与期望的证明。令 $\nu_\phi$ 如[振幅路径](rotation.md)，$\nu_0=\nu$。对只读有限个 $p$ 的光滑非降函数 $F$ 有
$$
 \left.\frac{d}{d\phi}\nu_\phi(X_i F(p))\right|_{\phi=0}
    =\mathbb E[g_i F]-2\sum_k
                         \mathbb E[K^q_{ik}g_k\,\partial_{p_k}F] .   \tag{5}
$$
这次直接旋转原纯态中的观测。取 $F$ 为盒内 $j$ 点正边界磁化 $g_j^{(L)}(p)$，外振幅一。则对所有 $0<\phi<\pi/2$，
$$
   \nu_\phi(X_i g_j^{(L)}(p))
       \ge \nu_\phi(X_i Y_j)
       = b_{ij}\sin\phi\cos\phi .
$$
先条件于所有绝对值，$X_i$ 的条件均值非负，$g_j^{(L)}$ 支配 $Y_j$ 的条件均值，层间独立，得到不等号。等号来自原态对 $X$ 的反射不变性。两边在零处相等，故 (5) 至少为 $b_{ij}$。

每个固定 $k$ 只改变其星上的有限边，$p_k>0$ 几乎处处。正极限在此改动下按有限边的指数权重新归一化。先在正边界盒中做此操作再取极限即可，所以 $D_{jk}$ 存在，且有限盒偏导逐点趋于它。由 $g_j^{(L)}\downarrow g_j$ 和左侧非负和的 Fatou 引理得到 (4)。这里可能有远处余项，没有将有限图等号原样传给纯态。

## 三　不依赖振幅的局部读数

还有一个直接比较有限盒导数的推论。对有限图仍用第一节的全部记号，取最大度数六，耦合和场强在固定有界区间。对每个 $j,k$ 令
$$
    \widetilde D_{jk}(p_{\ne k})=
               g_j(p|_{p_k=1})-g_j(p|_{p_k=0}).
$$
则
$$
   \boxed{\quad
      \sum_k \mathbb E[K^q_{ik}g_k\,\widetilde D_{jk}]
               \le C(K_{ij}-\mathbb E C^p_{ij}),\qquad
      \sum_k \mathbb E[H_k g_k\,\widetilde D_{jk}]\le C m_j .
   \quad}                                                         \tag{6}
$$
第一式在零场纯态仍成立。事实上[平方振幅响应式 (3)](slope.md)对单个根 $j$ 就成立，表示同向场时每个点向公共点多接一条边，星形计算把六换成七，常数相应改变。因此 $\widetilde D_{jk}\le C D_{jk}$，将导数在本点从零积分到一即可。正极限用同一个有限盒界取极限，包括把本点振幅设为零的有限改动。

还可在 (6) 的每个求和项把 $K^q_{ik}$ 换成 $K^q_{ik}|_{q_k=1}$，$g_k$ 换成 $g_k|_{p_k=1}$，$H_k$ 作对应替换，只改变常数。两个置一操作分别在各自条件核内进行。确实由[星形式 (4)](slope.md)，
$$
      K^q_{ik}\asymp q_k K^q_{ik}|_{q_k=1},\qquad
      g_k\asymp p_k g_k|_{p_k=1}.
$$
$i=k$ 时第一式直接为恒等。两式右侧除 $q_k,p_k$ 外只用其余点，且给定其余点全部绝对值时 $\mathbb E[p_k q_k\mid\text{其余点}]\ge c>0$，这是原球面单点条件密度的一致下界和球面矩 $1/[N(N+2)]$。由此得到所述替换。

这些公式限制了[条件平均比较](slope.md)里的敏感位置如何分布。在一个温度上，按实际的横向二点与纵向正磁化共同加权后，所有位置的正响应有统一上界。要排除重入还须把真实变温产生的负振幅增量与这一权联系起来。式 (2) 控制的是加权和，不能把 $H_k g_k$ 直接换成其平均或常数。
