# 四分量指数图上条件高度的双曲势

**研究推导，待复核。** 使用[压缩矩阵的密度](nonnull.md)和[保留列数偏差](imbalance.md)。这里只取 $N=4$、$\mathbb F=\mathbb C$。在原有限连通图上取真实铁磁指数，无场。普通底边的电导为 $J_{ij}$，两个方向的概率 $p_{ij},p_{ji}>0$，和为一。下文给出遍历**原来全部点**的混合表示，使用[三棵树](../inequality/height.md#三棵树给出的高度密度)的同一复高斯正交性，但得到的势在实轴上有严格正的曲率下界。

## 混合

在[联合律 (2)](imbalance.md#选择独立的方向)的一阶取根 $o$，给
$$
             x_i=\log A_{i,1},\qquad x_o=0,
                 \qquad b=\partial-e_o .
$$
$C_{ij}=s_i\cdot s_j$，$g_{ij}=\langle C_{ij}\rangle$。所以 $g_{ij}=\mathbb E e^{x_i+x_j}$，$\mathbb E e^{2x_i}=1$。定义
$$
    U(x)=\sum_{i\to j}\frac{J_{ij}p_{ij}}2
                          \left(e^{x_j-x_i}-1\right).
$$
每条正边取两个方向。可以在给定 $b$ 的基础上再给出三棵有向生成树 $T_1,T_2,T_3$，只要求每棵树忘记方向后为原图生成树。允许三棵树重叠，方向并不要求指向共同根。令 $k_i$ 为三棵树在 $i$ 的总入度。则给定这些离散数据后，$x$ 的条件密度为
$$
 \boxed{\qquad
         \frac1{F(h)}e^{h\cdot x-U(x)}
                  \prod_{i\ne o}dx_i,\qquad
            h_i=2\mathbf1_{i=o}-3-b_i+k_i .
         \qquad}                                                    \tag{1}
$$
$F$ 是归一积分。这里 $\sum b_i=-1,\ \sum k_i=3(V-1)$，所以 $\sum h_i=0$。公平定向时
$$
                     U(x)=\frac12\sum_{ij}J_{ij}
                                      \big[\cosh(x_i-x_j)-1\big].
$$
原图有限且每条边两个方向都有正参数，故 $F$ 对任意实 $h$ 有限。

## 从给定零向量的积分取极限

按[带方向的列协方差](imbalance.md#让列标签带变量)取 $W$，对缺边保留 $m^{-D}$ 的小量。用[给定核空间的密度 (5)](nonnull.md#给定核空间的密度)，取 $r=1$，其中 $a=1,\ p=3$。记 $\ell_i=M_i$，$\ell_i=e^{x_i}/\sum e^{x_j}$，$D_i=\sum_j W_{ij}\ell_j$。标签 $i$ 有 $n_i=m+b_i$ 列。固定 $b$ 时，锚点权 $\ell_o^2$ 及单纯形到 $x$ 的 Jacobian $\prod_i\ell_i$ 合起来给出关于 $x$ 的密度
$$
   \mathrm{const}\ \ell_o^2
                 \prod_i \ell_i^m D_i^{-n_i}
                 \mathbb E|\det Y|^6 .                             \tag{2}
$$
$Y$ 是零向量正交补上的方阵，$V-1$ 行在特殊方向上，其余为每点 $m-1$ 个普通行。令每个点的零向量块为 $(\sqrt{\ell_i},0,\ldots,0)$。标签 $i$ 的普通行协方差在点 $j$ 为 $W_{ij}$，与特殊行独立。特殊行协方差是
$$
       \sum_{j<l}\frac{W_{ij}W_{il}\ell_j\ell_l}{D_i}
          \left(\frac{e_j}{\sqrt{\ell_j}}-\frac{e_l}{\sqrt{\ell_l}}\right)
          \left(\frac{e_j}{\sqrt{\ell_j}}-\frac{e_l}{\sqrt{\ell_l}}\right)^*.
                                                                    \tag{3}
$$
这只须将 $C'_i$ 的定义代入，$e_j$ 代表特殊行中的相应坐标。

用每列各点对独立的复高斯实现 (3)。按特殊行对 $\det Y$ 作展开，每次取 $V-1$ 列及各自一项，向量的行列式只有在所选点对给出一棵树时非零，其模为 $\prod_j\ell_j^{-1/2}$。这可把各行先乘 $\sqrt{\ell_j}$，再用树的关联矩阵删任一行后行列式模为一的事实，或直接用[沿首坐标展开](../inequality/height.md#沿首坐标作行列式展开)。计算 $\mathbb E|(\det Y)^3|^2$ 时，不同复高斯单项式正交。保留列标签和行标签后，相同单项式有相同的 $W,\ell,D$ 幂次，因此合并符号后取平方即可。式 (2) 成为非负项之和，各项都有三棵树，每条树边 $jl$ 还带一个列标签 $i$。与高度有关的因子正是
$$
      \ell_o^2\prod_i(\ell_i/D_i)^m\,D_i^{-b_i}\ell_i^{-3}
                        \prod_{(i;jl)}\frac{\ell_j\ell_l}{D_i}.     \tag{4}
$$
末个乘积按三棵树的全部边计重。

说明哪些标签在极限中保留。对每个固定的 $b$、$\ell$ 在正定区域的紧集内，若 $i\notin\{j,l\}$ 或 $jl$ 是原图缺边，则 (3) 对应系数为 $O(m^{-2})$。其余为 $O(1/m)$。在 $Y$ 中将前一类对应独立高斯项的方差同时乘 $m$，整个特殊行协方差范数仍为 $O(1/m)$。普通行不变，故[行列式矩与共同尺度 (6) 至 (8)](nonnull.md#列组高斯行列式矩)给出同阶上界 $O(D_m^*)$。而每一个含前一类的平方项在此改变下至少乘 $m$。从而在所取紧集和固定 $b$ 上它们对归一密度的贡献为 $O(1/m)$。再由列数紧性及边界估计，这些项的总概率趋于零。

在保留项中，给三棵树的每条边从其标签 $i$ 指向另一端 $j$。$D_i\to\ell_i$，故末项对应的因子趋于 $\ell_j$。另外
$$
         \prod_i(\ell_i/D_i)^m\longrightarrow
          \exp\left[\sum_i L_{ii}/4-
                         \sum_{i\to j}\tfrac12 J_{ij}p_{ij}
                                                  \ell_j/\ell_i\right]
            =e^{-U(x)}.
$$
于是 (4) 在任一紧集上一致趋于 (1) 的未归一密度。对每个固定 $b$，可按树和标签选择取有限项。相同单项式若来自多套树，选择任意一套作记录，因为点对标签及其重数相同。归一密度中的各项常数有界，由在固定内点紧集上积分且 (4) 一致离零即可。取共同子列使之收敛。[边界控制](nonnull.md#排除向边界集中的质量)排除遗漏。故整体高度分布是所述混合。该额外记录也可以在得到联合律后按高度及 $b$ 的条件概率补入。

## 电阻的另一侧

令 $\lambda=(b,T_1,T_2,T_3)$，$\nu_o$ 为这些离散量的律，定义
$$
           \nu_i(\lambda)=\nu_o(\lambda)
                           \mathbb E[e^{2x_i}\mid\lambda].
$$
它是概率律，且其 $b$ 边缘为[原整数表](imbalance.md#二点与改键)中 $\partial-e_i$ 的分布。取电导
$$
             c_{ij}=J_{ij}\sqrt{p_{ij}p_{ji}},
$$
以 $\mathcal R_c(i,j)$ 记原图在此电导下的有效电阻。则
$$
   \boxed{\quad
        e^{-\mathcal R_c(i,j)/2}
                   \sum_\lambda\sqrt{\nu_i(\lambda)\nu_j(\lambda)}
            \le g_{ij}\le
                   \sum_\lambda\sqrt{\nu_i(\lambda)\nu_j(\lambda)} .
        \quad}                                                       \tag{5}
$$
上界用条件 Cauchy。为证下界，由算术几何平均知 $U''$ 支配电导 $c$ 的格 Laplace，在 $o$ 处接地。故在 (1) 的任意线性倾斜下
$$
                    \operatorname{Var}(x_i-x_j)
                                      \le\mathcal R_c(i,j).
$$
例如加上 $-(x_i-x_j)^2/(2\mathcal R_c)$ 后的势仍凸，按 Prékopa 对其余方向积分，得到单变量的对数凹权乘方差 $\mathcal R_c$ 的高斯。对这个单变量的密度作分部，利用凸势导数与坐标的协方差非负，即得方差上界。于是 $\log F$ 在 $h+2 e_i$、$h+2 e_j$ 间的中点缺口至多 $\mathcal R_c(i,j)/2$，归一并求和即得 (5)。$i=j$ 时取等。

在三维近邻偶环面上，若键强及两个方向的概率都有正下界，则所有点对的电阻有一致上界，由格林核的 Fourier 求和即可。因此全部长程衰减都能在 $\lambda$ 的两根亲和度上读出，损失至多固定倍数。只保留 $b$ 也能得到上界，仍未从 (5) 去掉三棵树的记录而保持下界。
