# 零场的短报告必须改变远距离振幅协方差

**研究推导，待复核。** 用[零场两块投影](../symmetric/projection.md)的 $N=3,4$。假设 W 和[可积纪录](../longitudinal/variance.md#大纵场下两个横轴平方的共同涨落) $1<\rho<3/2$，沿磁链子列取限。本页的结论是关于**纯振幅**的。只读通道的短历史，后验振幅协方差就在一个原来方差趋零的方向上产生正的方差。这个方向允许由历史选取，但在每一座给定的宏观小盒内系数之和都为零。因而相隔固定比例盒径的振幅协方差必须有大幅度改变。

## 报告与原图

令 $I$ 是固定非空立方窗的格点，$n=|I|\asymp R^3$。取 $q_i=a_i-d/N$ 为第一块平方振幅的中心化，$H=\sum_I w q_i$，$w>0$ 为常数使原图 $\operatorname{Var} H=1$。令 $r=nw^2$。有
$$
      w\asymp (R^3 b_R)^{-1},\qquad r\asymp Y_R^{-1},
                 \qquad Y_R=R^3 b_R^2 .
$$
磁窗 $f\ge0$ 光滑非零，支撑与 $I$ 有固定比例的坐标空带，归一到单实色方差一。取
$$
 \begin{aligned}
    F&=d\,\mathbb E[X_f^2\mid a],\qquad
    G=-e\,\mathbb E[Y_f^2\mid a],\qquad U=F-G,\\
    D&=\operatorname{Cov}(F,G)\to0,\qquad
    h_i=\operatorname{Cov}(F,q_i)=\operatorname{Cov}(G,q_i).
 \end{aligned}
$$
$X,Y$ 为各块的一轴，$d,e$ 为两块维数。后验记 $C_{ij}(s)=\operatorname{Cov}_s(q_i,q_j)$，$c_i^P(s)=\operatorname{Cov}_s(P,q_i)$。用[振幅高斯报告](budget.md#一次分配)，允许任意可预测速率
$$
          0<\lambda_i(s)\le\frac{w}{(C(s)w)_i+w/r} .
                                                                    \tag{1}
$$
$Cw$ 把 $w$ 当作常向量。所有 $C_{ij},c_i^F,c_i^G,\operatorname{Cov}_s(F,G)$ 非负。由[方差上界](budget.md#全部函数的小时间上界)，任意确定读数 $P$ 满足
$\operatorname{Var}\widehat P_s\le s\,\operatorname{Var}P$，因为这里只把报告减速。以下 $T\downarrow0$，$\sigma$ 为独立均匀的 $[0,T]$ 中时刻。

列出用到的两项原图输入。

* $h_i\ge c b_R$ 一致于 $I$。按[单点公式](../symmetric/projection.md#单次报告)，只保留磁窗中两处互相分离的非零小窗，同号三点非负。[磁链 (2)](../tensor/apply.md#结论)在这三处给严格正的分离极限 $\alpha G G$，定标为 $b_R$ 后有一致正下界。这里只需分离紧集上的收敛。
* 记 $\nu_0(i,j)=w^2 C_{ij}(0)$。把各格点的质量平均放在缩放后的单位格胞上，则两变量密度在 $L^1$ 趋于 $K(x-y)$ 限于窗内再按总质量一归一化。的确 $C_{ij}(0)$ 是二荷二点的固定正倍，离对角局部一致收敛，也可用[反射差 (7)](../../continuity/maximal.md#从大盒方差到两块)的证明，反射平方改用对应轴值。对角距离 $\le\epsilon R$ 的总质量至多 $C(\epsilon+1/R)^{3-2\rho}$，由纪录和轴值上界直接求和。$H$ 有一致固定高矩，用[张量盒和](../../large-charge/tensorhardy.md#结论)。$F,G$ 同样有一致固定高矩，由普通磁矩及 Jensen。

各个固定 $R$ 可先用足够大的有限周期图，让上述输入的误差任意小。只对这样的有限图使用报告，避免指定无限图的条件角态。

## 先验方差趋零的方向

将 $I$ 按一座越来越细的宏观立方分格分成 $l$ 块，先可固定 $l$ 再送 $l\to\infty$，下文取充分慢的对角列。$P_l$ 表各块内按点数平均的投影。对 $|x_i|\le1$ 写 $H_x=\sum_i w x_i q_i$。有
$$
           \sup_{|x|\le1}\operatorname{Var} H_{x-P_l x}=o(1).
                                                                    \tag{2}
$$
确实将 $\nu_0$ 在每一对格块的乘积上换成常数就给零。按上一节的 $L^1$ 收敛，替换误差可先在固定分格取限，再细分趋零。实际格块边缘取最邻格点不影响固定分格的极限。

在 (1) 下有对 $P=F,G$ 及 $U$ 的估计
$$
    \sup_{|x|\le1}
       |\operatorname{Cov}_\sigma(P,H_{P_l x})-
                      \operatorname{Cov}(P,H_{P_l x})|
                                              =o_{L^1}(1).         \tag{3}
$$
对固定分格按单块分别使用后验均值的方差上界于 $P$、该块振幅和及二者乘积，再把有限多个绝对误差相加即可。取 $l$ 充分慢可对所有 (1) 同时有效。类似地 $\operatorname{Var}_\sigma U-\operatorname{Var}U=o_{L^1}(1)$ 及 $\operatorname{Var}_\sigma H=1+o_{L^1}(1)$。

若 $D/T\to0$ 且 $\mathbb E\sum_i w^2/\lambda_i(\sigma)\le C$，令
$$
           S=\{i:c_i^F(\sigma)\ge c_i^G(\sigma)\},\qquad
                       y=\mathbf 1_S-P_l\mathbf 1_S .
$$
则某个固定 $c_0>0$ 满足
$$
 \boxed{\quad
   \operatorname{Var}H_y\big|_{y\ {\rm fixed}}=o(1),\qquad
           \Pr\{\operatorname{Var}_\sigma H_y\ge c_0\}\to1 .
       \quad}                                                        \tag{4}
$$
首项总是先固定系数再在原图计算。证后项只须用
$$
 \mathbb E\sum_i w\min(c_i^F,c_i^G)(\sigma)
   \le\left(\mathbb E\sum_i w^2/\lambda_i(\sigma)\right)^{1/2}
                                      \sqrt{D/T}\longrightarrow0 .
$$
第二因子来自两后验均值的创新协变差，积分均值不超过 $D$。故
$\operatorname{Cov}_\sigma(U,H_{\mathbf1_S})
 \ge\operatorname{Cov}_\sigma(F,H)-2\sum w\min(c_i^F,c_i^G)$，
第一项与 $\sum w h_i\ge c$ 之差趋零。又 $U$ 对原图上每个 $q_i$ 正交，故 (3) 给 $\operatorname{Cov}_\sigma(U,H_{P_l\mathbf1_S})=o_{L^1}(1)$。条件 Cauchy 及 $\operatorname{Var}_\sigma U$ 的上界即得 (4)。

## 协方差的空间变化

写
$$
        V_\epsilon(s)=\sum_{i,j\in I:\,|i-j|\ge\epsilon R}
                        w^2|C_{ij}(s)-C_{ij}(0)|.
$$
用最大范数距离。在 (4) 的条件下，任给 $\eta>0$ 可取固定 $\epsilon>0$ 充分小，使
$$
                 \liminf\Pr\{V_\epsilon(\sigma)>c_0/2\}
                                                       \ge1-\eta .   \tag{5}
$$
事实上 $V_0(\sigma)\ge\operatorname{Var}_\sigma H_y-
\operatorname{Var}H_y|_{y\ {\rm fixed}}$。每项 $C_{ij}$ 的漂移是 $-\sum_k C_{ik}\lambda_k C_{jk}\le0$，故删去的近对质量期望至多原图的两倍，取小 $\epsilon$ 即可。

还有一个无需逆速率预算的逆向估计。单用 (1) 就有
$$
 \boxed{\quad
   \mathbb E\sum_i w\,|c_i^P(\sigma)-h_i|
          \le C\sqrt{\mathbb E V_0(\sigma)}+o(1)
                                     \qquad (P=F,G).
       \quad}                                                        \tag{6}
$$
左边的绝对值和等于对各个 $|x_i|\le1$ 用 $H_x$ 测试的最大偏差。块平均部分用 (3)。余项在原图由 (2) 控制，在后验上的方差至多 $o(1)+4V_0(\sigma)$。在条件内外各用一次 Cauchy 即得。以下用这项估计设计[按三次矩减速](column.md)的报告。
