# 真实变温必须支付的平面半径熵

固定三维最近邻球面模型，$2\le N<\infty$。用[半径变分式](potential.md)的正交分块。在原逆温 $\alpha>0$，令 $\lambda$ 为磁化 $m_\alpha e$ 的平移遍历态下的整张半径表律。改到 $t>\alpha$。写 $p_s$ 为零场体压强，$p_s(h)$ **表示实场增量**，$p_s(0)=0$。记 $\tau_t(h)$ 为垂直于这个实场的一根轴的[指数质量](../../continuity/charge-mass.md#定理)，零场按内部不变态读。以下为研究证明，待复核。

## 同一张表上的两个代价

第 $j$ 块在原半径上用逆温 $s$，记 $M_j(s), C_j(s), G_j(s;b,h)$ 为[接线量](wired.md)，余轴用符号，$C_0=0$。以 $D_j(s)$ 表示这张图第一格轴一条边的平均方向点积乘两个半径，即[固定表能量](gain.md)，符号时用符号乘积。把平面中的任意一部分列为 $A$，其余的块列为 $B$，包括可能的余轴。取 $h\ge0$，若 $B$ 为空只取 $h=0$。记 $M_B(t)=(M_j(t))_{j\in B}$。

在 $[\alpha,t]$ 留在正紧区间 $J$ 内时，有 $c=c(N,J)>0$，使得
$$
 \boxed{\begin{aligned}
     h|M_B(t)|-p_t(h)+\sum_{j\in A}G_j(t;\tau_t(h),0)
       &\le I_t(\lambda)\\
       &=p_t-p_\alpha-3\int_\alpha^t\sum_jD_j(s)\,ds\\
       &\le p_t-p_\alpha-(t-\alpha)p_\alpha'-c(t-\alpha)^2 .
 \end{aligned}}                                                     \tag{1}
$$
$A$ 为空时不需定义 $\tau$。这里 $I_t$ 用目标温度**零场自由盒的半径边缘**作相对熵参考。只有一张记录，所有项在同一张记录的边缘上计算。特别是左侧各平面的贡献可以相加，且只减一次 $p_t(h)$。第一项还可提高为
$$
        \max_{\substack{h_j\ge0,\ j\in B\\\sum h_j^2=h^2}}
                       \sum_{j\in B}G_j(t;0,h_j).                   \tag{2}
$$
每个磁化用[严格增益 (2)](harmonic.md#磁化与外场)，(2) 中的增压可用同文 (3) 从原逆温估计。每个平面的电荷项有两种下界，
$$
 \begin{aligned}
  G_j(t;b,0)&\ge b^2 C_j(t)/2,\\
  G_j(t;b,0)&\ge\sup_x\left\{b x-E_{j,\alpha}(x)
                               +\int_\alpha^t\Psi_{j,s}(x)\,ds\right\},
 \end{aligned}                                                       \tag{3}
$$
$E_{j,\alpha}$ 用原逆温条件图的电荷能量，$\Psi$ 见[重数修正](correction.md)。这两种下界可逐项选用。

## 左侧及两个简化

令 $H$ 只在 $B$ 有投影，长分别为 $h_j$，在 $A$ 的所有平面同开偏移 $b=\tau_t(h)$。由[荷合并 (2)](../../continuity/charge-sum.md)及[零增压区间 (1)](../../continuity/charge-mass.md)，球面增压正是 $p_t(h)$。在半径变分式中保留原表 $\lambda$，即得 (2) 的版本。再在各块保留线性项，优化 $h_j$ 即得 (1) 首行。$A$ 为空时只用实场。式 (3) 是接线二次下界及[定荷变温 (2)](correction.md#结论)的直接应用。

例如 $m_\alpha>0$，取原方向完全落在 $B$ 的一个块 $j_*$ 内，设 $A$ 非空。则
$$
 \boxed{\quad
 I_t(\lambda)\ge
       h e^{u_{\alpha,t}}m_\alpha-p_t(h)+
       \frac{|A|}{2}\tau_t(h)^2\rho_\alpha
          \sin^2\left(\min\left\{\frac\pi2,
                     \frac{\log(t/\alpha)}{12\alpha}\right\}\right).
       \quad}                                                       \tag{4}
$$
$u$ 用 $j_*$ 的圆周或符号版本。原磁化由[平面恢复](wired.md#原温度的精确系数)或[单轴恢复](../../phase-diagram/trim.md#一　条件正边界读数)给出。其余平面各用[垂直平面阈值](gain.md#垂直平面的阈值)。每个平面的估计只读它自己的边缘，不需要一个同时向所有平面增配半径的耦合。

即使 $m_\alpha=0$，若原点积磁化率无穷，则由[冻结质量 (2)](mass.md#结论)和偏移增量的变温单调性，取 $A$ 为全部平面、$h=0$，有某个有限 $q>0$ 及 $a>0$ 使
$$
      I_t(\lambda)\ge
        a\min(1,\tau_t(0))^q .                                     \tag{5}
$$
常数允许依赖原温度。当原点也是有序点，可直接在 (1) 中取原磁化所在平面，得到 $\rho_\alpha\tau_t(0)^2/2$ 的下界，还可用 (3) 增强。若目标无序而磁化率不可和，(5) 本身为零。此时 (4) 仍可使用所有正场。

## 为什么中间恰为熵

由[熵项 (3)](potential.md#熵项)，$I_\alpha(\lambda)=0$ 并且
$$
   I_t(\lambda)=p_t-p_\alpha-
                \sum_j\big[U_t(\lambda_j)-U_\alpha(\lambda_j)\big] ,
$$
$U_s$ 是无场方向配分的每点平均对数。其压强极限用自由盒或接线盒相同，差在割边阶。用接线盒可将有限盒导数的每条内边均值夹在全格齐向值和固定局部接线值之间。按空间对称、边界层占比趋零及有界收敛即有
$$
        U_t(\lambda_j)-U_\alpha(\lambda_j)
                          =3\int_\alpha^t D_j(s)\,ds .
$$
这里不需先证 $D_j$ 连续。另有 $3\sum_jD_j(\alpha)=p_\alpha'$，因为原图给定各块半径的方向读数可分别用齐向态，圆周见[给定正交补](radius.md#先取条件律)，符号见[条件最大性](../../phase-diagram/rotation.md#二　条件符号给出速度)。等价地，上面的恒等式对 $s$ 在 $\alpha$ 两侧都成立。由 $I_s\ge I_\alpha=0$，凸函数 $\sum_j U_s(\lambda_j)$ 在 $\alpha$ 的所有支撑斜率都等于 $p_\alpha'$，而 $3\sum_j D_j(\alpha)$ 是其中之一。零场压强可微来自[平移不变态分类](../../continuity/sphere.md)。

## 条件能量仍有体积阶方差

给出[单轴熵扣除](../../phase-diagram/amplitude.md#二　相对熵只剩下一个振幅边缘)对分块记录的细节。在接线盒取任一平面，给定半径和奇点方向，内部偶点方向独立。置
$$
         V_i=\sum_{k\sim i}r_k n_k ,
$$
$n_k$ 为圆周单位向量。无偏移能量中依赖 $n_i$ 的部分恰是 $r_i n_i\cdot V_i$。给定奇点后该方向密度对 Haar 有一致正下界。因此条件方差至少为 $c_J r_i^2|V_i|^2$，可用减去任意常数后的 Haar 二阶矩。固定半径，方向二点非负给
$$
        \langle |V_i|^2\rangle\ge\sum_{k\sim i}r_k^2 .
$$
原自旋单点条件密度对均匀先验有一致下界，逐个使用给 $\mathbb E_\lambda r_i^2 r_k^2\ge c_{N,J}>0$。合并后，有限盒平均对数方向配分在 $J$ 上的二阶导数至少为正常数乘体积，所用 $r,n$ 属于同一个指定平面。其它块的贡献非负。从 $\alpha$ 积分两次再取体极限得到 (1) 末行。

这些比较同时涉及原、目标两个真实逆温。尚须从上面控制中间的半径熵，或进一步提高条件图的下界，才可凭这个方法排除有序分支的右端。
