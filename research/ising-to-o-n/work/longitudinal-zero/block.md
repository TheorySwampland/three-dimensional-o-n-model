# 只用块能量的高频平方迹界

取[稀疏观测](sparse.md#消去高频)的 $R=2^n$，$D_R=[0,R)^3\cap\mathbb Z^3$。$P_j$ 为边长 $h=2^{-j}R$ 的二进小立方体上分别取平均的正交投影，$Q_j=I-P_j$，$0\le j\le n$。置 $P_j=I$ 于 $j>n$。若实对称半正定矩阵 $K_R$ 满足
$$
 \langle w,K_Rw\rangle\le C R^{-2}
 \sup_g\left(2\sum_{D_R} w_i g_i-\sum_{i\sim k}|g_i-g_k|^2\right),   \tag{1}
$$
其中 $w$ 只需总和为零，右侧取全格有限支撑实测试，边无向计一次，则
$$
 \boxed{\qquad
  \|Q_j K_R Q_j\|_{\rm op}\le C_1 2^{-2j},\qquad
  \operatorname{tr}[(Q_j K_R Q_j)^2]\le C_2 2^{-j}.
 \qquad}                                                          \tag{2}
$$
同样的结论允许右侧只用盒内边及任意盒内测试，或用包含这些内边的有限环面。无需格点 Green 函数逐点渐近。

对任意 $P_j w=0$ 的 $w$，在每个小块 $B$ 内从 $g$ 减去块均值 $\bar g_B$。有
$$
       \sum_{i\in B}|g_i-\bar g_B|^2
                    \le 3h^2\sum_{i\sim k,\ i,k\in B}|g_i-g_k|^2 .
$$
一条长度 $h$ 的线上把方差写成所有点对差平方之和除以 $2h$，每个差由望远镜及 Cauchy 至多付 $h$ 乘线能量。三个方向依次沿平行线取平均，三个差之和用平方不等式，已有的平均不增加其余方向差分的平方和。逐块求和，得 (1) 中线性项的绝对值至多为 $2\sqrt3 h\|w\|_2$ 乘总能量的平方根。对这个平方根配方，得 (2) 的第一式。

令 $B_j=Q_jK_RQ_j$，$D_j=P_{j+1}-P_j$。在正交和 $Q_j=D_j+Q_{j+1}$ 中把 $B_j$ 写成二乘二分块，右下块恰为 $B_{j+1}$，故
$$
 \begin{aligned}
  \operatorname{tr} B_j^2
   &\le\operatorname{tr} B_{j+1}^2+2\|D_j B_j\|_{\rm HS}^2\\
   &\le\operatorname{tr} B_{j+1}^2+
                  2\operatorname{rank}(D_j)\,\|B_j\|_{\rm op}^2
    \le\operatorname{tr} B_{j+1}^2+16 C_1^2\,2^{-j}.
 \end{aligned}
$$
这里用了 $\operatorname{rank}(D_j)\le8^{j+1}$。从 $B_n=0$ 向前归纳即可取 $C_2=32 C_1^2$。若 $T$ 是 $Q_j$ 的任意子投影，则 $T K_R T=T B_j T$，两种范数都不增。于是原论证对每个固定的记录强度 $t$ 先取充分大的 $j_0(t)$，之后先送 $R$ 再送 $j$，即得所需高频消去。
