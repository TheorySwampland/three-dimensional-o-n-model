# 普通增长和单臂下降的联合历史量

**研究推导，待复核。** 三维最近邻临界自由 XY。沿用[复返场选择](../selection/power.md)的 $x_j=\log_2 X_{2^j}$、$y_j=x_j-x_{j-1}$ 和[截断单臂](../selection/leg.md)
$$
 z_j=-\log_2\tau_{2^j},\quad
 Z_j=\min_{0\le i\le j}(z_i+j-i),\quad v_j=Z_j-Z_{j-1}.
$$
$X_r$ 是普通点积核的盒和，$\tau_r=P(re_1)/(X_r/r^3)$，$P$ 为无限普通臂一访。

取任意一列 $5/4$ 纪录 $n$，在 $1\le j\le n$ 均匀取根，记录 $y,v$、磁场律及矩，取平移经验极限 $\nu$。记 $\lambda,\xi$ 分别为 $y,v$ 对不变事件族的条件均值。则
$$
                  0\le\lambda\le2,\qquad -3\le\xi\le1 .             \tag{1}
$$
这里用滑动红外及截断单臂的有界步长。本页用一项联合的历史最大值，避免分开记录普通增长不足和单臂下降过大时的两份例外重叠。用途见[非高斯复返场](strict.md)。

## 两个历史量及其逃逸

令 $c=1/500$，取 $\epsilon=1/(1000m),\ m=1,2,\ldots$。在原表补入以下两个非负量，按 $[0,\infty]$ 紧化，一起取极限。任一原经验极限均可如此提升。
$$
 \begin{aligned}
  D_j^\epsilon&=\max_{i\le j}
   \{(1-c+\epsilon)(j-i)-(x_j-x_i)+c(Z_j-Z_i)\},\\
  E_j^\epsilon&=\max_{i\le j}
    \{x_j-x_i+Z_j-Z_i-(2+\epsilon/2)(j-i)\}.
 \end{aligned}                                                       \tag{2}
$$
均从零开始。若 $I_\epsilon,B_\epsilon$ 分别表 $D^\epsilon,E^\epsilon$ 在根处无穷，则为不变事件。在原表 $D_n^\epsilon=0$，因为 $n$ 是 $5/4$ 纪录且 $v\le1$。故由[紧化的积分恒等式 (3)](../selection/power.md#三个最大值逃向无穷时的均值)有
$$
 \begin{aligned}
     \int_{I_\epsilon}(1-\lambda)\,d\nu
             &=c\int_{I_\epsilon}(1-\xi)\,d\nu-\epsilon\nu(I_\epsilon),\\
     \frac\epsilon2\nu(B_\epsilon)
             &\le\int_{B_\epsilon}(\lambda+\xi-2)\,d\nu .
 \end{aligned}                                                       \tag{3}
$$

## 有限时同时给出三项输入

在某个固定 $\epsilon$ 下若 $D_j^\epsilon,E_j^\epsilon\le C$，写 $L=j-i,\ \Delta=x_j-x_i,\ V=Z_j-Z_i$。因 $-3L\le V\le L$，
$$
    \Delta\ge0.99L-C,\qquad
    \Delta-V\ge c(L-V)+\epsilon L-C\ge\epsilon L-C,\qquad
                        \Delta+V\le2.01L+C .                        \tag{4}
$$
比较 (2) 的两项还得
$$
             (1+c)V\le(1+c-\epsilon/2)L+2C .                       \tag{5}
$$

说明[按轴值选偶极](../selection/leg.md)的使用。由 (4) 首行及该页 (1)，大端 $R=2^j$ 有 $g_R\asymp X_R/R^3,\ z_j=Z_j+O_C(1)$。对 $s=2^i$，用 $Z_i\le z_i$ 和 (4) 第二项得
$$
                 P(se_1)/P(Re_1)\lesssim_C (R/s)^{3-\epsilon}.
$$
所以[普通臂恢复二荷](../ratio/record.md#再恢复大端的二荷)给
$$
             t_R\asymp q_R,\qquad
             b_s/b_R\lesssim_{C,\epsilon}(R/s)^{3-\epsilon/2}.
                                                                    \tag{6}
$$
选短偶极时，该页[按二点大小定位](../selection/leg.md#先按二点的大小定位)至 (4) 的证明只需 $\Delta\ge0.99L-C,\ V+\Delta\le2.01L+C$ 和 (6)。格点底层另用 (5) 在 $i=0$ 时给出的 $1/q_R\lesssim R^{1-\epsilon/(2(1+c))}$。故[停后小集界](../selection/leg.md#用在任意弱外端)保留，任意小固定 $\epsilon>0$ 都允许。
