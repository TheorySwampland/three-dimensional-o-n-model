# 给定全部开迹用箭后的有向调和延拓

有限图，铁磁单位球面，$N\ge3$，沿 $T$ 加任意非负场 $h_i$，令 $M_i=\mu T_i$，$K_{ij}=\mu(Y_iY_j)$，$Y$ 是一根横轴。按[投影图](projection.md#图的定义)先取三分量以外的 $z_i$ 和半径 $r_i$，再取[自旋量双射](spinor.md#两种颜色和一枚箭的记号)，普通边 $ij$ 及场边的系数为 $J_{ij}r_i r_j$、$h_i r_i$，场点记为 $g$。以下为研究推导，待复核。

## 条件图与结论

只保留从场点出发再回到场点的开迹上的箭，称保留的有向重图为 $H$。每份场边的两支箭都保留。给定 $H$、$z$、全部边重数，可以给出每支箭的编号以及补集上的全部双射，但**不揭示保留箭头在普通点的双射**。记
$$
  a_{ij}=\#\{i\to j\text{ 的保留箭}\},\quad
  b_i=a_{ig}=a_{gi},\quad d_i=b_i+\sum_j a_{ij}=b_i+\sum_j a_{ji}.
$$
以下矩阵只用 $d_i>0$ 的普通点，$D=\operatorname{diag}(d)$，
$$
      L=D-(a_{ij}),\qquad S=(L+L^{\mathsf T})/2,\qquad
                  B=(L-L^{\mathsf T})/2 .
$$
$S$ 正定，每个保留点都有到 $g$ 的有向路。令 $R_{ij}$ 计开迹的第一步为 $g\to i$ 且最后一步为 $j\to g$ 的条数。则
$$
  \boxed{\quad
     \mathbb E[R_{ij}\mid H,\text{上述资料}]=b_i(L^{-1})_{ij}b_j,\qquad
     \mathbb E R_{ij}=2h_i h_j K_{ij}
                      +\mathbf1_{i=j}\,h_i(\mathbb E r_i-M_i).
      \quad}                                                        \tag{1}
$$
补零行列。给定 $H$ 后从任一固定场出箭开始，终点的条件分布恰好是走到普通点后，每一步按**全部保留出箭均匀、每次重新抽取**的有向 Markov 链在下次回到 $g$ 时的入箭分布。这里比较的是终点，没有把整条开迹改为有放回的走法。

设 $f$ 是实点表，$B_0=\operatorname{diag}(b)$，$u=L^{-1}B_0 f$，则
$$
  \boxed{\quad
     2\sum_{ij} h_i h_j K_{ij}(f_i-f_j)^2
          =\mathbb E\left[
              \sum_{ij}a_{ij}(u_i-u_j)^2+2\sum_i b_i(f_i-u_i)^2
                         \right].
       \quad}                                                       \tag{2}
$$
这里及下文双指标和按有序对计算。在右侧取任意试表 $w$，允许读 $H$，有上下界
$$
  \begin{aligned}
     \mathbb E\inf_w {\cal E}(w)
         &\le 2\sum_{ij} h_i h_j K_{ij}(f_i-f_j)^2\\
         &\le\mathbb E\left[{\cal E}(w)
                          +2 (B w)^{\mathsf T}S^{-1}(B w)\right],\\
    {\cal E}(w)&=\sum_{ij}a_{ij}(w_i-w_j)^2+2\sum_i b_i(f_i-w_i)^2 .
  \end{aligned}                                                     \tag{3}
$$
特别是取 $w=f$ 得
$$
   \boxed{\quad
      \sum_i h_i M_i f_i^2-\sum_{ij} h_i h_j K_{ij} f_i f_j
      \le \frac12\sum_{\{i,j\}} J_{ij}(M_i+M_j)(f_i-f_j)^2
           +\frac12\mathbb E[(Bf)^{\mathsf T}S^{-1}(Bf)] .
         \quad}                                                     \tag{4}
$$
第一项只按无向边求和。它在零磁化且场趋零时有显式小因子，第二项来自保留图的非可逆部分。

## 无闭圈的均匀双射

按定义，在给定资料后，保留部分在所有不产生内部闭圈的点双射上均匀。事实上闭圈数的因子完全由补集决定，其余因子只读总度数、半径和边强。已知至少存在一种相容选择。

给每支场出箭一个数。沿各自开迹把此数写在一路的箭上。固定普通点 $i$ 的两支出箭 $e,e'$。如果它们在同一条开迹上，所写数自然相同。如果在不同开迹上，交换在 $i$ 通向两支出箭的前驱，仍有两条开迹，不产生内部闭圈。这是保测对合，交换两支出箭所得的数。因此在同一普通点的所有出箭上，所写数的条件期望相同，记为 $v_i$。

现只给 $g\to j$ 的场出箭写 $f_j$。由普通点上所写数之和守恒，
$$
             d_i v_i=b_i f_i+\sum_j a_{ji} v_j .
$$
因此回到场点的各处数值总和构成列 $B_0 (L^{\mathsf T})^{-1}B_0 f$。转置得到 (1) 第一式。对给定的某一支出箭也同样适用，右端的 $b_i f_i$ 换为该点离开场的初始数之和。同一论证或转移级数给出有向 Markov 链的解释。

## 真场角与端点

把每个 $i$ 点的场在 $T,Y$ 平面转过 $t f_i$。自旋量场标签由 $(1,0)$ 换为 $(\cos(t f_i/2),\sin(t f_i/2))$，各点的场模长不变。闭圈不读这些角度，开迹从 $i$ 到 $j$ 的收缩是 $\cos(t(f_i-f_j)/2)$。对配分比取零点负二阶导数，得到
$$
   \frac14\mathbb E\sum_{ij} R_{ij}(f_i-f_j)^2
        =\sum_i h_i M_i f_i^2-\sum_{ij} h_i h_j K_{ij}f_i f_j
        =\tfrac12\sum_{ij} h_i h_j K_{ij}(f_i-f_j)^2 .
$$
末式用全局转动的 Ward 恒等式 $\sum_j h_j K_{ij}=M_i$。反转图中全部箭和双射保测，故 $\mathbb E R_{ij}=\mathbb E R_{ji}$，比较系数即得 (1) 的非对角元。行和为 $\mathbb E b_i=h_i(\mathbb E r_i+M_i)$，由场边的副本展开直接微分即可。这就给出对角元。

按[每份边只选一支箭](spinor.md#只读一份副本的一根随机箭)，有
$$
       \mathbb E(a_{ij}+a_{ji})
              =2J_{ij}\mathbb E(T_i r_j+T_j r_i)
              \le 2J_{ij}(M_i+M_j).
$$
确实被选箭在闭圈上时条件符号均值为零，在开迹上时为一。上界用给定 $z$ 后的 $T$ 符号均值非负。

## 有向图上的能量

按 (1) 第一式，条件端点差平方和为
$$
        2 f^{\mathsf T}B_0 f-2 f^{\mathsf T}B_0 L^{-1}B_0 f
                   = {\cal E}(u).
$$
这用 $Lu=B_0 f$ 及 $u^{\mathsf T} L u=u^{\mathsf T} S u$，得到 (2)。下界显然。上界用
$$
       \tfrac12(L^{-1}+L^{-\mathsf T})=(S+B^{\mathsf T}S^{-1}B)^{-1}.
$$
这是在 $S^{1/2}$ 归一后反对称矩阵的初等恒等式。因此条件端点差平方和恰为
$$
          \inf_w\left\{{\cal E}(w)+2(Bw)^{\mathsf T} S^{-1}(Bw)\right\}.
$$
可直接配方。最后取 $w=f$ 用保留箭的均值界并除以四得到 (4)。

## 有序长波上的限制

三维齐次最近邻边强 $\beta$、正场 $h$，先送偶周期体积极限，再令场趋零。用最低轴向非零格频率附近的正余弦表相加归一，在体极限后送频率到零，(4) 左端除以离散梯度平方和的极限为[正场刚度](../../../ising-to-o-n/work/continuity/warm.md#正场的二阶矩上界)
$$
                       \rho(h)=\tfrac12 h^2\sum_x x_1^2 K_{0x}.
$$
第一项的比值为 $\beta M(h)$。若能控制 (4) 的第二项随场一致至多为 $C M(h)^\epsilon$ 乘梯度平方和，则会得到 $\rho(h)\le C' M(h)^{\min(1,\epsilon)}$。目前没有证明这个估计。特别地，不能只从每条普通边原本有相反两支箭就删掉第二项，保留开迹后这两支箭可能不再同时出现。
