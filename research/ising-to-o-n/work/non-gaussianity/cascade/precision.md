# 零场 Ising 的精度矩阵与三次投影残差

**研究推导，待复核。** [光滑乘法检验](../plateau/derivative.md#逆矩阵能量)可用给定各点各轴绝对值后的 Ising 二点核。这里把其逆矩阵非对角元的符号，等价改写成三次单项式对全部单点磁腿作线性投影后，任意两份残差的内积非负。还给出所需符号下的一组局部单调性。一般图的符号尚未证出，光有符号也没有直接给出该检验要求的长跳控制。

## 有限图命题

取任意有限点集 $V$，零场铁磁 Ising 律
$$
  \mu_J(\sigma)\ \propto\
      \exp\!\left(\sum_{\{i,j\}}J_{ij}\sigma_i\sigma_j\right),
     \qquad J_{ij}\ge0,\quad \sigma_i\in\{-1,1\}.
$$
写 $K_{ij}=\langle\sigma_i\sigma_j\rangle,\ L=K^{-1}$，并以 $\sigma_A=\prod_{i\in A}\sigma_i$ 记单项式。令
$$
  p_i=(L\sigma)_i,\qquad
  b_{iA}=\langle p_i\sigma_A\rangle,\qquad
  r_A=\sigma_A-\sum_i b_{iA}\sigma_i,\qquad
  R_{AB}=\langle r_A r_B\rangle .
$$
所有有限耦合处 $K$ 正定。$r_A$ 正是与全部单点磁腿正交的残差。下文三元集之间允许重合，连写下标 $ijk$ 表 $\{i,j,k\}$，重复标记按奇偶化简。

下面两条**分别对所有有限图**的陈述等价。
$$
 \begin{aligned}
   &L_{ij}\le0 &&(i\ne j),                                          \tag{1}\\
   &R_{AB}\ge0 &&(|A|=|B|=3).                                      \tag{2}
 \end{aligned}
$$
即使在 (1) 只要求两端不相邻且各接三条边，也仍然等价。由 (2) 推 (1) 对固定点集即成立。成立时还有
$$
 \begin{aligned}
   b_{iA}&\le0 &&(i\notin A,\ |A|=3),\\
   b_{iA}&\le\langle\sigma_{A\setminus\{i\}}\rangle
                        &&(i\in A,\ |A|=3),\\
   \partial_{jk}L_{ij}&\le-\mathbf1_{\{k=i\}}
                        &&(i\ne j,\ k\ne j),\\
   -L_{ij}&\ge J_{ij} &&(i\ne j).
 \end{aligned}                                                       \tag{3}
$$
$\partial_{jk}$ 表对无向边耦合的偏导。对 $i,j$ 交换也适用。以上不要求 $L$ 的行和非负。

## 只增两枚三度探针

取 $|A|=|B|=3$，在原图外增添互不相邻的两个点 $u,v$，分别以强度 $t>0$ 连向 $A,B$ 的三点。给定旧点，二者独立，条件均值分别为
$$
   c_t\sum_{i\in A}\sigma_i+d_t\sigma_A,\qquad
   c_t\sum_{i\in B}\sigma_i+d_t\sigma_B,\qquad
   d_t=\tfrac14(\tanh(3t)-3\tanh t)<0 .
$$
这由三个符号同号与不同号两种情形直接解出。在新图的两个单点上取二点核对全部旧点的 Schur 补，其非对角元正好等于
$$
                        d_t^2 R_{AB}^{(t)},
$$
其中右侧的残差按新图的旧点边缘律计算。因消去了旧点张成的空间，条件均值只余 $d_t$ 乘三次残差，两个条件噪声与这些残差以及彼此都正交。Schur 补之逆正是新图精度矩阵的这两行两列。若 (1) 在这对探针上成立，就得到 $R_{AB}^{(t)}\ge0$。令 $t\downarrow0$ 即得 (2)。反过来，一枚负的三次残差内积会在所有充分小的 $t>0$ 给出精度矩阵的严格反例。

## 沿端点耦合的联立微分

假设 (2) 在固定点集的全部非负耦合上成立。对任意三元集 $A$ 及 $k\ne j$，
$$
       \partial_{jk}b_{jA}
         =\langle p_j\sigma_j\sigma_k r_A\rangle
         =\sum_{u\notin\{j,k\}} L_{ju}R_{ujk,A}.                    \tag{4}
$$
确实微分 $\langle\sigma_i r_A\rangle=0$ 后左乘 $L$ 即得首式，最后一步用到了单点残差为零。

逆核微分给
$$
      \partial_{jk}L_{ij}
           =K_{jk}L_{ij}-\langle p_i p_j\sigma_j\sigma_k\rangle .
$$
若 $i,j,k$ 不同，把 $p_j$ 展开即有
$$
      \partial_{jk}L_{ij}
          =(K_{jk}-b_{i,ijk})L_{ij}
            -\sum_{u\notin\{i,j,k\}} L_{ju} b_{i,ujk} .             \tag{5}
$$
对直接边 $k=i$，把 $p_i\sigma_i,p_j\sigma_j$ 各自减去其均值一，有
$$
      \partial_{ij}L_{ij}
          = K_{ij} L_{ij}-1
          -\sum_{u\ne i,\ v\ne j}L_{iu}L_{jv}
               \operatorname{Cov}(\sigma_i\sigma_u,\sigma_j\sigma_v).
                                                                    \tag{6}
$$
协方差由第二 Griffiths 不等式非负。

具体说明如何同时封闭符号。固定有限 $T$，令 $g(t)$ 为 $\sum_{ij:i<j}J_{ij}\le t$ 上所有
$$
        (L_{ij})_+ \ (i\ne j),\qquad
        (b_{jA})_+ \ (j\notin A,\ |A|=3)
$$
的最大值，$0\le t\le T$。所有函数在这个紧集上光滑有界。求其中任一项时，将涉及的端点 $j$ 接出的全部边从零按比例增至给定值，其它边不变，沿路以耦合总量 $s$ 作参数。若 $j$ 孤立，则该项为零。否则所选正部在起点为零，几乎处处导数至多为 $C_T g(s)$。对 $b$ 由 (4) 及 (2) 得出。对 $L$ 只须在 $L_{ij}\ge0$ 时作上界，(5) 的负乘积若为正则两因子有一个正，(6) 同样，由协方差非负。这里 $C_T$ 可依赖点数，每个 (5) 里的 $b_{i,ujk}$ 都是被 $g$ 控制正部的那一类。故
$$
                    g(t)\le C_T\int_0^t g(s)\,ds .
$$
于是 $g=0$，得到 (1) 和 (3) 第一行。

若 $i\in A$，则由 $\sum_u L_{iu}K_{ui}=1$，
$$
     b_{iA}-\langle \sigma_{A\setminus\{i\}}\rangle
       =\sum_{u\ne i} L_{iu}
            \operatorname{Cov}(\sigma_i\sigma_u,
                               \sigma_{A\setminus\{i\}})\le0 .
$$
代回 (5)、(6) 即得 (3) 第三行，沿直接边积分得末行。
