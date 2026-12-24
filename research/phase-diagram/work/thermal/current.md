# 实波场中的角流矩

沿用[变向场的频带矩](band.md)。三维最近邻单位球面，$N\ge2$，$\beta$ 在有序集内的任意紧区间 $J$。原场 $h e$，$h=R^{-2}$，再叠加 $th f_i Z$，$Z$ 为纵向或任一横轴，$f$ 为一个格频率的余弦或正弦。边长 $L\asymp R^{1+\delta}$ 是二次幂，$0<\delta<1/10$，$V=L^3$。记实际期望为 $\mu_t$。以下为研究推导，待复核。

对两根正交坐标 $a,b$、正格步 $v$，写
$$
             j_{ab,v}(x)=\beta(s_x^a s_{x+v}^b-s_x^b s_{x+v}^a).
$$
对于充分小的固定实区间 $|t|\le t_0$、任一 $|g_x|\le1$ 及任意固定 $q\ge2$，
$$
    \boxed{\begin{aligned}
       \sup_x |\mu_t j_{ab,v}(x)|&\le C\log(2R)/R,\\
       \left\|\left[\sum_x g_x j_{ab,v}(x)\right]_t\right\|_q
                  &\le C_q\sqrt V\,R^\delta\log^2(2R) .
    \end{aligned}}                                                   \tag{1}
$$
方括号为在 $\mu_t$ 下中心化。这里 $t$ 可为正负，格频率任意。

## 每一条边的均值

齐次原场中，任一固定平面的角流有[任意实表的次高斯界 (3)](../../../ising-to-o-n/work/continuity/ordered-current.md#空间谱)。该式也适用于不含纵轴的平面，只需在平面内先选沿原场投影的角零点，投影为零时任选。用[倾斜的熵界](shell.md#在真实倾斜下读一个频带) $H(\mu_t\mid\mu_0)\le C V h$，得到
$$
          V^{-1}\sum_x |\mu_t j_{ab,v}(x)|\le C/R
$$
取 $g_x$ 为均值的符号即可。要把它传至每条边，按[单频率均值的级数](modulate.md#实场的均值在一块内变化多少)展开 $t$。次数 $d$ 的系数只用 $l k$，$|l|\le d$，$k$ 为所加实场的频率。固定小复圆盘内，均值有多项式界，因为只须用两枚单点源。缩小实区间后，截到 $C_0\log R$ 阶时，尾部可小于 $R^{-10}$，$C_0$ 充分大。截断读数至多有 $O(\log R)$ 个不同频率，每个归一化频率系数由上面的平均绝对值界和截断误差控制。相加得 (1) 首行。

## 共同旋转后仍是角流

对任一边长为二次幂 $d\le L$ 的块 $B_d$，令 $Z_q(d)$ 为
$$
           \left\|\left[\sum_{x\in B_d} g_x j_{ab,v}(x)\right]_t\right\|_q
$$
的上界，取遍各位置、坐标、边方向及确定系数表。使用[带权分部](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/weighted.md#结论)和[变向场下的代表](tilt.md#两枚场腿与代表)。对所读角流和的条件均值 $F$，$b_i=m_i\partial_iF$，$m_i$ 为给定可见坐标后隐分量的条件均值。由[固定窗的条件估计 (2)、(3)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md#一完整读数到条件导数)，在边长 $l\le d$ 的子块 $C$ 上，
$$
         \left\|\sum_{i\in C}b_i\right\|_p
             \le C_p\big(l^2+Z_p(l)+l^3\log(2R)/R\big).
$$
确实条件符号尾仍由[实场估计 (6)](tilt.md#两种指数界)得到。完整旋转分部多一份可见场，指示块上的费用至多 $C_p h l^3\le C_p l^2$，见[中心化频带的分部 (3)](band.md#先估块差再用任意阶分部)。随后各边的共同旋转只给有界个其它坐标角流。其均值用 (1) 首行，中心化和用 $Z_p(l)$。穿过边界的边至多 $C l^2$ 条。对与 $B_d$ 不交但靠近的块，仍把 $g$ 延拓为零即可。

取 $p$ 为不小于 $2q$ 的固定偶整数。按[从一个阶数传给下一个](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md#二从一个阶数传给下一个)的逐级求和，得
$$
     Z_q(d)\le C_q d^{3/2}\left(\log(2L)
            +\frac{d\log(2R)}R+\sum_{l\le d} l^{-2} Z_p(l)\right).
                                                                  \tag{2}
$$
具体地，各级近块有 $O((d/l)^3)$ 个，每块按上式再乘 $l^{-1/2}$ 作平方和。远块按单点条件梯度的距离尾估计。超过 $d$ 的层级用 $d$ 级的全部块范数之和，只有有界个近块，其余由同一距离尾给出 $O(d^2)$，故由 $d$ 级费用控制。顶层用 $hV\ge L$。条件中心化的剩余项只付 $C_q d^{3/2}$。

从 $Z_p(l)\le C l^3$ 开始，三次使用 (2)，依次得到
$$
       Z_q(d)\le C_q d^{5/2},\qquad
       Z_q(d)\le C_q d^2,\qquad
       Z_q(d)\le C_q d^{3/2}(\log(2L)+d\log(2R)/R).
$$
前两式可将 (2) 中只来自 $l^2$ 的项按 $l\le d$ 求和改成 $C\log(2d)$，超过 $d$ 的部分为常数倍末级。又 $d^{1/2}\log(2R)/R$ 一致有界。故这三步均可取足够大的固定阶数开始，最后取 $d=L$ 即证 (1)。
